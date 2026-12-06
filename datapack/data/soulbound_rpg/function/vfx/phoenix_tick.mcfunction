execute if score @s sr_vfx_step matches 1 run function soulbound_rpg:vfx/phoenix_f1
execute if score @s sr_vfx_step matches 4 run function soulbound_rpg:vfx/phoenix_f4
execute if score @s sr_vfx_step matches 7 run function soulbound_rpg:vfx/phoenix_f7
execute if score @s sr_vfx_step matches 10 run function soulbound_rpg:vfx/phoenix_f10
execute if score @s sr_vfx_step matches 13 run function soulbound_rpg:vfx/phoenix_f13
execute if score @s sr_vfx_step matches 16 run function soulbound_rpg:vfx/phoenix_f16
execute if score @s sr_vfx_step matches 19 run function soulbound_rpg:vfx/phoenix_f19
execute if score @s sr_vfx_step matches 22 run function soulbound_rpg:vfx/phoenix_f22
execute if score @s sr_vfx_step matches 25 run function soulbound_rpg:vfx/phoenix_f25
execute if score @s sr_vfx_step matches 28 run function soulbound_rpg:vfx/phoenix_f28
execute if score @s sr_vfx_step matches 10 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..8.5] run damage @s 10 minecraft:on_fire
execute if score @s sr_vfx_step matches 22 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..9.5] run damage @s 8 minecraft:on_fire
execute if score @s sr_vfx_step matches 15 run playsound minecraft:entity.blaze.ambient player @a[distance=..28] ~ ~ ~ 1 1.3
