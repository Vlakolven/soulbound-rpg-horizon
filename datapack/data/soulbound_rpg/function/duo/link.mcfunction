tag @s add sr_partner
tag @a[distance=..64,limit=1,sort=nearest,tag=!sr_partner] add sr_partner
particle minecraft:heart ~ ~1.5 ~ 1.0 0.8 1.0 0.1 25
playsound minecraft:entity.player.levelup player @a[tag=sr_partner] ~ ~ ~ 0.9 1.3
tellraw @a[tag=sr_partner] {"text": "♥ ¡Vínculo Soulbound activado! Ahora comparten Aura, Anillo TP, Rescate, Bolsa y Retos.", "color": "light_purple", "bold": true}
