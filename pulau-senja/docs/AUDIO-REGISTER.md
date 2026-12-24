# Audio coverage register

Written by `node tools/audio-check.js`. "Measured" means the signal passed the automatic checks (no clipping, no offset, right loudness, clean start and end, no harsh top end). It does not mean anyone has listened to it. Listening approval happens in `sound-room.html`.

**Status: technically validated, waiting for the owner to listen.** Sound effects live in `src/11b-sounds.js`, ambience in `src/11c-ambience.js` and music in `src/11c-music.js`. The game only asks for them by name, so any one of the three can be rewritten without touching the other two or the game.

163 sounds (606 variants), 29 seamless textures, 73 instruments, 25 compositions. 325 register lines, 0 missing, 0 measurement flags.

## Actions

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| level | called from 08-state.js, 09-game.js, 09b-powers.js, 13-screens.js | level | in game | measured |  |
| no | called from 08-state.js, 09-game.js, 09c-rooms.js, 09d-decor.js, 09e-moving.js, 09h-roads.js, 09l-places.js, 13-screens.js, 14-shops.js, 14c-town-screens.js, 14h-by-hand.js, 14i-devroom.js, 14j-mysteries.js, 14t-copies.js, 14u-plan.js | no | in game | measured |  |
| coin | called from 08-state.js | coin | in game | measured |  |
| quest | called from 08b-tales.js, 09-game.js, 14-shops.js, 14c-town-screens.js, 14d-favour-screens.js, 14t-copies.js, 14u-plan.js | quest | in game | measured |  |
| ui | called from 08b-tales.js, 09c-rooms.js, 09d-decor.js, 12-ui-core.js, 13-screens.js, 13d-worldmap.js, 14g-night.js, 14i-devroom.js, 14k-walking.js, 14l-questions.js, 14p-studio.js, 14u-plan.js, 15-input-title.js | ui | in game | measured |  |
| secret | called from 08b-tales.js, 09-game.js, 09b-powers.js, 14-shops.js, 14i-devroom.js, 14j-mysteries.js, 14l-questions.js, 14u-plan.js | secret | in game | measured |  |
| gift | called from 08b-tales.js, 14-shops.js, 14j-mysteries.js, 14o-fish-ring.js | gift | in game | measured |  |
| heart | called from 08c-courtship.js, 14-shops.js | heart | in game | measured |  |
| win | called from 08c-courtship.js, 13-screens.js, 14-shops.js, 14b-oil-screens.js, 14c-town-screens.js, 14g-scenes.js, 14h-by-hand.js, 14j-mysteries.js, 14u-plan.js | win | in game | measured |  |
| clank | called from 08d-oil.js, 09-game.js, 14b-oil-screens.js | clank | in game | measured |  |
| water | called from 08d-oil.js, 09-game.js, 09b-powers.js, 14b-oil-screens.js | water | in game | measured |  |
| splash | called from 08d-oil.js, 09-game.js, 09b-powers.js, 09k-voyage.js, 10b-life.js, 10c-motion.js, 14-shops.js, 14r-touches.js | splash | in game | measured |  |
| place_soft | called from 08d-oil.js, 09b-powers.js, 09d-decor.js, 13-screens.js, 13b-moments.js | place_soft | in game | measured |  |
| boss | called from 09-game.js | boss | in game | measured |  |
| harvest | called from 09-game.js, 09b-powers.js, 14-shops.js, 14u-plan.js | harvest | in game | measured |  |
| plant | called from 09-game.js, 09b-powers.js | plant | in game | measured |  |
| snap | called from 09-game.js | snap | in game | measured |  |
| cut | called from 09-game.js, 09b-powers.js | cut | in game | measured |  |
| chop | called from 09-game.js, 09e-moving.js | chop | in game | measured |  |
| fall | called from 09-game.js | fall | in game | measured |  |
| mine | called from 09-game.js, 09b-powers.js, 14b-oil-screens.js | mine | in game | measured |  |
| break | called from 09-game.js, 09b-powers.js, 09e-moving.js, 14u-plan.js | break | in game | measured |  |
| dig | called from 09-game.js, 09b-powers.js | dig | in game | measured |  |
| swish | called from 09-game.js | swish | in game | measured |  |
| engine_tool | called from 09-game.js | engine_tool | in game | measured |  |
| place | called from 09-game.js, 09b-powers.js, 09d-decor.js, 09e-moving.js, 13-screens.js, 14c-town-screens.js, 14u-plan.js | place | in game | measured |  |
| pet | called from 09-game.js | pet | in game | measured |  |
| pop | called from 09-game.js, 13-screens.js, 14e-road-screens.js, 14h-by-hand.js, 14i-devroom.js, 14p-studio.js, 14r-touches.js, 14u-plan.js | pop | in game | measured |  |
| door | called from 09-game.js, 09l-places.js, 14-shops.js | door | in game | measured |  |
| chest | called from 09-game.js, 13-screens.js, 14-shops.js, 14i-devroom.js | chest | in game | measured |  |
| bell | called from 09-game.js | bell | in game | measured |  |
| cast | called from 09-game.js, 09b-powers.js | cast | in game | measured |  |
| kill | called from 09-game.js | kill | in game | measured |  |
| hurt | called from 09-game.js | hurt | in game | measured |  |
| ko | called from 09-game.js, 09b-powers.js | ko | in game | measured |  |
| boom | called from 09-game.js, 14b-oil-screens.js | boom | in game | measured |  |
| shot | called from 09-game.js | shot | in game | measured |  |
| step (chooses by ground) | called from 09-game.js, 14q-doing.js | step_grass, step_sand, step_dirt, step_stone, step_wood, step_water, step_mud, step_ash, step_road, ride | in game | measured |  |
| bite | called from 09-game.js | bite | in game | measured |  |
| sleep | called from 09-game.js, 09b-powers.js | sleep | in game | measured |  |
| anvil | called from 09b-powers.js, 14-shops.js, 14c-town-screens.js | anvil | in game | measured |  |
| gong | called from 09b-powers.js | gong | in game | measured |  |
| crit | called from 09b-powers.js | crit | in game | measured |  |
| type | called from 09b-powers.js, 09d-decor.js, 14b-oil-screens.js | type | in game | measured |  |
| page | called from 09b-powers.js, 09d-decor.js, 12-ui-core.js, 13-screens.js, 13c-sheets.js, 14-shops.js, 14c-town-screens.js, 14e-road-screens.js, 14g-night.js, 14h-by-hand.js, 14l-questions.js, 14u-plan.js | page | in game | measured |  |
| load | called from 09b-powers.js, 14b-oil-screens.js | load | in game | measured |  |
| ready | called from 09b-powers.js, 14h-by-hand.js | ready | in game | measured |  |
| thunder | called from 09b-powers.js, 10h-lightning.js, 14g-scenes.js | thunder | in game | measured |  |
| wild_hornbill | called from 09b-powers.js | wild_hornbill | in game | measured |  |
| buy | called from 09d-decor.js, 14-shops.js | buy | in game | measured |  |
| sail | called from 09k-voyage.js | sail | in game | measured |  |
| door_heavy | called from 09l-places.js, 14-shops.js, 14l-questions.js | door_heavy | in game | measured |  |
| bounce | called from 10b-life.js | bounce | in game | measured |  |
| plip | called from 10b-life.js | plip | in game | measured |  |
| flap | called from 10b-life.js | flap | in game | measured |  |
| craft | called from 13-screens.js, 14-shops.js, 14b-oil-screens.js, 14g-scenes.js, 14u-plan.js | craft | in game | measured |  |
| coins_big | called from 13-screens.js, 14-shops.js, 14d-favour-screens.js, 14g-night.js | coins_big | in game | measured |  |
| chest_shut | called from 13-screens.js | chest_shut | in game | measured |  |
| ship | called from 13-screens.js | ship | in game | measured |  |
| cook | called from 13-screens.js | cook | in game | measured |  |
| knock | called from 13-screens.js, 14g-scenes.js, 14j-mysteries.js, 14u-plan.js | knock | in game | measured |  |
| eat | called from 14-shops.js, 14b-oil-screens.js | eat | in game | measured |  |
| ladder | called from 14-shops.js | ladder | in game | measured |  |
| hit | called from 14-shops.js | hit | in game | measured |  |
| m_grind | called from 14-shops.js | m_grind | in game | measured |  |
| m_engine | called from 14b-oil-screens.js | m_engine | in game | measured |  |
| creak | called from 14l-questions.js | creak | in game | measured |  |
| reel | called from 14o-fish-ring.js | reel | in game | measured |  |
| snapline | called from 14o-fish-ring.js | snapline | in game | measured |  |
| Weapon swing | chosen while playing | swing, shot | in game | measured |  |
| Weapon lands | chosen while playing | hit, crit | in game | measured |  |
| Machine finished | chosen while playing | ready | in game | measured |  |
| Great machines, tiers 7 to 10 | chosen while playing | engine_tool | in game | measured |  |
| Unknown monster | chosen while playing | mon_default | in game | measured |  |
| Shop doors | chosen while playing | door_shop, door_heavy, door | in game | measured |  |

