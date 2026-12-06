# Cast spell 14: Fénix Dual
execute unless score @s sr_sk_s4 matches 1.. run tellraw @s {"text": "✖ Necesitas (Árbol: Hechizos 4) para usar Fénix Dual.", "color": "red"}
execute unless score @s sr_sk_s4 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 70
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 52
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 400
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 280
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:instant_health 1 3 true
effect give @s minecraft:absorption 20 3 true
effect give @s minecraft:fire_resistance 30 0 true
effect give @s minecraft:strength 15 1 true
effect give @a[tag=sr_partner] minecraft:instant_health 1 3 true
effect give @a[tag=sr_partner] minecraft:absorption 20 3 true
effect give @a[tag=sr_partner] minecraft:fire_resistance 30 0 true
effect give @a[tag=sr_partner] minecraft:strength 15 1 true
scoreboard players set @a[tag=sr_partner] sr_downed 0
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..9] run damage @s 12 minecraft:on_fire
particle minecraft:flame ~ ~1.2 ~ 2.5 1.2 2.5 0.2 80
particle minecraft:heart ~ ~1.8 ~ 1.5 1.0 1.5 0.1 25
playsound minecraft:entity.ender_dragon.growl player @a ~ ~ ~ 0.6 1.3
tellraw @a {"text": "🔥♥ ¡FÉNIX DUAL ACTIVADO! Renacimiento y fuego sagrado para la pareja.", "color": "gold", "bold": true}
