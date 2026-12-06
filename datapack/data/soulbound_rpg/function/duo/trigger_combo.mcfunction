scoreboard players set @s sr_cd_combo 30
execute unless score @s sr_sk_c5 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 7 minecraft:magic
execute if score @s sr_sk_c5 matches 1.. as @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run damage @s 14 minecraft:magic
execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:flame ~ ~1 ~ 0.6 0.6 0.6 0.15 24 force
execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:soul_fire_flame ~ ~1 ~ 0.6 0.6 0.6 0.15 20 force
execute at @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] run particle minecraft:heart ~ ~1.6 ~ 0.4 0.4 0.4 0.05 10 force
tag @e[tag=sr_moon_mark,distance=..5,limit=1,sort=nearest] remove sr_moon_mark
playsound minecraft:entity.player.attack.crit player @a[distance=..20] ~ ~ ~ 1 1.3
scoreboard players add @s sr_xp 18
function soulbound_rpg:duo/add_bond_10
tellraw @a[distance=..24] {"text": "☀🌙 ¡COMBO SOLAR-LUNAR! Daño mágico en pareja (+18 XP).", "color": "gold", "bold": true}
