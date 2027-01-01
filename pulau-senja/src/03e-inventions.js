// ---------- inventions: things that let you do what no other object in the game can do ----------
// rule for this file: if an idea can be described as "like X but stronger", it does not belong here.
item('Storm Cell', 'material', 600, ['stormcell', '9ff', '46c'], 'A little weather, caught and corked. Strange machines run on it.', { src: 'A Storm Mast on a stormy night, or a Parts Bench' });
addChain('parts_bench', 'storm_cell', [['stormberry', 3], ['copper_wire', 2], ['glass_pane', 1]], 1, 10);
rows(`
Tool Table|d_table|c08a4a|8a94a4|wood*20,stone*10|foraging:0|device|Lay a tool on it with the right bars and it is better a few days later. You need the lesson for that metal from Mei Lin.
Storm Mast|d_mast|a8b4c0|ffd84a|copper_wire*4,iron_bar*4,bamboo_board*3|mining:6|device|Lightning strikes it on stormy nights, and sometimes in plain rain, and leaves a Storm Cell. Only one mast is struck a night.
Tempo Coil|d_coil|d89040|9ff|copper_wire*8,gold_bar*2,gear*4|mining:9|device|Feed it a Storm Cell and every machine within four tiles finishes at once.
Cloud Jar|d_jar|cfeaff|5a8ac0|glass_pane*4,paper*4,slime_jelly*6|farming:7|device|Leave it out in the rain and it fills with three clouds. Open one on a dry day to water the whole field.
Season Dome|d_dome|bfe8ff|6ac060|glass_pane*12,steel_frame*1,storm_cell*1|farming:12|device|Inside two tiles of it, every season is the right one. A Storm Cell keeps it warm for ten days.
Twin Gate|d_gate|b07adf|ffe08a|moonsilver_bar*2,moonstone*2,storm_cell*2|foraging:12|device|Set two of them anywhere on the islands. Step into one and out of the other.
Crab Porter|d_crab|e2603a|ffd0a0|shell_powder*6,iron_bar*2,gear*2|fishing:6|device|At dawn it carries finished goods from machines within six tiles to the nearest chest. Paid in rubbish: one piece buys three mornings.
Monkey Foreman|d_monkey|9a6a3a|f0c890|plank*10,rattan_weave*4,gear*3|farming:9|device|At dawn it loads idle machines within six tiles with whatever they made last, if your chests hold the ingredients. Paid in fruit: one buys two mornings.
Drone Station|d_golem|e8dcc0|3a9ab0|golem_motor*1,steel_bar*4,circuit*2,aquamarine*1,candy_cloud*1|farming:10|device|Its drone waters and feeds the whole field. Pour water into the tank, and every morning it waters all the plants that are dry, however far. Put in one kind of fertilizer, and it feeds them too. A Storm Cell lasts for fourteen days of flying.
Golem Farmhand|d_golem|8a94a0|7adfc0|golem_motor*1,steel_bar*4,circuit*1|farming:14|device|At dawn it picks ripe crops within four tiles, puts them in the nearest chest, and sows again if that chest holds the seed. Runs fourteen days on a Storm Cell.
Grafting Knife|g_knife|cfd8e0|5aa040|silver_bar*1,plank*1,silk_thread*1|farming:8|gadget|Cut a ripe plant, then join the cutting to another that is growing. It bears both: the graft fruits three times, each as slowly as its parent.
Potting Trowel|g_trowel|b8c0c8|c86a3a|bronze_bar*1,hardwood*2|farming:4|gadget|Lifts a growing plant or a young fruit tree with its roots, so you can plant it somewhere better.
Vine Grapple|g_grapple|5a9a3a|c0c8d0|jungle_vine*6,spider_cord*3,iron_bar*2|foraging:8|gadget|Swings you straight across up to eight tiles of water or lava, if there is ground beyond.
Wayang Decoy|g_wayang|f0d090|a03020|paper*3,bamboo_board*1,shadow_ink*1|combat:5|decoy|A shadow puppet. For twelve seconds every foe goes after it and forgets you.
Hornbill Whistle|g_whistle|f0a830|332a2a|bamboo_board*2,ash_feather*1,silver_bar*1|foraging:7|gadget|A hornbill flies out and brings back the nearest wild plant, however far. Three times a day.
Yesterday Glass|g_glass|ffe6a0|7a5ac8|skymetal_bar*1,glass_pane*4,storm_cell*2|mining:15|gadget|Turn it, and it is four hours ago. You keep everything you did. Works once a week, for one Storm Cell.
`).forEach(defCraft);
