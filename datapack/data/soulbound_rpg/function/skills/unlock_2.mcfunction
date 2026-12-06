execute if score @s sr_sk_c2 matches 1.. run tellraw @s {"text": "✔ Ya tienes desbloqueado Piel de Hierro.", "color": "yellow"}
execute if score @s sr_sk_c2 matches 1.. run return 0
execute unless score @s sr_sk_c1 matches 1.. run tellraw @s {"text": "✖ Necesitas el nivel 1 de la rama Combate primero.", "color": "red"}
execute unless score @s sr_sk_c1 matches 1.. run return 0
execute unless score @s sr_sp matches 1.. run tellraw @s {"text": "✖ Sin Puntos de Habilidad (SP). ¡Sube de nivel!", "color": "red"}
execute unless score @s sr_sp matches 1.. run return 0
scoreboard players remove @s sr_sp 1
scoreboard players set @s sr_sk_c2 1
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.7 0.9 0.7 0.5 35 force
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
tellraw @s [{"text": "🌳 ¡Desbloqueado: Piel de Hierro! ", "color": "green", "bold": true}, {"text": "+4 Armadura base permanente", "color": "white"}]