## Places

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| farm | beds | crickets | in game | measured |  |
| farm | wild calls | wild_songbird, wild_dove, wild_mynah, wild_koel, wild_treefrog, wild_owl, wild_gecko, wild_cicak | in game | measured |  |
| farm | music | bloom, sun, monsoon, harvest | in game | measured |  |
| village | beds | crickets | in game | measured |  |
| village | wild calls | wild_songbird, wild_dove, wild_mynah, bell, ani_rooster, wild_gecko, wild_cicak, ani_dog, wild_owl | in game | measured |  |
| village | music | village | in game | measured |  |
| beach | beds | sea | in game | measured |  |
| beach | wild calls | wild_gull, wild_treefrog | in game | measured |  |
| beach | music | beach | in game | measured |  |
| jungle | beds | cicadas, jungle_night | in game | measured |  |
| jungle | wild calls | wild_hornbill, wild_songbird, wild_gibbon, wild_mynah, wild_koel, wild_treefrog, wild_owl, wild_gecko, wild_bullfrog | in game | measured |  |
| jungle | music | jungle | in game | measured |  |
| mountain | beds | wind, crickets | in game | measured |  |
| mountain | wild calls | wild_eagle, wild_songbird, wild_rubble, wild_owl | in game | measured |  |
| mountain | music | mountain | in game | measured |  |
| mangrove | beds | lapping, cicadas, jungle_night | in game | measured |  |
| mangrove | wild calls | wild_mynah, wild_bullfrog, wild_songbird, wild_treefrog | in game | measured |  |
| mangrove | music | mangrove | in game | measured |  |
| coral | beds | sea, crickets | in game | measured |  |
| coral | wild calls | wild_gull, ani_parrot, wild_gecko, wild_whale | in game | measured |  |
| coral | music | beach | in game | measured |  |
| ember | beds | lava, wind | in game | measured |  |
| ember | wild calls | wild_rubble, wild_groan | in game | measured |  |
| ember | music | ember | in game | measured |  |
| mist | beds | mist_hum | in game | measured |  |
| mist | wild calls | wild_chime, wild_whale, wild_owl | in game | measured |  |
| mist | music | mist | in game | measured |  |
| house | beds | crickets | in game | measured |  |
| house | wild calls | wild_cicak, creak | in game | measured |  |
| greenhouse | beds | m_drip | in game | measured |  |
| greenhouse | wild calls | wild_songbird | in game | measured |  |
| bandar | beds | lapping, crickets | in game | measured |  |
| bandar | wild calls | wild_gull, rope, creak, wild_horn, bell, ani_cat | in game | measured |  |
| bandar | music | bandar | in game | measured |  |
| stilt | beds | lapping, jungle_night | in game | measured |  |
| stilt | wild calls | wild_gull, creak, rope, wild_koel, wild_bullfrog, wild_gecko | in game | measured |  |
| stilt | music | mangrove | in game | measured |  |
| highland | beds | wind, crickets | in game | measured |  |
| highland | wild calls | wild_songbird, wild_dove, wild_eagle, ani_goat, wild_owl, wild_cicak | in game | measured |  |
| highland | music | mountain | in game | measured |  |
| padang | beds | wind, crickets | in game | measured |  |
| padang | wild calls | wild_songbird, wild_eagle, ani_buffalo, wild_owl | in game | measured |  |
| padang | music | harvest | in game | measured |  |
| city | soundscape, wasteland years then city years | wasteland, city, crowd, waste | in game | measured |  |
| rig | beds | sea, m_engine | in game | measured |  |
| rig | wild calls | creak, wild_gull | in game | measured |  |
| rig | music | mist | in game | measured |  |
| caves | beds | cave_air | in game | measured |  |
| caves | wild calls | drip, wild_rubble, wild_crystal | in game | measured |  |
| caves | music | caves, crystal | in game | measured |  |
| temple | beds | cave_air, lapping | in game | measured |  |
| temple | wild calls | wild_groan, wild_chime | in game | measured |  |
| temple | music | temple | in game | measured |  |
| volcano | beds | lava, cave_air | in game | measured |  |
| volcano | wild calls | wild_rubble, wild_groan | in game | measured |  |
| volcano | music | volcano | in game | measured |  |

