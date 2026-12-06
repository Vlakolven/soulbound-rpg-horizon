# Advance all active multi-tick VFX markers and 3D displays
execute as @e[tag=sr_vfx_disp] run scoreboard players remove @s sr_vfx_life 1
kill @e[tag=sr_vfx_disp,scores={sr_vfx_life=..0}]
execute as @e[type=minecraft:marker,tag=sr_vfx] at @s run function soulbound_rpg:vfx/step_marker
