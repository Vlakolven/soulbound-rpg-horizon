particle minecraft:end_rod ~ ~6 ~ 3.5 1.0 3.5 0.05 12 force
execute if score @s sr_vfx_step matches 4 positioned ~0 ~ ~0 run function soulbound_rpg:vfx/star_impact
execute if score @s sr_vfx_step matches 9 positioned ~2.8 ~ ~1.5 run function soulbound_rpg:vfx/star_impact
execute if score @s sr_vfx_step matches 14 positioned ~-2.6 ~ ~1.8 run function soulbound_rpg:vfx/star_impact
execute if score @s sr_vfx_step matches 19 positioned ~1.9 ~ ~-2.5 run function soulbound_rpg:vfx/star_impact
execute if score @s sr_vfx_step matches 24 positioned ~-2.2 ~ ~-2.0 run function soulbound_rpg:vfx/star_impact
execute if score @s sr_vfx_step matches 29 positioned ~0.5 ~ ~2.8 run function soulbound_rpg:vfx/star_impact