## Weather

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| rain | bed and events | rain, rain_roof, monsoon | in game | measured |  |
| storm | bed and events | rain, storm, thunder | in game | measured |  |
| wind | bed and events | wind, cloth | in game | measured |  |
| clear | bed and events | none | silent on purpose | n/a | the place speaks for itself |

## Events

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| Flower Parade | music and crowd | festival, crowd | in game | measured |  |
| Coconut Scramble | music and crowd | festival, crowd | in game | measured |  |
| Sundown Regatta Derby | music and crowd | festival, crowd | in game | measured |  |
| Lantern Drift | music and crowd | festival, crowd | in game | measured |  |
| Grand Pasar Malam | music and crowd | festival, crowd | in game | measured |  |
| Toyol Night | music and crowd | festival, crowd | in game | measured |  |
| Kampung Cook-Off | music and crowd | festival, crowd | in game | measured |  |
| Feast of Stars | music and crowd | festival, crowd | in game | measured |  |
| Wedding | music or phrase | wedding | in game | measured |  |
| Ending | music or phrase | ending | in game | measured |  |
| Title | music or phrase | title | in game | measured |  |
| Boss fight | music or phrase | boss | in game | measured |  |
| Night | music or phrase | night | in game | measured |  |
| Shops | music or phrase | shop | in game | measured |  |
| Level up | music or phrase | level | in game | measured |  |
| Quest done | music or phrase | quest | in game | measured |  |
| Achievement | music or phrase | achieve | in game | measured |  |
| Lighthouse wing restored | music or phrase | wing | in game | measured |  |
| Building finished | music or phrase | built | in game | measured |  |
| New day | music or phrase | wake | in game | measured |  |

