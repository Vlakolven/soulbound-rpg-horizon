# Cast spell 10: Melodía Estelar
execute unless score @s sr_class matches 8 run tellraw @s {"text": "✖ Necesitas (Bardo) para usar Melodía Estelar.", "color": "red"}
execute unless score @s sr_class matches 8 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 30
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 22
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 190
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 152
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 123
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:speed 16 1 true
effect give @s minecraft:haste 16 1 true
effect give @s minecraft:regeneration 10 0 true
effect give @a[tag=sr_partner,distance=..35] minecraft:speed 16 1 true
effect give @a[tag=sr_partner,distance=..35] minecraft:haste 16 1 true
effect give @a[tag=sr_partner,distance=..35] minecraft:regeneration 10 0 true
scoreboard players add @a[tag=sr_partner,distance=..35] sr_mana 25
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_bard"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 20
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
tellraw @s {"text": "🎵 ¡Melodía Estelar armoniza al dúo!", "color": "light_purple", "bold": true}
