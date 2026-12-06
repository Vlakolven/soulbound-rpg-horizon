# Cast spell 24: Fénix Dual
execute unless score @s sr_sk_a5 matches 1.. run tellraw @s {"text": "✖ Necesitas (Arcana 5) para usar Fénix Dual.", "color": "red"}
execute unless score @s sr_sk_a5 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 70
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 52
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 400
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 320
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 260
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:instant_health 1 3 true
effect give @s minecraft:absorption 25 3 true
effect give @s minecraft:fire_resistance 40 0 true
effect give @s minecraft:strength 18 1 true
effect give @a[tag=sr_partner] minecraft:instant_health 1 3 true
effect give @a[tag=sr_partner] minecraft:absorption 25 3 true
effect give @a[tag=sr_partner] minecraft:fire_resistance 40 0 true
effect give @a[tag=sr_partner] minecraft:strength 18 1 true
scoreboard players set @a[tag=sr_partner] sr_downed 0
function soulbound_rpg:duo/add_bond_10
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_phoenix"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 30
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
execute rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
execute at @a[tag=sr_partner,distance=0.1..100] rotated as @a[tag=sr_partner,distance=0.1..100,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_phoenix"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_life 30
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
title @a times 5 35 12
title @a title {text:"🔥 FINAL SMASH: FÉNIX DUAL 🔥",color:"gold",bold:true}
title @a subtitle {text:"¡RENACIMIENTO Y FUEGO SAGRADO DE LA PAREJA!",color:"light_purple"}
playsound minecraft:entity.ender_dragon.growl player @a ~ ~ ~ 0.6 1.3
tellraw @a {"text": "🔥♥ ¡FÉNIX DUAL! Alas de fuego sagrado envuelven a ambos.", "color": "gold", "bold": true}
