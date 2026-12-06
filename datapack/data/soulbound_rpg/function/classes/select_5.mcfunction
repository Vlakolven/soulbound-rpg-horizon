scoreboard players set @s sr_class 5
scoreboard players set @s sr_spell_slot 7
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c5] run give @s soulbound_rpg:rogue_emblem 1
execute if entity @s[tag=!sr_got_c5] run give @s soulbound_rpg:shadow_dagger 1
tag @s add sr_got_c5
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Asesino! ", "color": "dark_purple", "bold": true}, {"text": "Sigilo y ráfaga: Velocidad II agachado. Hechizo: Paso Sombrío", "color": "white"}]
