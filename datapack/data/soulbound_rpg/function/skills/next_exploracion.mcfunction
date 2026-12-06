execute unless score @s sr_sk_e1 matches 1.. run return run function soulbound_rpg:skills/unlock_11
execute unless score @s sr_sk_e2 matches 1.. run return run function soulbound_rpg:skills/unlock_12
execute unless score @s sr_sk_e3 matches 1.. run return run function soulbound_rpg:skills/unlock_13
execute unless score @s sr_sk_e4 matches 1.. run return run function soulbound_rpg:skills/unlock_14
execute unless score @s sr_sk_e5 matches 1.. run return run function soulbound_rpg:skills/unlock_15
tellraw @s {"text": "✔ ¡Ya completaste al 100% esta rama del árbol!", "color": "gold"}
