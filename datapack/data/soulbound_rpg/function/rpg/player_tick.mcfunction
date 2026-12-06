execute unless score @s sr_init matches 1.. run function soulbound_rpg:rpg/init_player
execute if score @s sr_menu matches 1.. run function soulbound_rpg:trigger/handle
execute if score @s sr_act matches 1.. run function soulbound_rpg:trigger/handle
execute if score @s sr_cd_spell matches 1.. run scoreboard players remove @s sr_cd_spell 1
execute if score @s sr_cd_ring matches 1.. run scoreboard players remove @s sr_cd_ring 1
execute if score @s sr_cd_revive matches 1.. run scoreboard players remove @s sr_cd_revive 1
execute if score @s sr_cd_pouch matches 1.. run scoreboard players remove @s sr_cd_pouch 1
execute if score @s sr_cd_combo matches 1.. run scoreboard players remove @s sr_cd_combo 1
execute if score @s sr_cd_beast matches 1.. run scoreboard players remove @s sr_cd_beast 1
function soulbound_rpg:items/check_rightclick
execute if score @s sr_trail_dash matches 1.. run particle minecraft:cloud ~ ~0.4 ~ 0.25 0.15 0.25 0.04 6 force
execute if score @s sr_trail_dash matches 1.. run particle minecraft:end_rod ~ ~0.6 ~ 0.2 0.2 0.2 0.02 2 force
execute if score @s sr_trail_dash matches 1.. run scoreboard players remove @s sr_trail_dash 1
execute if score @s sr_trail_shadow matches 1.. run particle minecraft:squid_ink ~ ~0.8 ~ 0.25 0.4 0.25 0.02 5 force
execute if score @s sr_trail_shadow matches 1.. run particle minecraft:portal ~ ~0.8 ~ 0.3 0.4 0.3 0.1 6 force
execute if score @s sr_trail_shadow matches 1.. run scoreboard players remove @s sr_trail_shadow 1
execute if score @s sr_trail_vortex matches 1.. run function soulbound_rpg:vfx/blade_vortex_tick
execute if score @s sr_trail_vortex matches 1.. run scoreboard players remove @s sr_trail_vortex 1
execute if score @s sr_meteor_air matches 1.. run particle minecraft:flame ~ ~0.2 ~ 0.35 0.2 0.35 0.06 10 force
execute if score @s sr_meteor_air matches 1.. run particle minecraft:lava ~ ~0.2 ~ 0.25 0.2 0.25 0.04 3 force
execute if score @s sr_meteor_air matches 1.. run scoreboard players remove @s sr_meteor_air 1
execute if score @s sr_meteor_air matches 1..38 if entity @s[nbt={OnGround:1b}] run function soulbound_rpg:vfx/meteor_land
execute if score @s sr_meteor_air matches 1 run function soulbound_rpg:vfx/meteor_land
execute if predicate soulbound_rpg:is_sneaking if score @s sr_sneak_prev matches 0 run function soulbound_rpg:items/on_sneak_tap
execute if predicate soulbound_rpg:is_sneaking run scoreboard players set @s sr_sneak_prev 1
execute unless predicate soulbound_rpg:is_sneaking run scoreboard players set @s sr_sneak_prev 0
execute if score @s sr_sk_e3 matches 1.. if predicate soulbound_rpg:is_falling run effect give @s minecraft:slow_falling 2 0 true
function soulbound_rpg:items/check_food
execute if score @s sr_dmg > @s sr_dmg_prev run function soulbound_rpg:rpg/on_damage_dealt
scoreboard players operation @s sr_dmg_prev = @s sr_dmg
execute if score @s sr_kills > @s sr_kills_prev run function soulbound_rpg:rpg/on_mob_kill
scoreboard players operation @s sr_kills_prev = @s sr_kills
execute if score @s sr_downed matches 1.. run scoreboard players remove @s sr_downed 1
execute if score @s sr_downed matches 1.. if entity @a[tag=sr_partner,distance=0.1..3.5] run function soulbound_rpg:duo/revive_now
execute if entity @s[tag=sr_partner] if score @s sr_downed matches 0 if score @s sr_cd_revive matches 0 if score @s sr_hp matches 1..4 if entity @a[tag=sr_partner,distance=0.1..80] run function soulbound_rpg:duo/enter_downed
execute if entity @e[type=minecraft:marker,tag=sr_roster_chest,distance=..10] run function soulbound_rpg:cottage/check_roster_pick
execute if entity @e[type=minecraft:marker,tag=sr_upg_chest,distance=..10] run function soulbound_rpg:cottage/check_roster_pick
