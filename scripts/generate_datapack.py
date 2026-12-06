#!/usr/bin/env python3
"""Generate the Soulbound RPG v2.0.0 Datapack (Minecraft 26.3 / Horizon Rust).

Features:
- 10 Classes (Warrior, Mage, Healer, Ranger, Rogue, Paladin, Necromancer, Bard, Druid, Chronomancer)
- 30-Node Skill Tree (6 branches x 5 tiers) + Respec Scroll
- 4 Distributable RPG Attributes (STR, INT, VIT, AGI)
- 24 Active Spells with multi-tick animated VFX (flying projectiles, falling arrows, rings, helices, wings, black hole, starfall, real landing Meteor Leap)
- 3 Quick-Spell Slots
- Full Duo & Cozy Suite + Couple Bond Levels (1..10) + Enchanted Campfire
"""

from __future__ import annotations

import json
import math
import shutil
from pathlib import Path

NS = "soulbound_rpg"
ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack"
FN = DP / "data" / NS / "function"
PRED = DP / "data" / NS / "predicate"

ENEMY_SEL = "@e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast]"
HOSTILE_SAFE_SEL = "@e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,type=!minecraft:villager,type=!minecraft:cat,type=!minecraft:wolf,tag=!sr_ally,tag=!sr_beast]"
ANIMAL_TYPES = [
    "minecraft:wolf",
    "minecraft:fox",
    "minecraft:polar_bear",
    "minecraft:cat",
    "minecraft:panda",
    "minecraft:horse",
    "minecraft:llama",
    "minecraft:goat",
    "minecraft:cow",
    "minecraft:sheep",
    "minecraft:pig",
    "minecraft:chicken",
    "minecraft:bee",
    "minecraft:iron_golem",
    "minecraft:axolotl",
]


def w_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def w_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def tr_btn(label: str, color: str, trigger_id: int, hover: str, bold: bool = True) -> dict:
    return {
        "text": label,
        "color": color,
        "bold": bold,
        "click_event": {"action": "run_command", "command": f"/trigger sr_act set {trigger_id}"},
        "hover_event": {"action": "show_text", "value": hover},
    }


def tellraw(target: str, components: object) -> str:
    return f"tellraw {target} {json.dumps(components, ensure_ascii=False)}"


def to_snbt(obj: object) -> str:
    """Convert Python primitives/dicts/lists into valid Minecraft 1.21.5+/26.3 SNBT."""
    if isinstance(obj, bool):
        return "true" if obj else "false"
    if isinstance(obj, int):
        return str(obj)
    if isinstance(obj, str):
        return json.dumps(obj, ensure_ascii=False)
    if isinstance(obj, list):
        return "[" + ",".join(to_snbt(x) for x in obj) + "]"
    if isinstance(obj, dict):
        return "{" + ",".join(f"{k}:{to_snbt(v)}" for k, v in obj.items()) + "}"
    raise TypeError(f"Unsupported SNBT value: {type(obj)}")


def bk_txt(text: str, color: str = "black", bold: bool = False, underlined: bool = False) -> dict:
    d: dict[str, object] = {"text": text, "color": color}
    if bold:
        d["bold"] = True
    if underlined:
        d["underlined"] = True
    return d


def bk_cmd(label: str, color: str, trigger_id: int, bold: bool = True) -> dict:
    return {
        "text": label,
        "color": color,
        "bold": bold,
        "click_event": {"action": "run_command", "command": f"/trigger sr_act set {trigger_id}"},
    }


def bk_page(label: str, color: str, page: int, bold: bool = True) -> dict:
    return {
        "text": label,
        "color": color,
        "bold": bold,
        "click_event": {"action": "change_page", "page": page},
    }


# --- Geometric VFX helpers ---
def ring_particles(particle: str, radius: float, points: int, y: float = 0.2, phase: float = 0.0, speed: float = 0.0, count: int = 1) -> list[str]:
    cmds = []
    for i in range(points):
        ang = phase + (2.0 * math.pi * i) / points
        dx = round(math.cos(ang) * radius, 2)
        dz = round(math.sin(ang) * radius, 2)
        cmds.append(f"particle {particle} ~{dx} ~{round(y, 2)} ~{dz} 0 0 0 {speed} {count} force")
    return cmds


def helix_particles(particle: str, radius: float, y: float, angle: float, arms: int = 2) -> list[str]:
    cmds = []
    for k in range(arms):
        a = angle + (2.0 * math.pi * k) / arms
        dx = round(math.cos(a) * radius, 2)
        dz = round(math.sin(a) * radius, 2)
        cmds.append(f"particle {particle} ~{dx} ~{round(y, 2)} ~{dz} 0.02 0.02 0.02 0.01 2 force")
    return cmds


def phoenix_wings(y_off: float, spread: float) -> list[str]:
    """Symmetrical sweeping phoenix wings in local ^left ^up ^back coordinates."""
    cmds = []
    for i in range(1, 7):
        frac = i / 6.0
        lx = round(frac * spread, 2)
        ly = round(y_off + math.sin(frac * math.pi * 0.85) * 1.4, 2)
        lz = round(-0.5 - frac * 0.6, 2)
        p = "minecraft:flame" if i % 2 == 1 else "minecraft:soul_fire_flame"
        cmds.append(f"particle {p} ^{lx} ^{ly} ^{lz} 0.05 0.05 0.05 0.02 2 force")
        cmds.append(f"particle {p} ^-{lx} ^{ly} ^{lz} 0.05 0.05 0.05 0.02 2 force")
        if i >= 4:
            cmds.append(f"particle minecraft:end_rod ^{lx} ^{round(ly + 0.25, 2)} ^{lz} 0 0 0 0.01 1 force")
            cmds.append(f"particle minecraft:end_rod ^-{lx} ^{round(ly + 0.25, 2)} ^{lz} 0 0 0 0.01 1 force")
    return cmds


# --- Data tables ---
# Trigger map:
# 1=Hub, 2=Classes, 3=Skills P1 (Combate/Magia/Exploracion), 13=Skills P2 (Pareja/Elemental/Arcana)
# 4=Spells P1 (Elemental), 14=Spells P2 (Luz & Pareja), 15=Spells P3 (Combate & Sombras), 16=Spells P4 (Arcana & Definitivas)
# 5=Duo Menu, 6=Quests, 7=Guide, 8=Toggle HUD, 9=Starter Kit, 10=Stats Menu, 11=Cycle Quick Slot, 12=Respec
# 21..24 = Spend Stat Point (STR, INT, VIT, AGI)
# 101..110 = Select Class 1..10
# 201..230 = Unlock Skill 1..30
# 301..324 = Cast Spell 1..24
# 401..424 = Equip Spell 1..24 into active Quick Slot
# 501=Link, 502=Ring TP, 503=Pouch, 504=Love Letter, 505=Next Quest

CLASSES = [
    (1, "Guerrero", "red", "Tanque melee: +6 HP, Resistencia, Espada Solar. Insignia: Grito de Guerra", 3, "warrior_emblem", "sun_blade", "TANQUE DE VANGUARDIA"),
    (2, "Mago", "aqua", "Maestro arcano: +60 Maná max, regen rápida. Insignia: Bola de Fuego", 4, "mage_emblem", "arcane_wand", "SEÑOR DE LAS LLAMAS"),
    (3, "Sanador", "green", "Soporte vital: +25 Maná, curación potenciada. Insignia: Luz Curativa", 5, "healer_emblem", "healing_charm", "LUZ DE LA PAREJA"),
    (4, "Arquero", "green", "Cazador ágil: Velocidad, Arco Lunar. Insignia: Lluvia de Flechas", 6, "ranger_emblem", "moon_bow", "TIRADOR CELESTE"),
    (5, "Asesino", "dark_purple", "Sigilo letal: Velocidad II agachado, Daga Sombría. Insignia: Paso Sombrío", 7, "rogue_emblem", "shadow_dagger", "SOMBRA RELÁMPAGO"),
    (6, "Paladín", "gold", "Protector sagrado: +4 HP, +4 Armadura. Insignia: Égida Sagrada", 8, "paladin_emblem", "sun_blade", "ESCUDO INQUEBRANTABLE"),
    (7, "Nigromante", "dark_aqua", "Magia oscura: +30 Maná, robo de vida al matar. Insignia: Cosecha de Almas", 9, "necro_emblem", "frost_staff", "COSECHADOR DE ALMAS"),
    (8, "Bardo", "light_purple", "Potenciador Dúo: aura de pareja 35 bloques. Insignia: Melodía Estelar", 10, "bard_emblem", "arcane_wand", "ARMONÍA ESTELAR"),
    (9, "Druida", "dark_green", "Señor de Bestias: captura animales para que peleen por ti + Santuario del Bosque", 18, "druid_emblem", "druid_staff", "SEÑOR DE LAS BESTIAS"),
    (10, "Cronomante", "blue", "Señor del tiempo: +40 Maná, -20% cooldown. Insignia: Burbuja Temporal", 19, "chrono_emblem", "chrono_hourglass", "MAESTRO DEL TIEMPO"),
]

# 30 Skills: (idx 1..30, suffix, branch, tier 1..5, name, desc, prereq_or_None, auto_spell_id_or_None)
SKILLS = [
    # 1. Combate
    (1, "sk_c1", "Combate", 1, "Filo Afilado", "+Fuerza pasiva en combate", None, None),
    (2, "sk_c2", "Combate", 2, "Piel de Hierro", "+4 Armadura base permanente", "sk_c1", None),
    (3, "sk_c3", "Combate", 3, "Furia de Batalla", "Al matar un mob: Fuerza II + Velocidad", "sk_c2", None),
    (4, "sk_c4", "Combate", 4, "Torbellino de Espada", "Desbloquea el hechizo Torbellino de Espada", "sk_c3", 20),
    (5, "sk_c5", "Combate", 5, "Maestría de Combo", "Los Combos Solar-Lunar hacen el doble de daño", "sk_c4", None),
    # 2. Magia
    (6, "sk_m1", "Magia", 1, "Fuente de Maná", "+40 Maná máximo permanente", None, None),
    (7, "sk_m2", "Magia", 2, "Flujo Arcano", "+50% velocidad de regeneración de maná", "sk_m1", None),
    (8, "sk_m3", "Magia", 3, "Maestría Elemental", "-25% coste de maná en todos los hechizos", "sk_m2", None),
    (9, "sk_m4", "Magia", 4, "Eco Mágico", "-30% enfriamiento de todos los hechizos", "sk_m3", None),
    (10, "sk_m5", "Magia", 5, "Sobrecarga Arcana", "Hechizos hacen daño mágico extra y +30 Maná max", "sk_m4", None),
    # 3. Exploracion
    (11, "sk_e1", "Exploración", 1, "Vitalidad", "+4 corazones permanentes (+8 HP)", None, None),
    (12, "sk_e2", "Exploración", 2, "Minero Maestro", "Prisa II permanente al sostener un pico", "sk_e1", None),
    (13, "sk_e3", "Exploración", 3, "Pasos Ligeros", "Velocidad I + Caída Lenta al agacharse", "sk_e2", None),
    (14, "sk_e4", "Exploración", 4, "Ojo de Tesoro", "Suerte + Visión Nocturna automática", "sk_e3", None),
    (15, "sk_e5", "Exploración", 5, "Alma Inmortal", "+2 corazones extra y Resistencia al Fuego", "sk_e4", None),
    # 4. Pareja
    (16, "sk_d1", "Pareja", 1, "Aura del Corazón", "Estar juntos da Regeneración + Fuerza I", None, None),
    (17, "sk_d2", "Pareja", 2, "Vínculo Veloz", "Cooldown del Anillo reducido a la mitad (15s)", "sk_d1", None),
    (18, "sk_d3", "Pareja", 3, "Ángel Guardián", "Revivir a tu pareja la cura al 100% + Absorción III", "sk_d2", None),
    (19, "sk_d4", "Pareja", 4, "Sinergia de XP", "+40% XP RPG cuando están juntos", "sk_d3", None),
    (20, "sk_d5", "Pareja", 5, "Latido Compartido", "Desbloquea el hechizo Latido Compartido (cura + pasa maná)", "sk_d4", 23),
    # 5. Elemental
    (21, "sk_el1", "Elemental", 1, "Lanza de Hielo", "Desbloquea el proyectil Lanza de Hielo", None, 11),
    (22, "sk_el2", "Elemental", 2, "Fisura de Magma", "Desbloquea erupción lineal Fisura de Magma", "sk_el1", 12),
    (23, "sk_el3", "Elemental", 3, "Tormenta de Rayos", "Desbloquea nube tormentosa con rayos reales", "sk_el2", 13),
    (24, "sk_el4", "Elemental", 4, "Nova de Hielo", "Desbloquea 3 anillos expansivos Nova de Hielo", "sk_el3", 14),
    (25, "sk_el5", "Elemental", 5, "Salto Meteórico", "Desbloquea salto y cráter meteórico al aterrizar", "sk_el4", 15),
    # 6. Arcana & Definitivas
    (26, "sk_a1", "Arcana", 1, "Rayo Encadenado", "Desbloquea Rayo Encadenado (salta entre 4 mobs)", None, 16),
    (27, "sk_a2", "Arcana", 2, "Orbe Gravitacional", "Desbloquea Agujero Negro que atrae enemigos", "sk_a1", 17),
    (28, "sk_a3", "Arcana", 3, "Guardianes Espectrales", "Desbloquea invocación de 2 lobos espectrales", "sk_a2", 21),
    (29, "sk_a4", "Arcana", 4, "Lluvia Estelar", "Desbloquea bombardeo celeste Lluvia Estelar", "sk_a3", 22),
    (30, "sk_a5", "Arcana", 5, "Fénix Dual", "Desbloquea la Definitiva de Pareja: Fénix Dual", "sk_a4", 24),
]

# 24 Spells: (id, fn_name, display, school_page 1..4, mana_cost, cd_ticks, req_desc, req_cond)
# school_page: 1=Elemental, 2=Luz & Pareja, 3=Combate & Sombras, 4=Arcana & Definitivas
SPELLS = [
    (1, "dash", "Impulso Arcano", 3, 15, 70, "Universal", ""),
    (2, "sunflash", "Destello Solar", 2, 15, 110, "Universal", ""),
    (3, "warcry", "Grito de Guerra", 3, 25, 150, "Guerrero", "if score @s sr_class matches 1"),
    (4, "fireball", "Bola de Fuego Arcana", 1, 28, 90, "Mago", "if score @s sr_class matches 2"),
    (5, "heal_light", "Luz Curativa", 2, 25, 130, "Sanador", "if score @s sr_class matches 3"),
    (6, "arrow_rain", "Lluvia de Flechas", 3, 30, 140, "Arquero", "if score @s sr_class matches 4"),
    (7, "shadow_step", "Paso Sombrío", 3, 25, 130, "Asesino", "if score @s sr_class matches 5"),
    (8, "holy_aegis", "Égida Sagrada", 2, 35, 190, "Paladín", "if score @s sr_class matches 6"),
    (9, "soul_harvest", "Cosecha de Almas", 3, 35, 150, "Nigromante", "if score @s sr_class matches 7"),
    (10, "star_melody", "Melodía Estelar", 2, 30, 190, "Bardo", "if score @s sr_class matches 8"),
    (11, "ice_lance", "Lanza de Hielo", 1, 24, 80, "Elemental 1", "if score @s sr_sk_el1 matches 1.."),
    (12, "magma_fissure", "Fisura de Magma", 1, 35, 160, "Elemental 2", "if score @s sr_sk_el2 matches 1.."),
    (13, "storm", "Tormenta de Rayos", 1, 45, 220, "Elemental 3", "if score @s sr_sk_el3 matches 1.."),
    (14, "frost_nova", "Nova de Hielo", 1, 40, 190, "Elemental 4", "if score @s sr_sk_el4 matches 1.."),
    (15, "meteor_leap", "Salto Meteórico", 1, 45, 220, "Elemental 5", "if score @s sr_sk_el5 matches 1.."),
    (16, "chain_lightning", "Rayo Encadenado", 4, 38, 160, "Arcana 1", "if score @s sr_sk_a1 matches 1.."),
    (17, "gravity_orb", "Orbe Gravitacional", 4, 48, 240, "Arcana 2", "if score @s sr_sk_a2 matches 1.."),
    (18, "grove_sanctuary", "Santuario del Bosque", 2, 35, 200, "Druida", "if score @s sr_class matches 9"),
    (19, "chrono_bubble", "Burbuja Temporal", 4, 45, 240, "Cronomante", "if score @s sr_class matches 10"),
    (20, "blade_vortex", "Torbellino de Espada", 3, 32, 150, "Combate 4", "if score @s sr_sk_c4 matches 1.."),
    (21, "summon_spirits", "Guardianes Espectrales", 4, 50, 320, "Arcana 3", "if score @s sr_sk_a3 matches 1.."),
    (22, "starfall", "Lluvia Estelar", 4, 60, 300, "Arcana 4", "if score @s sr_sk_a4 matches 1.."),
    (23, "soul_tether", "Latido Compartido", 2, 40, 200, "Pareja 5", "if score @s sr_sk_d5 matches 1.."),
    (24, "dual_phoenix", "Fénix Dual", 4, 70, 400, "Arcana 5", "if score @s sr_sk_a5 matches 1.."),
]


def build_predicates() -> None:
    w_json(PRED / "is_sneaking.json", {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_sneaking": True}}})
    w_json(
        PRED / "is_falling.json",
        {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"movement": {"y": {"max": -0.35}}, "flags": {"is_sneaking": True}}},
    )
    held_items = [
        "rpg_grimoire",
        "soul_ring",
        "duo_pouch",
        "love_letter",
        "arcane_wand",
        "frost_staff",
        "phoenix_feather",
        "healing_charm",
        "sun_blade",
        "moon_bow",
        "shadow_dagger",
        "mana_crystal",
        "cozy_coffee",
        "strawberry_cake",
        "spicy_ramen",
        "hot_chocolate",
        "mana_potion",
        "chrono_hourglass",
        "druid_staff",
        "beast_orb",
        "gravity_orb",
        "storm_tome",
        "respec_scroll",
    ]
    for item in held_items:
        w_json(
            PRED / f"hold_{item}.json",
            {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"equipment": {"mainhand": {"items": f"{NS}:{item}"}}}},
        )
    # Offhand accessory predicates (equipables in left hand 'F'!)
    for acc in ["soul_ring", "healing_charm", "phoenix_feather", "chrono_hourglass", "beast_orb"]:
        w_json(
            PRED / f"off_{acc}.json",
            {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"equipment": {"offhand": {"items": f"{NS}:{acc}"}}}},
        )
    w_json(
        PRED / "hold_pickaxe.json",
        {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"equipment": {"mainhand": {"items": "#minecraft:pickaxes"}}}},
    )


