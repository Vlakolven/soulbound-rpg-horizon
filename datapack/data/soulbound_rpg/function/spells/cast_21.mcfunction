# Cast spell 21: Guardianes Espectrales
execute unless score @s sr_sk_a3 matches 1.. run tellraw @s {"text": "✖ Necesitas (Arcana 3) para usar Guardianes Espectrales.", "color": "red"}
execute unless score @s sr_sk_a3 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 50
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 37
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 320
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 256
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 208
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
summon minecraft:wolf ~1.5 ~ ~ {Tags:["sr_ally"],CustomName:"Lobo Espectral",CustomNameVisible:1b}
summon minecraft:wolf ~-1.5 ~ ~ {Tags:["sr_ally"],CustomName:"Lobo Espectral",CustomNameVisible:1b}
effect give @e[tag=sr_ally,distance=..5] minecraft:strength 45 1 true
effect give @e[tag=sr_ally,distance=..5] minecraft:resistance 45 1 true
effect give @e[tag=sr_ally,distance=..5] minecraft:glowing 45 0 true
particle minecraft:soul ~ ~1 ~ 1.5 0.8 1.5 0.08 40 force
playsound minecraft:particle.soul_escape player @a[distance=..24] ~ ~ ~ 1 0.9
tellraw @s {"text": "👻 ¡Dos Guardianes Espectrales responden a tu llamado!", "color": "dark_aqua", "bold": true}
