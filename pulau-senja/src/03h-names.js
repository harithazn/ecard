// What things are called and what the names mean. Item ids never change, because saves hold them: only the name that people read is set here.
for (const i of Object.values(ITEMS)) { i.n = i.n.replace('of Senja', 'of Sundown').replace('Gunung Api', 'Mount Ember'); i.d = i.d.replace(/of senja/gi, 'of Sundown').replace(/gunung api/gi, 'Mount Ember'); if (i.src) i.src = i.src.replace(/of Senja/g, 'of Sundown'); }
for (const c of Object.values(CROPS)) if (c.n) c.n = c.n.replace('of Senja', 'of Sundown');
ITEMS.jasmine.n = CROPS.jasmine.n = 'Jasmine Flower'; // Jasmine is also a woman in the village
// one line for every dish and every pantry good. The first words say in plain English what it is
const TASTE = `
steamed_rice|Plain white rice, soft and hot. Everything else on the island is built on it.
fried_egg|One egg, crisp at the edges, still runny in the middle.
grilled_fish|A whole fish over charcoal with a squeeze of lime.
garden_salad|Whatever was ready this morning, washed and torn into a bowl.
fruit_rojak|Mixed fruit salad under a sweet peanut sauce.
coconut_rice|Rice cooked slowly in coconut milk until it smells like a holiday.
kangkung_belacan|Water spinach, fried fast and hot with shrimp paste.
ulam_platter|A plate of raw wild herbs and leaves, for dipping.
roasted_corn|Corn turned over the coals until it pops at you.
banana_fritters|Ripe banana in crackling batter. Best at four o'clock.
sweet_potato_balls|Chewy little fried balls, hollow inside and gone too soon.
cassava_cake|A dense golden cake made from grated cassava and coconut.
tomato_omelette|Eggs folded over sweet cooked tomato. A quick, honest breakfast.
garlic_greens|Greens and a great deal of garlic. Nobody will mind.
okra_sambal|Okra fried in sambal, a hot chili paste.
eggplant_sambal|Soft eggplant buried under sambal, a hot chili paste.
pickle_relish|Chopped pickles, sharp enough to wake up any plate.
papaya_salad|Shredded papaya, pounded with lime and chili.
pumpkin_porridge|Smooth, sweet and orange. For rainy mornings.
mung_bean_porridge|Sweet green bean soup, eaten hot or cold.
taro_pudding|Purple, silky and just sweet enough.
ondeh_ondeh|Green rice balls rolled in coconut. The palm sugar inside bursts when you bite.
pandan_cake|A tall, soft, green sponge cake that tastes of pandan leaf.
kaya_toast|Toast, spread thick with coconut egg jam.
teh_tarik|Milk tea, poured from high up until it is covered in foam. The name means pulled tea.
kampung_coffee|Strong, dark village coffee with sugar at the bottom.
iced_coffee|Coffee, milk and more ice than seems right.
bandung_rose|Red flower syrup in cold milk. Very pink.
roselle_tea|Red, sour and cooling. Made from roselle flowers.
blue_pea_tea|Blue tea from butterfly pea flowers. Add lime and it turns purple.
ginger_tea|Hot ginger that goes all the way down to your boots.
lemongrass_cooler|Lemongrass, lime and ice. It tastes like shade.
mint_lime_soda|Fizzy, green and very cold.
avocado_shake|Thick enough to stand a spoon in, with chocolate down the glass.
mango_lassi|Mango and yoghurt, blended smooth.
coconut_water|Straight from the shell, a little sweet and a little salty.
dragon_smoothie|Dragon fruit in a glass, brighter than any paint.
sugarcane_juice|Pressed cane over ice, with a squeeze of calamansi.
hot_chocolate|Island cacao, melted slowly. For high places and bad days.
nasi_lemak|Coconut rice with small crisp fish, peanuts and an egg, wrapped in a leaf.
nasi_goreng|Fried rice, dark and smoky, with an egg on top.
nasi_kerabu|Rice turned blue by flowers, with fish and torch ginger.
nasi_ulam|Rice tossed with a garden of finely cut herbs.
yellow_rice|Turmeric rice, made for birthdays and good news.
black_rice_pudding|Sticky black rice with a white swirl of coconut cream.
lontong|Soft rice cakes, steamed in banana leaf, in a coconut gravy.
ketupat|Rice boiled in a small woven leaf box. Every feast has a bunch hanging up.
claypot_rice|Rice cooked in a clay pot. Fight somebody for the crisp bottom.
mushroom_risotto|Slow, creamy rice with every mushroom you could find.
laksa|Noodles in a rich coconut soup with fish and shrimp paste. Wear a dark shirt.
asam_laksa|Noodles in a sour tamarind and mackerel soup, with mint.
curry_noodles|Yellow noodles and tofu in a deep, warm curry.
fried_noodles|Tossed in a very hot pan by somebody in a hurry.
char_kway_teow|Flat rice noodles, fried in smoke and soy sauce.
pad_thai|Thai fried noodles with prawns, tamarind and peanuts.
pho|Vietnamese noodle soup. The broth takes all night.
mee_rebus|Yellow noodles and egg under a thick, sweet potato gravy.
satay|Grilled skewers with peanut sauce. Nobody stops at ten.
tofu_satay|Grilled tofu skewers with peanut sauce.
gado_gado|Long beans, tofu and tempeh under warm peanut sauce.
pecel_greens|Water spinach and mung beans with a peanut dressing.
tempeh_crisps|Thin slices of fermented soybean cake, fried until they snap.
tofu_puffs|Golden, hollow and always ready to soak up a sauce.
popiah|A fresh, soft spring roll, stuffed with sweet cooked vegetables.
spring_rolls|Thin, crackling rolls. The noise is half the fun.
curry_puffs|A small fried pie with curried sweet potato inside.
murtabak|A folded pancake, stuffed with egg and onion, crisp on both sides.
roti_canai|Flaky flatbread, thrown in the air before it is fried.
rendang_jackfruit|Jackfruit cooked in coconut and spice until it is dark, dry and tender.
tempoyak_curry|A creamy yellow curry made with fermented durian. Open a window.
green_curry|Thai coconut curry, green from herbs and hotter than it looks.
fish_head_curry|A whole fish head in sour, spicy curry. The cheek is the prize.
tom_yum|Hot and sour Thai soup. It clears your head by force.
tom_kha|Gentle Thai coconut soup with galangal.
bitter_gourd_soup|Bitter, clean and good for you, as everybody will tell you.
lotus_root_soup|A quiet, clear soup, full of little wheels.
bamboo_shoot_curry|Crunchy young bamboo in a golden curry.
seaweed_soup|Light, salty and green. The sea in a small bowl.
fish_ball_soup|Bouncy fish balls in clear broth with coriander. They do actually bounce.
crab_bisque|Smooth crab soup, rich with coconut milk. Dangerously easy to finish.
chili_crab|Crab in a sticky, sweet and spicy sauce. Bring bread and no pride.
black_pepper_crab|Crab in cracked black pepper. Your lips will know about it.
butter_prawns|Fried prawns in a creamy sauce, yellow with curry powder.
sambal_prawns|Prawns cooked in sambal, a hot chili paste.
grilled_squid|Smoky squid on a stick, with salt and calamansi.
banana_leaf_fish|Spiced fish, grilled inside a banana leaf.
steamed_pomfret|A flat silver fish, steamed with ginger and soy.
sweet_sour_fish|Crisp fish in a bright red, sweet and sour sauce.
salted_fish_crisps|Little salted sardines, fried until they shatter.
oyster_omelette|A lacy omelette, crisp outside and full of oysters.
seafood_platter|The whole harbour on one plate.
sushi_boat|Raw fish and rice, served on a small wooden boat.
poke_bowl|Cubes of raw fish over rice, the Hawaiian way.
fish_amok|Cambodian fish curry, steamed until it sets like custard.
volcano_curry|The spoon came back shorter. Eat it on a dare.
cendol|Shaved ice with green rice jelly, coconut milk and palm sugar.
ais_kacang|A mountain of shaved ice with red syrup, sweet corn and beans.
mango_sticky_rice|Ripe mango, warm sticky rice and coconut cream.
bubur_cha_cha|Warm coconut milk with cubes of sweet potato and taro.
durian_crepe|Durian and cream, folded into a thin pancake. It hides nothing.
pineapple_tarts|Crumbly bites topped with sticky pineapple jam.
coconut_candy|Pink and white squares of sugared coconut.
peanut_brittle|Peanuts in hard caramel. Mind your teeth.
layer_cake|Baked one thin layer at a time. Peel it, or bite it. Choose a side.
purple_yam_cake|Soft, violet and gently nutty.
durian_cheesecake|Two loud flavours that somehow get along.
passion_pavlova|Crisp meringue and sharp passion fruit.
fruit_sago|Cold mango and honeydew in coconut milk, with tiny clear pearls.
lychee_jelly|Wobbly, clear and flowery.
honey_tea_eggs|Eggs steeped in tea until their shells leave a marble pattern.
vanilla_custard|Pale, smooth and speckled with real vanilla.
saffron_lotus_feast|Gold and pink, and served without talking.
explorers_ration|Dry, heavy and still good next month.
miners_stew|Thick enough to stay in the bowl when the cave shakes.
farmers_lunchbox|Rice, greens and something fried, packed before sunrise.
hunters_jerky|Chewy, smoky strips for a long day on foot.
lucky_dumplings|One in every batch has a coin in it. Chew carefully.
guardian_broth|A bone-coloured broth that makes you stand up straighter.
tidecaller_stew|Stir it one way and the tide seems to notice.
rainbow_feast|Seven colours on seven little plates.
feast_of_senja|Everything the island does best, on one long table.
fish_roe_curry|Gold gravy full of tiny pops. Make more rice than you think you need.
black_roe_rice_bites|Four small bites. Nobody at the table talks until they are gone.
cheese_toast|Toast, cheese, fire. Some things need no help.
roti_with_dhal|Flaky flatbread to tear up and dip in lentil curry.
sambal_bread_bowl|A round loaf filled with sambal, a hot chili paste. Eat the bowl.
mushroom_cream_soup|Brown, thick and quiet. It asks for bread.
aged_cheese_laksa|Coconut noodle soup with old cheese. It should not work.
black_vinegar_pork_style_tofu|Tofu in dark, sweet vinegar, cooked the way that meat would be.
potato_butter_mash|Mashed potato that is honestly half butter.
blueberry_roti|Flaky flatbread, folded around hill blueberries.
artichoke_fritters|Hard to peel, easy to eat.
truffle_noodles|Plain noodles, and one very expensive smell.
wasabi_sashimi|Raw fish and real wasabi. It goes up your nose, not down.
saffron_rice|Golden rice for guests that you want to impress.
reaper_hot_wings|Made with the hottest chili there is. There is milk on the side for a reason.
island_high_tea|Three small plates, one large pot and nowhere to be.
honey|From the boxes on your farm. It tastes of whatever was flowering.
jungle_honey|Dark wild honey. The bees did not give it up easily.
kaya_spread|Coconut egg jam, sweet and green. For toast.
fine_kaya|Coconut egg jam, stirred for hours by somebody patient.
fresh_cheese|Soft, white and mild.
goat_cheese|Tangy and crumbly, like the goat.
buffalo_curd|Thick set buffalo milk. Good with palm sugar.
cotton_cloth|Light cloth that breathes in the heat.
wool_cloth|Warm hill cloth for cold mornings.
silk_cloth|Smooth and cool, and it moves before you do.
indigo_batik|Cloth patterned by hand with hot wax, then dyed deep blue.
royal_batik|Hand-waxed cloth with gold in the pattern. It was once kept for palaces.
ground_coffee|Roasted and ground this morning. Follow the smell.
dried_tea|Hill tea leaves, rolled and dried.
cocoa_powder|Bitter brown dust that becomes chocolate.
smoked_fish|Fish hung over slow smoke. Keeps for weeks.
fine_smoked_fish|A better fish, smoked by somebody who did not hurry.
royal_smoked_fish|The best of the catch, smoked over sweet wood.
coconut_milk|Pressed from grated coconut. Half the island's cooking starts here.
coconut_oil|For frying, for lamps and for hair.
peanut_oil|Clear, nutty oil for a very hot pan.
palm_sugar|Dark sugar from palm sap. It tastes of caramel and smoke.
milled_rice|Rice with the husk off, ready to cook.
rice_flour|Fine white flour for cakes and noodles.
tofu|Soft white blocks made from soybean milk.
tempeh|Whole soybeans, fermented into a firm, nutty cake.
soy_sauce|Dark, salty and brewed from soybeans for a long time.
salted_roe|Salt, time and a small spoon. Good on hot rice.
caviar|Tiny black pearls that taste of the whole river. People lower their voices around it.
fish_sauce|Salty amber drops of fish and time. Do not smell the barrel.
shrimp_paste|Belacan. A strong brick of dried shrimp. A little is plenty.
charcoal_block|Burns longer and hotter than wood.
sugar|White sugar, boiled down from cane.
sea_salt|Sea water, sunshine and waiting.
rice_noodles|White noodles that soak up any soup.
egg_noodles|Springy yellow noodles made with egg.
cooking_oil|Plain oil for everyday frying.
vinegar|Sharp enough to pickle anything.
curry_powder|Ground spices, warm and yellow. Every family swears by its own.`;
TASTE.trim().split('\n').forEach(l => { const k = l.indexOf('|'); ITEMS[l.slice(0, k)].d = l.slice(k + 1); });
// a word that is not English gets its meaning in front of the description, on everything whose name holds it
const MEANS = { Kangkung: 'Kangkung is water spinach.', 'Bok Choy': 'Bok choy is a crunchy Chinese cabbage.', Daikon: 'Daikon is a big white radish.', Jicama: 'Jicama is a crisp, sweet root.', Moringa: 'Moringa is a tree with leaves that you can eat.', Pandan: 'Pandan is a green leaf that smells of vanilla.', Cempedak: 'Cempedak is a smaller, sweeter jackfruit.', Calamansi: 'Calamansi is a tiny sour lime.', Langsat: 'Langsat is a small fruit, like a sweet grape in a skin.', Nipah: 'Nipah is a palm that grows in salt water.', Pegaga: 'Pegaga is pennywort, a round healing leaf.', Damar: 'Damar is a clear tree gum.', Batik: 'Batik is cloth patterned with hot wax and dye.', Songket: 'Songket is cloth woven with gold thread.', Songkok: 'A songkok is a black velvet cap.', Keris: 'A keris is a dagger with a wavy blade.', Kris: 'A kris is a dagger with a wavy blade.', Kerambit: 'A kerambit is a small knife, curved like a claw.', Parang: 'A parang is a long jungle knife.', Naga: 'A naga is a great sea dragon.', Toyol: 'A toyol is a small, thieving spirit.', Dewa: 'Dewa means god.', Kendi: 'A kendi is an old water jug with a spout.', Kaya: 'Kaya is coconut egg jam.', Kampung: 'Kampung means village.', Wayang: 'Wayang is a shadow puppet show.', Silat: 'Silat is an old island way of fighting.', Jamu: 'Jamu is a drink of roots and herbs.', Rattan: 'Rattan is a climbing palm, used like rope.', Koi: 'A koi is a coloured pond carp.', Arowana: 'An arowana is a long fish with scales like coins.' };
const meansOf = n => Object.keys(MEANS).filter(w => new RegExp(`\\b${w}\\b`).test(n)).map(w => MEANS[w]).join(' ');
for (const i of Object.values(ITEMS)) if (!TASTE.includes('\n' + i.id + '|')) { const m = meansOf(i.n); if (m && !/^(Water spinach|A spouted|A shadow puppet)/.test(i.d)) i.d = `${m} ${i.d}`; }
// what a real cook uses. It is only a note beside the dish: the game's own recipe is shorter, and is listed where you cook
const ONEARTH = `
steamed_rice|rice and water
fried_egg|an egg and a little oil
grilled_fish|a whole fish, salt, oil and lime
garden_salad|lettuce, tomato, cucumber and a dressing
fruit_rojak|pineapple, cucumber, jicama, shrimp paste, tamarind, chili and crushed peanuts
coconut_rice|rice, coconut milk, pandan leaf and salt
kangkung_belacan|water spinach, shrimp paste, chili, garlic and shallots
ulam_platter|raw herbs and vegetables, with a chili and shrimp paste dip
roasted_corn|corn, butter and salt
banana_fritters|banana, flour, rice flour and oil
sweet_potato_balls|sweet potato, tapioca flour, sugar and oil
cassava_cake|cassava, coconut milk, egg and sugar
tomato_omelette|eggs, tomato, onion and salt
garlic_greens|leafy greens, garlic, oil and salt
okra_sambal|okra, chili, shallots, garlic and shrimp paste
eggplant_sambal|eggplant, chili, shallots, garlic and shrimp paste
pickle_relish|cucumber, carrot, vinegar, sugar and salt
papaya_salad|green papaya, lime, chili, fish sauce, palm sugar, tomato and peanuts
pumpkin_porridge|pumpkin, coconut milk, sugar and a pinch of salt
mung_bean_porridge|mung beans, coconut milk, palm sugar and pandan leaf
taro_pudding|taro, coconut milk, sugar and starch
ondeh_ondeh|glutinous rice flour, pandan, palm sugar and grated coconut
pandan_cake|eggs, flour, sugar, coconut milk and pandan juice
kaya_toast|bread, butter and a jam of coconut milk, egg and sugar
teh_tarik|black tea and condensed milk
kampung_coffee|dark roasted coffee and sugar
iced_coffee|coffee, milk, sugar and ice
bandung_rose|rose syrup, evaporated or condensed milk and ice
roselle_tea|dried roselle, water and sugar
blue_pea_tea|butterfly pea flowers, hot water, lime and honey
ginger_tea|fresh ginger, hot water and sugar
lemongrass_cooler|lemongrass, water, sugar and lime
mint_lime_soda|mint, lime, sugar and soda water
avocado_shake|avocado, condensed milk, ice and chocolate syrup
mango_lassi|mango, yoghurt, sugar and sometimes cardamom
coconut_water|nothing but a young coconut
dragon_smoothie|dragon fruit, banana, and milk or yoghurt
sugarcane_juice|pressed sugarcane, often with lime
hot_chocolate|cocoa or chocolate, milk and sugar
nasi_lemak|rice cooked in coconut milk and pandan, with sambal, fried anchovies, peanuts, egg and cucumber
nasi_goreng|cooked rice, sweet soy sauce, garlic, shallots, chili and a fried egg
nasi_kerabu|rice, butterfly pea flowers, raw herbs, toasted coconut, fish and a fish sauce called budu
nasi_ulam|rice, many finely cut herbs, toasted coconut and dried fish
yellow_rice|rice, coconut milk, turmeric and lemongrass
black_rice_pudding|black glutinous rice, palm sugar, pandan and coconut milk
lontong|pressed rice cakes, coconut milk, long beans, cabbage, tofu and tempeh
ketupat|rice and a woven pouch of young palm leaves
claypot_rice|rice, chicken, Chinese sausage, mushrooms and soy sauce
mushroom_risotto|short-grain rice, mushrooms, stock, onion, butter and parmesan
laksa|rice noodles, coconut milk, a spice paste with dried shrimp, prawns and tofu puffs
asam_laksa|rice noodles, mackerel, tamarind, chili, mint, pineapple and torch ginger
curry_noodles|yellow noodles, curry paste, coconut milk, tofu puffs and prawns or chicken
fried_noodles|wheat noodles, soy sauce, garlic, cabbage and egg
char_kway_teow|flat rice noodles, soy sauce, prawns, cockles, bean sprouts, chives and egg
pad_thai|rice noodles, tamarind, fish sauce, palm sugar, prawns or tofu, egg and peanuts
pho|rice noodles, beef or chicken broth, star anise, cinnamon, charred ginger and herbs
mee_rebus|yellow noodles, a sweet potato gravy, boiled egg, bean sprouts and lime
satay|marinated chicken or beef, turmeric, lemongrass and a peanut sauce
tofu_satay|tofu, soy sauce, turmeric and a peanut sauce
gado_gado|boiled vegetables, tofu, tempeh, egg and a peanut sauce
pecel_greens|water spinach, long beans, bean sprouts, and a sauce of peanuts and kaffir lime leaf
tempeh_crisps|tempeh, rice flour, coriander seed, garlic and oil
tofu_puffs|tofu and a lot of hot oil
popiah|a wheat flour wrapper, jicama, carrot, egg and a sweet sauce
spring_rolls|a thin wheat wrapper, cabbage, carrot, mushrooms and often pork
curry_puffs|wheat pastry, potato, curry powder, onion and often chicken
murtabak|wheat dough, egg, onion and spiced minced meat
roti_canai|wheat flour, water, salt and plenty of ghee or oil
rendang_jackfruit|young jackfruit, coconut milk, chili, galangal, lemongrass and toasted coconut
tempoyak_curry|fermented durian, river catfish, turmeric and chili
green_curry|green chili paste, coconut milk, chicken, Thai eggplant and basil
fish_head_curry|a fish head, curry spices, tamarind, okra, eggplant and tomato
tom_yum|prawns, lemongrass, galangal, kaffir lime leaf, chili, mushrooms and lime
tom_kha|coconut milk, chicken, galangal, lemongrass, mushrooms and lime
bitter_gourd_soup|bitter gourd, minced pork or egg, garlic and stock
lotus_root_soup|lotus root, pork ribs, peanuts and red dates
bamboo_shoot_curry|bamboo shoots, coconut milk, turmeric and chili
seaweed_soup|dried seaweed, stock, tofu or egg and sesame oil
fish_ball_soup|fish paste, starch, clear stock and spring onion
crab_bisque|crab, stock, cream, butter, onion and tomato
chili_crab|mud crab, chili, tomato sauce, garlic, egg and vinegar
black_pepper_crab|crab, crushed black pepper, butter, garlic and soy sauce
butter_prawns|prawns, butter, egg yolk, curry leaves and chili
sambal_prawns|prawns, chili, shallots, garlic, tamarind and shrimp paste
grilled_squid|squid, salt, oil, chili and lime
banana_leaf_fish|fish, a chili and turmeric paste, and a banana leaf
steamed_pomfret|pomfret, ginger, spring onion and soy sauce
sweet_sour_fish|fried fish, vinegar, sugar, tomato sauce, pineapple and peppers
salted_fish_crisps|dried salted fish and hot oil
oyster_omelette|small oysters, egg, sweet potato or tapioca starch and chili sauce
seafood_platter|lobster, crab, prawns, squid and lemon
sushi_boat|vinegared rice, raw fish, seaweed, wasabi and soy sauce
poke_bowl|raw tuna, soy sauce, sesame oil, onion and seaweed over rice
fish_amok|freshwater fish, coconut milk, egg, and a paste of lemongrass and turmeric
cendol|rice flour jelly coloured with pandan, coconut milk, palm sugar and shaved ice
ais_kacang|shaved ice, red beans, sweet corn, grass jelly, syrup and evaporated milk
mango_sticky_rice|glutinous rice, coconut milk, sugar and ripe mango
bubur_cha_cha|coconut milk, sweet potato, taro, sago and pandan
durian_crepe|durian, whipped cream and thin pancakes of flour, egg and milk
pineapple_tarts|flour, butter, egg yolk, pineapple, sugar and cinnamon
coconut_candy|grated coconut, sugar and condensed milk
peanut_brittle|peanuts, sugar, butter and syrup
layer_cake|many egg yolks, butter, sugar, flour and warm spices
purple_yam_cake|purple yam, flour, egg, sugar and coconut milk
durian_cheesecake|cream cheese, durian, egg, sugar and a biscuit base
passion_pavlova|egg whites, sugar, cream and passion fruit
fruit_sago|sago pearls, coconut milk, mango and melon
lychee_jelly|lychees, sugar, and gelatine or agar
honey_tea_eggs|eggs, black tea, soy sauce, star anise and cinnamon
vanilla_custard|milk, egg yolks, sugar and vanilla
explorers_ration|hard biscuit, nuts and dried fruit
miners_stew|potato, carrot, onion and whatever meat there is
farmers_lunchbox|rice, vegetables, and egg or fish
fish_roe_curry|fish roe, coconut milk, curry powder, okra and curry leaves
black_roe_rice_bites|vinegared rice, dried seaweed and fish roe
hunters_jerky|thin strips of lean meat, salt and pepper
lucky_dumplings|a wheat wrapper, minced pork, cabbage, ginger and spring onion
cheese_toast|bread, cheese and butter
roti_with_dhal|flatbread, lentils, turmeric, onion and cumin
sambal_bread_bowl|a round loaf, chili, shallots, garlic and shrimp paste
mushroom_cream_soup|mushrooms, butter, onion, flour, stock and cream
black_vinegar_pork_style_tofu|pork trotters, black vinegar, ginger and sugar. This one uses tofu instead
potato_butter_mash|potatoes, butter, milk and salt
blueberry_roti|flatbread dough, blueberries and sugar
artichoke_fritters|artichokes, flour, egg and oil
truffle_noodles|egg noodles, butter, parmesan and shaved truffle
wasabi_sashimi|very fresh raw fish, wasabi and soy sauce
saffron_rice|rice, saffron, butter and stock
reaper_hot_wings|chicken wings, hot chili sauce, butter and vinegar
island_high_tea|tea, small sandwiches, scones, jam and cakes`;
ONEARTH.trim().split('\n').forEach(l => { const k = l.indexOf('|'); ITEMS[l.slice(0, k)].earth = `On planet Earth, it is normally made with ${l.slice(k + 1)}.`; });
