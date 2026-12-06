# Unlock skill 8: Eco Mágico
execute if score @s sr_sk_m4 matches 1.. run tellraw @s {"text": "✔ Ya tienes desbloqueado Eco Mágico.", "color": "yellow"}
execute if score @s sr_sk_m4 matches 1.. run return 0
execute unless score @s sr_sk_m3 matches 1.. run tellraw @s {"text": "✖ Necesitas desbloquear el nivel 3 de la rama Magia primero.", "color": "red"}
execute unless score @s sr_sk_m3 matches 1.. run return 0
execute unless score @s sr_sp matches 1.. run tellraw @s {"text": "✖ No tienes Puntos de Habilidad (SP). ¡Sube de nivel para ganar SP!", "color": "red"}
execute unless score @s sr_sp matches 1.. run return 0
scoreboard players remove @s sr_sp 1
scoreboard players set @s sr_sk_m4 1
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.6 0.8 0.6 0.5 30
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
tellraw @s [{"text": "🌳 ¡Habilidad desbloqueada: Eco Mágico! ", "color": "green", "bold": true}, {"text": "-30% enfriamiento de todos los hechizos", "color": "white"}]
