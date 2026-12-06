# Cast spell 1: Impulso Arcano
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 15
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 11
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 80
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 56
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:speed 4 3 true
effect give @s minecraft:jump_boost 3 1 true
particle minecraft:cloud ~ ~0.5 ~ 0.4 0.2 0.4 0.1 20
playsound minecraft:entity.breeze.wind_burst player @a[distance=..16] ~ ~ ~ 0.8 1.2
tellraw @s {"text": "💨 ¡Impulso Arcano!", "color": "aqua"}
