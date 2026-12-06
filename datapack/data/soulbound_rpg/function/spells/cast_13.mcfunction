# Cast spell 13: Salto Meteórico
execute unless score @s sr_sk_s3 matches 1.. run tellraw @s {"text": "✖ Necesitas (Árbol: Hechizos 3) para usar Salto Meteórico.", "color": "red"}
execute unless score @s sr_sk_s3 matches 1.. run return 0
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
effect give @s minecraft:levitation 1 12 true
effect give @s minecraft:slow_falling 6 0 true
effect give @s minecraft:resistance 5 2 true
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..6] run damage @s 9 minecraft:explosion
particle minecraft:explosion_emitter ~ ~0.5 ~ 1.0 0.5 1.0 0.1 2
particle minecraft:flame ~ ~0.5 ~ 2.5 0.6 2.5 0.15 45
playsound minecraft:entity.generic.explode player @a[distance=..25] ~ ~ ~ 0.8 1.0
tellraw @s {"text": "☄ ¡Salto Meteórico!", "color": "gold", "bold": true}
