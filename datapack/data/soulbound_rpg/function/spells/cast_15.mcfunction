# Cast spell 15: Salto Meteórico
execute unless score @s sr_sk_el5 matches 1.. run tellraw @s {"text": "✖ Necesitas (Elemental 5) para usar Salto Meteórico.", "color": "red"}
execute unless score @s sr_sk_el5 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 45
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 33
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 220
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 176
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 143
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:levitation 1 14 true
effect give @s minecraft:slow_falling 5 0 true
effect give @s minecraft:resistance 6 2 true
scoreboard players set @s sr_meteor_air 50
particle minecraft:flame ~ ~0.2 ~ 0.8 0.3 0.8 0.15 35 force
playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 1 0.7
tellraw @s {"text": "☄ ¡Despegue Meteórico! Aterriza para detonar la onda sísmica.", "color": "gold", "bold": true}