## Machines

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| preserves_crock | working | m_bubble | in game | measured |  |
| cordial_press | working | m_drip | in game | measured |  |
| drying_rack | working | none | silent on purpose | n/a | this one works in silence |
| essence_still | working | m_drip | in game | measured |  |
| garland_frame | working | none | silent on purpose | n/a | this one works in silence |
| clay_furnace | working | fire | in game | measured |  |
| charcoal_kiln | working | fire | in game | measured |  |
| beehive_box | working | bees | in game | measured |  |
| kaya_pot | working | m_bubble | in game | measured |  |
| cheese_churn | working | m_grind | in game | measured |  |
| loom | working | m_loom | in game | measured |  |
| batik_dye_table | working | m_bubble | in game | measured |  |
| roaster | working | fire | in game | measured |  |
| smokehouse | working | fire | in game | measured |  |
| coconut_mill | working | m_grind | in game | measured |  |
| oil_press | working | m_grind | in game | measured |  |
| sugar_boiler | working | m_bubble | in game | measured |  |
| rice_mill | working | m_grind | in game | measured |  |
| bean_vat | working | m_bubble | in game | measured |  |
| ferment_barrel | working | m_bubble | in game | measured |  |
| seed_extractor | working | m_grind | in game | measured |  |
| recycler | working | m_engine | in game | measured |  |
| gem_garden | working | m_drip | in game | measured |  |
| mushroom_log | working | none | silent on purpose | n/a | this one works in silence |
| fish_trap | working | none | silent on purpose | n/a | this one works in silence |
| mystic_loom | working | m_loom | in game | measured |  |
| sawmill_bench | working | m_saw | in game | measured |  |
| stone_crusher | working | m_grind | in game | measured |  |
| alloy_crucible | working | fire | in game | measured |  |
| clay_oven | working | fire | in game | measured |  |
| pigment_mortar | working | m_grind | in game | measured |  |
| apothecary_table | working | m_bubble | in game | measured |  |
| ageing_cask | working | none | silent on purpose | n/a | this one works in silence |
| jewellers_bench | working | m_tick | in game | measured |  |
| tailors_table | working | m_tick | in game | measured |  |
| parts_bench | working | m_engine | in game | measured |  |
| cabinet_bench | working | m_saw | in game | measured |  |
| packing_table | working | m_tick | in game | measured |  |

