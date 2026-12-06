# Cast spell 7: Paso Sombrío
execute unless score @s sr_class matches 5 run tellraw @s {"text": "✖ Necesitas (Asesino) para usar Paso Sombrío.", "color": "red"}
execute unless score @s sr_class matches 5 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 25
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 18
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 140
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 98
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:invisibility 6 0 true
effect give @s minecraft:speed 6 2 true
effect give @s minecraft:strength 6 1 true
particle minecraft:squid_ink ~ ~1 ~ 0.5 0.8 0.5 0.05 25
playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.8 1.4
tellraw @s {"text": "🗡 ¡Paso Sombrío activado!", "color": "dark_purple", "bold": true}
