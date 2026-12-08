#!/usr/bin/env python3
"""Rank immediate plays in English J2ME Bookworm."""
import argparse
import csv
from dataclasses import dataclass
from io import BytesIO
from math import isfinite
from pathlib import Path
from string import ascii_uppercase
from zipfile import BadZipFile, ZipFile

LETTERS = dict(zip(ascii_uppercase, (1, 4, 4, 3, 1, 5, 3, 5, 1, 8, 7, 2, 4,
                                     2, 1, 4, 7, 2, 1, 2, 2, 5, 6, 8, 6, 10)))
SINGLE_TAP_KEYS = str.maketrans({
    letter: str(key)
    for key, group in enumerate(("ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"), 2)
    for letter in group
})
GEMS = {"normal": 0, "green": 2, "gold": 4, "sapphire": 7, "diamond": 10, "fire": 0}
COLUMN_HEIGHTS = (7, 8, 7, 8, 7, 8, 7)
POSITIONS = tuple((row, col) for row in range(8) for col, height in
                  enumerate(COLUMN_HEIGHTS) if row < height)


@dataclass(frozen=True)
class Tile:
    letter: str
    kind: str = "normal"


@dataclass(frozen=True)
class Move:
    spelling: str
    path: tuple
    points: int
    fires: int

    @property
    def word(self):
        return self.spelling.replace("Q", "QU")

    @property
    def keypad(self):
        """One digit per tile in Single-Tap mode, including Qu."""
        return self.spelling.translate(SINGLE_TAP_KEYS)


def dictionary(data):
    """Read LSB-first front-coded records from the JAR's English /d."""
    alphabet = "0123456789" + ascii_uppercase
    position = 0

    def read(width):
        nonlocal position
        byte, shift = divmod(position, 8)
        position += width
        return (int.from_bytes(data[byte:byte + 2], "little") >> shift) & ((1 << width) - 1)

    words = set()
    previous = ""
    while position // 8 < len(data) - 1:
        count = read(4)
        if count == 0:
            # The game's loop can read a redundant zero-length record at EOF.
            if position // 8 >= len(data) - 1:
                break
            raise ValueError("Unexpected empty dictionary record")
        record = "".join(alphabet[read(6)] for _ in range(count))
        suffix = record.lstrip("0123456789")
        digits = record[:len(record) - len(suffix)]
        prefix_length = int(digits) if digits else len(previous)
        if prefix_length > len(previous):
            raise ValueError("Invalid dictionary prefix length")
        previous = previous[:prefix_length] + suffix
        if not (3 <= len(previous) <= 8 and previous.isalpha()):
            raise ValueError("Unexpected dictionary entry")
        words.add(previous)

    if len(words) != 61_223:
        raise ValueError(f"Expected 61223 English entries for this build, found {len(words)}")
    return words


def build_version(jar):
    manifest = dict(line.split(": ", 1) for line in
                    jar.read("META-INF/MANIFEST.MF").decode().splitlines() if ": " in line)
    version = manifest.get("MIDlet-Version")
    if manifest.get("MIDlet-Name") != "Bookworm" or version not in {"1.0.0", "4.5.18"}:
        raise ValueError("Expected the PopCap 1.0.0 or Electronic Arts 4.5.18 Bookworm JAR")
    return version


def export_dictionary(path, words):
    entries = sorted((word.replace("Q", "QU"), len(word)) for word in words)
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("word", "tiles"))
        writer.writerows(entries)


def neighbors(pos):
    row, col = pos
    # Odd zero-based columns are visually half a tile higher.
    diagonals = (row, row - 1 if col % 2 else row + 1)
    return ((row - 1, col), (row + 1, col),
            *((r, c) for c in (col - 1, col + 1) for r in diagonals))


def points(level, letters, length, gems, bonus=0):
    return 10 * (level + letters) * (length + gems) + bonus


