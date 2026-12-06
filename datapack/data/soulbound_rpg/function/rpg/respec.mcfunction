# Refund all spent Skill Points and Attribute Points
scoreboard players set @s sr_tmp 0
execute if score @s sr_sk_c1 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_c1 0
execute if score @s sr_sk_c2 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_c2 0
execute if score @s sr_sk_c3 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_c3 0
execute if score @s sr_sk_c4 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_c4 0
execute if score @s sr_sk_c5 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_c5 0
execute if score @s sr_sk_m1 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_m1 0
execute if score @s sr_sk_m2 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_m2 0
execute if score @s sr_sk_m3 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_m3 0
execute if score @s sr_sk_m4 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_m4 0
execute if score @s sr_sk_m5 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_m5 0
execute if score @s sr_sk_e1 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_e1 0
execute if score @s sr_sk_e2 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_e2 0
execute if score @s sr_sk_e3 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_e3 0
execute if score @s sr_sk_e4 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_e4 0
execute if score @s sr_sk_e5 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_e5 0
execute if score @s sr_sk_d1 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_d1 0
execute if score @s sr_sk_d2 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_d2 0
execute if score @s sr_sk_d3 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_d3 0
execute if score @s sr_sk_d4 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_d4 0
execute if score @s sr_sk_d5 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_d5 0
execute if score @s sr_sk_el1 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_el1 0
execute if score @s sr_sk_el2 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_el2 0
execute if score @s sr_sk_el3 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_el3 0
execute if score @s sr_sk_el4 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_el4 0
execute if score @s sr_sk_el5 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_el5 0
execute if score @s sr_sk_a1 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_a1 0
execute if score @s sr_sk_a2 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_a2 0
execute if score @s sr_sk_a3 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_a3 0
execute if score @s sr_sk_a4 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_a4 0
execute if score @s sr_sk_a5 matches 1.. run scoreboard players add @s sr_sp 1
scoreboard players set @s sr_sk_a5 0
scoreboard players operation @s sr_stat_pts += @s sr_str
scoreboard players operation @s sr_stat_pts += @s sr_int
scoreboard players operation @s sr_stat_pts += @s sr_vit
scoreboard players operation @s sr_stat_pts += @s sr_agi
scoreboard players set @s sr_str 0
scoreboard players set @s sr_int 0
scoreboard players set @s sr_vit 0
scoreboard players set @s sr_agi 0
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.8 1.0 0.8 0.5 40 force
playsound minecraft:block.beacon.deactivate player @s ~ ~ ~ 0.9 1.3
tellraw @s {"text": "♻ ¡Build reiniciada! Todos tus SP y Puntos de Atributo fueron devueltos.", "color": "aqua", "bold": true}
