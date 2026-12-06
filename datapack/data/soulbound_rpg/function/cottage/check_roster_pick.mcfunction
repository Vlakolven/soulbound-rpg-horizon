clear @s *[minecraft:custom_data~{sr_roster_ui:1b}]
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:1}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_1
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:2}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_2
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:3}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_3
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:4}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_4
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:5}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_5
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:6}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_6
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:7}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_7
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:8}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_8
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:9}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_9
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:10}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_10
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/fill_roster
