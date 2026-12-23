// ---------- New Sundown: a hundred years, from dead land to metropolis. One project, one night, one year ----------
const ERAS = [[0, 'Dead Land', 'Nothing has grown here since the mine burned.'], [10, 'Restored Soil', 'The first green in living memory.'], [22, 'Kampung', 'Smoke from kitchens instead of from the ground.'], [38, 'Town', 'There is a queue at the bakery. A real queue.'], [56, 'City', 'The lights can be seen from the lighthouse.'], [76, 'Metropolis', 'Half a million people and one very old farmer.'], [100, 'City of the Hundredth Year', 'They named the central station after you.']];
// name | what is drawn (g ground, b new building, u upgrade of an earlier project) | goods | note
const PROJECTS = rows(`
Clear the First Acre|g:clear|wood*30,stone*30|Somebody has to pick up the first stone.
Dig the Old Well Out|b:well|stone*60,plant_fiber*40|At nineteen metres, a drip. At twenty, a dance.
Compost Trenches|g:soil1|basic_fertilizer*30,plant_fiber*80|It smells like hope and fish heads.
Windbreak of Bamboo|g:trees1|bamboo_shoot*10,wood*60|Three hundred stalks to argue with the wind.
Wash the Salt from the Soil|g:soil2|plant_fiber*60,stone*80|A season of rain, aimed carefully.
Surveyor's Hut|b:hut:c98a54|plank*30,bronze_bar*2|One table, one lamp, one enormous sheet of paper.
Bring Back the Worms|g:soil3|worm_bait*40,rich_fertilizer*8|Introduced one by one. Some were named.
The First Stream|g:river|clay*40,stone*120|Billy says he caught something in it already. He did not.
Seed Shelter|b:hut:7aa85a|plank*40,sunflower*10|A shelf for everything that must not be lost.
Plant the Thousand Trees|g:trees2|hardwood*20,mango*5|The last one was planted by a child who asked if it was finished.
A Road Home|g:road1|cement_mix*20,stone*100|It joins the world at both ends now.
Three Brave Families|b:house:e0b070|plank*60,rice*20|They brought a goat, a radio and no doubts at all.
Rice Terrace|b:paddy|rice*40,clay*40|The first bowl went to the well-digger.
Cook House|b:house:f0a070|brick*20,coconut_oil*3|Nobody eats alone here. It is a rule.
Clinic of One Bed|b:house:e8f0f0|plank*50,wild_salve*5|The bed is mostly used by a cat.
Goat Pens|b:barn|wood*260,cassava*30|The goats wrote their own map of the town.
Little School|b:house:f0d060|plank*60,paper*20|Eleven pupils, four desks, one very good window.
Water Tower|b:watertower|steel_bar*8,plank*40|Every tap in town opened at once. People cheered at a tap.
Sunday Market|b:stall|dyed_cloth*3,tomato*40|Haggling began at dawn and has not ended.
Bridge of Hands|g:bridge|hardwood_beam*20,steel_bar*4|A name is carved for everyone who lifted a plank.
Lantern Lane|g:lamps|storm_lantern*4,coconut_oil*5|Children were allowed up late to see it lit.
House of Worship|b:shrine|stone*260,jasmine*20|Every faith has a day. The roof does not mind.
Weavers' Row|b:shop:4a7ab8|thread_spool*20,plank*60|Forty looms. From the road it sounds like rain.
Sawmill|b:mill|gear*12,hardwood_beam*20|It plants two for every one it takes. The rule is painted on the saw.
Fish Ponds|b:pond|clay*80,river_quartz*5|Tilapia, and one koi that thinks it is the mayor.
Bakery with a Queue|b:shop:e8a860|brick*40,wheat_flour*15|Bonnie sent her second-best rolling pin.
Tea House on the Corner|b:shop:7ab890|dried_tea*8,wood*220|All town decisions are made here, unofficially.
Post Office|b:shop:d8584a|brick*40,paper*40|The first letter was addressed to the future. It is still waiting.
Football Field|g:field|plant_fiber*150,rich_fertilizer*10|The goats won the first match.
Fire Station|b:shop:c83a3a|steel_bar*15,brick*50|One truck, four volunteers, one very loud bell.
Upgrade the Clinic|u:15:hall:e8f0f0|glass_pane*20,healers_kit*4|There are nine beds now. The cat has its own.
Potters' Yard|b:shop:b8683a|clay*120,coal*60|Every cup in town is slightly crooked, on purpose.
Workers' Cottages|b:house:9ac0d8|plank*120,brick*60|Six doors, six colours, no arguments about it.
Bus to the Port|g:busstop|engine*1,cement_mix*40|Twice a day, or whenever the driver feels like it.
Cinema Sundown|b:hall:b04a6a|kampung_radio*2,circuit*4|The first film was about a farm. The hero had your hat.
Radio Tower|b:radio|circuit*8,steel_frame*4|Now broadcasting weather, songs and birthday wishes.
Covered Pasar|u:19:arcade:d8a040|hardwood_beam*40,steel_frame*5|There is a roof now, so rain is somebody else's problem.
Town Hall|b:hall:e8d8b0|brick*120,gold_bar*10|The key is large, ceremonial and usually lost.
Pave the Main Street|g:road2|cement_mix*90,coal*60|Somebody swept it before it was finished. Marisol, probably.
Shophouse Terrace|b:shophouse:e87a5a|brick*120,glass_pane*20|Shop below, family above, laundry everywhere.
Second Terrace|b:shophouse:5aa8b8|brick*120,coloured_glass*12|Built to match the first, but its owners insist that it is nicer.
Bank of Small Savings|b:hall:c8c0a8|gold_bar*20,stone*400|The vault holds coins, deeds and one child's tooth.
Public Library|b:hall:8a6ab0|hardwood*80,indigo*20|Paige was the first to fall asleep in it.
Central Park|g:park|heliconia*20,pink_lotus*10|You may walk on the grass. That was the whole argument.
Brewery and Cordial Works|b:factory:a86a3a|mango_cordial*10,copper_bar*50|The whole street smells of mango on Thursdays.
Railway Station|b:station|steel_frame*14,engine*2|The first train was late. The crowd was delighted.
Night Market Street|g:neon1|glow_bait*6,copper_bar*40|One hundred stalls. You will come home with a goldfish.
Grand Hotel Sundown|b:block:f0c8a0|steel_frame*12,songket*2|Two hundred rooms, all of them facing the sunset. Do not ask how.
Hospital|u:15:block:e8f4f4|steel_frame*12,healers_kit*10|It is named for the woman who kept the one bed.
Technical College|u:17:hall:e0b040|circuit*16,brick*150|The little school kept its window. It is in the lobby.
Harbour Canal|g:canal|stone*900,cobalt_bar*10|Boats come to the door now. So do the pelicans.
Shophouse Mile|b:shophouse:d8b84a|brick*180,glass_pane*50|Forty shutters go up at eight. It is better than any alarm.
Opera House|b:dome:e8e0f0|silk_cloth*8,gold_bar*30|Madam Siew sang the roof in. One tile fell.
Glass Factory|b:factory:6a9ab0|volcanic_glass*5,coal*150|They make windows, lenses and one unreasonably large marble.
Apartment Blocks|b:block:d89a7a|steel_frame*20,cement_mix*150|Two hundred families and one shared, disputed mango tree.
City Charter Monument|g:monument|cement_mix*60,gold_bar*40|All the names from the bridge are on it, and room for more.
Tram Line One|g:tram|engine*6,cobalt_bar*25|Ding. That is the whole announcement.
Seed Vault and Lab|b:lab|rafflesia*1,cobalt_bar*20|Extinct is a word they are working on.
Newspaper Tower|b:tower:c8b088|steel_frame*24,writing_ink*12|The first headline was: It Stands.
Botanic Dome|b:dome:9ae0b8|purple_orchid*20,cobalt_bar*30|There are four climates and one lost tourist.
Covered Stadium|b:stadium|steel_frame*30,cement_mix*220|Capacity twenty thousand. The goats have a box.
Second Bridge|g:bridge2|cobalt_bar*30,iron_bar*120|Lit from below, so the river looks like it is thinking.
Electric Tram Depot|b:station:4a9a8a|cobalt_bar*35,golem_core*10|The trams are washed at night, by hand, by choice.
Insurance Tower|b:tower:7a9ac0|steel_frame*30,orichalcum_bar*6|Chance has a permanent desk in it.
Fashion Arcade|u:23:block:d87ab0|royal_batik*4,orichalcum_bar*6|Indie came out of hiding to cut the ribbon. Perfectly.
Clean Water Works|b:lab:5ab0d8|orichalcum_bar*10,blue_coral*5|What leaves the city is cleaner than what enters.
Conservatory of Music|u:35:dome:d0b0e8|orichalcum_bar*10,silk_cloth*10|On warm evenings the whole street practises.
Observatory Tower|b:tower:5a5a9a|brass_telescope*4,orichalcum_bar*8|Skye moved in the first night and has not come down.
Neon Boulevard|g:neon2|orichalcum_bar*12,firefly*10|Best seen after rain.
University|u:17:campus|orichalcum_bar*15,cobalt_bar*50|Eleven pupils became eleven thousand.
Sky Garden Flats|b:garden:a8d0b0|orichalcum_bar*15,frangipani*30|Every balcony grows its own dinner.
Museum of the Dead Land|b:hall:8a7a70|orichalcum_bar*12,fern_fossil*3|One room is only the old soil, under glass. People go quiet.
Trade Centre|b:tower:d0b070|orichalcum_bar*20,gold_bar*80|Merbau Port pretends not to be jealous.
Solar Fields|g:solar|circuit*50,coloured_glass*60|The sun was here all along. It only had to be asked.
Sundown Broadcasting|u:36:tower:e07a5a|kampung_radio*12,orichalcum_bar*14|Still birthday wishes, every evening at six.
International Station|u:46:dome:e8c890|orichalcum_bar*28,starmetal_bar*4|Eleven platforms. The goats prefer platform three.
Twin Towers of Dusk|b:twin|starmetal_bar*8,orichalcum_bar*30|Between them, twice a year, the sun sets exactly.
Monorail|g:monorail|golem_motor*4,steel_frame*60|Look up. Someone is always waving.
Children's Hospital|b:garden:f0c0d0|starmetal_bar*8,miracle_berry*5|There is a slide from every floor.
Vertical Farm One|b:garden:80c070|starmetal_bar*9,star_fertilizer*20|Forty fields, stacked. You were asked to plant the first seed.
Lotus Convention Hall|b:dome:f0a0c0|starmetal_bar*10,pink_lotus*50|It opens in the morning and closes at dusk. The building does.
Undersea Tunnel|g:tunnel|starmetal_bar*12,blue_coral*10|You can see fish looking in, equally curious.
Robotics Works|b:factory:8090c0|golem_motor*10,circuit*60|They build gentle machines. The first one waters plants.
Archive of Every Recipe|u:43:tower:b090d0|starmetal_bar*12,feast_of_senja*1|Granny Joy's page says only: more.
Hanging Forest|u:71:garden:60b080|starmetal_bar*14,mango*100|The hornbills chose the fortieth floor.
Peace Bell Tower|b:tower:e8d8a0|starmetal_bar*14,gold_bar*150|It rings once a year, very softly, and everybody stops.
Sky Bridge|g:skybridge|starmetal_bar*15,cobalt_bar*100|Jai built it. He never once looked down.
Weather Institute|b:lab:c0d0f0|starmetal_bar*15,stormberry*20|They can move a cloud, politely, a few metres.
Floating Market Plaza|g:float|starmetal_bar*15,hardwood*300|Driftwood Village teaches the city how to live on water.
Grand Library Spire|b:spire:c0a8f0|starmetal_bar*18,first_seed_fruit*1|There is one book in it with no ending. It is yours.
Moonlight Theatre|u:53:dome:b8b8f8|starmetal_bar*18,moonfruit*5|There is no roof on clear nights. There is a rule about whispering.
Maglev Line|g:maglev|sky_engine*2,steel_frame*100|Port to city in four minutes. The old driver still rides his bus.
Hall of Endangered Things|b:garden:e0d090|starmetal_bar*20,ghost_orchid*1|Its aim is to have nothing left to put in it.
Sundown Spire|b:spire:f0b060|skymetal_bar*10,cut_diamond*4|The tallest thing anybody here has ever built together.
River of Lights|g:lights|starmetal_bar*20,prismatic_pearl*1|Every window agreed on one night to face the water.
Space Lift Foundation|b:lift|sky_engine*4,naga_gold_horn*1|They have only built the bottom. It is a very good bottom.
Garden of a Thousand Trees|g:grove|starmetal_bar*22,worldroot*1|The first thousand are all still here. Somebody counted.
Museum of You|b:shrine:f8e0a0|starmetal_bar*25,crown_of_the_island*1|You asked them not to. They did it anyway. It has your old hoe.
The Hundredth Lantern|g:festival|starmetal_bar*30,prismatic_pearl*2|One lantern for every year, let go together.
City of the Hundredth Year|b:spire:ffe8b0|skymetal_bar*20,eternal_lotus*1|At the very top is a small room with a window and a pot of soil.
`).map((r, i) => { const [k, ...a] = r[1].split(':'); return { id: i, n: r[0], k, a, mats: r[2].split(',').map(s => { const [a, b] = s.split('*'); return [a, +b || 1]; }), d: r[3], cost: cityCost(i) }; });
const cityYear = () => S.city ? S.city.y : 0, eraOf = y => ERAS.filter(e => e[0] <= y).pop();
const cityHas = f => PROJECTS.slice(0, cityYear()).some(p => p.k === 'g' && p.a[0] === f);
// lots: eight columns of plots on five streets, filled in the order the city chose
const LOTS = []; for (const row of [2, 1, 3, 0, 4]) for (const c of [3, 4, 2, 5, 1, 6, 0, 7]) LOTS.push([6 + c * 10 + (c > 3 ? 4 : 0), 12 + row * 12]);
// when every lot is taken, new towers rise where the smallest early buildings stood (project numbers, oldest first)
const RENEW = [6, 9, 14, 16, 12, 13, 33, 24, 25, 26, 32, 30, 28, 27, 18, 40, 45, 41, 42], LOTOF = {}; { let n = 0; for (const p of PROJECTS) if (p.k === 'b') LOTOF[p.id] = n < 40 ? n++ : LOTOF[RENEW[n++ - 40] - 1]; for (const p of PROJECTS) if (p.k === 'u') LOTOF[p.id] = LOTOF[+p.a[0] - 1]; }
const cityLots = () => { const at = {}; for (const p of PROJECTS.slice(0, cityYear())) if (p.k !== 'g') at[LOTOF[p.id]] = { p, spr: p.k === 'u' ? p.a.slice(1) : p.a }; return at; };
PROJECTS.forEach(p => p.mats.forEach(([i]) => { if (!ITEMS[i]) console.error('project', p.n, 'missing', i); }));
