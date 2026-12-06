execute if predicate soulbound_rpg:hold_moon_bow run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,distance=..24,limit=1,sort=nearest] add sr_moon_mark
execute if predicate soulbound_rpg:hold_sun_blade if score @s sr_cd_combo matches 0 if entity @e[tag=sr_moon_mark,distance=..5] run function soulbound_rpg:duo/trigger_combo