def build_load_and_tags() -> None:
    w_json(
        DP / "pack.mcmeta",
        {
            "pack": {
                "description": "Soulbound RPG v2.0 — 10 Clases, 30 Habilidades, 4 Stats, 24 Hechizos con VFX Animados y Modo Pareja",
                "pack_format": 97,
                "min_format": [88, 0],
                "max_format": [120, 0],
            }
        },
    )
    w_json(DP / "data/minecraft/tags/function/load.json", {"values": [f"{NS}:load"]})
    w_json(DP / "data/minecraft/tags/function/tick.json", {"values": [f"{NS}:tick"]})

    objectives = [
        ("sr_init", "dummy"),
        ("sr_pid", "dummy"),
        ("sr_menu", "trigger"),
        ("sr_act", "trigger"),
        ("sr_hud_off", "dummy"),
        ("sr_class", "dummy"),
        ("sr_level", "dummy"),
        ("sr_xp", "dummy"),
        ("sr_xp_next", "dummy"),
        ("sr_sp", "dummy"),
        ("sr_stat_pts", "dummy"),
        ("sr_str", "dummy"),
        ("sr_int", "dummy"),
        ("sr_vit", "dummy"),
        ("sr_agi", "dummy"),
        ("sr_mana", "dummy"),
        ("sr_mana_max", "dummy"),
        ("sr_slot1", "dummy"),
        ("sr_slot2", "dummy"),
        ("sr_slot3", "dummy"),
        ("sr_active_slot", "dummy"),
        ("sr_cd_spell", "dummy"),
        ("sr_cd_ring", "dummy"),
        ("sr_cd_revive", "dummy"),
        ("sr_cd_pouch", "dummy"),
        ("sr_cd_combo", "dummy"),
        ("sr_downed", "dummy"),
        ("sr_hp", "health"),
        ("sr_sneak_prev", "dummy"),
        ("sr_near_duo", "dummy"),
        ("sr_bond_xp", "dummy"),
        ("sr_bond_lvl", "dummy"),
        ("sr_kills", "minecraft.custom:minecraft.mob_kills"),
        ("sr_kills_prev", "dummy"),
        ("sr_dmg", "minecraft.custom:minecraft.damage_dealt"),
        ("sr_dmg_prev", "dummy"),
        ("sr_walk", "minecraft.custom:minecraft.walk_one_cm"),
        ("sr_walk_prev", "dummy"),
        ("sr_mine_stone", "minecraft.mined:minecraft.stone"),
        ("sr_mine_deep", "minecraft.mined:minecraft.deepslate"),
        ("sr_mine_coal", "minecraft.mined:minecraft.coal_ore"),
        ("sr_mine_iron", "minecraft.mined:minecraft.iron_ore"),
        ("sr_mine_dia", "minecraft.mined:minecraft.diamond_ore"),
        ("sr_mine_prev", "dummy"),
        ("sr_mine_tot", "dummy"),
        ("sr_quest_id", "dummy"),
        ("sr_quest_prog", "dummy"),
        ("sr_quest_goal", "dummy"),
        ("sr_letter_idx", "dummy"),
        ("sr_tmp", "dummy"),
        ("sr_cost", "dummy"),
        ("sr_tick20", "dummy"),
        ("sr_food_kind", "dummy"),
        ("sr_food_cnt", "dummy"),
        ("sr_food_prev", "dummy"),
        ("sr_slot", "dummy"),
        ("sr_slot_prev", "dummy"),
        # Multi-tick VFX & Trails
        ("sr_vfx_life", "dummy"),
        ("sr_vfx_step", "dummy"),
        ("sr_trail_dash", "dummy"),
        ("sr_trail_shadow", "dummy"),
        ("sr_trail_vortex", "dummy"),
        ("sr_meteor_air", "dummy"),
        ("sr_beasts", "dummy"),
        ("sr_cd_beast", "dummy"),
    ]
    for _, suf, *_ in SKILLS:
        objectives.append((f"sr_{suf}", "dummy"))

    lines = [
        "# Soulbound RPG v2.0 — Initialization",
        "kill @e[tag=sr_vfx]",
        "kill @e[tag=sr_vfx_disp]",
    ]
    for name, crit in objectives:
        lines.append(f"scoreboard objectives add {name} {crit}")
    lines += [
        "scoreboard players add #global sr_tick20 0",
        "scoreboard players add #global sr_next_pid 0",
        "scoreboard players add #quest sr_quest_id 0",
        "scoreboard players add #couple sr_bond_lvl 1",
        "scoreboard players add #couple sr_bond_xp 0",
        # Personal Mana Bossbars (P1 & P2) + Couple Quest/Bond Bossbar
        f'bossbar add {NS}:mana_p1 {{"text":"💧 MANÁ ARCANO","color":"aqua","bold":true}}',
        f"bossbar set {NS}:mana_p1 color blue",
        f"bossbar set {NS}:mana_p1 style notched_10",
        f"bossbar set {NS}:mana_p1 max 100",
        f"bossbar set {NS}:mana_p1 value 100",
        f'bossbar add {NS}:mana_p2 {{"text":"💧 MANÁ ARCANO","color":"aqua","bold":true}}',
        f"bossbar set {NS}:mana_p2 color blue",
        f"bossbar set {NS}:mana_p2 style notched_10",
        f"bossbar set {NS}:mana_p2 max 100",
        f"bossbar set {NS}:mana_p2 value 100",
        f'bossbar add {NS}:couple {{"text":"♥ RETO & VÍNCULO DE PAREJA","color":"light_purple","bold":true}}',
        f"bossbar set {NS}:couple color pink",
        f"bossbar set {NS}:couple style notched_10",
        f"bossbar set {NS}:couple max 10",
        f"bossbar set {NS}:couple value 0",
        f"execute unless score #quest sr_quest_id matches 1..6 run function {NS}:duo/quest_next",
        f"function {NS}:rpg/init_rc",
        f"function {NS}:hud/sidebar_init",
        "scoreboard players enable @a sr_menu",
        "scoreboard players enable @a sr_act",
        tellraw(
            "@a",
            [
                {"text": "✦ Soulbound RPG v2.2 ", "color": "light_purple", "bold": True},
                {"text": "(Clic Derecho + 3 Cofres Visuales + Druida Domador) ", "color": "gray"},
                tr_btn("[🏠 Crear Cabaña con Cofres]", "green", 506, "Construye el Refugio Soulbound con los 3 Barriles visuales"),
                {"text": " "},
                tr_btn("[⚔ Clases]", "gold", 2, "Elegir clase"),
                {"text": " "},
                tr_btn("[🎁 Kit]", "aqua", 9, "Recibir kit inicial"),
            ],
        ),
    ]
    w_text(FN / "load.mcfunction", "\n".join(lines))

    # Isolated right-click scoreboard objectives (minecraft.used:soulbound_rpg.<item>)
    rc_items = [
        ("rc_grim", "rpg_grimoire"),
        ("rc_ring", "soul_ring"),
        ("rc_pouch", "duo_pouch"),
        ("rc_letter", "love_letter"),
        ("rc_wand", "arcane_wand"),
        ("rc_frost", "frost_staff"),
        ("rc_phoenix", "phoenix_feather"),
        ("rc_heal", "healing_charm"),
        ("rc_chrono", "chrono_hourglass"),
        ("rc_druid", "druid_staff"),
        ("rc_beast", "beast_orb"),
        ("rc_grav", "gravity_orb"),
        ("rc_storm", "storm_tome"),
        ("rc_respec", "respec_scroll"),
    ]
    rc_init = ["# Right-click detectors for carrot_on_a_stick-templated Soulbound items"]
    for obj, item in rc_items:
        rc_init.append(f"scoreboard objectives add sr_{obj} minecraft.used:{NS}.{item}")
    w_text(FN / "rpg/init_rc.mcfunction", "\n".join(rc_init))

    rc_check = ["# Trigger active items on single Right-Click!"]
    rc_actions = [
        ("rc_grim", f"function {NS}:ui/hub"),
        ("rc_ring", f"function {NS}:duo/ring_tp"),
        ("rc_pouch", f"function {NS}:duo/pouch_use"),
        ("rc_letter", f"function {NS}:duo/love_letter"),
        ("rc_wand", f"function {NS}:spells/cast_equipped"),
        ("rc_frost", f"function {NS}:spells/cast_14"),
        ("rc_phoenix", f"function {NS}:spells/cast_24"),
        ("rc_heal", f"function {NS}:spells/cast_5"),
        ("rc_chrono", f"function {NS}:spells/cast_19"),
        ("rc_druid", f"function {NS}:spells/cast_18"),
        ("rc_beast", f"function {NS}:druid/beast_orb_use"),
        ("rc_grav", f"function {NS}:spells/cast_17"),
        ("rc_storm", f"function {NS}:spells/cast_16"),
        ("rc_respec", f"function {NS}:rpg/respec_item"),
    ]
    for obj, cmd in rc_actions:
        rc_check.append(f"execute if score @s sr_{obj} matches 1.. run {cmd}")
        rc_check.append(f"execute if score @s sr_{obj} matches 1.. run scoreboard players set @s sr_{obj} 0")
    w_text(FN / "items/check_rightclick.mcfunction", "\n".join(rc_check))
    w_text(FN / "rpg/respec_item.mcfunction", f"function {NS}:rpg/respec\nclear @s {NS}:respec_scroll 1")


def build_guide_book() -> None:
    """Clean, airy 8-page illustrated Spanish Guide Book explaining every system visually."""
    pages: list[list[dict]] = [
        # Page 1: Welcome & 3 Steps
        [
            bk_txt("✦ GUÍA SOULBOUND ✦\n", "dark_purple", bold=True),
            bk_txt("━━━━━━━━━━━━━━\n", "gold", bold=True),
            bk_txt("¡Bienvenidos a su\naventura RPG en pareja!\n\n", "black"),
            bk_txt("3 PASOS PARA EMPEZAR:\n", "dark_blue", bold=True),
            bk_txt("1. ", "gold", bold=True),
            bk_txt("Crea tu Cabaña\n   Inicial (pág. 8).\n", "black"),
            bk_txt("2. ", "gold", bold=True),
            bk_txt("Abre los 3 Barriles\n   del Altar.\n", "black"),
            bk_txt("3. ", "gold", bold=True),
            bk_txt("Usa Clic Derecho en\n   varitas y reliquias.\n", "black"),
        ],
        # Page 2: The 3 Visual Barrels
        [
            bk_txt("🏠 LOS 3 BARRILES\n", "dark_green", bold=True),
            bk_txt("En el Altar de tu cabaña:\n\n", "dark_gray"),
            bk_txt("⚔ 1. ROSTER CLASES\n", "dark_red", bold=True),
            bk_txt("Toca cualquiera de los\n10 Emblemas para elegir\ntu clase y equipo.\n\n", "black"),
            bk_txt("✨ 2. ARMERÍA MÁGICA\n", "dark_aqua", bold=True),
            bk_txt("Toma varitas, bastones\ny orbes listos para usar.\n\n", "black"),
            bk_txt("🌳 3. MEJORAS Y ÁRBOL\n", "dark_green", bold=True),
            bk_txt("1 clic sube Stats o la\nsiguiente mejora de rama.", "black"),
        ],
        # Page 3: Casting Spells
        [
            bk_txt("✨ LANZAR HECHIZOS\n", "dark_aqua", bold=True),
            bk_txt("Haz CLIC DERECHO\n(o pulsa Shift) con:\n\n", "dark_gray"),
            bk_txt("• Varita Arcana:\n", "dark_purple", bold=True),
            bk_txt("  Tu hechizo equipado.\n", "black"),
            bk_txt("• Bastón Escarcha:\n", "dark_aqua", bold=True),
            bk_txt("  Nova de Hielo 3D.\n", "black"),
            bk_txt("• Reloj Cronomante:\n", "dark_blue", bold=True),
            bk_txt("  Congela el tiempo.\n", "black"),
            bk_txt("• Orbe / Tomo / Pluma:\n", "gold", bold=True),
            bk_txt("  Agujero Negro, Rayo\n  Encadenado y Fénix.\n", "black"),
        ],
        # Page 4: Druid Beast Tamer
        [
            bk_txt("🌿 DRUIDA DOMADOR\n", "dark_green", bold=True),
            bk_txt("Usa el Orbe de Bestias\ncon Clic Derecho:\n\n", "dark_gray"),
            bk_txt("1. CAPTURAR (≤9m):\n", "dark_green", bold=True),
            bk_txt("Domestica lobos, zorros,\nosos, pandas, gatos,\nvacas, cabras o gólems\n(hasta 4 a la vez).\n\n", "black"),
            bk_txt("2. COMBATE AUTO:\n", "dark_red", bold=True),
            bk_txt("Te siguen y embisten a\nlos enemigos solos.\nClic Der = ¡A la carga!", "black"),
        ],
        # Page 5: Equipables in Offhand
        [
            bk_txt("💍 EQUIPAR OBJETOS\n", "dark_purple", bold=True),
            bk_txt("Ponlos en tu MANO IZQ.\n(tecla F) para pasivos:\n\n", "dark_gray"),
            bk_txt("• Anillo Vínculo:\n", "dark_purple", bold=True),
            bk_txt("  Regen + corazones.\n", "black"),
            bk_txt("• Amuleto Sanador:\n", "dark_green", bold=True),
            bk_txt("  Regeneración II.\n", "black"),
            bk_txt("• Pluma del Fénix:\n", "gold", bold=True),
            bk_txt("  Antifuego + Caída Lenta.\n", "black"),
            bk_txt("• Reloj / Orbe Bestias:\n", "dark_blue", bold=True),
            bk_txt("  Prisa+Vel / +Daño manada", "black"),
        ],
        # Page 6: Couple Co-op Mode
        [
            bk_txt("♥ MODO PAREJA ♥\n", "dark_purple", bold=True),
            bk_txt("━━━━━━━━━━━━━━\n", "gray"),
            bk_txt("• Anillo (Clic Der):\n", "dark_purple", bold=True),
            bk_txt("  Portal TP a tu pareja.\n\n", "black"),
            bk_txt("• Aura de Cercanía:\n", "dark_green", bold=True),
            bk_txt("  Al estar a ≤20 bloques\n  ganan Regen y Fuerza.\n\n", "black"),
            bk_txt("• Rescate (Revive):\n", "dark_red", bold=True),
            bk_txt("  Si caes a ≤2❤, tienes\n  20s para que tu pareja\n  se acerque y te reviva!", "black"),
        ],
        # Page 7: Pouch, Combos & Cozy
        [
            bk_txt("🎒 BOLSA & COZY\n", "gold", bold=True),
            bk_txt("• Bolsa Compartida:\n", "gold", bold=True),
            bk_txt("  Ítem en mano izq (F)\n  + Clic Der lo guarda.\n  Tu pareja lo saca lejos!\n\n", "black"),
            bk_txt("• Combo Solar-Lunar:\n", "dark_red", bold=True),
            bk_txt("  Arco Lunar marca →\n  Espada Solar detona!\n\n", "black"),
            bk_txt("• Comidas & Fogata:\n", "dark_green", bold=True),
            bk_txt("  Café, Pastel y Fogata\n  dan buffs y Maná.", "black"),
        ],
        # Page 8: Missions & Build Cottage
        [
            bk_txt("📜 MISIONES & HUD\n", "gold", bold=True),
            bk_txt("• Arriba en pantalla:\n", "dark_aqua", bold=True),
            bk_txt("  Tu Maná azul y la\n  Misión actual en vivo.\n\n", "black"),
            bk_txt("• Lado derecho:\n", "dark_purple", bold=True),
            bk_txt("  Progreso, Meta y tu\n  Nivel de Vínculo (1–10).\n\n", "black"),
            bk_txt("¿Listo para tu refugio?\n", "dark_gray"),
            bk_cmd("[🏠 CREAR CABAÑA AQUÍ]", "dark_green", 506),
        ],
    ]
    book_snbt = to_snbt({"title": "Guía Soulbound", "author": "Soulbound RPG", "pages": pages})
    w_text(
        FN / "rpg/give_guide_book.mcfunction",
        f'give @s minecraft:written_book[minecraft:written_book_content={book_snbt},minecraft:custom_name={to_snbt({"text":"📖 Guía Soulbound (Leer con Clic Derecho)","color":"gold","bold":True})}] 1',
    )


def build_druid_beasts() -> None:
    """Druid Beast Tamer: capture any Minecraft animal to follow you and fight enemies!"""
    # Tag the nearest uncaptured wild animal within 9 blocks as a Druid Beast
    cap_lines = [
        "execute if score @s sr_cd_beast matches 1.. run return 0",
        "scoreboard players set @s sr_cd_beast 15",
        "tag @s add sr_druid_owner",
        "scoreboard players set @s sr_tmp 0",
        "tag @e[tag=sr_beast_cand] remove sr_beast_cand",
    ]
    for mob in ANIMAL_TYPES:
        cap_lines.append(f"tag @e[type={mob},tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand")
    cap_lines += [
        # Count current captured beasts nearby/globally
        "execute store result score @s sr_beasts if entity @e[tag=sr_beast]",
        # If there is a wild animal candidate AND fewer than 4 beasts -> CAPTURE IT!
        f"execute if entity @e[tag=sr_beast_cand] if score @s sr_beasts matches ..3 run function {NS}:druid/capture_now",
        # Otherwise, if player already has beasts -> COMMAND PACK ATTACK FRENZY!
        f"execute if score @s sr_tmp matches 0 if score @s sr_beasts matches 1.. run function {NS}:druid/pack_attack",
        # Otherwise inform player
        "execute if score @s sr_tmp matches 0 if score @s sr_beasts matches 0 run "
        + tellraw("@s", {"text": "🌿 Acércate a menos de 9 bloques de un animal (lobo, zorro, oso, panda, vaca, gato, etc.) y haz Clic Derecho con el Orbe de Bestias para capturarlo.", "color": "green"}),
        "tag @e[tag=sr_beast_cand] remove sr_beast_cand",
    ]
    w_text(FN / "druid/beast_orb_use.mcfunction", "\n".join(cap_lines))

    w_text(
        FN / "druid/capture_now.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_tmp 1",
                "tag @e[tag=sr_beast_cand,limit=1,sort=nearest] add sr_beast_new",
                "tag @e[tag=sr_beast_new] add sr_beast",
                "tag @e[tag=sr_beast_new] add sr_ally",
                "data merge entity @e[tag=sr_beast_new,limit=1] {PersistenceRequired:1b,CustomName:\"🌿 Bestia del Druida\",CustomNameVisible:1b}",
                "effect give @e[tag=sr_beast_new] minecraft:resistance 99999 0 true",
                "effect give @e[tag=sr_beast_new] minecraft:speed 99999 0 true",
                "effect give @e[tag=sr_beast_new] minecraft:regeneration 10 1 true",
                "effect give @e[tag=sr_beast_new] minecraft:glowing 6 0 true",
                "execute at @e[tag=sr_beast_new] run particle minecraft:cherry_leaves ~ ~0.8 ~ 0.8 0.8 0.8 0.05 30 force",
                "execute at @e[tag=sr_beast_new] run particle minecraft:heart ~ ~1.2 ~ 0.5 0.5 0.5 0.1 12 force",
                "tag @e[tag=sr_beast_new] remove sr_beast_new",
                "playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 1 1.4",
                "scoreboard players add @s sr_xp 20",
                tellraw("@s", {"text": "🌿🐺 ¡Animal capturado! Ahora te sigue y peleará contra tus enemigos.", "color": "green", "bold": True}),
            ]
        ),
    )

    w_text(
        FN / "druid/pack_attack.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_tmp 1",
                "effect give @e[tag=sr_beast,distance=..35] minecraft:speed 8 2 true",
                "effect give @e[tag=sr_beast,distance=..35] minecraft:strength 8 2 true",
                "effect give @e[tag=sr_beast,distance=..35] minecraft:glowing 5 0 true",
                "execute as @e[tag=sr_beast,distance=..30] at @s if entity " + ENEMY_SEL[:-1] + ",distance=..18] facing entity " + ENEMY_SEL[:-1] + ",distance=..18,limit=1,sort=nearest] feet run tp @s ^ ^0.25 ^1.8",
                "execute at @e[tag=sr_beast,distance=..30] run particle minecraft:happy_villager ~ ~0.8 ~ 0.5 0.5 0.5 0.1 12 force",
                "playsound minecraft:entity.wolf.ambient player @a[distance=..24] ~ ~ ~ 1 0.9",
                tellraw("@s", {"text": "🌿⚔ ¡A LA CARGA, BESTIAS! Tu manada embiste a los enemigos.", "color": "green", "bold": True}),
            ]
        ),
    )

    # Beast AI tick (runs at 2Hz every 10 ticks): follow Druid + hunt & bite enemies!
    w_text(
        FN / "druid/beast_ai.mcfunction",
        "\n".join(
            [
                # Keep beasts alive and nimble
                "effect give @s minecraft:resistance 5 0 true",
                # If an enemy is within 15 blocks -> lunge & attack!
                f"execute if entity {ENEMY_SEL[:-1]},distance=..15] facing entity {ENEMY_SEL[:-1]},distance=..15,limit=1,sort=nearest] feet run tp @s ^ ^0.08 ^0.95",
                f"execute if entity {ENEMY_SEL[:-1]},distance=..15] run particle minecraft:happy_villager ~ ~0.6 ~ 0.25 0.25 0.25 0.02 3 force",
                # Bite/ram damage when within 2.8 blocks (stronger if Druid holds Beast Orb in offhand!)
                f"execute if entity {ENEMY_SEL[:-1]},distance=..2.8] unless entity @a[tag=sr_druid_owner,predicate={NS}:off_beast_orb,distance=..30] as {ENEMY_SEL[:-1]},distance=..2.8,limit=1,sort=nearest] run damage @s 6 minecraft:mob_attack",
                f"execute if entity {ENEMY_SEL[:-1]},distance=..2.8] if entity @a[tag=sr_druid_owner,predicate={NS}:off_beast_orb,distance=..30] as {ENEMY_SEL[:-1]},distance=..2.8,limit=1,sort=nearest] run damage @s 9 minecraft:mob_attack",
                f"execute if entity {ENEMY_SEL[:-1]},distance=..2.8] run particle minecraft:crit ~ ~0.8 ~ 0.4 0.4 0.4 0.15 10 force",
                f"execute if entity {ENEMY_SEL[:-1]},distance=..2.8] run playsound minecraft:entity.wolf.growl player @a[distance=..16] ~ ~ ~ 0.5 1.3",
                # If no enemy nearby and far from Druid (11..48 blocks) -> follow/teleport smoothly beside Druid
                f"execute unless entity {ENEMY_SEL[:-1]},distance=..15] unless entity @a[tag=sr_druid_owner,distance=..11] if entity @a[tag=sr_druid_owner,distance=11..48] run tp @s @a[tag=sr_druid_owner,limit=1,sort=nearest]",
                f"execute unless entity {ENEMY_SEL[:-1]},distance=..15] unless entity @a[tag=sr_druid_owner,distance=..11] if entity @a[tag=sr_druid_owner,distance=11..48] run particle minecraft:cherry_leaves ~ ~0.8 ~ 0.4 0.4 0.4 0.05 8 force",
            ]
        ),
    )


