execute unless score @s sr_sk_el1 matches 1.. run return run function soulbound_rpg:skills/unlock_21
execute unless score @s sr_sk_el2 matches 1.. run return run function soulbound_rpg:skills/unlock_22
execute unless score @s sr_sk_el3 matches 1.. run return run function soulbound_rpg:skills/unlock_23
execute unless score @s sr_sk_el4 matches 1.. run return run function soulbound_rpg:skills/unlock_24
execute unless score @s sr_sk_el5 matches 1.. run return run function soulbound_rpg:skills/unlock_25
tellraw @s {"text": "✔ ¡Ya completaste al 100% esta rama del árbol!", "color": "gold"}
