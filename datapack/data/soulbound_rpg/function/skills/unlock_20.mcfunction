execute if score @s sr_sk_d5 matches 1.. run tellraw @s {"text": "✔ Ya tienes desbloqueado Latido Compartido.", "color": "yellow"}
execute if score @s sr_sk_d5 matches 1.. run return 0
execute unless score @s sr_sk_d4 matches 1.. run tellraw @s {"text": "✖ Necesitas el nivel 4 de la rama Pareja primero.", "color": "red"}
execute unless score @s sr_sk_d4 matches 1.. run return 0
execute unless score @s sr_sp matches 1.. run tellraw @s {"text": "✖ Sin Puntos de Habilidad (SP). ¡Sube de nivel!", "color": "red"}
execute unless score @s sr_sp matches 1.. run return 0
scoreboard players remove @s sr_sp 1
scoreboard players set @s sr_sk_d5 1
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.7 0.9 0.7 0.5 35 force
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
tellraw @s [{"text": "🌳 ¡Desbloqueado: Latido Compartido! ", "color": "green", "bold": true}, {"text": "Desbloquea el hechizo Latido Compartido (cura + pasa maná)", "color": "white"}]
execute if score @s sr_active_slot matches 1 run scoreboard players set @s sr_slot1 23
execute if score @s sr_active_slot matches 2 run scoreboard players set @s sr_slot2 23
execute if score @s sr_active_slot matches 3 run scoreboard players set @s sr_slot3 23
