execute unless score @s sr_xp >= @s sr_xp_next run return 0
scoreboard players operation @s sr_xp -= @s sr_xp_next
scoreboard players add @s sr_level 1
scoreboard players add @s sr_sp 1
scoreboard players add @s sr_stat_pts 2
scoreboard players add @s sr_xp_next 55
scoreboard players operation @s sr_mana = @s sr_mana_max
effect give @s minecraft:instant_health 1 1 true
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_lvlup"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 18
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
tellraw @s [{"text": "✦ ¡NIVEL ", "color": "gold", "bold": true}, {"score": {"name": "@s", "objective": "sr_level"}, "color": "yellow", "bold": true}, {"text": "! (+1 SP, +2 Stats) ", "color": "gold", "bold": true}, {"text": "[Árbol]", "color": "green", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 3"}, "hover_event": {"action": "show_text", "value": "Gastar SP"}}, {"text": " "}, {"text": "[Atributos]", "color": "aqua", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 10"}, "hover_event": {"action": "show_text", "value": "Gastar Puntos de Atributo"}}]
