# Cast spell 9: Cosecha de Almas
execute unless score @s sr_class matches 7 run tellraw @s {"text": "✖ Necesitas (Nigromante) para usar Cosecha de Almas.", "color": "red"}
execute unless score @s sr_class matches 7 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 35
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 26
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 160
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 112
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..7] run damage @s 6 minecraft:wither
effect give @e[type=!minecraft:player,distance=..7] minecraft:wither 5 1 true
effect give @s minecraft:regeneration 5 1 true
particle minecraft:soul ~ ~1 ~ 2.0 0.8 2.0 0.08 35
playsound minecraft:particle.soul_escape player @a[distance=..20] ~ ~ ~ 1 0.8
tellraw @s {"text": "💀 ¡Cosecha de Almas drena a tus enemigos!", "color": "dark_aqua", "bold": true}
