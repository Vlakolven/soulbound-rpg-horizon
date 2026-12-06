scoreboard players set @s sr_downed 0
effect clear @s minecraft:slowness
effect clear @s minecraft:glowing
effect give @s minecraft:instant_health 1 2 true
effect give @s minecraft:regeneration 8 1 true
effect give @s minecraft:absorption 15 1 true
execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:instant_health 1 4 true
execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:absorption 20 2 true
particle minecraft:heart ~ ~1.2 ~ 1.0 1.0 1.0 0.1 35
playsound minecraft:item.totem.use player @a[distance=..16] ~ ~ ~ 0.7 1.2
scoreboard players add @a[tag=sr_partner,distance=0.1..4] sr_xp 35
tellraw @a [{"text": "♥ ¡RESCATE COMPLETADO! ", "color": "light_purple", "bold": true}, {"selector": "@s", "color": "green"}, {"text": " fue revivido por su pareja (+35 XP).", "color": "white"}]
