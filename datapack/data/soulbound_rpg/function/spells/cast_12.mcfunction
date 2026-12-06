# Cast spell 12: Nova de Hielo
execute unless score @s sr_sk_s2 matches 1.. run tellraw @s {"text": "✖ Necesitas (Árbol: Hechizos 2) para usar Nova de Hielo.", "color": "red"}
execute unless score @s sr_sk_s2 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 40
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 30
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 200
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 140
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..8] run damage @s 6 minecraft:freeze
effect give @e[type=!minecraft:player,distance=..8] minecraft:slowness 8 3 true
effect give @e[type=!minecraft:player,distance=..8] minecraft:weakness 8 1 true
particle minecraft:snowflake ~ ~1 ~ 3.0 0.8 3.0 0.05 60
playsound minecraft:block.glass.break player @a[distance=..20] ~ ~ ~ 0.9 1.5
tellraw @s {"text": "❄ ¡Nova de Hielo congela a los enemigos!", "color": "aqua", "bold": true}
