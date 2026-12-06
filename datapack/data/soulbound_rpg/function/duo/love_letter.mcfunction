scoreboard players add #global sr_letter_idx 1
execute if score #global sr_letter_idx matches 7.. run scoreboard players set #global sr_letter_idx 1
particle minecraft:heart ~ ~1.5 ~ 0.8 0.8 0.8 0.1 20 force
playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 1 1.3
execute if score #quest sr_quest_id matches 5 run scoreboard players add #quest sr_quest_prog 1
function soulbound_rpg:duo/add_bond_10
execute if score #global sr_letter_idx matches 1 run tellraw @a [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": true}, {"text": "«Contigo hasta el End y de regreso ♥»", "color": "white"}]
execute if score #global sr_letter_idx matches 2 run tellraw @a [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": true}, {"text": "«Eres mi diamante favorito en todo este mundo ♥»", "color": "white"}]
execute if score #global sr_letter_idx matches 3 run tellraw @a [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": true}, {"text": "«¿Construimos nuestra casita y tomamos cafecito? ♥»", "color": "white"}]
execute if score #global sr_letter_idx matches 4 run tellraw @a [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": true}, {"text": "«Siempre te voy a revivir si cae un Creeper ♥»", "color": "white"}]
execute if score #global sr_letter_idx matches 5 run tellraw @a [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": true}, {"text": "«Mejor dúo RPG de la historia ♥»", "color": "white"}]
execute if score #global sr_letter_idx matches 6 run tellraw @a [{"text": "💌 Carta de Amor: ", "color": "light_purple", "bold": true}, {"text": "«Te quiero más que a una pila entera de Netherite ♥»", "color": "white"}]
