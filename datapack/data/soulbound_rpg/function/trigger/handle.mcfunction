# Handle /trigger sr_menu and /trigger sr_act
execute if score @s sr_menu matches 1.. run function soulbound_rpg:ui/hub
execute if score @s sr_menu matches 1.. run scoreboard players set @s sr_menu 0
execute if score @s sr_act matches 1 run function soulbound_rpg:ui/hub
execute if score @s sr_act matches 2 run function soulbound_rpg:ui/classes
execute if score @s sr_act matches 3 run function soulbound_rpg:ui/skills
execute if score @s sr_act matches 4 run function soulbound_rpg:ui/spells
execute if score @s sr_act matches 5 run function soulbound_rpg:ui/duo
execute if score @s sr_act matches 6 run function soulbound_rpg:ui/quests
execute if score @s sr_act matches 7 run function soulbound_rpg:ui/guide
execute if score @s sr_act matches 8 run function soulbound_rpg:hud/toggle
execute if score @s sr_act matches 9 run function soulbound_rpg:rpg/give_kit
execute if score @s sr_act matches 501 run function soulbound_rpg:duo/link
execute if score @s sr_act matches 502 run function soulbound_rpg:duo/ring_tp
execute if score @s sr_act matches 503 run function soulbound_rpg:duo/pouch_use
execute if score @s sr_act matches 504 run function soulbound_rpg:duo/love_letter
execute if score @s sr_act matches 505 run function soulbound_rpg:duo/quest_next
execute if score @s sr_act matches 101 run function soulbound_rpg:classes/select_1
execute if score @s sr_act matches 102 run function soulbound_rpg:classes/select_2
execute if score @s sr_act matches 103 run function soulbound_rpg:classes/select_3
execute if score @s sr_act matches 104 run function soulbound_rpg:classes/select_4
execute if score @s sr_act matches 105 run function soulbound_rpg:classes/select_5
execute if score @s sr_act matches 106 run function soulbound_rpg:classes/select_6
execute if score @s sr_act matches 107 run function soulbound_rpg:classes/select_7
execute if score @s sr_act matches 108 run function soulbound_rpg:classes/select_8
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
execute if score @s sr_act matches 301 run function soulbound_rpg:spells/cast_1
execute if score @s sr_act matches 401 run scoreboard players set @s sr_spell_slot 1
execute if score @s sr_act matches 401 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Impulso Arcano (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 302 run function soulbound_rpg:spells/cast_2
execute if score @s sr_act matches 402 run scoreboard players set @s sr_spell_slot 2
execute if score @s sr_act matches 402 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Destello Solar (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 303 run function soulbound_rpg:spells/cast_3
execute if score @s sr_act matches 403 run scoreboard players set @s sr_spell_slot 3
execute if score @s sr_act matches 403 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Grito de Guerra (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 304 run function soulbound_rpg:spells/cast_4
execute if score @s sr_act matches 404 run scoreboard players set @s sr_spell_slot 4
execute if score @s sr_act matches 404 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Bola de Fuego (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 305 run function soulbound_rpg:spells/cast_5
execute if score @s sr_act matches 405 run scoreboard players set @s sr_spell_slot 5
execute if score @s sr_act matches 405 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Luz Curativa (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 306 run function soulbound_rpg:spells/cast_6
execute if score @s sr_act matches 406 run scoreboard players set @s sr_spell_slot 6
execute if score @s sr_act matches 406 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Lluvia de Flechas (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 307 run function soulbound_rpg:spells/cast_7
execute if score @s sr_act matches 407 run scoreboard players set @s sr_spell_slot 7
execute if score @s sr_act matches 407 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Paso Sombrío (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 308 run function soulbound_rpg:spells/cast_8
execute if score @s sr_act matches 408 run scoreboard players set @s sr_spell_slot 8
execute if score @s sr_act matches 408 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Égida Sagrada (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 309 run function soulbound_rpg:spells/cast_9
execute if score @s sr_act matches 409 run scoreboard players set @s sr_spell_slot 9
execute if score @s sr_act matches 409 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Cosecha de Almas (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 310 run function soulbound_rpg:spells/cast_10
execute if score @s sr_act matches 410 run scoreboard players set @s sr_spell_slot 10
execute if score @s sr_act matches 410 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Melodía Estelar (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 311 run function soulbound_rpg:spells/cast_11
execute if score @s sr_act matches 411 run scoreboard players set @s sr_spell_slot 11
execute if score @s sr_act matches 411 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Tormenta de Rayos (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 312 run function soulbound_rpg:spells/cast_12
execute if score @s sr_act matches 412 run scoreboard players set @s sr_spell_slot 12
execute if score @s sr_act matches 412 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Nova de Hielo (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 313 run function soulbound_rpg:spells/cast_13
execute if score @s sr_act matches 413 run scoreboard players set @s sr_spell_slot 13
execute if score @s sr_act matches 413 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Salto Meteórico (Shift con Varita para lanzar)", "color": "gold"}
execute if score @s sr_act matches 314 run function soulbound_rpg:spells/cast_14
execute if score @s sr_act matches 414 run scoreboard players set @s sr_spell_slot 14
execute if score @s sr_act matches 414 run tellraw @s {"text": "🪄 Equipado en tu Varita Arcana: Fénix Dual (Shift con Varita para lanzar)", "color": "gold"}
scoreboard players set @s sr_act 0
