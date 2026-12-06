execute if score @s sr_sk_a4 matches 1.. run tellraw @s {"text": "✔ Ya tienes desbloqueado Lluvia Estelar.", "color": "yellow"}
execute if score @s sr_sk_a4 matches 1.. run return 0
execute unless score @s sr_sk_a3 matches 1.. run tellraw @s {"text": "✖ Necesitas el nivel 3 de la rama Arcana primero.", "color": "red"}
execute unless score @s sr_sk_a3 matches 1.. run return 0
execute unless score @s sr_sp matches 1.. run tellraw @s {"text": "✖ Sin Puntos de Habilidad (SP). ¡Sube de nivel!", "color": "red"}
execute unless score @s sr_sp matches 1.. run return 0
scoreboard players remove @s sr_sp 1
scoreboard players set @s sr_sk_a4 1
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.7 0.9 0.7 0.5 35 force
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
tellraw @s [{"text": "🌳 ¡Desbloqueado: Lluvia Estelar! ", "color": "green", "bold": true}, {"text": "Desbloquea bombardeo celeste Lluvia Estelar", "color": "white"}]
execute if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 22
execute if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 22
execute if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 22
