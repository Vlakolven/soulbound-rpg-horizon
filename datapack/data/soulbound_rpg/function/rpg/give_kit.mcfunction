function soulbound_rpg:rpg/give_guide_book
give @s soulbound_rpg:rpg_grimoire[minecraft:custom_name={text:"✦ Menú RPG (Clic Derecho) ✦",color:"light_purple",bold:true}] 1
give @s soulbound_rpg:arcane_wand[minecraft:custom_name={text:"🪄 Varita Arcana (Clic Derecho = Hechizo)",color:"aqua",bold:true}] 1
give @s soulbound_rpg:soul_ring[minecraft:custom_name={text:"💍 Anillo de Vínculo (Mano Izq = Aura | Clic Der = TP)",color:"light_purple",bold:true}] 1
give @s soulbound_rpg:duo_pouch[minecraft:custom_name={text:"🎒 Bolsa Compartida (Clic Derecho)",color:"gold",bold:true}] 1
give @s soulbound_rpg:cozy_coffee 2
give @s soulbound_rpg:strawberry_cake 2
give @s soulbound_rpg:love_letter 2
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.2
tellraw @s [{"text": "🎁 ¡Listo para jugar! ", "color": "gold", "bold": true}, {"text": "Usa Clic Derecho en tu Varita, Anillo o Menú. ", "color": "white"}, {"text": "[🏠 CREAR CABAÑA CON 3 COFRES VISUALES]", "color": "green", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 506"}, "hover_event": {"action": "show_text", "value": "Construye el Refugio Soulbound con Roster de Clases, Armería de Reliquias y Mejoras"}}]
