# Cast spell 8: Égida Sagrada
execute unless score @s sr_class matches 6 run tellraw @s {"text": "✖ Necesitas (Paladín) para usar Égida Sagrada.", "color": "red"}
execute unless score @s sr_class matches 6 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 35
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 26
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 200
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 140
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:resistance 10 1 true
effect give @s minecraft:absorption 15 2 true
effect give @a[tag=sr_partner,distance=..25] minecraft:resistance 10 1 true
effect give @a[tag=sr_partner,distance=..25] minecraft:absorption 15 2 true
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..5] run damage @s 4 minecraft:magic
particle minecraft:totem_of_undying ~ ~1 ~ 1.5 1.0 1.5 0.15 35
playsound minecraft:item.shield.block player @a[distance=..25] ~ ~ ~ 1 0.8
tellraw @s {"text": "🛡 ¡Égida Sagrada protege a la pareja!", "color": "gold", "bold": true}
