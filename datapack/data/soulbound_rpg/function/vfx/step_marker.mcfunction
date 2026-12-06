scoreboard players remove @s sr_vfx_life 1
scoreboard players add @s sr_vfx_step 1
execute if entity @s[tag=sr_vfx_fireball] run function soulbound_rpg:vfx/fireball_tick
execute if entity @s[tag=sr_vfx_icelance] run function soulbound_rpg:vfx/icelance_tick
execute if entity @s[tag=sr_vfx_arrows] run function soulbound_rpg:vfx/arrows_tick
execute if entity @s[tag=sr_vfx_frost] run function soulbound_rpg:vfx/frost_tick
execute if entity @s[tag=sr_vfx_storm] run function soulbound_rpg:vfx/storm_tick
execute if entity @s[tag=sr_vfx_fissure] run function soulbound_rpg:vfx/fissure_tick
execute if entity @s[tag=sr_vfx_gravity] run function soulbound_rpg:vfx/gravity_tick
execute if entity @s[tag=sr_vfx_grove] run function soulbound_rpg:vfx/grove_tick
execute if entity @s[tag=sr_vfx_chrono] run function soulbound_rpg:vfx/chrono_tick
execute if entity @s[tag=sr_vfx_starfall] run function soulbound_rpg:vfx/starfall_tick
execute if entity @s[tag=sr_vfx_phoenix] run function soulbound_rpg:vfx/phoenix_tick
execute if entity @s[tag=sr_vfx_heal] run function soulbound_rpg:vfx/heal_tick
execute if entity @s[tag=sr_vfx_aegis] run function soulbound_rpg:vfx/aegis_tick
execute if entity @s[tag=sr_vfx_soul] run function soulbound_rpg:vfx/soul_tick
execute if entity @s[tag=sr_vfx_bard] run function soulbound_rpg:vfx/bard_tick
execute if entity @s[tag=sr_vfx_warcry] run function soulbound_rpg:vfx/warcry_tick
execute if entity @s[tag=sr_vfx_sun] run function soulbound_rpg:vfx/sun_tick
execute if entity @s[tag=sr_vfx_portal] run function soulbound_rpg:vfx/portal_tick
execute if entity @s[tag=sr_vfx_lvlup] run function soulbound_rpg:vfx/lvlup_tick
execute if score @s sr_vfx_life matches ..0 run kill @s
