# Recompute max_health, armor, attack_damage, movement_speed, mana_max from class + skills + 4 attributes
scoreboard players set @s sr_mana_max 100
execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana_max 60
execute if score @s sr_class matches 3 run scoreboard players add @s sr_mana_max 25
execute if score @s sr_class matches 7 run scoreboard players add @s sr_mana_max 30
execute if score @s sr_class matches 8 run scoreboard players add @s sr_mana_max 25
execute if score @s sr_class matches 9 run scoreboard players add @s sr_mana_max 20
execute if score @s sr_class matches 10 run scoreboard players add @s sr_mana_max 40
execute if score @s sr_sk_m1 matches 1.. run scoreboard players add @s sr_mana_max 40
execute if score @s sr_sk_m5 matches 1.. run scoreboard players add @s sr_mana_max 30
scoreboard players operation @s sr_tmp = @s sr_int
scoreboard players set #twelve sr_tmp 12
scoreboard players operation @s sr_tmp *= #twelve sr_tmp
scoreboard players operation @s sr_mana_max += @s sr_tmp
scoreboard players set @s sr_tmp 20
execute if score @s sr_class matches 1 run scoreboard players add @s sr_tmp 6
execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4
execute if score @s sr_sk_e1 matches 1.. run scoreboard players add @s sr_tmp 8
execute if score @s sr_sk_e5 matches 1.. run scoreboard players add @s sr_tmp 4
scoreboard players operation @s sr_tmp += @s sr_vit
scoreboard players operation @s sr_tmp += @s sr_vit
execute if score @s sr_tmp matches 57.. run scoreboard players set @s sr_tmp 56
execute if score @s sr_tmp matches 20 run attribute @s minecraft:max_health base set 20
execute if score @s sr_tmp matches 22 run attribute @s minecraft:max_health base set 22
execute if score @s sr_tmp matches 24 run attribute @s minecraft:max_health base set 24
execute if score @s sr_tmp matches 26 run attribute @s minecraft:max_health base set 26
execute if score @s sr_tmp matches 28 run attribute @s minecraft:max_health base set 28
execute if score @s sr_tmp matches 30 run attribute @s minecraft:max_health base set 30
execute if score @s sr_tmp matches 32 run attribute @s minecraft:max_health base set 32
execute if score @s sr_tmp matches 34 run attribute @s minecraft:max_health base set 34
execute if score @s sr_tmp matches 36 run attribute @s minecraft:max_health base set 36
execute if score @s sr_tmp matches 38 run attribute @s minecraft:max_health base set 38
execute if score @s sr_tmp matches 40 run attribute @s minecraft:max_health base set 40
execute if score @s sr_tmp matches 42 run attribute @s minecraft:max_health base set 42
execute if score @s sr_tmp matches 44 run attribute @s minecraft:max_health base set 44
execute if score @s sr_tmp matches 46 run attribute @s minecraft:max_health base set 46
execute if score @s sr_tmp matches 48 run attribute @s minecraft:max_health base set 48
execute if score @s sr_tmp matches 50 run attribute @s minecraft:max_health base set 50
execute if score @s sr_tmp matches 52 run attribute @s minecraft:max_health base set 52
execute if score @s sr_tmp matches 54 run attribute @s minecraft:max_health base set 54
execute if score @s sr_tmp matches 56 run attribute @s minecraft:max_health base set 56
scoreboard players set @s sr_tmp 0
execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4
execute if score @s sr_sk_c2 matches 1.. run scoreboard players add @s sr_tmp 4
execute if score @s sr_tmp matches 0 run attribute @s minecraft:armor base set 0
execute if score @s sr_tmp matches 4 run attribute @s minecraft:armor base set 4
execute if score @s sr_tmp matches 8 run attribute @s minecraft:armor base set 8
execute if score @s sr_str matches 0 run attribute @s minecraft:attack_damage base set 1.0
execute if score @s sr_str matches 1 run attribute @s minecraft:attack_damage base set 1.5
execute if score @s sr_str matches 2 run attribute @s minecraft:attack_damage base set 2.0
execute if score @s sr_str matches 3 run attribute @s minecraft:attack_damage base set 2.5
execute if score @s sr_str matches 4 run attribute @s minecraft:attack_damage base set 3.0
execute if score @s sr_str matches 5 run attribute @s minecraft:attack_damage base set 3.5
execute if score @s sr_str matches 6 run attribute @s minecraft:attack_damage base set 4.0
execute if score @s sr_str matches 7 run attribute @s minecraft:attack_damage base set 4.5
execute if score @s sr_str matches 8 run attribute @s minecraft:attack_damage base set 5.0
execute if score @s sr_str matches 9 run attribute @s minecraft:attack_damage base set 5.5
execute if score @s sr_str matches 10 run attribute @s minecraft:attack_damage base set 6.0
execute if score @s sr_str matches 11 run attribute @s minecraft:attack_damage base set 6.5
execute if score @s sr_str matches 12 run attribute @s minecraft:attack_damage base set 7.0
execute if score @s sr_str matches 13 run attribute @s minecraft:attack_damage base set 7.5
execute if score @s sr_str matches 14 run attribute @s minecraft:attack_damage base set 8.0
execute if score @s sr_str matches 15.. run attribute @s minecraft:attack_damage base set 8.5
execute if score @s sr_agi matches 0 run attribute @s minecraft:movement_speed base set 0.1
execute if score @s sr_agi matches 1 run attribute @s minecraft:movement_speed base set 0.106
execute if score @s sr_agi matches 2 run attribute @s minecraft:movement_speed base set 0.112
execute if score @s sr_agi matches 3 run attribute @s minecraft:movement_speed base set 0.118
execute if score @s sr_agi matches 4 run attribute @s minecraft:movement_speed base set 0.124
execute if score @s sr_agi matches 5 run attribute @s minecraft:movement_speed base set 0.13
execute if score @s sr_agi matches 6 run attribute @s minecraft:movement_speed base set 0.136
execute if score @s sr_agi matches 7 run attribute @s minecraft:movement_speed base set 0.142
execute if score @s sr_agi matches 8 run attribute @s minecraft:movement_speed base set 0.148
execute if score @s sr_agi matches 9 run attribute @s minecraft:movement_speed base set 0.154
execute if score @s sr_agi matches 10 run attribute @s minecraft:movement_speed base set 0.16
execute if score @s sr_agi matches 11 run attribute @s minecraft:movement_speed base set 0.166
execute if score @s sr_agi matches 12.. run attribute @s minecraft:movement_speed base set 0.172
execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max
