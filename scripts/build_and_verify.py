#!/usr/bin/env python3
"""Validate all Soulbound RPG mod + datapack files and build dist/ packages."""

from __future__ import annotations

import json
import re
import struct
import tomllib
import zipfile
from pathlib import Path

MOD_ID = "soulbound_rpg"
ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = ROOT / MOD_ID
DP_DIR = ROOT / "datapack"
DIST_DIR = ROOT / "dist"

ALLOWED_ITEM_KEYS = {"template", "max_stack_size", "rarity"}
ALLOWED_BLOCK_KEYS = {"template", "properties", "item", "shapes", "state_properties", "default_state"}
ALLOWED_BLOCK_PROPS = {"hardness", "explosion_resistance", "light", "requires_tool", "friction", "map_color", "sounds"}
ALLOWED_RARITIES = {"common", "uncommon", "rare", "epic"}


def verify_png(path: Path) -> None:
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"Invalid PNG header: {path}"
    w, h = struct.unpack(">II", data[16:24])
    assert (w, h) == (16, 16), f"Expected 16x16 PNG at {path}, got {w}x{h}"


def verify_content_mod() -> tuple[set[str], set[str]]:
    manifest = tomllib.loads((MOD_DIR / "horizon-mod.toml").read_text(encoding="utf-8"))
    assert manifest["id"] == MOD_ID
    assert manifest["api"] == "0.2"
    assert manifest["side"] == "both"
    assert "registries" in manifest["capabilities"]

    # Validate all JSON files parse
    for jf in MOD_DIR.rglob("*.json"):
        json.loads(jf.read_text(encoding="utf-8"))

    lang_en = json.loads((MOD_DIR / f"assets/{MOD_ID}/lang/en_us.json").read_text(encoding="utf-8"))
    lang_es = json.loads((MOD_DIR / f"assets/{MOD_ID}/lang/es_es.json").read_text(encoding="utf-8"))
    lang_mx = json.loads((MOD_DIR / f"assets/{MOD_ID}/lang/es_mx.json").read_text(encoding="utf-8"))

    items: set[str] = set()
    for p in (MOD_DIR / f"data/{MOD_ID}/horizon/item").glob("*.json"):
        iid = p.stem
        items.add(iid)
        d = json.loads(p.read_text(encoding="utf-8"))
        unknown = set(d.keys()) - ALLOWED_ITEM_KEYS
        assert not unknown, f"Unknown item keys in {p}: {unknown}"
        assert d.get("rarity", "common") in ALLOWED_RARITIES, f"Bad rarity in {p}"
        assert 1 <= d.get("max_stack_size", 64) <= 99, f"Bad stack size in {p}"
        assert (MOD_DIR / f"assets/{MOD_ID}/items/{iid}.json").is_file(), f"Missing item def for {iid}"
        assert (MOD_DIR / f"assets/{MOD_ID}/models/item/{iid}.json").is_file(), f"Missing item model for {iid}"
        verify_png(MOD_DIR / f"assets/{MOD_ID}/textures/item/{iid}.png")
        for lang in (lang_en, lang_es, lang_mx):
            assert f"item.{MOD_ID}.{iid}" in lang, f"Missing translation for item.{MOD_ID}.{iid}"

    blocks: set[str] = set()
    for p in (MOD_DIR / f"data/{MOD_ID}/horizon/block").glob("*.json"):
        bid = p.stem
        blocks.add(bid)
        d = json.loads(p.read_text(encoding="utf-8"))
        unknown = set(d.keys()) - ALLOWED_BLOCK_KEYS
        assert not unknown, f"Unknown block keys in {p}: {unknown}"
        unknown_p = set(d.get("properties", {}).keys()) - ALLOWED_BLOCK_PROPS
        assert not unknown_p, f"Unknown block properties in {p}: {unknown_p}"
        assert (MOD_DIR / f"data/{MOD_ID}/loot_table/blocks/{bid}.json").is_file(), f"Missing loot table for {bid}"
        assert (MOD_DIR / f"assets/{MOD_ID}/blockstates/{bid}.json").is_file(), f"Missing blockstate for {bid}"
        assert (MOD_DIR / f"assets/{MOD_ID}/models/block/{bid}.json").is_file(), f"Missing block model for {bid}"
        assert (MOD_DIR / f"assets/{MOD_ID}/items/{bid}.json").is_file(), f"Missing block item def for {bid}"
        verify_png(MOD_DIR / f"assets/{MOD_ID}/textures/block/{bid}.png")
        for lang in (lang_en, lang_es, lang_mx):
            assert f"block.{MOD_ID}.{bid}" in lang, f"Missing translation for block.{MOD_ID}.{bid}"

    verify_png(MOD_DIR / "icon.png")

    # Verify all custom item/block references in recipes exist
    valid_ids = items | blocks
    for rf in (MOD_DIR / f"data/{MOD_ID}/recipe").glob("*.json"):
        txt = rf.read_text(encoding="utf-8")
        for m in re.findall(rf"{MOD_ID}:([a-z0-9_]+)", txt):
            assert m in valid_ids, f"Recipe {rf.name} references unknown {MOD_ID}:{m}"

    return items, blocks


