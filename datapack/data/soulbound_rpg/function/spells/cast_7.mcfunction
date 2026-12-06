# Cast spell 7: Paso Sombrío
execute unless score @s sr_class matches 5 run tellraw @s {"text": "✖ Necesitas (Asesino) para usar Paso Sombrío.", "color": "red"}
execute unless score @s sr_class matches 5 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 25
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 18
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 130
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 104
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 84
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:invisibility 7 0 true
effect give @s minecraft:speed 7 2 true
effect give @s minecraft:strength 7 1 true
scoreboard players set @s sr_trail_shadow 16
particle minecraft:squid_ink ~ ~1 ~ 0.5 0.8 0.5 0.08 30 force
playsound minecraft:entity.enderman.teleport player @a[distance=..20] ~ ~ ~ 0.9 1.4
tellraw @s {"text": "🗡 ¡Paso Sombrío activado!", "color": "dark_purple", "bold": true}
