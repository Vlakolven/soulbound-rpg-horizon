scoreboard players add @s sr_active_slot 1
execute if score @s sr_active_slot matches 4.. run scoreboard players set @s sr_active_slot 1
playsound minecraft:ui.button.click player @s ~ ~ ~ 0.6 1.3
tellraw @s [{"text": "🪄 Ranura rápida de Varita cambiada a #", "color": "gold"}, {"score": {"name": "@s", "objective": "sr_active_slot"}, "color": "yellow", "bold": true}]
