# Build cozy Refugio Soulbound (11x11) at ~ ~ ~ (offset z=2..12)
fill ~-5 ~0 ~1 ~5 ~7 ~12 minecraft:air
fill ~-5 ~-1 ~2 ~5 ~-1 ~12 minecraft:stone_bricks
fill ~-2 ~-1 ~1 ~2 ~-1 ~1 minecraft:stone_bricks
fill ~-4 ~-1 ~3 ~4 ~-1 ~11 minecraft:oak_planks
fill ~-2 ~-1 ~5 ~2 ~-1 ~9 minecraft:white_wool
fill ~-1 ~-1 ~6 ~1 ~-1 ~8 minecraft:pink_wool
fill ~-5 ~0 ~2 ~5 ~3 ~12 minecraft:oak_planks hollow
fill ~-4 ~0 ~3 ~4 ~3 ~11 minecraft:air
fill ~-5 ~0 ~2 ~-5 ~4 ~2 minecraft:spruce_log
fill ~5 ~0 ~2 ~5 ~4 ~2 minecraft:spruce_log
fill ~-5 ~0 ~12 ~-5 ~4 ~12 minecraft:spruce_log
fill ~5 ~0 ~12 ~5 ~4 ~12 minecraft:spruce_log
fill ~-3 ~1 ~2 ~-2 ~2 ~2 minecraft:glass_pane
fill ~2 ~1 ~2 ~3 ~2 ~2 minecraft:glass_pane
fill ~-5 ~1 ~5 ~-5 ~2 ~9 minecraft:glass_pane
fill ~5 ~1 ~5 ~5 ~2 ~9 minecraft:glass_pane
fill ~-2 ~1 ~12 ~2 ~2 ~12 minecraft:glass_pane
fill ~-1 ~0 ~2 ~0 ~2 ~2 minecraft:air
setblock ~-1 ~0 ~2 minecraft:oak_door[facing=south,hinge=left,half=lower]
setblock ~-1 ~1 ~2 minecraft:oak_door[facing=south,hinge=left,half=upper]
setblock ~0 ~0 ~2 minecraft:oak_door[facing=south,hinge=right,half=lower]
setblock ~0 ~1 ~2 minecraft:oak_door[facing=south,hinge=right,half=upper]
fill ~-5 ~4 ~2 ~5 ~4 ~12 minecraft:spruce_planks
fill ~-4 ~5 ~3 ~4 ~5 ~11 minecraft:spruce_planks
fill ~-3 ~6 ~4 ~3 ~6 ~10 minecraft:spruce_slab
fill ~-4 ~4 ~3 ~4 ~4 ~11 minecraft:air
setblock ~-2 ~2 ~1 soulbound_rpg:star_lantern
setblock ~2 ~2 ~1 soulbound_rpg:star_lantern
setblock ~0 ~5 ~7 soulbound_rpg:star_lantern
setblock ~3 ~0 ~1 soulbound_rpg:love_mailbox
setblock ~0 ~0 ~7 soulbound_rpg:enchanted_campfire
setblock ~-1 ~0 ~7 minecraft:oak_stairs[facing=east]
setblock ~1 ~0 ~7 minecraft:oak_stairs[facing=west]
setblock ~-3 ~0 ~10 minecraft:pink_bed[facing=south,part=head]
setblock ~-3 ~0 ~9 minecraft:pink_bed[facing=south,part=foot]
setblock ~-2 ~0 ~10 minecraft:light_blue_bed[facing=south,part=head]
setblock ~-2 ~0 ~9 minecraft:light_blue_bed[facing=south,part=foot]
setblock ~-4 ~0 ~10 minecraft:oak_slab[type=top]
setblock ~-4 ~1 ~10 soulbound_rpg:cat_plushie
setblock ~-1 ~0 ~10 minecraft:oak_slab[type=top]
setblock ~-1 ~1 ~10 soulbound_rpg:bear_plushie
setblock ~0 ~2 ~11 soulbound_rpg:couple_frame
setblock ~3 ~0 ~6 soulbound_rpg:mana_crystal_block
setblock ~3 ~0 ~7 soulbound_rpg:altar_rpg
setblock ~3 ~0 ~8 soulbound_rpg:mana_crystal_block
setblock ~3 ~1 ~6 minecraft:barrel[facing=west]{CustomName:{text:"✨ ARMERÍA DE RELIQUIAS (CLIC DER) ✨",color:"aqua",bold:true}}
setblock ~3 ~1 ~7 minecraft:barrel[facing=west]{CustomName:{text:"⚔ ROSTER DE CLASES (SMASH) ⚔",color:"gold",bold:true}}
setblock ~3 ~1 ~8 minecraft:barrel[facing=west]{CustomName:{text:"🌳 MEJORAS: STATS Y ÁRBOL 🌳",color:"green",bold:true}}
kill @e[type=minecraft:marker,tag=sr_roster_chest,distance=..15]
kill @e[type=minecraft:marker,tag=sr_armory_chest,distance=..15]
kill @e[type=minecraft:marker,tag=sr_upg_chest,distance=..15]
summon minecraft:marker ~3 ~1 ~6 {Tags:["sr_armory_chest"]}
summon minecraft:marker ~3 ~1 ~7 {Tags:["sr_roster_chest"]}
summon minecraft:marker ~3 ~1 ~8 {Tags:["sr_upg_chest"]}
execute positioned ~3 ~1 ~6 run function soulbound_rpg:cottage/fill_armory
execute positioned ~3 ~1 ~7 run function soulbound_rpg:cottage/fill_roster
execute positioned ~3 ~1 ~8 run function soulbound_rpg:cottage/fill_upgrades
setblock ~-4 ~0 ~6 minecraft:crafting_table
setblock ~-4 ~0 ~7 minecraft:furnace[facing=east]
setblock ~-4 ~0 ~8 minecraft:chest[facing=east]{CustomName:{text:"🎁 Cofre de Bienvenida Soulbound",color:"light_purple",bold:true}}
item replace block ~-4 ~0 ~8 container.0 with soulbound_rpg:cozy_coffee 8
item replace block ~-4 ~0 ~8 container.1 with soulbound_rpg:strawberry_cake 8
item replace block ~-4 ~0 ~8 container.2 with soulbound_rpg:spicy_ramen 8
item replace block ~-4 ~0 ~8 container.3 with soulbound_rpg:hot_chocolate 8
item replace block ~-4 ~0 ~8 container.4 with soulbound_rpg:mana_potion 8
item replace block ~-4 ~0 ~8 container.5 with soulbound_rpg:mana_crystal 16
item replace block ~-4 ~0 ~8 container.6 with soulbound_rpg:respec_scroll 2
item replace block ~-4 ~0 ~8 container.7 with soulbound_rpg:love_letter 8
item replace block ~-4 ~0 ~8 container.8 with minecraft:book[minecraft:custom_name={text:"Usa /trigger sr_act set 17 para recibir otra Guía",color:"gold"}] 1
item replace block ~-4 ~0 ~8 container.9 with minecraft:iron_sword 2
item replace block ~-4 ~0 ~8 container.10 with minecraft:iron_pickaxe 2
item replace block ~-4 ~0 ~8 container.11 with minecraft:iron_axe 2
item replace block ~-4 ~0 ~8 container.12 with minecraft:torch 32
item replace block ~-4 ~0 ~8 container.13 with minecraft:bread 24
item replace block ~-4 ~0 ~8 container.14 with minecraft:oak_log 32
particle minecraft:totem_of_undying ~0 ~2 ~7 3.0 1.5 3.0 0.1 60 force
particle minecraft:heart ~0 ~2 ~7 2.5 1.5 2.5 0.1 30 force
playsound minecraft:ui.toast.challenge_complete player @a[distance=..32] ~ ~ ~ 1 1.1
title @s times 5 45 15
title @s title {text:"🏠 REFUGIO SOULBOUND",color:"gold",bold:true}
title @s subtitle {text:"¡Usa los 3 Barriles visuales del Altar (Clases, Reliquias y Mejoras)!",color:"light_purple"}
tellraw @a {"text": "🏠♥ ¡Cabaña construida! En el Altar tienes 3 Barriles visuales: Armería de Reliquias, Roster de Clases y Mejoras.", "color": "green", "bold": true}
