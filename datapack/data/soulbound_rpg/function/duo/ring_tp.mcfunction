tag @s add sr_partner
execute if score @s sr_cd_ring matches 1.. run tellraw @s {"text": "⏳ El Anillo de Vínculo se está recargando...", "color": "light_purple"}
execute if score @s sr_cd_ring matches 1.. run return 0
tag @s add sr_tp_self
execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run tellraw @s {"text": "♥ No se encontró a tu pareja conectada. Vincula a ambos primero en el Menú Pareja.", "color": "red"}
execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run tag @s remove sr_tp_self
execute unless entity @a[tag=sr_partner,tag=!sr_tp_self] run return 0
particle minecraft:heart ~ ~1 ~ 0.6 0.8 0.6 0.1 20
tp @s @a[tag=sr_partner,tag=!sr_tp_self,limit=1]
tag @s remove sr_tp_self
particle minecraft:heart ~ ~1.2 ~ 0.8 0.8 0.8 0.1 30
playsound minecraft:entity.enderman.teleport player @a[distance=..12] ~ ~ ~ 1 1.2
scoreboard players set @s sr_cd_ring 600
execute if score @s sr_sk_d2 matches 1.. run scoreboard players set @s sr_cd_ring 300
execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1
tellraw @a[tag=sr_partner] {"text": "💍♥ ¡Teletransporte de Vínculo completado!", "color": "light_purple"}
