particle minecraft:explosion_emitter ~ ~ ~ 0.3 0.3 0.3 0.1 1 force
particle minecraft:lava ~ ~0.3 ~ 1.0 0.8 1.0 0.15 24 force
particle minecraft:flame ~1.8 ~0.2 ~0.0 0 0 0 0.04 2 force
particle minecraft:flame ~1.56 ~0.2 ~0.9 0 0 0 0.04 2 force
particle minecraft:flame ~0.9 ~0.2 ~1.56 0 0 0 0.04 2 force
particle minecraft:flame ~0.0 ~0.2 ~1.8 0 0 0 0.04 2 force
particle minecraft:flame ~-0.9 ~0.2 ~1.56 0 0 0 0.04 2 force
particle minecraft:flame ~-1.56 ~0.2 ~0.9 0 0 0 0.04 2 force
particle minecraft:flame ~-1.8 ~0.2 ~0.0 0 0 0 0.04 2 force
particle minecraft:flame ~-1.56 ~0.2 ~-0.9 0 0 0 0.04 2 force
particle minecraft:flame ~-0.9 ~0.2 ~-1.56 0 0 0 0.04 2 force
particle minecraft:flame ~-0.0 ~0.2 ~-1.8 0 0 0 0.04 2 force
particle minecraft:flame ~0.9 ~0.2 ~-1.56 0 0 0 0.04 2 force
particle minecraft:flame ~1.56 ~0.2 ~-0.9 0 0 0 0.04 2 force
particle minecraft:flame ~3.33 ~0.4 ~0.68 0 0 0 0.05 2 force
particle minecraft:flame ~2.82 ~0.4 ~1.9 0 0 0 0.05 2 force
particle minecraft:flame ~1.88 ~0.4 ~2.83 0 0 0 0.05 2 force
particle minecraft:flame ~0.65 ~0.4 ~3.34 0 0 0 0.05 2 force
particle minecraft:flame ~-0.68 ~0.4 ~3.33 0 0 0 0.05 2 force
particle minecraft:flame ~-1.9 ~0.4 ~2.82 0 0 0 0.05 2 force
particle minecraft:flame ~-2.83 ~0.4 ~1.88 0 0 0 0.05 2 force
particle minecraft:flame ~-3.34 ~0.4 ~0.65 0 0 0 0.05 2 force
particle minecraft:flame ~-3.33 ~0.4 ~-0.68 0 0 0 0.05 2 force
particle minecraft:flame ~-2.82 ~0.4 ~-1.9 0 0 0 0.05 2 force
particle minecraft:flame ~-1.88 ~0.4 ~-2.83 0 0 0 0.05 2 force
particle minecraft:flame ~-0.65 ~0.4 ~-3.34 0 0 0 0.05 2 force
particle minecraft:flame ~0.68 ~0.4 ~-3.33 0 0 0 0.05 2 force
particle minecraft:flame ~1.9 ~0.4 ~-2.82 0 0 0 0.05 2 force
particle minecraft:flame ~2.83 ~0.4 ~-1.88 0 0 0 0.05 2 force
particle minecraft:flame ~3.34 ~0.4 ~-0.65 0 0 0 0.05 2 force
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] run damage @s 10 minecraft:on_fire
effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] minecraft:slowness 3 1 true
playsound minecraft:entity.generic.explode player @a[distance=..28] ~ ~ ~ 0.9 1.1
scoreboard players set @s sr_vfx_life 0
