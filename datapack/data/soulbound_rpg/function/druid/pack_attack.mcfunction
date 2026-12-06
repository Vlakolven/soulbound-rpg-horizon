scoreboard players set @s sr_tmp 1
effect give @e[tag=sr_beast,distance=..35] minecraft:speed 8 2 true
effect give @e[tag=sr_beast,distance=..35] minecraft:strength 8 2 true
effect give @e[tag=sr_beast,distance=..35] minecraft:glowing 5 0 true
execute as @e[tag=sr_beast,distance=..30] at @s if entity @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..18] facing entity @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..18,limit=1,sort=nearest] feet run tp @s ^ ^0.25 ^1.8
execute at @e[tag=sr_beast,distance=..30] run particle minecraft:happy_villager ~ ~0.8 ~ 0.5 0.5 0.5 0.1 12 force
playsound minecraft:entity.wolf.ambient player @a[distance=..24] ~ ~ ~ 1 0.9
tellraw @s {"text": "🌿⚔ ¡A LA CARGA, BESTIAS! Tu manada embiste a los enemigos.", "color": "green", "bold": true}
