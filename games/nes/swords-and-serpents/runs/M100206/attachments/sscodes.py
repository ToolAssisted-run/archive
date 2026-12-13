"""Encoder and decoder for Swords and Serpents (U) passwords.

The game saves a party as five passwords ("codes"): one character code per hero and one
game code for the party as a whole. This module turns hero and party data into those codes
and back, exactly as the game does it, so codes can be made for any party.

Where the rules come from (PRG bank 4 of the US ROM):
    character code: shown by $A51C, read back by $AB6C
    game code:      shown by $A6B6, read back by $A8DB
    bit buffer:     RAM $0300-$030F, pushed by $AF50 and popped by $AF87

How a code is built:
    1. Each field is XORed with a key made from the party's names, then pushed into a
       128-bit buffer, a few bits at a time (see BitBuffer).
    2. A 3-bit checksum (sum of the buffer's 16 bytes, XOR the key) is pushed last.
    3. The buffer is read out 5 bits at a time; each 5-bit value is one letter of ALPHABET.
Decoding runs the same steps backwards: fields come out in the reverse order.

Run this file to check it against codes the game itself showed, and to print the codes
used in the LEVEL 144 run.
"""

from __future__ import annotations

import sys
from typing import Iterable, Optional

# ---------------------------------------------------------------------------------------
# Letters and buffer
# ---------------------------------------------------------------------------------------

# The 32 letters a code can use, in value order (ROM $A695). There is no 0, 1, 5, 8 or D.
ALPHABET = "?234679ABCEFGHIJKLMNOPQRSTUVWXYZ"
ALPHA = ALPHABET                    # old name, kept for scripts that import it

BITS_PER_LETTER = 5                 # 2 ** 5 = 32 letters
BUFFER_BITS = 128                   # the buffer at $0300-$030F is 16 bytes
BUFFER_BYTES = BUFFER_BITS // 8
BYTE_MASK = 0xFF

# Every code ends with a checksum of this many bits.
CHECKSUM_BITS = 3
CHECKSUM_MASK = (1 << CHECKSUM_BITS) - 1

# Names are padded or cut to this length before their key is made.
NAME_LENGTH = 6

# ---------------------------------------------------------------------------------------
# Character code fields, in the order they are pushed
# ---------------------------------------------------------------------------------------

CLASS_BITS = 2                      # record +$0B
CLASS_CASTER = 0                    # can learn spells
CLASS_FIGHTER = 1
CLASS_THIEF = 2                     # can land a 255-damage critical hit
CLASS_MASK = (1 << CLASS_BITS) - 1

ITEM_BITS = 7                       # item id (6 bits) plus the equipped flag
ITEM_ID_MASK = 0x3F                 # item ids 0-63
ITEM_EQUIPPED_FLAG = 0x40           # set in the code when the item is equipped
ITEM_FIELD_MASK = (1 << ITEM_BITS) - 1
ITEM_COUNT_BITS = 3                 # 0-7 items; the record only has 6 slots
ITEM_COUNT_MASK = (1 << ITEM_COUNT_BITS) - 1
MAX_ITEMS = 6

LIFE_BITS = 5                       # maximum life, record +$15 (0-31)
LIFE_MASK = (1 << LIFE_BITS) - 1
MAX_LIFE = LIFE_MASK

STAT_BITS = 5                       # record +$06, +$07, +$08 (agility is +$08)
STAT_MASK = (1 << STAT_BITS) - 1
MAX_STAT = 20                       # the game refuses a code with a stat above 20
STAT_KEYS = ("st6", "st7", "st8")   # decoded in this order (reverse of pushing)

# ---------------------------------------------------------------------------------------
# Game code fields, in the order they are pushed
# ---------------------------------------------------------------------------------------

