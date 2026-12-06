# Cast spell 3: Grito de Guerra
execute unless score @s sr_class matches 1 run tellraw @s {"text": "✖ Necesitas (Guerrero) para usar Grito de Guerra.", "color": "red"}
execute unless score @s sr_class matches 1 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 25
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 18
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 150
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 120
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 97
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:strength 14 1 true
effect give @s minecraft:absorption 14 1 true
effect give @a[tag=sr_partner,distance=..22] minecraft:strength 14 0 true
effect give @a[tag=sr_partner,distance=..22] minecraft:absorption 14 1 true
effect give @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..9] minecraft:weakness 7 0 true
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_warcry"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 12
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:entity.ravager.roar player @a[distance=..24] ~ ~ ~ 0.7 1.1
tellraw @s {"text": "⚔ ¡Grito de Guerra potencia al dúo!", "color": "red", "bold": true}
