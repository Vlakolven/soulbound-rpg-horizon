# Unlock skill 13: Aura del Corazón
execute if score @s sr_sk_d1 matches 1.. run tellraw @s {"text": "✔ Ya tienes desbloqueado Aura del Corazón.", "color": "yellow"}
execute if score @s sr_sk_d1 matches 1.. run return 0
execute unless score @s sr_sp matches 1.. run tellraw @s {"text": "✖ No tienes Puntos de Habilidad (SP). ¡Sube de nivel para ganar SP!", "color": "red"}
execute unless score @s sr_sp matches 1.. run return 0
scoreboard players remove @s sr_sp 1
scoreboard players set @s sr_sk_d1 1
function soulbound_rpg:rpg/recalc_stats
particle minecraft:enchant ~ ~1 ~ 0.6 0.8 0.6 0.5 30
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 1 1.3
tellraw @s [{"text": "🌳 ¡Habilidad desbloqueada: Aura del Corazón! ", "color": "green", "bold": true}, {"text": "Estar juntos otorga Regeneración + Fuerza I", "color": "white"}]