GOLD_BITS = 8                       # RAM $9C
GOLD_HIGH_BITS = 6                  # RAM $9D
REGION_BITS = 2                     # which start point to load (see REGIONS)
LEVEL_BITS = 5                      # RAM $A0, the party's level
FLAG_BITS = 1                       # each fixed fight and each lock flag is one bit
SPELL_LOW_BITS = 6                  # spell mask low byte, top 6 bits (the bottom two
SPELL_LOW_SHIFT = 2                 #   spells, HEAL and FLASH FIRE, are always known)
SPELL_LOW_ALWAYS = (1 << SPELL_LOW_SHIFT) - 1
SPELL_HIGH_BITS = 8                 # spell mask high byte
SPELL_MASK_FULL = 0xFFFF

FLOOR_PARITY_MASK = 1               # each fight bit is XORed with its floor's lowest bit

# Item ids the code screen refuses (ROM $AF33): ROPE, SHOVEL and the undefined ids.
BANNED = frozenset({0x26, 0x2E, 0x2F, 0x30, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39, 0x3D, 0x3E, 0x3F})

# Item names by id (bank 6 item table at $8000, 22 bytes per item).
ITEMS = [
    "JEWEL", "SWORD", "DAGGER", "BROADSWORD", "AXE", "STAFF", "LEATHER", "SHIELD", "HALBERD",
    "PLUS 2 SWORD", "LONG SWORD", "GREAT SWORD", "GREAT AXE", "WIZARDS WAND", "SCALE", "HELMET",
    "RUBY GLASSES", "PLUS 2 SWORD(b)", "HORSESHOE", "GOLD KEY", "MIRROR SHLD", "SILVER SWORD",
    "RED STAFF", "DEATH DAGGER", "SILVER HELM", "CHAIN", "GLOW CLOAK", "GLOW SWORD", "MAGE STAFF",
    "PLATE", "MAGE CLOAK", "RUBY RING", "RUBY SHIELD", "RUBY HELMET", "MITHRIL CHN.", "BRASS KEY",
    "RUBY CROWN", "BLOOD DAGGER", "ROPE", "SPELL STAFF", "QUICKBLADE", "PLUS 3 SWORD", "MITHRIL SHLD",
    "CRUSH MACE", "MAGIC PLATE", "MAGE RING", "UNDEFINED", "UNDEFINED", "SHOVEL", "FIRE SWORD",
    "FIRE SHIELD", "RUBY SWORD", "UNDEFINED", "UNDEFINED", "UNDEFINED", "UNDEFINED", "UNDEFINED",
    "UNDEFINED", "BLK CRYSTAL", "RUBY AMULET", "PLUS 1 SWORD",
]

# Spell names by bit of the 16-bit spell mask.
SPELLS = [
    "HEAL", "FLASH FIRE", "STING", "SHIELD", "DEADEYE", "DEATH MIST", "STRENGTH", "PASSWALL",
    "THUNDER", "VIPER", "PHALANX", "STUN", "MAJOR HEAL", "FLIGHT", "REGENERATE", "CRYSTALLIZE",
]

# Fixed-fight squares a game code stores (ROM $A870), as (floor index, x, y). The floor index
# is the level shown on screen minus 1. The last three are not real fixed fights (they are
# missing from the list at bank 3 $BA7E), so their bits do nothing.
FLOOR_13_BLOCK = [(6, 0), (7, 0), (8, 0), (9, 0), (6, 1), (7, 1), (8, 1), (9, 1),
                  (6, 14), (7, 14), (8, 14), (9, 14), (6, 15), (7, 15), (8, 15), (9, 15)]
CODE_FIGHTS = ([(0, 14, 14), (1, 11, 13), (4, 1, 8), (6, 5, 14), (6, 1, 9), (8, 8, 9), (10, 4, 11)]
               + [(12, x, y) for (x, y) in FLOOR_13_BLOCK]
               + [(13, 15, 0), (13, 1, 4), (15, 8, 8)])

# Start points (ROM $A8A5), as (floor index, x, y). Region 3 is an unused entry: floor index
# $14 does not exist, and that floor reads its event list from RAM.
REGIONS = [(0, 9, 9), (4, 14, 14), (9, 5, 10), (0x14, 2, 7)]
REGION_UNUSED = 3

# ---------------------------------------------------------------------------------------
# The bit buffer
# ---------------------------------------------------------------------------------------


