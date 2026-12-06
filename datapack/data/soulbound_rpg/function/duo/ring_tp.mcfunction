tag @s add sr_partner
execute if score @s sr_cd_ring matches 1.. run tellraw @s {"text": "⏳ El Anillo se está recargando...", "color": "light_purple"}
execute if score @s sr_cd_ring matches 1.. run return 0
tag @s add sr_tp_self
execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run tellraw @s {"text": "♥ Tu pareja no está vinculada/conectada.", "color": "red"}
execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run tag @s remove sr_tp_self
execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run return 0
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_portal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 16
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
tp @s @a[tag=sr_partner,tag=!sr_tp_self,limit=1]
tag @s remove sr_tp_self
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_portal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 16
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 1 1.2
scoreboard players set @s sr_cd_ring 600
execute if score @s sr_sk_d2 matches 1.. run scoreboard players set @s sr_cd_ring 300
execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1
function soulbound_rpg:duo/add_bond_10
tellraw @a[tag=sr_partner] {"text": "💍♥ ¡Portal de Vínculo completado!", "color": "light_purple"}