def verify_datapack(items: set[str], blocks: set[str]) -> None:
    mcmeta = json.loads((DP_DIR / "pack.mcmeta").read_text(encoding="utf-8"))
    assert "pack" in mcmeta and "pack_format" in mcmeta["pack"]

    for jf in DP_DIR.rglob("*.json"):
        json.loads(jf.read_text(encoding="utf-8"))

    fn_root = DP_DIR / f"data/{MOD_ID}/function"
    pred_root = DP_DIR / f"data/{MOD_ID}/predicate"
    valid_ids = items | blocks

    # Check function tags
    for tag_name in ("load", "tick"):
        tag = json.loads((DP_DIR / f"data/minecraft/tags/function/{tag_name}.json").read_text(encoding="utf-8"))
        for ref in tag["values"]:
            rel = ref.split(":", 1)[1]
            assert (fn_root / f"{rel}.mcfunction").is_file(), f"Tag {tag_name} points to missing function {ref}"

    # Check every mcfunction
    fn_files = list(fn_root.rglob("*.mcfunction"))
    assert fn_files, "No mcfunction files found"
    valid_chat_colors = {
        "black", "dark_blue", "dark_green", "dark_aqua", "dark_red", "dark_purple",
        "gold", "gray", "dark_gray", "blue", "green", "aqua", "red",
        "light_purple", "yellow", "white",
    }
    for f in fn_files:
        txt = f.read_text(encoding="utf-8")
        assert "clickEvent" not in txt and "hoverEvent" not in txt, f"Legacy pre-1.21.5 tellraw key in {f}"
        assert "minecraft:generic." not in txt, f"Legacy pre-1.21.2 attribute prefix in {f}"
        assert "unless tag " not in txt, f"Invalid execute syntax 'unless tag' in {f}"
        for col in re.findall(r'"?color"?\s*:\s*"([a-z_]+)"', txt):
            assert col in valid_chat_colors, f"Invalid Minecraft chat color '{col}' in {f.name}"
        for ref in re.findall(rf"function {MOD_ID}:([a-z0-9_/]+)", txt):
            assert (fn_root / f"{ref}.mcfunction").is_file(), f"{f.name} calls missing function {MOD_ID}:{ref}"
        for pref in re.findall(rf"predicate {MOD_ID}:([a-z0-9_/]+)", txt):
            assert (pred_root / f"{pref}.json").is_file(), f"{f.name} checks missing predicate {MOD_ID}:{pref}"
        # Check custom give/block references
        for m in re.findall(rf"(?:give @\S+|if block \S+ \S+ \S+) {MOD_ID}:([a-z0-9_]+)", txt):
            assert m in valid_ids, f"{f.name} references unknown item/block {MOD_ID}:{m}"

    # Check predicates reference real items and use 26.3 "type" key (not legacy "condition")
    for pf in pred_root.rglob("*.json"):
        txt = pf.read_text(encoding="utf-8")
        pdata = json.loads(txt)
        assert "type" in pdata and "condition" not in pdata, f"Predicate {pf.name} must use 26.3 'type' key"
        for m in re.findall(rf"{MOD_ID}:([a-z0-9_]+)", txt):
            assert m in valid_ids, f"Predicate {pf.name} references unknown {MOD_ID}:{m}"


def zip_dir(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(src.rglob("*")):
            if file_path.is_file():
                arcname = file_path.relative_to(src).as_posix()
                zf.write(file_path, arcname)


def main() -> None:
    items, blocks = verify_content_mod()
    verify_datapack(items, blocks)
    hmod_path = DIST_DIR / f"{MOD_ID}.hmod"
    dp_zip = DIST_DIR / f"{MOD_ID}_datapack.zip"
    zip_dir(MOD_DIR, hmod_path)
    zip_dir(DP_DIR, dp_zip)
    print(f"OK! Verified {len(items)} items, {len(blocks)} blocks, and all datapack functions/predicates.")
    print(f"Built: {hmod_path} ({hmod_path.stat().st_size} bytes)")
    print(f"Built: {dp_zip} ({dp_zip.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
