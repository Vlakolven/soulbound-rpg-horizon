data modify storage soulbound_rpg:duo pouch set from entity @s Inventory[{Slot:-106b}]
item replace entity @s weapon.offhand with minecraft:air
playsound minecraft:item.bundle.insert player @s ~ ~ ~ 1 1.1
particle minecraft:happy_villager ~ ~1 ~ 0.4 0.4 0.4 0.05 12 force
tag @s add sr_pouch_done
tellraw @a[tag=sr_partner] {"text": "🎒♥ Objeto guardado en la Bolsa Compartida.", "color": "gold"}
