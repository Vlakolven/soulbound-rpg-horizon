give @s soulbound_rpg:rpg_grimoire 1
give @s soulbound_rpg:soul_ring 1
give @s soulbound_rpg:duo_pouch 1
give @s soulbound_rpg:arcane_wand 1
give @s soulbound_rpg:cozy_coffee 2
give @s soulbound_rpg:strawberry_cake 2
give @s soulbound_rpg:love_letter 2
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.2
tellraw @s [{"text": "🎁 Kit inicial entregado: ", "color": "gold", "bold": true}, {"text": "Grimorio, Anillo de Vínculo, Bolsa Compartida, Varita Arcana, comidas y cartas. ", "color": "white"}, {"text": "¡Sostén un objeto y pulsa Shift para usarlo!", "color": "yellow"}]