def build_cottage_and_roster() -> None:
    """Build the cozy 11x11 Starter Cottage + 3 Visual Barrel Chest GUIs (Classes, Relics/Spells, Upgrades)!"""
    # BARREL 1: Smash Roster of 10 Classes
    roster_items = []
    class_slots = {
        2: CLASSES[0], 3: CLASSES[1], 4: CLASSES[2], 5: CLASSES[3], 6: CLASSES[4],
        20: CLASSES[5], 21: CLASSES[6], 22: CLASSES[7], 23: CLASSES[8], 24: CLASSES[9],
    }
    for slot in range(27):
        if slot in class_slots:
            cid, name, col, _, _, emblem, _, tagline = class_slots[slot]
            roster_items.append(
                f'item replace block ~ ~ ~ container.{slot} with {NS}:{emblem}[minecraft:custom_name={to_snbt({"text":f"⚔ ELEGIR: {name.upper()} — {tagline}","color":col,"bold":True})},minecraft:custom_data={{sr_roster:{cid}}}] 1'
            )
        elif slot == 13:
            roster_items.append(
                f'item replace block ~ ~ ~ container.13 with {NS}:rpg_grimoire[minecraft:custom_name={to_snbt({"text":"✦ ROSTER DE CLASES — Haz clic en un Emblema ✦","color":"gold","bold":True})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
        elif 9 <= slot <= 17:
            roster_items.append(
                f'item replace block ~ ~ ~ container.{slot} with minecraft:yellow_stained_glass_pane[minecraft:custom_name={to_snbt({"text":"━ SOULBOUND ROSTER ━","color":"gold"})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
        else:
            roster_items.append(
                f'item replace block ~ ~ ~ container.{slot} with minecraft:black_stained_glass_pane[minecraft:custom_name={to_snbt({"text":" ","color":"dark_gray"})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
    w_text(FN / "cottage/fill_roster.mcfunction", "\n".join(roster_items))

    # BARREL 2: Visual Armory of Right-Click Spell Relics (take any relic directly!)
    armory_slots = {
        1: ("arcane_wand", "🪄 Varita Arcana (Clic Der = Hechizo rápido)", "aqua"),
        2: ("frost_staff", "❄ Bastón de Escarcha (Clic Der = Nova de Hielo)", "aqua"),
        3: ("druid_staff", "🌿 Bastón del Bosque (Clic Der = Santuario Floral)", "green"),
        4: ("beast_orb", "🐺 Orbe de Bestias (Clic Der = Captura/Ataca animales)", "green"),
        5: ("chrono_hourglass", "⏳ Reloj Cronomante (Clic Der = Burbuja Temporal)", "blue"),
        6: ("gravity_orb", "💜 Orbe Gravitacional (Clic Der = Agujero Negro)", "dark_purple"),
        7: ("storm_tome", "⚡ Tomo de Tormentas (Clic Der = Rayo Encadenado)", "yellow"),
        19: ("phoenix_feather", "🔥 Pluma Fénix Dual (Clic Der = FINAL SMASH)", "gold"),
        20: ("healing_charm", "💚 Amuleto Sanador (Mano Izq = Regen | Clic Der = Curar)", "green"),
        21: ("sun_blade", "☀ Espada Solar Dúo (Detona Combos)", "gold"),
        22: ("moon_bow", "🌙 Arco Lunar Dúo (Marca enemigos para Combo)", "aqua"),
        23: ("shadow_dagger", "🗡 Daga Sombría (Shift = Paso Sombrío)", "dark_purple"),
        24: ("soul_ring", "💍 Anillo de Vínculo (Mano Izq = Aura | Clic Der = TP)", "light_purple"),
        25: ("duo_pouch", "🎒 Bolsa Compartida (Clic Der = Guardar/Sacar)", "gold"),
    }
    armory_cmds = []
    for slot in range(27):
        if slot in armory_slots:
            item_id, label, col = armory_slots[slot]
            armory_cmds.append(
                f'item replace block ~ ~ ~ container.{slot} with {NS}:{item_id}[minecraft:custom_name={to_snbt({"text":label,"color":col,"bold":True})}] 1'
            )
        elif 9 <= slot <= 17:
            armory_cmds.append(
                f'item replace block ~ ~ ~ container.{slot} with minecraft:purple_stained_glass_pane[minecraft:custom_name={to_snbt({"text":"✨ ARMERÍA MÁGICA — Clic Derecho para lanzar ✨","color":"light_purple"})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
        else:
            armory_cmds.append(
                f'item replace block ~ ~ ~ container.{slot} with minecraft:black_stained_glass_pane[minecraft:custom_name={to_snbt({"text":" ","color":"dark_gray"})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
    w_text(FN / "cottage/fill_armory.mcfunction", "\n".join(armory_cmds))

    # BARREL 3: Visual Upgrades GUI (4 Stats + 6 Smart Skill-Tree Branches + Respec!)
    upg_slots = {
        2: ("minecraft:iron_sword", "⚔ +1 FUERZA (1 Punto de Atributo)", "red", 21),
        3: (f"{NS}:mana_crystal", "💧 +1 INTELIGENCIA (+12 Maná max)", "aqua", 22),
        5: ("minecraft:golden_apple", "❤ +1 VITALIDAD (+1 Corazón permanente)", "green", 23),
        6: ("minecraft:feather", "💨 +1 AGILIDAD (+Velocidad permanente)", "yellow", 24),
        19: (f"{NS}:warrior_emblem", "🌳 SUBIR RAMA: COMBATE (1 SP)", "red", 31),
        20: (f"{NS}:mage_emblem", "🌳 SUBIR RAMA: MAGIA (1 SP)", "aqua", 32),
        21: (f"{NS}:ranger_emblem", "🌳 SUBIR RAMA: EXPLORACIÓN (1 SP)", "green", 33),
        22: (f"{NS}:bard_emblem", "🌳 SUBIR RAMA: PAREJA (1 SP)", "light_purple", 34),
        23: (f"{NS}:druid_emblem", "🌳 SUBIR RAMA: ELEMENTAL (1 SP)", "gold", 35),
        24: (f"{NS}:chrono_emblem", "🌳 SUBIR RAMA: ARCANA (1 SP)", "dark_purple", 36),
        25: (f"{NS}:respec_scroll", "♻ REINICIAR BUILD (RESPEC)", "dark_aqua", 12),
    }
    upg_cmds = []
    for slot in range(27):
        if slot in upg_slots:
            itm, label, col, code = upg_slots[slot]
            upg_cmds.append(
                f'item replace block ~ ~ ~ container.{slot} with {itm}[minecraft:custom_name={to_snbt({"text":label,"color":col,"bold":True})},minecraft:custom_data={{sr_upg:{code}}}] 1'
            )
        elif 9 <= slot <= 17:
            upg_cmds.append(
                f'item replace block ~ ~ ~ container.{slot} with minecraft:lime_stained_glass_pane[minecraft:custom_name={to_snbt({"text":"⬆ ARRIBA: ATRIBUTOS | ABAJO: ÁRBOL DE HABILIDADES ⬇","color":"green"})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
        else:
            upg_cmds.append(
                f'item replace block ~ ~ ~ container.{slot} with minecraft:black_stained_glass_pane[minecraft:custom_name={to_snbt({"text":" ","color":"dark_gray"})},minecraft:custom_data={{sr_roster_ui:1b}}] 1'
            )
    w_text(FN / "cottage/fill_upgrades.mcfunction", "\n".join(upg_cmds))

    # Smart next-tier branch unlockers (31..36) so clicking 1 icon unlocks tier 1->2->3->4->5 automatically!
    branch_groups = [
        (31, "next_combate", [1, 2, 3, 4, 5]),
        (32, "next_magia", [6, 7, 8, 9, 10]),
        (33, "next_exploracion", [11, 12, 13, 14, 15]),
        (34, "next_pareja", [16, 17, 18, 19, 20]),
        (35, "next_elemental", [21, 22, 23, 24, 25]),
        (36, "next_arcana", [26, 27, 28, 29, 30]),
    ]
    for _, fname, ids in branch_groups:
        blines = []
        for idx in ids:
            suf = SKILLS[idx - 1][1]
            blines.append(f"execute unless score @s sr_{suf} matches 1.. run return run function {NS}:skills/unlock_{idx}")
        blines.append(tellraw("@s", {"text": "✔ ¡Ya completaste al 100% esta rama del árbol!", "color": "gold"}))
        w_text(FN / f"skills/{fname}.mcfunction", "\n".join(blines))

    # Watch all 3 Visual Barrels (Roster + Upgrades + Armory auto-refill)
    roster_watch = [
        "clear @s *[minecraft:custom_data~{sr_roster_ui:1b}]",
    ]
    for cid, *_ in CLASSES:
        roster_watch += [
            f"execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{{sr_roster:{cid}}}]",
            f"execute if score @s sr_tmp matches 1.. run function {NS}:classes/select_{cid}",
            f"execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function {NS}:cottage/fill_roster",
        ]
    upg_dispatch = {
        21: f"{NS}:rpg/add_str",
        22: f"{NS}:rpg/add_int",
        23: f"{NS}:rpg/add_vit",
        24: f"{NS}:rpg/add_agi",
        31: f"{NS}:skills/next_combate",
        32: f"{NS}:skills/next_magia",
        33: f"{NS}:skills/next_exploracion",
        34: f"{NS}:skills/next_pareja",
        35: f"{NS}:skills/next_elemental",
        36: f"{NS}:skills/next_arcana",
        12: f"{NS}:rpg/respec",
    }
    for code, target_fn in upg_dispatch.items():
        roster_watch += [
            f"execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{{sr_upg:{code}}}]",
            f"execute if score @s sr_tmp matches 1.. run function {target_fn}",
            f"execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function {NS}:cottage/fill_upgrades",
        ]
    w_text(FN / "cottage/check_roster_pick.mcfunction", "\n".join(roster_watch))

    # Starter Cottage Builder (11x11 cozy furnished cabin with ALL 3 Visual Barrels!)
    c = [
        "# Build cozy Refugio Soulbound (11x11) at ~ ~ ~ (offset z=2..12)",
        "fill ~-5 ~0 ~1 ~5 ~7 ~12 minecraft:air",
        "fill ~-5 ~-1 ~2 ~5 ~-1 ~12 minecraft:stone_bricks",
        "fill ~-2 ~-1 ~1 ~2 ~-1 ~1 minecraft:stone_bricks",
        "fill ~-4 ~-1 ~3 ~4 ~-1 ~11 minecraft:oak_planks",
        "fill ~-2 ~-1 ~5 ~2 ~-1 ~9 minecraft:white_wool",
        "fill ~-1 ~-1 ~6 ~1 ~-1 ~8 minecraft:pink_wool",
        "fill ~-5 ~0 ~2 ~5 ~3 ~12 minecraft:oak_planks hollow",
        "fill ~-4 ~0 ~3 ~4 ~3 ~11 minecraft:air",
        "fill ~-5 ~0 ~2 ~-5 ~4 ~2 minecraft:spruce_log",
        "fill ~5 ~0 ~2 ~5 ~4 ~2 minecraft:spruce_log",
        "fill ~-5 ~0 ~12 ~-5 ~4 ~12 minecraft:spruce_log",
        "fill ~5 ~0 ~12 ~5 ~4 ~12 minecraft:spruce_log",
        "fill ~-3 ~1 ~2 ~-2 ~2 ~2 minecraft:glass_pane",
        "fill ~2 ~1 ~2 ~3 ~2 ~2 minecraft:glass_pane",
        "fill ~-5 ~1 ~5 ~-5 ~2 ~9 minecraft:glass_pane",
        "fill ~5 ~1 ~5 ~5 ~2 ~9 minecraft:glass_pane",
        "fill ~-2 ~1 ~12 ~2 ~2 ~12 minecraft:glass_pane",
        "fill ~-1 ~0 ~2 ~0 ~2 ~2 minecraft:air",
        "setblock ~-1 ~0 ~2 minecraft:oak_door[facing=south,hinge=left,half=lower]",
        "setblock ~-1 ~1 ~2 minecraft:oak_door[facing=south,hinge=left,half=upper]",
        "setblock ~0 ~0 ~2 minecraft:oak_door[facing=south,hinge=right,half=lower]",
        "setblock ~0 ~1 ~2 minecraft:oak_door[facing=south,hinge=right,half=upper]",
        "fill ~-5 ~4 ~2 ~5 ~4 ~12 minecraft:spruce_planks",
        "fill ~-4 ~5 ~3 ~4 ~5 ~11 minecraft:spruce_planks",
        "fill ~-3 ~6 ~4 ~3 ~6 ~10 minecraft:spruce_slab",
        "fill ~-4 ~4 ~3 ~4 ~4 ~11 minecraft:air",
        f"setblock ~-2 ~2 ~1 {NS}:star_lantern",
        f"setblock ~2 ~2 ~1 {NS}:star_lantern",
        f"setblock ~0 ~5 ~7 {NS}:star_lantern",
        f"setblock ~3 ~0 ~1 {NS}:love_mailbox",
        f"setblock ~0 ~0 ~7 {NS}:enchanted_campfire",
        "setblock ~-1 ~0 ~7 minecraft:oak_stairs[facing=east]",
        "setblock ~1 ~0 ~7 minecraft:oak_stairs[facing=west]",
        "setblock ~-3 ~0 ~10 minecraft:pink_bed[facing=south,part=head]",
        "setblock ~-3 ~0 ~9 minecraft:pink_bed[facing=south,part=foot]",
        "setblock ~-2 ~0 ~10 minecraft:light_blue_bed[facing=south,part=head]",
        "setblock ~-2 ~0 ~9 minecraft:light_blue_bed[facing=south,part=foot]",
        "setblock ~-4 ~0 ~10 minecraft:oak_slab[type=top]",
        f"setblock ~-4 ~1 ~10 {NS}:cat_plushie",
        "setblock ~-1 ~0 ~10 minecraft:oak_slab[type=top]",
        f"setblock ~-1 ~1 ~10 {NS}:bear_plushie",
        f"setblock ~0 ~2 ~11 {NS}:couple_frame",
        # East RPG Altar + 3 VISUAL CHEST GUIS (Roster, Armory, Upgrades)!
        f"setblock ~3 ~0 ~6 {NS}:mana_crystal_block",
        f"setblock ~3 ~0 ~7 {NS}:altar_rpg",
        f"setblock ~3 ~0 ~8 {NS}:mana_crystal_block",
        f'setblock ~3 ~1 ~6 minecraft:barrel[facing=west]{{CustomName:{to_snbt({"text":"✨ ARMERÍA DE RELIQUIAS (CLIC DER) ✨","color":"aqua","bold":True})}}}',
        f'setblock ~3 ~1 ~7 minecraft:barrel[facing=west]{{CustomName:{to_snbt({"text":"⚔ ROSTER DE CLASES (SMASH) ⚔","color":"gold","bold":True})}}}',
        f'setblock ~3 ~1 ~8 minecraft:barrel[facing=west]{{CustomName:{to_snbt({"text":"🌳 MEJORAS: STATS Y ÁRBOL 🌳","color":"green","bold":True})}}}',
        "kill @e[type=minecraft:marker,tag=sr_roster_chest,distance=..15]",
        "kill @e[type=minecraft:marker,tag=sr_armory_chest,distance=..15]",
        "kill @e[type=minecraft:marker,tag=sr_upg_chest,distance=..15]",
        "summon minecraft:marker ~3 ~1 ~6 {Tags:[\"sr_armory_chest\"]}",
        "summon minecraft:marker ~3 ~1 ~7 {Tags:[\"sr_roster_chest\"]}",
        "summon minecraft:marker ~3 ~1 ~8 {Tags:[\"sr_upg_chest\"]}",
        f"execute positioned ~3 ~1 ~6 run function {NS}:cottage/fill_armory",
        f"execute positioned ~3 ~1 ~7 run function {NS}:cottage/fill_roster",
        f"execute positioned ~3 ~1 ~8 run function {NS}:cottage/fill_upgrades",
        # West Workshop + Stocked Welcome Chest
        "setblock ~-4 ~0 ~6 minecraft:crafting_table",
        "setblock ~-4 ~0 ~7 minecraft:furnace[facing=east]",
        f'setblock ~-4 ~0 ~8 minecraft:chest[facing=east]{{CustomName:{to_snbt({"text":"🎁 Cofre de Bienvenida Soulbound","color":"light_purple","bold":True})}}}',
        f"item replace block ~-4 ~0 ~8 container.0 with {NS}:cozy_coffee 8",
        f"item replace block ~-4 ~0 ~8 container.1 with {NS}:strawberry_cake 8",
        f"item replace block ~-4 ~0 ~8 container.2 with {NS}:spicy_ramen 8",
        f"item replace block ~-4 ~0 ~8 container.3 with {NS}:hot_chocolate 8",
        f"item replace block ~-4 ~0 ~8 container.4 with {NS}:mana_potion 8",
        f"item replace block ~-4 ~0 ~8 container.5 with {NS}:mana_crystal 16",
        f"item replace block ~-4 ~0 ~8 container.6 with {NS}:respec_scroll 2",
        f"item replace block ~-4 ~0 ~8 container.7 with {NS}:love_letter 8",
        "item replace block ~-4 ~0 ~8 container.8 with minecraft:book[minecraft:custom_name={text:\"Usa /trigger sr_act set 17 para recibir otra Guía\",color:\"gold\"}] 1",
        "item replace block ~-4 ~0 ~8 container.9 with minecraft:iron_sword 2",
        "item replace block ~-4 ~0 ~8 container.10 with minecraft:iron_pickaxe 2",
        "item replace block ~-4 ~0 ~8 container.11 with minecraft:iron_axe 2",
        "item replace block ~-4 ~0 ~8 container.12 with minecraft:torch 32",
        "item replace block ~-4 ~0 ~8 container.13 with minecraft:bread 24",
        "item replace block ~-4 ~0 ~8 container.14 with minecraft:oak_log 32",
        "particle minecraft:totem_of_undying ~0 ~2 ~7 3.0 1.5 3.0 0.1 60 force",
        "particle minecraft:heart ~0 ~2 ~7 2.5 1.5 2.5 0.1 30 force",
        "playsound minecraft:ui.toast.challenge_complete player @a[distance=..32] ~ ~ ~ 1 1.1",
        "title @s times 5 45 15",
        f'title @s title {to_snbt({"text":"🏠 REFUGIO SOULBOUND","color":"gold","bold":True})}',
        f'title @s subtitle {to_snbt({"text":"¡Usa los 3 Barriles visuales del Altar (Clases, Reliquias y Mejoras)!","color":"light_purple"})}',
        tellraw("@a", {"text": "🏠♥ ¡Cabaña construida! En el Altar tienes 3 Barriles visuales: Armería de Reliquias, Roster de Clases y Mejoras.", "color": "green", "bold": True}),
    ]
    w_text(FN / "cottage/build.mcfunction", "\n".join(c))


def build_player_init() -> None:
    lines = [
        "scoreboard players set @s sr_init 1",
        # Assign personal Player ID (1 or 2) for personal Mana Bossbars!
        "scoreboard players add #global sr_next_pid 1",
        "execute if score #global sr_next_pid matches 3.. run scoreboard players set #global sr_next_pid 1",
        "scoreboard players operation @s sr_pid = #global sr_next_pid",
        "scoreboard players set @s sr_level 1",
        "scoreboard players set @s sr_xp 0",
        "scoreboard players set @s sr_xp_next 100",
        "scoreboard players set @s sr_sp 3",
        "scoreboard players set @s sr_stat_pts 4",
        "scoreboard players set @s sr_str 0",
        "scoreboard players set @s sr_int 0",
        "scoreboard players set @s sr_vit 0",
        "scoreboard players set @s sr_agi 0",
        "scoreboard players set @s sr_mana 100",
        "scoreboard players set @s sr_mana_max 100",
        "scoreboard players set @s sr_slot1 1",
        "scoreboard players set @s sr_slot2 2",
        "scoreboard players set @s sr_slot3 1",
        "scoreboard players set @s sr_active_slot 1",
        "scoreboard players set @s sr_class 0",
        "scoreboard players set @s sr_hud_off 0",
        "scoreboard players set @s sr_cd_spell 0",
        "scoreboard players set @s sr_cd_ring 0",
        "scoreboard players set @s sr_cd_revive 0",
        "scoreboard players set @s sr_cd_pouch 0",
        "scoreboard players set @s sr_cd_combo 0",
        "scoreboard players set @s sr_downed 0",
        "scoreboard players set @s sr_trail_dash 0",
        "scoreboard players set @s sr_trail_shadow 0",
        "scoreboard players set @s sr_trail_vortex 0",
        "scoreboard players set @s sr_meteor_air 0",
        "scoreboard players operation @s sr_kills_prev = @s sr_kills",
        "scoreboard players operation @s sr_dmg_prev = @s sr_dmg",
        "scoreboard players operation @s sr_walk_prev = @s sr_walk",
        "title @s times 8 55 15",
        f'title @s title {to_snbt({"text":"✦ SOULBOUND RPG v2.2 ✦","color":"gold","bold":True})}',
        f'title @s subtitle {to_snbt({"text":"¡Clic Derecho en tu Varita para magia o crea tu Cabaña con Cofres!","color":"light_purple"})}',
        f"function {NS}:rpg/give_kit",
        f"function {NS}:ui/hub",
    ]
    w_text(FN / "rpg/init_player.mcfunction", "\n".join(lines))

    kit = [
        f"function {NS}:rpg/give_guide_book",
        f'give @s {NS}:rpg_grimoire[minecraft:custom_name={to_snbt({"text":"✦ Menú RPG (Clic Derecho) ✦","color":"light_purple","bold":True})}] 1',
        f'give @s {NS}:arcane_wand[minecraft:custom_name={to_snbt({"text":"🪄 Varita Arcana (Clic Derecho = Hechizo)","color":"aqua","bold":True})}] 1',
        f'give @s {NS}:soul_ring[minecraft:custom_name={to_snbt({"text":"💍 Anillo de Vínculo (Mano Izq = Aura | Clic Der = TP)","color":"light_purple","bold":True})}] 1',
        f'give @s {NS}:duo_pouch[minecraft:custom_name={to_snbt({"text":"🎒 Bolsa Compartida (Clic Derecho)","color":"gold","bold":True})}] 1',
        f"give @s {NS}:cozy_coffee 2",
        f"give @s {NS}:strawberry_cake 2",
        f"give @s {NS}:love_letter 2",
        "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.2",
        tellraw(
            "@s",
            [
                {"text": "🎁 ¡Listo para jugar! ", "color": "gold", "bold": True},
                {"text": "Usa Clic Derecho en tu Varita, Anillo o Menú. ", "color": "white"},
                tr_btn("[🏠 CREAR CABAÑA CON 3 COFRES VISUALES]", "green", 506, "Construye el Refugio Soulbound con Roster de Clases, Armería de Reliquias y Mejoras"),
            ],
        ),
    ]
    w_text(FN / "rpg/give_kit.mcfunction", "\n".join(kit))


def build_ui_menus() -> None:
    # 1. Hub
    hub = [
        tellraw("@s", {"text": "══════════ ✦ SOULBOUND RPG v2.0 ✦ ══════════", "color": "light_purple", "bold": True}),
        tellraw(
            "@s",
            [
                {"text": "Nv.", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_level"}, "color": "gold", "bold": True},
                {"text": " | XP ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_xp"}, "color": "green"},
                {"text": "/", "color": "dark_gray"},
                {"score": {"name": "@s", "objective": "sr_xp_next"}, "color": "green"},
                {"text": " | 💧", "color": "aqua"},
                {"score": {"name": "@s", "objective": "sr_mana"}, "color": "aqua"},
                {"text": "/", "color": "dark_gray"},
                {"score": {"name": "@s", "objective": "sr_mana_max"}, "color": "aqua"},
                {"text": " | SP:", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_sp"}, "color": "yellow", "bold": True},
                {"text": " | Stats:", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_stat_pts"}, "color": "gold", "bold": True},
                {"text": " | ♥Vínculo:", "color": "light_purple"},
                {"score": {"name": "#couple", "objective": "sr_bond_lvl"}, "color": "light_purple", "bold": True},
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[⚔ Clases (10)] ", "red", 2, "Elige entre 10 clases RPG"),
                tr_btn("[📊 Atributos] ", "gold", 10, "Sube Fuerza, Inteligencia, Vitalidad y Agilidad"),
                tr_btn("[🌳 Árbol (30)] ", "green", 3, "6 ramas de pasivos y hechizos"),
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[✨ Hechizos (24)] ", "aqua", 4, "Grimorio por escuelas mágicas + 3 ranuras rápidas"),
                tr_btn("[♥ Pareja] ", "light_purple", 5, "Vínculo, TP, Bolsa, Cartas y Nivel de Afinidad"),
                tr_btn("[📜 Reto] ", "yellow", 6, "Reto diario en pareja"),
                tr_btn("[📖 Guía]", "white", 17, "Recibir el Pergamino/Guía ilustrada de 8 páginas", bold=False),
                {"text": " "},
                tr_btn("[HUD]", "gray", 8, "Mostrar u ocultar barra inferior", bold=False),
            ],
        ),
        tellraw(
            "@s",
            [
                {"text": "Ranura activa en Varita: ", "color": "gray"},
                {"text": "#", "color": "aqua"},
                {"score": {"name": "@s", "objective": "sr_active_slot"}, "color": "aqua", "bold": True},
                {"text": "  "},
                tr_btn("[🔄 Cambiar Ranura 1/2/3]", "yellow", 11, "Cambia entre tus 3 hechizos rápidos equipados", bold=False),
                {"text": "  "},
                tr_btn("[🏠 Crear Cabaña]", "green", 506, "Construye el Refugio Soulbound con Roster visual y cofre", bold=True),
            ],
        ),
        tellraw("@s", {"text": "════════════════════════════════════════════", "color": "light_purple"}),
    ]
    w_text(FN / "ui/hub.mcfunction", "\n".join(hub))

    # 2. Classes (10)
    cls_lines = [tellraw("@s", {"text": "══════ ⚔ ELIGE TU CLASE (10 CLASES) ══════", "color": "red", "bold": True})]
    for cid, name, color, desc, *_ in CLASSES:
        cls_lines.append(tellraw("@s", [tr_btn(f"[{name}]", color, 100 + cid, f"Elegir {name}"), {"text": f" {desc}", "color": "gray"}]))
    cls_lines.append(tellraw("@s", [tr_btn("« Volver al Hub", "yellow", 1, "Volver")]))
    w_text(FN / "ui/classes.mcfunction", "\n".join(cls_lines))

    # 10. Stats Menu (STR, INT, VIT, AGI)
    st_lines = [
        tellraw("@s", {"text": "══════ 📊 ATRIBUTOS RPG ══════", "color": "gold", "bold": True}),
        tellraw(
            "@s",
            [
                {"text": "Puntos disponibles: ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_stat_pts"}, "color": "yellow", "bold": True},
                {"text": "  (ganas +2 al subir de nivel)", "color": "dark_gray"},
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[+1 FUE]", "red", 21, "+0.5 Daño de ataque base"),
                {"text": " Fuerza: ", "color": "white"},
                {"score": {"name": "@s", "objective": "sr_str"}, "color": "red", "bold": True},
                {"text": "  |  "},
                tr_btn("[+1 INT]", "aqua", 22, "+12 Maná máximo y mayor poder mágico"),
                {"text": " Inteligencia: ", "color": "white"},
                {"score": {"name": "@s", "objective": "sr_int"}, "color": "aqua", "bold": True},
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[+1 VIT]", "green", 23, "+2 HP (+1 corazón) máximo permanente"),
                {"text": " Vitalidad: ", "color": "white"},
                {"score": {"name": "@s", "objective": "sr_vit"}, "color": "green", "bold": True},
                {"text": "  |  "},
                tr_btn("[+1 AGI]", "yellow", 24, "+Velocidad de movimiento permanente"),
                {"text": " Agilidad: ", "color": "white"},
                {"score": {"name": "@s", "objective": "sr_agi"}, "color": "yellow", "bold": True},
            ],
        ),
        tellraw("@s", [tr_btn("[♻ Resetear Build (Respec)]", "dark_aqua", 12, "Devuelve todos tus SP y puntos de Atributo", bold=False), {"text": "  "}, tr_btn("« Volver", "yellow", 1, "Volver")]),
    ]
    w_text(FN / "ui/stats.mcfunction", "\n".join(st_lines))

    # 3 & 13. Skill Tree (2 pages x 3 branches)
    b_colors = {"Combate": "red", "Magia": "aqua", "Exploración": "green", "Pareja": "light_purple", "Elemental": "gold", "Arcana": "dark_purple"}
    for page, fname, branches, other_id, other_lbl in [
        (1, "ui/skills_p1.mcfunction", ["Combate", "Magia", "Exploración"], 13, "Ver Escuelas & Pareja (Pág. 2) »"),
        (2, "ui/skills_p2.mcfunction", ["Pareja", "Elemental", "Arcana"], 3, "« Ver Combate, Magia y Exploración (Pág. 1)"),
    ]:
        lines = [
            tellraw("@s", {"text": f"══════ 🌳 ÁRBOL DE HABILIDADES (PÁG. {page}/2) ══════", "color": "green", "bold": True}),
            tellraw(
                "@s",
                [
                    {"text": "SP disponibles: ", "color": "gray"},
                    {"score": {"name": "@s", "objective": "sr_sp"}, "color": "yellow", "bold": True},
                    {"text": "  (1 SP/nodo, orden 1→5)  ", "color": "dark_gray"},
                    tr_btn(other_lbl, "aqua", other_id, "Cambiar página del árbol", bold=False),
                ],
            ),
        ]
        for b in branches:
            row: list[object] = [{"text": f"{b}: ", "color": b_colors[b], "bold": True}]
            for idx, _, br, tier, sname, sdesc, _, _ in SKILLS:
                if br == b:
                    row.append(tr_btn(f"[{tier}.{sname}] ", "white", 200 + idx, f"{sdesc} (Coste: 1 SP)", bold=False))
            lines.append(tellraw("@s", row))
        lines.append(tellraw("@s", [tr_btn("[♻ Respec]", "dark_aqua", 12, "Reiniciar puntos", bold=False), {"text": "  "}, tr_btn("« Volver al Hub", "yellow", 1, "Volver")]))
        w_text(FN / fname, "\n".join(lines))

    # 4, 14, 15, 16. Spells Menu (4 School Tabs)
    schools = [
        (1, "ui/spells_p1.mcfunction", "🔥 ELEMENTAL", "gold", 4),
        (2, "ui/spells_p2.mcfunction", "💚 LUZ & PAREJA", "light_purple", 14),
        (3, "ui/spells_p3.mcfunction", "⚔ COMBATE & SOMBRAS", "red", 15),
        (4, "ui/spells_p4.mcfunction", "🌌 ARCANA & DEFINITIVAS", "dark_purple", 16),
    ]
    for pg, fname, title, col, _ in schools:
        tabs = [
            tr_btn("[Elemental] ", "gold", 4, "Ver hechizos Elementales", bold=(pg == 1)),
            tr_btn("[Luz/Pareja] ", "light_purple", 14, "Ver hechizos de Luz y Pareja", bold=(pg == 2)),
            tr_btn("[Combate] ", "red", 15, "Ver hechizos de Combate y Sombras", bold=(pg == 3)),
            tr_btn("[Arcana]", "dark_purple", 16, "Ver hechizos Arcanos y Definitivas", bold=(pg == 4)),
        ]
        lines = [
            tellraw("@s", {"text": f"══════ ✨ GRIMORIO: {title} ══════", "color": col, "bold": True}),
            tellraw("@s", tabs),
            tellraw(
                "@s",
                [
                    {"text": "Equipar guarda en Ranura #", "color": "gray"},
                    {"score": {"name": "@s", "objective": "sr_active_slot"}, "color": "yellow", "bold": True},
                    {"text": "  "},
                    tr_btn("[Cambiar Ranura 1/2/3]", "yellow", 11, "Rotar ranura rápida de la Varita", bold=False),
                ],
            ),
        ]
        for sid, _, sname, spg, cost, _, req, _ in SPELLS:
            if spg == pg:
                lines.append(
                    tellraw(
                        "@s",
                        [
                            tr_btn("[Lanzar]", "aqua", 300 + sid, f"Lanzar {sname} ({cost} Maná)"),
                            {"text": " "},
                            tr_btn("[Equipar]", "gold", 400 + sid, f"Asignar {sname} a la ranura activa de tu Varita", bold=False),
                            {"text": f" {sname} ", "color": "white", "bold": True},
                            {"text": f"({cost} MP | {req})", "color": "gray"},
                        ],
                    )
                )
        lines.append(tellraw("@s", [tr_btn("« Volver al Hub", "yellow", 1, "Volver")]))
        w_text(FN / fname, "\n".join(lines))

    # 5. Duo Menu
    duo = [
        tellraw("@s", {"text": "══════ ♥ MODO PAREJA SOULBOUND ♥ ══════", "color": "light_purple", "bold": True}),
        tellraw(
            "@s",
            [
                {"text": "Nivel de Vínculo: ", "color": "gray"},
                {"score": {"name": "#couple", "objective": "sr_bond_lvl"}, "color": "light_purple", "bold": True},
                {"text": "/10  |  Afinidad: ", "color": "gray"},
                {"score": {"name": "#couple", "objective": "sr_bond_xp"}, "color": "pink" if False else "light_purple"},
                {"text": "/100  (sube peleando juntos, con retos, cartas y combos)", "color": "dark_gray"},
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[♥ Vincular Pareja] ", "light_purple", 501, "Enlaza a los 2 jugadores"),
                tr_btn("[✦ TP a mi Pareja] ", "aqua", 502, "Portal de corazones del Anillo"),
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[🎒 Bolsa Compartida] ", "gold", 503, "Guarda/retira objeto con tu mano izquierda"),
                tr_btn("[💌 Carta de Amor] ", "red", 504, "Envía un mensaje romántico (+Afinidad)"),
            ],
        ),
        tellraw("@s", {"text": "Pasivos: Aura juntos • Corazones al acercarse (Vínculo≥3) • Rescate automático • Fogata Mágica", "color": "gray"}),
        tellraw("@s", [tr_btn("« Volver al Hub", "yellow", 1, "Volver")]),
    ]
    w_text(FN / "ui/duo.mcfunction", "\n".join(duo))

    # 6. Quests
    q_lines = [
        tellraw("@s", {"text": "══════ 📜 RETO DIARIO EN PAREJA ══════", "color": "gold", "bold": True}),
        "execute if score #quest sr_quest_id matches 1 run " + tellraw("@s", {"text": "Reto: Derroten 10 mobs entre los dos (+140 XP + 4 Cristales + 25 Afinidad)", "color": "white"}),
        "execute if score #quest sr_quest_id matches 2 run " + tellraw("@s", {"text": "Reto: Minen 30 bloques de piedra/minerales (+140 XP + 4 Cristales + 25 Afinidad)", "color": "white"}),
        "execute if score #quest sr_quest_id matches 3 run " + tellraw("@s", {"text": "Reto: Exploren 400 bloques juntos (+140 XP + 4 Cristales + 25 Afinidad)", "color": "white"}),
        "execute if score #quest sr_quest_id matches 4 run " + tellraw("@s", {"text": "Reto: Lancen 6 hechizos mágicos (+140 XP + 4 Cristales + 25 Afinidad)", "color": "white"}),
        "execute if score #quest sr_quest_id matches 5 run " + tellraw("@s", {"text": "Reto: Usen el Anillo o envíen Cartas de Amor 2 veces (+140 XP + 4 Cristales + 25 Afinidad)", "color": "white"}),
        "execute if score #quest sr_quest_id matches 6 run " + tellraw("@s", {"text": "Reto: Disfruten 2 Comidas Cozy o Pociones de Maná (+140 XP + 4 Cristales + 25 Afinidad)", "color": "white"}),
        tellraw(
            "@s",
            [
                {"text": "Progreso: ", "color": "gray"},
                {"score": {"name": "#quest", "objective": "sr_quest_prog"}, "color": "green", "bold": True},
                {"text": " / ", "color": "dark_gray"},
                {"score": {"name": "#quest", "objective": "sr_quest_goal"}, "color": "gold", "bold": True},
                {"text": "  "},
                tr_btn("[🔄 Cambiar Reto]", "yellow", 505, "Genera otro reto"),
            ],
        ),
        tellraw("@s", [tr_btn("« Volver al Hub", "yellow", 1, "Volver")]),
    ]
    w_text(FN / "ui/quests.mcfunction", "\n".join(q_lines))

    # 7. Guide
    g_lines = [
        tellraw("@s", {"text": "══════ 📖 GUÍA SOULBOUND RPG v2.0 ══════", "color": "white", "bold": True}),
        tellraw("@s", {"text": "• Menú: /trigger sr_menu  o  Shift con el Grimorio RPG", "color": "yellow"}),
        tellraw("@s", {"text": "• Hechizo rápido: Shift con Varita Arcana (3 ranuras configurables!)", "color": "aqua"}),
        tellraw("@s", {"text": "• Reliquias directas (Shift): Bastón Escarcha=Nova, Reloj=Burbuja Temporal, Orbe=Agujero Negro, Tomo=Rayo Encadenado, Bastón Bosque=Santuario, Pluma=Fénix Dual", "color": "light_purple"}),
        tellraw("@s", {"text": "• Fogata Mágica: acércate para regenerar vida y maná rápidamente con corazones", "color": "gold"}),
        tellraw("@s", {"text": "• Pergamino de Reinicio (Shift): devuelve tus SP y Atributos para cambiar de build", "color": "green"}),
        tellraw("@s", [tr_btn("[Kit Inicial]", "aqua", 9, "Recibir objetos básicos"), {"text": "  "}, tr_btn("« Volver", "yellow", 1, "Volver")]),
    ]
    w_text(FN / "ui/guide.mcfunction", "\n".join(g_lines))


def build_vfx_engine() -> None:
    """Multi-tick animated VFX engine for projectiles, rings, helices, wings, storms, black hole & starfall."""
    # Main VFX tick called every tick (20Hz)
    w_text(
        FN / "vfx/tick.mcfunction",
        "\n".join(
            [
                "# Advance all active multi-tick VFX markers and 3D displays",
                "execute as @e[tag=sr_vfx_disp] run scoreboard players remove @s sr_vfx_life 1",
                "kill @e[tag=sr_vfx_disp,scores={sr_vfx_life=..0}]",
                "execute as @e[type=minecraft:marker,tag=sr_vfx] at @s run function soulbound_rpg:vfx/step_marker",
            ]
        ),
    )

    step = [
        "scoreboard players remove @s sr_vfx_life 1",
        "scoreboard players add @s sr_vfx_step 1",
        f"execute if entity @s[tag=sr_vfx_fireball] run function {NS}:vfx/fireball_tick",
        f"execute if entity @s[tag=sr_vfx_icelance] run function {NS}:vfx/icelance_tick",
        f"execute if entity @s[tag=sr_vfx_arrows] run function {NS}:vfx/arrows_tick",
        f"execute if entity @s[tag=sr_vfx_frost] run function {NS}:vfx/frost_tick",
        f"execute if entity @s[tag=sr_vfx_storm] run function {NS}:vfx/storm_tick",
        f"execute if entity @s[tag=sr_vfx_fissure] run function {NS}:vfx/fissure_tick",
        f"execute if entity @s[tag=sr_vfx_gravity] run function {NS}:vfx/gravity_tick",
        f"execute if entity @s[tag=sr_vfx_grove] run function {NS}:vfx/grove_tick",
        f"execute if entity @s[tag=sr_vfx_chrono] run function {NS}:vfx/chrono_tick",
        f"execute if entity @s[tag=sr_vfx_starfall] run function {NS}:vfx/starfall_tick",
        f"execute if entity @s[tag=sr_vfx_phoenix] run function {NS}:vfx/phoenix_tick",
        f"execute if entity @s[tag=sr_vfx_heal] run function {NS}:vfx/heal_tick",
        f"execute if entity @s[tag=sr_vfx_aegis] run function {NS}:vfx/aegis_tick",
        f"execute if entity @s[tag=sr_vfx_soul] run function {NS}:vfx/soul_tick",
        f"execute if entity @s[tag=sr_vfx_bard] run function {NS}:vfx/bard_tick",
        f"execute if entity @s[tag=sr_vfx_warcry] run function {NS}:vfx/warcry_tick",
        f"execute if entity @s[tag=sr_vfx_sun] run function {NS}:vfx/sun_tick",
        f"execute if entity @s[tag=sr_vfx_portal] run function {NS}:vfx/portal_tick",
        f"execute if entity @s[tag=sr_vfx_lvlup] run function {NS}:vfx/lvlup_tick",
        "execute if score @s sr_vfx_life matches ..0 run kill @s",
    ]
    w_text(FN / "vfx/step_marker.mcfunction", "\n".join(step))

    # 1. Flying Fireball projectile
    w_text(
        FN / "vfx/fireball_tick.mcfunction",
        "\n".join(
            [
                "tp @s ^ ^ ^1.15",
                "particle minecraft:flame ~ ~ ~ 0.15 0.15 0.15 0.03 8 force",
                "particle minecraft:lava ~ ~ ~ 0.1 0.1 0.1 0.02 2 force",
                "particle minecraft:smoke ~ ~ ~ 0.1 0.1 0.1 0.02 4 force",
                # Impact check: hit non-air block, hit enemy, or reached max range
                f"execute unless block ~ ~ ~ #minecraft:air run function {NS}:vfx/fireball_boom",
                f"execute if score @s sr_vfx_life matches 1.. if entity {ENEMY_SEL[:-1]},distance=..1.9] run function {NS}:vfx/fireball_boom",
                f"execute if score @s sr_vfx_life matches ..0 run function {NS}:vfx/fireball_boom",
            ]
        ),
    )
    w_text(
        FN / "vfx/fireball_boom.mcfunction",
        "\n".join(
            [
                "particle minecraft:explosion_emitter ~ ~ ~ 0.3 0.3 0.3 0.1 1 force",
                "particle minecraft:lava ~ ~0.3 ~ 1.0 0.8 1.0 0.15 24 force",
            ]
            + ring_particles("minecraft:flame", 1.8, 12, 0.2, 0.0, 0.04, 2)
            + ring_particles("minecraft:flame", 3.4, 16, 0.4, 0.2, 0.05, 2)
            + [
                f"execute as {ENEMY_SEL[:-1]},distance=..4.5] run damage @s 10 minecraft:on_fire",
                f"effect give {ENEMY_SEL[:-1]},distance=..4.5] minecraft:slowness 3 1 true",
                "playsound minecraft:entity.generic.explode player @a[distance=..28] ~ ~ ~ 0.9 1.1",
                "scoreboard players set @s sr_vfx_life 0",
            ]
        ),
    )

    # 2. Flying Ice Lance projectile
    w_text(
        FN / "vfx/icelance_tick.mcfunction",
        "\n".join(
            [
                "tp @s ^ ^ ^1.35",
                "particle minecraft:snowflake ~ ~ ~ 0.12 0.12 0.12 0.02 8 force",
                "particle minecraft:end_rod ~ ~ ~ 0.06 0.06 0.06 0.01 3 force",
                f"execute unless block ~ ~ ~ #minecraft:air run function {NS}:vfx/icelance_hit",
                f"execute if score @s sr_vfx_life matches 1.. if entity {ENEMY_SEL[:-1]},distance=..1.8] run function {NS}:vfx/icelance_hit",
                f"execute if score @s sr_vfx_life matches ..0 run function {NS}:vfx/icelance_hit",
            ]
        ),
    )
    w_text(
        FN / "vfx/icelance_hit.mcfunction",
        "\n".join(
            ring_particles("minecraft:snowflake", 2.2, 12, 0.3, 0.0, 0.04, 3)
            + [
                "particle minecraft:cloud ~ ~0.4 ~ 0.8 0.5 0.8 0.06 18 force",
                f"execute as {ENEMY_SEL[:-1]},distance=..3.5] run damage @s 9 minecraft:freeze",
                f"effect give {ENEMY_SEL[:-1]},distance=..3.5] minecraft:slowness 6 3 true",
                "playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.9 1.6",
                "scoreboard players set @s sr_vfx_life 0",
            ]
        ),
    )

    # 3. Physical Falling Arrow Rain
    w_text(
        FN / "vfx/arrows_tick.mcfunction",
        "\n".join(
            [
                # Pulsing ground reticle
                "execute if score @s sr_vfx_step matches 1 run particle minecraft:end_rod ~ ~0.2 ~ 2.2 0.1 2.2 0.01 25 force",
                # Drop real physical arrows every 2 ticks across spread offsets
                "execute if score @s sr_vfx_step matches 2 run summon minecraft:arrow ~0 ~11 ~0 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 4 run summon minecraft:arrow ~2.1 ~11 ~1.2 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 6 run summon minecraft:arrow ~-2.0 ~11 ~1.5 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 8 run summon minecraft:arrow ~1.5 ~11 ~-2.1 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 10 run summon minecraft:arrow ~-1.8 ~11 ~-1.8 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 12 run summon minecraft:arrow ~0.8 ~12 ~2.4 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 14 run summon minecraft:arrow ~-2.4 ~12 ~0.2 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 16 run summon minecraft:arrow ~2.4 ~12 ~-0.6 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 18 run summon minecraft:arrow ~-0.5 ~12 ~-2.4 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}",
                "execute if score @s sr_vfx_step matches 2..18 run particle minecraft:crit ~ ~2 ~ 2.4 1.5 2.4 0.1 10 force",
                f"execute if score @s sr_vfx_step matches 10 run tag {ENEMY_SEL[:-1]},distance=..5.5] add sr_moon_mark",
                f"execute if score @s sr_vfx_step matches 10 run effect give {ENEMY_SEL[:-1]},distance=..5.5] minecraft:glowing 10 0 true",
                f"execute if score @s sr_vfx_step matches 14 as {ENEMY_SEL[:-1]},distance=..5.5] run damage @s 6 minecraft:magic",
                "execute if score @s sr_vfx_step matches 2 run playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.9 1.2",
                "execute if score @s sr_vfx_step matches 10 run playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.9 1.35",
            ]
        ),
    )

    # 4. Frost Nova (3-stage expanding 16-point rings!)
    w_text(FN / "vfx/frost_r1.mcfunction", "\n".join(ring_particles("minecraft:snowflake", 2.2, 14, 0.3, 0.0, 0.02, 3) + ring_particles("minecraft:end_rod", 2.2, 7, 0.5, 0.2)))
    w_text(FN / "vfx/frost_r2.mcfunction", "\n".join(ring_particles("minecraft:snowflake", 4.6, 16, 0.4, 0.15, 0.03, 3) + ring_particles("minecraft:cloud", 4.6, 8, 0.2, 0.0, 0.02, 2)))
    w_text(FN / "vfx/frost_r3.mcfunction", "\n".join(ring_particles("minecraft:snowflake", 7.2, 18, 0.5, 0.3, 0.04, 3) + ring_particles("minecraft:end_rod", 7.2, 9, 0.8, 0.1)))
    w_text(
        FN / "vfx/frost_tick.mcfunction",
        "\n".join(
            [
                f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/frost_r1",
                f"execute if score @s sr_vfx_step matches 6 run function {NS}:vfx/frost_r2",
                f"execute if score @s sr_vfx_step matches 12 run function {NS}:vfx/frost_r3",
                f"execute if score @s sr_vfx_step matches 6 as {ENEMY_SEL[:-1]},distance=..6.0] run damage @s 6 minecraft:freeze",
                f"execute if score @s sr_vfx_step matches 12 as {ENEMY_SEL[:-1]},distance=..8.0] run damage @s 4 minecraft:freeze",
                f"execute if score @s sr_vfx_step matches 6 run effect give {ENEMY_SEL[:-1]},distance=..8.0] minecraft:slowness 9 3 true",
                "execute if score @s sr_vfx_step matches 6 run playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.8 1.4",
                "execute if score @s sr_vfx_step matches 12 run playsound minecraft:block.amethyst_block.chime player @a[distance=..24] ~ ~ ~ 1 1.6",
            ]
        ),
    )

    # 5. Storm Cloud + staggered real lightning
    w_text(
        FN / "vfx/storm_tick.mcfunction",
        "\n".join(
            [
                "particle minecraft:cloud ~ ~7.5 ~ 3.5 0.6 3.5 0.02 20 force",
                "particle minecraft:electric_spark ~ ~6.8 ~ 3.0 0.5 3.0 0.15 14 force",
                "particle minecraft:rain ~ ~4.5 ~ 3.5 2.0 3.5 0.1 25 force",
                f"execute if score @s sr_vfx_step matches 4 at {HOSTILE_SAFE_SEL[:-1]},distance=..11,limit=2,sort=nearest] run summon minecraft:lightning_bolt ~ ~ ~",
                f"execute if score @s sr_vfx_step matches 12 at {HOSTILE_SAFE_SEL[:-1]},distance=..11,limit=2,sort=random] run summon minecraft:lightning_bolt ~ ~ ~",
                f"execute if score @s sr_vfx_step matches 20 at {HOSTILE_SAFE_SEL[:-1]},distance=..11,limit=2,sort=random] run summon minecraft:lightning_bolt ~ ~ ~",
            ]
        ),
    )

    # 6. Magma Fissure (advancing erupting line!)
    w_text(
        FN / "vfx/fissure_tick.mcfunction",
        "\n".join(
            [
                "tp @s ^ ^ ^0.65",
                "particle minecraft:smoke ~ ~0.1 ~ 0.3 0.1 0.3 0.02 6 force",
                "particle minecraft:flame ~ ~0.2 ~ 0.35 0.25 0.35 0.05 8 force",
                "execute if score @s sr_vfx_step matches 3 run function soulbound_rpg:vfx/fissure_erupt",
                "execute if score @s sr_vfx_step matches 7 run function soulbound_rpg:vfx/fissure_erupt",
                "execute if score @s sr_vfx_step matches 11 run function soulbound_rpg:vfx/fissure_erupt",
                "execute if score @s sr_vfx_step matches 15 run function soulbound_rpg:vfx/fissure_erupt",
                "execute if score @s sr_vfx_step matches 19 run function soulbound_rpg:vfx/fissure_erupt",
            ]
        ),
    )
    w_text(
        FN / "vfx/fissure_erupt.mcfunction",
        "\n".join(
            [
                "particle minecraft:lava ~ ~0.5 ~ 0.6 1.2 0.6 0.15 18 force",
                "particle minecraft:flame ~ ~1.0 ~ 0.5 1.4 0.5 0.1 25 force",
                "particle minecraft:explosion ~ ~0.8 ~ 0.4 0.4 0.4 0.1 2 force",
                f"execute as {ENEMY_SEL[:-1]},distance=..3.2] run damage @s 8 minecraft:on_fire",
                "playsound minecraft:item.firecharge.use player @a[distance=..24] ~ ~ ~ 0.9 0.7",
            ]
        ),
    )

    # 7. Gravity Orb -> Black Hole Vortex!
    w_text(
        FN / "vfx/gravity_tick.mcfunction",
        "\n".join(
            [
                # Steps 1..10: fly forward
                "execute if score @s sr_vfx_step matches 1..10 run tp @s ^ ^ ^0.95",
                "execute if score @s sr_vfx_step matches 1..10 run particle minecraft:reverse_portal ~ ~ ~ 0.2 0.2 0.2 0.05 12 force",
                "execute if score @s sr_vfx_step matches 1..10 run particle minecraft:witch ~ ~ ~ 0.15 0.15 0.15 0.02 6 force",
                "execute if score @s sr_vfx_step matches 11 run playsound minecraft:block.portal.trigger player @a[distance=..28] ~ ~ ~ 0.8 0.6",
                # Steps 11..40: BLACK HOLE pulls mobs inward!
                "execute if score @s sr_vfx_step matches 11..40 run particle minecraft:portal ~ ~0.5 ~ 2.2 1.0 2.2 0.5 30 force",
                "execute if score @s sr_vfx_step matches 11..40 run particle minecraft:reverse_portal ~ ~0.5 ~ 0.6 0.6 0.6 0.2 16 force",
                "execute if score @s sr_vfx_step matches 11..40 run particle minecraft:squid_ink ~ ~0.5 ~ 0.35 0.35 0.35 0.02 8 force",
                f"execute if score @s sr_vfx_step matches 12..38 as {ENEMY_SEL[:-1]},distance=1.5..8.5] facing entity @e[type=minecraft:marker,tag=sr_vfx_gravity,limit=1,sort=nearest] feet run tp @s ^ ^0.05 ^0.35",
                f"execute if score @s sr_vfx_step matches 18 as {ENEMY_SEL[:-1]},distance=..4.5] run damage @s 5 minecraft:magic",
                f"execute if score @s sr_vfx_step matches 28 as {ENEMY_SEL[:-1]},distance=..4.5] run damage @s 5 minecraft:magic",
                f"execute if score @s sr_vfx_step matches 38 as {ENEMY_SEL[:-1]},distance=..5.5] run damage @s 7 minecraft:magic",
                "execute if score @s sr_vfx_step matches 39 run particle minecraft:explosion_emitter ~ ~0.5 ~ 0.5 0.5 0.5 0.1 1 force",
                "execute if score @s sr_vfx_step matches 39 run playsound minecraft:entity.enderman.teleport player @a[distance=..28] ~ ~ ~ 1 0.5",
            ]
        ),
    )

    # 8. Grove Sanctuary (Druid 40-tick blossom circle)
    w_text(FN / "vfx/grove_ring.mcfunction", "\n".join(ring_particles("minecraft:cherry_leaves", 4.5, 14, 0.4, 0.0, 0.02, 2) + ring_particles("minecraft:happy_villager", 4.5, 7, 0.8, 0.2, 0.02, 1)))
    w_text(
        FN / "vfx/grove_tick.mcfunction",
        "\n".join(
            [
                f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/grove_ring",
                f"execute if score @s sr_vfx_step matches 10 run function {NS}:vfx/grove_ring",
                f"execute if score @s sr_vfx_step matches 20 run function {NS}:vfx/grove_ring",
                f"execute if score @s sr_vfx_step matches 30 run function {NS}:vfx/grove_ring",
                "particle minecraft:spore_blossom_air ~ ~1.8 ~ 3.5 1.0 3.5 0.02 6 force",
                "execute if score @s sr_vfx_step matches 1 run effect give @a[distance=..5.5] minecraft:regeneration 6 1 true",
                "execute if score @s sr_vfx_step matches 20 run effect give @a[distance=..5.5] minecraft:instant_health 1 0 true",
                f"execute if score @s sr_vfx_step matches 10 run effect give {ENEMY_SEL[:-1]},distance=..5.5] minecraft:slowness 6 4 true",
                f"execute if score @s sr_vfx_step matches 25 run effect give {ENEMY_SEL[:-1]},distance=..5.5] minecraft:poison 5 1 true",
            ]
        ),
    )

    # 9. Chrono Bubble (35-tick crystalline time dome)
    w_text(FN / "vfx/chrono_ring.mcfunction", "\n".join(ring_particles("minecraft:end_rod", 5.0, 16, 0.4, 0.0, 0.0, 1) + ring_particles("minecraft:enchant", 5.0, 12, 2.2, 0.2, 0.2, 2)))
    w_text(
        FN / "vfx/chrono_tick.mcfunction",
        "\n".join(
            [
                f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/chrono_ring",
                f"execute if score @s sr_vfx_step matches 12 run function {NS}:vfx/chrono_ring",
                f"execute if score @s sr_vfx_step matches 24 run function {NS}:vfx/chrono_ring",
                "execute if score @s sr_vfx_step matches 1..35 run particle minecraft:electric_spark ~ ~1.2 ~ 3.5 1.2 3.5 0.01 4 force",
                f"effect give {ENEMY_SEL[:-1]},distance=..6.0] minecraft:slowness 2 5 true",
                f"effect give {ENEMY_SEL[:-1]},distance=..6.0] minecraft:weakness 2 2 true",
                "effect give @a[distance=..6.0] minecraft:haste 2 2 true",
                "effect give @a[distance=..6.0] minecraft:speed 2 1 true",
                "execute if score @s sr_vfx_step matches 10 run playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 0.7 1.8",
                "execute if score @s sr_vfx_step matches 20 run playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 0.7 1.5",
                "execute if score @s sr_vfx_step matches 30 run playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 0.7 1.2",
            ]
        ),
    )

    # 10. Starfall (6 shooting stars falling from the sky!)
    star_offsets = [(0, 0), (2.8, 1.5), (-2.6, 1.8), (1.9, -2.5), (-2.2, -2.0), (0.5, 2.8)]
    st_tick = ["particle minecraft:end_rod ~ ~6 ~ 3.5 1.0 3.5 0.05 12 force"]
    for idx, (ox, oz) in enumerate(star_offsets):
        step_n = 4 + idx * 5
        st_tick.append(f"execute if score @s sr_vfx_step matches {step_n} positioned ~{ox} ~ ~{oz} run function {NS}:vfx/star_impact")
    w_text(FN / "vfx/starfall_tick.mcfunction", "\n".join(st_tick))
    w_text(
        FN / "vfx/star_impact.mcfunction",
        "\n".join(
            [
                "particle minecraft:firework ~ ~5 ~ 0.2 3.0 0.2 0.05 25 force",
                "particle minecraft:end_rod ~ ~3 ~ 0.3 2.5 0.3 0.08 25 force",
                "particle minecraft:explosion_emitter ~ ~0.4 ~ 0.2 0.2 0.2 0.1 1 force",
            ]
            + ring_particles("minecraft:end_rod", 2.5, 12, 0.3, 0.0, 0.05, 2)
            + [
                f"execute as {ENEMY_SEL[:-1]},distance=..4.0] run damage @s 11 minecraft:magic",
                "playsound minecraft:entity.firework_rocket.large_blast player @a[distance=..32] ~ ~ ~ 1 0.9",
            ]
        ),
    )

    # 11. Dual Phoenix (Animated Rising Wings + Double Helix!)
    ph_lines = []
    for s in range(1, 30, 3):
        y = 0.2 + (s / 30.0) * 2.4
        ang = s * 0.45
        sub = (
            helix_particles("minecraft:flame", 1.3, y, ang, 2)
            + helix_particles("minecraft:heart", 1.7, y + 0.3, ang + 1.5, 2)
            + phoenix_wings(0.6 + (s / 30.0) * 0.6, 2.2 + (s / 30.0) * 1.4)
        )
        w_text(FN / f"vfx/phoenix_f{s}.mcfunction", "\n".join(sub))
        ph_lines.append(f"execute if score @s sr_vfx_step matches {s} run function {NS}:vfx/phoenix_f{s}")
    ph_lines += [
        f"execute if score @s sr_vfx_step matches 10 as {ENEMY_SEL[:-1]},distance=..8.5] run damage @s 10 minecraft:on_fire",
        f"execute if score @s sr_vfx_step matches 22 as {ENEMY_SEL[:-1]},distance=..9.5] run damage @s 8 minecraft:on_fire",
        "execute if score @s sr_vfx_step matches 15 run playsound minecraft:entity.blaze.ambient player @a[distance=..28] ~ ~ ~ 1 1.3",
    ]
    w_text(FN / "vfx/phoenix_tick.mcfunction", "\n".join(ph_lines))

    # 12. Heal Light (Rising green-gold helix)
    hl_lines = []
    for s in range(1, 20, 2):
        y = 0.1 + (s / 20.0) * 2.2
        sub = helix_particles("minecraft:happy_villager", 1.1, y, s * 0.6, 2) + helix_particles("minecraft:heart", 1.4, y + 0.2, s * 0.6 + 1.0, 2)
        w_text(FN / f"vfx/heal_f{s}.mcfunction", "\n".join(sub))
        hl_lines.append(f"execute if score @s sr_vfx_step matches {s} run function {NS}:vfx/heal_f{s}")
    w_text(FN / "vfx/heal_tick.mcfunction", "\n".join(hl_lines))

    # 13. Holy Aegis (Rotating golden dome)
    ae_lines = []
    for idx, s in enumerate([1, 7, 13, 19]):
        sub = ring_particles("minecraft:end_rod", 2.0, 12, 0.8, idx * 0.26, 0.0, 1) + ring_particles("minecraft:totem_of_undying", 1.6, 8, 1.8, idx * 0.4, 0.02, 1)
        w_text(FN / f"vfx/aegis_f{s}.mcfunction", "\n".join(sub))
        ae_lines.append(f"execute if score @s sr_vfx_step matches {s} run function {NS}:vfx/aegis_f{s}")
    w_text(FN / "vfx/aegis_tick.mcfunction", "\n".join(ae_lines))

    # 14. Soul Harvest (Shrinking inward soul vortex!)
    w_text(FN / "vfx/soul_f1.mcfunction", "\n".join(ring_particles("minecraft:soul_fire_flame", 6.2, 16, 0.4, 0.0, 0.02, 2)))
    w_text(FN / "vfx/soul_f7.mcfunction", "\n".join(ring_particles("minecraft:soul", 4.0, 14, 0.7, 0.3, 0.03, 2)))
    w_text(FN / "vfx/soul_f13.mcfunction", "\n".join(ring_particles("minecraft:soul_fire_flame", 1.8, 10, 1.1, 0.6, 0.04, 2) + ["particle minecraft:witch ~ ~1.2 ~ 0.6 0.6 0.6 0.1 20 force"]))
    w_text(
        FN / "vfx/soul_tick.mcfunction",
        "\n".join(
            [
                f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/soul_f1",
                f"execute if score @s sr_vfx_step matches 7 run function {NS}:vfx/soul_f7",
                f"execute if score @s sr_vfx_step matches 13 run function {NS}:vfx/soul_f13",
            ]
        ),
    )

    # 15. Bard Star Melody (3-note rising chime chord + note ring)
    w_text(FN / "vfx/bard_ring.mcfunction", "\n".join(ring_particles("minecraft:note", 2.8, 10, 1.6, 0.0, 0.6, 1) + ring_particles("minecraft:end_rod", 2.8, 10, 0.6, 0.3, 0.02, 1)))
    w_text(
        FN / "vfx/bard_tick.mcfunction",
        "\n".join(
            [
                f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/bard_ring",
                f"execute if score @s sr_vfx_step matches 8 run function {NS}:vfx/bard_ring",
                f"execute if score @s sr_vfx_step matches 15 run function {NS}:vfx/bard_ring",
                "execute if score @s sr_vfx_step matches 1 run playsound minecraft:block.note_block.chime player @a[distance=..32] ~ ~ ~ 1 1.0",
                "execute if score @s sr_vfx_step matches 7 run playsound minecraft:block.note_block.chime player @a[distance=..32] ~ ~ ~ 1 1.25",
                "execute if score @s sr_vfx_step matches 13 run playsound minecraft:block.note_block.chime player @a[distance=..32] ~ ~ ~ 1 1.5",
            ]
        ),
    )

    # 16. Warcry expanding red/gold shockwave
    w_text(FN / "vfx/warcry_f1.mcfunction", "\n".join(ring_particles("minecraft:flame", 2.2, 12, 0.5, 0.0, 0.04, 2)))
    w_text(FN / "vfx/warcry_f6.mcfunction", "\n".join(ring_particles("minecraft:crit", 4.5, 16, 0.7, 0.2, 0.08, 2) + ["particle minecraft:angry_villager ~ ~1.4 ~ 1.5 0.5 1.5 0.1 12 force"]))
    w_text(FN / "vfx/warcry_tick.mcfunction", f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/warcry_f1\nexecute if score @s sr_vfx_step matches 6 run function {NS}:vfx/warcry_f6")

    # 17. Sunflash rising starburst
    w_text(FN / "vfx/sun_f1.mcfunction", "\n".join(ring_particles("minecraft:end_rod", 3.0, 12, 1.2, 0.0, 0.05, 2) + ["particle minecraft:firework ~ ~2 ~ 0.6 0.6 0.6 0.15 20 force"]))
    w_text(FN / "vfx/sun_f8.mcfunction", "\n".join(ring_particles("minecraft:glow", 5.2, 14, 1.8, 0.3, 0.05, 2)))
    w_text(FN / "vfx/sun_tick.mcfunction", f"execute if score @s sr_vfx_step matches 1 run function {NS}:vfx/sun_f1\nexecute if score @s sr_vfx_step matches 8 run function {NS}:vfx/sun_f8")

    # 18. Heart Portal (Ring TP & Revive)
    pr_lines = []
    for s in range(1, 16, 3):
        y = 0.2 + (s / 16.0) * 2.0
        sub = helix_particles("minecraft:heart", 1.2, y, s * 0.7, 2) + helix_particles("minecraft:end_rod", 1.2, y, s * 0.7 + 1.5, 2)
        w_text(FN / f"vfx/portal_f{s}.mcfunction", "\n".join(sub))
        pr_lines.append(f"execute if score @s sr_vfx_step matches {s} run function {NS}:vfx/portal_f{s}")
    w_text(FN / "vfx/portal_tick.mcfunction", "\n".join(pr_lines))

    # 19. Level-Up celebration pillar
    lv_lines = []
    for s in range(1, 18, 3):
        y = 0.2 + (s / 18.0) * 2.4
        sub = helix_particles("minecraft:totem_of_undying", 1.1, y, s * 0.7, 2) + helix_particles("minecraft:end_rod", 1.4, y, s * 0.7 + 1.5, 2)
        w_text(FN / f"vfx/lvlup_f{s}.mcfunction", "\n".join(sub))
        lv_lines.append(f"execute if score @s sr_vfx_step matches {s} run function {NS}:vfx/lvlup_f{s}")
    lv_lines += [
        "execute if score @s sr_vfx_step matches 1 run playsound minecraft:block.note_block.chime player @a[distance=..16] ~ ~ ~ 1 1.0",
        "execute if score @s sr_vfx_step matches 6 run playsound minecraft:block.note_block.chime player @a[distance=..16] ~ ~ ~ 1 1.33",
        "execute if score @s sr_vfx_step matches 12 run playsound minecraft:block.note_block.chime player @a[distance=..16] ~ ~ ~ 1 1.66",
    ]
    w_text(FN / "vfx/lvlup_tick.mcfunction", "\n".join(lv_lines))

    # 20. Meteor Leap REAL Landing Shockwave!
    w_text(
        FN / "vfx/meteor_land.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_meteor_air 0",
                "particle minecraft:explosion_emitter ~ ~0.3 ~ 0.6 0.3 0.6 0.1 2 force",
                "particle minecraft:lava ~ ~0.4 ~ 1.6 0.8 1.6 0.2 35 force",
            ]
            + ring_particles("minecraft:flame", 2.8, 14, 0.2, 0.0, 0.08, 3)
            + ring_particles("minecraft:flame", 5.5, 18, 0.4, 0.2, 0.1, 3)
            + [
                f"execute as {ENEMY_SEL[:-1]},distance=..6.8] run damage @s 13 minecraft:explosion",
                "playsound minecraft:entity.generic.explode player @a[distance=..32] ~ ~ ~ 1 0.8",
                tellraw("@s", {"text": "☄ ¡IMPACTO METEÓRICO!", "color": "gold", "bold": True}),
            ]
        ),
    )

    # 21. Blade Vortex player-centered spin tick
    w_text(
        FN / "vfx/blade_vortex_tick.mcfunction",
        "\n".join(
            ring_particles("minecraft:crit", 2.6, 8, 1.0, 0.0, 0.15, 2)
            + [
                "particle minecraft:sweep_attack ~ ~1.1 ~ 1.6 0.3 1.6 0.0 4 force",
                f"execute if score @s sr_trail_vortex matches 15 as {ENEMY_SEL[:-1]},distance=..4.5] run damage @s 5 minecraft:magic",
                f"execute if score @s sr_trail_vortex matches 8 as {ENEMY_SEL[:-1]},distance=..4.5] run damage @s 5 minecraft:magic",
                f"execute if score @s sr_trail_vortex matches 2 as {ENEMY_SEL[:-1]},distance=..4.5] run damage @s 6 minecraft:magic",
                "execute if score @s sr_trail_vortex matches 15 run playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1 1.2",
                "execute if score @s sr_trail_vortex matches 8 run playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1 1.4",
            ]
        ),
    )

    # Helper to spawn a VFX marker with tag + lifetime cleanly
    # (Each spell spawns marker with specific tag and sets sr_vfx_life)


def spawn_vfx_cmds(tag: str, life: int, pos: str = "~ ~ ~", rotate_from_caster: bool = False) -> list[str]:
    cmds = [
        f"summon minecraft:marker {pos} {{Tags:[\"sr_vfx\",\"sr_vfx_new\",\"{tag}\"]}}",
        "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life " + str(life),
        "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
    ]
    if rotate_from_caster:
        cmds.append("execute rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~")
    cmds.append("tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new")
    return cmds


def build_classes_and_stats() -> None:
    recalc = [
        "# Recompute max_health, armor, attack_damage, movement_speed, mana_max from class + skills + 4 attributes",
        # Mana max = 100 + class bonus + sk_m1(40) + sk_m5(30) + INT*12
        "scoreboard players set @s sr_mana_max 100",
        "execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana_max 60",
        "execute if score @s sr_class matches 3 run scoreboard players add @s sr_mana_max 25",
        "execute if score @s sr_class matches 7 run scoreboard players add @s sr_mana_max 30",
        "execute if score @s sr_class matches 8 run scoreboard players add @s sr_mana_max 25",
        "execute if score @s sr_class matches 9 run scoreboard players add @s sr_mana_max 20",
        "execute if score @s sr_class matches 10 run scoreboard players add @s sr_mana_max 40",
        "execute if score @s sr_sk_m1 matches 1.. run scoreboard players add @s sr_mana_max 40",
        "execute if score @s sr_sk_m5 matches 1.. run scoreboard players add @s sr_mana_max 30",
        # Add INT * 12 (up to 15 points cleanly)
        "scoreboard players operation @s sr_tmp = @s sr_int",
        "scoreboard players set #twelve sr_tmp 12",
        "scoreboard players operation @s sr_tmp *= #twelve sr_tmp",
        "scoreboard players operation @s sr_mana_max += @s sr_tmp",
        # Max Health (20 + class + skills + VIT*2, mapped across 20..56)
        "scoreboard players set @s sr_tmp 20",
        "execute if score @s sr_class matches 1 run scoreboard players add @s sr_tmp 6",
        "execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4",
        "execute if score @s sr_sk_e1 matches 1.. run scoreboard players add @s sr_tmp 8",
        "execute if score @s sr_sk_e5 matches 1.. run scoreboard players add @s sr_tmp 4",
        "scoreboard players operation @s sr_tmp += @s sr_vit",
        "scoreboard players operation @s sr_tmp += @s sr_vit",
        "execute if score @s sr_tmp matches 57.. run scoreboard players set @s sr_tmp 56",
    ]
    for hp in range(20, 58, 2):
        recalc.append(f"execute if score @s sr_tmp matches {hp} run attribute @s minecraft:max_health base set {hp}")

    # Armor
    recalc += [
        "scoreboard players set @s sr_tmp 0",
        "execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4",
        "execute if score @s sr_sk_c2 matches 1.. run scoreboard players add @s sr_tmp 4",
        "execute if score @s sr_tmp matches 0 run attribute @s minecraft:armor base set 0",
        "execute if score @s sr_tmp matches 4 run attribute @s minecraft:armor base set 4",
        "execute if score @s sr_tmp matches 8 run attribute @s minecraft:armor base set 8",
    ]
    # Attack damage from STR (1.0 + STR*0.5, capped at 15)
    for st in range(0, 16):
        val = 1.0 + st * 0.5
        if st < 15:
            recalc.append(f"execute if score @s sr_str matches {st} run attribute @s minecraft:attack_damage base set {val}")
        else:
            recalc.append(f"execute if score @s sr_str matches 15.. run attribute @s minecraft:attack_damage base set {val}")
    # Movement speed from AGI (0.10 + AGI*0.006, capped at 12)
    for ag in range(0, 13):
        val = round(0.10 + ag * 0.006, 4)
        if ag < 12:
            recalc.append(f"execute if score @s sr_agi matches {ag} run attribute @s minecraft:movement_speed base set {val}")
        else:
            recalc.append(f"execute if score @s sr_agi matches 12.. run attribute @s minecraft:movement_speed base set {val}")
    recalc.append("execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max")
    w_text(FN / "rpg/recalc_stats.mcfunction", "\n".join(recalc))

    # Spend Attribute Point functions
    for stat_obj, label, color, fname in [
        ("sr_str", "Fuerza", "red", "rpg/add_str.mcfunction"),
        ("sr_int", "Inteligencia", "aqua", "rpg/add_int.mcfunction"),
        ("sr_vit", "Vitalidad", "green", "rpg/add_vit.mcfunction"),
        ("sr_agi", "Agilidad", "yellow", "rpg/add_agi.mcfunction"),
    ]:
        w_text(
            FN / fname,
            "\n".join(
                [
                    "execute unless score @s sr_stat_pts matches 1.. run " + tellraw("@s", {"text": "✖ No tienes Puntos de Atributo. ¡Sube de nivel!", "color": "red"}),
                    "execute unless score @s sr_stat_pts matches 1.. run return 0",
                    "scoreboard players remove @s sr_stat_pts 1",
                    f"scoreboard players add @s {stat_obj} 1",
                    f"function {NS}:rpg/recalc_stats",
                    "playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.8 1.4",
                    tellraw("@s", [{"text": f"📊 +1 {label} ", "color": color, "bold": True}, {"text": "(Atributos actualizados)", "color": "gray"}]),
                    f"function {NS}:ui/stats",
                ]
            ),
        )

    # Respec (refund all SP & Stat points!)
    respec = [
        "# Refund all spent Skill Points and Attribute Points",
        "scoreboard players set @s sr_tmp 0",
    ]
    for _, suf, *_ in SKILLS:
        respec.append(f"execute if score @s sr_{suf} matches 1.. run scoreboard players add @s sr_sp 1")
        respec.append(f"scoreboard players set @s sr_{suf} 0")
    respec += [
        "scoreboard players operation @s sr_stat_pts += @s sr_str",
        "scoreboard players operation @s sr_stat_pts += @s sr_int",
        "scoreboard players operation @s sr_stat_pts += @s sr_vit",
        "scoreboard players operation @s sr_stat_pts += @s sr_agi",
        "scoreboard players set @s sr_str 0",
        "scoreboard players set @s sr_int 0",
        "scoreboard players set @s sr_vit 0",
        "scoreboard players set @s sr_agi 0",
        f"function {NS}:rpg/recalc_stats",
        "particle minecraft:enchant ~ ~1 ~ 0.8 1.0 0.8 0.5 40 force",
        "playsound minecraft:block.beacon.deactivate player @s ~ ~ ~ 0.9 1.3",
        tellraw("@s", {"text": "♻ ¡Build reiniciada! Todos tus SP y Puntos de Atributo fueron devueltos.", "color": "aqua", "bold": True}),
    ]
    w_text(FN / "rpg/respec.mcfunction", "\n".join(respec))

    # Select Class 1..10 (with Smash Bros Ultimate Challenger Splash + 3 ready Quick Slots!)
    for cid, name, color, desc, sig_spell, emblem, weapon, tagline in CLASSES:
        extra_give = [f'execute if entity @s[tag=!sr_got_c{cid}] run give @s {NS}:beast_orb[minecraft:custom_name={to_snbt({"text":"🐺 Orbe de Bestias (Clic Der = Captura/Ataca)","color":"green","bold":True})}] 1'] if cid == 9 else []
        lines = [
            f"scoreboard players set @s sr_class {cid}",
            f"scoreboard players set @s sr_slot1 {sig_spell}",
            "scoreboard players set @s sr_slot2 4",
            "scoreboard players set @s sr_slot3 1",
            "scoreboard players set @s sr_active_slot 1",
            f"function {NS}:rpg/recalc_stats",
            "scoreboard players operation @s sr_mana = @s sr_mana_max",
            f"execute if entity @s[tag=!sr_got_c{cid}] run give @s {NS}:{emblem} 1",
            f"execute if entity @s[tag=!sr_got_c{cid}] run give @s {NS}:{weapon} 1",
        ] + extra_give + [
            f"tag @s add sr_got_c{cid}",
        ] + spawn_vfx_cmds("sr_vfx_lvlup", 18) + [
            "title @s times 5 40 12",
            f'title @s title {to_snbt({"text":f"⚔ {name.upper()}","color":color,"bold":True})}',
            f'title @s subtitle {to_snbt({"text":f"« {tagline} » — ¡CLIC DERECHO EN TU VARITA PARA LANZAR MAGIA!","color":"gold"})}',
            "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.15",
            tellraw("@s", [{"text": f"⚔ ¡LUCHADOR ELEGIDO: {name.upper()}! ", "color": color, "bold": True}, {"text": desc, "color": "white"}]),
        ]
        w_text(FN / f"classes/select_{cid}.mcfunction", "\n".join(lines))


def build_skills() -> None:
    for idx, suf, br, tier, name, desc, prereq, auto_spell in SKILLS:
        obj = f"sr_{suf}"
        lines = [
            f"execute if score @s {obj} matches 1.. run " + tellraw("@s", {"text": f"✔ Ya tienes desbloqueado {name}.", "color": "yellow"}),
            f"execute if score @s {obj} matches 1.. run return 0",
        ]
        if prereq:
            lines += [
                f"execute unless score @s sr_{prereq} matches 1.. run "
                + tellraw("@s", {"text": f"✖ Necesitas el nivel {tier - 1} de la rama {br} primero.", "color": "red"}),
                f"execute unless score @s sr_{prereq} matches 1.. run return 0",
            ]
        lines += [
            "execute unless score @s sr_sp matches 1.. run " + tellraw("@s", {"text": "✖ Sin Puntos de Habilidad (SP). ¡Sube de nivel!", "color": "red"}),
            "execute unless score @s sr_sp matches 1.. run return 0",
            "scoreboard players remove @s sr_sp 1",
            f"scoreboard players set @s {obj} 1",
            f"function {NS}:rpg/recalc_stats",
            "particle minecraft:enchant ~ ~1 ~ 0.7 0.9 0.7 0.5 35 force",
            "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3",
            tellraw("@s", [{"text": f"🌳 ¡Desbloqueado: {name}! ", "color": "green", "bold": True}, {"text": desc, "color": "white"}]),
        ]
        if auto_spell is not None:
            lines.append(f"execute if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 {auto_spell}")
            lines.append(f"execute if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 {auto_spell}")
            lines.append(f"execute if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 {auto_spell}")
        w_text(FN / f"skills/unlock_{idx}.mcfunction", "\n".join(lines))


def build_spells() -> None:
    spell_bodies: dict[str, list[str]] = {
        "dash": [
            "effect give @s minecraft:speed 4 3 true",
            "effect give @s minecraft:jump_boost 3 1 true",
            "scoreboard players set @s sr_trail_dash 12",
            "playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 0.9 1.2",
            tellraw("@s", {"text": "💨 ¡Impulso Arcano!", "color": "aqua"}),
        ],
        "sunflash": [
            "effect give @s minecraft:night_vision 60 0 true",
            "effect give @a[tag=sr_partner,distance=..30] minecraft:night_vision 60 0 true",
            f"effect give {ENEMY_SEL[:-1]},distance=..20] minecraft:glowing 15 0 true",
        ] + spawn_vfx_cmds("sr_vfx_sun", 16) + [
            "playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 1 1.2",
            tellraw("@s", {"text": "☀ ¡Destello Solar revela y bendice los alrededores!", "color": "yellow"}),
        ],
        "warcry": [
            "effect give @s minecraft:strength 14 1 true",
            "effect give @s minecraft:absorption 14 1 true",
            "effect give @a[tag=sr_partner,distance=..22] minecraft:strength 14 0 true",
            "effect give @a[tag=sr_partner,distance=..22] minecraft:absorption 14 1 true",
            f"effect give {ENEMY_SEL[:-1]},distance=..9] minecraft:weakness 7 0 true",
        ] + spawn_vfx_cmds("sr_vfx_warcry", 12) + [
            "playsound minecraft:entity.ravager.roar player @a[distance=..24] ~ ~ ~ 0.7 1.1",
            tellraw("@s", {"text": "⚔ ¡Grito de Guerra potencia al dúo!", "color": "red", "bold": True}),
        ],
        "fireball": [
            "execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_fireball\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 24",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
            "execute anchored eyes positioned ^ ^ ^1.2 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 1 0.9",
            tellraw("@s", {"text": "🔥 ¡Bola de Fuego lanzada!", "color": "gold", "bold": True}),
        ],
        "heal_light": [
            "effect give @s minecraft:instant_health 1 1 true",
            "effect give @s minecraft:regeneration 8 1 true",
            "effect clear @s minecraft:poison",
            "effect clear @s minecraft:wither",
            "effect give @a[tag=sr_partner,distance=..28] minecraft:instant_health 1 1 true",
            "effect give @a[tag=sr_partner,distance=..28] minecraft:regeneration 8 1 true",
            "effect clear @a[tag=sr_partner,distance=..28] minecraft:poison",
            "effect clear @a[tag=sr_partner,distance=..28] minecraft:wither",
        ] + spawn_vfx_cmds("sr_vfx_heal", 20) + [
            "execute at @a[tag=sr_partner,distance=0.1..28] run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_heal\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_life 20",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_step 0",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "playsound minecraft:block.beacon.power_select player @a[distance=..28] ~ ~ ~ 0.9 1.4",
            tellraw("@s", {"text": "💚 ¡Luz Curativa envuelve a la pareja!", "color": "green", "bold": True}),
        ],
        "arrow_rain": [
            "execute anchored eyes positioned ^ ^ ^7 run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_arrows\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 20",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 1 1.1",
            tellraw("@s", {"text": "🏹 ¡Lluvia de Flechas invocada del cielo!", "color": "green", "bold": True}),
        ],
        "shadow_step": [
            "effect give @s minecraft:invisibility 7 0 true",
            "effect give @s minecraft:speed 7 2 true",
            "effect give @s minecraft:strength 7 1 true",
            "scoreboard players set @s sr_trail_shadow 16",
            "particle minecraft:squid_ink ~ ~1 ~ 0.5 0.8 0.5 0.08 30 force",
            "playsound minecraft:entity.enderman.teleport player @a[distance=..20] ~ ~ ~ 0.9 1.4",
            tellraw("@s", {"text": "🗡 ¡Paso Sombrío activado!", "color": "dark_purple", "bold": True}),
        ],
        "holy_aegis": [
            "effect give @s minecraft:resistance 12 1 true",
            "effect give @s minecraft:absorption 18 2 true",
            "effect give @a[tag=sr_partner,distance=..28] minecraft:resistance 12 1 true",
            "effect give @a[tag=sr_partner,distance=..28] minecraft:absorption 18 2 true",
            f"execute as {ENEMY_SEL[:-1]},distance=..5.5] run damage @s 5 minecraft:magic",
        ] + spawn_vfx_cmds("sr_vfx_aegis", 24) + [
            "playsound minecraft:item.shield.block player @a[distance=..28] ~ ~ ~ 1 0.8",
            tellraw("@s", {"text": "🛡 ¡Égida Sagrada protege a ambos!", "color": "gold", "bold": True}),
        ],
        "soul_harvest": [
            f"execute as {ENEMY_SEL[:-1]},distance=..7.5] run damage @s 7 minecraft:wither",
            f"effect give {ENEMY_SEL[:-1]},distance=..7.5] minecraft:wither 6 1 true",
            "effect give @s minecraft:regeneration 6 1 true",
        ] + spawn_vfx_cmds("sr_vfx_soul", 18) + [
            "playsound minecraft:particle.soul_escape player @a[distance=..24] ~ ~ ~ 1 0.7",
            tellraw("@s", {"text": "💀 ¡Cosecha de Almas absorbe la esencia enemiga!", "color": "dark_aqua", "bold": True}),
        ],
        "star_melody": [
            "effect give @s minecraft:speed 16 1 true",
            "effect give @s minecraft:haste 16 1 true",
            "effect give @s minecraft:regeneration 10 0 true",
            "effect give @a[tag=sr_partner,distance=..35] minecraft:speed 16 1 true",
            "effect give @a[tag=sr_partner,distance=..35] minecraft:haste 16 1 true",
            "effect give @a[tag=sr_partner,distance=..35] minecraft:regeneration 10 0 true",
            "scoreboard players add @a[tag=sr_partner,distance=..35] sr_mana 25",
        ] + spawn_vfx_cmds("sr_vfx_bard", 20) + [
            tellraw("@s", {"text": "🎵 ¡Melodía Estelar armoniza al dúo!", "color": "light_purple", "bold": True}),
        ],
        "ice_lance": [
            "execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_icelance\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 22",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
            "execute anchored eyes positioned ^ ^ ^1.2 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "playsound minecraft:entity.snowball.throw player @a[distance=..20] ~ ~ ~ 1 0.6",
            tellraw("@s", {"text": "❄ ¡Lanza de Hielo disparada!", "color": "aqua", "bold": True}),
        ],
        "magma_fissure": [
            "execute positioned ^ ^ ^1.0 run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_fissure\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 20",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
            "execute positioned ^ ^ ^1.0 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ 0",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "playsound minecraft:entity.ravager.attack player @a[distance=..24] ~ ~ ~ 0.9 0.6",
            tellraw("@s", {"text": "🌋 ¡Fisura de Magma parte la tierra!", "color": "gold", "bold": True}),
        ],
        "storm": spawn_vfx_cmds("sr_vfx_storm", 25) + [
            "playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..32] ~ ~ ~ 0.7 1.0",
            tellraw("@s", {"text": "⚡ ¡Tormenta de Rayos desatada desde las nubes!", "color": "yellow", "bold": True}),
        ],
        "frost_nova": spawn_vfx_cmds("sr_vfx_frost", 18) + [
            # Optional 3D packed-ice crystal accents around caster (auto-removed at 18 ticks)
            "summon minecraft:block_display ~2 ~0.1 ~0 {Tags:[\"sr_vfx_disp\",\"sr_disp_new\"],block_state:{Name:\"minecraft:packed_ice\"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}",
            "summon minecraft:block_display ~-2 ~0.1 ~0 {Tags:[\"sr_vfx_disp\",\"sr_disp_new\"],block_state:{Name:\"minecraft:packed_ice\"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}",
            "summon minecraft:block_display ~0 ~0.1 ~2 {Tags:[\"sr_vfx_disp\",\"sr_disp_new\"],block_state:{Name:\"minecraft:packed_ice\"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}",
            "summon minecraft:block_display ~0 ~0.1 ~-2 {Tags:[\"sr_vfx_disp\",\"sr_disp_new\"],block_state:{Name:\"minecraft:packed_ice\"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}",
            "scoreboard players set @e[tag=sr_disp_new] sr_vfx_life 18",
            "tag @e[tag=sr_disp_new] remove sr_disp_new",
            "playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.9 1.5",
            tellraw("@s", {"text": "❄ ¡Nova de Hielo expande ondas glaciales!", "color": "aqua", "bold": True}),
        ],
        "meteor_leap": [
            "effect give @s minecraft:levitation 1 14 true",
            "effect give @s minecraft:slow_falling 5 0 true",
            "effect give @s minecraft:resistance 6 2 true",
            "scoreboard players set @s sr_meteor_air 50",
            "particle minecraft:flame ~ ~0.2 ~ 0.8 0.3 0.8 0.15 35 force",
            "playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 1 0.7",
            tellraw("@s", {"text": "☄ ¡Despegue Meteórico! Aterriza para detonar la onda sísmica.", "color": "gold", "bold": True}),
        ],
        "chain_lightning": [
            f"tag {HOSTILE_SAFE_SEL[:-1]},distance=..14,limit=4,sort=nearest] add sr_cl_target",
            "execute at @e[tag=sr_cl_target] run particle minecraft:electric_spark ~ ~1.2 ~ 0.6 0.8 0.6 0.25 30 force",
            "execute at @e[tag=sr_cl_target] run summon minecraft:lightning_bolt ~ ~ ~",
            "execute as @e[tag=sr_cl_target] run damage @s 8 minecraft:magic",
            "tag @e[tag=sr_cl_target] remove sr_cl_target",
            "particle minecraft:electric_spark ~ ~1.2 ~ 1.5 0.6 1.5 0.2 35 force",
            "playsound minecraft:entity.lightning_bolt.impact player @a[distance=..28] ~ ~ ~ 0.9 1.4",
            tellraw("@s", {"text": "⚡ ¡Rayo Encadenado salta entre los enemigos!", "color": "yellow", "bold": True}),
        ],
        "gravity_orb": [
            "execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_gravity\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 40",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
            "execute anchored eyes positioned ^ ^ ^1.2 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "title @a[distance=..28] times 4 28 10",
            f'title @a[distance=..28] title {to_snbt({"text":"💜 FINAL SMASH: AGUJERO NEGRO","color":"dark_purple","bold":True})}',
            f'title @a[distance=..28] subtitle {to_snbt({"text":"¡SINGULARIDAD GRAVITACIONAL!","color":"light_purple"})}',
            "playsound minecraft:entity.enderman.stare player @a[distance=..24] ~ ~ ~ 0.6 1.5",
            tellraw("@s", {"text": "💜 ¡Orbe Gravitacional abre un Agujero Negro!", "color": "dark_purple", "bold": True}),
        ],
        "grove_sanctuary": spawn_vfx_cmds("sr_vfx_grove", 40) + [
            "playsound minecraft:block.azalea_leaves.place player @a[distance=..24] ~ ~ ~ 1 0.9",
            "playsound minecraft:block.amethyst_block.chime player @a[distance=..24] ~ ~ ~ 0.9 1.1",
            tellraw("@s", {"text": "🌿 ¡Santuario del Bosque florece alrededor!", "color": "green", "bold": True}),
        ],
        "chrono_bubble": spawn_vfx_cmds("sr_vfx_chrono", 35) + [
            "title @a[distance=..28] times 4 28 10",
            f'title @a[distance=..28] title {to_snbt({"text":"⏳ FINAL SMASH: CRONO-ESFERA","color":"aqua","bold":True})}',
            f'title @a[distance=..28] subtitle {to_snbt({"text":"¡EL TIEMPO SE DETIENE PARA TUS ENEMIGOS!","color":"yellow"})}',
            "playsound minecraft:block.beacon.activate player @a[distance=..24] ~ ~ ~ 0.9 1.5",
            tellraw("@s", {"text": "⏳ ¡Burbuja Temporal congela el tiempo a tus enemigos!", "color": "aqua", "bold": True}),
        ],
        "blade_vortex": [
            "scoreboard players set @s sr_trail_vortex 16",
            "effect give @s minecraft:speed 3 1 true",
            "playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1 1.0",
            tellraw("@s", {"text": "🌪 ¡Torbellino de Espada corta en 360°!", "color": "red", "bold": True}),
        ],
        "summon_spirits": [
            "summon minecraft:wolf ~1.5 ~ ~ {Tags:[\"sr_ally\"],CustomName:\"Lobo Espectral\",CustomNameVisible:1b}",
            "summon minecraft:wolf ~-1.5 ~ ~ {Tags:[\"sr_ally\"],CustomName:\"Lobo Espectral\",CustomNameVisible:1b}",
            "effect give @e[tag=sr_ally,distance=..5] minecraft:strength 45 1 true",
            "effect give @e[tag=sr_ally,distance=..5] minecraft:resistance 45 1 true",
            "effect give @e[tag=sr_ally,distance=..5] minecraft:glowing 45 0 true",
            "particle minecraft:soul ~ ~1 ~ 1.5 0.8 1.5 0.08 40 force",
            "playsound minecraft:particle.soul_escape player @a[distance=..24] ~ ~ ~ 1 0.9",
            tellraw("@s", {"text": "👻 ¡Dos Guardianes Espectrales responden a tu llamado!", "color": "dark_aqua", "bold": True}),
        ],
        "starfall": [
            "execute anchored eyes positioned ^ ^ ^7 run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_starfall\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 35",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "title @a[distance=..32] times 4 28 10",
            f'title @a[distance=..32] title {to_snbt({"text":"🌟 FINAL SMASH: LLUVIA ESTELAR","color":"yellow","bold":True})}',
            f'title @a[distance=..32] subtitle {to_snbt({"text":"¡LAS ESTRELLAS CAEN DEL FIRMAMENTO!","color":"aqua"})}',
            "playsound minecraft:ui.toast.challenge_complete player @a[distance=..32] ~ ~ ~ 0.8 1.5",
            tellraw("@s", {"text": "🌟 ¡LLUVIA ESTELAR desciende del firmamento!", "color": "yellow", "bold": True}),
        ],
        "soul_tether": [
            "effect give @s minecraft:instant_health 1 1 true",
            "effect give @s minecraft:regeneration 12 1 true",
            "effect give @s minecraft:speed 12 0 true",
            "effect give @a[tag=sr_partner] minecraft:instant_health 1 1 true",
            "effect give @a[tag=sr_partner] minecraft:regeneration 12 1 true",
            "effect give @a[tag=sr_partner] minecraft:strength 12 0 true",
            "effect give @a[tag=sr_partner] minecraft:speed 12 0 true",
            "scoreboard players add @a[tag=sr_partner] sr_mana 30",
            f"function {NS}:duo/add_bond_10",
        ] + spawn_vfx_cmds("sr_vfx_portal", 16) + [
            "playsound minecraft:block.amethyst_block.chime player @a[tag=sr_partner] ~ ~ ~ 1 1.4",
            tellraw("@a[tag=sr_partner]", {"text": "💖 ¡Latido Compartido cura, buffea y comparte +30 Maná entre ambos!", "color": "light_purple", "bold": True}),
        ],
        "dual_phoenix": [
            "effect give @s minecraft:instant_health 1 3 true",
            "effect give @s minecraft:absorption 25 3 true",
            "effect give @s minecraft:fire_resistance 40 0 true",
            "effect give @s minecraft:strength 18 1 true",
            "effect give @a[tag=sr_partner] minecraft:instant_health 1 3 true",
            "effect give @a[tag=sr_partner] minecraft:absorption 25 3 true",
            "effect give @a[tag=sr_partner] minecraft:fire_resistance 40 0 true",
            "effect give @a[tag=sr_partner] minecraft:strength 18 1 true",
            "scoreboard players set @a[tag=sr_partner] sr_downed 0",
            f"function {NS}:duo/add_bond_10",
        ] + spawn_vfx_cmds("sr_vfx_phoenix", 30, "~ ~ ~", rotate_from_caster=True) + [
            "execute at @a[tag=sr_partner,distance=0.1..100] rotated as @a[tag=sr_partner,distance=0.1..100,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:[\"sr_vfx\",\"sr_vfx_new\",\"sr_vfx_phoenix\"]}",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_life 30",
            "scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_step 0",
            "tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new",
            "title @a times 5 35 12",
            f'title @a title {to_snbt({"text":"🔥 FINAL SMASH: FÉNIX DUAL 🔥","color":"gold","bold":True})}',
            f'title @a subtitle {to_snbt({"text":"¡RENACIMIENTO Y FUEGO SAGRADO DE LA PAREJA!","color":"light_purple"})}',
            "playsound minecraft:entity.ender_dragon.growl player @a ~ ~ ~ 0.6 1.3",
            tellraw("@a", {"text": "🔥♥ ¡FÉNIX DUAL! Alas de fuego sagrado envuelven a ambos.", "color": "gold", "bold": True}),
        ],
    }

    for sid, fn_name, display, _, cost, cd_ticks, req_desc, req_cond in SPELLS:
        lines = [f"# Cast spell {sid}: {display} (Relic/Starter-friendly: no hard frustrating blocks!)"]
        lines += [
            "execute if score @s sr_cd_spell matches 1.. run " + tellraw("@s", {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}),
            "execute if score @s sr_cd_spell matches 1.. run return 0",
            f"scoreboard players set @s sr_cost {cost}",
            # Discount mana if matching class/tree or sk_m3!
            f"execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost {max(5, int(cost * 0.75))}",
            "execute if score @s sr_mana < @s sr_cost run " + tellraw("@s", {"text": "💧 Maná insuficiente.", "color": "aqua"}),
            "execute if score @s sr_mana < @s sr_cost run return 0",
            "scoreboard players operation @s sr_mana -= @s sr_cost",
            f"scoreboard players set @s sr_cd_spell {cd_ticks}",
            f"execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell {max(20, int(cd_ticks * 0.8))}",
            f"execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell {max(15, int(cd_ticks * 0.65))}",
            "scoreboard players add @s sr_xp 10",
            "execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1",
            # Arcane Overload bonus burst when sk_m5 unlocked
            f"execute if score @s sr_sk_m5 matches 1.. as {ENEMY_SEL[:-1]},distance=..6] run damage @s 3 minecraft:magic",
        ] + spell_bodies[fn_name]
        w_text(FN / f"spells/cast_{sid}.mcfunction", "\n".join(lines))

    # Dispatch active quick-slot (slot1 / slot2 / slot3)
    disp = [
        "execute if score @s sr_active_slot matches 1 run scoreboard players operation @s sr_tmp = @s sr_slot1",
        "execute if score @s sr_active_slot matches 2 run scoreboard players operation @s sr_tmp = @s sr_slot2",
        "execute if score @s sr_active_slot matches 3 run scoreboard players operation @s sr_tmp = @s sr_slot3",
    ]
    for sid, *_ in SPELLS:
        disp.append(f"execute if score @s sr_tmp matches {sid} run function {NS}:spells/cast_{sid}")
    w_text(FN / "spells/cast_equipped.mcfunction", "\n".join(disp))

    # Cycle Quick Slot 1 -> 2 -> 3 -> 1
    w_text(
        FN / "spells/cycle_slot.mcfunction",
        "\n".join(
            [
                "scoreboard players add @s sr_active_slot 1",
                "execute if score @s sr_active_slot matches 4.. run scoreboard players set @s sr_active_slot 1",
                "playsound minecraft:ui.button.click player @s ~ ~ ~ 0.6 1.3",
                tellraw("@s", [{"text": "🪄 Ranura rápida de Varita cambiada a #", "color": "gold"}, {"score": {"name": "@s", "objective": "sr_active_slot"}, "color": "yellow", "bold": True}]),
            ]
        ),
    )


def build_duo_systems() -> None:
    # Couple Bond XP / Level up (1..10)
    w_text(
        FN / "duo/campfire_heal.mcfunction",
        "\n".join(
            [
                "scoreboard players add @s sr_mana 10",
                "effect give @s minecraft:regeneration 3 1 true",
                "particle minecraft:flame ~ ~0.6 ~ 0.5 0.3 0.5 0.02 4 force",
                "particle minecraft:heart ~ ~1.6 ~ 0.4 0.3 0.4 0.04 3 force",
            ]
        ),
    )
    w_text(
        FN / "duo/add_bond_10.mcfunction",
        "\n".join(
            [
                "execute if score #couple sr_bond_lvl matches 10.. run return 0",
                "scoreboard players add #couple sr_bond_xp 10",
                "execute if score #couple sr_bond_xp matches 100.. run scoreboard players remove #couple sr_bond_xp 100",
                "execute if score #couple sr_bond_xp matches ..9 if score #couple sr_bond_lvl matches ..9 run function soulbound_rpg:duo/bond_lvlup",
            ]
        ),
    )
    # Fix bond check cleanly without race condition:
    w_text(
        FN / "duo/add_bond_10.mcfunction",
        "\n".join(
            [
                "execute if score #couple sr_bond_lvl matches 10.. run return 0",
                "scoreboard players add #couple sr_bond_xp 10",
                f"execute if score #couple sr_bond_xp matches 100.. run function {NS}:duo/bond_lvlup",
            ]
        ),
    )
    w_text(
        FN / "duo/bond_lvlup.mcfunction",
        "\n".join(
            [
                "scoreboard players remove #couple sr_bond_xp 100",
                "scoreboard players add #couple sr_bond_lvl 1",
                "scoreboard players add @a[tag=sr_partner] sr_xp 60",
                "execute at @a[tag=sr_partner] run particle minecraft:heart ~ ~1.6 ~ 1.0 0.8 1.0 0.1 25 force",
                "playsound minecraft:ui.toast.challenge_complete player @a[tag=sr_partner] ~ ~ ~ 1 1.3",
                tellraw(
                    "@a[tag=sr_partner]",
                    [
                        {"text": "💖 ¡NIVEL DE VÍNCULO SUBIÓ A ", "color": "light_purple", "bold": True},
                        {"score": {"name": "#couple", "objective": "sr_bond_lvl"}, "color": "yellow", "bold": True},
                        {"text": "! (+60 XP RPG para ambos)", "color": "light_purple", "bold": True},
                    ],
                ),
            ]
        ),
    )

    # Link
    w_text(
        FN / "duo/link.mcfunction",
        "\n".join(
            [
                "tag @s add sr_partner",
                "tag @a[distance=..64,limit=1,sort=nearest,tag=!sr_partner] add sr_partner",
            ]
            + spawn_vfx_cmds("sr_vfx_portal", 16)
            + [
                "playsound minecraft:entity.player.levelup player @a[tag=sr_partner] ~ ~ ~ 0.9 1.3",
                tellraw("@a[tag=sr_partner]", {"text": "♥ ¡Vínculo Soulbound activado!", "color": "light_purple", "bold": True}),
            ]
        ),
    )

    # Ring TP with heart-spiral portal at departure AND arrival!
    w_text(
        FN / "duo/ring_tp.mcfunction",
        "\n".join(
            [
                "tag @s add sr_partner",
                "execute if score @s sr_cd_ring matches 1.. run " + tellraw("@s", {"text": "⏳ El Anillo se está recargando...", "color": "light_purple"}),
                "execute if score @s sr_cd_ring matches 1.. run return 0",
                "tag @s add sr_tp_self",
                "execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run " + tellraw("@s", {"text": "♥ Tu pareja no está vinculada/conectada.", "color": "red"}),
                "execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run tag @s remove sr_tp_self",
                "execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run return 0",
            ]
            + spawn_vfx_cmds("sr_vfx_portal", 16)
            + [
                "tp @s @a[tag=sr_partner,tag=!sr_tp_self,limit=1]",
                "tag @s remove sr_tp_self",
            ]
            + spawn_vfx_cmds("sr_vfx_portal", 16)
            + [
                "playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 1 1.2",
                "scoreboard players set @s sr_cd_ring 600",
                "execute if score @s sr_sk_d2 matches 1.. run scoreboard players set @s sr_cd_ring 300",
                "execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1",
                f"function {NS}:duo/add_bond_10",
                tellraw("@a[tag=sr_partner]", {"text": "💍♥ ¡Portal de Vínculo completado!", "color": "light_purple"}),
            ]
        ),
    )

    # Shared Pouch
    w_text(
        FN / "duo/pouch_use.mcfunction",
        "\n".join(
            [
                "execute if score @s sr_cd_pouch matches 1.. run return 0",
                "scoreboard players set @s sr_cd_pouch 20",
                "tag @s remove sr_pouch_done",
                f"execute if items entity @s weapon.offhand * unless data storage {NS}:duo pouch.id run function {NS}:duo/pouch_deposit",
                f"execute if entity @s[tag=!sr_pouch_done] unless items entity @s weapon.offhand * if data storage {NS}:duo pouch.id run function {NS}:duo/pouch_withdraw",
                f"execute if entity @s[tag=!sr_pouch_done] if items entity @s weapon.offhand * if data storage {NS}:duo pouch.id run "
                + tellraw("@s", {"text": "🎒 La Bolsa ya guarda un objeto. Vacía tu mano izquierda para retirarlo.", "color": "yellow"}),
                f"execute if entity @s[tag=!sr_pouch_done] unless items entity @s weapon.offhand * unless data storage {NS}:duo pouch.id run "
                + tellraw("@s", {"text": "🎒 Bolsa vacía. Pon un ítem en tu mano izquierda (tecla F) + Shift con la Bolsa.", "color": "gray"}),
                "tag @s remove sr_pouch_done",
            ]
        ),
    )
    w_text(
        FN / "duo/pouch_deposit.mcfunction",
        "\n".join(
            [
                f"data modify storage {NS}:duo pouch set from entity @s Inventory[{{Slot:-106b}}]",
                "item replace entity @s weapon.offhand with minecraft:air",
                "playsound minecraft:item.bundle.insert player @s ~ ~ ~ 1 1.1",
                "particle minecraft:happy_villager ~ ~1 ~ 0.4 0.4 0.4 0.05 12 force",
                "tag @s add sr_pouch_done",
                tellraw("@a[tag=sr_partner]", {"text": "🎒♥ Objeto guardado en la Bolsa Compartida.", "color": "gold"}),
            ]
        ),
    )
    w_text(
        FN / "duo/pouch_withdraw.mcfunction",
        "\n".join(
            [
                "summon minecraft:item ~ ~0.6 ~ {PickupDelay:0s,Item:{id:\"minecraft:stone\",count:1},Tags:[\"sr_pouch_drop\"]}",
                f"data modify entity @e[type=minecraft:item,tag=sr_pouch_drop,limit=1,sort=nearest] Item set from storage {NS}:duo pouch",
                "tag @e[type=minecraft:item,tag=sr_pouch_drop] remove sr_pouch_drop",
                f"data remove storage {NS}:duo pouch",
                "playsound minecraft:item.bundle.remove_one player @s ~ ~ ~ 1 1.1",
                "particle minecraft:heart ~ ~1 ~ 0.4 0.4 0.4 0.05 10 force",
                "tag @s add sr_pouch_done",
                tellraw("@s", {"text": "🎒 ¡Objeto retirado de la Bolsa Compartida!", "color": "green"}),
            ]
        ),
    )

    # Love Letters
    w_text(
        FN / "duo/love_letter.mcfunction",
        "\n".join(
            [
                "scoreboard players add #global sr_letter_idx 1",
                "execute if score #global sr_letter_idx matches 7.. run scoreboard players set #global sr_letter_idx 1",
                "particle minecraft:heart ~ ~1.5 ~ 0.8 0.8 0.8 0.1 20 force",
                "playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 1 1.3",
                "execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1",
                f"function {NS}:duo/add_bond_10",
                "execute if score #global sr_letter_idx matches 1 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Contigo hasta el End y de regreso ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 2 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Eres mi diamante favorito en todo este mundo ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 3 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«¿Construimos nuestra casita y tomamos cafecito? ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 4 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Siempre te voy a revivir si cae un Creeper ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 5 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Mejor dúo RPG de la historia ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 6 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Te quiero más que a una pila entera de Netherite ♥»", "color": "white"}]),
            ]
        ),
    )

    # Quests (with visible live title on Top Bossbar + Right-Side Sidebar!)
    w_text(
        FN / "duo/quest_next.mcfunction",
        "\n".join(
            [
                "scoreboard players add #quest sr_quest_id 1",
                "execute if score #quest sr_quest_id matches 7.. run scoreboard players set #quest sr_quest_id 1",
                "scoreboard players set #quest sr_quest_prog 0",
                "execute if score #quest sr_quest_id matches 1 run scoreboard players set #quest sr_quest_goal 10",
                "execute if score #quest sr_quest_id matches 2 run scoreboard players set #quest sr_quest_goal 30",
                "execute if score #quest sr_quest_id matches 3 run scoreboard players set #quest sr_quest_goal 400",
                "execute if score #quest sr_quest_id matches 4 run scoreboard players set #quest sr_quest_goal 6",
                "execute if score #quest sr_quest_id matches 5 run scoreboard players set #quest sr_quest_goal 2",
                "execute if score #quest sr_quest_id matches 6 run scoreboard players set #quest sr_quest_goal 2",
                f'execute if score #quest sr_quest_id matches 1 run bossbar set {NS}:couple name {to_snbt({"text":"📜 MISIÓN: Derrotar 10 Mobs (+140 XP)","color":"gold","bold":True})}',
                f'execute if score #quest sr_quest_id matches 2 run bossbar set {NS}:couple name {to_snbt({"text":"📜 MISIÓN: Minar 30 Bloques (+140 XP)","color":"gold","bold":True})}',
                f'execute if score #quest sr_quest_id matches 3 run bossbar set {NS}:couple name {to_snbt({"text":"📜 MISIÓN: Explorar 400 Bloques (+140 XP)","color":"gold","bold":True})}',
                f'execute if score #quest sr_quest_id matches 4 run bossbar set {NS}:couple name {to_snbt({"text":"📜 MISIÓN: Lanzar 6 Hechizos (+140 XP)","color":"gold","bold":True})}',
                f'execute if score #quest sr_quest_id matches 5 run bossbar set {NS}:couple name {to_snbt({"text":"📜 MISIÓN: Usar Anillo o Cartas x2 (+140 XP)","color":"light_purple","bold":True})}',
                f'execute if score #quest sr_quest_id matches 6 run bossbar set {NS}:couple name {to_snbt({"text":"📜 MISIÓN: Comer 2 Comidas Cozy (+140 XP)","color":"light_purple","bold":True})}',
                tellraw("@a", [{"text": "📜 ¡Nueva Misión visible arriba en pantalla! ", "color": "gold", "bold": True}, tr_btn("[Ver Detalles]", "yellow", 6, "Abrir Reto Diario")]),
            ]
        ),
    )
    w_text(
        FN / "duo/quest_complete.mcfunction",
        "\n".join(
            [
                "scoreboard players add @a sr_xp 140",
                f"give @a {NS}:mana_crystal 4",
                "scoreboard players add #couple sr_bond_xp 15",
                f"function {NS}:duo/add_bond_10",
                "playsound minecraft:ui.toast.challenge_complete player @a ~ ~ ~ 1 1.1",
                "execute at @a run particle minecraft:happy_villager ~ ~1.5 ~ 0.8 0.8 0.8 0.2 30 force",
                tellraw("@a", {"text": "🎉♥ ¡RETO DE PAREJA COMPLETADO! +140 XP, +4 Cristales y +25 Afinidad.", "color": "gold", "bold": True}),
                f"function {NS}:duo/quest_next",
            ]
        ),
    )

    # Downed & Revive
    w_text(
        FN / "duo/enter_downed.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_downed 400",
                "scoreboard players set @s sr_cd_revive 1200",
                "effect give @s minecraft:resistance 20 4 true",
                "effect give @s minecraft:slowness 20 5 true",
                "effect give @s minecraft:glowing 20 0 true",
                "effect give @s minecraft:absorption 20 1 true",
                "playsound minecraft:entity.iron_golem.damage player @a ~ ~ ~ 0.9 0.7",
                "particle minecraft:damage_indicator ~ ~1 ~ 0.6 0.6 0.6 0.1 24 force",
                tellraw("@a", [{"text": "🆘 ¡ALERTA DE RESCATE! ", "color": "red", "bold": True}, {"selector": "@s", "color": "yellow"}, {"text": " está derribado (20s). ¡Acércate a ≤3.5 bloques para revivirlo!", "color": "white"}]),
            ]
        ),
    )
    w_text(
        FN / "duo/revive_now.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_downed 0",
                "effect clear @s minecraft:slowness",
                "effect clear @s minecraft:glowing",
                "effect give @s minecraft:instant_health 1 2 true",
                "effect give @s minecraft:regeneration 8 1 true",
                "effect give @s minecraft:absorption 15 1 true",
                "execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:instant_health 1 4 true",
                "execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:absorption 20 2 true",
            ]
            + spawn_vfx_cmds("sr_vfx_portal", 16)
            + [
                "playsound minecraft:item.totem.use player @a[distance=..20] ~ ~ ~ 0.7 1.2",
                "scoreboard players add @a[tag=sr_partner,distance=0.1..4] sr_xp 45",
                f"function {NS}:duo/add_bond_10",
                tellraw("@a", [{"text": "♥ ¡RESCATE COMPLETADO! ", "color": "light_purple", "bold": True}, {"selector": "@s", "color": "green"}, {"text": " fue revivido por su pareja (+45 XP).", "color": "white"}]),
            ]
        ),
    )


