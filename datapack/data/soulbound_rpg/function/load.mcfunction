# Soulbound RPG v2.0 — Initialization
kill @e[tag=sr_vfx]
kill @e[tag=sr_vfx_disp]
scoreboard objectives add sr_init dummy
scoreboard objectives add sr_pid dummy
scoreboard objectives add sr_menu trigger
scoreboard objectives add sr_act trigger
scoreboard objectives add sr_hud_off dummy
scoreboard objectives add sr_class dummy
scoreboard objectives add sr_level dummy
scoreboard objectives add sr_xp dummy
scoreboard objectives add sr_xp_next dummy
scoreboard objectives add sr_sp dummy
scoreboard objectives add sr_stat_pts dummy
scoreboard objectives add sr_str dummy
scoreboard objectives add sr_int dummy
scoreboard objectives add sr_vit dummy
scoreboard objectives add sr_agi dummy
scoreboard objectives add sr_mana dummy
scoreboard objectives add sr_mana_max dummy
scoreboard objectives add sr_slot1 dummy
scoreboard objectives add sr_slot2 dummy
scoreboard objectives add sr_slot3 dummy
scoreboard objectives add sr_active_slot dummy
scoreboard objectives add sr_cd_spell dummy
scoreboard objectives add sr_cd_ring dummy
scoreboard objectives add sr_cd_revive dummy
scoreboard objectives add sr_cd_pouch dummy
scoreboard objectives add sr_cd_combo dummy
scoreboard objectives add sr_downed dummy
scoreboard objectives add sr_hp health
scoreboard objectives add sr_sneak_prev dummy
scoreboard objectives add sr_near_duo dummy
scoreboard objectives add sr_bond_xp dummy
scoreboard objectives add sr_bond_lvl dummy
scoreboard objectives add sr_kills minecraft.custom:minecraft.mob_kills
scoreboard objectives add sr_kills_prev dummy
scoreboard objectives add sr_dmg minecraft.custom:minecraft.damage_dealt
scoreboard objectives add sr_dmg_prev dummy
scoreboard objectives add sr_walk minecraft.custom:minecraft.walk_one_cm
scoreboard objectives add sr_walk_prev dummy
scoreboard objectives add sr_mine_stone minecraft.mined:minecraft.stone
scoreboard objectives add sr_mine_deep minecraft.mined:minecraft.deepslate
scoreboard objectives add sr_mine_coal minecraft.mined:minecraft.coal_ore
scoreboard objectives add sr_mine_iron minecraft.mined:minecraft.iron_ore
scoreboard objectives add sr_mine_dia minecraft.mined:minecraft.diamond_ore
scoreboard objectives add sr_mine_prev dummy
scoreboard objectives add sr_mine_tot dummy
scoreboard objectives add sr_quest_id dummy
scoreboard objectives add sr_quest_prog dummy
scoreboard objectives add sr_quest_goal dummy
scoreboard objectives add sr_letter_idx dummy
scoreboard objectives add sr_tmp dummy
scoreboard objectives add sr_cost dummy
scoreboard objectives add sr_tick20 dummy
scoreboard objectives add sr_food_kind dummy
scoreboard objectives add sr_food_cnt dummy
scoreboard objectives add sr_food_prev dummy
scoreboard objectives add sr_slot dummy
scoreboard objectives add sr_slot_prev dummy
scoreboard objectives add sr_vfx_life dummy
scoreboard objectives add sr_vfx_step dummy
scoreboard objectives add sr_trail_dash dummy
scoreboard objectives add sr_trail_shadow dummy
scoreboard objectives add sr_trail_vortex dummy
scoreboard objectives add sr_meteor_air dummy
scoreboard objectives add sr_beasts dummy
scoreboard objectives add sr_cd_beast dummy
scoreboard objectives add sr_sk_c1 dummy
scoreboard objectives add sr_sk_c2 dummy
scoreboard objectives add sr_sk_c3 dummy
scoreboard objectives add sr_sk_c4 dummy
scoreboard objectives add sr_sk_c5 dummy
scoreboard objectives add sr_sk_m1 dummy
scoreboard objectives add sr_sk_m2 dummy
scoreboard objectives add sr_sk_m3 dummy
scoreboard objectives add sr_sk_m4 dummy
scoreboard objectives add sr_sk_m5 dummy
scoreboard objectives add sr_sk_e1 dummy
scoreboard objectives add sr_sk_e2 dummy
scoreboard objectives add sr_sk_e3 dummy
scoreboard objectives add sr_sk_e4 dummy
scoreboard objectives add sr_sk_e5 dummy
scoreboard objectives add sr_sk_d1 dummy
scoreboard objectives add sr_sk_d2 dummy
scoreboard objectives add sr_sk_d3 dummy
scoreboard objectives add sr_sk_d4 dummy
scoreboard objectives add sr_sk_d5 dummy
scoreboard objectives add sr_sk_el1 dummy
scoreboard objectives add sr_sk_el2 dummy
scoreboard objectives add sr_sk_el3 dummy
scoreboard objectives add sr_sk_el4 dummy
scoreboard objectives add sr_sk_el5 dummy
scoreboard objectives add sr_sk_a1 dummy
scoreboard objectives add sr_sk_a2 dummy
scoreboard objectives add sr_sk_a3 dummy
scoreboard objectives add sr_sk_a4 dummy
scoreboard objectives add sr_sk_a5 dummy
scoreboard players add #global sr_tick20 0
scoreboard players add #global sr_next_pid 0
scoreboard players add #quest sr_quest_id 0
scoreboard players add #couple sr_bond_lvl 1
scoreboard players add #couple sr_bond_xp 0
bossbar add soulbound_rpg:mana_p1 {"text":"💧 MANÁ ARCANO","color":"aqua","bold":true}
bossbar set soulbound_rpg:mana_p1 color blue
bossbar set soulbound_rpg:mana_p1 style notched_10
bossbar set soulbound_rpg:mana_p1 max 100
bossbar set soulbound_rpg:mana_p1 value 100
bossbar add soulbound_rpg:mana_p2 {"text":"💧 MANÁ ARCANO","color":"aqua","bold":true}
bossbar set soulbound_rpg:mana_p2 color blue
bossbar set soulbound_rpg:mana_p2 style notched_10
bossbar set soulbound_rpg:mana_p2 max 100
bossbar set soulbound_rpg:mana_p2 value 100
bossbar add soulbound_rpg:couple {"text":"♥ RETO & VÍNCULO DE PAREJA","color":"light_purple","bold":true}
bossbar set soulbound_rpg:couple color pink
bossbar set soulbound_rpg:couple style notched_10
bossbar set soulbound_rpg:couple max 10
bossbar set soulbound_rpg:couple value 0
execute unless score #quest sr_quest_id matches 1..6 run function soulbound_rpg:duo/quest_next
function soulbound_rpg:rpg/init_rc
function soulbound_rpg:hud/sidebar_init
scoreboard players enable @a sr_menu
scoreboard players enable @a sr_act
tellraw @a [{"text": "✦ Soulbound RPG v2.2 ", "color": "light_purple", "bold": true}, {"text": "(Clic Derecho + 3 Cofres Visuales + Druida Domador) ", "color": "gray"}, {"text": "[🏠 Crear Cabaña con Cofres]", "color": "green", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 506"}, "hover_event": {"action": "show_text", "value": "Construye el Refugio Soulbound con los 3 Barriles visuales"}}, {"text": " "}, {"text": "[⚔ Clases]", "color": "gold", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 2"}, "hover_event": {"action": "show_text", "value": "Elegir clase"}}, {"text": " "}, {"text": "[🎁 Kit]", "color": "aqua", "bold": true, "click_event": {"action": "run_command", "command": "/trigger sr_act set 9"}, "hover_event": {"action": "show_text", "value": "Recibir kit inicial"}}]
