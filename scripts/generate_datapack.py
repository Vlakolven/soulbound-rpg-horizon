#!/usr/bin/env python3
"""Generate the Soulbound RPG Datapack (Minecraft 26.3 / Horizon Rust compatible)."""

from __future__ import annotations

import json
from pathlib import Path

NS = "soulbound_rpg"
ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack"
FN = DP / "data" / NS / "function"
PRED = DP / "data" / NS / "predicate"


def w_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def w_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def tr_btn(label: str, color: str, trigger_id: int, hover: str, bold: bool = True) -> dict:
    """Minecraft 1.21.5+ / 26.3 clickable tellraw button using /trigger (works for non-OP players!)."""
    return {
        "text": label,
        "color": color,
        "bold": bold,
        "click_event": {"action": "run_command", "command": f"/trigger sr_act set {trigger_id}"},
        "hover_event": {"action": "show_text", "value": hover},
    }


def tellraw(target: str, components: object) -> str:
    return f"tellraw {target} {json.dumps(components, ensure_ascii=False)}"


# Trigger ID map (single source of truth):
# 1=Main Hub, 2=Classes Menu, 3=Skill Tree Menu, 4=Spells Menu, 5=Duo Menu, 6=Quests Menu, 7=Guide, 8=Toggle HUD, 9=Give Starter Kit
# 101..108 = Select Class 1..8
# 201..220 = Unlock Skill 1..20
# 301..314 = Cast Spell 1..14
# 401..414 = Equip Spell 1..14 to Wand
# 501 = Link Couple, 502 = Ring TP, 503 = Shared Pouch Swap, 504 = Send Love Letter, 505 = Reroll Quest, 506 = Claim Quest / Check

CLASSES = [
    (1, "Guerrero", "red", "sword", "Tanque melee: +6 HP, Resistencia, Espada Solar. Hechizo: Grito de Guerra", 3, "warrior_emblem"),
    (2, "Mago", "aqua", "magic", "Arcano: +60 Maná max, regen rápida. Hechizo: Bola de Fuego", 4, "mage_emblem"),
    (3, "Sanador", "green", "heal", "Soporte vital: +20 Maná, cura potenciada. Hechizo: Luz Curativa", 5, "healer_emblem"),
    (4, "Arquero", "lime", "bow", "Cazador ágil: Velocidad, Visión Nocturna. Hechizo: Lluvia de Flechas", 6, "ranger_emblem"),
    (5, "Asesino", "dark_purple", "dagger", "Sigilo y ráfaga: Velocidad II agachado. Hechizo: Paso Sombrío", 7, "rogue_emblem"),
    (6, "Paladín", "gold", "shield", "Protector sagrado: +4 HP, Armadura extra. Hechizo: Égida Sagrada", 8, "paladin_emblem"),
    (7, "Nigromante", "dark_aqua", "soul", "Magia oscura: roba vida al matar mobs. Hechizo: Cosecha de Almas", 9, "necro_emblem"),
    (8, "Bardo", "light_purple", "music", "Potenciador Dúo: aura de pareja 35 bloques. Hechizo: Melodía Estelar", 10, "bard_emblem"),
]

# Skills: (index 1..20, obj_suffix, branch, tier 1..4, name, desc, prereq_suffix_or_None)
SKILLS = [
    # Combate
    (1, "sk_c1", "Combate", 1, "Filo Afilado", "+Fuerza pasiva en combate", None),
    (2, "sk_c2", "Combate", 2, "Piel de Hierro", "+4 Armadura base permanente", "sk_c1"),
    (3, "sk_c3", "Combate", 3, "Furia de Batalla", "Al matar un mob: ráfaga de Fuerza II + Velocidad", "sk_c2"),
    (4, "sk_c4", "Combate", 4, "Maestría de Combo", "Los Combos Solar-Lunar hacen el doble de daño", "sk_c3"),
    # Magia
    (5, "sk_m1", "Magia", 1, "Fuente de Maná", "+40 Maná máximo permanente", None),
    (6, "sk_m2", "Magia", 2, "Flujo Arcano", "+50% velocidad de regeneración de maná", "sk_m1"),
    (7, "sk_m3", "Magia", 3, "Maestría Elemental", "-25% coste de maná en todos los hechizos", "sk_m2"),
    (8, "sk_m4", "Magia", 4, "Eco Mágico", "-30% enfriamiento de todos los hechizos", "sk_m3"),
    # Exploracion
    (9, "sk_e1", "Exploración", 1, "Vitalidad", "+4 corazones permanentes (+8 HP)", None),
    (10, "sk_e2", "Exploración", 2, "Minero Maestro", "Prisa II al llevar pico o minar", "sk_e1"),
    (11, "sk_e3", "Exploración", 3, "Pasos Ligeros", "Velocidad I + Caída Lenta al agacharse", "sk_e2"),
    (12, "sk_e4", "Exploración", 4, "Ojo de Tesoro", "Suerte + Visión Nocturna al explorar", "sk_e3"),
    # Pareja
    (13, "sk_d1", "Pareja", 1, "Aura del Corazón", "Estar juntos otorga Regeneración + Fuerza I", None),
    (14, "sk_d2", "Pareja", 2, "Vínculo Veloz", "Cooldown del Anillo de Vínculo reducido a 15s", "sk_d1"),
    (15, "sk_d3", "Pareja", 3, "Ángel Guardián", "Revivir a tu pareja la cura al 100% + Absorción III", "sk_d2"),
    (16, "sk_d4", "Pareja", 4, "Sinergia de XP", "+40% XP RPG cuando están a menos de 25 bloques", "sk_d3"),
    # Hechizos Epicos
    (17, "sk_s1", "Hechizos", 1, "Tormenta de Rayos", "Desbloquea el hechizo Tormenta de Rayos", None),
    (18, "sk_s2", "Hechizos", 2, "Nova de Hielo", "Desbloquea el hechizo Nova de Hielo", "sk_s1"),
    (19, "sk_s3", "Hechizos", 3, "Salto Meteórico", "Desbloquea el hechizo Salto Meteórico", "sk_s2"),
    (20, "sk_s4", "Hechizos", 4, "Fénix Dual", "Desbloquea la Definitiva de Pareja: Fénix Dual", "sk_s3"),
]

# Spells: (id 1..14, fn_name, display_name, mana_cost, cd_ticks, req_desc, req_check_cmd)
SPELLS = [
    (1, "dash", "Impulso Arcano", 15, 80, "Universal", ""),
    (2, "sunflash", "Destello Solar", 15, 120, "Universal", ""),
    (3, "warcry", "Grito de Guerra", 25, 160, "Guerrero", "if score @s sr_class matches 1"),
    (4, "fireball", "Bola de Fuego", 30, 100, "Mago", "if score @s sr_class matches 2"),
    (5, "heal_light", "Luz Curativa", 25, 140, "Sanador", "if score @s sr_class matches 3"),
    (6, "arrow_rain", "Lluvia de Flechas", 30, 140, "Arquero", "if score @s sr_class matches 4"),
    (7, "shadow_step", "Paso Sombrío", 25, 140, "Asesino", "if score @s sr_class matches 5"),
    (8, "holy_aegis", "Égida Sagrada", 35, 200, "Paladín", "if score @s sr_class matches 6"),
    (9, "soul_harvest", "Cosecha de Almas", 35, 160, "Nigromante", "if score @s sr_class matches 7"),
    (10, "star_melody", "Melodía Estelar", 30, 200, "Bardo", "if score @s sr_class matches 8"),
    (11, "storm", "Tormenta de Rayos", 45, 220, "Árbol: Hechizos 1", "if score @s sr_sk_s1 matches 1.."),
    (12, "frost_nova", "Nova de Hielo", 40, 200, "Árbol: Hechizos 2", "if score @s sr_sk_s2 matches 1.."),
    (13, "meteor_leap", "Salto Meteórico", 45, 220, "Árbol: Hechizos 3", "if score @s sr_sk_s3 matches 1.."),
    (14, "dual_phoenix", "Fénix Dual", 70, 400, "Árbol: Hechizos 4", "if score @s sr_sk_s4 matches 1.."),
]


def build_predicates() -> None:
    w_json(
        PRED / "is_sneaking.json",
        {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_sneaking": True}}},
    )
    w_json(
        PRED / "is_falling.json",
        {
            "condition": "minecraft:entity_properties",
            "entity": "this",
            "predicate": {"movement": {"y": {"max": -0.35}}, "flags": {"is_sneaking": True}},
        },
    )
    # Holding specific Soulbound items in mainhand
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
    ]
    for item in held_items:
        w_json(
            PRED / f"hold_{item}.json",
            {
                "condition": "minecraft:entity_properties",
                "entity": "this",
                "predicate": {"equipment": {"mainhand": {"items": f"{NS}:{item}"}}},
            },
        )
    # Holding any pickaxe
    w_json(
        PRED / "hold_pickaxe.json",
        {
            "condition": "minecraft:entity_properties",
            "entity": "this",
            "predicate": {"equipment": {"mainhand": {"items": "#minecraft:pickaxes"}}},
        },
    )


