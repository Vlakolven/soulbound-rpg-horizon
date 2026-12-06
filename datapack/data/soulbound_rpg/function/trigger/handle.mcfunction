execute if score @s sr_menu matches 1.. run function soulbound_rpg:ui/hub
execute if score @s sr_menu matches 1.. run scoreboard players set @s sr_menu 0
execute if score @s sr_act matches 1 run function soulbound_rpg:ui/hub
execute if score @s sr_act matches 2 run function soulbound_rpg:ui/classes
execute if score @s sr_act matches 3 run function soulbound_rpg:ui/skills_p1
execute if score @s sr_act matches 13 run function soulbound_rpg:ui/skills_p2
execute if score @s sr_act matches 4 run function soulbound_rpg:ui/spells_p1
execute if score @s sr_act matches 14 run function soulbound_rpg:ui/spells_p2
execute if score @s sr_act matches 15 run function soulbound_rpg:ui/spells_p3
execute if score @s sr_act matches 16 run function soulbound_rpg:ui/spells_p4
execute if score @s sr_act matches 5 run function soulbound_rpg:ui/duo
execute if score @s sr_act matches 6 run function soulbound_rpg:ui/quests
execute if score @s sr_act matches 7 run function soulbound_rpg:ui/guide
execute if score @s sr_act matches 8 run function soulbound_rpg:hud/toggle
execute if score @s sr_act matches 9 run function soulbound_rpg:rpg/give_kit
execute if score @s sr_act matches 10 run function soulbound_rpg:ui/stats
execute if score @s sr_act matches 11 run function soulbound_rpg:spells/cycle_slot
execute if score @s sr_act matches 12 run function soulbound_rpg:rpg/respec
execute if score @s sr_act matches 17 run function soulbound_rpg:rpg/give_guide_book
execute if score @s sr_act matches 21 run function soulbound_rpg:rpg/add_str
execute if score @s sr_act matches 22 run function soulbound_rpg:rpg/add_int
execute if score @s sr_act matches 23 run function soulbound_rpg:rpg/add_vit
execute if score @s sr_act matches 24 run function soulbound_rpg:rpg/add_agi
execute if score @s sr_act matches 501 run function soulbound_rpg:duo/link
execute if score @s sr_act matches 502 run function soulbound_rpg:duo/ring_tp
execute if score @s sr_act matches 503 run function soulbound_rpg:duo/pouch_use
execute if score @s sr_act matches 504 run function soulbound_rpg:duo/love_letter
execute if score @s sr_act matches 505 run function soulbound_rpg:duo/quest_next
execute if score @s sr_act matches 506 run function soulbound_rpg:cottage/build
execute if score @s sr_act matches 101 run function soulbound_rpg:classes/select_1
execute if score @s sr_act matches 102 run function soulbound_rpg:classes/select_2
execute if score @s sr_act matches 103 run function soulbound_rpg:classes/select_3
execute if score @s sr_act matches 104 run function soulbound_rpg:classes/select_4
execute if score @s sr_act matches 105 run function soulbound_rpg:classes/select_5
execute if score @s sr_act matches 106 run function soulbound_rpg:classes/select_6
execute if score @s sr_act matches 107 run function soulbound_rpg:classes/select_7
execute if score @s sr_act matches 108 run function soulbound_rpg:classes/select_8
execute if score @s sr_act matches 109 run function soulbound_rpg:classes/select_9
execute if score @s sr_act matches 110 run function soulbound_rpg:classes/select_10
execute if score @s sr_act matches 201 run function soulbound_rpg:skills/unlock_1
execute if score @s sr_act matches 202 run function soulbound_rpg:skills/unlock_2
execute if score @s sr_act matches 203 run function soulbound_rpg:skills/unlock_3
execute if score @s sr_act matches 204 run function soulbound_rpg:skills/unlock_4
execute if score @s sr_act matches 205 run function soulbound_rpg:skills/unlock_5
execute if score @s sr_act matches 206 run function soulbound_rpg:skills/unlock_6
execute if score @s sr_act matches 207 run function soulbound_rpg:skills/unlock_7
execute if score @s sr_act matches 208 run function soulbound_rpg:skills/unlock_8
execute if score @s sr_act matches 209 run function soulbound_rpg:skills/unlock_9
execute if score @s sr_act matches 210 run function soulbound_rpg:skills/unlock_10
execute if score @s sr_act matches 211 run function soulbound_rpg:skills/unlock_11
execute if score @s sr_act matches 212 run function soulbound_rpg:skills/unlock_12
execute if score @s sr_act matches 213 run function soulbound_rpg:skills/unlock_13
execute if score @s sr_act matches 214 run function soulbound_rpg:skills/unlock_14
execute if score @s sr_act matches 215 run function soulbound_rpg:skills/unlock_15
execute if score @s sr_act matches 216 run function soulbound_rpg:skills/unlock_16
execute if score @s sr_act matches 217 run function soulbound_rpg:skills/unlock_17
execute if score @s sr_act matches 218 run function soulbound_rpg:skills/unlock_18
execute if score @s sr_act matches 219 run function soulbound_rpg:skills/unlock_19
execute if score @s sr_act matches 220 run function soulbound_rpg:skills/unlock_20
execute if score @s sr_act matches 221 run function soulbound_rpg:skills/unlock_21
execute if score @s sr_act matches 222 run function soulbound_rpg:skills/unlock_22
execute if score @s sr_act matches 223 run function soulbound_rpg:skills/unlock_23
execute if score @s sr_act matches 224 run function soulbound_rpg:skills/unlock_24
execute if score @s sr_act matches 225 run function soulbound_rpg:skills/unlock_25
execute if score @s sr_act matches 226 run function soulbound_rpg:skills/unlock_26
execute if score @s sr_act matches 227 run function soulbound_rpg:skills/unlock_27
execute if score @s sr_act matches 228 run function soulbound_rpg:skills/unlock_28
execute if score @s sr_act matches 229 run function soulbound_rpg:skills/unlock_29
execute if score @s sr_act matches 230 run function soulbound_rpg:skills/unlock_30
execute if score @s sr_act matches 301 run function soulbound_rpg:spells/cast_1
execute if score @s sr_act matches 401 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 1
execute if score @s sr_act matches 401 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 1
execute if score @s sr_act matches 401 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 1
execute if score @s sr_act matches 401 run tellraw @s {"text": "🪄 Equipado en tu Varita: Impulso Arcano", "color": "gold"}
execute if score @s sr_act matches 302 run function soulbound_rpg:spells/cast_2
execute if score @s sr_act matches 402 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 2
execute if score @s sr_act matches 402 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 2
execute if score @s sr_act matches 402 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 2
execute if score @s sr_act matches 402 run tellraw @s {"text": "🪄 Equipado en tu Varita: Destello Solar", "color": "gold"}
execute if score @s sr_act matches 303 run function soulbound_rpg:spells/cast_3
execute if score @s sr_act matches 403 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 3
execute if score @s sr_act matches 403 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 3
execute if score @s sr_act matches 403 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 3
execute if score @s sr_act matches 403 run tellraw @s {"text": "🪄 Equipado en tu Varita: Grito de Guerra", "color": "gold"}
execute if score @s sr_act matches 304 run function soulbound_rpg:spells/cast_4
execute if score @s sr_act matches 404 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 4
execute if score @s sr_act matches 404 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 4
execute if score @s sr_act matches 404 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 4
execute if score @s sr_act matches 404 run tellraw @s {"text": "🪄 Equipado en tu Varita: Bola de Fuego Arcana", "color": "gold"}
execute if score @s sr_act matches 305 run function soulbound_rpg:spells/cast_5
execute if score @s sr_act matches 405 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 5
execute if score @s sr_act matches 405 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 5
execute if score @s sr_act matches 405 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 5
execute if score @s sr_act matches 405 run tellraw @s {"text": "🪄 Equipado en tu Varita: Luz Curativa", "color": "gold"}
execute if score @s sr_act matches 306 run function soulbound_rpg:spells/cast_6
execute if score @s sr_act matches 406 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 6
execute if score @s sr_act matches 406 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 6
execute if score @s sr_act matches 406 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 6
execute if score @s sr_act matches 406 run tellraw @s {"text": "🪄 Equipado en tu Varita: Lluvia de Flechas", "color": "gold"}
execute if score @s sr_act matches 307 run function soulbound_rpg:spells/cast_7
execute if score @s sr_act matches 407 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 7
execute if score @s sr_act matches 407 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 7
execute if score @s sr_act matches 407 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 7
execute if score @s sr_act matches 407 run tellraw @s {"text": "🪄 Equipado en tu Varita: Paso Sombrío", "color": "gold"}
execute if score @s sr_act matches 308 run function soulbound_rpg:spells/cast_8
execute if score @s sr_act matches 408 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 8
execute if score @s sr_act matches 408 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 8
execute if score @s sr_act matches 408 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 8
execute if score @s sr_act matches 408 run tellraw @s {"text": "🪄 Equipado en tu Varita: Égida Sagrada", "color": "gold"}
execute if score @s sr_act matches 309 run function soulbound_rpg:spells/cast_9
execute if score @s sr_act matches 409 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 9
execute if score @s sr_act matches 409 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 9
execute if score @s sr_act matches 409 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 9
execute if score @s sr_act matches 409 run tellraw @s {"text": "🪄 Equipado en tu Varita: Cosecha de Almas", "color": "gold"}
execute if score @s sr_act matches 310 run function soulbound_rpg:spells/cast_10
execute if score @s sr_act matches 410 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 10
execute if score @s sr_act matches 410 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 10
execute if score @s sr_act matches 410 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 10
execute if score @s sr_act matches 410 run tellraw @s {"text": "🪄 Equipado en tu Varita: Melodía Estelar", "color": "gold"}
execute if score @s sr_act matches 311 run function soulbound_rpg:spells/cast_11
execute if score @s sr_act matches 411 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 11
execute if score @s sr_act matches 411 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 11
execute if score @s sr_act matches 411 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 11
execute if score @s sr_act matches 411 run tellraw @s {"text": "🪄 Equipado en tu Varita: Lanza de Hielo", "color": "gold"}
execute if score @s sr_act matches 312 run function soulbound_rpg:spells/cast_12
execute if score @s sr_act matches 412 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 12
execute if score @s sr_act matches 412 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 12
execute if score @s sr_act matches 412 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 12
execute if score @s sr_act matches 412 run tellraw @s {"text": "🪄 Equipado en tu Varita: Fisura de Magma", "color": "gold"}
execute if score @s sr_act matches 313 run function soulbound_rpg:spells/cast_13
execute if score @s sr_act matches 413 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 13
execute if score @s sr_act matches 413 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 13
execute if score @s sr_act matches 413 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 13
execute if score @s sr_act matches 413 run tellraw @s {"text": "🪄 Equipado en tu Varita: Tormenta de Rayos", "color": "gold"}
execute if score @s sr_act matches 314 run function soulbound_rpg:spells/cast_14
execute if score @s sr_act matches 414 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 14
execute if score @s sr_act matches 414 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 14
execute if score @s sr_act matches 414 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 14
execute if score @s sr_act matches 414 run tellraw @s {"text": "🪄 Equipado en tu Varita: Nova de Hielo", "color": "gold"}
execute if score @s sr_act matches 315 run function soulbound_rpg:spells/cast_15
execute if score @s sr_act matches 415 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 15
execute if score @s sr_act matches 415 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 15
execute if score @s sr_act matches 415 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 15
execute if score @s sr_act matches 415 run tellraw @s {"text": "🪄 Equipado en tu Varita: Salto Meteórico", "color": "gold"}
execute if score @s sr_act matches 316 run function soulbound_rpg:spells/cast_16
execute if score @s sr_act matches 416 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 16
execute if score @s sr_act matches 416 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 16
execute if score @s sr_act matches 416 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 16
execute if score @s sr_act matches 416 run tellraw @s {"text": "🪄 Equipado en tu Varita: Rayo Encadenado", "color": "gold"}
execute if score @s sr_act matches 317 run function soulbound_rpg:spells/cast_17
execute if score @s sr_act matches 417 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 17
execute if score @s sr_act matches 417 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 17
execute if score @s sr_act matches 417 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 17
execute if score @s sr_act matches 417 run tellraw @s {"text": "🪄 Equipado en tu Varita: Orbe Gravitacional", "color": "gold"}
execute if score @s sr_act matches 318 run function soulbound_rpg:spells/cast_18
execute if score @s sr_act matches 418 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 18
execute if score @s sr_act matches 418 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 18
execute if score @s sr_act matches 418 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 18
execute if score @s sr_act matches 418 run tellraw @s {"text": "🪄 Equipado en tu Varita: Santuario del Bosque", "color": "gold"}
execute if score @s sr_act matches 319 run function soulbound_rpg:spells/cast_19
execute if score @s sr_act matches 419 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 19
execute if score @s sr_act matches 419 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 19
execute if score @s sr_act matches 419 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 19
execute if score @s sr_act matches 419 run tellraw @s {"text": "🪄 Equipado en tu Varita: Burbuja Temporal", "color": "gold"}
execute if score @s sr_act matches 320 run function soulbound_rpg:spells/cast_20
execute if score @s sr_act matches 420 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 20
execute if score @s sr_act matches 420 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 20
execute if score @s sr_act matches 420 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 20
execute if score @s sr_act matches 420 run tellraw @s {"text": "🪄 Equipado en tu Varita: Torbellino de Espada", "color": "gold"}
execute if score @s sr_act matches 321 run function soulbound_rpg:spells/cast_21
execute if score @s sr_act matches 421 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 21
execute if score @s sr_act matches 421 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 21
execute if score @s sr_act matches 421 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 21
execute if score @s sr_act matches 421 run tellraw @s {"text": "🪄 Equipado en tu Varita: Guardianes Espectrales", "color": "gold"}
execute if score @s sr_act matches 322 run function soulbound_rpg:spells/cast_22
execute if score @s sr_act matches 422 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 22
execute if score @s sr_act matches 422 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 22
execute if score @s sr_act matches 422 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 22
execute if score @s sr_act matches 422 run tellraw @s {"text": "🪄 Equipado en tu Varita: Lluvia Estelar", "color": "gold"}
execute if score @s sr_act matches 323 run function soulbound_rpg:spells/cast_23
execute if score @s sr_act matches 423 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 23
execute if score @s sr_act matches 423 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 23
execute if score @s sr_act matches 423 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 23
execute if score @s sr_act matches 423 run tellraw @s {"text": "🪄 Equipado en tu Varita: Latido Compartido", "color": "gold"}
execute if score @s sr_act matches 324 run function soulbound_rpg:spells/cast_24
execute if score @s sr_act matches 424 if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 24
execute if score @s sr_act matches 424 if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 24
execute if score @s sr_act matches 424 if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 24
execute if score @s sr_act matches 424 run tellraw @s {"text": "🪄 Equipado en tu Varita: Fénix Dual", "color": "gold"}
scoreboard players set @s sr_act 0