class BitBuffer:
    """The game's 128-bit buffer, used as a stack.

    push() shifts bits in at bit 0, lowest bit of the value first; pop() takes bits back out
    from bit 0, so a value comes out in the same bit order it went in.
    """

    def __init__(self) -> None:
        self.value = 0      # the 128 bits, as one integer
        self.count = 0      # how many bits are in the buffer

    def push(self, field: int, width: int) -> None:
        """Push the low `width` bits of `field`."""
        full = (1 << BUFFER_BITS) - 1
        for bit in range(width):
            self.value = ((self.value << 1) | ((field >> bit) & 1)) & full
            self.count += 1

    def pop(self, width: int) -> int:
        """Pop `width` bits and return them as a number."""
        field = 0
        for _ in range(width):
            field = (field << 1) | (self.value & 1)
            self.value >>= 1
            self.count -= 1
        return field

    def byte_sum(self) -> int:
        """Sum of the buffer's 16 bytes, modulo 256 (the base of the checksum)."""
        return sum((self.value >> (8 * i)) & BYTE_MASK for i in range(BUFFER_BYTES)) & BYTE_MASK

    def to_text(self) -> str:
        """Read the whole buffer out as letters (this empties it)."""
        letters = []
        # The game reads one letter more than whole letters fill, so the last one may be
        # partly empty; that is why the loop runs while count is still 0.
        while self.count >= 0:
            letters.append(ALPHABET[self.pop(BITS_PER_LETTER)])
        return "".join(letters)

    @staticmethod
    def from_text(code: str) -> "BitBuffer":
        """Fill a buffer from a code's letters (last letter first, as the game does)."""
        buffer = BitBuffer()
        for letter in reversed(code):
            buffer.push(ALPHABET.index(letter), BITS_PER_LETTER)
        return buffer

    def checksum(self, key: int) -> int:
        """The 3-bit checksum for the bits now in the buffer."""
        return (self.byte_sum() ^ key) & CHECKSUM_MASK


# ---------------------------------------------------------------------------------------
# Keys
# ---------------------------------------------------------------------------------------


def name_key(name: str) -> int:
    """Key for one hero: the sum of the 6 name bytes (space padded), modulo 256."""
    padded = name.upper().ljust(NAME_LENGTH)[:NAME_LENGTH]
    return sum(ord(ch) for ch in padded) & BYTE_MASK


def party_key(names: Iterable[str]) -> int:
    """Key for a game code: the sum of all four heroes' keys, modulo 256."""
    return sum(name_key(name) for name in names) & BYTE_MASK


namekey = name_key                  # old name, kept for scripts that import it

# ---------------------------------------------------------------------------------------
# Character codes
# ---------------------------------------------------------------------------------------


def char_encode(name: str, cls: int, items: list[tuple[int, bool]], life: int,
                st6: int, st7: int, st8: int) -> str:
    """Make a character code.

    name:  the hero's name (the code only works with this name)
    cls:   class, CLASS_CASTER, CLASS_FIGHTER or CLASS_THIEF
    items: up to MAX_ITEMS (item id, equipped) pairs, in the order shown in the game
    life:  maximum life, 0 to MAX_LIFE
    st6, st7, st8: the stats at record +$06, +$07, +$08 (agility), 0 to MAX_STAT
    """
    key = name_key(name)
    buffer = BitBuffer()
    buffer.push(cls ^ key, CLASS_BITS)
    for item_id, equipped in items:
        field = (item_id & ITEM_ID_MASK) | (ITEM_EQUIPPED_FLAG if equipped else 0)
        buffer.push(field ^ key, ITEM_BITS)
    buffer.push(len(items) ^ key, ITEM_COUNT_BITS)
    buffer.push(life ^ key, LIFE_BITS)
    buffer.push(st8 ^ key, STAT_BITS)
    buffer.push(st7 ^ key, STAT_BITS)
    buffer.push(st6 ^ key, STAT_BITS)
    buffer.push(buffer.checksum(key), CHECKSUM_BITS)
    return buffer.to_text()


