# Cast spell 5: Luz Curativa
execute unless score @s sr_class matches 3 run tellraw @s {"text": "✖ Necesitas (Sanador) para usar Luz Curativa.", "color": "red"}
execute unless score @s sr_class matches 3 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 25
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 18
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 140
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 98
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:instant_health 1 1 true
effect give @s minecraft:regeneration 8 1 true
effect clear @s minecraft:poison
effect clear @s minecraft:wither
effect give @a[tag=sr_partner,distance=..25] minecraft:instant_health 1 1 true
effect give @a[tag=sr_partner,distance=..25] minecraft:regeneration 8 1 true
effect clear @a[tag=sr_partner,distance=..25] minecraft:poison
effect clear @a[tag=sr_partner,distance=..25] minecraft:wither
particle minecraft:heart ~ ~1.5 ~ 1.2 0.8 1.2 0.1 20
execute at @a[tag=sr_partner,distance=..25] run particle minecraft:heart ~ ~1.5 ~ 0.8 0.8 0.8 0.1 16
playsound minecraft:block.beacon.power_select player @a[distance=..25] ~ ~ ~ 0.8 1.4
tellraw @s {"text": "💚 ¡Luz Curativa sana a ambos!", "color": "green", "bold": true}
