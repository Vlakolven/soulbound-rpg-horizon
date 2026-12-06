execute if score #couple sr_bond_lvl matches 10.. run return 0
scoreboard players add #couple sr_bond_xp 10
execute if score #couple sr_bond_xp matches 100.. run function soulbound_rpg:duo/bond_lvlup
