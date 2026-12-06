scoreboard players set @s sr_meteor_air 0
particle minecraft:explosion_emitter ~ ~0.3 ~ 0.6 0.3 0.6 0.1 2 force
particle minecraft:lava ~ ~0.4 ~ 1.6 0.8 1.6 0.2 35 force
particle minecraft:flame ~2.8 ~0.2 ~0.0 0 0 0 0.08 3 force
particle minecraft:flame ~2.52 ~0.2 ~1.21 0 0 0 0.08 3 force
particle minecraft:flame ~1.75 ~0.2 ~2.19 0 0 0 0.08 3 force
particle minecraft:flame ~0.62 ~0.2 ~2.73 0 0 0 0.08 3 force
particle minecraft:flame ~-0.62 ~0.2 ~2.73 0 0 0 0.08 3 force
particle minecraft:flame ~-1.75 ~0.2 ~2.19 0 0 0 0.08 3 force
particle minecraft:flame ~-2.52 ~0.2 ~1.21 0 0 0 0.08 3 force
particle minecraft:flame ~-2.8 ~0.2 ~0.0 0 0 0 0.08 3 force
particle minecraft:flame ~-2.52 ~0.2 ~-1.21 0 0 0 0.08 3 force
particle minecraft:flame ~-1.75 ~0.2 ~-2.19 0 0 0 0.08 3 force
particle minecraft:flame ~-0.62 ~0.2 ~-2.73 0 0 0 0.08 3 force
particle minecraft:flame ~0.62 ~0.2 ~-2.73 0 0 0 0.08 3 force
particle minecraft:flame ~1.75 ~0.2 ~-2.19 0 0 0 0.08 3 force
particle minecraft:flame ~2.52 ~0.2 ~-1.21 0 0 0 0.08 3 force
particle minecraft:flame ~5.39 ~0.4 ~1.09 0 0 0 0.1 3 force
particle minecraft:flame ~4.69 ~0.4 ~2.87 0 0 0 0.1 3 force
particle minecraft:flame ~3.43 ~0.4 ~4.3 0 0 0 0.1 3 force
particle minecraft:flame ~1.75 ~0.4 ~5.21 0 0 0 0.1 3 force
particle minecraft:flame ~-0.14 ~0.4 ~5.5 0 0 0 0.1 3 force
particle minecraft:flame ~-2.01 ~0.4 ~5.12 0 0 0 0.1 3 force
particle minecraft:flame ~-3.64 ~0.4 ~4.12 0 0 0 0.1 3 force
particle minecraft:flame ~-4.83 ~0.4 ~2.63 0 0 0 0.1 3 force
particle minecraft:flame ~-5.44 ~0.4 ~0.82 0 0 0 0.1 3 force
particle minecraft:flame ~-5.39 ~0.4 ~-1.09 0 0 0 0.1 3 force
particle minecraft:flame ~-4.69 ~0.4 ~-2.87 0 0 0 0.1 3 force
particle minecraft:flame ~-3.43 ~0.4 ~-4.3 0 0 0 0.1 3 force
particle minecraft:flame ~-1.75 ~0.4 ~-5.21 0 0 0 0.1 3 force
particle minecraft:flame ~0.14 ~0.4 ~-5.5 0 0 0 0.1 3 force
particle minecraft:flame ~2.01 ~0.4 ~-5.12 0 0 0 0.1 3 force
particle minecraft:flame ~3.64 ~0.4 ~-4.12 0 0 0 0.1 3 force
particle minecraft:flame ~4.83 ~0.4 ~-2.63 0 0 0 0.1 3 force
particle minecraft:flame ~5.44 ~0.4 ~-0.82 0 0 0 0.1 3 force
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..6.8] run damage @s 13 minecraft:explosion
playsound minecraft:entity.generic.explode player @a[distance=..32] ~ ~ ~ 1 0.8
tellraw @s {"text": "☄ ¡IMPACTO METEÓRICO!", "color": "gold", "bold": true}
