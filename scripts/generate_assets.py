#!/usr/bin/env python3
"""Generate Soulbound RPG Horizon Content Mod (items, blocks, recipes, loot, models, 16x16 PNGs)."""

from __future__ import annotations

import json
import struct
import zlib
from pathlib import Path

MOD_ID = "soulbound_rpg"
ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = ROOT / MOD_ID


# --- Minimal stdlib PNG encoder (RGBA 16x16) ---
def _png_chunk(tag: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def write_png_16x16(path: Path, rows: list[str], palette: dict[str, tuple[int, int, int, int]]) -> None:
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), f"Bad sprite dimensions for {path.name}"
    raw = bytearray()
    for row in rows:
        raw.append(0)  # filter type 0
        for ch in row:
            r, g, b, a = palette[ch]
            raw.extend((r, g, b, a))
    ihdr = struct.pack(">IIBBBBB", 16, 16, 8, 6, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", ihdr)
        + _png_chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + _png_chunk(b"IEND", b"")
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# --- 16x16 Pixel-art sprite templates ---
SPRITE_RING = [
    "................",
    "......hhhh......",
    ".....hHHHHh.....",
    ".....hHWWWh.....",
    "......hHHh......",
    "....gg.hh.gg....",
    "...gGGggggGGg...",
    "..gG........Gg..",
    "..gG........Gg..",
    "..gG........Gg..",
    "..gG........Gg..",
    "...gG......Gg...",
    "....gGG..GGg....",
    ".....gggggg.....",
    "................",
    "................",
]

SPRITE_BOOK = [
    "................",
    "...bbbbbbbbbb...",
    "..bBBBBBBBBBBb..",
    "..bBggggggggBb..",
    "..bBgBBBBBBgBb..",
    "..bBgBHHHHBgBb..",
    "..bBgBHWWWBgBb..",
    "..bBgBHHHHBgBb..",
    "..bBgBBBBBBgBb..",
    "..bBggggggggBb..",
    "..bBBBBBBBBBBb..",
    "..bppppppppppb..",
    "...bbbbbbbbbb...",
    "................",
    "................",
    "................",
]

SPRITE_CRYSTAL = [
    "................",
    ".......aa.......",
    "......aAAa......",
    ".....aAWWAa.....",
    "....aAAWWAAa....",
    "....aAAAAAAa....",
    "...aAAaaaaAAa...",
    "...aAAaAAaAAa...",
    "...aAAaAAaAAa...",
    "....aAAAAAAa....",
    "....aAAaaAAa....",
    ".....aAAAAa.....",
    "......aAAa......",
    ".......aa.......",
    "................",
    "................",
]

SPRITE_POTION = [
    "................",
    "......cccc......",
    "......cCCc......",
    ".......gg.......",
    "......gGGg......",
    ".....gGGGGg.....",
    "....gGaaaaGg....",
    "...gGaAAAAaGg...",
    "...gGaAWWAaGg...",
    "...gGaAAAAaGg...",
    "...gGaAAAAaGg...",
    "...gGaaaaaaGg...",
    "....gGGGGGGg....",
    ".....gggggg.....",
    "................",
    "................",
]

SPRITE_WAND = [
    ".............aa.",
    "............aAWa",
    "...........aAAWa",
    "..........gGaAAa",
    ".........gGGgaa.",
    "........wWWg....",
    ".......wWWw.....",
    "......wWWw......",
    ".....wWWw.......",
    "....wWWw........",
    "...wWWw.........",
    "..wWWw..........",
    ".gGGw...........",
    ".ggg............",
    "................",
    "................",
]

SPRITE_STAFF = [
    "...........aaaa.",
    "..........aAWWAa",
    "..........aAWWAa",
    ".........gGaaaa.",
    "........gGGg....",
    ".......wWWg.....",
    "......wWWw......",
    ".....wWWw.......",
    "....wWWw........",
    "...wWWw.........",
    "..wWWw..........",
    ".wWWw...........",
    ".wWw............",
    "gGG.............",
    "gg..............",
    "................",
]

SPRITE_SWORD = [
    "..............aa",
    ".............aWa",
    "............aWAa",
    "...........aWAa.",
    "..........aWAa..",
    ".........aWAa...",
    "........aWAa....",
    ".......aWAa.....",
    "....gg.aAa......",
    "....gGGga.......",
    ".....gGGg.......",
    "....wWgGGg......",
    "...wWWw.gg......",
    "..gGGw..........",
    "..ggg...........",
    "................",
]

SPRITE_DAGGER = [
    "................",
    "................",
    "............aa..",
    "...........aWa..",
    "..........aWAa..",
    ".........aWAa...",
    "........aWAa....",
    ".......aWAa.....",
    ".....ggaAa......",
    "......gGGg......",
    ".....wWgGg......",
    "....wWWw........",
    "...gGGw.........",
    "...ggg..........",
    "................",
    "................",
]

SPRITE_BOW = [
    ".....gggg.......",
    "....gGGGGg..ss..",
    "...gGG..sGGs....",
    "..gGG....sGG....",
    "..gG......sG....",
    ".gGG......s.....",
    ".gG.......s.....",
    ".gG.......s.....",
    ".gG.......s.....",
    ".gGG......s.....",
    "..gG......sG....",
    "..gGG....sGG....",
    "...gGG..sGGs....",
    "....gGGGGg..ss..",
    ".....gggg.......",
    "................",
]

SPRITE_FEATHER = [
    "...........aaa..",
    "..........aWWaa.",
    ".........aWWAAa.",
    "........aWWAAAa.",
    ".......aWWAAAa..",
    "......aWWAAAa...",
    ".....aWWAAAa....",
    "....aWWAAaa.....",
    "...aWWAAa.......",
    "...aWAAa........",
    "..gGaAa.........",
    "..gGga..........",
    ".gGG............",
    ".gg.............",
    "................",
    "................",
]

SPRITE_POUCH = [
    "................",
    ".....gggggg.....",
    "......gGGg......",
    "....bbbbbbbb....",
    "...bBBBBBBBBb...",
    "..bBBggggggBBb..",
    "..bBBBBHHBBBBb..",
    "..bBBBHHHHBBBb..",
    "..bBBBBHHBBBBb..",
    "..bBBBBBBBBBBb..",
    "..bBBBBBBBBBBb..",
    "...bBBBBBBBBb...",
    "....bbbbbbbb....",
    "................",
    "................",
    "................",
]

SPRITE_LETTER = [
    "................",
    "................",
    "..pppppppppppp..",
    "..pPPPPPPPPPPp..",
    "..pPpPPPPPPpPp..",
    "..pPPpPPPPpPPp..",
    "..pPPPpHHpPPPp..",
    "..pPPPPWWPPPPp..",
    "..pPPPpHHpPPPp..",
    "..pPPpPPPPpPPp..",
    "..pPpPPPPPPpPp..",
    "..pPPPPPPPPPPp..",
    "..pppppppppppp..",
    "................",
    "................",
    "................",
]

SPRITE_CHARM = [
    "................",
    "......gggg......",
    ".....gGGGGg.....",
    "......g..g......",
    "....aa.gg.aa....",
    "...aAAaGGaAAa...",
    "..aAAWWAAWWAAa..",
    "..aAAWWAAWWAAa..",
    "..aAAAAAAAAAAa..",
    "...aAAAAAAAAa...",
    "....aAAAAAAa....",
    ".....aAAAAa.....",
    "......aAAa......",
    ".......aa.......",
    "................",
    "................",
]

SPRITE_EMBLEM = [
    "................",
    "....gggggggg....",
    "...gGGGGGGGGg...",
    "..gGaaaaaaaaGg..",
    "..gGaAAAAAAaGg..",
    "..gGaAAWWAAaGg..",
    "..gGaAWWWWAaGg..",
    "..gGaAAWWAAaGg..",
    "..gGaAAAAAAaGg..",
    "...gGaaaaaaGg...",
    "...gGGGGGGGGg...",
    "....gGGGGGGg....",
    ".....gGGGGg.....",
    "......gggg......",
    "................",
    "................",
]

SPRITE_MUG = [
    "................",
    ".....s..s.......",
    "......s..s......",
    "....cccccccc....",
    "...cCCCCCCCCc...",
    "...cCbbbbbbCc...",
    "...cCBBBBBBCccc.",
    "...cCBBBBBBCc.c.",
    "...cCCCCCCCCc.c.",
    "...cCCCHHCCCccc.",
    "...cCCCCCCCCc...",
    "...cCCCCCCCCc...",
    "....cccccccc....",
    "................",
    "................",
    "................",
]

SPRITE_CAKE = [
    "................",
    "......rrrr......",
    ".....rRRRRr.....",
    "...wwwwwwwwww...",
    "..wWWWWWWWWWWw..",
    "..wWWrrWWrrWWw..",
    "..wWWWWWWWWWWw..",
    "..bBBBBBBBBBBb..",
    "..bBBwwwwwwBBb..",
    "..bBBBBBBBBBBb..",
    "..bBBBBBBBBBBb..",
    "..bbbbbbbbbbbb..",
    "................",
    "................",
    "................",
    "................",
]

SPRITE_RAMEN = [
    "................",
    "....s...s...s...",
    ".....s...s......",
    "................",
    "..yyyyyyyyyyyy..",
    ".yYYwwYYrrYYGGy.",
    ".yYYYYYYYYYYYYy.",
    "..cccccccccccc..",
    "..cCCCCCCCCCCc..",
    "...cCggggggCc...",
    "...cCCCCCCCCc...",
    "....cccccccc....",
    ".....cccccc.....",
    "................",
    "................",
    "................",
]

SPRITE_BLOCK_ALTAR = [
    "gggggggggggggggg",
    "gGGGGGGGGGGGGGGg",
    "gGddddddddddddGg",
    "gGdDDDDDDDDDDdGg",
    "gGdDDaaaaaaDDdGg",
    "gGdDaAWWWWAaDdGg",
    "gGdDaAWWWWAaDdGg",
    "gGdDaAAAAAAaDdGg",
    "gGdDaAAAAAAaDdGg",
    "gGdDaAWWWWAaDdGg",
    "gGdDaAWWWWAaDdGg",
    "gGdDDaaaaaaDDdGg",
    "gGdDDDDDDDDDDdGg",
    "gGddddddddddddGg",
    "gGGGGGGGGGGGGGGg",
    "gggggggggggggggg",
]

SPRITE_BLOCK_PLUSH = [
    "bbbbbbbbbbbbbbbb",
    "bBBBBBBBBBBBBBBb",
    "bBBbbBBBBBBbbBBb",
    "bBbpPBbbbbBPpbBb",
    "bBBBBBBBBBBBBBBb",
    "bBBBBBBBBBBBBBBb",
    "bBBBkkBBBBkkBBBb",
    "bBBBkkBBBBkkBBBb",
    "bBBBBBBppBBBBBBb",
    "bBBBBBpPPpBBBBBb",
    "bBBBBBBppBBBBBBb",
    "bBBppBBBBBBppBBb",
    "bBBBBBBBBBBBBBBb",
    "bBBBBBBBBBBBBBBb",
    "bBBBBBBBBBBBBBBb",
    "bbbbbbbbbbbbbbbb",
]

SPRITE_BLOCK_FRAME = [
    "wwwwwwwwwwwwwwww",
    "wWWWWWWWWWWWWWWw",
    "wWggggggggggggWw",
    "wWgppppppppppgWw",
    "wWgpPPPPPPPPpgWw",
    "wWgpPrrPPrrPpgWw",
    "wWgpRRRRRRRRpgWw",
    "wWgpRRRRRRRRpgWw",
    "wWgpPRRRRRRPpgWw",
    "wWgpPPRRRRPppgWw",
    "wWgpPPPRRPPPpgWw",
    "wWgpPPPPPPPPpgWw",
    "wWgppppppppppgWw",
    "wWggggggggggggWw",
    "wWWWWWWWWWWWWWWw",
    "wwwwwwwwwwwwwwww",
]

SPRITE_BLOCK_MAILBOX = [
    "rrrrrrrrrrrrrrrr",
    "rRRRRRRRRRRRRRRr",
    "rRggggggggggggRr",
    "rRgRRRRRRRRRRgRr",
    "rRgRkkkkkkkkRgRr",
    "rRgRkkkkkkkkRgRr",
    "rRgRRRRRRRRRRgRr",
    "rRgRRRppppRRRgRr",
    "rRgRRpPPPPpRRgRr",
    "rRgRRpPrrPpRRgRr",
    "rRgRRpPPPPpRRgRr",
    "rRgRRRppppRRRgRr",
    "rRgRRRRRRRRRRgRr",
    "rRggggggggggggRr",
    "rRRRRRRRRRRRRRRr",
    "rrrrrrrrrrrrrrrr",
]

SPRITE_BLOCK_CRYSTAL = [
    "aaaaaaaaaaaaaaaa",
    "aAAAAAAAAAAAAAAa",
    "aAAWWAAAAAAaaAAa",
    "aAAWWAAAAAaaAAAa",
    "aAAAAAAAAAAAAAAa",
    "aAAAAaaAAAAWWAAa",
    "aAAAaaAAAAAWWAAa",
    "aAAAAAAAAAAAAAAa",
    "aAAaaAAAAAAAAAAa",
    "aAAAaaAAAaaAAAAa",
    "aAAAAAAAaaAAAAAa",
    "aAAAAAAAAAAAAAAa",
    "aAAWWAAAAAAaaAAa",
    "aAAWWAAAAAaaAAAa",
    "aAAAAAAAAAAAAAAa",
    "aaaaaaaaaaaaaaaa",
]


SPRITE_HOURGLASS = [
    "................",
    "...gggggggggg...",
    "...gGGGGGGGGg...",
    "....gCaaaaCg....",
    "....gCaAAaCg....",
    ".....gCaaCg.....",
    "......gCCg......",
    ".......gg.......",
    "......gCCg......",
    ".....gCaaCg.....",
    "....gCaAAaCg....",
    "....gCAAAAcg....",
    "...gGGGGGGGGg...",
    "...gggggggggg...",
    "................",
    "................",
]

SPRITE_ORB = [
    "................",
    ".....aaaaaa.....",
    "...aaAAAAAAaa...",
    "..aAAAWWWAAAAa..",
    ".aAAAWWWWAAAAAa.",
    ".aAAAWWAAAAAAAa.",
    ".aAAAAAAAAAAAAa.",
    ".aAAAAaaaaAAAAa.",
    ".aAAAaAAAAaAAAa.",
    ".aAAAAaaaaAAAAa.",
    ".aAAAAAAAAAAAAa.",
    "..aAAAAAAAAAAa..",
    "...aaAAAAAAaa...",
    ".....aaaaaa.....",
    "................",
    "................",
]

SPRITE_SCROLL = [
    "................",
    "....gggggggg....",
    "...gGGppppGGg...",
    "....gpPPPPpg....",
    "....gpPaaPpg....",
    "....gpPPPPpg....",
    "....gpPaaPpg....",
    "....gpPPPPpg....",
    "....gpPaaPpg....",
    "....gpPPPPpg....",
    "...gGGppppGGg...",
    "....gggggggg....",
    "................",
    "................",
    "................",
    "................",
]

SPRITE_BLOCK_LANTERN = [
    "gggggggggggggggg",
    "gGGGGGGGGGGGGGGg",
    "gGaaaaaaaaaaaaGg",
    "gGaAAAAAAAAAAaGg",
    "gGaAAWWWWWWAAaGg",
    "gGaAWWWWWWWWAaGg",
    "gGaAWWGGGGWWAaGg",
    "gGaAWWGGGGWWAaGg",
    "gGaAWWWWWWWWAaGg",
    "gGaAAWWWWWWAAaGg",
    "gGaAAAAAAAAAAaGg",
    "gGaaaaaaaaaaaaGg",
    "gGddddddddddddGg",
    "gGdDDDDDDDDDDdGg",
    "gGGGGGGGGGGGGGGg",
    "gggggggggggggggg",
]

SPRITE_BLOCK_CAMPFIRE = [
    "wwwwwwwwwwwwwwww",
    "wWWffffWWffffWWw",
    "wWffFFffffFFffWw",
    "wWfFFWWffWWFFfWw",
    "wWffFFFFFFFFffWw",
    "wWWffFFFFFFffWWw",
    "wWWWffffffffWWWw",
    "wWWWWWWWWWWWWWWw",
    "wWddddddddddddWw",
    "wWdDDddddddDDdWw",
    "wWddddddddddddWw",
    "wWggggggggggggWw",
    "wWgGGGGGGGGGGgWw",
    "wWddddddddddddWw",
    "wWWWWWWWWWWWWWWw",
    "wwwwwwwwwwwwwwww",
]


def hex_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


BASE_PAL = {
    ".": (0, 0, 0, 0),
    "g": hex_rgba("#b8860b"),
    "G": hex_rgba("#ffd700"),
    "h": hex_rgba("#b01845"),
    "H": hex_rgba("#ff4f87"),
    "W": hex_rgba("#ffffff"),
    "w": hex_rgba("#6b4423"),
    "s": hex_rgba("#e6eef8"),
    "p": hex_rgba("#d8cbb8"),
    "P": hex_rgba("#fff6e8"),
    "k": hex_rgba("#1e1a24"),
    "c": hex_rgba("#9aa7b8"),
    "C": hex_rgba("#eef4fa"),
}


def pal(**overrides: str) -> dict[str, tuple[int, int, int, int]]:
    out = dict(BASE_PAL)
    for k, v in overrides.items():
        out[k] = hex_rgba(v)
    return out


# --- Item definitions (ONLY allowed Horizon 0.2 keys: template, max_stack_size, rarity) ---
ITEMS: list[dict] = [
    # Core RPG & Duo items
    {
        "id": "rpg_grimoire",
        "en": "Soulbound RPG Menu",
        "es": "Menú RPG Soulbound",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_BOOK,
        "palette": pal(b="#3b1d5e", B="#6a38a8"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:book", "minecraft:amethyst_shard"],
            "result": {"id": f"{MOD_ID}:rpg_grimoire", "count": 1},
        },
    },
    {
        "id": "soul_ring",
        "en": "Soulbound Ring",
        "es": "Anillo de Vínculo",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_RING,
        "palette": pal(),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" G ", "GIG", " G "],
            "key": {"G": "minecraft:gold_ingot", "I": "minecraft:amethyst_shard"},
            "result": {"id": f"{MOD_ID}:soul_ring", "count": 2},
        },
    },
    {
        "id": "duo_pouch",
        "en": "Shared Duo Pouch",
        "es": "Bolsa Compartida de Pareja",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_POUCH,
        "palette": pal(b="#6e364f", B="#a8557c"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" S ", "LCL", " L "],
            "key": {"S": "minecraft:string", "L": "minecraft:leather", "C": "minecraft:chest"},
            "result": {"id": f"{MOD_ID}:duo_pouch", "count": 2},
        },
    },
    {
        "id": "love_letter",
        "en": "Love Letter",
        "es": "Carta de Amor",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 16,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_LETTER,
        "palette": pal(),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:paper", "minecraft:pink_dye", "minecraft:feather"],
            "result": {"id": f"{MOD_ID}:love_letter", "count": 4},
        },
    },
    {
        "id": "mana_crystal",
        "en": "Mana Crystal",
        "es": "Cristal de Maná",
        "template": "minecraft:amethyst_shard",
        "max_stack_size": 64,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_CRYSTAL,
        "palette": pal(a="#1c64b0", A="#39c5ff"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:amethyst_shard", "minecraft:lapis_lazuli"],
            "result": {"id": f"{MOD_ID}:mana_crystal", "count": 2},
        },
    },
    {
        "id": "mana_potion",
        "en": "Mana Elixir",
        "es": "Poción de Maná",
        "template": "minecraft:honey_bottle",
        "max_stack_size": 16,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_POTION,
        "palette": pal(a="#1e56c5", A="#48b8ff"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:glass_bottle", f"{MOD_ID}:mana_crystal", "minecraft:sugar"],
            "result": {"id": f"{MOD_ID}:mana_potion", "count": 2},
        },
    },
    {
        "id": "arcane_wand",
        "en": "Arcane Spell Wand",
        "es": "Varita Arcana",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/handheld",
        "sprite": SPRITE_WAND,
        "palette": pal(a="#6a1cb0", A="#c55dff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["  M", " S ", "G  "],
            "key": {"M": f"{MOD_ID}:mana_crystal", "S": "minecraft:stick", "G": "minecraft:gold_ingot"},
            "result": {"id": f"{MOD_ID}:arcane_wand", "count": 1},
        },
    },
    {
        "id": "frost_staff",
        "en": "Frostbite Staff",
        "es": "Bastón de Escarcha",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/handheld",
        "sprite": SPRITE_STAFF,
        "palette": pal(a="#1d85a8", A="#8cf0ff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" IM", " SI", "S  "],
            "key": {"I": "minecraft:packed_ice", "M": f"{MOD_ID}:mana_crystal", "S": "minecraft:stick"},
            "result": {"id": f"{MOD_ID}:frost_staff", "count": 1},
        },
    },
    {
        "id": "phoenix_feather",
        "en": "Dual Phoenix Feather",
        "es": "Pluma del Fénix Dual",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_FEATHER,
        "palette": pal(a="#cc2e00", A="#ff9124"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" B ", "BFB", " G "],
            "key": {"B": "minecraft:blaze_powder", "F": "minecraft:feather", "G": "minecraft:gold_block"},
            "result": {"id": f"{MOD_ID}:phoenix_feather", "count": 1},
        },
    },
    {
        "id": "healing_charm",
        "en": "Guardian Healing Charm",
        "es": "Amuleto Sanador",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_CHARM,
        "palette": pal(a="#18995a", A="#5ef2a5"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" G ", "GXG", " G "],
            "key": {"G": "minecraft:gold_ingot", "X": "minecraft:glistering_melon_slice"},
            "result": {"id": f"{MOD_ID}:healing_charm", "count": 1},
        },
    },
    # Duo Combo & RPG Weapons
    {
        "id": "sun_blade",
        "en": "Solar Duo Blade",
        "es": "Espada Solar Dúo",
        "template": "minecraft:diamond_sword",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/handheld",
        "sprite": SPRITE_SWORD,
        "palette": pal(a="#d47300", A="#ffda3d"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" G ", " M ", " S "],
            "key": {"G": "minecraft:gold_ingot", "M": f"{MOD_ID}:mana_crystal", "S": "minecraft:iron_sword"},
            "result": {"id": f"{MOD_ID}:sun_blade", "count": 1},
        },
    },
    {
        "id": "moon_bow",
        "en": "Lunar Duo Bow",
        "es": "Arco Lunar Dúo",
        "template": "minecraft:bow",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_BOW,
        "palette": pal(g="#3952a8", G="#8cb4ff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" MS", "B S", " MS"],
            "key": {"M": f"{MOD_ID}:mana_crystal", "S": "minecraft:string", "B": "minecraft:bow"},
            "result": {"id": f"{MOD_ID}:moon_bow", "count": 1},
        },
    },
    {
        "id": "shadow_dagger",
        "en": "Shadowstep Dagger",
        "es": "Daga Sombría",
        "template": "minecraft:iron_sword",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/handheld",
        "sprite": SPRITE_DAGGER,
        "palette": pal(a="#2c1d40", A="#8c4ce0"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["  A", " I ", "S  "],
            "key": {"A": "minecraft:amethyst_shard", "I": "minecraft:iron_ingot", "S": "minecraft:stick"},
            "result": {"id": f"{MOD_ID}:shadow_dagger", "count": 1},
        },
    },
    # Cozy Favorite Foods (inherit real vanilla food templates so right-click eats them!)
    {
        "id": "cozy_coffee",
        "en": "Special Café Latte",
        "es": "Café Especial",
        "template": "minecraft:honey_bottle",
        "max_stack_size": 16,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_MUG,
        "palette": pal(b="#4a2915", B="#8c542e"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:cocoa_beans", "minecraft:sugar", "minecraft:milk_bucket"],
            "result": {"id": f"{MOD_ID}:cozy_coffee", "count": 2},
        },
    },
    {
        "id": "strawberry_cake",
        "en": "Strawberry Shortcake",
        "es": "Pastel de Fresa",
        "template": "minecraft:pumpkin_pie",
        "max_stack_size": 16,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_CAKE,
        "palette": pal(r="#c41d3c", R="#ff476c", w="#e6d6c3", b="#b57a4a", B="#e8ae79"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:sweet_berries", "minecraft:wheat", "minecraft:sugar", "minecraft:egg"],
            "result": {"id": f"{MOD_ID}:strawberry_cake", "count": 2},
        },
    },
    {
        "id": "spicy_ramen",
        "en": "Hot Couple's Ramen",
        "es": "Ramen Caliente",
        "template": "minecraft:cooked_beef",
        "max_stack_size": 16,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_RAMEN,
        "palette": pal(y="#c98b18", Y="#ffd966", r="#cf2b2b", R="#ff5c5c", G="#4dc247", w="#ffffff"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:bowl", "minecraft:wheat", "minecraft:cooked_porkchop", "minecraft:kelp"],
            "result": {"id": f"{MOD_ID}:spicy_ramen", "count": 2},
        },
    },
    {
        "id": "hot_chocolate",
        "en": "Cozy Hot Chocolate",
        "es": "Chocolate Caliente",
        "template": "minecraft:honey_bottle",
        "max_stack_size": 16,
        "rarity": "uncommon",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_MUG,
        "palette": pal(b="#3b1d0f", B="#6b371e", c="#b85b7a", C="#ff9ec2"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:cocoa_beans", "minecraft:cocoa_beans", "minecraft:sugar", "minecraft:glass_bottle"],
            "result": {"id": f"{MOD_ID}:hot_chocolate", "count": 2},
        },
    },
    # 8 Class Emblems
    {
        "id": "warrior_emblem",
        "en": "Warrior Class Emblem",
        "es": "Emblema de Guerrero",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#8c1d18", A="#e83f35"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:iron_sword"],
            "result": {"id": f"{MOD_ID}:warrior_emblem", "count": 1},
        },
    },
    {
        "id": "mage_emblem",
        "en": "Mage Class Emblem",
        "es": "Emblema de Mago",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#1c4eb0", A="#4da6ff"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:book"],
            "result": {"id": f"{MOD_ID}:mage_emblem", "count": 1},
        },
    },
    {
        "id": "healer_emblem",
        "en": "Healer Class Emblem",
        "es": "Emblema de Sanador",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#188c4b", A="#4df092"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:golden_apple"],
            "result": {"id": f"{MOD_ID}:healer_emblem", "count": 1},
        },
    },
    {
        "id": "ranger_emblem",
        "en": "Ranger Class Emblem",
        "es": "Emblema de Arquero",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#2d6e1e", A="#78d44a"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:bow"],
            "result": {"id": f"{MOD_ID}:ranger_emblem", "count": 1},
        },
    },
    {
        "id": "rogue_emblem",
        "en": "Rogue Class Emblem",
        "es": "Emblema de Asesino",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#3f1a6e", A="#9d5cff"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:ender_pearl"],
            "result": {"id": f"{MOD_ID}:rogue_emblem", "count": 1},
        },
    },
    {
        "id": "paladin_emblem",
        "en": "Paladin Class Emblem",
        "es": "Emblema de Paladín",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#b57d0e", A="#ffe169"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:shield"],
            "result": {"id": f"{MOD_ID}:paladin_emblem", "count": 1},
        },
    },
    {
        "id": "necro_emblem",
        "en": "Necromancer Class Emblem",
        "es": "Emblema de Nigromante",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#1c5c52", A="#3ee8cc"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:bone"],
            "result": {"id": f"{MOD_ID}:necro_emblem", "count": 1},
        },
    },
    {
        "id": "bard_emblem",
        "en": "Bard Class Emblem",
        "es": "Emblema de Bardo",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#b01d6e", A="#ff6ec4"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:note_block"],
            "result": {"id": f"{MOD_ID}:bard_emblem", "count": 1},
        },
    },
    {
        "id": "druid_emblem",
        "en": "Druid Class Emblem",
        "es": "Emblema de Druida",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#1c7a36", A="#5ef278"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:oak_sapling"],
            "result": {"id": f"{MOD_ID}:druid_emblem", "count": 1},
        },
    },
    {
        "id": "chrono_emblem",
        "en": "Chronomancer Class Emblem",
        "es": "Emblema de Cronomante",
        "template": "minecraft:iron_ingot",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_EMBLEM,
        "palette": pal(a="#3b4ec4", A="#8ef5ff"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": [f"{MOD_ID}:mana_crystal", "minecraft:clock"],
            "result": {"id": f"{MOD_ID}:chrono_emblem", "count": 1},
        },
    },
    # Advanced Arcane Items (v2.2 — right-click enabled via carrot_on_a_stick template)
    {
        "id": "chrono_hourglass",
        "en": "Chrono Hourglass",
        "es": "Reloj de Arena Cronomante",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_HOURGLASS,
        "palette": pal(a="#2570d9", A="#73f6ff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["GGG", " M ", "GGG"],
            "key": {"G": "minecraft:gold_ingot", "M": f"{MOD_ID}:mana_crystal"},
            "result": {"id": f"{MOD_ID}:chrono_hourglass", "count": 1},
        },
    },
    {
        "id": "druid_staff",
        "en": "Grove Sanctuary Staff",
        "es": "Bastón del Bosque",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "rare",
        "parent": "minecraft:item/handheld",
        "sprite": SPRITE_STAFF,
        "palette": pal(a="#258a3b", A="#7eff91"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" LM", " SL", "S  "],
            "key": {"L": "minecraft:oak_leaves", "M": f"{MOD_ID}:mana_crystal", "S": "minecraft:stick"},
            "result": {"id": f"{MOD_ID}:druid_staff", "count": 1},
        },
    },
    {
        "id": "beast_orb",
        "en": "Druid Beast Tamer Orb",
        "es": "Orbe de Bestias del Druida",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_ORB,
        "palette": pal(a="#1e8a3c", A="#6eff8a"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" L ", "LML", " W "],
            "key": {"L": "minecraft:oak_leaves", "M": f"{MOD_ID}:mana_crystal", "W": "minecraft:wheat"},
            "result": {"id": f"{MOD_ID}:beast_orb", "count": 1},
        },
    },
    {
        "id": "gravity_orb",
        "en": "Void Gravity Orb",
        "es": "Orbe Gravitacional",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_ORB,
        "palette": pal(a="#4d1996", A="#c27aff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" M ", "MEM", " M "],
            "key": {"M": f"{MOD_ID}:mana_crystal", "E": "minecraft:ender_pearl"},
            "result": {"id": f"{MOD_ID}:gravity_orb", "count": 1},
        },
    },
    {
        "id": "storm_tome",
        "en": "Tome of Tempests",
        "es": "Tomo de Tormentas",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 1,
        "rarity": "epic",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_BOOK,
        "palette": pal(b="#16356b", B="#2b6cc4", h="#d9a100", H="#fff15c"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:book", f"{MOD_ID}:mana_crystal", "minecraft:copper_ingot"],
            "result": {"id": f"{MOD_ID}:storm_tome", "count": 1},
        },
    },
    {
        "id": "respec_scroll",
        "en": "Scroll of Rebirth (Respec)",
        "es": "Pergamino de Reinicio RPG",
        "template": "minecraft:carrot_on_a_stick",
        "max_stack_size": 16,
        "rarity": "rare",
        "parent": "minecraft:item/generated",
        "sprite": SPRITE_SCROLL,
        "palette": pal(a="#1c8c6e", A="#59f2c9"),
        "recipe": {
            "type": "minecraft:crafting_shapeless",
            "ingredients": ["minecraft:paper", f"{MOD_ID}:mana_crystal", "minecraft:gold_nugget"],
            "result": {"id": f"{MOD_ID}:respec_scroll", "count": 1},
        },
    },
]

