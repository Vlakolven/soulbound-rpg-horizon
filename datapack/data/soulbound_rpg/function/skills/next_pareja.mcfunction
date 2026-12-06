execute unless score @s sr_sk_d1 matches 1.. run return run function soulbound_rpg:skills/unlock_16
execute unless score @s sr_sk_d2 matches 1.. run return run function soulbound_rpg:skills/unlock_17
execute unless score @s sr_sk_d3 matches 1.. run return run function soulbound_rpg:skills/unlock_18
execute unless score @s sr_sk_d4 matches 1.. run return run function soulbound_rpg:skills/unlock_19
execute unless score @s sr_sk_d5 matches 1.. run return run function soulbound_rpg:skills/unlock_20
tellraw @s {"text": "✔ ¡Ya completaste al 100% esta rama del árbol!", "color": "gold"}
