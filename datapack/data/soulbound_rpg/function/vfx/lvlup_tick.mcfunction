execute if score @s sr_vfx_step matches 1 run function soulbound_rpg:vfx/lvlup_f1
execute if score @s sr_vfx_step matches 4 run function soulbound_rpg:vfx/lvlup_f4
execute if score @s sr_vfx_step matches 7 run function soulbound_rpg:vfx/lvlup_f7
execute if score @s sr_vfx_step matches 10 run function soulbound_rpg:vfx/lvlup_f10
execute if score @s sr_vfx_step matches 13 run function soulbound_rpg:vfx/lvlup_f13
execute if score @s sr_vfx_step matches 16 run function soulbound_rpg:vfx/lvlup_f16
execute if score @s sr_vfx_step matches 1 run playsound minecraft:block.note_block.chime player @a[distance=..16] ~ ~ ~ 1 1.0
execute if score @s sr_vfx_step matches 6 run playsound minecraft:block.note_block.chime player @a[distance=..16] ~ ~ ~ 1 1.33
execute if score @s sr_vfx_step matches 12 run playsound minecraft:block.note_block.chime player @a[distance=..16] ~ ~ ~ 1 1.66
