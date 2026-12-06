# Recompute player stats from class + skills
scoreboard players set @s sr_mana_max 100
execute if score @s sr_class matches 2 run scoreboard players add @s sr_mana_max 60
execute if score @s sr_class matches 3 run scoreboard players add @s sr_mana_max 20
execute if score @s sr_class matches 7 run scoreboard players add @s sr_mana_max 30
execute if score @s sr_class matches 8 run scoreboard players add @s sr_mana_max 25
execute if score @s sr_sk_m1 matches 1.. run scoreboard players add @s sr_mana_max 40
scoreboard players set @s sr_tmp 20
execute if score @s sr_class matches 1 run scoreboard players add @s sr_tmp 6
execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4
execute if score @s sr_sk_e1 matches 1.. run scoreboard players add @s sr_tmp 8
execute if score @s sr_tmp matches 20 run attribute @s minecraft:max_health base set 20
execute if score @s sr_tmp matches 24 run attribute @s minecraft:max_health base set 24
execute if score @s sr_tmp matches 26 run attribute @s minecraft:max_health base set 26
execute if score @s sr_tmp matches 28 run attribute @s minecraft:max_health base set 28
execute if score @s sr_tmp matches 32 run attribute @s minecraft:max_health base set 32
execute if score @s sr_tmp matches 34 run attribute @s minecraft:max_health base set 34
scoreboard players set @s sr_tmp 0
execute if score @s sr_class matches 6 run scoreboard players add @s sr_tmp 4
execute if score @s sr_sk_c2 matches 1.. run scoreboard players add @s sr_tmp 4
execute if score @s sr_tmp matches 0 run attribute @s minecraft:armor base set 0
execute if score @s sr_tmp matches 4 run attribute @s minecraft:armor base set 4
execute if score @s sr_tmp matches 8 run attribute @s minecraft:armor base set 8
execute if score @s sr_mana > @s sr_mana_max run scoreboard players operation @s sr_mana = @s sr_mana_max
