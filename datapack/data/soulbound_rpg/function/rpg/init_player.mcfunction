scoreboard players set @s sr_init 1
scoreboard players add #global sr_next_pid 1
execute if score #global sr_next_pid matches 3.. run scoreboard players set #global sr_next_pid 1
scoreboard players operation @s sr_pid = #global sr_next_pid
scoreboard players set @s sr_level 1
scoreboard players set @s sr_xp 0
scoreboard players set @s sr_xp_next 100
scoreboard players set @s sr_sp 3
scoreboard players set @s sr_stat_pts 4
scoreboard players set @s sr_str 0
scoreboard players set @s sr_int 0
scoreboard players set @s sr_vit 0
scoreboard players set @s sr_agi 0
scoreboard players set @s sr_mana 100
scoreboard players set @s sr_mana_max 100
scoreboard players set @s sr_slot1 1
scoreboard players set @s sr_slot2 2
scoreboard players set @s sr_slot3 1
scoreboard players set @s sr_active_slot 1
scoreboard players set @s sr_class 0
scoreboard players set @s sr_hud_off 0
scoreboard players set @s sr_cd_spell 0
scoreboard players set @s sr_cd_ring 0
scoreboard players set @s sr_cd_revive 0
scoreboard players set @s sr_cd_pouch 0
scoreboard players set @s sr_cd_combo 0
scoreboard players set @s sr_downed 0
scoreboard players set @s sr_trail_dash 0
scoreboard players set @s sr_trail_shadow 0
scoreboard players set @s sr_trail_vortex 0
scoreboard players set @s sr_meteor_air 0
scoreboard players operation @s sr_kills_prev = @s sr_kills
scoreboard players operation @s sr_dmg_prev = @s sr_dmg
scoreboard players operation @s sr_walk_prev = @s sr_walk
title @s times 8 55 15
title @s title {text:"✦ SOULBOUND RPG ✦",color:"gold",bold:true}
title @s subtitle {text:"¡Clic derecho en tu Grimorio Visual para elegir clase y crear tu cabaña!",color:"light_purple"}
function soulbound_rpg:rpg/give_kit
function soulbound_rpg:ui/hub