def build_load_and_tags() -> None:
    w_json(
        DP / "pack.mcmeta",
        {
            "pack": {
                "description": "Soulbound RPG — 8 Clases, Árbol de Habilidades, 14 Hechizos y Modo Pareja para Horizon",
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
        ("sr_menu", "trigger"),
        ("sr_act", "trigger"),
        ("sr_hud_off", "dummy"),
        ("sr_class", "dummy"),
        ("sr_level", "dummy"),
        ("sr_xp", "dummy"),
        ("sr_xp_next", "dummy"),
        ("sr_sp", "dummy"),
        ("sr_mana", "dummy"),
        ("sr_mana_max", "dummy"),
        ("sr_mana_tick", "dummy"),
        ("sr_spell_slot", "dummy"),
        ("sr_cd_spell", "dummy"),
        ("sr_cd_ring", "dummy"),
        ("sr_cd_revive", "dummy"),
        ("sr_cd_pouch", "dummy"),
        ("sr_cd_combo", "dummy"),
        ("sr_downed", "dummy"),
        ("sr_hp", "health"),
        ("sr_sneak_prev", "dummy"),
        ("sr_near_duo", "dummy"),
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
        ("sr_cd_tmp", "dummy"),
        ("sr_tick20", "dummy"),
        ("sr_food_kind", "dummy"),
        ("sr_food_cnt", "dummy"),
        ("sr_food_prev", "dummy"),
        ("sr_slot", "dummy"),
        ("sr_slot_prev", "dummy"),
    ]
    for _, suf, *_ in SKILLS:
        objectives.append((f"sr_{suf}", "dummy"))

    lines = ["# Soulbound RPG — Initialization"]
    for name, crit in objectives:
        lines.append(f"scoreboard objectives add {name} {crit}")
    lines += [
        "scoreboard players add #global sr_tick20 0",
        "scoreboard players add #quest sr_quest_id 0",
        "execute unless score #quest sr_quest_id matches 1..6 run function soulbound_rpg:duo/quest_next",
        "scoreboard players enable @a sr_menu",
        "scoreboard players enable @a sr_act",
        tellraw(
            "@a",
            [
                {"text": "✦ Soulbound RPG ", "color": "light_purple", "bold": True},
                {"text": "cargado. ", "color": "gray"},
                tr_btn("[Abrir Menú RPG]", "gold", 1, "Haz clic o escribe /trigger sr_menu"),
                {"text": " ", "color": "gray"},
                tr_btn("[Recibir Kit Inicial]", "aqua", 9, "Recibe Grimorio, Anillo, Bolsa y Varita"),
            ],
        ),
    ]
    w_text(FN / "load.mcfunction", "\n".join(lines))


def build_player_init() -> None:
    lines = [
        "# First-time setup for a player",
        "scoreboard players set @s sr_init 1",
        "scoreboard players set @s sr_level 1",
        "scoreboard players set @s sr_xp 0",
        "scoreboard players set @s sr_xp_next 100",
        "scoreboard players set @s sr_sp 2",
        "scoreboard players set @s sr_mana 100",
        "scoreboard players set @s sr_mana_max 100",
        "scoreboard players set @s sr_spell_slot 1",
        "scoreboard players set @s sr_class 0",
        "scoreboard players set @s sr_hud_off 0",
        "scoreboard players set @s sr_cd_spell 0",
        "scoreboard players set @s sr_cd_ring 0",
        "scoreboard players set @s sr_cd_revive 0",
        "scoreboard players set @s sr_cd_pouch 0",
        "scoreboard players set @s sr_cd_combo 0",
        "scoreboard players set @s sr_downed 0",
        "scoreboard players operation @s sr_kills_prev = @s sr_kills",
        "scoreboard players operation @s sr_dmg_prev = @s sr_dmg",
        "scoreboard players operation @s sr_walk_prev = @s sr_walk",
        f"function {NS}:rpg/give_kit",
        f"function {NS}:ui/hub",
    ]
    w_text(FN / "rpg/init_player.mcfunction", "\n".join(lines))

    kit = [
        f"give @s {NS}:rpg_grimoire 1",
        f"give @s {NS}:soul_ring 1",
        f"give @s {NS}:duo_pouch 1",
        f"give @s {NS}:arcane_wand 1",
        f"give @s {NS}:cozy_coffee 2",
        f"give @s {NS}:strawberry_cake 2",
        f"give @s {NS}:love_letter 2",
        "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.2",
        tellraw(
            "@s",
            [
                {"text": "🎁 Kit inicial entregado: ", "color": "gold", "bold": True},
                {"text": "Grimorio, Anillo de Vínculo, Bolsa Compartida, Varita Arcana, comidas y cartas. ", "color": "white"},
                {"text": "¡Sostén un objeto y pulsa Shift para usarlo!", "color": "yellow"},
            ],
        ),
    ]
    w_text(FN / "rpg/give_kit.mcfunction", "\n".join(kit))


def build_ui_menus() -> None:
    # 1. Main Hub
    hub = [
        tellraw("@s", {"text": "══════════ ✦ SOULBOUND RPG ✦ ══════════", "color": "light_purple", "bold": True}),
        tellraw(
            "@s",
            [
                {"text": "Nivel: ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_level"}, "color": "gold", "bold": True},
                {"text": "  |  XP: ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_xp"}, "color": "green"},
                {"text": "/", "color": "dark_gray"},
                {"score": {"name": "@s", "objective": "sr_xp_next"}, "color": "green"},
                {"text": "  |  SP: ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_sp"}, "color": "yellow", "bold": True},
                {"text": "  |  Maná: ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_mana"}, "color": "aqua"},
                {"text": "/", "color": "dark_gray"},
                {"score": {"name": "@s", "objective": "sr_mana_max"}, "color": "aqua"},
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[⚔ Clases (8)] ", "red", 2, "Elige o cambia tu clase RPG"),
                tr_btn("[🌳 Árbol (20)] ", "green", 3, "Desbloquea pasivos y hechizos épicos"),
                tr_btn("[✨ Hechizos (14)]", "aqua", 4, "Lanza o equipa hechizos en tu varita"),
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[♥ Modo Pareja] ", "light_purple", 5, "Vínculo, TP, Bolsa, Cartas y Rescate"),
                tr_btn("[📜 Reto Diario] ", "gold", 6, "Ver reto compartido y reclamar XP"),
                tr_btn("[? Guía] ", "white", 7, "Controles rápidos y recetas"),
                tr_btn("[HUD]", "gray", 8, "Mostrar u ocultar barra inferior", bold=False),
            ],
        ),
        tellraw("@s", {"text": "════════════════════════════════════════", "color": "light_purple"}),
    ]
    w_text(FN / "ui/hub.mcfunction", "\n".join(hub))

    # 2. Classes Menu
    cls_lines = [
        tellraw("@s", {"text": "══════ ⚔ ELIGE TU CLASE (8 CLASES) ══════", "color": "red", "bold": True}),
    ]
    for cid, name, color, _, desc, _, _ in CLASSES:
        cls_lines.append(
            tellraw(
                "@s",
                [
                    tr_btn(f"[{name}]", color, 100 + cid, f"Elegir clase {name}"),
                    {"text": f" {desc}", "color": "gray"},
                ],
            )
        )
    cls_lines.append(tellraw("@s", [tr_btn("« Volver al Menú", "yellow", 1, "Volver al Hub principal")]))
    w_text(FN / "ui/classes.mcfunction", "\n".join(cls_lines))

    # 3. Skill Tree Menu (grouped by 5 branches)
    sk_lines = [
        tellraw("@s", {"text": "══════ 🌳 ÁRBOL DE HABILIDADES ══════", "color": "green", "bold": True}),
        tellraw(
            "@s",
            [
                {"text": "Puntos disponibles (SP): ", "color": "gray"},
                {"score": {"name": "@s", "objective": "sr_sp"}, "color": "yellow", "bold": True},
                {"text": "  (1 SP por nodo, sigue el orden 1→4 de cada rama)", "color": "dark_gray"},
            ],
        ),
    ]
    branches = ["Combate", "Magia", "Exploración", "Pareja", "Hechizos"]
    b_colors = {"Combate": "red", "Magia": "aqua", "Exploración": "green", "Pareja": "light_purple", "Hechizos": "gold"}
    for b in branches:
        row: list[object] = [{"text": f"{b}: ", "color": b_colors[b], "bold": True}]
        for idx, suf, br, tier, sname, sdesc, _ in SKILLS:
            if br == b:
                row.append(tr_btn(f"[{tier}.{sname}] ", "white", 200 + idx, f"{sdesc} (Coste: 1 SP)", bold=False))
        sk_lines.append(tellraw("@s", row))
    sk_lines.append(tellraw("@s", [tr_btn("« Volver al Menú", "yellow", 1, "Volver al Hub principal")]))
    w_text(FN / "ui/skills.mcfunction", "\n".join(sk_lines))

    # 4. Spells Menu
    sp_lines = [
        tellraw("@s", {"text": "══════ ✨ GRIMORIO DE HECHIZOS (14) ══════", "color": "aqua", "bold": True}),
        tellraw("@s", {"text": "Clic en [Lanzar] para usar ya, o [Equipar] para lanzarlo con Shift + Varita Arcana:", "color": "gray"}),
    ]
    for sid, _, sname, cost, _, req, _ in SPELLS:
        sp_lines.append(
            tellraw(
                "@s",
                [
                    tr_btn("[Lanzar]", "aqua", 300 + sid, f"Lanzar {sname} ({cost} Maná)"),
                    {"text": " ", "color": "gray"},
                    tr_btn("[Equipar]", "gold", 400 + sid, f"Equipar {sname} en tu Varita Arcana", bold=False),
                    {"text": f" {sname} ", "color": "white", "bold": True},
                    {"text": f"({cost} MP | {req})", "color": "gray"},
                ],
            )
        )
    sp_lines.append(tellraw("@s", [tr_btn("« Volver al Menú", "yellow", 1, "Volver al Hub principal")]))
    w_text(FN / "ui/spells.mcfunction", "\n".join(sp_lines))

    # 5. Duo Menu
    duo_lines = [
        tellraw("@s", {"text": "══════ ♥ MODO PAREJA SOULBOUND ♥ ══════", "color": "light_purple", "bold": True}),
        tellraw(
            "@s",
            [
                tr_btn("[♥ Vincular Pareja] ", "light_purple", 501, "Enlaza a los 2 jugadores cercanos/del mundo"),
                tr_btn("[✦ TP a mi Pareja] ", "aqua", 502, "Teletransporte de Anillo de Vínculo"),
            ],
        ),
        tellraw(
            "@s",
            [
                tr_btn("[🎒 Bolsa Compartida] ", "gold", 503, "Guarda el ítem de tu mano izquierda o saca el guardado"),
                tr_btn("[💌 Enviar Carta] ", "red", 504, "Envía un mensaje romántico con corazones a tu pareja"),
            ],
        ),
        tellraw(
            "@s",
            [
                {"text": "Pasivos activos: ", "color": "gray"},
                {"text": "Aura al estar cerca (≤20m) • Rescate automático al caer a ≤2❤ • Combos Arco Lunar + Espada Solar", "color": "white"},
            ],
        ),
        tellraw("@s", [tr_btn("« Volver al Menú", "yellow", 1, "Volver al Hub principal")]),
    ]
    w_text(FN / "ui/duo.mcfunction", "\n".join(duo_lines))

    # 6. Quests Menu
    q_lines = [
        tellraw("@s", {"text": "══════ 📜 RETO DIARIO EN PAREJA ══════", "color": "gold", "bold": True}),
        f"execute if score #quest sr_quest_id matches 1 run " + tellraw("@s", {"text": "Reto actual: Derroten 10 mobs entre los dos (Recompensa: +120 XP + 4 Cristales de Maná)", "color": "white"}),
        f"execute if score #quest sr_quest_id matches 2 run " + tellraw("@s", {"text": "Reto actual: Minen 30 bloques de piedra/minerales (Recompensa: +120 XP + 4 Cristales de Maná)", "color": "white"}),
        f"execute if score #quest sr_quest_id matches 3 run " + tellraw("@s", {"text": "Reto actual: Exploren 400 bloques de distancia (Recompensa: +120 XP + 4 Cristales de Maná)", "color": "white"}),
        f"execute if score #quest sr_quest_id matches 4 run " + tellraw("@s", {"text": "Reto actual: Lancen 5 hechizos mágicos (Recompensa: +120 XP + 4 Cristales de Maná)", "color": "white"}),
        f"execute if score #quest sr_quest_id matches 5 run " + tellraw("@s", {"text": "Reto actual: Usen el Anillo o envíen una Carta de Amor 2 veces (Recompensa: +120 XP + 4 Cristales)", "color": "white"}),
        f"execute if score #quest sr_quest_id matches 6 run " + tellraw("@s", {"text": "Reto actual: Disfruten 2 Comidas Cozy o Pociones de Maná (Recompensa: +120 XP + 4 Cristales)", "color": "white"}),
        tellraw(
            "@s",
            [
                {"text": "Progreso compartido: ", "color": "gray"},
                {"score": {"name": "#quest", "objective": "sr_quest_prog"}, "color": "green", "bold": True},
                {"text": " / ", "color": "dark_gray"},
                {"score": {"name": "#quest", "objective": "sr_quest_goal"}, "color": "gold", "bold": True},
                {"text": "  ", "color": "gray"},
                tr_btn("[🔄 Cambiar Reto]", "yellow", 505, "Genera otro reto aleatorio"),
            ],
        ),
        tellraw("@s", [tr_btn("« Volver al Menú", "yellow", 1, "Volver al Hub principal")]),
    ]
    w_text(FN / "ui/quests.mcfunction", "\n".join(q_lines))

    # 7. Guide
    g_lines = [
        tellraw("@s", {"text": "══════ 📖 GUÍA RÁPIDA SOULBOUND RPG ══════", "color": "white", "bold": True}),
        tellraw("@s", {"text": "• Menú rápido: /trigger sr_menu  o  Shift con el Grimorio RPG", "color": "yellow"}),
        tellraw("@s", {"text": "• Lanzar hechizo equipado: Shift con la Varita Arcana / Bastón / Daga", "color": "aqua"}),
        tellraw("@s", {"text": "• Teletransporte a tu pareja: Shift con el Anillo de Vínculo", "color": "light_purple"}),
        tellraw("@s", {"text": "• Bolsa Compartida: pon un ítem en mano izquierda + Shift con la Bolsa", "color": "gold"}),
        tellraw("@s", {"text": "• Combo Dúo: Arco Lunar marca enemigos → Espada Solar detona daño extra", "color": "red"}),
        tellraw("@s", {"text": "• Comidas Cozy: come Café, Pastel de Fresa, Ramen o Chocolate para buffs RPG", "color": "green"}),
        tellraw("@s", [tr_btn("[Recibir Kit Inicial]", "aqua", 9, "Entregar objetos básicos"), {"text": "  "}, tr_btn("« Volver", "yellow", 1, "Volver al Hub")]),
    ]
    w_text(FN / "ui/guide.mcfunction", "\n".join(g_lines))


