# Cast spell 14: Nova de Hielo
execute unless score @s sr_sk_el4 matches 1.. run tellraw @s {"text": "✖ Necesitas (Elemental 4) para usar Nova de Hielo.", "color": "red"}
execute unless score @s sr_sk_el4 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 40
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 30
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 190
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 152
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 123
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_frost"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 18
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
summon minecraft:block_display ~2 ~0.1 ~0 {Tags:["sr_vfx_disp","sr_disp_new"],block_state:{Name:"minecraft:packed_ice"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}
summon minecraft:block_display ~-2 ~0.1 ~0 {Tags:["sr_vfx_disp","sr_disp_new"],block_state:{Name:"minecraft:packed_ice"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}
summon minecraft:block_display ~0 ~0.1 ~2 {Tags:["sr_vfx_disp","sr_disp_new"],block_state:{Name:"minecraft:packed_ice"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}
summon minecraft:block_display ~0 ~0.1 ~-2 {Tags:["sr_vfx_disp","sr_disp_new"],block_state:{Name:"minecraft:packed_ice"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[-0.25f,0f,-0.25f],scale:[0.5f,1.3f,0.5f]}}
scoreboard players set @e[tag=sr_disp_new] sr_vfx_life 18
tag @e[tag=sr_disp_new] remove sr_disp_new
playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.9 1.5
tellraw @s {"text": "❄ ¡Nova de Hielo expande ondas glaciales!", "color": "aqua", "bold": true}
