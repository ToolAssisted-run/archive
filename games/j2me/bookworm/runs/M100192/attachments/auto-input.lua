local memory_domain = "Java Heap"
local count_address = 0x020A6968
local selected_index_address = 0x020730B8
local eating_address = 0x02073288
local accept_timeout = 12
local fire_retry_frames = 5
local first_key_retry_frames = 200
local readiness_timeout = 360
local key_masks = {
	["2"]=0x1C00, ["3"]=0xE000, ["4"]=0x70000, ["5"]=0x380000,
	["6"]=0x1C00000, ["7"]=0x1E000000, ["8"]=0xE0000000, ["9"]=0xF00000000,
}

assert(forms and forms.newform and forms.textbox, "This Chimera build needs the Lua forms library.")
assert(tastudio and tastudio.getbranches and tastudio.loadbranch, "Open TAStudio in a build with Lua branch support.")

local digit_for_letter = {}
for offset, group in ipairs({"ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"}) do
	for letter in group:gmatch(".") do
		digit_for_letter[letter] = tostring(offset + 1)
	end
end

local function trim(value)
	return value:match("^%s*(.-)%s*$")
end

local function keypad_digits(word)
	assert(word:match("^[A-Z]+$"), "Enter a word using A–Z.")
	local digits = word:gsub("QU", "Q"):gsub(".", digit_for_letter)
	assert(#digits >= 3 and #digits <= 8, "Bookworm needs 3 to 8 tiles.")
	return digits
end

local function accepted_count()
	return memory.read_u32_le(count_address, memory_domain)
end

local function tiles_left()
	local count = memory.read_u32_le(eating_address, memory_domain)
	assert(count <= 8, "Unexpected aN value. Check the RAM domain and address.")
	return count
end

local function find_branch(query)
	assert(query ~= "", "Enter the branch number shown in TAStudio or its exact text.")
	local number = query:match("^%d+$") and tonumber(query)
	local matches = {}
	for index, branch in pairs(tastudio.getbranches() or {}) do
		if type(index) == "number" and type(branch) == "table" then
			if (number and index + 1 == number) or (not number and branch.Text == query) then
				matches[#matches + 1] = {index = index, frame = branch.Frame}
			end
		end
	end
	assert(#matches > 0, "Branch not found.")
	assert(#matches == 1, "Several branches have that text. Use the branch number.")
	assert(type(matches[1].frame) == "number", "The branch has no saved frame.")
	return matches[1]
end

local function controller()
	local pad = joypad.get()
	local buttons = {}
	local names = {"2", "3", "4", "5", "6", "7", "8", "9", "Fire", "Star", "Pound"}
	for _, key in ipairs(names) do
		local name = key:match("^%d$") and "Num " .. key or key
		if type(pad[name]) ~= "boolean" then
			name = "P1 " .. name
		end
		assert(type(pad[name]) == "boolean", "Missing controller button " .. name)
		buttons[key] = name
	end
	return buttons
end

local closed = false
local queued
local working = false
local last_loaded_branch
local has_branch_event = type(tastudio.onbranchload) == "function"

if has_branch_event then
	tastudio.onbranchload(function(index)
		last_loaded_branch = index
	end, "Bookworm input")
end

local recorded_rows = {}

local function record_frame(buttons, pressed, extra)
	local inputs = {}
	for key, name in pairs(buttons) do
		inputs[name] = key == pressed or key == extra
	end
	local frame = emu.framecount()
	for _ = 1, 120 do
		assert(not closed, "Window closed.")
		joypad.set(inputs)
		client.unpause()
		emu.yield()
		local next_frame = emu.framecount()
		if next_frame ~= frame then
			assert(next_frame == frame + 1, "Playback moved by more than one frame.")
			client.pause()
			recorded_rows[frame] = pressed or extra or false
			return
		end
	end
	error("Playback did not advance.")
end

local function with_recording(action)
	local previous = tastudio.getrecording()
	tastudio.setrecording(true)
	local ok, result = pcall(function()
		assert(tastudio.getrecording(), "TAStudio did not enter Recording Mode.")
		return action()
	end)
	client.pause()
	tastudio.setrecording(previous)
	if not ok then
		error(result, 0)
	end
	return result
end

local function load_branch(branch)
	client.pause()
	last_loaded_branch = nil
	assert(tastudio.loadbranch(branch.index) ~= false, "Could not load the requested branch.")
	recorded_rows = {}
	for _ = 1, 120 do
		if emu.framecount() == branch.frame
			and (not has_branch_event or last_loaded_branch == branch.index) then
			return
		end
		assert(not closed, "Window closed.")
		emu.yield()
	end
	error("TAStudio did not reach the requested branch's saved frame.")
end

local function seek_movie(frame)
	if emu.framecount() == frame then return true end
	if type(tastudio.setplayback) ~= "function" then return false end
	client.pause()
	local was_recording = tastudio.getrecording()
	if was_recording then tastudio.setrecording(false) end

	local ok, arrived = pcall(function()
		if tastudio.setplayback(frame) == false then return false end
		for _ = 1, 120 do
			if closed then return false end
			if emu.framecount() == frame then return true end
			emu.yield()
		end
		return false
	end)

	client.pause()
	if was_recording then tastudio.setrecording(true) end
	assert(not closed, "Window closed.")
	return ok and arrived
end

local function load_start(branch, start_frame)
	load_branch(branch)
	assert(seek_movie(start_frame), "TAStudio could not seek to the requested State frame.")
end

local state_api = memorysavestate
local can_save = state_api and type(state_api.savecorestate) == "function"
	and type(state_api.loadcorestate) == "function"
	and type(state_api.removestate) == "function"
local checkpoints = {}

local function forget_checkpoint(name)
	local saved = checkpoints[name]
	if saved then
		checkpoints[name] = nil
		pcall(state_api.removestate, saved.id)
	end
end

local function clear_checkpoints()
	for name in pairs(checkpoints) do
		forget_checkpoint(name)
	end
end

local function has_movie_state(frame)
	if type(tastudio.hasstate) ~= "function" then return false end
	local ok, cached = pcall(tastudio.hasstate, frame)
	return ok and cached == true
end

local function save_checkpoint(name, force)
	forget_checkpoint(name)
	if not can_save then return false end
	local frame = emu.framecount()
	if not force and has_movie_state(frame) then return false end
	local ok, id = pcall(state_api.savecorestate)
	if not ok or type(id) ~= "string" or id == "" then return false end
	checkpoints[name] = {id = id, frame = frame, count = accepted_count(), eating = tiles_left()}
	return true
end

local function restore_checkpoint(frame, name)
	if has_movie_state(frame) and seek_movie(frame) then return true end
	if not checkpoints[name] or checkpoints[name].frame ~= frame then name = "start" end
	local saved = checkpoints[name]
	if not saved or saved.frame ~= frame then return seek_movie(frame) end

	client.pause()
	local ok, loaded = pcall(state_api.loadcorestate, saved.id)
	client.pause()
	if ok and loaded ~= false and emu.framecount() == frame
		and accepted_count() == saved.count and tiles_left() == saved.eating then
		return true
	end

	forget_checkpoint(name)
	return false
end

local layouts = {
	-- aN, level, keypad, paths, board, valid candidates, dictionary, reference bytes, array header, array length offset, StringBuffer count, coder, backing array
	{0x58C, 0x40C, 0x15C, 0x150, 0x148, 0x154, 0x0C0, 4, 16, 12, 12, 16, 20},
	{0x594, 0x414, 0x164, 0x158, 0x150, 0x15C, 0x0C8, 4, 24, 16, 16, 20, 24},
	{0x83C, 0x6BC, 0x290, 0x278, 0x268, 0x280, 0x158, 8, 16, 12, 12, 16, 24},
	{0x844, 0x6C4, 0x298, 0x280, 0x270, 0x288, 0x160, 8, 24, 16, 16, 20, 24},
}

local function read32(address)
	return memory.read_u32_le(address, memory_domain)
end

local function read8(address)
	return memory.read_u8(address, memory_domain)
end

local dictionary_size = 152709
local function dictionary_at(address)
	return address and read32(address) == 0xF35B28A8
		and read32(address + 4) == 0x04551B29
		and read32(address + 8) == 0x0CCF5588
end

local function mirror_state(heap)
	for _, layout in ipairs(layouts) do
		local eat, level, keypad, paths, board, valid, dictionary, ref_size, header, length,
			buffer_count, buffer_coder, buffer_value = table.unpack(layout)
		local by_eating = eating_address - eat
		local by_level = 0x020730C4 - level
		local bases = {by_eating, by_level}
		for delta = 4, 0x100, 4 do
			bases[#bases + 1] = by_eating - delta
			bases[#bases + 1] = by_eating + delta
		end
		for _, base in ipairs(bases) do
			local function ref_at(address)
				local low = read32(address)
				if ref_size == 4 then
					return low
				end
				return low + read32(address + 4) * 0x100000000
			end
			local keypad_ref = ref_at(base + keypad)
			if keypad_ref ~= 0 and read32(count_address - header + length) == 9 then
				for _, scale in ipairs(ref_size == 4 and {8, 1} or {1}) do
					local function object_at(address)
						local ref = ref_at(address)
						if ref == 0 then return nil end
						local offset = count_address - header + (ref - keypad_ref) * scale
						if offset >= 0 and offset < 0x4000000 then return offset end
					end
					local path_array, board_array = object_at(base + paths), object_at(base + board)
					local candidates = object_at(base + valid)
					if path_array and board_array
						and read32(path_array + length) == 540
						and read32(board_array + length) == 56 then
						if candidates and read32(candidates + buffer_count) > 60 then candidates = nil end
						local dict = object_at(base + dictionary)
						if not dict or read32(dict + length) ~= dictionary_size
							or not dictionary_at(dict + header) then
							dict = nil
						end
						local game = {
							header = header, path = path_array + header, board = board_array + header,
							dictionary = dict and dict + header,
							candidates = candidates, buffer_count = buffer_count, buffer_coder = buffer_coder,
							buffer_value = buffer_value, length = length, object_at = object_at,
						}
						if heap then
							if heap.path == game.path and heap.board == game.board then
								game.highlight = heap.highlight
								return game
							end
						else
							local is_playing = read32(base + eat - 0x1BC) == 3
								and read32(base + eat + 0x64) == 0xFFFFFFFF
								and read8(base + eat + 0xCD) == 0
							if is_playing and candidates then
								game.base, game.eat = base, eat
								return game
							end
							local masks = object_at(base + keypad + ref_size)
							if masks and read32(masks + length) == 17
								and read32(masks + 8) == read32(count_address - header + 8)
								and (header == 16 or read32(masks + 12) == read32(count_address - header + 12))
								and read32(masks + header + 64) == 0
								and read32(masks + header + 68) == 0 then
								game.highlight = masks + header + 64
								return game
							end
						end
					end
				end
			end
		end
	end
end

local function aligned_size(size)
	return (size + 7) & ~7
end

local function heap_state()
	for _, header in ipairs({16, 24}) do
		local length = header == 16 and 12 or 16
		local keypad = count_address - header
		local function same_class(first, other)
			return read32(first + 8) == read32(other + 8)
				and (header == 16 or read32(first + 12) == read32(other + 12))
		end
		local function length_is(address, size)
			return read32(address + length) == size and read32(address + 8) ~= 0
		end
		if length_is(keypad, 9) then
			local board_size = aligned_size(header + 56 * 4)
			local path_array, board_array
			for address = keypad - aligned_size(header + 540 * 4), keypad - 0x4000, -8 do
				local first_board = address - 2 * board_size
				local second_board = address - board_size
				if length_is(address, 540) and length_is(first_board, 56)
					and length_is(second_board, 56) and same_class(address, first_board)
					and same_class(address, second_board) then
					local on_board = 0
					for tile = 0, 55 do
						local letter = read32(first_board + header + tile * 4)
						if letter >= 10 and letter <= 35 then on_board = on_board + 1 end
					end
					if on_board >= 45 then
						path_array, board_array = address, first_board
						break
					end
				end
			end
			local first_mask = keypad + aligned_size(header + 9 * 8)
			local mask_size = aligned_size(header + 17 * 8)
			if path_array then
				for address = first_mask, first_mask + 0x400, 8 do
					if length_is(address, 17) and same_class(keypad, address)
						and length_is(address + mask_size, 17)
						and same_class(keypad, address + mask_size)
						and read32(address + header + 8 * 8) == 0
						and read32(address + header + 8 * 8 + 4) == 0 then
						return {path = path_array + header, board = board_array + header,
							highlight = address + header + 8 * 8}
					end
				end
			end
		end
	end
end

local function game_state()
	local heap = heap_state()
	local game = mirror_state(heap) or heap
	if not game then
		local nearby = {}
		for offset = -24, 0, 4 do
			nearby[#nearby + 1] = ("%08X"):format(read32(count_address + offset))
		end
		error(("Could not locate Bookworm’s live word paths. Keypad header at %08X: %s")
			:format(count_address - 24, table.concat(nearby, " ")), 0)
	end
	return game
end

local function selected_index()
	return read32(selected_index_address)
end

local function path_word(game, index, expected_length)
	assert(index < 60, "No selected word path.")
	local path = game.path + index * 36
	local length = read32(path)
	if expected_length and length ~= expected_length then return nil end
	assert(length >= 3 and length <= 8, "Unexpected selected path length.")
	local letters, mask = {}, 0
	for i = 1, length do
		local tile = read32(path + i * 4)
		if expected_length and tile >= 56 then return nil end
		assert(tile < 56, "Unexpected tile index.")
		local letter = read32(game.board + tile * 4)
		if expected_length and (letter < 10 or letter > 35) then return nil end
		assert(letter >= 10 and letter <= 35, "Unexpected tile letter.")
		letters[i] = letter == 26 and "QU" or string.char(letter + 55)
		mask = mask | (1 << tile)
	end
	return table.concat(letters), mask
end

local function highlighted(game)
	return read32(game.highlight) | (read32(game.highlight + 4) << 32)
end

local function selected_spelling(game, digits)
	local index = selected_index()
	if index >= 60 then return nil end
	local spelling, mask = path_word(game, index, #digits)
	if not spelling or spelling:gsub("QU", "Q"):gsub(".", digit_for_letter) ~= digits then
		return nil
	end
	if game.highlight and highlighted(game) ~= mask then return nil end
	return spelling, index
end

local function validated_paths(game, digits)
	if not game.candidates then return nil end
	local candidates = game.candidates
	local count = read32(candidates + game.buffer_count)
	local coder = read8(candidates + game.buffer_coder)
	if count < 1 or count > 60 or coder > 1 then return nil end
	local advance = coder + 1
	local bytes = game.object_at(candidates + game.buffer_value)
	if not bytes or read32(bytes + game.length) < count * advance then return nil end

	local paths, previous = {}, -1
	for position = 0, count - 1 do
		local address = bytes + game.header + position * advance
		local index = read8(address)
		if index <= previous or index >= 60 or (advance == 2 and read8(address + 1) ~= 0) then
			return nil
		end
		previous = index
		local word, mask = path_word(game, index, #digits)
		if not word or word:gsub("QU", "Q"):gsub(".", digit_for_letter) ~= digits then
			return nil
		end
		paths[#paths + 1] = {word = word, mask = mask}
	end
	return paths
end

local function find_dictionary(game)
	if dictionary_at(game.dictionary) then return game.dictionary end
	local upper = (count_address - dictionary_size) & ~7
	for address = upper, upper - 0x18000, -8 do
		if dictionary_at(address)
			and (read32(address - 4) == dictionary_size or read32(address - 8) == dictionary_size) then
			return address
		end
	end
end

local function decode_dictionary(address)
	local words, count = {}, 0
	local previous = ""
	local position, cached_offset, cached_value = 0, -1, 0
	local function read_bits(width)
		local offset = (position // 32) * 4
		local shift = position % 32
		if offset ~= cached_offset then
			cached_offset, cached_value = offset, read32(address + offset)
		end
		local value = cached_value >> shift
		if shift + width > 32 then
			cached_offset, cached_value = offset + 4, read32(address + offset + 4)
			value = value | (cached_value << (32 - shift))
		end
		position = position + width
		return value & ((1 << width) - 1)
	end

	while position // 8 < dictionary_size - 1 do
		local length = read_bits(4)
		if length == 0 then break end
		local prefix, letters = nil, {}
		for _ = 1, length do
			local symbol = read_bits(6)
			if symbol < 10 and #letters == 0 then
				prefix = (prefix or 0) * 10 + symbol
			elseif symbol >= 10 and symbol <= 35 then
				letters[#letters + 1] = string.char(symbol + 55)
			else
				return nil
			end
		end
		prefix = prefix or #previous
		if prefix > #previous then return nil end
		local word = previous:sub(1, prefix) .. table.concat(letters)
		if #word < 3 or #word > 8 or word <= previous then return nil end
		count = count + 1
		words[word] = true
		previous = word
	end
	if count == 61223 then return words end
end

local function read_dictionary_csv()
	if not io or not io.open then return nil end
	local source = debug and debug.getinfo and debug.getinfo(1, "S").source or ""
	local directory = source:match("^@(.+[/\\])")
	local file = directory and io.open(directory .. "bookworm-words.csv", "r")
	file = file or io.open("bookworm-words.csv", "r")
	if not file then return nil end

	local words, count = {}, 0
	if (file:read("*l") or ""):match("^word,tiles%s*$") then
		for line in file:lines() do
			local word, tiles = line:match("^([A-Z]+),([3-8])%s*$")
			if not word then break end
			word = word:gsub("QU", "Q")
			if #word ~= tonumber(tiles) or words[word] then break end
			words[word] = true
			count = count + 1
		end
	end
	file:close()
	if count == 61223 then return words end
end

local verified_dictionary
local function check_dictionary(game)
	if verified_dictionary then return verified_dictionary end
	if game.dictionary_checked then return nil end
	game.dictionary_checked = true
	local address = find_dictionary(game)
	if address then verified_dictionary = decode_dictionary(address) end
	verified_dictionary = verified_dictionary or read_dictionary_csv()
	return verified_dictionary
end

local function highlighted_spellings(game, digits, mask, paths)
	local words, seen = {}, {}
	local function add(word, path_mask)
		if word and path_mask == mask and not seen[word] then
			seen[word] = true
			words[#words + 1] = word
		end
	end
	if paths then
		for _, path in ipairs(paths) do
			add(path.word, path.mask)
		end
	else
		for index = 0, 59 do
			local word, path_mask = path_word(game, index, #digits)
			if word and word:gsub("QU", "Q"):gsub(".", digit_for_letter) == digits then
				add(word, path_mask)
			end
		end
	end
	if not paths and #words > 1 then
		local dictionary = check_dictionary(game)
		if dictionary then
			local valid = {}
			for _, word in ipairs(words) do
				if dictionary[word:gsub("QU", "Q")] then valid[#valid + 1] = word end
			end
			if #valid > 0 then words = valid end
		end
	end
	table.sort(words)
	return words
end

local function candidate_steps(game, word)
	local candidates = game.candidates
	local count = read32(candidates + game.buffer_count)
	assert(count > 0 and count <= 60, "The keypad sequence has no valid word.")
	local coder = read8(candidates + game.buffer_coder)
	assert(coder <= 1, "Unrecognized candidate string encoding.")
	local bytes = game.object_at(candidates + game.buffer_value)
	local stride = coder + 1
	assert(bytes and read32(bytes + game.length) >= count * stride, "Could not read the valid candidates.")
	local first
	local indices = {}
	local selected = selected_index()
	for i = 0, count - 1 do
		local index = read8(bytes + game.header + i * stride)
		assert(index < 60, "Unexpected candidate path index.")
		indices[i] = index
		if index == selected then first = i end
	end
	assert(first, "The selection is not a valid candidate.")
	for steps = 0, count // 2 do
		if path_word(game, indices[(first + steps) % count]) == word then
			return "Pound", steps
		end
		if steps > 0 and path_word(game, indices[(first - steps) % count]) == word then
			return "Star", steps
		end
	end
	error("The requested spelling is not among the game's valid paths. Fire was not pressed.")
end

local function ready(game)
	local animation = tiles_left()
	if game.highlight then
		return animation == 0 and highlighted(game) ~= 0
	end
	local eat = game.base + game.eat
	return animation == 0 and read32(eat) == 0
		and read32(eat - 0x1BC) == 3   -- W: normal gameplay
		and read32(eat + 0x64) == 0xFFFFFFFF -- ae: no modal
		and read8(eat + 0xCD) == 0   -- h: no level transition
		and read32(eat - 0x168) > 0  -- bt: valid score preview
end

local function accepted_prefix(digits)
	local count = accepted_count()
	if count > #digits then return false end
	for i = 1, count do
		local slot = count_address + i * 8
		local mask = read32(slot) | (read32(slot + 4) << 32)
		if mask ~= key_masks[digits:sub(i, i)] then return false end
	end
	return true
end

local function tap_digit(buttons, digits, index)
	local key = digits:sub(index, index)
	record_frame(buttons, key)
	for _ = 2, accept_timeout do
		if accepted_count() >= index then break end
		record_frame(buttons)
	end
	return accepted_count() == index and accepted_prefix(digits)
end

local function first_key_frame(branch, start_frame, buttons, digits)
	for delay = 0, first_key_retry_frames do
		local frame = start_frame + delay
		if delay > 0 and not restore_checkpoint(frame - 1, "first")
			and not restore_checkpoint(start_frame, "start") then
			load_start(branch, start_frame)
		end
		local accepted = with_recording(function()
			while emu.framecount() < frame do
				record_frame(buttons)
			end
			if delay > 0 then save_checkpoint("first", false) end
			return accepted_count() == 0 and tap_digit(buttons, digits, 1)
		end)
		if accepted then
			forget_checkpoint("first")
			return frame
		end
	end
	load_start(branch, start_frame)
	error(("The first digit was not accepted at any offset from 0 to %d frames. The original input was restored.")
		:format(first_key_retry_frames), 0)
end

local function next_empty_selection(start_frame)
	local limit = start_frame + first_key_retry_frames
	if movie and type(movie.length) == "function" then
		local ok, length = pcall(movie.length)
		if ok and type(length) == "number" and length > 0 then
			limit = math.min(limit, length)
		end
	end
	for frame = start_frame, limit do
		assert(seek_movie(frame), ("TAStudio could not check frame %d for an empty selection."):format(frame))
		if accepted_count() == 0 then return frame end
	end
	error(("No empty word selection found from frame %d through frame %d."):format(start_frame, limit), 0)
end

local function submit_word(query, word, state)
	local digits = keypad_digits(word)
	local branch = find_branch(query)
	local start_frame = branch.frame
	if state ~= "" and state ~= "0" then
		assert(state:match("^%d+$"), "State frame must be a non-negative frame number.")
		start_frame = tonumber(state)
	end
	assert(start_frame >= branch.frame, "State frame must be at or after the branch's saved frame.")
	load_start(branch, start_frame)
	if accepted_count() ~= 0 then
		start_frame = next_empty_selection(start_frame)
--		print(("Starting at frame %d, where the word selection is empty."):format(start_frame))
	end
	if save_checkpoint("start", true) then
--		print(("Saved an input checkpoint at frame %d."):format(start_frame))
	else
		print("Lua savestate capture was unavailable. Using TAStudio seeks.")
	end
	local buttons = controller()
	local first_frame = first_key_frame(branch, start_frame, buttons, digits)
	local game = game_state()
	local timings = with_recording(function()
		local plan = {first_frame}
		for index = 2, #digits do
			local repeated = digits:sub(index, index) == digits:sub(index - 1, index - 1)
			if repeated and emu.framecount() == plan[index - 1] + 1 then
				record_frame(buttons)
			end
			plan[index] = emu.framecount()
			assert(tap_digit(buttons, digits, index),
				("Digit %d was not accepted. The movie contains the attempted input."):format(index))
		end
		return plan
	end)

	local final_plan_current = true
	local written_plan, written_until = timings, emu.framecount()
	local function replay(plan)
		final_plan_current = false
		local restart = written_until
		for i, frame in ipairs(plan) do
			if frame ~= written_plan[i] then
				restart = math.min(restart, frame, written_plan[i])
				break
			end
		end
		local saved = checkpoints.timing
		if saved and saved.frame > restart then
			forget_checkpoint("timing")
		end
		if not restore_checkpoint(restart, "timing") then
			if not restore_checkpoint(start_frame, "start") then
				load_start(branch, start_frame)
			end
			restart = start_frame
		end
		if restart ~= start_frame and not checkpoints.timing then
			save_checkpoint("timing", false)
		end
		written_plan, written_until = plan, restart
		return with_recording(function()
			local index = 1
			while plan[index] and plan[index] < restart do
				index = index + 1
			end
			local deadline = plan[#digits] + accept_timeout
			while emu.framecount() < deadline do
				local key
				if emu.framecount() == plan[index] then
					key = digits:sub(index, index)
					index = index + 1
				end
				record_frame(buttons, key)
				written_until = emu.framecount()
				if not accepted_prefix(digits) then return false end
				if accepted_count() == #digits and index > #digits then
					final_plan_current = true
					return true
				end
			end
			return false
		end)
	end

	local function try_earlier(first, last)
		local plan = {}
		for i, frame in ipairs(timings) do
			plan[i] = frame
		end
		for i = first, last do
			local gap = digits:sub(i, i) == digits:sub(i - 1, i - 1) and 2 or 1
			plan[i] = math.max(plan[i] - 1, plan[i - 1] + gap)
		end
		local changed = false
		for i = first, last do
			if plan[i] ~= timings[i] then changed = true end
		end
		if not changed then return end
		if replay(plan) then
			timings = plan
		elseif first < last then
			local middle = (first + last) // 2
			try_earlier(first, middle)
			try_earlier(middle + 1, last)
		end
	end

	try_earlier(2, #digits)
	if not final_plan_current then
		assert(replay(timings), "Could not restore the validated keypad timing.")
	end

	return with_recording(function()
		local held
		local function press(key, acknowledged)
			if held == key then record_frame(buttons) end
			record_frame(buttons, key)
			held = key
			for _ = 2, accept_timeout do
				if acknowledged() then return true end
				record_frame(buttons)
				held = nil
			end
			return acknowledged()
		end
		local paths = game.highlight and validated_paths(game, digits)
		if paths and #highlighted_spellings(game, digits, highlighted(game), paths) == 0 then
			paths = nil
		end
		local function requested_selection()
			local spelling = selected_spelling(game, digits)
			if spelling then return spelling == word end
			if game.highlight then
				local words = highlighted_spellings(game, digits, highlighted(game), paths)
				return #words == 1 and words[1] == word
			end
			return false
		end
		if game.highlight then
			local seen, observed = {}, {}
			local function selection_error(reason)
				error(("%s Requested %s (%s). %s: %s. Fire was not pressed."):format(
					reason, word, digits, paths and "Live validated highlights"
						or (verified_dictionary and "Dictionary-checked highlights" or "Unfiltered highlights"),
					table.concat(observed, " | ")), 0)
			end
			while not requested_selection() do
				local mask = highlighted(game)
				if mask == 0 then selection_error("The keypad sequence has no highlighted word.") end
				local spelling, index = selected_spelling(game, digits)
				local identity = index and ("index " .. index) or ("%014X"):format(mask)
				if seen[identity] then selection_error("The candidate cycle returned to a selection already checked.") end
				seen[identity] = true
				local words = spelling and {spelling} or highlighted_spellings(game, digits, mask, paths)
				observed[#observed + 1] = ("%s=%s"):format(identity,
					#words > 0 and table.concat(words, "/") or "(no matching spelling)")
				if not press("Pound", function()
					if highlighted(game) ~= mask then return true end
					local _, next_index = selected_spelling(game, digits)
					return index ~= nil and next_index ~= nil and next_index ~= index
				end) then
					selection_error("Cycling did not change the selected candidate.")
				end
			end
		else
			local direction, steps = candidate_steps(game, word)
			for _ = 1, steps do
				local previous = selected_index()
				assert(press(direction, function() return selected_index() ~= previous end),
					"The candidate did not change.")
			end
		end

		for _ = 1, readiness_timeout do
			if ready(game) then break end
			assert(accepted_count() == #digits, "The selection changed before Fire.")
			record_frame(buttons)
		end
		assert(ready(game), ("Bookworm did not become ready to submit (aN=%d, count=%d).")
			:format(tiles_left(), accepted_count()))
		assert(accepted_count() == #digits and requested_selection(),
			"The requested word is no longer selected. Fire was not pressed.")
		local frame = emu.framecount()
		local selected = selected_index()
		local mask = game.highlight and highlighted(game)
		local function submitted()
			return accepted_count() == 0 and tiles_left() > 0
		end

		assert(press("Fire", submitted),
			"Could not verify submission. Check the board and recorded Fire input.")
		local finish = emu.framecount()
		local accepted_frame = finish
		local earliest = math.max(start_frame, frame - fire_retry_frames)
		while earliest < frame and recorded_rows[earliest] == nil do
			earliest = earliest + 1
		end
		if earliest < frame then
			local baseline = {}
			for row = earliest, finish - 1 do baseline[row] = recorded_rows[row] end
			save_checkpoint("fire_finish", false)
			if seek_movie(earliest) then
				save_checkpoint("fire_trial", false)
				local function replay_fire(candidate)
					local accepted
					while emu.framecount() < finish do
						local row = emu.framecount()
						local key = row ~= frame and (baseline[row] or nil) or nil
						local before, before_count = tiles_left(), accepted_count()
						local matching_selection = not accepted and row >= candidate
							and not key and before_count == #digits and requested_selection()
							and selected_index() == selected and (not mask or highlighted(game) == mask)
						record_frame(buttons, key, row == candidate and "Fire" or nil)
						if not accepted and row >= candidate and before_count > 0 and submitted() then
							if not matching_selection or tiles_left() <= before then return nil end
							accepted = emu.framecount()
						end
					end
					return accepted
				end
				local chosen
				for candidate = earliest, frame - 1 do
					if candidate > earliest then
						assert(restore_checkpoint(earliest, "fire_trial"),
							"Could not rewind the Fire timing trial.")
					end
					local accepted = replay_fire(candidate)
					if accepted then
						chosen, accepted_frame = candidate, accepted
--						print(("Fire moved from row %d to %d. Submission observed at frame %d (baseline %d).")
--							:format(frame, chosen, accepted, finish))
						break
					end
				end
				if chosen then
					frame = chosen
				else
					assert(restore_checkpoint(earliest, "fire_trial"),
						"Could not rewind to restore the baseline Fire input.")
					accepted_frame = assert(replay_fire(frame), "Could not restore the validated Fire press.")
				end
			elseif emu.framecount() ~= finish then
				assert(restore_checkpoint(finish, "fire_finish"), "Could not return to the verified submission.")
			end
		end
		return ("Submitted %s. Update Branch to keep it")
			:format(word)
	end)
end

local window = forms.newform(228, 140, "Input word", function() closed = true end)
forms.label(window, "Branch", 12, 12, 62, 22)
local branch_box = forms.textbox(window, "1", 120, 22, nil, 82, 10)
forms.label(window, "Savestate", 12, 42, 72, 22)
local state_box = forms.textbox(window, "0", 120, 22, nil, 82, 40)
forms.label(window, "Word", 12, 72, 62, 22)
local word_box = forms.textbox(window, "", 120, 22, nil, 82, 70)

forms.button(window, "Submit word", function()
	if not working and not queued then
		local branch = trim(forms.gettext(branch_box))
		local word = trim(forms.gettext(word_box)):upper()
		local state = trim(forms.gettext(state_box))
		queued = function() return submit_word(branch, word, state) end
	end
end, 82, 102, 80, 25)

while not closed do
	if queued then
		local operation = queued
		queued = nil
		working = true
		client.pause()
		local ok, message = pcall(operation)
		client.pause()
		clear_checkpoints()
		print(ok and message or ("Stopped. " .. tostring(message)))
		working = false
	end
	emu.yield()
end