def build_classes() -> None:
    # Recalculate max_health, armor, mana_max based on class + skills
    recalc = [
        "# Recompute player stats from class + skills",
        "scoreboard players set @s sr_mana_max 100",
        "execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana_max 60",
        "execute if score @s sr_class matches 3 run scoreboard players add @s sr_mana_max 20",
        "execute if score @s sr_class matches 7 run scoreboard players add @s sr_mana_max 30",
        "execute if score @s sr_class matches 8 run scoreboard players add @s sr_mana_max 25",
        "execute if score @s sr_sk_m1 matches 1.. run scoreboard players add @s sr_mana_max 40",
        # Max health (base 20 + Warrior 6 / Paladin 4 + Vitality skill 8)
        "scoreboard players set @s sr_tmp 20",
        "execute if score @s sr_class matches 1 run scoreboard players add @s sr_tmp 6",
        "execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4",
        "execute if score @s sr_sk_e1 matches 1.. run scoreboard players add @s sr_tmp 8",
        "execute if score @s sr_tmp matches 20 run attribute @s minecraft:max_health base set 20",
        "execute if score @s sr_tmp matches 24 run attribute @s minecraft:max_health base set 24",
        "execute if score @s sr_tmp matches 26 run attribute @s minecraft:max_health base set 26",
        "execute if score @s sr_tmp matches 28 run attribute @s minecraft:max_health base set 28",
        "execute if score @s sr_tmp matches 32 run attribute @s minecraft:max_health base set 32",
        "execute if score @s sr_tmp matches 34 run attribute @s minecraft:max_health base set 34",
        # Armor (base 0 + Paladin 4 + Iron Skin 4)
        "scoreboard players set @s sr_tmp 0",
        "execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4",
        "execute if score @s sr_sk_c2 matches 1.. run scoreboard players add @s sr_tmp 4",
        "execute if score @s sr_tmp matches 0 run attribute @s minecraft:armor base set 0",
        "execute if score @s sr_tmp matches 4 run attribute @s minecraft:armor base set 4",
        "execute if score @s sr_tmp matches 8 run attribute @s minecraft:armor base set 8",
        # Clamp mana
        "execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max",
    ]
    w_text(FN / "rpg/recalc_stats.mcfunction", "\n".join(recalc))

    class_weapons = {
        1: f"{NS}:sun_blade",
        2: f"{NS}:arcane_wand",
        3: f"{NS}:healing_charm",
        4: f"{NS}:moon_bow",
        5: f"{NS}:shadow_dagger",
        6: f"{NS}:sun_blade",
        7: f"{NS}:frost_staff",
        8: f"{NS}:arcane_wand",
    }
    for cid, name, color, _, desc, sig_spell, emblem in CLASSES:
        lines = [
            f"scoreboard players set @s sr_class {cid}",
            f"scoreboard players set @s sr_spell_slot {sig_spell}",
            f"function {NS}:rpg/recalc_stats",
            "scoreboard players operation @s sr_mana = @s sr_mana_max",
            f"execute unless tag @s sr_got_c{cid} run give @s {NS}:{emblem} 1",
            f"execute unless tag @s sr_got_c{cid} run give @s {class_weapons[cid]} 1",
            f"tag @s add sr_got_c{cid}",
            "particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25",
            "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1",
            tellraw(
                "@s",
                [
                    {"text": f"⚔ ¡Ahora eres {name}! ", "color": color, "bold": True},
                    {"text": desc, "color": "white"},
                ],
            ),
        ]
        # Note: `execute unless tag` isn't valid — use `execute if entity @s[tag=!sr_got_c{cid}]`!
        fixed = []
        for ln in lines:
            fixed.append(ln.replace(f"unless tag @s sr_got_c{cid}", f"if entity @s[tag=!sr_got_c{cid}]"))
        w_text(FN / f"classes/select_{cid}.mcfunction", "\n".join(fixed))


