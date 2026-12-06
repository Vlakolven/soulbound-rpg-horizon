# Soulbound RPG v2.1 main tick (20Hz)
scoreboard players add #global sr_tick20 1
function soulbound_rpg:vfx/tick
execute as @a at @s run function soulbound_rpg:rpg/player_tick
execute if score #global sr_tick20 matches 5 run function soulbound_rpg:hud/bossbars
execute if score #global sr_tick20 matches 10 run function soulbound_rpg:hud/bossbars
execute if score #global sr_tick20 matches 15 run function soulbound_rpg:hud/bossbars
execute if score #global sr_tick20 matches 20.. run function soulbound_rpg:hud/bossbars
execute if score #global sr_tick20 matches 20.. as @a at @s run function soulbound_rpg:rpg/player_1hz
execute if score #global sr_tick20 matches 20.. if score #quest sr_quest_prog >= #quest sr_quest_goal run function soulbound_rpg:duo/quest_complete
execute if score #global sr_tick20 matches 20.. run scoreboard players set #global sr_tick20 0
