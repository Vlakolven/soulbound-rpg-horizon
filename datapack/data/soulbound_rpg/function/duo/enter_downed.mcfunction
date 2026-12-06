scoreboard players set @s sr_downed 400
scoreboard players set @s sr_cd_revive 1200
effect give @s minecraft:resistance 20 4 true
effect give @s minecraft:slowness 20 5 true
effect give @s minecraft:glowing 20 0 true
effect give @s minecraft:absorption 20 1 true
playsound minecraft:entity.iron_golem.damage player @a ~ ~ ~ 0.9 0.7
particle minecraft:damage_indicator ~ ~1 ~ 0.6 0.6 0.6 0.1 20
tellraw @a [{"text": "🆘 ¡ALERTA DE RESCATE! ", "color": "red", "bold": true}, {"selector": "@s", "color": "yellow"}, {"text": " está derribado (20s). ¡Acércate a menos de 3.5 bloques para revivirlo!", "color": "white"}]
