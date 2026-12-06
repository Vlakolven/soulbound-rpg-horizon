execute if score #quest sr_quest_id matches 6 run scoreboard players add #quest sr_quest_prog 1
scoreboard players add @s sr_xp 14
execute if score @s sr_food_kind matches 1 run effect give @s minecraft:haste 90 1 true
execute if score @s sr_food_kind matches 1 run effect give @s minecraft:speed 90 0 true
execute if score @s sr_food_kind matches 1 run scoreboard players add @s sr_mana 35
execute if score @s sr_food_kind matches 1 run tellraw @s {"text": "☕ ¡Café Especial! Prisa II, Velocidad y +35 Maná.", "color": "gold"}
execute if score @s sr_food_kind matches 2 run effect give @s minecraft:regeneration 25 1 true
execute if score @s sr_food_kind matches 2 run effect give @s minecraft:absorption 90 1 true
execute if score @s sr_food_kind matches 2 run particle minecraft:heart ~ ~1.5 ~ 0.5 0.5 0.5 0.1 12 force
execute if score @s sr_food_kind matches 2 run tellraw @s {"text": "🍰 ¡Pastel de Fresa! Regeneración II y Absorción II.", "color": "light_purple"}
execute if score @s sr_food_kind matches 3 run effect give @s minecraft:strength 90 0 true
execute if score @s sr_food_kind matches 3 run effect give @s minecraft:resistance 90 0 true
execute if score @s sr_food_kind matches 3 run tellraw @s {"text": "🍜 ¡Ramen Caliente! Fuerza y Resistencia 90s.", "color": "red"}
execute if score @s sr_food_kind matches 4 run effect give @s minecraft:regeneration 30 0 true
execute if score @s sr_food_kind matches 4 run effect give @s minecraft:fire_resistance 90 0 true
execute if score @s sr_food_kind matches 4 run scoreboard players add @s sr_mana 45
execute if score @s sr_food_kind matches 4 run tellraw @s {"text": "🍫 ¡Chocolate Caliente! Calidez, Regeneración y +45 Maná.", "color": "gold"}
execute if score @s sr_food_kind matches 5 run scoreboard players add @s sr_mana 75
execute if score @s sr_food_kind matches 5 run particle minecraft:enchant ~ ~1 ~ 0.5 0.6 0.5 0.4 25 force
execute if score @s sr_food_kind matches 5 run tellraw @s {"text": "🧪 ¡Poción de Maná! +75 Maná restaurado.", "color": "aqua"}
execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max