def build_skills() -> None:
    for idx, suf, br, tier, name, desc, prereq in SKILLS:
        obj = f"sr_{suf}"
        lines = [
            f"# Unlock skill {idx}: {name}",
            f"execute if score @s {obj} matches 1.. run " + tellraw("@s", {"text": f"✔ Ya tienes desbloqueado {name}.", "color": "yellow"}),
            f"execute if score @s {obj} matches 1.. run return 0",
        ]
        if prereq:
            lines += [
                f"execute unless score @s sr_{prereq} matches 1.. run "
                + tellraw("@s", {"text": f"✖ Necesitas desbloquear el nivel {tier - 1} de la rama {br} primero.", "color": "red"}),
                f"execute unless score @s sr_{prereq} matches 1.. run return 0",
            ]
        lines += [
            "execute unless score @s sr_sp matches 1.. run " + tellraw("@s", {"text": "✖ No tienes Puntos de Habilidad (SP). ¡Sube de nivel para ganar SP!", "color": "red"}),
            "execute unless score @s sr_sp matches 1.. run return 0",
            "scoreboard players remove @s sr_sp 1",
            f"scoreboard players set @s {obj} 1",
            f"function {NS}:rpg/recalc_stats",
            "particle minecraft:enchant ~ ~1 ~ 0.6 0.8 0.6 0.5 30",
            "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3",
            tellraw("@s", [{"text": f"🌳 ¡Habilidad desbloqueada: {name}! ", "color": "green", "bold": True}, {"text": desc, "color": "white"}]),
        ]
        # Auto-equip epic spells when unlocked
        if idx in (17, 18, 19, 20):
            spell_id = idx - 6  # 17->11, 18->12, 19->13, 20->14
            lines.append(f"scoreboard players set @s sr_spell_slot {spell_id}")
        w_text(FN / f"skills/unlock_{idx}.mcfunction", "\n".join(lines))


def build_spells() -> None:
    # Individual spell effects (only run after mana & cooldown check succeeds)
    spell_bodies: dict[str, list[str]] = {
        "dash": [
            "effect give @s minecraft:speed 4 3 true",
            "effect give @s minecraft:jump_boost 3 1 true",
            "particle minecraft:cloud ~ ~0.5 ~ 0.4 0.2 0.4 0.1 20",
            "playsound minecraft:entity.breeze.wind_burst player @a[distance=..16] ~ ~ ~ 0.8 1.2",
            tellraw("@s", {"text": "💨 ¡Impulso Arcano!", "color": "aqua"}),
        ],
        "sunflash": [
            "effect give @s minecraft:night_vision 45 0 true",
            "effect give @a[tag=sr_partner,distance=..25] minecraft:night_vision 45 0 true",
            "effect give @e[type=!minecraft:player,distance=..16] minecraft:glowing 12 0 true",
            "particle minecraft:end_rod ~ ~1.5 ~ 1.5 1.0 1.5 0.05 35",
            "playsound minecraft:block.amethyst_block.chime player @a[distance=..16] ~ ~ ~ 1 1.2",
            tellraw("@s", {"text": "☀ ¡Destello Solar ilumina los alrededores!", "color": "yellow"}),
        ],
        "warcry": [
            "effect give @s minecraft:strength 12 1 true",
            "effect give @s minecraft:absorption 12 1 true",
            "effect give @a[tag=sr_partner,distance=..20] minecraft:strength 12 0 true",
            "effect give @a[tag=sr_partner,distance=..20] minecraft:absorption 12 1 true",
            "effect give @e[type=!minecraft:player,distance=..8] minecraft:weakness 6 0 true",
            "particle minecraft:angry_villager ~ ~1.2 ~ 1.5 0.6 1.5 0.1 20",
            "playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.7 1.1",
            tellraw("@s", {"text": "⚔ ¡Grito de Guerra potencia al equipo!", "color": "red", "bold": True}),
        ],
        "fireball": [
            "execute anchored eyes positioned ^ ^ ^2 run particle minecraft:flame ~ ~ ~ 0.4 0.4 0.4 0.08 30",
            "execute anchored eyes positioned ^ ^ ^4 run particle minecraft:explosion ~ ~ ~ 0.5 0.5 0.5 0.1 5",
            "execute anchored eyes positioned ^ ^ ^4 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..4.5] run damage @s 8 minecraft:on_fire",
            "execute anchored eyes positioned ^ ^ ^4 run effect give @e[type=!minecraft:player,distance=..4.5] minecraft:slowness 3 1 true",
            "playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 1 0.9",
            tellraw("@s", {"text": "🔥 ¡Bola de Fuego Arcana!", "color": "gold", "bold": True}),
        ],
        "heal_light": [
            "effect give @s minecraft:instant_health 1 1 true",
            "effect give @s minecraft:regeneration 8 1 true",
            "effect clear @s minecraft:poison",
            "effect clear @s minecraft:wither",
            "effect give @a[tag=sr_partner,distance=..25] minecraft:instant_health 1 1 true",
            "effect give @a[tag=sr_partner,distance=..25] minecraft:regeneration 8 1 true",
            "effect clear @a[tag=sr_partner,distance=..25] minecraft:poison",
            "effect clear @a[tag=sr_partner,distance=..25] minecraft:wither",
            "particle minecraft:heart ~ ~1.5 ~ 1.2 0.8 1.2 0.1 20",
            "execute at @a[tag=sr_partner,distance=..25] run particle minecraft:heart ~ ~1.5 ~ 0.8 0.8 0.8 0.1 16",
            "playsound minecraft:block.beacon.power_select player @a[distance=..25] ~ ~ ~ 0.8 1.4",
            tellraw("@s", {"text": "💚 ¡Luz Curativa sana a ambos!", "color": "green", "bold": True}),
        ],
        "arrow_rain": [
            "execute anchored eyes positioned ^ ^ ^6 run particle minecraft:crit ~ ~2 ~ 2.5 1.0 2.5 0.2 45",
            "execute anchored eyes positioned ^ ^ ^6 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..5.5] run damage @s 7 minecraft:magic",
            "execute anchored eyes positioned ^ ^ ^6 run effect give @e[type=!minecraft:player,distance=..5.5] minecraft:glowing 8 0 true",
            "execute anchored eyes positioned ^ ^ ^6 run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..5.5] add sr_moon_mark",
            "playsound minecraft:entity.arrow.shoot player @a[distance=..20] ~ ~ ~ 1 1.2",
            tellraw("@s", {"text": "🏹 ¡Lluvia de Flechas marca y atraviesa enemigos!", "color": "green"}),
        ],
        "shadow_step": [
            "effect give @s minecraft:invisibility 6 0 true",
            "effect give @s minecraft:speed 6 2 true",
            "effect give @s minecraft:strength 6 1 true",
            "particle minecraft:squid_ink ~ ~1 ~ 0.5 0.8 0.5 0.05 25",
            "playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.8 1.4",
            tellraw("@s", {"text": "🗡 ¡Paso Sombrío activado!", "color": "dark_purple", "bold": True}),
        ],
        "holy_aegis": [
            "effect give @s minecraft:resistance 10 1 true",
            "effect give @s minecraft:absorption 15 2 true",
            "effect give @a[tag=sr_partner,distance=..25] minecraft:resistance 10 1 true",
            "effect give @a[tag=sr_partner,distance=..25] minecraft:absorption 15 2 true",
            "execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..5] run damage @s 4 minecraft:magic",
            "particle minecraft:totem_of_undying ~ ~1 ~ 1.5 1.0 1.5 0.15 35",
            "playsound minecraft:item.shield.block player @a[distance=..25] ~ ~ ~ 1 0.8",
            tellraw("@s", {"text": "🛡 ¡Égida Sagrada protege a la pareja!", "color": "gold", "bold": True}),
        ],
        "soul_harvest": [
            "execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..7] run damage @s 6 minecraft:wither",
            "effect give @e[type=!minecraft:player,distance=..7] minecraft:wither 5 1 true",
            "effect give @s minecraft:regeneration 5 1 true",
            "particle minecraft:soul ~ ~1 ~ 2.0 0.8 2.0 0.08 35",
            "playsound minecraft:particle.soul_escape player @a[distance=..20] ~ ~ ~ 1 0.8",
            tellraw("@s", {"text": "💀 ¡Cosecha de Almas drena a tus enemigos!", "color": "dark_aqua", "bold": True}),
        ],
        "star_melody": [
            "effect give @s minecraft:speed 15 1 true",
            "effect give @s minecraft:haste 15 1 true",
            "effect give @s minecraft:regeneration 10 0 true",
            "effect give @a[tag=sr_partner,distance=..35] minecraft:speed 15 1 true",
            "effect give @a[tag=sr_partner,distance=..35] minecraft:haste 15 1 true",
            "effect give @a[tag=sr_partner,distance=..35] minecraft:regeneration 10 0 true",
            "scoreboard players add @a[tag=sr_partner,distance=..35] sr_mana 25",
            "particle minecraft:note ~ ~1.8 ~ 1.5 0.8 1.5 0.5 25",
            "playsound minecraft:block.note_block.chime player @a[distance=..35] ~ ~ ~ 1 1.2",
            tellraw("@s", {"text": "🎵 ¡Melodía Estelar armoniza a ambos!", "color": "light_purple", "bold": True}),
        ],
        "storm": [
            "execute at @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:villager,type=!minecraft:cat,type=!minecraft:wolf,distance=..10,limit=4,sort=nearest] run summon minecraft:lightning_bolt ~ ~ ~",
            "particle minecraft:electric_spark ~ ~1.5 ~ 2.5 1.0 2.5 0.2 40",
            "playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..25] ~ ~ ~ 0.7 1.1",
            tellraw("@s", {"text": "⚡ ¡Tormenta de Rayos desatada!", "color": "yellow", "bold": True}),
        ],
        "frost_nova": [
            "execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..8] run damage @s 6 minecraft:freeze",
            "effect give @e[type=!minecraft:player,distance=..8] minecraft:slowness 8 3 true",
            "effect give @e[type=!minecraft:player,distance=..8] minecraft:weakness 8 1 true",
            "particle minecraft:snowflake ~ ~1 ~ 3.0 0.8 3.0 0.05 60",
            "playsound minecraft:block.glass.break player @a[distance=..20] ~ ~ ~ 0.9 1.5",
            tellraw("@s", {"text": "❄ ¡Nova de Hielo congela a los enemigos!", "color": "aqua", "bold": True}),
        ],
        "meteor_leap": [
            "effect give @s minecraft:levitation 1 12 true",
            "effect give @s minecraft:slow_falling 6 0 true",
            "effect give @s minecraft:resistance 5 2 true",
            "execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..6] run damage @s 9 minecraft:explosion",
            "particle minecraft:explosion_emitter ~ ~0.5 ~ 1.0 0.5 1.0 0.1 2",
            "particle minecraft:flame ~ ~0.5 ~ 2.5 0.6 2.5 0.15 45",
            "playsound minecraft:entity.generic.explode player @a[distance=..25] ~ ~ ~ 0.8 1.0",
            tellraw("@s", {"text": "☄ ¡Salto Meteórico!", "color": "gold", "bold": True}),
        ],
        "dual_phoenix": [
            "effect give @s minecraft:instant_health 1 3 true",
            "effect give @s minecraft:absorption 20 3 true",
            "effect give @s minecraft:fire_resistance 30 0 true",
            "effect give @s minecraft:strength 15 1 true",
            "effect give @a[tag=sr_partner] minecraft:instant_health 1 3 true",
            "effect give @a[tag=sr_partner] minecraft:absorption 20 3 true",
            "effect give @a[tag=sr_partner] minecraft:fire_resistance 30 0 true",
            "effect give @a[tag=sr_partner] minecraft:strength 15 1 true",
            "scoreboard players set @a[tag=sr_partner] sr_downed 0",
            "execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..9] run damage @s 12 minecraft:on_fire",
            "particle minecraft:flame ~ ~1.2 ~ 2.5 1.2 2.5 0.2 80",
            "particle minecraft:heart ~ ~1.8 ~ 1.5 1.0 1.5 0.1 25",
            "playsound minecraft:entity.ender_dragon.growl player @a ~ ~ ~ 0.6 1.3",
            tellraw("@a", {"text": "🔥♥ ¡FÉNIX DUAL ACTIVADO! Renacimiento y fuego sagrado para la pareja.", "color": "gold", "bold": True}),
        ],
    }

    for sid, fn_name, display, cost, cd_ticks, req_desc, req_cond in SPELLS:
        lines = [f"# Cast spell {sid}: {display}"]
        if req_cond:
            lines += [
                f"execute unless {req_cond.removeprefix('if ')} run "
                + tellraw("@s", {"text": f"✖ Necesitas ({req_desc}) para usar {display}.", "color": "red"}),
                f"execute unless {req_cond.removeprefix('if ')} run return 0",
            ]
        lines += [
            "execute if score @s sr_cd_spell matches 1.. run "
            + tellraw("@s", {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}),
            "execute if score @s sr_cd_spell matches 1.. run return 0",
            # Apply -25% mana cost if sk_m3 unlocked
            f"scoreboard players set @s sr_cost {cost}",
            f"execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost {max(5, int(cost * 0.75))}",
            "execute if score @s sr_mana < @s sr_cost run "
            + tellraw("@s", {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}),
            "execute if score @s sr_mana < @s sr_cost run return 0",
            "scoreboard players operation @s sr_mana -= @s sr_cost",
            # Apply -30% cooldown if sk_m4 unlocked
            f"scoreboard players set @s sr_cd_spell {cd_ticks}",
            f"execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell {max(20, int(cd_ticks * 0.7))}",
            # Grant RPG XP and quest progress for casting
            "scoreboard players add @s sr_xp 8",
            "execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1",
        ] + spell_bodies[fn_name]
        w_text(FN / f"spells/cast_{sid}.mcfunction", "\n".join(lines))

    # Dispatcher for equipped wand spell
    dispatch = ["# Cast currently equipped spell in sr_spell_slot"]
    for sid, *_ in SPELLS:
        dispatch.append(f"execute if score @s sr_spell_slot matches {sid} run function {NS}:spells/cast_{sid}")
    w_text(FN / "spells/cast_equipped.mcfunction", "\n".join(dispatch))


