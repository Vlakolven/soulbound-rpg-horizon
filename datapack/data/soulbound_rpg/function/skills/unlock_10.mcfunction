execute if score @s sr_sk_m5 matches 1.. run tellraw @s {"text": "✔ Ya tienes desbloqueado Sobrecarga Arcana.", "color": "yellow"}
execute if score @s sr_sk_m5 matches 1.. run return 0
execute unless score @s sr_sk_m4 matches 1.. run tellraw @s {"text": "✖ Necesitas el nivel 4 de la rama Magia primero.", "color": "red"}
execute unless score @s sr_sk_m4 matches 1.. run return 0
execute unless score @s sr_sp matches 1.. run tellraw @s {"text": "✖ Sin Puntos de Habilidad (SP). ¡Sube de nivel!", "color": "red"}
execute unless score @s sr_sp matches 1.. run return 0
scoreboard players remove @s sr_sp 1
scoreboard players set @s sr_sk_m5 1
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.7 0.9 0.7 0.5 35 force
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
tellraw @s [{"text": "🌳 ¡Desbloqueado: Sobrecarga Arcana! ", "color": "green", "bold": true}, {"text": "Hechizos hacen daño mágico extra y +30 Maná max", "color": "white"}]
