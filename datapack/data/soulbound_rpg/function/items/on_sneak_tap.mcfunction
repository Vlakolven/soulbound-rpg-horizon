execute if predicate soulbound_rpg:hold_rpg_grimoire run function soulbound_rpg:ui/hub
execute if predicate soulbound_rpg:hold_soul_ring run function soulbound_rpg:duo/ring_tp
execute if predicate soulbound_rpg:hold_duo_pouch run function soulbound_rpg:duo/pouch_use
execute if predicate soulbound_rpg:hold_love_letter run function soulbound_rpg:duo/love_letter
execute if predicate soulbound_rpg:hold_arcane_wand run function soulbound_rpg:spells/cast_equipped
execute if predicate soulbound_rpg:hold_frost_staff run function soulbound_rpg:spells/cast_14
execute if predicate soulbound_rpg:hold_phoenix_feather run function soulbound_rpg:spells/cast_24
execute if predicate soulbound_rpg:hold_healing_charm run function soulbound_rpg:spells/cast_5
execute if predicate soulbound_rpg:hold_shadow_dagger run function soulbound_rpg:spells/cast_7
execute if predicate soulbound_rpg:hold_chrono_hourglass run function soulbound_rpg:spells/cast_19
execute if predicate soulbound_rpg:hold_druid_staff run function soulbound_rpg:spells/cast_18
execute if predicate soulbound_rpg:hold_beast_orb run function soulbound_rpg:druid/beast_orb_use
execute if predicate soulbound_rpg:hold_gravity_orb run function soulbound_rpg:spells/cast_17
execute if predicate soulbound_rpg:hold_storm_tome run function soulbound_rpg:spells/cast_16
execute if predicate soulbound_rpg:hold_respec_scroll run function soulbound_rpg:rpg/respec
execute if predicate soulbound_rpg:hold_respec_scroll run clear @s soulbound_rpg:respec_scroll 1
execute if block ~ ~-1 ~ soulbound_rpg:altar_rpg run function soulbound_rpg:ui/classes
execute if predicate soulbound_rpg:hold_moon_bow run tag @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..20,limit=3,sort=nearest] add sr_moon_mark
execute if predicate soulbound_rpg:hold_moon_bow run effect give @e[tag=sr_moon_mark,distance=..20] minecraft:glowing 10 0 true
