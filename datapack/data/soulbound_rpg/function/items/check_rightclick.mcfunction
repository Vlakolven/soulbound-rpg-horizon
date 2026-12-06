# Trigger active items on single Right-Click!
execute if score @s sr_rc_grim matches 1.. run function soulbound_rpg:ui/hub
execute if score @s sr_rc_grim matches 1.. run scoreboard players set @s sr_rc_grim 0
execute if score @s sr_rc_ring matches 1.. run function soulbound_rpg:duo/ring_tp
execute if score @s sr_rc_ring matches 1.. run scoreboard players set @s sr_rc_ring 0
execute if score @s sr_rc_pouch matches 1.. run function soulbound_rpg:duo/pouch_use
execute if score @s sr_rc_pouch matches 1.. run scoreboard players set @s sr_rc_pouch 0
execute if score @s sr_rc_letter matches 1.. run function soulbound_rpg:duo/love_letter
execute if score @s sr_rc_letter matches 1.. run scoreboard players set @s sr_rc_letter 0
execute if score @s sr_rc_wand matches 1.. run function soulbound_rpg:spells/cast_equipped
execute if score @s sr_rc_wand matches 1.. run scoreboard players set @s sr_rc_wand 0
execute if score @s sr_rc_frost matches 1.. run function soulbound_rpg:spells/cast_14
execute if score @s sr_rc_frost matches 1.. run scoreboard players set @s sr_rc_frost 0
execute if score @s sr_rc_phoenix matches 1.. run function soulbound_rpg:spells/cast_24
execute if score @s sr_rc_phoenix matches 1.. run scoreboard players set @s sr_rc_phoenix 0
execute if score @s sr_rc_heal matches 1.. run function soulbound_rpg:spells/cast_5
execute if score @s sr_rc_heal matches 1.. run scoreboard players set @s sr_rc_heal 0
execute if score @s sr_rc_chrono matches 1.. run function soulbound_rpg:spells/cast_19
execute if score @s sr_rc_chrono matches 1.. run scoreboard players set @s sr_rc_chrono 0
execute if score @s sr_rc_druid matches 1.. run function soulbound_rpg:spells/cast_18
execute if score @s sr_rc_druid matches 1.. run scoreboard players set @s sr_rc_druid 0
execute if score @s sr_rc_beast matches 1.. run function soulbound_rpg:druid/beast_orb_use
execute if score @s sr_rc_beast matches 1.. run scoreboard players set @s sr_rc_beast 0
execute if score @s sr_rc_grav matches 1.. run function soulbound_rpg:spells/cast_17
execute if score @s sr_rc_grav matches 1.. run scoreboard players set @s sr_rc_grav 0
execute if score @s sr_rc_storm matches 1.. run function soulbound_rpg:spells/cast_16
execute if score @s sr_rc_storm matches 1.. run scoreboard players set @s sr_rc_storm 0
execute if score @s sr_rc_respec matches 1.. run function soulbound_rpg:rpg/respec_item
execute if score @s sr_rc_respec matches 1.. run scoreboard players set @s sr_rc_respec 0
