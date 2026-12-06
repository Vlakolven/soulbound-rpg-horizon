execute if score @s sr_vfx_step matches 1 run particle minecraft:end_rod ~ ~0.2 ~ 2.2 0.1 2.2 0.01 25 force
execute if score @s sr_vfx_step matches 2 run summon minecraft:arrow ~0 ~11 ~0 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 4 run summon minecraft:arrow ~2.1 ~11 ~1.2 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 6 run summon minecraft:arrow ~-2.0 ~11 ~1.5 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 8 run summon minecraft:arrow ~1.5 ~11 ~-2.1 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 10 run summon minecraft:arrow ~-1.8 ~11 ~-1.8 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 12 run summon minecraft:arrow ~0.8 ~12 ~2.4 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 14 run summon minecraft:arrow ~-2.4 ~12 ~0.2 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 16 run summon minecraft:arrow ~2.4 ~12 ~-0.6 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 18 run summon minecraft:arrow ~-0.5 ~12 ~-2.4 {Motion:[0.0,-1.6,0.0],pickup:0b,crit:1b,damage:4.5d}
execute if score @s sr_vfx_step matches 2..18 run particle minecraft:crit ~ ~2 ~ 2.4 1.5 2.4 0.1 10 force
execute if score @s sr_vfx_step matches 10 run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..5.5] add sr_moon_mark
execute if score @s sr_vfx_step matches 10 run effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..5.5] minecraft:glowing 10 0 true
execute if score @s sr_vfx_step matches 14 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..5.5] run damage @s 6 minecraft:magic
execute if score @s sr_vfx_step matches 2 run playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.9 1.2
execute if score @s sr_vfx_step matches 10 run playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.9 1.35