# --- Block definitions (ONLY allowed Horizon 0.2 keys) ---
BLOCKS: list[dict] = [
    {
        "id": "altar_rpg",
        "en": "Soulbound Class Altar",
        "es": "Altar de Clases Soulbound",
        "template": "minecraft:amethyst_block",
        "properties": {
            "hardness": 3.0,
            "explosion_resistance": 6.0,
            "light": 11,
            "requires_tool": False,
            "sounds": "minecraft:amethyst_block",
            "map_color": 24,
        },
        "mineable": "pickaxe",
        "sprite": SPRITE_BLOCK_ALTAR,
        "palette": pal(d="#241c38", D="#3c2f5c", a="#5628b0", A="#a86eff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["GMG", "MBM", "OOO"],
            "key": {
                "G": "minecraft:gold_ingot",
                "M": f"{MOD_ID}:mana_crystal",
                "B": "minecraft:book",
                "O": "minecraft:obsidian",
            },
            "result": {"id": f"{MOD_ID}:altar_rpg", "count": 1},
        },
    },
    {
        "id": "mana_crystal_block",
        "en": "Block of Mana Crystal",
        "es": "Bloque de Cristal de Maná",
        "template": "minecraft:amethyst_block",
        "properties": {
            "hardness": 2.5,
            "explosion_resistance": 4.0,
            "light": 14,
            "requires_tool": False,
            "sounds": "minecraft:amethyst_block",
            "map_color": 31,
        },
        "mineable": "pickaxe",
        "sprite": SPRITE_BLOCK_CRYSTAL,
        "palette": pal(a="#165094", A="#38c2ff"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["MM", "MM"],
            "key": {"M": f"{MOD_ID}:mana_crystal"},
            "result": {"id": f"{MOD_ID}:mana_crystal_block", "count": 1},
        },
    },
    {
        "id": "cat_plushie",
        "en": "Kitty Plushie",
        "es": "Peluche de Gatito",
        "template": "minecraft:pink_wool",
        "properties": {
            "hardness": 0.6,
            "explosion_resistance": 1.0,
            "light": 0,
            "requires_tool": False,
            "sounds": "minecraft:pink_wool",
            "map_color": 20,
        },
        "mineable": "none",
        "sprite": SPRITE_BLOCK_PLUSH,
        "palette": pal(b="#c97b42", B="#ffb878", p="#e06b8e", P="#ffb8ce"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["W W", "WPW", "WWW"],
            "key": {"W": "minecraft:orange_wool", "P": "minecraft:pink_wool"},
            "result": {"id": f"{MOD_ID}:cat_plushie", "count": 1},
        },
    },
    {
        "id": "bear_plushie",
        "en": "Teddy Bear Plushie",
        "es": "Peluche de Osito",
        "template": "minecraft:brown_wool",
        "properties": {
            "hardness": 0.6,
            "explosion_resistance": 1.0,
            "light": 0,
            "requires_tool": False,
            "sounds": "minecraft:brown_wool",
            "map_color": 26,
        },
        "mineable": "none",
        "sprite": SPRITE_BLOCK_PLUSH,
        "palette": pal(b="#5c3921", B="#9e663d", p="#c49468", P="#f0d1b1"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["W W", "WPW", "WWW"],
            "key": {"W": "minecraft:brown_wool", "P": "minecraft:white_wool"},
            "result": {"id": f"{MOD_ID}:bear_plushie", "count": 1},
        },
    },
    {
        "id": "couple_frame",
        "en": "Couple Heart Frame",
        "es": "Cuadro de Pareja",
        "template": "minecraft:oak_planks",
        "properties": {
            "hardness": 1.2,
            "explosion_resistance": 2.0,
            "light": 4,
            "requires_tool": False,
            "sounds": "minecraft:oak_planks",
            "map_color": 13,
        },
        "mineable": "axe",
        "sprite": SPRITE_BLOCK_FRAME,
        "palette": pal(w="#6e4522", W="#ad7442", r="#c71847", R="#ff4778"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["PPP", "PRP", "PPP"],
            "key": {"P": "minecraft:oak_planks", "R": "minecraft:pink_dye"},
            "result": {"id": f"{MOD_ID}:couple_frame", "count": 1},
        },
    },
    {
        "id": "love_mailbox",
        "en": "Love Letter Mailbox",
        "es": "Buzón de Cartas de Amor",
        "template": "minecraft:oak_planks",
        "properties": {
            "hardness": 1.5,
            "explosion_resistance": 3.0,
            "light": 2,
            "requires_tool": False,
            "sounds": "minecraft:oak_planks",
            "map_color": 28,
        },
        "mineable": "axe",
        "sprite": SPRITE_BLOCK_MAILBOX,
        "palette": pal(r="#991a3e", R="#e0436f"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": ["IRI", "ILI", " P "],
            "key": {"I": "minecraft:iron_ingot", "R": "minecraft:red_dye", "L": f"{MOD_ID}:love_letter", "P": "minecraft:oak_planks"},
            "result": {"id": f"{MOD_ID}:love_mailbox", "count": 1},
        },
    },
    {
        "id": "enchanted_campfire",
        "en": "Soulbound Arcane Hearth",
        "es": "Fogata Mágica de Pareja",
        "template": "minecraft:glowstone",
        "properties": {
            "hardness": 2.0,
            "explosion_resistance": 4.0,
            "light": 15,
            "requires_tool": False,
            "sounds": "minecraft:oak_planks",
            "map_color": 15,
        },
        "mineable": "axe",
        "sprite": SPRITE_BLOCK_CAMPFIRE,
        "palette": pal(w="#4d2c19", W="#784628", f="#c73400", F="#ffaa2b", d="#2e2936", D="#524a61"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" M ", "SFS", "PPP"],
            "key": {"M": f"{MOD_ID}:mana_crystal", "S": "minecraft:stick", "F": "minecraft:coal", "P": "minecraft:oak_planks"},
            "result": {"id": f"{MOD_ID}:enchanted_campfire", "count": 1},
        },
    },
    {
        "id": "star_lantern",
        "en": "Celestial Star Lantern",
        "es": "Farol Estelar Mágico",
        "template": "minecraft:sea_lantern",
        "properties": {
            "hardness": 1.5,
            "explosion_resistance": 3.0,
            "light": 15,
            "requires_tool": False,
            "sounds": "minecraft:amethyst_block",
            "map_color": 30,
        },
        "mineable": "pickaxe",
        "sprite": SPRITE_BLOCK_LANTERN,
        "palette": pal(a="#1c56b0", A="#69d2ff", d="#292440", D="#4c4373"),
        "recipe": {
            "type": "minecraft:crafting_shaped",
            "pattern": [" G ", "GMG", " G "],
            "key": {"G": "minecraft:gold_nugget", "M": f"{MOD_ID}:mana_crystal"},
            "result": {"id": f"{MOD_ID}:star_lantern", "count": 2},
        },
    },
]


