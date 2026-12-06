execute if score @s sr_vfx_step matches 1 run function soulbound_rpg:vfx/grove_ring
execute if score @s sr_vfx_step matches 10 run function soulbound_rpg:vfx/grove_ring
execute if score @s sr_vfx_step matches 20 run function soulbound_rpg:vfx/grove_ring
execute if score @s sr_vfx_step matches 30 run function soulbound_rpg:vfx/grove_ring
particle minecraft:spore_blossom_air ~ ~1.8 ~ 3.5 1.0 3.5 0.02 6 force
execute if score @s sr_vfx_step matches 1 run effect give @a[distance=..5.5] minecraft:regeneration 6 1 true
execute if score @s sr_vfx_step matches 20 run effect give @a[distance=..5.5] minecraft:instant_health 1 0 true
execute if score @s sr_vfx_step matches 10 run effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..5.5] minecraft:slowness 6 4 true
execute if score @s sr_vfx_step matches 25 run effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..5.5] minecraft:poison 5 1 true
