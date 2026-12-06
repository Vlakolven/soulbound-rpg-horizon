bossbar set soulbound_rpg:mana_p1 players @a[scores={sr_pid=1,sr_hud_off=0}]
bossbar set soulbound_rpg:mana_p2 players @a[scores={sr_pid=2,sr_hud_off=0}]
bossbar set soulbound_rpg:couple players @a[scores={sr_hud_off=0}]
execute as @a[scores={sr_pid=1},limit=1] store result bossbar soulbound_rpg:mana_p1 max run scoreboard players get @s sr_mana_max
execute as @a[scores={sr_pid=1},limit=1] store result bossbar soulbound_rpg:mana_p1 value run scoreboard players get @s sr_mana
execute as @a[scores={sr_pid=2},limit=1] store result bossbar soulbound_rpg:mana_p2 max run scoreboard players get @s sr_mana_max
execute as @a[scores={sr_pid=2},limit=1] store result bossbar soulbound_rpg:mana_p2 value run scoreboard players get @s sr_mana
execute store result bossbar soulbound_rpg:couple max run scoreboard players get #quest sr_quest_goal
execute store result bossbar soulbound_rpg:couple value run scoreboard players get #quest sr_quest_prog
