scoreboard players set @s sr_class 3
scoreboard players set @s sr_spell_slot 5
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c3] run give @s soulbound_rpg:healer_emblem 1
execute if entity @s[tag=!sr_got_c3] run give @s soulbound_rpg:healing_charm 1
tag @s add sr_got_c3
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Sanador! ", "color": "green", "bold": true}, {"text": "Soporte vital: +20 Maná, cura potenciada. Hechizo: Luz Curativa", "color": "white"}]
