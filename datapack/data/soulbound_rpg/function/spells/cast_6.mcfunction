# Cast spell 6: Lluvia de Flechas
execute unless score @s sr_class matches 4 run tellraw @s {"text": "✖ Necesitas (Arquero) para usar Lluvia de Flechas.", "color": "red"}
execute unless score @s sr_class matches 4 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 30
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 22
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 140
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 98
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute anchored eyes positioned ^ ^ ^6 run particle minecraft:crit ~ ~2 ~ 2.5 1.0 2.5 0.2 45
execute anchored eyes positioned ^ ^ ^6 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..5.5] run damage @s 7 minecraft:magic
execute anchored eyes positioned ^ ^ ^6 run effect give @e[type=!minecraft:player,distance=..5.5] minecraft:glowing 8 0 true
execute anchored eyes positioned ^ ^ ^6 run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..5.5] add sr_moon_mark
playsound minecraft:entity.arrow.shoot player @a[distance=..20] ~ ~ ~ 1 1.2
tellraw @s {"text": "🏹 ¡Lluvia de Flechas marca y atraviesa enemigos!", "color": "green"}
