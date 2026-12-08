local score_address = 0x020730C0
local visible_level_counter = 0x020730C4
local memory_domain = "Java Heap"
local output_path = "score_progression.txt"

local function read_score()
	return memory.read_u32_le(score_address, memory_domain)
end

local function read_level()
	return memory.read_u32_le(visible_level_counter, memory_domain)
end

local previous_score = read_score()

event.onframeend(function()
	local score = read_score()
	if score == previous_score then
		return
	end
	local current_level = read_level()
	local output = assert(io.open(output_path, "a"))
	local written, write_error = output:write(string.format("%d\t%d\t%d\n", emu.framecount(), current_level, score))
	local closed, close_error = output:close()
	assert(written, write_error)
	assert(closed, close_error)
	previous_score = score
end, "Bookworm score progression")

while true do
	emu.yield()
end
