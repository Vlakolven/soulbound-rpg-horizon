# Cast spell 23: Latido Compartido
execute unless score @s sr_sk_d5 matches 1.. run tellraw @s {"text": "✖ Necesitas (Pareja 5) para usar Latido Compartido.", "color": "red"}
execute unless score @s sr_sk_d5 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 40
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 30
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 200
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 160
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 130
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:instant_health 1 1 true
effect give @s minecraft:regeneration 12 1 true
effect give @s minecraft:speed 12 0 true
effect give @a[tag=sr_partner] minecraft:instant_health 1 1 true
effect give @a[tag=sr_partner] minecraft:regeneration 12 1 true
effect give @a[tag=sr_partner] minecraft:strength 12 0 true
effect give @a[tag=sr_partner] minecraft:speed 12 0 true
scoreboard players add @a[tag=sr_partner] sr_mana 30
function soulbound_rpg:duo/add_bond_10
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_portal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 16
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:block.amethyst_block.chime player @a[tag=sr_partner] ~ ~ ~ 1 1.4
tellraw @a[tag=sr_partner] {"text": "💖 ¡Latido Compartido cura, buffea y comparte +30 Maná entre ambos!", "color": "light_purple", "bold": true}