def build_items_and_food() -> None:
    w_text(
        FN / "items/check_food.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_tmp 0",
                f"execute if predicate {NS}:hold_cozy_coffee run scoreboard players set @s sr_tmp 1",
                f"execute if predicate {NS}:hold_strawberry_cake run scoreboard players set @s sr_tmp 2",
                f"execute if predicate {NS}:hold_spicy_ramen run scoreboard players set @s sr_tmp 3",
                f"execute if predicate {NS}:hold_hot_chocolate run scoreboard players set @s sr_tmp 4",
                f"execute if predicate {NS}:hold_mana_potion run scoreboard players set @s sr_tmp 5",
                "execute store result score @s sr_slot run data get entity @s SelectedItemSlot",
                "execute store result score @s sr_food_cnt run data get entity @s SelectedItem.count",
                "execute if score @s sr_tmp matches 0 run scoreboard players set @s sr_food_cnt 0",
                f"execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={{Age:0s}}] if score @s sr_tmp = @s sr_food_kind if score @s sr_food_cnt < @s sr_food_prev run function {NS}:items/apply_food",
                f"execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={{Age:0s}}] if score @s sr_tmp matches 0 if score @s sr_food_prev matches 1 unless items entity @s weapon.mainhand * run function {NS}:items/apply_food",
                f"execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={{Age:0s}}] if score @s sr_tmp matches 0 if score @s sr_food_prev matches 1 if items entity @s weapon.mainhand minecraft:glass_bottle run function {NS}:items/apply_food",
                "scoreboard players operation @s sr_slot_prev = @s sr_slot",
                "scoreboard players operation @s sr_food_kind = @s sr_tmp",
                "scoreboard players operation @s sr_food_prev = @s sr_food_cnt",
            ]
        ),
    )
    w_text(
        FN / "items/apply_food.mcfunction",
        "\n".join(
            [
                "execute if score #quest sr_quest_id matches 6 run scoreboard players add #quest sr_quest_prog 1",
                "scoreboard players add @s sr_xp 14",
                "execute if score @s sr_food_kind matches 1 run effect give @s minecraft:haste 90 1 true",
                "execute if score @s sr_food_kind matches 1 run effect give @s minecraft:speed 90 0 true",
                "execute if score @s sr_food_kind matches 1 run scoreboard players add @s sr_mana 35",
                "execute if score @s sr_food_kind matches 1 run " + tellraw("@s", {"text": "☕ ¡Café Especial! Prisa II, Velocidad y +35 Maná.", "color": "gold"}),
                "execute if score @s sr_food_kind matches 2 run effect give @s minecraft:regeneration 25 1 true",
                "execute if score @s sr_food_kind matches 2 run effect give @s minecraft:absorption 90 1 true",
                "execute if score @s sr_food_kind matches 2 run particle minecraft:heart ~ ~1.5 ~ 0.5 0.5 0.5 0.1 12 force",
                "execute if score @s sr_food_kind matches 2 run " + tellraw("@s", {"text": "🍰 ¡Pastel de Fresa! Regeneración II y Absorción II.", "color": "light_purple"}),
                "execute if score @s sr_food_kind matches 3 run effect give @s minecraft:strength 90 0 true",
                "execute if score @s sr_food_kind matches 3 run effect give @s minecraft:resistance 90 0 true",
                "execute if score @s sr_food_kind matches 3 run " + tellraw("@s", {"text": "🍜 ¡Ramen Caliente! Fuerza y Resistencia 90s.", "color": "red"}),
                "execute if score @s sr_food_kind matches 4 run effect give @s minecraft:regeneration 30 0 true",
                "execute if score @s sr_food_kind matches 4 run effect give @s minecraft:fire_resistance 90 0 true",
                "execute if score @s sr_food_kind matches 4 run scoreboard players add @s sr_mana 45",
                "execute if score @s sr_food_kind matches 4 run " + tellraw("@s", {"text": "🍫 ¡Chocolate Caliente! Calidez, Regeneración y +45 Maná.", "color": "gold"}),
                "execute if score @s sr_food_kind matches 5 run scoreboard players add @s sr_mana 75",
                "execute if score @s sr_food_kind matches 5 run particle minecraft:enchant ~ ~1 ~ 0.5 0.6 0.5 0.4 25 force",
                "execute if score @s sr_food_kind matches 5 run " + tellraw("@s", {"text": "🧪 ¡Poción de Maná! +75 Maná restaurado.", "color": "aqua"}),
                "execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max",
            ]
        ),
    )

    w_text(
        FN / "items/on_sneak_tap.mcfunction",
        "\n".join(
            [
                f"execute if predicate {NS}:hold_rpg_grimoire run function {NS}:ui/hub",
                f"execute if predicate {NS}:hold_soul_ring run function {NS}:duo/ring_tp",
                f"execute if predicate {NS}:hold_duo_pouch run function {NS}:duo/pouch_use",
                f"execute if predicate {NS}:hold_love_letter run function {NS}:duo/love_letter",
                f"execute if predicate {NS}:hold_arcane_wand run function {NS}:spells/cast_equipped",
                f"execute if predicate {NS}:hold_frost_staff run function {NS}:spells/cast_14",
                f"execute if predicate {NS}:hold_phoenix_feather run function {NS}:spells/cast_24",
                f"execute if predicate {NS}:hold_healing_charm run function {NS}:spells/cast_5",
                f"execute if predicate {NS}:hold_shadow_dagger run function {NS}:spells/cast_7",
                f"execute if predicate {NS}:hold_chrono_hourglass run function {NS}:spells/cast_19",
                f"execute if predicate {NS}:hold_druid_staff run function {NS}:spells/cast_18",
                f"execute if predicate {NS}:hold_beast_orb run function {NS}:druid/beast_orb_use",
                f"execute if predicate {NS}:hold_gravity_orb run function {NS}:spells/cast_17",
                f"execute if predicate {NS}:hold_storm_tome run function {NS}:spells/cast_16",
                f"execute if predicate {NS}:hold_respec_scroll run function {NS}:rpg/respec",
                f"execute if predicate {NS}:hold_respec_scroll run clear @s {NS}:respec_scroll 1",
                f"execute if block ~ ~-1 ~ {NS}:altar_rpg run function {NS}:ui/classes",
                f"execute if predicate {NS}:hold_moon_bow run tag {ENEMY_SEL[:-1]},distance=..20,limit=3,sort=nearest] add sr_moon_mark",
                f"execute if predicate {NS}:hold_moon_bow run effect give @e[tag=sr_moon_mark,distance=..20] minecraft:glowing 10 0 true",
            ]
        ),
    )


