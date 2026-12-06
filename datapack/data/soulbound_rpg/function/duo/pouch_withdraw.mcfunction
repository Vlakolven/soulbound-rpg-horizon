summon minecraft:item ~ ~0.6 ~ {PickupDelay:0s,Item:{id:"minecraft:stone",count:1},Tags:["sr_pouch_drop"]}
data modify entity @e[type=minecraft:item,tag=sr_pouch_drop,limit=1,sort=nearest] Item set from storage soulbound_rpg:duo pouch
tag @e[type=minecraft:item,tag=sr_pouch_drop] remove sr_pouch_drop
data remove storage soulbound_rpg:duo pouch
playsound minecraft:item.bundle.remove_one player @s ~ ~ ~ 1 1.1
particle minecraft:heart ~ ~1 ~ 0.4 0.4 0.4 0.05 10 force
tag @s add sr_pouch_done
tellraw @s {"text": "🎒 ¡Objeto retirado de la Bolsa Compartida!", "color": "green"}
