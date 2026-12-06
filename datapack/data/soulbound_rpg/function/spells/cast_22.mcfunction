# Cast spell 22: Lluvia Estelar
execute unless score @s sr_sk_a4 matches 1.. run tellraw @s {"text": "✖ Necesitas (Arcana 4) para usar Lluvia Estelar.", "color": "red"}
execute unless score @s sr_sk_a4 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 60
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 45
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 300
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 240
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 195
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
execute anchored eyes positioned ^ ^ ^7 run summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_starfall"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 35
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
title @a[distance=..32] times 4 28 10
title @a[distance=..32] title {text:"🌟 FINAL SMASH: LLUVIA ESTELAR",color:"yellow",bold:true}
title @a[distance=..32] subtitle {text:"¡LAS ESTRELLAS CAEN DEL FIRMAMENTO!",color:"aqua"}
playsound minecraft:ui.toast.challenge_complete player @a[distance=..32] ~ ~ ~ 0.8 1.5
tellraw @s {"text": "🌟 ¡LLUVIA ESTELAR desciende del firmamento!", "color": "yellow", "bold": true}
