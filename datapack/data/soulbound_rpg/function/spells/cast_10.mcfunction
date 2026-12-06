# Cast spell 10: Melodía Estelar
execute unless score @s sr_class matches 8 run tellraw @s {"text": "✖ Necesitas (Bardo) para usar Melodía Estelar.", "color": "red"}
execute unless score @s sr_class matches 8 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 30
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 22
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 200
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 140
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:speed 15 1 true
effect give @s minecraft:haste 15 1 true
effect give @s minecraft:regeneration 10 0 true
effect give @a[tag=sr_partner,distance=..35] minecraft:speed 15 1 true
effect give @a[tag=sr_partner,distance=..35] minecraft:haste 15 1 true
effect give @a[tag=sr_partner,distance=..35] minecraft:regeneration 10 0 true
scoreboard players add @a[tag=sr_partner,distance=..35] sr_mana 25
particle minecraft:note ~ ~1.8 ~ 1.5 0.8 1.5 0.5 25
playsound minecraft:block.note_block.chime player @a[distance=..35] ~ ~ ~ 1 1.2
tellraw @s {"text": "🎵 ¡Melodía Estelar armoniza a ambos!", "color": "light_purple", "bold": true}
