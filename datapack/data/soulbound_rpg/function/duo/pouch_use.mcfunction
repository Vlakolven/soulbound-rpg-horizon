execute if score @s sr_cd_pouch matches 1.. run return 0
scoreboard players set @s sr_cd_pouch 20
tag @s remove sr_pouch_done
execute if items entity @s weapon.offhand * unless data storage soulbound_rpg:duo pouch.id run function soulbound_rpg:duo/pouch_deposit
execute if entity @s[tag=!sr_pouch_done] unless items entity @s weapon.offhand * if data storage soulbound_rpg:duo pouch.id run function soulbound_rpg:duo/pouch_withdraw
execute if entity @s[tag=!sr_pouch_done] if items entity @s weapon.offhand * if data storage soulbound_rpg:duo pouch.id run tellraw @s {"text": "🎒 La Bolsa ya guarda un objeto. Vacía tu mano izquierda para retirarlo.", "color": "yellow"}
execute if entity @s[tag=!sr_pouch_done] unless items entity @s weapon.offhand * unless data storage soulbound_rpg:duo pouch.id run tellraw @s {"text": "🎒 Bolsa vacía. Pon un objeto en tu mano izquierda (tecla F) y vuelve a usar la Bolsa para guardarlo.", "color": "gray"}
tag @s remove sr_pouch_done
