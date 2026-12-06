# Cast spell 16: Rayo Encadenado
execute unless score @s sr_sk_a1 matches 1.. run tellraw @s {"text": "✖ Necesitas (Arcana 1) para usar Rayo Encadenado.", "color": "red"}
execute unless score @s sr_sk_a1 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 38
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 28
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 160
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 128
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 104
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,type=!minecraft:villager,type=!minecraft:cat,type=!minecraft:wolf,tag=!sr_ally,distance=..14,limit=4,sort=nearest] add sr_cl_target
execute at @e[tag=sr_cl_target] run particle minecraft:electric_spark ~ ~1.2 ~ 0.6 0.8 0.6 0.25 30 force
execute at @e[tag=sr_cl_target] run summon minecraft:lightning_bolt ~ ~ ~
execute as @e[tag=sr_cl_target] run damage @s 8 minecraft:magic
tag @e[tag=sr_cl_target] remove sr_cl_target
particle minecraft:electric_spark ~ ~1.2 ~ 1.5 0.6 1.5 0.2 35 force
playsound minecraft:entity.lightning_bolt.impact player @a[distance=..28] ~ ~ ~ 0.9 1.4
tellraw @s {"text": "⚡ ¡Rayo Encadenado salta entre los enemigos!", "color": "yellow", "bold": true}
