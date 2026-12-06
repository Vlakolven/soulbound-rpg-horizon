# Cast spell 11: Tormenta de Rayos
execute unless score @s sr_sk_s1 matches 1.. run tellraw @s {"text": "✖ Necesitas (Árbol: Hechizos 1) para usar Tormenta de Rayos.", "color": "red"}
execute unless score @s sr_sk_s1 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 45
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 33
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 220
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 154
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute at @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:villager,type=!minecraft:cat,type=!minecraft:wolf,distance=..10,limit=4,sort=nearest] run summon minecraft:lightning_bolt ~ ~ ~
particle minecraft:electric_spark ~ ~1.5 ~ 2.5 1.0 2.5 0.2 40
playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..25] ~ ~ ~ 0.7 1.1
tellraw @s {"text": "⚡ ¡Tormenta de Rayos desatada!", "color": "yellow", "bold": true}