## Animals

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| chicken | call | ani_chicken | in game | measured |  |
| duck | call | ani_duck | in game | measured |  |
| quail | call | ani_quail | in game | measured |  |
| peafowl | call | ani_peafowl | in game | measured |  |
| rabbit | call | ani_rabbit | in game | measured |  |
| silkworm | call | ani_silkworm | in game | measured |  |
| goat | call | ani_goat | in game | measured |  |
| cow | call | ani_cow | in game | measured |  |
| buffalo | call | ani_buffalo | in game | measured |  |
| sheep | call | ani_sheep | in game | measured |  |
| pet cat | call | ani_cat | in game | measured |  |
| pet dog | call | ani_dog | in game | measured |  |
| pet monkey | call | ani_monkey | in game | measured |  |
| pet parrot | call | ani_parrot | in game | measured |  |
| pet civet | call | ani_civet | in game | measured |  |
| pet fox | call | ani_fox | in game | measured |  |

## Monsters

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| slime | call, hurt, defeat | mon_slime | in game | measured |  |
| bat | call, hurt, defeat | mon_bat | in game | measured |  |
| mushroom | call, hurt, defeat | mon_mushroom | in game | measured |  |
| crab | call, hurt, defeat | mon_crab | in game | measured |  |
| frog | call, hurt, defeat | mon_frog | in game | measured |  |
| spider | call, hurt, defeat | mon_spider | in game | measured |  |
| golem | call, hurt, defeat | mon_golem | in game | measured |  |
| skeleton | call, hurt, defeat | mon_skeleton | in game | measured |  |
| snake | call, hurt, defeat | mon_snake | in game | measured |  |
| mimic | call, hurt, defeat | mon_mimic | in game | measured |  |
| ghost | call, hurt, defeat | mon_ghost | in game | measured |  |
| imp | call, hurt, defeat | mon_imp | in game | measured |  |
| naga | call, hurt, defeat | mon_naga | in game | measured |  |
| jelly | call, hurt, defeat | mon_jelly | in game | measured |  |
| mummy | call, hurt, defeat | mon_mummy | in game | measured |  |
| lizard | call, hurt, defeat | mon_lizard | in game | measured |  |
| fire | call, hurt, defeat | mon_fire | in game | measured |  |
| lion | call, hurt, defeat | mon_lion | in game | measured |  |

