execute unless score @s sr_sk_c1 matches 1.. run return run function soulbound_rpg:skills/unlock_1
execute unless score @s sr_sk_c2 matches 1.. run return run function soulbound_rpg:skills/unlock_2
execute unless score @s sr_sk_c3 matches 1.. run return run function soulbound_rpg:skills/unlock_3
execute unless score @s sr_sk_c4 matches 1.. run return run function soulbound_rpg:skills/unlock_4
execute unless score @s sr_sk_c5 matches 1.. run return run function soulbound_rpg:skills/unlock_5
tellraw @s {"text": "✔ ¡Ya completaste al 100% esta rama del árbol!", "color": "gold"}
