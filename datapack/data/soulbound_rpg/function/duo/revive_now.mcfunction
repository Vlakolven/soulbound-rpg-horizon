scoreboard players set @s sr_downed 0
effect clear @s minecraft:slowness
effect clear @s minecraft:glowing
effect give @s minecraft:instant_health 1 2 true
effect give @s minecraft:regeneration 8 1 true
effect give @s minecraft:absorption 15 1 true
execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:instant_health 1 4 true
execute if entity @a[tag=sr_partner,distance=0.1..4,scores={sr_sk_d3=1..}] run effect give @s minecraft:absorption 20 2 true
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_portal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 16
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:item.totem.use player @a[distance=..20] ~ ~ ~ 0.7 1.2
scoreboard players add @a[tag=sr_partner,distance=0.1..4] sr_xp 45
function soulbound_rpg:duo/add_bond_10
tellraw @a [{"text": "♥ ¡RESCATE COMPLETADO! ", "color": "light_purple", "bold": true}, {"selector": "@s", "color": "green"}, {"text": " fue revivido por su pareja (+45 XP).", "color": "white"}]
