tp @s ^ ^ ^1.15
particle minecraft:flame ~ ~ ~ 0.15 0.15 0.15 0.03 8 force
particle minecraft:lava ~ ~ ~ 0.1 0.1 0.1 0.02 2 force
particle minecraft:smoke ~ ~ ~ 0.1 0.1 0.1 0.02 4 force
execute unless block ~ ~ ~ #minecraft:air run function soulbound_rpg:vfx/fireball_boom
execute if score @s sr_vfx_life matches 1.. if entity @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..1.9] run function soulbound_rpg:vfx/fireball_boom
execute if score @s sr_vfx_life matches ..0 run function soulbound_rpg:vfx/fireball_boom
