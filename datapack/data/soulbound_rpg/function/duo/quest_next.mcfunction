scoreboard players add #quest sr_quest_id 1
execute if score #quest sr_quest_id matches 7.. run scoreboard players set #quest sr_quest_id 1
scoreboard players set #quest sr_quest_prog 0
execute if score #quest sr_quest_id matches 1 run scoreboard players set #quest sr_quest_goal 10
execute if score #quest sr_quest_id matches 2 run scoreboard players set #quest sr_quest_goal 30
execute if score #quest sr_quest_id matches 3 run scoreboard players set #quest sr_quest_goal 400
execute if score #quest sr_quest_id matches 4 run scoreboard players set #quest sr_quest_goal 6
execute if score #quest sr_quest_id matches 5 run scoreboard players set #quest sr_quest_goal 2
execute if score #quest sr_quest_id matches 6 run scoreboard players set #quest sr_quest_goal 2
execute if score #quest sr_quest_id matches 1 run bossbar set soulbound_rpg:couple name {text:"📜 MISIÓN: Derrotar 10 Mobs (+140 XP)",color:"gold",bold:true}
execute if score #quest sr_quest_id matches 2 run bossbar set soulbound_rpg:couple name {text:"📜 MISIÓN: Minar 30 Bloques (+140 XP)",color:"gold",bold:true}
execute if score #quest sr_quest_id matches 3 run bossbar set soulbound_rpg:couple name {text:"📜 MISIÓN: Explorar 400 Bloques (+140 XP)",color:"gold",bold:true}
execute if score #quest sr_quest_id matches 4 run bossbar set soulbound_rpg:couple name {text:"📜 MISIÓN: Lanzar 6 Hechizos (+140 XP)",color:"gold",bold:true}
execute if score #quest sr_quest_id matches 5 run bossbar set soulbound_rpg:couple name {text:"📜 MISIÓN: Usar Anillo o Cartas x2 (+140 XP)",color:"light_purple",bold:true}
execute if score #quest sr_quest_id matches 6 run bossbar set soulbound_rpg:couple name {text:"📜 MISIÓN: Comer 2 Comidas Cozy (+140 XP)",color:"light_purple",bold:true}
tellraw @a [{"text": "📜 ¡Nueva Misión visible arriba en pantalla! ", "color": "gold", "bold": true}, {"text": "[Ver Detalles]", "color": "yellow", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 6"}, "hover_event": {"action": "show_text", "value": "Abrir Reto Diario"}}]
