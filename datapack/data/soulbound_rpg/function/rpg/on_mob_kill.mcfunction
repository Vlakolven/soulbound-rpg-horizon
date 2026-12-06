scoreboard players add @s sr_xp 24
execute if score @s sr_near_duo matches 1 if score @s sr_sk_d4 matches 1.. run scoreboard players add @s sr_xp 10
execute if score @s sr_class matches 7 run effect give @s minecraft:regeneration 3 1 true
execute if score @s sr_sk_c3 matches 1.. run effect give @s minecraft:strength 5 1 true
execute if score @s sr_sk_c3 matches 1.. run effect give @s minecraft:speed 5 0 true
execute if score #quest sr_quest_id matches 1 run scoreboard players add #quest sr_quest_prog 1
function soulbound_rpg:rpg/check_levelup
