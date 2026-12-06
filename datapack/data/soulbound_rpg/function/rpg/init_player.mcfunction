# First-time setup for a player
scoreboard players set @s sr_init 1
scoreboard players set @s sr_level 1
scoreboard players set @s sr_xp 0
scoreboard players set @s sr_xp_next 100
scoreboard players set @s sr_sp 2
scoreboard players set @s sr_mana 100
scoreboard players set @s sr_mana_max 100
scoreboard players set @s sr_spell_slot 1
scoreboard players set @s sr_class 0
scoreboard players set @s sr_hud_off 0
scoreboard players set @s sr_cd_spell 0
scoreboard players set @s sr_cd_ring 0
scoreboard players set @s sr_cd_revive 0
scoreboard players set @s sr_cd_pouch 0
scoreboard players set @s sr_cd_combo 0
scoreboard players set @s sr_downed 0
scoreboard players operation @s sr_kills_prev = @s sr_kills
scoreboard players operation @s sr_dmg_prev = @s sr_dmg
scoreboard players operation @s sr_walk_prev = @s sr_walk
function soulbound_rpg:rpg/give_kit
function soulbound_rpg:ui/hub