def build_rpg_loop_and_hud() -> None:
    w_text(
        FN / "rpg/check_levelup.mcfunction",
        "\n".join(
            [
                "execute unless score @s sr_xp >= @s sr_xp_next run return 0",
                "scoreboard players operation @s sr_xp -= @s sr_xp_next",
                "scoreboard players add @s sr_level 1",
                "scoreboard players add @s sr_sp 1",
                "scoreboard players add @s sr_stat_pts 2",
                "scoreboard players add @s sr_xp_next 55",
                "scoreboard players operation @s sr_mana = @s sr_mana_max",
                "effect give @s minecraft:instant_health 1 1 true",
            ]
            + spawn_vfx_cmds("sr_vfx_lvlup", 18)
            + [
                tellraw(
                    "@s",
                    [
                        {"text": "✦ ¡NIVEL ", "color": "gold", "bold": True},
                        {"score": {"name": "@s", "objective": "sr_level"}, "color": "yellow", "bold": True},
                        {"text": "! (+1 SP, +2 Stats) ", "color": "gold", "bold": True},
                        tr_btn("[Árbol]", "green", 3, "Gastar SP"),
                        {"text": " "},
                        tr_btn("[Atributos]", "aqua", 10, "Gastar Puntos de Atributo"),
                    ],
                ),
            ]
        ),
    )

    w_text(
        FN / "hud/show.mcfunction",
        "\n".join(
            [
                "execute if score @s sr_hud_off matches 1.. run return 0",
                "execute if score @s sr_downed matches 1.. run title @s actionbar [{\"text\":\"🆘 DERRIBADO — Espera a que tu pareja te rescate ♥\",\"color\":\"red\",\"bold\":true}]",
                "execute if score @s sr_downed matches 1.. run return 0",
                "execute if score @s sr_near_duo matches 1 run title @s actionbar ["
                "{\"text\":\"⚔ Nv.\",\"color\":\"gold\",\"bold\":true},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_level\"},\"color\":\"yellow\",\"bold\":true},"
                "{\"text\":\" | XP \",\"color\":\"gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_xp\"},\"color\":\"green\"},"
                "{\"text\":\"/\",\"color\":\"dark_gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_xp_next\"},\"color\":\"green\"},"
                "{\"text\":\" | 💧\",\"color\":\"aqua\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_mana\"},\"color\":\"aqua\",\"bold\":true},"
                "{\"text\":\"/\",\"color\":\"dark_gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_mana_max\"},\"color\":\"aqua\"},"
                "{\"text\":\" | R#\",\"color\":\"gold\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_active_slot\"},\"color\":\"yellow\"},"
                "{\"text\":\" | ♥ Juntos\",\"color\":\"light_purple\",\"bold\":true}]",
                "execute if score @s sr_near_duo matches 0 run title @s actionbar ["
                "{\"text\":\"⚔ Nv.\",\"color\":\"gold\",\"bold\":true},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_level\"},\"color\":\"yellow\",\"bold\":true},"
                "{\"text\":\" | XP \",\"color\":\"gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_xp\"},\"color\":\"green\"},"
                "{\"text\":\"/\",\"color\":\"dark_gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_xp_next\"},\"color\":\"green\"},"
                "{\"text\":\" | 💧\",\"color\":\"aqua\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_mana\"},\"color\":\"aqua\",\"bold\":true},"
                "{\"text\":\"/\",\"color\":\"dark_gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_mana_max\"},\"color\":\"aqua\"},"
                "{\"text\":\" | R#\",\"color\":\"gold\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_active_slot\"},\"color\":\"yellow\"}]",
            ]
        ),
    )

    trig = [
        f"execute if score @s sr_menu matches 1.. run function {NS}:ui/hub",
        "execute if score @s sr_menu matches 1.. run scoreboard players set @s sr_menu 0",
        f"execute if score @s sr_act matches 1 run function {NS}:ui/hub",
        f"execute if score @s sr_act matches 2 run function {NS}:ui/classes",
        f"execute if score @s sr_act matches 3 run function {NS}:ui/skills_p1",
        f"execute if score @s sr_act matches 13 run function {NS}:ui/skills_p2",
        f"execute if score @s sr_act matches 4 run function {NS}:ui/spells_p1",
        f"execute if score @s sr_act matches 14 run function {NS}:ui/spells_p2",
        f"execute if score @s sr_act matches 15 run function {NS}:ui/spells_p3",
        f"execute if score @s sr_act matches 16 run function {NS}:ui/spells_p4",
        f"execute if score @s sr_act matches 5 run function {NS}:ui/duo",
        f"execute if score @s sr_act matches 6 run function {NS}:ui/quests",
        f"execute if score @s sr_act matches 7 run function {NS}:ui/guide",
        f"execute if score @s sr_act matches 8 run function {NS}:hud/toggle",
        f"execute if score @s sr_act matches 9 run function {NS}:rpg/give_kit",
        f"execute if score @s sr_act matches 10 run function {NS}:ui/stats",
        f"execute if score @s sr_act matches 11 run function {NS}:spells/cycle_slot",
        f"execute if score @s sr_act matches 12 run function {NS}:rpg/respec",
        f"execute if score @s sr_act matches 17 run function {NS}:rpg/give_guide_book",
        f"execute if score @s sr_act matches 21 run function {NS}:rpg/add_str",
        f"execute if score @s sr_act matches 22 run function {NS}:rpg/add_int",
        f"execute if score @s sr_act matches 23 run function {NS}:rpg/add_vit",
        f"execute if score @s sr_act matches 24 run function {NS}:rpg/add_agi",
        f"execute if score @s sr_act matches 501 run function {NS}:duo/link",
        f"execute if score @s sr_act matches 502 run function {NS}:duo/ring_tp",
        f"execute if score @s sr_act matches 503 run function {NS}:duo/pouch_use",
        f"execute if score @s sr_act matches 504 run function {NS}:duo/love_letter",
        f"execute if score @s sr_act matches 505 run function {NS}:duo/quest_next",
        f"execute if score @s sr_act matches 506 run function {NS}:cottage/build",
    ]
    for cid, *_ in CLASSES:
        trig.append(f"execute if score @s sr_act matches {100 + cid} run function {NS}:classes/select_{cid}")
    for idx, *_ in SKILLS:
        trig.append(f"execute if score @s sr_act matches {200 + idx} run function {NS}:skills/unlock_{idx}")
    for sid, _, sname, *_ in SPELLS:
        trig.append(f"execute if score @s sr_act matches {300 + sid} run function {NS}:spells/cast_{sid}")
        trig.append(f"execute if score @s sr_act matches {400 + sid} if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 {sid}")
        trig.append(f"execute if score @s sr_act matches {400 + sid} if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 {sid}")
        trig.append(f"execute if score @s sr_act matches {400 + sid} if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 {sid}")
        trig.append(f"execute if score @s sr_act matches {400 + sid} run " + tellraw("@s", {"text": f"🪄 Equipado en tu Varita: {sname}", "color": "gold"}))
    trig.append("scoreboard players set @s sr_act 0")
    w_text(FN / "trigger/handle.mcfunction", "\n".join(trig))

    w_text(
        FN / "hud/toggle.mcfunction",
        "\n".join(
            [
                "scoreboard players add @s sr_hud_off 1",
                "execute if score @s sr_hud_off matches 2.. run scoreboard players set @s sr_hud_off 0",
        "execute if score @s sr_hud_off matches 0 run scoreboard objectives setdisplay sidebar sr_mission_ui",
        "execute if score @s sr_hud_off matches 1 run scoreboard objectives setdisplay sidebar",
        "execute if score @s sr_hud_off matches 0 run " + tellraw("@s", {"text": "✔ HUD y Misiones visibles.", "color": "green"}),
        "execute if score @s sr_hud_off matches 1 run " + tellraw("@s", {"text": "✖ HUD oculto.", "color": "gray"}),
            ]
        ),
    )

    player_tick = [
        f"execute unless score @s sr_init matches 1.. run function {NS}:rpg/init_player",
        f"execute if score @s sr_menu matches 1.. run function {NS}:trigger/handle",
        f"execute if score @s sr_act matches 1.. run function {NS}:trigger/handle",
        "execute if score @s sr_cd_spell matches 1.. run scoreboard players remove @s sr_cd_spell 1",
        "execute if score @s sr_cd_ring matches 1.. run scoreboard players remove @s sr_cd_ring 1",
        "execute if score @s sr_cd_revive matches 1.. run scoreboard players remove @s sr_cd_revive 1",
        "execute if score @s sr_cd_pouch matches 1.. run scoreboard players remove @s sr_cd_pouch 1",
        "execute if score @s sr_cd_combo matches 1.. run scoreboard players remove @s sr_cd_combo 1",
        "execute if score @s sr_cd_beast matches 1.. run scoreboard players remove @s sr_cd_beast 1",
        # Instant single Right-Click casting on all Wands, Staves, Orbs, Ring & Menu!
        f"function {NS}:items/check_rightclick",
        # Active animated player trails (Dash, Shadow Step, Blade Vortex, Meteor Leap mid-air & real landing!)
        "execute if score @s sr_trail_dash matches 1.. run particle minecraft:cloud ~ ~0.4 ~ 0.25 0.15 0.25 0.04 6 force",
        "execute if score @s sr_trail_dash matches 1.. run particle minecraft:end_rod ~ ~0.6 ~ 0.2 0.2 0.2 0.02 2 force",
        "execute if score @s sr_trail_dash matches 1.. run scoreboard players remove @s sr_trail_dash 1",
        "execute if score @s sr_trail_shadow matches 1.. run particle minecraft:squid_ink ~ ~0.8 ~ 0.25 0.4 0.25 0.02 5 force",
        "execute if score @s sr_trail_shadow matches 1.. run particle minecraft:portal ~ ~0.8 ~ 0.3 0.4 0.3 0.1 6 force",
        "execute if score @s sr_trail_shadow matches 1.. run scoreboard players remove @s sr_trail_shadow 1",
        f"execute if score @s sr_trail_vortex matches 1.. run function {NS}:vfx/blade_vortex_tick",
        "execute if score @s sr_trail_vortex matches 1.. run scoreboard players remove @s sr_trail_vortex 1",
        # Meteor Leap airborne flame trail + real landing detection after takeoff (>10 ticks elapsed)
        "execute if score @s sr_meteor_air matches 1.. run particle minecraft:flame ~ ~0.2 ~ 0.35 0.2 0.35 0.06 10 force",
        "execute if score @s sr_meteor_air matches 1.. run particle minecraft:lava ~ ~0.2 ~ 0.25 0.2 0.25 0.04 3 force",
        "execute if score @s sr_meteor_air matches 1.. run scoreboard players remove @s sr_meteor_air 1",
        f"execute if score @s sr_meteor_air matches 1..38 if entity @s[nbt={{OnGround:1b}}] run function {NS}:vfx/meteor_land",
        f"execute if score @s sr_meteor_air matches 1 run function {NS}:vfx/meteor_land",
        # Sneak edge trigger
        f"execute if predicate {NS}:is_sneaking if score @s sr_sneak_prev matches 0 run function {NS}:items/on_sneak_tap",
        f"execute if predicate {NS}:is_sneaking run scoreboard players set @s sr_sneak_prev 1",
        f"execute unless predicate {NS}:is_sneaking run scoreboard players set @s sr_sneak_prev 0",
        f"execute if score @s sr_sk_e3 matches 1.. if predicate {NS}:is_falling run effect give @s minecraft:slow_falling 2 0 true",
        f"function {NS}:items/check_food",
        f"execute if score @s sr_dmg > @s sr_dmg_prev run function {NS}:rpg/on_damage_dealt",
        "scoreboard players operation @s sr_dmg_prev = @s sr_dmg",
        f"execute if score @s sr_kills > @s sr_kills_prev run function {NS}:rpg/on_mob_kill",
        "scoreboard players operation @s sr_kills_prev = @s sr_kills",
        "execute if score @s sr_downed matches 1.. run scoreboard players remove @s sr_downed 1",
        f"execute if score @s sr_downed matches 1.. if entity @a[tag=sr_partner,distance=0.1..3.5] run function {NS}:duo/revive_now",
        f"execute if entity @s[tag=sr_partner] if score @s sr_downed matches 0 if score @s sr_cd_revive matches 0 if score @s sr_hp matches 1..4 if entity @a[tag=sr_partner,distance=0.1..80] run function {NS}:duo/enter_downed",
        # Visual Barrel Chest GUIs check (Roster + Upgrades)
        f"execute if entity @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function {NS}:cottage/check_roster_pick",
        f"execute if entity @e[type=minecraft:marker,tag=sr_upg_chest,distance=..10] run function {NS}:cottage/check_roster_pick",
    ]
    w_text(FN / "rpg/player_tick.mcfunction", "\n".join(player_tick))

    w_text(
        FN / "rpg/on_damage_dealt.mcfunction",
        "\n".join(
            [
                f"execute if predicate {NS}:hold_moon_bow run tag {ENEMY_SEL[:-1]},distance=..26,limit=1,sort=nearest] add sr_moon_mark",
                f"execute if predicate {NS}:hold_sun_blade if score @s sr_cd_combo matches 0 if entity @e[tag=sr_moon_mark,distance=..5] run function {NS}:duo/trigger_combo",
            ]
        ),
    )
    w_text(
        FN / "duo/trigger_combo.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_cd_combo 30",
                "execute unless score @s sr_sk_c5 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 7 minecraft:magic",
                "execute if score @s sr_sk_c5 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 14 minecraft:magic",
                "execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:flame ~ ~1 ~ 0.6 0.6 0.6 0.15 24 force",
                "execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:soul_fire_flame ~ ~1 ~ 0.6 0.6 0.6 0.15 20 force",
                "execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:heart ~ ~1.6 ~ 0.4 0.4 0.4 0.05 10 force",
                "tag @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] remove sr_moon_mark",
                "playsound minecraft:entity.player.attack.crit player @a[distance=..20] ~ ~ ~ 1 1.3",
                "scoreboard players add @s sr_xp 18",
                f"function {NS}:duo/add_bond_10",
                tellraw("@a[distance=..24]", {"text": "☀🌙 ¡COMBO SOLAR-LUNAR! Daño mágico en pareja (+18 XP).", "color": "gold", "bold": True}),
            ]
        ),
    )

    w_text(
        FN / "rpg/on_mob_kill.mcfunction",
        "\n".join(
            [
                "scoreboard players add @s sr_xp 24",
                "execute if score @s sr_near_duo matches 1 if score @s sr_sk_d4 matches 1.. run scoreboard players add @s sr_xp 10",
                "execute if score @s sr_class matches 7 run effect give @s minecraft:regeneration 3 1 true",
                "execute if score @s sr_sk_c3 matches 1.. run effect give @s minecraft:strength 5 1 true",
                "execute if score @s sr_sk_c3 matches 1.. run effect give @s minecraft:speed 5 0 true",
                "execute if score #quest sr_quest_id matches 1 run scoreboard players add #quest sr_quest_prog 1",
                f"function {NS}:rpg/check_levelup",
            ]
        ),
    )

    player_1hz = [
        "scoreboard players enable @s sr_menu",
        "scoreboard players enable @s sr_act",
        # Mana regen
        "scoreboard players add @s sr_mana 3",
        "execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana 3",
        "execute if score @s sr_class matches 10 run scoreboard players add @s sr_mana 2",
        "execute if score @s sr_sk_m2 matches 1.. run scoreboard players add @s sr_mana 2",
        # Cozy Enchanted Campfire proximity aura (standing on or next to it)
        f"execute if block ~ ~-1 ~ {NS}:enchanted_campfire run function {NS}:duo/campfire_heal",
        f"execute if block ~1 ~ ~ {NS}:enchanted_campfire run function {NS}:duo/campfire_heal",
        f"execute if block ~-1 ~ ~ {NS}:enchanted_campfire run function {NS}:duo/campfire_heal",
        f"execute if block ~ ~ ~1 {NS}:enchanted_campfire run function {NS}:duo/campfire_heal",
        f"execute if block ~ ~ ~-1 {NS}:enchanted_campfire run function {NS}:duo/campfire_heal",
        "execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max",
        # Class passives
        "execute if score @s sr_class matches 1 run effect give @s minecraft:resistance 3 0 true",
        "execute if score @s sr_class matches 4 run effect give @s minecraft:speed 3 0 true",
        f"execute if score @s sr_class matches 5 if predicate {NS}:is_sneaking run effect give @s minecraft:speed 2 1 true",
        "execute if score @s sr_class matches 9 if block ~ ~-1 ~ minecraft:grass_block run effect give @s minecraft:regeneration 3 0 true",
        # Skill passives
        "execute if score @s sr_sk_c1 matches 1.. run effect give @s minecraft:strength 3 0 true",
        f"execute if score @s sr_sk_e2 matches 1.. if predicate {NS}:hold_pickaxe run effect give @s minecraft:haste 3 1 true",
        "execute if score @s sr_sk_e3 matches 1.. run effect give @s minecraft:speed 3 0 true",
        "execute if score @s sr_sk_e4 matches 1.. run effect give @s minecraft:luck 3 0 true",
        "execute if score @s sr_sk_e4 matches 1.. run effect give @s minecraft:night_vision 12 0 true",
        "execute if score @s sr_sk_e5 matches 1.. run effect give @s minecraft:fire_resistance 4 0 true",
        # Duo Proximity Aura + Bond Level romantic hearts
        "scoreboard players set @s sr_near_duo 0",
        "execute if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,distance=0.1..20] run scoreboard players set @s sr_near_duo 1",
        "execute if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,scores={sr_class=8},distance=0.1..35] run scoreboard players set @s sr_near_duo 1",
        "execute if score @s sr_near_duo matches 1 run effect give @s minecraft:regeneration 3 0 true",
        "execute if score @s sr_near_duo matches 1 if score #couple sr_bond_lvl matches 5.. run effect give @s minecraft:regeneration 3 1 true",
        "execute if score @s sr_near_duo matches 1 if score @s sr_sk_d1 matches 1.. run effect give @s minecraft:strength 3 0 true",
        "execute if score #couple sr_bond_lvl matches 3.. if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,distance=0.1..3.5] run particle minecraft:heart ~ ~2.0 ~ 0.35 0.25 0.35 0.02 2 force",
        # Offhand equipable accessories (equip in Left Hand with key 'F'!)
        f"execute if predicate {NS}:off_soul_ring run effect give @s minecraft:regeneration 3 0 true",
        f"execute if predicate {NS}:off_soul_ring run particle minecraft:heart ~ ~1.8 ~ 0.35 0.25 0.35 0.02 2 force",
        f"execute if predicate {NS}:off_healing_charm run effect give @s minecraft:regeneration 3 1 true",
        f"execute if predicate {NS}:off_phoenix_feather run effect give @s minecraft:fire_resistance 4 0 true",
        f"execute if predicate {NS}:off_phoenix_feather run effect give @s minecraft:slow_falling 3 0 true",
        f"execute if predicate {NS}:off_chrono_hourglass run effect give @s minecraft:haste 3 0 true",
        f"execute if predicate {NS}:off_chrono_hourglass run effect give @s minecraft:speed 3 0 true",
        # Mining XP
        "scoreboard players set @s sr_mine_tot 0",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_stone",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_deep",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_coal",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_iron",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_dia",
        "execute if score @s sr_mine_tot > @s sr_mine_prev run scoreboard players add @s sr_xp 6",
        "execute if score @s sr_mine_tot > @s sr_mine_prev if score #quest sr_quest_id matches 2 run scoreboard players add #quest sr_quest_prog 1",
        "scoreboard players operation @s sr_mine_prev = @s sr_mine_tot",
        # Exploration XP
        "scoreboard players operation @s sr_tmp = @s sr_walk",
        "scoreboard players operation @s sr_tmp -= @s sr_walk_prev",
        "execute if score @s sr_tmp matches 1000.. run scoreboard players add @s sr_xp 5",
        "execute if score @s sr_tmp matches 1000.. if score #quest sr_quest_id matches 3 run scoreboard players add #quest sr_quest_prog 10",
        "execute if score @s sr_tmp matches 1000.. run scoreboard players operation @s sr_walk_prev = @s sr_walk",
        f"function {NS}:rpg/check_levelup",
        f"function {NS}:hud/show",
    ]
    w_text(FN / "rpg/player_1hz.mcfunction", "\n".join(player_1hz))

    # Visible Mission Sidebar on the right edge of the screen!
    w_text(
        FN / "hud/sidebar_init.mcfunction",
        "\n".join(
            [
                f'scoreboard objectives add sr_mission_ui dummy {to_snbt({"text":"✦ MISIÓN & VÍNCULO ✦","color":"gold","bold":True})}',
                "scoreboard objectives setdisplay sidebar sr_mission_ui",
            ]
        ),
    )

    # Update graphical Bossbars (personal Mana P1/P2 + live Mission Bossbar) + Sidebar
    w_text(
        FN / "hud/bossbars.mcfunction",
        "\n".join(
            [
                f"bossbar set {NS}:mana_p1 players @a[scores={{sr_pid=1,sr_hud_off=0}}]",
                f"bossbar set {NS}:mana_p2 players @a[scores={{sr_pid=2,sr_hud_off=0}}]",
                f"bossbar set {NS}:couple players @a[scores={{sr_hud_off=0}}]",
                f"execute as @a[scores={{sr_pid=1}},limit=1] store result bossbar {NS}:mana_p1 max run scoreboard players get @s sr_mana_max",
                f"execute as @a[scores={{sr_pid=1}},limit=1] store result bossbar {NS}:mana_p1 value run scoreboard players get @s sr_mana",
                f"execute as @a[scores={{sr_pid=2}},limit=1] store result bossbar {NS}:mana_p2 max run scoreboard players get @s sr_mana_max",
                f"execute as @a[scores={{sr_pid=2}},limit=1] store result bossbar {NS}:mana_p2 value run scoreboard players get @s sr_mana",
                f"execute store result bossbar {NS}:couple max run scoreboard players get #quest sr_quest_goal",
                f"execute store result bossbar {NS}:couple value run scoreboard players get #quest sr_quest_prog",
                "scoreboard players operation Progreso sr_mission_ui = #quest sr_quest_prog",
                "scoreboard players operation Meta sr_mission_ui = #quest sr_quest_goal",
                "scoreboard players operation Vinculo sr_mission_ui = #couple sr_bond_lvl",
            ]
        ),
    )

    tick = [
        "# Soulbound RPG v2.2 main tick (20Hz)",
        "scoreboard players add #global sr_tick20 1",
        f"function {NS}:vfx/tick",
        f"execute as @a at @s run function {NS}:rpg/player_tick",
        f"execute if score #global sr_tick20 matches 5 run function {NS}:hud/bossbars",
        f"execute if score #global sr_tick20 matches 10 run function {NS}:hud/bossbars",
        f"execute if score #global sr_tick20 matches 10 as @e[tag=sr_beast] at @s run function {NS}:druid/beast_ai",
        f"execute if score #global sr_tick20 matches 15 run function {NS}:hud/bossbars",
        f"execute if score #global sr_tick20 matches 20.. run function {NS}:hud/bossbars",
        f"execute if score #global sr_tick20 matches 20.. as @e[tag=sr_beast] at @s run function {NS}:druid/beast_ai",
        f"execute if score #global sr_tick20 matches 20.. as @a at @s run function {NS}:rpg/player_1hz",
        f"execute if score #global sr_tick20 matches 20.. if score #quest sr_quest_prog >= #quest sr_quest_goal run function {NS}:duo/quest_complete",
        "execute if score #global sr_tick20 matches 20.. run scoreboard players set #global sr_tick20 0",
    ]
    w_text(FN / "tick.mcfunction", "\n".join(tick))


def main() -> None:
    if FN.exists():
        shutil.rmtree(FN)
    if PRED.exists():
        shutil.rmtree(PRED)
    build_predicates()
    build_load_and_tags()
    build_guide_book()
    build_druid_beasts()
    build_cottage_and_roster()
    build_player_init()
    build_ui_menus()
    build_vfx_engine()
    build_classes_and_stats()
    build_skills()
    build_spells()
    build_duo_systems()
    build_items_and_food()
    build_rpg_loop_and_hud()
    mc_count = len(list(FN.rglob("*.mcfunction")))
    pr_count = len(list(PRED.rglob("*.json")))
    print(f"Generated Datapack v2.2: {mc_count} functions, {pr_count} predicates in {DP}")


if __name__ == "__main__":
    main()
