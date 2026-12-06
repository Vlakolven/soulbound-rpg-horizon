execute if score @s sr_vfx_step matches 1 run function soulbound_rpg:vfx/frost_r1
execute if score @s sr_vfx_step matches 6 run function soulbound_rpg:vfx/frost_r2
execute if score @s sr_vfx_step matches 12 run function soulbound_rpg:vfx/frost_r3
execute if score @s sr_vfx_step matches 6 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..6.0] run damage @s 6 minecraft:freeze
execute if score @s sr_vfx_step matches 12 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..8.0] run damage @s 4 minecraft:freeze
execute if score @s sr_vfx_step matches 6 run effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..8.0] minecraft:slowness 9 3 true
execute if score @s sr_vfx_step matches 6 run playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.8 1.4
execute if score @s sr_vfx_step matches 12 run playsound minecraft:block.amethyst_block.chime player @a[distance=..24] ~ ~ ~ 1 1.6
