execute if score @s sr_vfx_step matches 1 run function soulbound_rpg:vfx/chrono_ring
execute if score @s sr_vfx_step matches 12 run function soulbound_rpg:vfx/chrono_ring
execute if score @s sr_vfx_step matches 24 run function soulbound_rpg:vfx/chrono_ring
execute if score @s sr_vfx_step matches 1..35 run particle minecraft:electric_spark ~ ~1.2 ~ 3.5 1.2 3.5 0.01 4 force
effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..6.0] minecraft:slowness 2 5 true
effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..6.0] minecraft:weakness 2 2 true
effect give @a[distance=..6.0] minecraft:haste 2 2 true
effect give @a[distance=..6.0] minecraft:speed 2 1 true
execute if score @s sr_vfx_step matches 10 run playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 0.7 1.8
execute if score @s sr_vfx_step matches 20 run playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 0.7 1.5
execute if score @s sr_vfx_step matches 30 run playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 0.7 1.2