def char_decode(name: str, code: str) -> Optional[dict]:
    """Read a character code; None if the game would refuse it.

    Returns {"st6", "st7", "st8", "life", "items": [(id, equipped)...], "cls"}.
    """
    key = name_key(name)
    buffer = BitBuffer.from_text(code)
    checksum = buffer.pop(CHECKSUM_BITS)
    if buffer.checksum(key) != checksum:
        return None
    result: dict = {}
    for stat in STAT_KEYS:
        value = (buffer.pop(STAT_BITS) ^ key) & STAT_MASK
        if value > MAX_STAT:
            return None
        result[stat] = value
    result["life"] = (buffer.pop(LIFE_BITS) ^ key) & LIFE_MASK
    count = (buffer.pop(ITEM_COUNT_BITS) ^ key) & ITEM_COUNT_MASK
    items = []
    for _ in range(count):
        field = (buffer.pop(ITEM_BITS) ^ key) & ITEM_FIELD_MASK
        item_id = field & ITEM_ID_MASK
        if item_id in BANNED:
            return None
        items.append((item_id, bool(field & ITEM_EQUIPPED_FLAG)))
    result["items"] = items[::-1]       # popped last item first
    result["cls"] = (buffer.pop(CLASS_BITS) ^ key) & CLASS_MASK
    return result

# ---------------------------------------------------------------------------------------
# Game codes
# ---------------------------------------------------------------------------------------


def game_encode(names: list[str], region: int, fights_done: set[int], a0: int = 1,
                x9c: int = 0, x9d: int = 0, f2a3: bool = False, f2a4: bool = False,
                spells: Optional[int] = None) -> str:
    """Make a game code.

    names:       the four heroes' names, in party order
    region:      start point, an index into REGIONS
    fights_done: indexes into CODE_FIGHTS of the fixed fights already won
    a0:          party level (RAM $A0)
    x9c, x9d:    gold / experience bytes (RAM $9C and $9D)
    f2a3, f2a4:  the two lock flags (RAM $2A3 and $2A4)
    spells:      16-bit spell mask (bit i = SPELLS[i]); None when no hero is a caster,
                 because the game then leaves the spell bits out of the code
    """
    key = party_key(names)
    buffer = BitBuffer()
    buffer.push(x9c ^ key, GOLD_BITS)
    buffer.push(x9d ^ key, GOLD_HIGH_BITS)
    buffer.push(region ^ key, REGION_BITS)
    buffer.push(a0 ^ key, LEVEL_BITS)
    for index, (floor, _x, _y) in enumerate(CODE_FIGHTS):
        won = 1 if index in fights_done else 0
        buffer.push(won ^ (floor & FLOOR_PARITY_MASK), FLAG_BITS)
    buffer.push(int(f2a3), FLAG_BITS)
    buffer.push(int(f2a4), FLAG_BITS)
    if spells is not None:
        buffer.push(((spells & BYTE_MASK) >> SPELL_LOW_SHIFT) ^ key, SPELL_LOW_BITS)
        buffer.push((spells >> 8) ^ key, SPELL_HIGH_BITS)
    buffer.push(buffer.checksum(key), CHECKSUM_BITS)
    return buffer.to_text()


