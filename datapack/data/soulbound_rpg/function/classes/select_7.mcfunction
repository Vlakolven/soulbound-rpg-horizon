scoreboard players set @s sr_class 7
scoreboard players set @s sr_spell_slot 9
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c7] run give @s soulbound_rpg:necro_emblem 1
execute if entity @s[tag=!sr_got_c7] run give @s soulbound_rpg:frost_staff 1
tag @s add sr_got_c7
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Nigromante! ", "color": "dark_aqua", "bold": true}, {"text": "Magia oscura: roba vida al matar mobs. Hechizo: Cosecha de Almas", "color": "white"}]
