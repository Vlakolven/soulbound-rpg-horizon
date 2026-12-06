execute if score @s sr_vfx_step matches 1..10 run tp @s ^ ^ ^0.95
execute if score @s sr_vfx_step matches 1..10 run particle minecraft:reverse_portal ~ ~ ~ 0.2 0.2 0.2 0.05 12 force
execute if score @s sr_vfx_step matches 1..10 run particle minecraft:witch ~ ~ ~ 0.15 0.15 0.15 0.02 6 force
execute if score @s sr_vfx_step matches 11 run playsound minecraft:block.portal.trigger player @a[distance=..28] ~ ~ ~ 0.8 0.6
execute if score @s sr_vfx_step matches 11..40 run particle minecraft:portal ~ ~0.5 ~ 2.2 1.0 2.2 0.5 30 force
execute if score @s sr_vfx_step matches 11..40 run particle minecraft:reverse_portal ~ ~0.5 ~ 0.6 0.6 0.6 0.2 16 force
execute if score @s sr_vfx_step matches 11..40 run particle minecraft:squid_ink ~ ~0.5 ~ 0.35 0.35 0.35 0.02 8 force
execute if score @s sr_vfx_step matches 12..38 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=1.5..8.5] facing entity @e[type=minecraft:marker,tag=sr_vfx_gravity,limit=1,sort=nearest] feet run tp @s ^ ^0.05 ^0.35
execute if score @s sr_vfx_step matches 18 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] run damage @s 5 minecraft:magic
execute if score @s sr_vfx_step matches 28 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..4.5] run damage @s 5 minecraft:magic
execute if score @s sr_vfx_step matches 38 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:marker,type=!minecraft:item_display,type=!minecraft:block_display,type=!minecraft:arrow,type=!minecraft:lightning_bolt,tag=!sr_ally,tag=!sr_beast,distance=..5.5] run damage @s 7 minecraft:magic
execute if score @s sr_vfx_step matches 39 run particle minecraft:explosion_emitter ~ ~0.5 ~ 0.5 0.5 0.5 0.1 1 force
execute if score @s sr_vfx_step matches 39 run playsound minecraft:entity.enderman.teleport player @a[distance=..28] ~ ~ ~ 1 0.5
