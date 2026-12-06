scoreboard players add @a sr_xp 120
give @a soulbound_rpg:mana_crystal 4
playsound minecraft:ui.toast.challenge_complete player @a ~ ~ ~ 1 1.1
execute at @a run particle minecraft:happy_villager ~ ~1.5 ~ 0.8 0.8 0.8 0.2 25
tellraw @a {"text": "🎉♥ ¡RETO DE PAREJA COMPLETADO! +120 XP RPG y +4 Cristales de Maná para ambos.", "color": "gold", "bold": true}
function soulbound_rpg:duo/quest_next
