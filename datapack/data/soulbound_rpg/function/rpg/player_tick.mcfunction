# Init new players
execute unless score @s sr_init matches 1.. run function soulbound_rpg:rpg/init_player
execute if score @s sr_menu matches 1.. run function soulbound_rpg:trigger/handle
execute if score @s sr_act matches 1.. run function soulbound_rpg:trigger/handle
execute if score @s sr_cd_spell matches 1.. run scoreboard players remove @s sr_cd_spell 1
execute if score @s sr_cd_ring matches 1.. run scoreboard players remove @s sr_cd_ring 1
execute if score @s sr_cd_revive matches 1.. run scoreboard players remove @s sr_cd_revive 1
execute if score @s sr_cd_pouch matches 1.. run scoreboard players remove @s sr_cd_pouch 1
execute if score @s sr_cd_combo matches 1.. run scoreboard players remove @s sr_cd_combo 1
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
