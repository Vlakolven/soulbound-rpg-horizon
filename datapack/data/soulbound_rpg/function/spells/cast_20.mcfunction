# Cast spell 20: Torbellino de Espada
execute unless score @s sr_sk_c4 matches 1.. run tellraw @s {"text": "✖ Necesitas (Combate 4) para usar Torbellino de Espada.", "color": "red"}
execute unless score @s sr_sk_c4 matches 1.. run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 32
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 24
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 150
execute if score @s sr_class matches 10 run scoreboard players set @s sr_cd_spell 120
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 97
scoreboard players add @s sr_xp 10
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute if score @s sr_sk_m5 matches 1.. as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,distance=..6] run damage @s 3 minecraft:magic
scoreboard players set @s sr_trail_vortex 16
effect give @s minecraft:speed 3 1 true
playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1 1.0
tellraw @s {"text": "🌪 ¡Torbellino de Espada corta en 360°!", "color": "red", "bold": true}