def game_decode(names: list[str], code: str, any_caster: bool = True) -> Optional[dict]:
    """Read a game code; None if the checksum is wrong.

    any_caster must say whether a hero is a caster, because that decides whether the code
    holds spell bits. Returns {"spells"?, "2A4", "2A3", "fights", "A0", "region", "9D", "9C"}.
    """
    key = party_key(names)
    buffer = BitBuffer.from_text(code)
    checksum = buffer.pop(CHECKSUM_BITS)
    if buffer.checksum(key) != checksum:
        return None
    result: dict = {}
    if any_caster:
        high = buffer.pop(SPELL_HIGH_BITS) ^ key
        low = (((buffer.pop(SPELL_LOW_BITS) ^ key) << SPELL_LOW_SHIFT) | SPELL_LOW_ALWAYS) & BYTE_MASK
        result["spells"] = ((high << 8) | low) & SPELL_MASK_FULL
    result["2A4"] = buffer.pop(FLAG_BITS)
    result["2A3"] = buffer.pop(FLAG_BITS)
    done = []
    for index in range(len(CODE_FIGHTS) - 1, -1, -1):
        floor = CODE_FIGHTS[index][0]
        if (buffer.pop(FLAG_BITS) ^ floor) & FLOOR_PARITY_MASK:
            done.append(index)
    result["fights"] = sorted(done)
    result["A0"] = (buffer.pop(LEVEL_BITS) ^ key) & ((1 << LEVEL_BITS) - 1)
    result["region"] = (buffer.pop(REGION_BITS) ^ key) & ((1 << REGION_BITS) - 1)
    result["9D"] = (buffer.pop(GOLD_HIGH_BITS) ^ key) & ((1 << GOLD_HIGH_BITS) - 1)
    result["9C"] = (buffer.pop(GOLD_BITS) ^ key) & BYTE_MASK
    return result

# ---------------------------------------------------------------------------------------
# Codes that run an event from the typed letters
# ---------------------------------------------------------------------------------------
#
# Start point REGION_UNUSED loads floor index $14, whose event list is read from RAM $02AD.
# Entry 12 of that list is the typed code letters at $02D1, so the first three letters of
# the game code form an event entry: (x << 4 | y, pointer low byte, pointer high byte).
# Each letter is a 5-bit value, so all three bytes must be below 32.

LETTER_VALUES = 1 << BITS_PER_LETTER
ENTRY_LETTERS = 3
ENTRY_SQUARE = (1, 7)               # one step west of the start square (2,7)
POINTER_MAX_LIFE = 0x0615           # first hero's max life: life 22 reads as event 22
POINTER_CLASS = 0x060B              # first hero's class byte: a thief (2) reads as event 2,
                                    # teleport, to the floor/x/y in its last three items
REGION_3_FIGHT_SEARCH = 10          # fixed-fight bits tried with the spell bits
NO_CASTER_FIGHT_SEARCH = 12         # fixed-fight bits tried when there are no spell bits
LOCK_FLAG_CHOICES = (False, True)


def entry_letters(square: tuple[int, int], target: int) -> list[int]:
    """The three letter values that make `square` run the event at RAM `target`."""
    x, y = square
    values = [(x << 4) | y, target & BYTE_MASK, target >> 8]
    if any(value >= LETTER_VALUES for value in values):
        raise ValueError("each letter holds only 0-31; pick another square or target")
    return values


def starts_with(code: str, values: list[int]) -> bool:
    """True if the code's first letters have these values."""
    return [ALPHABET.index(letter) for letter in code[:len(values)]] == values


def ending_game_code(names: list[str], entry: tuple[int, int] = ENTRY_SQUARE,
                     target: int = POINTER_MAX_LIFE) -> list[str]:
    """Game codes for start point 3 whose first letters point `entry` at `target`.

    This search tunes the spell bits, so it needs a caster (class 0) in the party.
    """
    want = entry_letters(entry, target)
    spell_step = 1 << SPELL_LOW_SHIFT       # the two lowest spell bits are not stored
    found = []
    for fight_set in range(1 << REGION_3_FIGHT_SEARCH):
        fights = {i for i in range(REGION_3_FIGHT_SEARCH) if fight_set >> i & 1}
        for spells in range(SPELL_LOW_ALWAYS, SPELL_MASK_FULL + 1, spell_step):
            code = game_encode(names, REGION_UNUSED, fights, spells=spells)
            if starts_with(code, want):
                found.append(code)
        if found:
            return found
    return found


