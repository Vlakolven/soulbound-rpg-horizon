scoreboard players set @s sr_class 6
scoreboard players set @s sr_slot1 8
scoreboard players set @s sr_slot2 4
scoreboard players set @s sr_slot3 1
scoreboard players set @s sr_active_slot 1
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c6] run give @s soulbound_rpg:paladin_emblem 1
execute if entity @s[tag=!sr_got_c6] run give @s soulbound_rpg:sun_blade 1
tag @s add sr_got_c6
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_lvlup"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 18
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
title @s times 5 40 12
title @s title {text:"⚔ PALADÍN",color:"gold",bold:true}
title @s subtitle {text:"« ESCUDO INQUEBRANTABLE » — ¡CLIC DERECHO EN TU VARITA PARA LANZAR MAGIA!",color:"gold"}
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.15
tellraw @s [{"text": "⚔ ¡LUCHADOR ELEGIDO: PALADÍN! ", "color": "gold", "bold": true}, {"text": "Protector sagrado: +4 HP, +4 Armadura. Insignia: Égida Sagrada", "color": "white"}]
