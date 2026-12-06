scoreboard players enable @s sr_menu
scoreboard players enable @s sr_act
scoreboard players add @s sr_mana 3
execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana 3
execute if score @s sr_class matches 10 run scoreboard players add @s sr_mana 2
execute if score @s sr_sk_m2 matches 1.. run scoreboard players add @s sr_mana 2
execute if block ~ ~-1 ~ soulbound_rpg:enchanted_campfire run function soulbound_rpg:duo/campfire_heal
execute if block ~1 ~ ~ soulbound_rpg:enchanted_campfire run function soulbound_rpg:duo/campfire_heal
execute if block ~-1 ~ ~ soulbound_rpg:enchanted_campfire run function soulbound_rpg:duo/campfire_heal
execute if block ~ ~ ~1 soulbound_rpg:enchanted_campfire run function soulbound_rpg:duo/campfire_heal
execute if block ~ ~ ~-1 soulbound_rpg:enchanted_campfire run function soulbound_rpg:duo/campfire_heal
execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max
execute if score @s sr_class matches 1 run effect give @s minecraft:resistance 3 0 true
execute if score @s sr_class matches 4 run effect give @s minecraft:speed 3 0 true
execute if score @s sr_class matches 5 if predicate soulbound_rpg:is_sneaking run effect give @s minecraft:speed 2 1 true
execute if score @s sr_class matches 9 if block ~ ~-1 ~ minecraft:grass_block run effect give @s minecraft:regeneration 3 0 true
execute if score @s sr_sk_c1 matches 1.. run effect give @s minecraft:strength 3 0 true
execute if score @s sr_sk_e2 matches 1.. if predicate soulbound_rpg:hold_pickaxe run effect give @s minecraft:haste 3 1 true
execute if score @s sr_sk_e3 matches 1.. run effect give @s minecraft:speed 3 0 true
execute if score @s sr_sk_e4 matches 1.. run effect give @s minecraft:luck 3 0 true
execute if score @s sr_sk_e4 matches 1.. run effect give @s minecraft:night_vision 12 0 true
execute if score @s sr_sk_e5 matches 1.. run effect give @s minecraft:fire_resistance 4 0 true
scoreboard players set @s sr_near_duo 0
execute if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,distance=0.1..20] run scoreboard players set @s sr_near_duo 1
execute if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,scores={sr_class=8},distance=0.1..35] run scoreboard players set @s sr_near_duo 1
execute if score @s sr_near_duo matches 1 run effect give @s minecraft:regeneration 3 0 true
execute if score @s sr_near_duo matches 1 if score #couple sr_bond_lvl matches 5.. run effect give @s minecraft:regeneration 3 1 true
execute if score @s sr_near_duo matches 1 if score @s sr_sk_d1 matches 1.. run effect give @s minecraft:strength 3 0 true
execute if score #couple sr_bond_lvl matches 3.. if entity @s[tag=sr_partner] if entity @a[tag=sr_partner,distance=0.1..3.5] run particle minecraft:heart ~ ~2.0 ~ 0.35 0.25 0.35 0.02 2 force
execute if predicate soulbound_rpg:off_soul_ring run effect give @s minecraft:regeneration 3 0 true
execute if predicate soulbound_rpg:off_soul_ring run particle minecraft:heart ~ ~1.8 ~ 0.35 0.25 0.35 0.02 2 force
execute if predicate soulbound_rpg:off_healing_charm run effect give @s minecraft:regeneration 3 1 true
execute if predicate soulbound_rpg:off_phoenix_feather run effect give @s minecraft:fire_resistance 4 0 true
execute if predicate soulbound_rpg:off_phoenix_feather run effect give @s minecraft:slow_falling 3 0 true
execute if predicate soulbound_rpg:off_chrono_hourglass run effect give @s minecraft:haste 3 0 true
execute if predicate soulbound_rpg:off_chrono_hourglass run effect give @s minecraft:speed 3 0 true
scoreboard players set @s sr_mine_tot 0
scoreboard players operation @s sr_mine_tot += @s sr_mine_stone
scoreboard players operation @s sr_mine_tot += @s sr_mine_deep
scoreboard players operation @s sr_mine_tot += @s sr_mine_coal
scoreboard players operation @s sr_mine_tot += @s sr_mine_iron
scoreboard players operation @s sr_mine_tot += @s sr_mine_dia
execute if score @s sr_mine_tot > @s sr_mine_prev run scoreboard players add @s sr_xp 6
execute if score @s sr_mine_tot > @s sr_mine_prev if score #quest sr_quest_id matches 2 run scoreboard players add #quest sr_quest_prog 1
scoreboard players operation @s sr_mine_prev = @s sr_mine_tot
scoreboard players operation @s sr_tmp = @s sr_walk
scoreboard players operation @s sr_tmp -= @s sr_walk_prev
execute if score @s sr_tmp matches 1000.. run scoreboard players add @s sr_xp 5
execute if score @s sr_tmp matches 1000.. if score #quest sr_quest_id matches 3 run scoreboard players add #quest sr_quest_prog 10
execute if score @s sr_tmp matches 1000.. run scoreboard players operation @s sr_walk_prev = @s sr_walk
function soulbound_rpg:rpg/check_levelup
function soulbound_rpg:hud/show
