# Cast spell 3: Grito de Guerra
execute unless score @s sr_class matches 1 run tellraw @s {"text": "✖ Necesitas (Guerrero) para usar Grito de Guerra.", "color": "red"}
execute unless score @s sr_class matches 1 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 25
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 18
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 160
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 112
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
effect give @s minecraft:strength 12 1 true
effect give @s minecraft:absorption 12 1 true
effect give @a[tag=sr_partner,distance=..20] minecraft:strength 12 0 true
effect give @a[tag=sr_partner,distance=..20] minecraft:absorption 12 1 true
effect give @e[type=!minecraft:player,distance=..8] minecraft:weakness 6 0 true
particle minecraft:angry_villager ~ ~1.2 ~ 1.5 0.6 1.5 0.1 20
playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.7 1.1
tellraw @s {"text": "⚔ ¡Grito de Guerra potencia al equipo!", "color": "red", "bold": true}