## Villagers

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| 10 people | speech murmur, own pitch each | voice_elder_m | in game | measured | Elder Henry, Old Moss, Old Otis, Baba Chang, Gopal, Gus, Elder Marlin, Ellis, Old Arthur, Old Cog |
| 4 people | speech murmur, own pitch each | voice_elder_w | in game | measured | Auntie Rosie, Granny Joy, Granny Snow, Grandmother Odval |
| 5 people | speech murmur, own pitch each | voice_deep | in game | measured | Captain Bala, Big Duke, Rocky, Cliff, Tiny |
| 43 people | speech murmur, own pitch each | voice_woman | in game | measured | Mei Lin, Dr. Anjali, Nora, Lani, Talia, Hana, Jasmine, Lady Sterling, Zara, Mimi, Nadia, Coco, Priya, Inara, Marisol, Madam Siew, Bonnie, Paige, Violet, Yuki, Sophia, Pearl, Lily, Marina, Magnolia, Gemma, Camille, Dahlia, Auntie Clementine, Skye, Silvia, Candy, Misty, Leona, Sarnai, Zolzaya, Ruby, Indie, Bella, Luna, Wick, Sage, Harper |
| 32 people | speech murmur, own pitch each | voice_man | in game | measured | Miles, Ravi, Kai, Benny, Teo, Hank, Captain Lim, Felix, Raju, Kenji, Barney, Drake, Byron, Frankie, Jai, Mister Boo, Uncle Inky, Billy, Dash, Forrest, Fogarty, Gale, Sal, Piper, Khan Rufus, Altan, Temuri, Ronan, Boomer, Chance, Slim, Uncle Morty |
| 6 people | speech murmur, own pitch each | voice_kid | in game | measured | Finn, Ada, Little Ray, Twig, Erden, Poppy |

## Items

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| veg (48) | pick up, place, eat | pop, eat, drink | in game | measured |  |
| seed (187) | pick up, place, eat | pop | in game | measured |  |
| grain (8) | pick up, place, eat | pop, eat | in game | measured |  |
| fruit (56) | pick up, place, eat | pop, eat, drink | in game | measured |  |
| spice (18) | pick up, place, eat | pop, drink, eat | in game | measured |  |
| flower (28) | pick up, place, eat | pop | in game | measured |  |
| special (29) | pick up, place, eat | pop, eat | in game | measured |  |
| artisan (470) | pick up, place, eat | pop, orepick, eat, drink | in game | measured |  |
| fish (136) | pick up, place, eat | flop, eat, drink | in game | measured |  |
| bug (50) | pick up, place, eat | pop | in game | measured |  |
| forage (50) | pick up, place, eat | pop, eat, drink | in game | measured |  |
| material (61) | pick up, place, eat | pop, orepick | in game | measured |  |
| gem (44) | pick up, place, eat | gempick | in game | measured |  |
| artifact (66) | pick up, place, eat | gempick | in game | measured |  |
| drop (30) | pick up, place, eat | pop | in game | measured |  |
| animal (13) | pick up, place, eat | pop, eat, drink | in game | measured |  |
| trash (5) | pick up, place, eat | bin | in game | measured |  |
| dish (137) | pick up, place, eat | load, drink, eat | in game | measured |  |
| tool (77) | pick up, place, eat | place_metal | in game | measured |  |
| weapon (30) | pick up, place, eat | place_metal | in game | measured |  |
| hat (20) | pick up, place, eat | pop | in game | measured |  |
| charm (25) | pick up, place, eat | pop, orepick | in game | measured |  |
| boots (7) | pick up, place, eat | pop | in game | measured |  |
| furniture/home (11) | pick up, place, eat | place, place_soft | in game | measured |  |
| furniture/chest (1) | pick up, place, eat | place | in game | measured |  |
| book (13) | pick up, place, eat | page | in game | measured |  |
| craft/chest (1) | pick up, place, eat | pop, place | in game | measured |  |
| craft/machine (38) | pick up, place, eat | pop, orepick, place | in game | measured |  |
| craft/sprinkler (4) | pick up, place, eat | pop, place_metal | in game | measured |  |
| craft/deco (5) | pick up, place, eat | pop, orepick, place | in game | measured |  |
| craft/path (3) | pick up, place, eat | pop, place_stone | in game | measured |  |
| craft/fert (6) | pick up, place, eat | pop | in game | measured |  |
| craft/bait (3) | pick up, place, eat | pop | in game | measured |  |
| craft/tackle (4) | pick up, place, eat | pop | in game | measured |  |
| craft/bomb (3) | pick up, place, eat | pop | in game | measured |  |
| craft/potion (3) | pick up, place, eat | pop, drink | in game | measured |  |
| craft/totem (4) | pick up, place, eat | pop | in game | measured |  |
| craft/kitchen (1) | pick up, place, eat | pop, place_metal | in game | measured |  |
| craft/ship (1) | pick up, place, eat | pop, place | in game | measured |  |
| treasure (13) | pick up, place, eat | gempick | in game | measured |  |
| craft/device (9) | pick up, place, eat | pop, place | in game | measured |  |
| craft/gadget (8) | pick up, place, eat | pop | in game | measured |  |
| craft/decoy (1) | pick up, place, eat | pop | in game | measured |  |
| fixture (9) | pick up, place, eat | pop, place | in game | measured |  |

