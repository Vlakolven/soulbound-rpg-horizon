# Detect eating cozy foods & mana elixir by tracking stack count drop in mainhand
scoreboard players set @s sr_tmp 0
execute if predicate soulbound_rpg:hold_cozy_coffee run scoreboard players set @s sr_tmp 1
execute if predicate soulbound_rpg:hold_strawberry_cake run scoreboard players set @s sr_tmp 2
execute if predicate soulbound_rpg:hold_spicy_ramen run scoreboard players set @s sr_tmp 3
execute if predicate soulbound_rpg:hold_hot_chocolate run scoreboard players set @s sr_tmp 4
execute if predicate soulbound_rpg:hold_mana_potion run scoreboard players set @s sr_tmp 5
execute store result score @s sr_slot run data get entity @s SelectedItemSlot
execute store result score @s sr_food_cnt run data get entity @s SelectedItem.count
execute if score @s sr_tmp matches 0 run scoreboard players set @s sr_food_cnt 0
execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={Age:0s}] if score @s sr_tmp = @s sr_food_kind if score @s sr_food_cnt < @s sr_food_prev run function soulbound_rpg:items/apply_food
execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={Age:0s}] if score @s sr_tmp matches 0 if score @s sr_food_prev matches 1 unless items entity @s weapon.mainhand * run function soulbound_rpg:items/apply_food
execute if score @s sr_slot = @s sr_slot_prev if score @s sr_food_kind matches 1.. unless entity @e[type=minecraft:item,distance=..3,nbt={Age:0s}] if score @s sr_tmp matches 0 if score @s sr_food_prev matches 1 if items entity @s weapon.mainhand minecraft:glass_bottle run function soulbound_rpg:items/apply_food
scoreboard players operation @s sr_slot_prev = @s sr_slot
scoreboard players operation @s sr_food_kind = @s sr_tmp
scoreboard players operation @s sr_food_prev = @s sr_food_cnt
