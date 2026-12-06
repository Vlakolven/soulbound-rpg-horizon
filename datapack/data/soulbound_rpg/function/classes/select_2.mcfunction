scoreboard players set @s sr_class 2
scoreboard players set @s sr_spell_slot 4
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c2] run give @s soulbound_rpg:mage_emblem 1
execute if entity @s[tag=!sr_got_c2] run give @s soulbound_rpg:arcane_wand 1
tag @s add sr_got_c2
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Mago! ", "color": "aqua", "bold": true}, {"text": "Arcano: +60 Maná max, regen rápida. Hechizo: Bola de Fuego", "color": "white"}]