def build_duo_systems() -> None:
    # 1. Link Couple
    w_text(
        FN / "duo/link.mcfunction",
        "\n".join(
            [
                "tag @s add sr_partner",
                "tag @a[distance=..64,limit=1,sort=nearest,tag=!sr_partner] add sr_partner",
                "particle minecraft:heart ~ ~1.5 ~ 1.0 0.8 1.0 0.1 25",
                "playsound minecraft:entity.player.levelup player @a[tag=sr_partner] ~ ~ ~ 0.9 1.3",
                tellraw("@a[tag=sr_partner]", {"text": "♥ ¡Vínculo Soulbound activado! Ahora comparten Aura, Anillo TP, Rescate, Bolsa y Retos.", "color": "light_purple", "bold": True}),
            ]
        ),
    )

    # 2. Soul Ring TP
    w_text(
        FN / "duo/ring_tp.mcfunction",
        "\n".join(
            [
                "tag @s add sr_partner",
                "execute if score @s sr_cd_ring matches 1.. run " + tellraw("@s", {"text": "⏳ El Anillo de Vínculo se está recargando...", "color": "light_purple"}),
                "execute if score @s sr_cd_ring matches 1.. run return 0",
                "tag @s add sr_tp_self",
                "execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run " + tellraw("@s", {"text": "♥ No se encontró a tu pareja conectada. Vincula a ambos primero en el Menú Pareja.", "color": "red"}),
                "execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run tag @s remove sr_tp_self",
                "execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run return 0",
                "particle minecraft:heart ~ ~1 ~ 0.6 0.8 0.6 0.1 20",
                "tp @s @a[tag=sr_partner,tag=!sr_tp_self,limit=1]",
                "tag @s remove sr_tp_self",
                "particle minecraft:heart ~ ~1.2 ~ 0.8 0.8 0.8 0.1 30",
                "playsound minecraft:entity.enderman.teleport player @a[distance=..12] ~ ~ ~ 1 1.2",
                "scoreboard players set @s sr_cd_ring 600",
                "execute if score @s sr_sk_d2 matches 1.. run scoreboard players set @s sr_cd_ring 300",
                "execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1",
                tellraw("@a[tag=sr_partner]", {"text": "💍♥ ¡Teletransporte de Vínculo completado!", "color": "light_purple"}),
            ]
        ),
    )

    # 3. Shared Duo Pouch (stores/retrieves offhand item via global data storage — works cross-distance!)
    w_text(
        FN / "duo/pouch_use.mcfunction",
        "\n".join(
            [
                "execute if score @s sr_cd_pouch matches 1.. run return 0",
                "scoreboard players set @s sr_cd_pouch 20",
                # Check if player holds an item in offhand -> deposit (unless pouch already full)
                "execute if items entity @s weapon.offhand * if data storage soulbound_rpg:duo pouch.id run "
                + tellraw("@s", {"text": "🎒 La Bolsa Compartida ya tiene un objeto guardado. Vacía tu mano izquierda para sacarlo primero.", "color": "yellow"}),
                "execute if items entity @s weapon.offhand * if data storage soulbound_rpg:duo pouch.id run return 0",
                "execute if items entity @s weapon.offhand * run data modify storage soulbound_rpg:duo pouch set from entity @s Inventory[{Slot:-106b}]",
                "execute if items entity @s weapon.offhand * run item replace entity @s weapon.offhand with minecraft:air",
                "execute if items entity @s weapon.offhand * run playsound minecraft:item.bundle.insert player @s ~ ~ ~ 1 1.1",
                # Wait: after replacing offhand with air, check using temp tag so we know we deposited!
            ]
        ),
    )
    # Clean deposit/withdraw using explicit tag so there's zero ambiguity:
    w_text(
        FN / "duo/pouch_use.mcfunction",
        "\n".join(
            [
                "execute if score @s sr_cd_pouch matches 1.. run return 0",
                "scoreboard players set @s sr_cd_pouch 20",
                "tag @s remove sr_pouch_done",
                # Case A: offhand has item AND pouch empty -> deposit
                "execute if items entity @s weapon.offhand * unless data storage soulbound_rpg:duo pouch.id run function soulbound_rpg:duo/pouch_deposit",
                # Case B: offhand empty AND pouch has item -> withdraw
                "execute if entity @s[tag=!sr_pouch_done] unless items entity @s weapon.offhand * if data storage soulbound_rpg:duo pouch.id run function soulbound_rpg:duo/pouch_withdraw",
                # Case C: offhand has item AND pouch full
                "execute if entity @s[tag=!sr_pouch_done] if items entity @s weapon.offhand * if data storage soulbound_rpg:duo pouch.id run "
                + tellraw("@s", {"text": "🎒 La Bolsa ya guarda un objeto. Vacía tu mano izquierda para retirarlo.", "color": "yellow"}),
                # Case D: both empty
                "execute if entity @s[tag=!sr_pouch_done] unless items entity @s weapon.offhand * unless data storage soulbound_rpg:duo pouch.id run "
                + tellraw("@s", {"text": "🎒 Bolsa vacía. Pon un objeto en tu mano izquierda (tecla F) y vuelve a usar la Bolsa para guardarlo.", "color": "gray"}),
                "tag @s remove sr_pouch_done",
            ]
        ),
    )
    w_text(
        FN / "duo/pouch_deposit.mcfunction",
        "\n".join(
            [
                "data modify storage soulbound_rpg:duo pouch set from entity @s Inventory[{Slot:-106b}]",
                "item replace entity @s weapon.offhand with minecraft:air",
                "playsound minecraft:item.bundle.insert player @s ~ ~ ~ 1 1.1",
                "particle minecraft:happy_villager ~ ~1 ~ 0.4 0.4 0.4 0.05 10",
                "tag @s add sr_pouch_done",
                tellraw("@a[tag=sr_partner]", {"text": "🎒♥ Se guardó un objeto en la Bolsa Compartida de pareja.", "color": "gold"}),
            ]
        ),
    )
    w_text(
        FN / "duo/pouch_withdraw.mcfunction",
        "\n".join(
            [
                "summon minecraft:item ~ ~0.6 ~ {PickupDelay:0s,Item:{id:\"minecraft:stone\",count:1},Tags:[\"sr_pouch_drop\"]}",
                "data modify entity @e[type=minecraft:item,tag=sr_pouch_drop,limit=1,sort=nearest] Item set from storage soulbound_rpg:duo pouch",
                "tag @e[type=minecraft:item,tag=sr_pouch_drop] remove sr_pouch_drop",
                "data remove storage soulbound_rpg:duo pouch",
                "playsound minecraft:item.bundle.remove_one player @s ~ ~ ~ 1 1.1",
                "particle minecraft:heart ~ ~1 ~ 0.4 0.4 0.4 0.05 8",
                "tag @s add sr_pouch_done",
                tellraw("@s", {"text": "🎒 ¡Objeto retirado de la Bolsa Compartida!", "color": "green"}),
            ]
        ),
    )

    # 4. Love Letters
    w_text(
        FN / "duo/love_letter.mcfunction",
        "\n".join(
            [
                "scoreboard players add #global sr_letter_idx 1",
                "execute if score #global sr_letter_idx matches 7.. run scoreboard players set #global sr_letter_idx 1",
                "particle minecraft:heart ~ ~1.5 ~ 0.8 0.8 0.8 0.1 18",
                "playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 1 1.3",
                "execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1",
                "execute if score #global sr_letter_idx matches 1 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Contigo hasta el End y de regreso ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 2 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Eres mi diamante favorito en todo este mundo ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 3 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«¿Construimos nuestra casita y tomamos cafecito? ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 4 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Siempre te voy a revivir si cae un Creeper ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 5 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Mejor dúo RPG de la historia ♥»", "color": "white"}]),
                "execute if score #global sr_letter_idx matches 6 run " + tellraw("@a", [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": True}, {"text": "«Te quiero más que a una pila entera de Netherite ♥»", "color": "white"}]),
            ]
        ),
    )

    # 5. Daily Couple Quests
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
                "execute if score #quest sr_quest_id matches 4 run scoreboard players set #quest sr_quest_goal 5",
                "execute if score #quest sr_quest_id matches 5 run scoreboard players set #quest sr_quest_goal 2",
                "execute if score #quest sr_quest_id matches 6 run scoreboard players set #quest sr_quest_goal 2",
                tellraw("@a", [{"text": "📜 ¡Nuevo Reto en Pareja disponible! ", "color": "gold", "bold": True}, tr_btn("[Ver Reto]", "yellow", 6, "Abrir ventana de Reto Diario")]),
            ]
        ),
    )
    w_text(
        FN / "duo/quest_complete.mcfunction",
        "\n".join(
            [
                "scoreboard players add @a sr_xp 120",
                f"give @a {NS}:mana_crystal 4",
                "playsound minecraft:ui.toast.challenge_complete player @a ~ ~ ~ 1 1.1",
                "execute at @a run particle minecraft:happy_villager ~ ~1.5 ~ 0.8 0.8 0.8 0.2 25",
                tellraw("@a", {"text": "🎉♥ ¡RETO DE PAREJA COMPLETADO! +120 XP RPG y +4 Cristales de Maná para ambos.", "color": "gold", "bold": True}),
                f"function {NS}:duo/quest_next",
            ]
        ),
    )

    # 6. Downed & Revive Rescue System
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
                "particle minecraft:damage_indicator ~ ~1 ~ 0.6 0.6 0.6 0.1 20",
                tellraw("@a", [{"text": "🆘 ¡ALERTA DE RESCATE! ", "color": "red", "bold": True}, {"selector": "@s", "color": "yellow"}, {"text": " está derribado (20s). ¡Acércate a menos de 3.5 bloques para revivirlo!", "color": "white"}]),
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
                # Check if rescuer has Guardian Angel skill
                "execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:instant_health 1 4 true",
                "execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:absorption 20 2 true",
                "particle minecraft:heart ~ ~1.2 ~ 1.0 1.0 1.0 0.1 35",
                "playsound minecraft:item.totem.use player @a[distance=..16] ~ ~ ~ 0.7 1.2",
                "scoreboard players add @a[tag=sr_partner,distance=0.1..4] sr_xp 35",
                tellraw("@a", [{"text": "♥ ¡RESCATE COMPLETADO! ", "color": "light_purple", "bold": True}, {"selector": "@s", "color": "green"}, {"text": " fue revivido por su pareja (+35 XP).", "color": "white"}]),
            ]
        ),
    )


