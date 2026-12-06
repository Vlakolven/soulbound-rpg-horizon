particle minecraft:snowflake ~2.2 ~0.3 ~0.0 0 0 0 0.04 3 force
particle minecraft:snowflake ~1.91 ~0.3 ~1.1 0 0 0 0.04 3 force
particle minecraft:snowflake ~1.1 ~0.3 ~1.91 0 0 0 0.04 3 force
particle minecraft:snowflake ~0.0 ~0.3 ~2.2 0 0 0 0.04 3 force
particle minecraft:snowflake ~-1.1 ~0.3 ~1.91 0 0 0 0.04 3 force
particle minecraft:snowflake ~-1.91 ~0.3 ~1.1 0 0 0 0.04 3 force
particle minecraft:snowflake ~-2.2 ~0.3 ~0.0 0 0 0 0.04 3 force
particle minecraft:snowflake ~-1.91 ~0.3 ~-1.1 0 0 0 0.04 3 force
particle minecraft:snowflake ~-1.1 ~0.3 ~-1.91 0 0 0 0.04 3 force
particle minecraft:snowflake ~-0.0 ~0.3 ~-2.2 0 0 0 0.04 3 force
particle minecraft:snowflake ~1.1 ~0.3 ~-1.91 0 0 0 0.04 3 force
particle minecraft:snowflake ~1.91 ~0.3 ~-1.1 0 0 0 0.04 3 force
particle minecraft:cloud ~ ~0.4 ~ 0.8 0.5 0.8 0.06 18 force
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..3.5] run damage @s 9 minecraft:freeze
effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..3.5] minecraft:slowness 6 3 true
playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.9 1.6
scoreboard players set @s sr_vfx_life 0
