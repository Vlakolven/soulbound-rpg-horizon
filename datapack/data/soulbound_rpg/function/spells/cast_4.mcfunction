# Cast spell 4: Bola de Fuego Arcana
execute unless score @s sr_class matches 2 run tellraw @s {"text": "✖ Necesitas (Mago) para usar Bola de Fuego Arcana.", "color": "red"}
execute unless score @s sr_class matches 2 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 28
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 21
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 90
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 72
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 58
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_fireball"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 24
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
execute anchored eyes positioned ^ ^ ^1.2 rotated as @s run tp @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] ~ ~ ~ ~ ~
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 1 0.9
tellraw @s {"text": "🔥 ¡Bola de Fuego lanzada!", "color": "gold", "bold": true}