## Obstacles

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| Great Stump | too weak, hit, broken | clank, chop, fall | in game | measured |  |
| Fallen Giant | too weak, hit, broken | clank, chop, fall | in game | measured |  |
| Petrified Ironwood | too weak, hit, broken | clank, chop, fall | in game | measured |  |
| Mossy Boulder | too weak, hit, broken | clank, mine, break | in game | measured |  |
| Basalt Block | too weak, hit, broken | clank, mine, break | in game | measured |  |
| Gold-Veined Crag | too weak, hit, broken | clank, mine, break | in game | measured |  |
| Fallen Star | too weak, hit, broken | clank, mine, break | in game | measured |  |

## Scenery

| Element | Role | Audio | Status | Validation | Note |
|---|---|---|---|---|---|
| bush |  | none | silent on purpose | n/a | stands still |
| hedge |  | none | silent on purpose | n/a | stands still |
| bigbush |  | none | silent on purpose | n/a | stands still |
| fern |  | none | silent on purpose | n/a | stands still |
| fence |  | none | silent on purpose | n/a | stands still |
| bench |  | none | silent on purpose | n/a | stands still |
| bin | nearby or touched | chest | in game | measured |  |
| binopen | nearby or touched | bin, flies | in game | measured |  |
| bike |  | none | silent on purpose | n/a | stands still |
| crates |  | none | silent on purpose | n/a | stands still |
| pots |  | none | silent on purpose | n/a | stands still |
| stall | nearby or touched | none | silent on purpose | n/a | stands still |
| parasol |  | none | silent on purpose | n/a | stands still |
| mat |  | none | silent on purpose | n/a | stands still |
| boatup |  | none | silent on purpose | n/a | stands still |
| nets |  | none | silent on purpose | n/a | stands still |
| drum |  | none | silent on purpose | n/a | stands still |
| hay |  | none | silent on purpose | n/a | stands still |
| cart |  | none | silent on purpose | n/a | stands still |
| log |  | none | silent on purpose | n/a | stands still |
| boulder |  | none | silent on purpose | n/a | stands still |
| lavarock |  | none | silent on purpose | n/a | stands still |
| lantern |  | none | silent on purpose | n/a | stands still |
| planter |  | none | silent on purpose | n/a | stands still |
| post | nearby or touched | none | silent on purpose | n/a | stands still |
| buoy |  | none | silent on purpose | n/a | stands still |
| searock | nearby or touched | none | silent on purpose | n/a | stands still |
| sandcastle |  | none | silent on purpose | n/a | stands still |
| pole |  | none | silent on purpose | n/a | stands still |
| well |  | none | silent on purpose | n/a | stands still |
| nest |  | none | silent on purpose | n/a | stands still |
| cone |  | none | silent on purpose | n/a | stands still |
| hydrant |  | none | silent on purpose | n/a | stands still |
| fountain | by distance | fountain | in game | measured |  |
| windmill | by distance | mill | in game | measured |  |
| forge | by distance | fire | in game | measured |  |
| volcano mouth | by distance | lava | in game | measured |  |
| ponds and coasts | by distance | lapping, stream, sea | in game | measured |  |
| crabs | by distance | scuttle | in game | measured |  |
| birds taking off | by distance | flap | in game | measured |  |
| ball, coconut, takraw | by distance | bounce | in game | measured |  |

## Composed but not reached by a rule yet

net, catch, trishaw, giftbad, stomp, explosive_fuse, mon_dragon, wild_tractor, kompang, leaves

## Measurement flags

none
