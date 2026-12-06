tp @s ^ ^ ^1.35
particle minecraft:snowflake ~ ~ ~ 0.12 0.12 0.12 0.02 8 force
particle minecraft:end_rod ~ ~ ~ 0.06 0.06 0.06 0.01 3 force
execute unless block ~ ~ ~ #minecraft:air run function soulbound_rpg:vfx/icelance_hit
execute if score @s sr_vfx_life matches 1.. if entity @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..1.8] run function soulbound_rpg:vfx/icelance_hit
execute if score @s sr_vfx_life matches ..0 run function soulbound_rpg:vfx/icelance_hit