def build_items_and_food() -> None:
    # Cozy food consumption detector (tracks held food count decreasing while eating/drinking)
    w_text(
        FN / "items/check_food.mcfunction",
        "\n".join(
            [
                "# Detect eating cozy foods & mana elixir by tracking stack count drop in mainhand",
                "scoreboard players set @s sr_tmp 0",
                f"execute if predicate {NS}:hold_cozy_coffee run scoreboard players set @s sr_tmp 1",
                f"execute if predicate {NS}:hold_strawberry_cake run scoreboard players set @s sr_tmp 2",
                f"execute if predicate {NS}:hold_spicy_ramen run scoreboard players set @s sr_tmp 3",
                f"execute if predicate {NS}:hold_hot_chocolate run scoreboard players set @s sr_tmp 4",
                f"execute if predicate {NS}:hold_mana_potion run scoreboard players set @s sr_tmp 5",
                "execute store result score @s sr_slot run data get entity @s SelectedItemSlot",
                "execute store result score @s sr_food_cnt run data get entity @s SelectedItem.count",
                "execute if score @s sr_tmp matches 0 run scoreboard players set @s sr_food_cnt 0",
                # Trigger only if still on the exact same hotbar slot and didn't just drop an item
                "execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={Age:0s}] if score @s sr_tmp = @s sr_food_kind if score @s sr_food_cnt < @s sr_food_prev run function soulbound_rpg:items/apply_food",
                "execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={Age:0s}] if score @s sr_tmp matches 0 if score @s sr_food_prev matches 1 unless items entity @s weapon.mainhand * run function soulbound_rpg:items/apply_food",
                "execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={Age:0s}] if score @s sr_tmp matches 0 if score @s sr_food_prev matches 1 if items entity @s weapon.mainhand minecraft:glass_bottle run function soulbound_rpg:items/apply_food",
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
                "scoreboard players add @s sr_xp 12",
                # 1 = Coffee
                "execute if score @s sr_food_kind matches 1 run effect give @s minecraft:haste 90 1 true",
                "execute if score @s sr_food_kind matches 1 run effect give @s minecraft:speed 90 0 true",
                "execute if score @s sr_food_kind matches 1 run scoreboard players add @s sr_mana 30",
                "execute if score @s sr_food_kind matches 1 run " + tellraw("@s", {"text": "☕ ¡Café Especial! Prisa II, Velocidad y +30 Maná.", "color": "gold"}),
                # 2 = Strawberry Cake
                "execute if score @s sr_food_kind matches 2 run effect give @s minecraft:regeneration 25 1 true",
                "execute if score @s sr_food_kind matches 2 run effect give @s minecraft:absorption 90 1 true",
                "execute if score @s sr_food_kind matches 2 run particle minecraft:heart ~ ~1.5 ~ 0.5 0.5 0.5 0.1 10",
                "execute if score @s sr_food_kind matches 2 run " + tellraw("@s", {"text": "🍰 ¡Pastel de Fresa! Regeneración II y Absorción II.", "color": "light_purple"}),
                # 3 = Ramen
                "execute if score @s sr_food_kind matches 3 run effect give @s minecraft:strength 90 0 true",
                "execute if score @s sr_food_kind matches 3 run effect give @s minecraft:resistance 90 0 true",
                "execute if score @s sr_food_kind matches 3 run " + tellraw("@s", {"text": "🍜 ¡Ramen Caliente! Fuerza y Resistencia por 90s.", "color": "red"}),
                # 4 = Hot Chocolate
                "execute if score @s sr_food_kind matches 4 run effect give @s minecraft:regeneration 30 0 true",
                "execute if score @s sr_food_kind matches 4 run effect give @s minecraft:fire_resistance 90 0 true",
                "execute if score @s sr_food_kind matches 4 run scoreboard players add @s sr_mana 40",
                "execute if score @s sr_food_kind matches 4 run " + tellraw("@s", {"text": "🍫 ¡Chocolate Caliente! Calidez, Regeneración y +40 Maná.", "color": "gold"}),
                # 5 = Mana Elixir
                "execute if score @s sr_food_kind matches 5 run scoreboard players add @s sr_mana 70",
                "execute if score @s sr_food_kind matches 5 run particle minecraft:enchant ~ ~1 ~ 0.5 0.6 0.5 0.4 20",
                "execute if score @s sr_food_kind matches 5 run " + tellraw("@s", {"text": "🧪 ¡Poción de Maná! +70 Maná restaurado.", "color": "aqua"}),
                "execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max",
            ]
        ),
    )

    # Sneak-tap item actions (reliable trigger for all active items!)
    w_text(
        FN / "items/on_sneak_tap.mcfunction",
        "\n".join(
            [
                f"execute if predicate {NS}:hold_rpg_grimoire run function {NS}:ui/hub",
                f"execute if predicate {NS}:hold_soul_ring run function {NS}:duo/ring_tp",
                f"execute if predicate {NS}:hold_duo_pouch run function {NS}:duo/pouch_use",
                f"execute if predicate {NS}:hold_love_letter run function {NS}:duo/love_letter",
                f"execute if predicate {NS}:hold_arcane_wand run function {NS}:spells/cast_equipped",
                f"execute if predicate {NS}:hold_frost_staff run function {NS}:spells/cast_12",
                f"execute if predicate {NS}:hold_phoenix_feather run function {NS}:spells/cast_14",
                f"execute if predicate {NS}:hold_healing_charm run function {NS}:spells/cast_5",
                f"execute if predicate {NS}:hold_shadow_dagger run function {NS}:spells/cast_7",
                # Altar RPG interaction when sneaking on/next to altar_rpg
                f"execute if block ~ ~-1 ~ {NS}:altar_rpg run function {NS}:ui/classes",
                # Moon Bow manual mark when sneaking with bow
                f"execute if predicate {NS}:hold_moon_bow run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..18,limit=3,sort=nearest] add sr_moon_mark",
                f"execute if predicate {NS}:hold_moon_bow run effect give @e[tag=sr_moon_mark,distance=..18] minecraft:glowing 10 0 true",
            ]
        ),
    )