def iter_moves(board, words, level, bonus_word="", bonus_count=0):
    """Yield every dictionary word and legal tile path with its immediate reward."""
    prefixes = {word[:n] for word in words for n in range(1, len(word) + 1)}
    positions = tuple(board)
    ids = {pos: i for i, pos in enumerate(positions)}
    links = [tuple(ids[n] for n in neighbors(pos) if n in ids) for pos in positions]
    tiles = tuple(board.values())

    def visit(index, seen, text, path, letters, gems, fires):
        tile = tiles[index]
        text += tile.letter
        if text not in prefixes:
            return

        seen |= 1 << index
        path = (*path, positions[index])
        letters += LETTERS[tile.letter]
        gems += GEMS[tile.kind]
        fires += tile.kind == "fire"
        if text in words:
            bonus = 1000 * bonus_count if level >= 3 and text == bonus_word else 0
            yield Move(text, path, points(level, letters, len(path), gems, bonus), fires)

        if len(path) < 8:
            for neighbor in links[index]:
                if not seen & (1 << neighbor):
                    yield from visit(neighbor, seen, text, path, letters, gems, fires)

    for index in range(len(positions)):
        yield from visit(index, 0, "", (), 0, 0, 0)


def solve(board, words, level, bonus_word="", bonus_count=0, *,
          required=(), excluded=(), turn_frames=None, min_tiles=3):
    def rank(move):
        if turn_frames is not None:
            return -move.points / turn_frames(move), -move.points, -move.fires, move.word, move.path
        return -move.points, -move.fires, move.word, move.path

    highest = {}
    for move in iter_moves(board, words, level, bonus_word, bonus_count):
        if len(move.path) < min_tiles:
            continue
        if not all(pos in move.path for pos in required) or any(pos in move.path for pos in excluded):
            continue
        previous = highest.get(move.spelling)
        if previous is None or rank(move) < rank(previous):
            highest[move.spelling] = move

    return sorted(highest.values(), key=rank)


def fire_targets(board):
    """Return pairs of burning tiles and their potential melt targets, before gravity."""
    for (row, col), tile in board.items():
        below = (row + 1, col)
        if tile.kind == "fire" and below in board and board[below].kind != "fire":
            yield (row, col), below


def exposed_fire_targets(pairs, played):
    return (below for fire, below in pairs if fire not in played and below not in played)


def bonus_setup(board, words, level, bonus_spelling, *, required=(), excluded=()):
    """Find the highest-scoring opener with a bonus path among the surviving tiles."""
    if bonus_spelling not in words:
        return None

    targets = tuple(fire_targets(board))
    required = set(required) | {
        (height - 1, col) for col, height in enumerate(COLUMN_HEIGHTS)
        if board[height - 1, col].kind == "fire"
    }
    best = None
    for move in iter_moves(board, words, level):
        if not all(pos in move.path for pos in required) or any(pos in move.path for pos in excluded):
            continue
        if best is not None and move.points <= best[0].points:
            continue
        removed = set(move.path)
        exposed = set(exposed_fire_targets(targets, removed))
        # A gem's remaining heat resistance is hidden. Keep only positions that
        # agree whether exposed gems melt or survive.
        uncertain = {pos for pos in exposed if board[pos].kind != "normal"}
        removed |= exposed - uncertain
        fallen = {}
        must_clear = set()
        for col, height in enumerate(COLUMN_HEIGHTS):
            survivors = [(row, col) for row in range(height) if (row, col) not in removed]
            last_uncertain = max((row for row, c in uncertain if c == col), default=-1)
            for row, original in enumerate(survivors, height - len(survivors)):
                if original[0] > last_uncertain:
                    fallen[row, col] = board[original]
            # If every exposed gem melts, a fire may land at the bottom.
            bottom = next((pos for pos in reversed(survivors) if pos not in uncertain), None)
            if bottom is not None and board[bottom].kind == "fire":
                must_clear.add((height - 1, col))
        follow_up = next((result for result in iter_moves(fallen, {bonus_spelling}, level)
                          if must_clear.issubset(result.path)), None)
        if follow_up is not None:
            best = move, follow_up
    return best


def tile_letter(text):
    text = text.upper()
    if text == "QU":
        return "Q"
    if text not in LETTERS:
        raise ValueError(f"Invalid tile letter {text!r}")
    return text


def read_columns(path):
    """Read seven top-down columns. Tile tokens may have a :kind suffix."""
    columns = [line.split("#", 1)[0].split() for line in path.read_text().splitlines()]
    columns = [tokens for tokens in columns if tokens]
    if tuple(map(len, columns)) != COLUMN_HEIGHTS:
        raise ValueError("Expected seven columns with 7, 8, 7, 8, 7, 8, 7 tile tokens")

    board = {}
    for col, tokens in enumerate(columns):
        for row, token in enumerate(tokens):
            letter, sep, kind = token.partition(":")
            if sep and kind not in GEMS:
                raise ValueError(f"Unknown tile kind {kind!r}")
            board[row, col] = Tile(tile_letter(letter), kind if sep else "normal")
    return board


