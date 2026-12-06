scoreboard players remove #couple sr_bond_xp 100
scoreboard players add #couple sr_bond_lvl 1
scoreboard players add @a[tag=sr_partner] sr_xp 60
execute at @a[tag=sr_partner] run particle minecraft:heart ~ ~1.6 ~ 1.0 0.8 1.0 0.1 25 force
playsound minecraft:ui.toast.challenge_complete player @a[tag=sr_partner] ~ ~ ~ 1 1.3
tellraw @a[tag=sr_partner] [{"text": "💖 ¡NIVEL DE VÍNCULO SUBIÓ A ", "color": "light_purple", "bold": true}, {"score": {"name": "#couple", "objective": "sr_bond_lvl"}, "color": "yellow", "bold": true}, {"text": "! (+60 XP RPG para ambos)", "color": "light_purple", "bold": true}]
