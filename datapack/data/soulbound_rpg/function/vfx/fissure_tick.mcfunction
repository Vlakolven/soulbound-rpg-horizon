tp @s ^ ^ ^0.65
particle minecraft:smoke ~ ~0.1 ~ 0.3 0.1 0.3 0.02 6 force
particle minecraft:flame ~ ~0.2 ~ 0.35 0.25 0.35 0.05 8 force
execute if score @s sr_vfx_step matches 3 run function soulbound_rpg:vfx/fissure_erupt
execute if score @s sr_vfx_step matches 7 run function soulbound_rpg:vfx/fissure_erupt
execute if score @s sr_vfx_step matches 11 run function soulbound_rpg:vfx/fissure_erupt
execute if score @s sr_vfx_step matches 15 run function soulbound_rpg:vfx/fissure_erupt
execute if score @s sr_vfx_step matches 19 run function soulbound_rpg:vfx/fissure_erupt
