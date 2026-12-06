scoreboard players set @s sr_class 4
scoreboard players set @s sr_spell_slot 6
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c4] run give @s soulbound_rpg:ranger_emblem 1
execute if entity @s[tag=!sr_got_c4] run give @s soulbound_rpg:moon_bow 1
tag @s add sr_got_c4
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Arquero! ", "color": "lime", "bold": true}, {"text": "Cazador ágil: Velocidad, Visión Nocturna. Hechizo: Lluvia de Flechas", "color": "white"}]
