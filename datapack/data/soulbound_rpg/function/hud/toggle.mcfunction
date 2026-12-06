scoreboard players add @s sr_hud_off 1
execute if score @s sr_hud_off matches 2.. run scoreboard players set @s sr_hud_off 0
execute if score @s sr_hud_off matches 0 run tellraw @s {"text": "✔ HUD RPG activado.", "color": "green"}
execute if score @s sr_hud_off matches 1 run tellraw @s {"text": "✖ HUD RPG oculto.", "color": "gray"}
