function soulbound_rpg:rpg/give_grimoire_book
give @s soulbound_rpg:rpg_grimoire 1
give @s soulbound_rpg:soul_ring 1
give @s soulbound_rpg:duo_pouch 1
give @s soulbound_rpg:arcane_wand 1
give @s soulbound_rpg:cozy_coffee 2
give @s soulbound_rpg:strawberry_cake 2
give @s soulbound_rpg:love_letter 2
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.2
tellraw @s [{"text": "🎁 Kit inicial v2.1 entregado! ", "color": "gold", "bold": true}, {"text": "Haz clic derecho en el Libro Grimorio Visual o pulsa ", "color": "white"}, {"text": "[🏠 Crear Cabaña Inicial]", "color": "green", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 506"}, "hover_event": {"action": "show_text", "value": "Construye el Refugio Soulbound con Roster visual y cofre"}}]
