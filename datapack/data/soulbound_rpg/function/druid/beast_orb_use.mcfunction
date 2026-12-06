execute if score @s sr_cd_beast matches 1.. run return 0
scoreboard players set @s sr_cd_beast 15
tag @s add sr_druid_owner
scoreboard players set @s sr_tmp 0
tag @e[tag=sr_beast_cand] remove sr_beast_cand
tag @e[type=minecraft:wolf,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:fox,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:polar_bear,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:cat,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:panda,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:horse,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:llama,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:goat,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:cow,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:sheep,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:pig,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:chicken,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:bee,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:iron_golem,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
tag @e[type=minecraft:axolotl,tag=!sr_beast,distance=..9,limit=1,sort=nearest] add sr_beast_cand
execute store result score @s sr_beasts if entity @e[tag=sr_beast]
execute if entity @e[tag=sr_beast_cand] if score @s sr_beasts matches ..3 run function soulbound_rpg:druid/capture_now
execute if score @s sr_tmp matches 0 if score @s sr_beasts matches 1.. run function soulbound_rpg:druid/pack_attack
execute if score @s sr_tmp matches 0 if score @s sr_beasts matches 0 run tellraw @s {"text": "🌿 Acércate a menos de 9 bloques de un animal (lobo, zorro, oso, panda, vaca, gato, etc.) y haz Clic Derecho con el Orbe de Bestias para capturarlo.", "color": "green"}
tag @e[tag=sr_beast_cand] remove sr_beast_cand
