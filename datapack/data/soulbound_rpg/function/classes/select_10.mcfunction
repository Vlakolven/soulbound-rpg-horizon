scoreboard players set @s sr_class 10
scoreboard players set @s sr_slot1 19
scoreboard players set @s sr_active_slot 1
function soulbound_rpg:rpg/recalc_stats
scoreboard players operation @s sr_mana = @s sr_mana_max
execute if entity @s[tag=!sr_got_c10] run give @s soulbound_rpg:chrono_emblem 1
execute if entity @s[tag=!sr_got_c10] run give @s soulbound_rpg:chrono_hourglass 1
tag @s add sr_got_c10
summon minecraft:marker ~ ~ ~ {Tags:["sr_vfx","sr_vfx_new","sr_vfx_lvlup"]}
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_life 18
scoreboard players set @e[type=minecraft:marker,tag=sr_vfx_new,limit=1] sr_vfx_step 0
tag @e[type=minecraft:marker,tag=sr_vfx_new] remove sr_vfx_new
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text": "⚔ ¡Ahora eres Cronomante! ", "color": "blue", "bold": true}, {"text": "Señor del tiempo: +40 Maná, -20% cooldown. Insignia: Burbuja Temporal", "color": "white"}]
