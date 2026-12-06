# Cast spell 5: Luz Curativa
execute unless score @s sr_class matches 3 run tellraw @s {"text": "✖ Necesitas (Sanador) para usar Luz Curativa.", "color": "red"}
execute unless score @s sr_class matches 3 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 25
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 18
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 130
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 104
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 84
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
effect give @s minecraft:instant_health 1 1 true
effect give @s minecraft:regeneration 8 1 true
effect clear @s minecraft:poison
effect clear @s minecraft:wither
effect give @a[tag=sr_partner,distance=..28] minecraft:instant_health 1 1 true
effect give @a[tag=sr_partner,distance=..28] minecraft:regeneration 8 1 true
effect clear @a[tag=sr_partner,distance=..28] minecraft:poison
effect clear @a[tag=sr_partner,distance=..28] minecraft:wither
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_heal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 20
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
execute at @a[tag=sr_partner,distance=0.1..28] run summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_heal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_life 20
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:block.beacon.power_select player @a[distance=..28] ~ ~ ~ 0.9 1.4
tellraw @s {"text": "💚 ¡Luz Curativa envuelve a la pareja!", "color": "green", "bold": true}
