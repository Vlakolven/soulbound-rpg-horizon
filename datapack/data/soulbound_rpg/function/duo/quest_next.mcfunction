scoreboard players add #quest sr_quest_id 1
execute if score #quest sr_quest_id matches 7.. run scoreboard players set #quest sr_quest_id 1
scoreboard players set #quest sr_quest_prog 0
execute if score #quest sr_quest_id matches 1 run scoreboard players set #quest sr_quest_goal 10
execute if score #quest sr_quest_id matches 2 run scoreboard players set #quest sr_quest_goal 30
execute if score #quest sr_quest_id matches 3 run scoreboard players set #quest sr_quest_goal 400
execute if score #quest sr_quest_id matches 4 run scoreboard players set #quest sr_quest_goal 5
execute if score #quest sr_quest_id matches 5 run scoreboard players set #quest sr_quest_goal 2
execute if score #quest sr_quest_id matches 6 run scoreboard players set #quest sr_quest_goal 2
tellraw @a [{"text": "📜 ¡Nuevo Reto en Pareja disponible! ", "color": "gold", "bold": true}, {"text": "[Ver Reto]", "color": "yellow", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 6"}, "hover_event": {"action": "show_text", "value": "Abrir ventana de Reto Diario"}}]
