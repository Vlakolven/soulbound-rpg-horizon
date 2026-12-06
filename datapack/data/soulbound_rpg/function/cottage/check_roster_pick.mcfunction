clear @s *[minecraft:custom_data~{sr_roster_ui:1b}]
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:1}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_1
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:2}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_2
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:3}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_3
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:4}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_4
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:5}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_5
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:6}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_6
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:7}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_7
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:8}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_8
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:9}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_9
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_roster:10}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:classes/select_10
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_roster_chest,distance=..12] run function soulbound_rpg:cottage/fill_roster
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:21}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:rpg/add_str
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:22}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:rpg/add_int
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:23}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:rpg/add_vit
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:24}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:rpg/add_agi
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:31}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:skills/next_combate
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:32}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:skills/next_magia
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:33}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:skills/next_exploracion
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:34}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:skills/next_pareja
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:35}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:skills/next_elemental
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:36}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:skills/next_arcana
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
execute store result score @s sr_tmp run clear @s *[minecraft:custom_data~{sr_upg:12}]
execute if score @s sr_tmp matches 1.. run function soulbound_rpg:rpg/respec
execute if score @s sr_tmp matches 1.. at @e[type=minecraft:marker,tag=sr_upg_chest,distance=..12] run function soulbound_rpg:cottage/fill_upgrades
