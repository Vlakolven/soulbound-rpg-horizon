scoreboard players set @s sr_tmp 1
tag @e[tag=sr_beast_cand,limit=1,sort=nearest] add sr_beast_new
tag @e[tag=sr_beast_new] add sr_beast
tag @e[tag=sr_beast_new] add sr_ally
data merge entity @e[tag=sr_beast_new,limit=1] {PersistenceRequired:1b,CustomName:"🌿 Bestia del Druida",CustomNameVisible:1b}
effect give @e[tag=sr_beast_new] minecraft:resistance 99999 0 true
effect give @e[tag=sr_beast_new] minecraft:speed 99999 0 true
effect give @e[tag=sr_beast_new] minecraft:regeneration 10 1 true
effect give @e[tag=sr_beast_new] minecraft:glowing 6 0 true
execute at @e[tag=sr_beast_new] run particle minecraft:cherry_leaves ~ ~0.8 ~ 0.8 0.8 0.8 0.05 30 force
execute at @e[tag=sr_beast_new] run particle minecraft:heart ~ ~1.2 ~ 0.5 0.5 0.5 0.1 12 force
tag @e[tag=sr_beast_new] remove sr_beast_new
playsound minecraft:block.amethyst_block.chime player @a[distance=..20] ~ ~ ~ 1 1.4
scoreboard players add @s sr_xp 20
tellraw @s {"text": "🌿🐺 ¡Animal capturado! Ahora te sigue y peleará contra tus enemigos.", "color": "green", "bold": true}
