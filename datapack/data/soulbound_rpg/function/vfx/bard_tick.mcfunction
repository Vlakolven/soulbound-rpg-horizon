execute if score @s sr_vfx_step matches 1 run function soulbound_rpg:vfx/bard_ring
execute if score @s sr_vfx_step matches 8 run function soulbound_rpg:vfx/bard_ring
execute if score @s sr_vfx_step matches 15 run function soulbound_rpg:vfx/bard_ring
execute if score @s sr_vfx_step matches 1 run playsound minecraft:block.note_block.chime player @a[distance=..32] ~ ~ ~ 1 1.0
execute if score @s sr_vfx_step matches 7 run playsound minecraft:block.note_block.chime player @a[distance=..32] ~ ~ ~ 1 1.25
execute if score @s sr_vfx_step matches 13 run playsound minecraft:block.note_block.chime player @a[distance=..32] ~ ~ ~ 1 1.5
