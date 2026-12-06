# Cast spell 4: Bola de Fuego
execute unless score @s sr_class matches 2 run tellraw @s {"text": "✖ Necesitas (Mago) para usar Bola de Fuego.", "color": "red"}
execute unless score @s sr_class matches 2 run return 0
execute if score @s sr_cd_spell matches 1.. run tellraw @s {"text": "⏳ Hechizo en enfriamiento...", "color": "gray"}
execute if score @s sr_cd_spell matches 1.. run return 0
scoreboard players set @s sr_cost 30
execute if score @s sr_sk_m3 matches 1.. run scoreboard players set @s sr_cost 22
execute if score @s sr_mana < @s sr_cost run tellraw @s {"text": "💧 Maná insuficiente. Usa una Poción de Maná o espera un momento.", "color": "aqua"}
execute if score @s sr_mana < @s sr_cost run return 0
scoreboard players operation @s sr_mana -= @s sr_cost
scoreboard players set @s sr_cd_spell 100
execute if score @s sr_sk_m4 matches 1.. run scoreboard players set @s sr_cd_spell 70
scoreboard players add @s sr_xp 8
execute if score #quest sr_quest_id matches 4 run scoreboard players add #quest sr_quest_prog 1
execute anchored eyes positioned ^ ^ ^2 run particle minecraft:flame ~ ~ ~ 0.4 0.4 0.4 0.08 30
execute anchored eyes positioned ^ ^ ^4 run particle minecraft:explosion ~ ~ ~ 0.5 0.5 0.5 0.1 5
execute anchored eyes positioned ^ ^ ^4 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..4.5] run damage @s 8 minecraft:on_fire
execute anchored eyes positioned ^ ^ ^4 run effect give @e[type=!minecraft:player,distance=..4.5] minecraft:slowness 3 1 true
playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 1 0.9
tellraw @s {"text": "🔥 ¡Bola de Fuego Arcana!", "color": "gold", "bold": true}
