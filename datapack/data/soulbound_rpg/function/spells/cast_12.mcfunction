# Cast spell 12: Fisura de Magma
execute unless score @s sr_sk_el2 matches 1.. run tellraw @s {"text": "✖ Necesitas (Elemental 2) para usar Fisura de Magma.", "color": "red"}
execute unless score @s sr_sk_el2 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 35
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 26
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 160
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 128
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 104
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
execute positioned ^ ^ ^1.0 run summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_fissure"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 20
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
execute positioned ^ ^ ^1.0 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:entity.ravager.attack player @a[distance=..24] ~ ~ ~ 0.9 0.6
tellraw @s {"text": "🌋 ¡Fisura de Magma parte la tierra!", "color": "gold", "bold": true}
