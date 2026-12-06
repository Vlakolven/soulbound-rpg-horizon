execute unless score @s sr_xp >= @s sr_xp_next run return 0
scoreboard players operation @s sr_xp -= @s sr_xp_next
scoreboard players add @s sr_level 1
scoreboard players add @s sr_sp 1
scoreboard players add @s sr_xp_next 50
scoreboard players operation @s sr_mana = @s sr_mana_max
effect give @s minecraft:instant_health 1 1 true
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.8 1.0 0.8 0.15 40
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.2
tellraw @s [{"text": "✦ ¡SUBISTE A NIVEL ", "color": "gold", "bold": true}, {"score": {"name": "@s", "objective": "sr_level"}, "color": "yellow", "bold": true}, {"text": "! (+1 SP) ", "color": "gold", "bold": true}, {"text": "[Gastar SP en Árbol]", "color": "green", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 3"}, "hover_event": {"action": "show_text", "value": "Abrir Árbol de Habilidades"}}]