def read_atlas(jar, image_module, size):
    graphics = jar.read("i")
    signature = b"\x89PNG\r\n\x1a\n"
    position = 0
    while (start := graphics.find(signature, position)) != -1:
        position = graphics.index(b"IEND", start) + 8
        width = int.from_bytes(graphics[start + 16:start + 20], "big")
        height = int.from_bytes(graphics[start + 20:start + 24], "big")
        if (width, height) == size:
            return image_module.open(BytesIO(graphics[start:position])).convert("RGBA")
    raise ValueError("Font atlas missing from the JAR")


def font_records(jar):
    font_table = BytesIO(jar.read("f"))

    def number(width):
        return int.from_bytes(font_table.read(width), "big")

    def read_utf():
        return font_table.read(number(2)).replace(b"\xc0\x80", b"\x00").decode()

    for _ in range(number(1)):
        sprite, height = number(2), number(1)
        number(1)  # Capitalization flag.
        yield sprite, height, read_utf(), read_utf()


def read_font(jar, image_module):
    """Load the tile font from the game without shipping any game assets."""
    atlas = read_atlas(jar, image_module, (309, 15))
    for sprite, height, metrics, ranges in font_records(jar):
        if sprite in {165, 170} and height == 15 and ranges == "AZ":
            break
    else:
        raise ValueError("Tile font metrics missing from the JAR")

    templates = {}
    for index, letter in enumerate(ascii_uppercase):
        x, y, width = map(ord, metrics[index * 3:index * 3 + 3])
        glyph = atlas.crop((x, y, x + width, y + height))
        canvas = image_module.new("L", (26, 26))
        mask = glyph.getchannel("R").point(lambda value: 255 if value < 140 else 0)
        canvas.paste(mask, (13 - width // 2, 13 - height // 2))
        templates[letter] = canvas.crop((4, 5, 23, 21))
    return templates


def default_grid(width, height, version):
    if version == "1.0.0":
        # A game-only capture has the 240×320 viewport's aspect ratio.
        if abs(width / height - 240 / 320) < 0.02:
            return (29 * width / 240, 36 * height / 320, 26 * width / 240, 26 * height / 320)
        # Chimera window in the supplied capture, including decorations.
        return (58 * width / 482, 131 * height / 722, 52 * width / 482, 52 * height / 722)
    return (69 * width / 593, 93 * height / 801, 65 * width / 593, 65 * height / 801)


def yellow_mask(image, image_module):
    channels = iter(image.convert("RGBA").tobytes())
    pixels = bytes(255 if alpha >= 128 and red >= 130 and green >= 95 and green - blue >= 65
                   else 0 for red, green, blue, alpha in zip(channels, channels, channels, channels))
    return image_module.frombytes("L", image.size, pixels)


def read_level(path, jar, grid, version):
    from PIL import Image, ImageChops

    _, height, metrics, ranges = list(font_records(jar))[1]
    atlas = read_atlas(jar, Image, (221 if version == "1.0.0" else 229, 51))
    alphabet = "".join(chr(code) for start, end in zip(ranges[::2], ranges[1::2])
                       for code in range(ord(start), ord(end) + 1))
    glyphs = {}
    for character in "LEV0123456789":
        offset = 3 * alphabet.index(character)
        x, y, width = map(ord, metrics[offset:offset + 3])
        mask = yellow_mask(atlas.crop((x, y, x + width, y + height)), Image)
        glyphs[character] = mask.crop(mask.getbbox())

    with Image.open(path) as source:
        left, top, width, height = grid or default_grid(*source.size, version)
        x, y = left + 2.55 * width, top + 8.53 * height
        bounds = (x, y, x + 106 * width / 26, y + 23 * height / 26)
        if bounds[2] > source.width or bounds[3] > source.height:
            raise ValueError("The screenshot must include the LEVEL display below the board")
        hud = source.convert("RGB").resize((212, 46), Image.Resampling.BICUBIC, box=bounds)
    mask = yellow_mask(hud, Image)
    pieces = []
    start = None
    for x in range(mask.width + 1):
        ink = x < mask.width and mask.crop((x, 0, x + 1, mask.height)).getbbox()
        if ink and start is None:
            start = x
        elif not ink and start is not None:
            piece = mask.crop((start, 0, x, mask.height))
            pieces.append(piece.crop(piece.getbbox()))
            start = None

    display = ""
    for index, piece in enumerate(pieces):
        choices = "LEV" if index < 5 else "0123456789"
        scores = []
        for character in choices:
            glyph = glyphs[character]
            diff = ImageChops.difference(piece.resize((12, 14)), glyph.resize((12, 14)))
            error = sum(diff.tobytes()) / (255 * 12 * 14)
            error += 0.035 * abs(piece.width / 2 - glyph.width) + 0.015 * abs(piece.height / 2 - glyph.height)
            scores.append((error, character))
        scores.sort()
        if scores[0][0] > 0.29 or scores[1][0] - scores[0][0] < 0.025:
            break
        display += scores[0][1]
    if len(display) != len(pieces) or not display.startswith("LEVEL") or not display[5:].isdigit() or int(display[5:]) < 1:
        raise ValueError("Could not read the LEVEL display. Capture the full gameplay screen with the selection cleared.")
    return int(display[5:])


def tile_face(crop, below_fire=False):
    """Classify the inset face, where the cursor outline and value dot have little coverage."""
    channels = iter(crop.tobytes())
    pixels = tuple(zip(channels, channels, channels))
    plain = sum(max(abs(red - 197), abs(green - 167), abs(blue - 106)) <= 18
                for red, green, blue in pixels)
    if plain >= 0.30 * len(pixels):
        return "normal"

    flame = sum(red >= 175 and red - green >= 75 and red - blue >= 75
                for red, green, blue in pixels)
    if flame >= 0.40 * len(pixels):
        return "fire"
    if below_fire:
        heated = sum(red >= 140 and 40 <= red - green <= 100 and 40 <= green <= 157
                     for red, green, blue in pixels)
        if heated >= 0.50 * len(pixels):
            return "normal"

    green_face = sum(green >= 120 and green - red >= 65 and green - blue >= 65
                     for red, green, blue in pixels)
    if green_face >= 0.30 * len(pixels):
        return "green"

    gold = sum(red >= 185 and green >= 170 and blue <= 90 and green - blue >= 100
               for red, green, blue in pixels)
    if gold >= 0.20 * len(pixels):
        return "gold"

    sapphire = sum(blue >= 150 and green >= 115 and blue - red >= 65 and green - red >= 45
                   for red, green, blue in pixels)
    if sapphire >= 0.25 * len(pixels):
        return "sapphire"

    # Diamond faces have cool gray midtones even around their white highlights.
    diamond = sum(120 <= red <= 230 and 5 <= blue - red <= 35
                  and abs(green - red) <= 25 and abs(blue - green) <= 28
                  for red, green, blue in pixels)
    if diamond >= 0.25 * len(pixels):
        return "diamond"
    return None


def glyph_error(mask, template, image_chops, visible):
    error = image_chops.difference(mask, template)
    if visible is not None:
        error = image_chops.multiply(error, visible)
    return error.histogram()[255]


def read_screenshot(path, jar, grid, version=None):
    try:
        from PIL import Image, ImageChops
    except ImportError as exc:
        raise ValueError("Screenshot input requires Pillow. Install Ubuntu's python3-pil package.") from exc

    templates = read_font(jar, Image)
    with Image.open(path) as source:
        screenshot = source.convert("RGB")
    if grid is None:
        grid = default_grid(*screenshot.size, version or build_version(jar))
    left, top, tile_width, tile_height = grid
    if (not all(map(isfinite, grid)) or left < 0 or top < 0
            or min(tile_width, tile_height) < 20
            or left + 7 * tile_width > screenshot.width
            or top + 8 * tile_height > screenshot.height):
        raise ValueError("The screenshot grid must fit the image and tiles must be at least 20 px")

    board = {}
    uncertain = []
    special = []
    for row, col in POSITIONS:
        x = left + col * tile_width
        y = top + (row + (0.5 if col % 2 == 0 else 0)) * tile_height
        tile = screenshot.resize((26, 26), Image.Resampling.BOX,
                                 box=(x, y, x + tile_width, y + tile_height))
        crop = tile.crop((4, 5, 23, 21))
        above = board.get((row - 1, col))
        kind = tile_face(crop, below_fire=above is not None and above.kind == "fire")
        gray = crop.convert("L")
        background = sorted(gray.tobytes())[int(gray.width * gray.height * 0.75)]
        # Match burning glyphs at two contrasts. The flame shading can resemble
        # ink, while a faint stroke can disappear at the stricter threshold.
        contrast = {"green": (0.80,), "fire": (0.55, 0.78)}.get(kind, (0.66,))
        masks = [gray.point(lambda value: 255 if value < background * ratio else 0)
                 for ratio in contrast]
        visible = None
        if col == 0 and row >= 5 and kind is not None and kind != "green":
            # Lex can cover the left edge of the bottom two tiles in column A.
            visible = Image.new("L", crop.size, 255)
            for inset_y in range(crop.height):
                for inset_x in range(5):
                    red, green, blue = crop.getpixel((inset_x, inset_y))
                    if green <= red + 15 or green <= blue + 20:
                        break
                    visible.putpixel((inset_x, inset_y), 0)
        # Compare glyph masks with a one-pixel tolerance for crop/scale rounding.
        scores = []
        for letter, template in templates.items():
            shifts = [ImageChops.offset(template, dx, dy)
                      for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
            error = sum(min(glyph_error(mask, shifted, ImageChops, visible) for shifted in shifts)
                        for mask in masks) / len(masks)
            scores.append((error, letter))
        scores.sort()
        error, letter = scores[0]
        if error > 45 or scores[1][0] - error < 5:
            uncertain.append((row, col))
        if kind is None:
            special.append((row, col))
        board[row, col] = Tile(letter, kind or "normal")
    return board, uncertain, special


def coordinate(pos):
    row, col = pos
    return f"{chr(65 + col)}{row + 1}"


def parse_coordinate(text):
    name = text.upper()
    if len(name) == 2 and name[0] in "ABCDEFG" and name[1] in "12345678":
        pos = (int(name[1]) - 1, ord(name[0]) - 65)
        if pos in POSITIONS:
            return pos
    raise argparse.ArgumentTypeError(f"Invalid tile coordinate {text!r}")


def parse_coordinate_range(text):
    if not (text.startswith("[") and text.endswith("]")):
        return (parse_coordinate(text),)
    selection = text[1:-1].upper()
    if len(selection) == 1 and selection in ascii_uppercase[:len(COLUMN_HEIGHTS)]:
        col = ascii_uppercase.index(selection)
        return tuple((row, col) for row in range(COLUMN_HEIGHTS[col]))
    start, separator, end = selection.partition(":")
    if not separator:
        raise argparse.ArgumentTypeError(f"Expected a column like [A] or a range like [A1:A7], got {text!r}")
    first_row, col = parse_coordinate(start)
    last_row, end_col = parse_coordinate(end)
    if col != end_col or first_row > last_row:
        raise argparse.ArgumentTypeError(
            f"Range {text!r} must use one column and list the lower row number first"
        )
    return tuple((row, col) for row in range(first_row, last_row + 1))


def parse_override(text):
    try:
        name, value = text.upper().split("=", 1)
        pos = parse_coordinate(name)
        letter, sep, suffix = value.partition(":")
        kind = suffix.lower() if sep else "normal"
        if kind not in GEMS:
            raise ValueError
        return pos, Tile(tile_letter(letter), kind)
    except (ValueError, argparse.ArgumentTypeError) as exc:
        raise argparse.ArgumentTypeError("Use COORD=LETTER[:kind], such as B2=Qu:gold") from exc


def format_board(board):
    columns = []
    for col, height in enumerate(COLUMN_HEIGHTS):
        tokens = []
        for row in range(height):
            tile = board[row, col]
            token = "Qu" if tile.letter == "Q" else tile.letter
            tokens.append(token if tile.kind == "normal" else f"{token}:{tile.kind}")
        columns.append(f"{' '.join(tokens)}  # {chr(65 + col)}")
    return "\n".join(columns)


def print_speed_table(moves, limit, sample_tiles, sample_frames, frames_per_tile, frames):
    print(f"Timing model uses {sample_frames} frames at {sample_tiles} tiles "
          f"and {frames_per_tile} frames per additional tile.")
    print(f"{'Word':<10}  {'Points':>6}  {'Tiles':>5}  {'Est. frames':>11}  "
          f"{'Est. pts/frame':>14}  {'Keys':<8}  Path")
    for move in moves[:limit]:
        turn_frames = frames(move)
        path = " ".join(map(coordinate, move.path))
        print(f"{move.word:<10}  {move.points:>6,}  {len(move.path):>5}  "
              f"{turn_frames:>11}  {move.points / turn_frames:>14.2f}  "
              f"{move.keypad:<8}  {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jar", type=Path, help="English Bookworm JAR (1.0.0 or 4.5.18)")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--image", type=Path, help="screenshot of gameplay")
    source.add_argument("--columns", type=Path, help="text file with one top-down column per line")
    source.add_argument("--export-dictionary", type=Path, metavar="CSV",
                        help="write the complete dictionary to a CSV and exit")
    parser.add_argument("--grid", type=float, nargs=4, metavar=("X", "Y", "W", "H"),
                        help="left edge, top of column B, tile width and tile height in pixels")
    parser.add_argument("--tile", type=parse_override, action="append", default=[],
                        help="set a tile's letter and optionally its kind, e.g. B2=Qu:gold")
    parser.add_argument("--include", type=parse_coordinate_range, nargs="+", action="extend", default=[],
                        metavar="COORD", help="require every listed tile (e.g. A1, '[A1:A7]', or '[A]')")
    parser.add_argument("--exclude", type=parse_coordinate_range, nargs="+", action="extend", default=[],
                        metavar="COORD", help="reject plays that use any listed tile (e.g. A1, '[A1:A7]', or '[A]')")
    parser.add_argument("--bonus", type=str.upper, default="", help="current displayed bonus word")
    parser.add_argument("--bonus-count", type=int,
                        help="number of bonus words already completed")
    parser.add_argument("--top", type=int, default=10, help="number of unique words per table")
    parser.add_argument("--minlength", type=int, choices=range(3, 9), metavar="TILES",
                        help="show only currently playable words using at least this many tiles (3–8)")
    parser.add_argument("--rank", choices=("both", "points", "speed"), default="both",
                        help="show both tables, points only, or estimated points per frame only")
    parser.add_argument("--timing-sample", type=int, nargs=2, metavar=("TILES", "FRAMES"),
                        default=(7, 221), help="measured full-turn timing for speed mode (default: 7 221)")
    parser.add_argument("--frames-per-tile", type=int, default=20,
                        help="estimated change in turn frames per added tile (default: 20)")
    parser.add_argument("--melt-frames", type=int, default=90,
                        help="extra frames for a Classic-mode melt cycle (default: 90)")
    parser.add_argument("--show-board", action="store_true", help="print the recognized columns")
    args = parser.parse_args()
    if args.export_dictionary:
        try:
            with ZipFile(args.jar) as jar:
                build_version(jar)
                words = dictionary(jar.read("d"))
            export_dictionary(args.export_dictionary, words)
        except (OSError, ValueError, BadZipFile, KeyError, IndexError) as exc:
            parser.error(str(exc))
        return
    if args.top < 1 or (args.bonus_count is not None and args.bonus_count < 0):
        parser.error("top must be positive, and bonus count must be nonnegative")
    if args.grid and not args.image:
        parser.error("--grid requires --image")
    included = {pos for group in args.include for pos in group}
    excluded = {pos for group in args.exclude for pos in group}
    if included & excluded:
        parser.error("a tile cannot be both included and excluded")
    sample_tiles, sample_frames = args.timing_sample
    show_speed = args.rank != "points"
    if show_speed:
        if not 3 <= sample_tiles <= 8 or sample_frames < 1:
            parser.error("--timing-sample requires 3 to 8 tiles and a positive frame count")
        if args.frames_per_tile < 0:
            parser.error("--frames-per-tile must be nonnegative")
        if args.melt_frames < 0:
            parser.error("--melt-frames must be nonnegative")
        if sample_frames - args.frames_per_tile * (sample_tiles - 3) < 1:
            parser.error("the timing model must estimate at least one frame for a three-tile word")

    try:
        overrides = dict(args.tile)
        with ZipFile(args.jar) as jar:
            version = build_version(jar)
            words = dictionary(jar.read("d"))
            if args.image:
                board, uncertain, special = read_screenshot(args.image, jar, args.grid, version)
            else:
                board, uncertain, special = read_columns(args.columns), [], []
        board.update(overrides)
        if args.show_board:
            print(format_board(board), end="\n\n")
        problems = set(uncertain + special) - overrides.keys()
        if problems:
            details = ", ".join(f"{coordinate(pos)} ({board[pos].letter})" for pos in sorted(problems))
            raise ValueError(f"Check these letters or tile colors and supply --tile overrides: {details}")

        if args.image:
            with ZipFile(args.jar) as jar:
                level = read_level(args.image, jar, args.grid, version)
        else:
            level = next((int(line.split(":", 1)[1]) for line in args.columns.read_text().splitlines()
                          if line.lower().startswith("# level:")), 1)
            if level < 1:
                raise ValueError("The board file's # level: value must be positive")
        if level >= 3 and not args.bonus:
            raise ValueError("supply the current --bonus at level 3 or higher, or use --bonus none")
        if level >= 3 and args.bonus != "NONE" and args.bonus_count is None:
            raise ValueError("supply --bonus-count when a bonus word is active")

        bonus_index = (args.bonus_count or 0) + (version == "1.0.0")
        bonus_spelling = "" if args.bonus == "NONE" else args.bonus.replace("QU", "Q")
        fires = {pos for pos, tile in board.items() if tile.kind == "fire"}
        bottom_fires = {pos for pos in fires if pos[0] == COLUMN_HEIGHTS[pos[1]] - 1}
        melt_pairs = tuple(fire_targets(board))

        def turn_frames(move):
            base = sample_frames + args.frames_per_tile * (len(move.path) - sample_tiles)
            has_exposed_target = next(exposed_fire_targets(melt_pairs, set(move.path)), None) is not None
            return base + (args.melt_frames if has_exposed_target else 0)

        required = included | bottom_fires
        min_tiles = args.minlength if args.minlength is not None else 3
        moves = solve(board, words, level, bonus_spelling, bonus_index,
                      required=required, excluded=excluded, min_tiles=min_tiles)
    except (OSError, ValueError, BadZipFile, KeyError, IndexError) as exc:
        parser.error(str(exc))

    if not moves:
        if args.minlength is not None:
            print(f"No playable word uses at least {min_tiles} tiles with the current filters.")
        elif included or excluded:
            print("No word matches the tile filters and bottom-row fire requirements.")
        else:
            print("No word clears all bottom-row fires." if bottom_fires else "No word found.")
        return
    if args.rank != "speed":
        if args.rank == "both":
            print("Best by points:")
        for move in moves[:args.top]:
            trail = " ".join(map(coordinate, move.path))
            print(f"{move.points:>6,}  {move.word:<10}  {move.keypad:<8}  {trail}")
    if show_speed:
        if args.rank == "both":
            print("\nBest by speed:")
        if melt_pairs:
            print(f"Adds {args.melt_frames} frames if a surviving fire still has an unplayed, "
                  "non-burning tile directly beneath it.")
        speed_moves = solve(board, words, level, bonus_spelling, bonus_index,
                            required=required, excluded=excluded, turn_frames=turn_frames,
                            min_tiles=min_tiles)
        print_speed_table(speed_moves, args.top, sample_tiles, sample_frames,
                          args.frames_per_tile, turn_frames)
    if level >= 3 and bonus_spelling:
        bonus_move = next((move for move in moves if move.spelling == bonus_spelling), None)
        if bonus_move is not None:
            print(f"\nBONUS WORD AVAILABLE  {bonus_move.word}  {bonus_move.keypad}  "
                  f"{bonus_move.points:,} points")
        elif args.minlength is None and not (
                (included or excluded) and next(iter_moves(board, {bonus_spelling}, level), None)):
            setup = bonus_setup(board, words, level, bonus_spelling, required=required, excluded=excluded)
            if setup is not None:
                opener, follow_up = setup
                first_path = " ".join(map(coordinate, opener.path))
                next_path = " ".join(map(coordinate, follow_up.path))
                print(f"\nBONUS WORD SETUP  {opener.word}  {opener.keypad}  ({first_path})"
                      f" → {follow_up.word}  {follow_up.keypad}  ({next_path})")


if __name__ == "__main__":
    main()
