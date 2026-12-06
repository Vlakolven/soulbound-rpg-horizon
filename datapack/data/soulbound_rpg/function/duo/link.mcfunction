tag @s add sr_partner
tag @a[distance=..64,limit=1,sort=nearest,tag=!sr_partner] add sr_partner
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_portal"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 16
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:entity.player.levelup player @a[tag=sr_partner] ~ ~ ~ 0.9 1.3
tellraw @a[tag=sr_partner] {"text": "♥ ¡Vínculo Soulbound activado!", "color": "light_purple", "bold": true}
