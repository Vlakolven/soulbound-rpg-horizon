particle minecraft:crit ~2.6 ~1.0 ~0.0 0 0 0 0.15 2 force
particle minecraft:crit ~1.84 ~1.0 ~1.84 0 0 0 0.15 2 force
particle minecraft:crit ~0.0 ~1.0 ~2.6 0 0 0 0.15 2 force
particle minecraft:crit ~-1.84 ~1.0 ~1.84 0 0 0 0.15 2 force
particle minecraft:crit ~-2.6 ~1.0 ~0.0 0 0 0 0.15 2 force
particle minecraft:crit ~-1.84 ~1.0 ~-1.84 0 0 0 0.15 2 force
particle minecraft:crit ~-0.0 ~1.0 ~-2.6 0 0 0 0.15 2 force
particle minecraft:crit ~1.84 ~1.0 ~-1.84 0 0 0 0.15 2 force
particle minecraft:sweep_attack ~ ~1.1 ~ 1.6 0.3 1.6 0.0 4 force
execute if score @s sr_trail_vortex matches 15 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] run damage @s 5 minecraft:magic
execute if score @s sr_trail_vortex matches 8 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] run damage @s 5 minecraft:magic
execute if score @s sr_trail_vortex matches 2 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] run damage @s 6 minecraft:magic
execute if score @s sr_trail_vortex matches 15 run playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1 1.2
execute if score @s sr_trail_vortex matches 8 run playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1 1.4
