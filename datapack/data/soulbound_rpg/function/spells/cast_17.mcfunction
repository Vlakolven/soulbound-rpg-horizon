# Cast spell 17: Orbe Gravitacional
execute unless score @s sr_sk_a2 matches 1.. run tellraw @s {"text": "✖ Necesitas (Arcana 2) para usar Orbe Gravitacional.", "color": "red"}
execute unless score @s sr_sk_a2 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 48
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 36
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 240
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 192
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 156
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_gravity"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 40
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
execute anchored eyes positioned ^ ^ ^1.2 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
title @a[distance=..28] times 4 28 10
title @a[distance=..28] title {text:"💜 FINAL SMASH: AGUJERO NEGRO",color:"dark_purple",bold:true}
title @a[distance=..28] subtitle {text:"¡SINGULARIDAD GRAVITACIONAL!",color:"light_purple"}
playsound minecraft:entity.enderman.stare player @a[distance=..24] ~ ~ ~ 0.6 1.5
tellraw @s {"text": "💜 ¡Orbe Gravitacional abre un Agujero Negro!", "color": "dark_purple", "bold": true}