def build_rpg_loop_and_hud() -> None:
    # Level-up check
    w_text(
        FN / "rpg/check_levelup.mcfunction",
        "\n".join(
            [
                "execute unless score @s sr_xp >= @s sr_xp_next run return 0",
                "scoreboard players operation @s sr_xp -= @s sr_xp_next",
                "scoreboard players add @s sr_level 1",
                "scoreboard players add @s sr_sp 1",
                "scoreboard players add @s sr_xp_next 50",
                "scoreboard players operation @s sr_mana = @s sr_mana_max",
                "effect give @s minecraft:instant_health 1 1 true",
                "particle minecraft:totem_of_undying ~ ~1.2 ~ 0.8 1.0 0.8 0.15 40",
                "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.2",
                tellraw(
                    "@s",
                    [
                        {"text": "✦ ¡SUBISTE A NIVEL ", "color": "gold", "bold": True},
                        {"score": {"name": "@s", "objective": "sr_level"}, "color": "yellow", "bold": True},
                        {"text": "! (+1 SP) ", "color": "gold", "bold": True},
                        tr_btn("[Gastar SP en Árbol]", "green", 3, "Abrir Árbol de Habilidades"),
                    ],
                ),
            ]
        ),
    )

    # Actionbar HUD (runs once per second per player unless sr_hud_off=1)
    w_text(
        FN / "hud/show.mcfunction",
        "\n".join(
            [
                "execute if score @s sr_hud_off matches 1.. run return 0",
                "execute if score @s sr_downed matches 1.. run title @s actionbar [{\"text\":\"🆘 DERRIBADO — Espera a que tu pareja te rescate ♥\",\"color\":\"red\",\"bold\":true}]",
                "execute if score @s sr_downed matches 1.. run return 0",
                # Normal HUD (duo active vs solo)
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
                "{\"text\":\" | SP:\",\"color\":\"gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_sp\"},\"color\":\"yellow\"},"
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
                "{\"text\":\" | SP:\",\"color\":\"gray\"},"
                "{\"score\":{\"name\":\"@s\",\"objective\":\"sr_sp\"},\"color\":\"yellow\"}]",
            ]
        ),
    )

    # Trigger router (every clickable chat button & /trigger sr_menu)
    trig = [
        "# Handle /trigger sr_menu and /trigger sr_act",
        "execute if score @s sr_menu matches 1.. run function soulbound_rpg:ui/hub",
        "execute if score @s sr_menu matches 1.. run scoreboard players set @s sr_menu 0",
        "execute if score @s sr_act matches 1 run function soulbound_rpg:ui/hub",
        "execute if score @s sr_act matches 2 run function soulbound_rpg:ui/classes",
        "execute if score @s sr_act matches 3 run function soulbound_rpg:ui/skills",
        "execute if score @s sr_act matches 4 run function soulbound_rpg:ui/spells",
        "execute if score @s sr_act matches 5 run function soulbound_rpg:ui/duo",
        "execute if score @s sr_act matches 6 run function soulbound_rpg:ui/quests",
        "execute if score @s sr_act matches 7 run function soulbound_rpg:ui/guide",
        "execute if score @s sr_act matches 8 run function soulbound_rpg:hud/toggle",
        "execute if score @s sr_act matches 9 run function soulbound_rpg:rpg/give_kit",
        "execute if score @s sr_act matches 501 run function soulbound_rpg:duo/link",
        "execute if score @s sr_act matches 502 run function soulbound_rpg:duo/ring_tp",
        "execute if score @s sr_act matches 503 run function soulbound_rpg:duo/pouch_use",
        "execute if score @s sr_act matches 504 run function soulbound_rpg:duo/love_letter",
        "execute if score @s sr_act matches 505 run function soulbound_rpg:duo/quest_next",
    ]
    for cid, *_ in CLASSES:
        trig.append(f"execute if score @s sr_act matches {100 + cid} run function {NS}:classes/select_{cid}")
    for idx, *_ in SKILLS:
        trig.append(f"execute if score @s sr_act matches {200 + idx} run function {NS}:skills/unlock_{idx}")
    for sid, _, sname, *_ in SPELLS:
        trig.append(f"execute if score @s sr_act matches {300 + sid} run function {NS}:spells/cast_{sid}")
        trig.append(f"execute if score @s sr_act matches {400 + sid} run scoreboard players set @s sr_spell_slot {sid}")
        trig.append(
            f"execute if score @s sr_act matches {400 + sid} run "
            + tellraw("@s", {"text": f"🪄 Equipado en tu Varita Arcana: {sname} (Shift con Varita para lanzar)", "color": "gold"})
        )
    trig.append("scoreboard players set @s sr_act 0")
    w_text(FN / "trigger/handle.mcfunction", "\n".join(trig))

    w_text(
        FN / "hud/toggle.mcfunction",
        "\n".join(
            [
                "scoreboard players add @s sr_hud_off 1",
                "execute if score @s sr_hud_off matches 2.. run scoreboard players set @s sr_hud_off 0",
                "execute if score @s sr_hud_off matches 0 run " + tellraw("@s", {"text": "✔ HUD RPG activado.", "color": "green"}),
                "execute if score @s sr_hud_off matches 1 run " + tellraw("@s", {"text": "✖ HUD RPG oculto.", "color": "gray"}),
            ]
        ),
    )

    # Per-player tick (20Hz fast logic)
    player_tick = [
        "# Init new players",
        f"execute unless score @s sr_init matches 1.. run function {NS}:rpg/init_player",
        # Handle triggers
        f"execute if score @s sr_menu matches 1.. run function {NS}:trigger/handle",
        f"execute if score @s sr_act matches 1.. run function {NS}:trigger/handle",
        # Cooldowns
        "execute if score @s sr_cd_spell matches 1.. run scoreboard players remove @s sr_cd_spell 1",
        "execute if score @s sr_cd_ring matches 1.. run scoreboard players remove @s sr_cd_ring 1",
        "execute if score @s sr_cd_revive matches 1.. run scoreboard players remove @s sr_cd_revive 1",
        "execute if score @s sr_cd_pouch matches 1.. run scoreboard players remove @s sr_cd_pouch 1",
        "execute if score @s sr_cd_combo matches 1.. run scoreboard players remove @s sr_cd_combo 1",
        # Sneak edge trigger (tap Shift while holding active RPG/Duo items)
        f"execute if predicate {NS}:is_sneaking if score @s sr_sneak_prev matches 0 run function {NS}:items/on_sneak_tap",
        f"execute if predicate {NS}:is_sneaking run scoreboard players set @s sr_sneak_prev 1",
        f"execute unless predicate {NS}:is_sneaking run scoreboard players set @s sr_sneak_prev 0",
        # Slow falling passive when crouching while falling (skill e3)
        f"execute if score @s sr_sk_e3 matches 1.. if predicate {NS}:is_falling run effect give @s minecraft:slow_falling 2 0 true",
        # Cozy food & potion consumption check
        f"function {NS}:items/check_food",
        # Duo Combo Weapon detection: dealing damage with Solar Blade near Moon-marked mob!
        "execute if score @s sr_dmg > @s sr_dmg_prev run function soulbound_rpg:rpg/on_damage_dealt",
        "scoreboard players operation @s sr_dmg_prev = @s sr_dmg",
        # Kill tracking -> RPG XP, Necromancer lifesteal, Battle Fury, Quest progress
        "execute if score @s sr_kills > @s sr_kills_prev run function soulbound_rpg:rpg/on_mob_kill",
        "scoreboard players operation @s sr_kills_prev = @s sr_kills",
        # Downed / Revive rescue system
        "execute if score @s sr_downed matches 1.. run scoreboard players remove @s sr_downed 1",
        "execute if score @s sr_downed matches 1.. if entity @a[tag=sr_partner,distance=0.1..3.5] run function soulbound_rpg:duo/revive_now",
        "execute if entity @s[tag=sr_partner] if score @s sr_downed matches 0 if score @s sr_cd_revive matches 0 if score @s sr_hp matches 1..4 if entity @a[tag=sr_partner,distance=0.1..80] run function soulbound_rpg:duo/enter_downed",
    ]
    w_text(FN / "rpg/player_tick.mcfunction", "\n".join(player_tick))

    # On damage dealt (Duo Combo + XP)
    w_text(
        FN / "rpg/on_damage_dealt.mcfunction",
        "\n".join(
            [
                # Mark mobs when attacking with Moon Bow
                f"execute if predicate {NS}:hold_moon_bow run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..24,limit=1,sort=nearest] add sr_moon_mark",
                # Detonate Solar-Lunar Duo Combo if holding Sun Blade near a marked mob!
                f"execute if predicate {NS}:hold_sun_blade if score @s sr_cd_combo matches 0 if entity @e[tag=sr_moon_mark,distance=..5] run function {NS}:duo/trigger_combo",
            ]
        ),
    )
    w_text(
        FN / "duo/trigger_combo.mcfunction",
        "\n".join(
            [
                "scoreboard players set @s sr_cd_combo 30",
                "execute unless score @s sr_sk_c4 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 6 minecraft:magic",
                "execute if score @s sr_sk_c4 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 12 minecraft:magic",
                "execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:crit ~ ~1 ~ 0.6 0.6 0.6 0.2 25",
                "execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:heart ~ ~1.5 ~ 0.4 0.4 0.4 0.05 8",
                "tag @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] remove sr_moon_mark",
                "playsound minecraft:entity.player.attack.crit player @a[distance=..16] ~ ~ ~ 1 1.3",
                "scoreboard players add @s sr_xp 15",
                tellraw("@a[distance=..20]", {"text": "☀🌙 ¡COMBO SOLAR-LUNAR! Daño extra en pareja (+15 XP).", "color": "gold", "bold": True}),
            ]
        ),
    )

    # On mob kill
    w_text(
        FN / "rpg/on_mob_kill.mcfunction",
        "\n".join(
            [
                "scoreboard players add @s sr_xp 22",
                # Duo XP synergy (+40% -> +9 extra XP)
                "execute if score @s sr_near_duo matches 1 if score @s sr_sk_d4 matches 1.. run scoreboard players add @s sr_xp 9",
                # Necromancer lifesteal
                "execute if score @s sr_class matches 7 run effect give @s minecraft:regeneration 3 1 true",
                # Battle Fury skill
                "execute if score @s sr_sk_c3 matches 1.. run effect give @s minecraft:strength 5 1 true",
                "execute if score @s sr_sk_c3 matches 1.. run effect give @s minecraft:speed 5 0 true",
                # Daily quest 1 (kills)
                "execute if score #quest sr_quest_id matches 1 run scoreboard players add #quest sr_quest_prog 1",
                f"function {NS}:rpg/check_levelup",
            ]
        ),
    )

    # 1Hz (every 20 ticks) per-player loop: mana regen, passive buffs, duo proximity aura, mining/walking XP, HUD
    player_1hz = [
        "# Re-enable triggers for all players",
        "scoreboard players enable @s sr_menu",
        "scoreboard players enable @s sr_act",
        # Mana regeneration (base +3/s; Mage +3; Flow skill +2)
        "scoreboard players add @s sr_mana 3",
        "execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana 3",
        "execute if score @s sr_sk_m2 matches 1.. run scoreboard players add @s sr_mana 2",
        "execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max",
        # Class passive perks
        "execute if score @s sr_class matches 1 run effect give @s minecraft:resistance 3 0 true",
        "execute if score @s sr_class matches 4 run effect give @s minecraft:speed 3 0 true",
        f"execute if score @s sr_class matches 5 if predicate {NS}:is_sneaking run effect give @s minecraft:speed 2 1 true",
        # Skill passives
        "execute if score @s sr_sk_c1 matches 1.. run effect give @s minecraft:strength 3 0 true",
        f"execute if score @s sr_sk_e2 matches 1.. if predicate {NS}:hold_pickaxe run effect give @s minecraft:haste 3 1 true",
        "execute if score @s sr_sk_e3 matches 1.. run effect give @s minecraft:speed 3 0 true",
        "execute if score @s sr_sk_e4 matches 1.. run effect give @s minecraft:luck 3 0 true",
        "execute if score @s sr_sk_e4 matches 1.. run effect give @s minecraft:night_vision 12 0 true",
        # Duo Proximity Aura (20 blocks default, 35 if Bard)
        "scoreboard players set @s sr_near_duo 0",
        "execute if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,distance=0.1..20] run scoreboard players set @s sr_near_duo 1",
        "execute if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,scores={sr_class=8},distance=0.1..35] run scoreboard players set @s sr_near_duo 1",
        "execute if score @s sr_near_duo matches 1 run effect give @s minecraft:regeneration 3 0 true",
        "execute if score @s sr_near_duo matches 1 if score @s sr_sk_d1 matches 1.. run effect give @s minecraft:strength 3 0 true",
        # Mining XP & Quest 2
        "scoreboard players set @s sr_mine_tot 0",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_stone",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_deep",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_coal",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_iron",
        "scoreboard players operation @s sr_mine_tot += @s sr_mine_dia",
        "execute if score @s sr_mine_tot > @s sr_mine_prev run scoreboard players add @s sr_xp 6",
        "execute if score @s sr_mine_tot > @s sr_mine_prev if score #quest sr_quest_id matches 2 run scoreboard players add #quest sr_quest_prog 1",
        "scoreboard players operation @s sr_mine_prev = @s sr_mine_tot",
        # Exploration XP & Quest 3 (every 1000 cm = 10 blocks walked)
        "scoreboard players operation @s sr_tmp = @s sr_walk",
        "scoreboard players operation @s sr_tmp -= @s sr_walk_prev",
        "execute if score @s sr_tmp matches 1000.. run scoreboard players add @s sr_xp 4",
        "execute if score @s sr_tmp matches 1000.. if score #quest sr_quest_id matches 3 run scoreboard players add #quest sr_quest_prog 10",
        "execute if score @s sr_tmp matches 1000.. run scoreboard players operation @s sr_walk_prev = @s sr_walk",
        # Level-up check + HUD
        f"function {NS}:rpg/check_levelup",
        f"function {NS}:hud/show",
    ]
    w_text(FN / "rpg/player_1hz.mcfunction", "\n".join(player_1hz))

    # Main tick.mcfunction
    tick = [
        "# Soulbound RPG main tick (20Hz)",
        "scoreboard players add #global sr_tick20 1",
        f"execute as @a at @s run function {NS}:rpg/player_tick",
        f"execute if score #global sr_tick20 matches 20.. as @a at @s run function {NS}:rpg/player_1hz",
        "execute if score #global sr_tick20 matches 20.. if score #quest sr_quest_prog >= #quest sr_quest_goal run function soulbound_rpg:duo/quest_complete",
        "execute if score #global sr_tick20 matches 20.. run scoreboard players set #global sr_tick20 0",
    ]
    w_text(FN / "tick.mcfunction", "\n".join(tick))


def main() -> None:
    build_predicates()
    build_load_and_tags()
    build_player_init()
    build_ui_menus()
    build_classes()
    build_skills()
    build_spells()
    build_duo_systems()
    build_items_and_food()
    build_rpg_loop_and_hud()
    mc_count = len(list(FN.rglob("*.mcfunction")))
    pr_count = len(list(PRED.rglob("*.json")))
    print(f"Generated Datapack: {mc_count} functions, {pr_count} predicates in {DP}")


if __name__ == "__main__":
    main()