def main() -> None:
    MOD_DIR.mkdir(parents=True, exist_ok=True)

    # horizon-mod.toml
    (MOD_DIR / "horizon-mod.toml").write_text(
        f'''id = "{MOD_ID}"
name = "Soulbound RPG"
version = "2.2.0"
description = "Full Duo + RPG mod for Horizon: Right-Click Spells, 3 Visual Chest GUIs, Druid Beast Tamer (capture & command animals!), Starter Cottage, 10 classes, 30-node skill tree, 4 RPG stats, 24 animated spells, 33 items & 8 blocks."
authors = ["Manu & Partner"]
license = "MIT"
api = "0.2"
side = "both"
capabilities = ["registries"]
''',
        encoding="utf-8",
    )

    lang_en: dict[str, str] = {f"itemGroup.{MOD_ID}": "Soulbound RPG"}
    lang_es: dict[str, str] = {f"itemGroup.{MOD_ID}": "Soulbound RPG"}

    # Items
    for it in ITEMS:
        iid = it["id"]
        write_json(
            MOD_DIR / f"data/{MOD_ID}/horizon/item/{iid}.json",
            {
                "template": it["template"],
                "max_stack_size": it["max_stack_size"],
                "rarity": it["rarity"],
            },
        )
        write_json(MOD_DIR / f"data/{MOD_ID}/recipe/{iid}.json", it["recipe"])
        write_json(
            MOD_DIR / f"assets/{MOD_ID}/items/{iid}.json",
            {"model": {"type": "minecraft:model", "model": f"{MOD_ID}:item/{iid}"}},
        )
        write_json(
            MOD_DIR / f"assets/{MOD_ID}/models/item/{iid}.json",
            {"parent": it["parent"], "textures": {"layer0": f"{MOD_ID}:item/{iid}"}},
        )
        write_png_16x16(
            MOD_DIR / f"assets/{MOD_ID}/textures/item/{iid}.png",
            it["sprite"],
            it["palette"],
        )
        lang_en[f"item.{MOD_ID}.{iid}"] = it["en"]
        lang_es[f"item.{MOD_ID}.{iid}"] = it["es"]

    # Blocks
    pickaxe_blocks: list[str] = []
    axe_blocks: list[str] = []
    for bl in BLOCKS:
        bid = bl["id"]
        write_json(
            MOD_DIR / f"data/{MOD_ID}/horizon/block/{bid}.json",
            {
                "template": bl["template"],
                "properties": bl["properties"],
                "item": True,
            },
        )
        write_json(MOD_DIR / f"data/{MOD_ID}/recipe/{bid}.json", bl["recipe"])
        write_json(
            MOD_DIR / f"data/{MOD_ID}/loot_table/blocks/{bid}.json",
            {
                "type": "minecraft:block",
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [{"type": "minecraft:item", "name": f"{MOD_ID}:{bid}"}],
                        "conditions": [{"type": "minecraft:survives_explosion"}],
                    }
                ],
                "random_sequence": f"{MOD_ID}:blocks/{bid}",
            },
        )
        write_json(
            MOD_DIR / f"assets/{MOD_ID}/blockstates/{bid}.json",
            {"variants": {"": {"model": f"{MOD_ID}:block/{bid}"}}},
        )
        write_json(
            MOD_DIR / f"assets/{MOD_ID}/models/block/{bid}.json",
            {"parent": "minecraft:block/cube_all", "textures": {"all": f"{MOD_ID}:block/{bid}"}},
        )
        write_json(
            MOD_DIR / f"assets/{MOD_ID}/items/{bid}.json",
            {"model": {"type": "minecraft:model", "model": f"{MOD_ID}:block/{bid}"}},
        )
        write_png_16x16(
            MOD_DIR / f"assets/{MOD_ID}/textures/block/{bid}.png",
            bl["sprite"],
            bl["palette"],
        )
        lang_en[f"block.{MOD_ID}.{bid}"] = bl["en"]
        lang_es[f"block.{MOD_ID}.{bid}"] = bl["es"]
        if bl["mineable"] == "pickaxe":
            pickaxe_blocks.append(f"{MOD_ID}:{bid}")
        elif bl["mineable"] == "axe":
            axe_blocks.append(f"{MOD_ID}:{bid}")

    if pickaxe_blocks:
        write_json(MOD_DIR / "data/minecraft/tags/block/mineable/pickaxe.json", {"values": pickaxe_blocks})
    if axe_blocks:
        write_json(MOD_DIR / "data/minecraft/tags/block/mineable/axe.json", {"values": axe_blocks})

    # Language files (English + Spanish Spain & LatAm)
    write_json(MOD_DIR / f"assets/{MOD_ID}/lang/en_us.json", lang_en)
    write_json(MOD_DIR / f"assets/{MOD_ID}/lang/es_es.json", lang_es)
    write_json(MOD_DIR / f"assets/{MOD_ID}/lang/es_mx.json", lang_es)

    # Mod icon
    write_png_16x16(MOD_DIR / "icon.png", SPRITE_RING, pal())

    print(f"Generated Content Mod: {len(ITEMS)} items, {len(BLOCKS)} blocks in {MOD_DIR}")


if __name__ == "__main__":
    main()
