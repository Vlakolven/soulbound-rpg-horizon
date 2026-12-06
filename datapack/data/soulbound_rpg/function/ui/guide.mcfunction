tellraw @s {"text": "══════ 📖 GUÍA SOULBOUND RPG v2.0 ══════", "color": "white", "bold": true}
tellraw @s {"text": "• Menú: /trigger sr_menu  o  Shift con el Grimorio RPG", "color": "yellow"}
tellraw @s {"text": "• Hechizo rápido: Shift con Varita Arcana (3 ranuras configurables!)", "color": "aqua"}
tellraw @s {"text": "• Reliquias directas (Shift): Bastón Escarcha=Nova, Reloj=Burbuja Temporal, Orbe=Agujero Negro, Tomo=Rayo Encadenado, Bastón Bosque=Santuario, Pluma=Fénix Dual", "color": "light_purple"}
tellraw @s {"text": "• Fogata Mágica: acércate para regenerar vida y maná rápidamente con corazones", "color": "gold"}
tellraw @s {"text": "• Pergamino de Reinicio (Shift): devuelve tus SP y Atributos para cambiar de build", "color": "green"}
tellraw @s [{"text": "[Kit Inicial]", "color": "aqua", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 9"}, "hover_event": {"action": "show_text", "value": "Recibir objetos básicos"}}, {"text": "  "}, {"text": "« Volver", "color": "yellow", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 1"}, "hover_event": {"action": "show_text", "value": "Volver"}}]
