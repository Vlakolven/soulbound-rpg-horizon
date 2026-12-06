particle minecraft:firework ~ ~5 ~ 0.2 3.0 0.2 0.05 25 force
particle minecraft:end_rod ~ ~3 ~ 0.3 2.5 0.3 0.08 25 force
particle minecraft:explosion_emitter ~ ~0.4 ~ 0.2 0.2 0.2 0.1 1 force
particle minecraft:end_rod ~2.5 ~0.3 ~0.0 0 0 0 0.05 2 force
particle minecraft:end_rod ~2.17 ~0.3 ~1.25 0 0 0 0.05 2 force
particle minecraft:end_rod ~1.25 ~0.3 ~2.17 0 0 0 0.05 2 force
particle minecraft:end_rod ~0.0 ~0.3 ~2.5 0 0 0 0.05 2 force
particle minecraft:end_rod ~-1.25 ~0.3 ~2.17 0 0 0 0.05 2 force
particle minecraft:end_rod ~-2.17 ~0.3 ~1.25 0 0 0 0.05 2 force
particle minecraft:end_rod ~-2.5 ~0.3 ~0.0 0 0 0 0.05 2 force
particle minecraft:end_rod ~-2.17 ~0.3 ~-1.25 0 0 0 0.05 2 force
particle minecraft:end_rod ~-1.25 ~0.3 ~-2.17 0 0 0 0.05 2 force
particle minecraft:end_rod ~-0.0 ~0.3 ~-2.5 0 0 0 0.05 2 force
particle minecraft:end_rod ~1.25 ~0.3 ~-2.17 0 0 0 0.05 2 force
particle minecraft:end_rod ~2.17 ~0.3 ~-1.25 0 0 0 0.05 2 force
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.0] run damage @s 11 minecraft:magic
playsound minecraft:entity.firework_rocket.large_blast player @a[distance=..32] ~ ~ ~ 1 0.9