def no_caster_game_code(names: list[str], entry: tuple[int, int] = ENTRY_SQUARE,
                        target: int = POINTER_CLASS) -> Optional[str]:
    """Shortest game code (no spell bits) for start point 3 pointing `entry` at `target`.

    Without a caster the code has no spell bits to tune, so this tunes the fixed-fight bits
    (taken from the end of the list), the two lock flags and the gold byte instead.
    """
    want = entry_letters(entry, target)
    last = len(CODE_FIGHTS) - 1
    gold_values = 1 << GOLD_BITS
    for fight_set in range(1 << NO_CASTER_FIGHT_SEARCH):
        fights = {last - i for i in range(NO_CASTER_FIGHT_SEARCH) if fight_set >> i & 1}
        for lock3 in LOCK_FLAG_CHOICES:
            for lock4 in LOCK_FLAG_CHOICES:
                for gold in range(gold_values):
                    code = game_encode(names, REGION_UNUSED, fights, x9c=gold, f2a3=lock3, f2a4=lock4)
                    if starts_with(code, want):
                        return code
    return None

# ---------------------------------------------------------------------------------------
# Checks and the LEVEL 144 party
# ---------------------------------------------------------------------------------------

# Codes the game itself showed for a test party (Start > SAVE THIS GAME).
SHOWN_PARTY = [("IAGO", CLASS_CASTER, [(5, True), (6, True)], 10, 9, 13, 12),
               ("MASK", CLASS_THIEF, [(2, True), (6, True)], 10, 11, 9, 13),
               ("AJAX", CLASS_FIGHTER, [(1, True), (6, True)], 10, 14, 10, 11),
               ("ERIN", CLASS_CASTER, [(5, True), (6, True)], 10, 8, 14, 11)]
SHOWN_CODES = {"ERIN": "GS?OM72FK", "IAGO": "T7PLC6T7?"}
SHOWN_GAME_CODE = "QJALS???3ZNUJ?"
SHOWN_SPELLS = 0b11                 # HEAL and FLASH FIRE


def roundtrip_check() -> bool:
    """Check the encoder against codes the game showed, and decode them back."""
    made = {hero[0]: char_encode(*hero) for hero in SHOWN_PARTY}
    for name, shown in SHOWN_CODES.items():
        assert made[name] == shown, (name, made[name], shown)
    names = [hero[0] for hero in SHOWN_PARTY]
    assert game_encode(names, 0, set(), a0=1, spells=SHOWN_SPELLS) == SHOWN_GAME_CODE
    for name, cls, _items, life, *_stats in SHOWN_PARTY:
        decoded = char_decode(name, made[name])
        assert decoded and decoded["life"] == life and decoded["cls"] == cls, decoded
    return True


# The party of the LEVEL 144 run: four thieves with every stat at the maximum.
RUN_PARTY = ["IAGO", "MASK", "AJAX", "ERIN"]
RUN_LIFE = MAX_LIFE
RUN_STATS = (MAX_STAT, MAX_STAT, MAX_STAT)
# The first hero's last three items become the teleport: y, x, floor (read in reverse).
# HELMET (15) equipped = 15 + 128 = 143 = floor index $8F = LEVEL 144; HALBERD = x 8;
# SHIELD = y 7.
TELEPORT_ITEMS = [(ITEMS.index("SHIELD"), False), (ITEMS.index("HALBERD"), False),
                  (ITEMS.index("HELMET"), True)]
SWORD = (ITEMS.index("SILVER SWORD"), True)
RUN_ITEMS = {"IAGO": TELEPORT_ITEMS, "MASK": [], "AJAX": [], "ERIN": [SWORD]}


def item_list(items: list[tuple[int, bool]]) -> str:
    """Items as text; an equipped item is marked with *."""
    return ", ".join(ITEMS[item_id] + ("*" if equipped else "") for item_id, equipped in items) or "none"


def main() -> None:
    roundtrip_check()
    names = sys.argv[1:5] if len(sys.argv) >= 5 else RUN_PARTY
    print("LEVEL 144 run: four thieves, stats 20/20/20, life 31")
    for name in names:
        items = RUN_ITEMS.get(name, [])
        code = char_encode(name, CLASS_THIEF, items, RUN_LIFE, *RUN_STATS)
        print(f"  {name:6s} {code:16s} items: {item_list(items)}")
    print(f"  game code {no_caster_game_code(names)}  (start point 3; square (1,7) runs the "
          f"first hero's record as a teleport)")


if __name__ == "__main__":
    main()
