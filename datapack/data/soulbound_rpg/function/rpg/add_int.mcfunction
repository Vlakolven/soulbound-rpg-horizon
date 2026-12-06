execute unless score @s sr_stat_pts matches 1.. run tellraw @s {"text": "✖ No tienes Puntos de Atributo. ¡Sube de nivel!", "color": "red"}
execute unless score @s sr_stat_pts matches 1.. run return 0
scoreboard players remove @s sr_stat_pts 1
scoreboard players add @s sr_int 1
function soulbound_rpg:rpg/recalc_stats
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.8 1.4
tellraw @s [{"text": "📊 +1 Inteligencia ", "color": "aqua", "bold": true}, {"text": "(Atributos actualizados)", "color": "gray"}]
function soulbound_rpg:ui/stats
