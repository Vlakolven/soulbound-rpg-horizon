tellraw @s {"text": "══════ 📖 GUÍA RÁPIDA SOULBOUND RPG ══════", "color": "white", "bold": true}
tellraw @s {"text": "• Menú rápido: /trigger sr_menu  o  Shift con el Grimorio RPG", "color": "yellow"}
tellraw @s {"text": "• Lanzar hechizo equipado: Shift con la Varita Arcana / Bastón / Daga", "color": "aqua"}
tellraw @s {"text": "• Teletransporte a tu pareja: Shift con el Anillo de Vínculo", "color": "light_purple"}
tellraw @s {"text": "• Bolsa Compartida: pon un ítem en mano izquierda + Shift con la Bolsa", "color": "gold"}
tellraw @s {"text": "• Combo Dúo: Arco Lunar marca enemigos → Espada Solar detona daño extra", "color": "red"}
tellraw @s {"text": "• Comidas Cozy: come Café, Pastel de Fresa, Ramen o Chocolate para buffs RPG", "color": "green"}
tellraw @s [{"text": "[Recibir Kit Inicial]", "color": "aqua", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 9"}, "hover_event": {"action": "show_text", "value": "Entregar objetos básicos"}}, {"text": "  "}, {"text": "« Volver", "color": "yellow", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 1"}, "hover_event": {"action": "show_text", "value": "Volver al Hub"}}]
