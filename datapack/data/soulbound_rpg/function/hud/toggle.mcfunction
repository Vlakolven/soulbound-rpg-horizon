scoreboard players add @s sr_hud_off 1
execute if score @s sr_hud_off matches 2.. run scoreboard players set @s sr_hud_off 0
execute if score @s sr_hud_off matches 0 run scoreboard objectives setdisplay sidebar sr_mission_ui
execute if score @s sr_hud_off matches 1 run scoreboard objectives setdisplay sidebar
execute if score @s sr_hud_off matches 0 run tellraw @s {"text": "✔ HUD y Misiones visibles.", "color": "green"}
execute if score @s sr_hud_off matches 1 run tellraw @s {"text": "✖ HUD oculto.", "color": "gray"}
