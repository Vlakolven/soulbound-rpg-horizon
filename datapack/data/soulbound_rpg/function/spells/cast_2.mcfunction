# Cast spell 2: Destello Solar
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 15
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 11
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 120
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 84
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:night_vision 45 0 true
effect give @a[tag=sr_partner,distance=..25] minecraft:night_vision 45 0 true
effect give @e[type=!minecraft:player,distance=..16] minecraft:glowing 12 0 true
particle minecraft:end_rod ~ ~1.5 ~ 1.5 1.0 1.5 0.05 35
playsound minecraft:block.amethyst_block.chime player @a[distance=..16] ~ ~ ~ 1 1.2
tellraw @s {"text": "☀ ¡Destello Solar ilumina los alrededores!", "color": "yellow"}
