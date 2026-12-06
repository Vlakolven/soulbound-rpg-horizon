particle minecraft:lava ~ ~0.5 ~ 0.6 1.2 0.6 0.15 18 force
particle minecraft:flame ~ ~1.0 ~ 0.5 1.4 0.5 0.1 25 force
particle minecraft:explosion ~ ~0.8 ~ 0.4 0.4 0.4 0.1 2 force
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..3.2] run damage @s 8 minecraft:on_fire
playsound minecraft:item.firecharge.use player @a[distance=..24] ~ ~ ~ 0.9 0.7
