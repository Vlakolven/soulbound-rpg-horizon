scoreboard players add @a sr_xp 140
give @a soulbound_rpg:mana_crystal 4
scoreboard players add #couple sr_bond_xp 15
function soulbound_rpg:duo/add_bond_10
playsound minecraft:ui.toast.challenge_complete player @a ~ ~ ~ 1 1.1
execute at @a run particle minecraft:happy_villager ~ ~1.5 ~ 0.8 0.8 0.8 0.2 30 force
tellraw @a {"text": "🎉♥ ¡RETO DE PAREJA COMPLETADO! +140 XP, +4 Cristales y +25 Afinidad.", "color": "gold", "bold": true}
function soulbound_rpg:duo/quest_next
