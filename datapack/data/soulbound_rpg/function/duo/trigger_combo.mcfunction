scoreboard players set @s sr_cd_combo 30
execute unless score @s sr_sk_c4 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 6 minecraft:magic
execute if score @s sr_sk_c4 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 12 minecraft:magic
execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:crit ~ ~1 ~ 0.6 0.6 0.6 0.2 25
execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:heart ~ ~1.5 ~ 0.4 0.4 0.4 0.05 8
tag @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] remove sr_moon_mark
playsound minecraft:entity.player.attack.crit player @a[distance=..16] ~ ~ ~ 1 1.3
scoreboard players add @s sr_xp 15
tellraw @a[distance=..20] {"text": "☀🌙 ¡COMBO SOLAR-LUNAR! Daño extra en pareja (+15 XP).", "color": "gold", "bold": true}
