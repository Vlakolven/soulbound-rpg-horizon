# Cast spell 2: Destello Solar (Relic/Starter-friendly: no hard frustrating blocks!)
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 15
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 11
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 110
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 88
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 71
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:night_vision 60 0 true
effect give @a[tag=sr_partner,distance=..30] minecraft:night_vision 60 0 true
effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..20] minecraft:glowing 15 0 true
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_sun"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 16
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 1 1.2
tellraw @s {"text": "☀ ¡Destello Solar revela y bendice los alrededores!", "color": "yellow"}
