scoreboard players set @s sr_class 6
scoreboard players set @s sr_spell_slot 8
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c6] run give @s soulbound_rpg:paladin_emblem 1
execute if entity @s[tag=!sr_got_c6] run give @s soulbound_rpg:sun_blade 1
tag @s add sr_got_c6
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.8 0.6 0.1 25
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Paladín! ", "color": "gold", "bold": true}, {"text": "Protector sagrado: +4 HP, Armadura extra. Hechizo: Égida Sagrada", "color": "white"}]
