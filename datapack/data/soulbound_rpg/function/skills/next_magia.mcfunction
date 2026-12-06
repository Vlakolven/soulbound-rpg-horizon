execute unless score @s sr_sk_m1 matches 1.. run return run function soulbound_rpg:skills/unlock_6
execute unless score @s sr_sk_m2 matches 1.. run return run function soulbound_rpg:skills/unlock_7
execute unless score @s sr_sk_m3 matches 1.. run return run function soulbound_rpg:skills/unlock_8
execute unless score @s sr_sk_m4 matches 1.. run return run function soulbound_rpg:skills/unlock_9
execute unless score @s sr_sk_m5 matches 1.. run return run function soulbound_rpg:skills/unlock_10
tellraw @s {"text": "✔ ¡Ya completaste al 100% esta rama del árbol!", "color": "gold"}
