// ---------- Banana Creek 2: the people. Twenty-eight, and every one of them has a home, a day, a story and something small to ask that is not "bring me ten of these" ----------
// id | name | role | birthday season,day | loves | likes | dislikes | home | day: hour place, ...
// > anybody   + from 4 hearts   * from 8 hearts   s spring | summer | autumn | winter   4 and 8: the two scenes
const CAST2 = `
harun|Elder Henry|Was village head for forty years|0,9|steamed_rice,ginger_tea,trade_bead_string,bronze_drum|dish,fish|drop|village.home1|8 v.hallsteps,13 v.tree,18 v.bridge,21 home
> I was head of this village for forty years. Then somebody in the city found a form that I had not filled in.|The new mayor has a very nice chair. I had a stool. The stool was here every day.|If you want to know what a person needs, do not ask them. Carry something heavy for them and wait.|The notice board shows what people think of you. I would not read it before breakfast.|Why is it called Banana Creek? My great-grandfather ordered barley, and the man at the other end did not hear well. That is the whole story.|Sit. The step is free. The advice is also free, and worth about the same.
+ I have seen eleven young people arrive with a plan. You are the first one who arrived with a shovel.|I know who you talked to today. Do not be alarmed. Everybody tells me everything. It is exhausting.|My knees can tell the weather. My left one is a pessimist.
* I kept the old stool. When you win, it is yours. It wobbles. It keeps you awake in meetings.|Forty years, and I never once knew if I did it well. Then I watched you do it.
s Everything is in flower. Even I feel about sixty.|The creek is going down. When I was a boy I lost a shoe in it. Keep your eyes open.|The forest is on fire, and nobody has to put it out. Go and look.|The people here do not shut their doors in winter. They only shut them more slowly.
4 Elder Henry takes a tin out of his coat. Inside are forty small stones, one for every year. "People threw them at my window when they were angry," he says. "I kept the good ones. Look, this one is Bala's. Excellent arm."
8 He gives you a stone. It is new. "I threw it at Barnaby's window last night," says Elder Henry. "I am seventy-nine. I ran. I have not felt this well in years."
siti|Auntie Rosie|Seeds, and an opinion on everything|1,4|pineapple_tarts,strawberry_jam,cosmos,wool_shawl|flower,fruit,artisan|fish,bug|village.store|8 v.store,17 v.plaza,20 home
> Seeds change with the season. I do not make the rules. I only sell them.|Look at how many days are left before you plant. The carrot does not care about your feelings.|The wind took every roof on this side of the creek except two. Miles built both. I tell people it was my prayers.|I raised five children and one shop. The shop was easier.|Eat something. You are all elbows.|A scarecrow is cheaper than a crow.
+ I put the good seeds at the back for you. Do not tell Benny.|My mother ran this counter. That dent is from her rolling pin. So is this one.|You remind me of my youngest. He also never sleeps. He also never writes.
* You are family now, so you may dry the dishes.|I put your picture behind the till. People ask if you are for sale.
s Spring! Everybody wants everything at once. Stand in the queue. There is no queue. Stand anyway.|Water early. By noon the sun drinks more than the melon does.|Pumpkins want room. So do I.|Most seeds sleep now. If you must plant something, plant snow lotus, and wear gloves.
4 Auntie Rosie hands you an apron with your name on it. "My children all moved away. The apron was lonely." You spend the afternoon counting seeds into packets. You are not allowed to lose count. You lose count.
8 She opens a tin of notes from people who could not pay. Every one is marked settled, in the same pen, on the same night. "The night of the wind," she says. "I could not fix a roof. I could do this."
jaya|Miles|Builds everything here|0,21|hardwood,water_wood,roasted_corn,country_loaf|material,dish|trash|village.carpenter|8 v.workshop,16 v.bank,21 home
> If it has a roof, I can build it. If it had a roof, I can probably still build it.|Measure twice, cut once, swear quietly.|Why did my workshop stand up to the wind? Because I do not trust the wind. We have never got on.|I can move a building for you. The chickens never even wake up.|Rattan bends. Hardwood does not. Know which one you are.|You need a wage for the crew and wood for the walls. The nails are a gift. I am sentimental about nails.
+ I am building a guitar. At the moment it sounds like a cupboard.|Everybody asks for bigger. You ask if it will last. I like that.|I check every floor twice. Do not ask me about the sea.
* I cut our names into a beam in your house. No, I am not telling you which beam.|I used to build things and leave. This is the first place where I go back to look at them.
s The sap is up, so the wood is wet, so everything I make in spring sings a bit. Ignore it.|It is too hot for the roof, so today I am building under the table. It is a small job.|Good dry wood in autumn. I could cry. I will not. I have a reputation with the wood.|Snow is only a very quiet way of testing a roof.
4 Miles plays you the guitar. It does sound like a cupboard. The third song, though, sounds like a cupboard in a house where somebody is glad to see you.
8 There is a small model of the village on his bench. Every roof is on it, even the ones that you have not mended yet. "I always build the end first," says Miles. "Then I know what I am walking to."
wan|Granny Joy|You live on her land. She feeds you|0,3|banana_fritters,ginger_tea,country_loaf,rose_quartz|dish,spice,fruit|tool,drop|farm.container|7 f.yard,11 v.plaza,17 f.yard,19 home
> Good morning. You slept badly. I heard your cabin. It creaks like an old donkey.|No, we do not want to swap. We have lived in a steel box for nine years, and it has never once said a word at night.|You may have the whole farm to work on. We only ever managed two beds, and Finn ate one of them.|Eat! I made too much on purpose.|I do not have advice. I have soup.|People say that the wind took everything. It did not take the pan. So.
+ I put a plate out for you before I knew if you would stay. That is how you make people stay.|You talk in your sleep. Something about cabbages. You were very fair to them.|Finn asks where you are before he asks what is for dinner. I noticed. I said nothing. Now I have said it.
* I am not afraid of leaving, child. I am afraid of missing pudding.|You came to help a village. You are helping an old woman carry a pan. It is the same job.
s I do not pick the first flowers. Let the bees be the first at the table.|We sleep with the door open now. A steel box in summer is an oven, and I know what I taste like already.|Bring in some wood for the evenings. Finn will help. Finn will bring one leaf.|In winter we lay three plates. You never know who comes.
4 Granny Joy makes you stir a pot for an hour. "Good," she says. "Now you may ask me anything." You ask why she never left. She looks at the pot. "Who would stir?"
8 She puts a key in your hand. It is the key to the steel cabin. "We never lock it," she says. "It is not so that you can come in. It is so that you know."
aiman|Finn|Seven and three quarters|1,8|lychee_jelly,watermelon_ice,dinosaur_footprint,firefly|bug,forage,dish|veg,book|farm.container|7 f.yard,9 v.tree,13 b.sand,16 f.lane,19 home
> Are you going to win the election? Do I get to vote? I am very nearly eight.|I am going to dig to the other side. Bring snacks.|Your house talks at night. I can hear it from our box. I think that it says ow.|Mum works on a big ship. She calls on Sundays. I told her what you planted, and she said a word that I am not allowed to say, but a nice one.|Ada says that ghosts are not real. The ghost says that Ada is not real.|Do you want to see a frog? You have to say yes before I show you where it is.
+ I drew you fighting a crab. You are winning. The crab is crying.|When I grow up I want to be you, but taller.|I told everybody that you are my best friend. Is that all right?
* I saved you the last bite. That is a big deal.|I made a list of brave people. It is you, and Granny, and me on some days.
s I ate a flower. It was fine. I am only telling you because my tongue is purple.|You can walk in the creek! In it! In the actual creek!|I raked all the leaves into one pile and then I was the pile.|If you lick a snowman, he does not mind.
4 Finn shows you his treasure chest. Nine shells, a spoon, and the button that you lost last week. "I was going to give it back," he says. "But then it was already treasure."
8 Finn gives you a map that he drew himself. The cross is on your cabin. "That is where the good stuff is," he says.
bala|Captain Bala|Fisherman. Do not call him nice|1,19|king_crab_boil,salmon,brass_sextant,black_pearl|fish,dish|flower|beach.fishshop|6 b.pier,12 b.shed,18 b.pier,21 home
> What.|Do not stand there. You are frightening the fish. You are also frightening me.|Hold, and the ring opens. Let go, and it closes. Fish understand that. People have to be told twice.|I sell hooks. I do not sell conversation. This one was free.|There are other fish at night. Other people as well. I like the fish.|If it bites, it is a fish. If it argues, it is from the village.
+ You again. Hm. Sit on that side. That side is yours now. Do not make it strange.|I counted the days since I had somebody to talk to. Then I stopped, because I was talking to you.|My father fished here. That is all I am going to say about it. Good.
* I told somebody in the village good morning. It is your fault.|If anybody asks, I do not like you. If you ask, well. You have not asked.
s The bay is full of idiots in spring. Mostly fish.|Warm water, lazy fish, too many children. Do not splash near my line.|The big ones come in now, before the cold. I also get bigger in autumn. It is soup.|In winter I go out. Far out. Nobody follows me there. That is the good part about it.
4 Bala rows you out past the last buoy and stops. The water under the boat is glowing, slowly, like something breathing. He says nothing for an hour. When he brings you back he says, "You were not terrible."
8 There is a second name cut into the side of the boat, under his father's. It is yours, and he has spelled it wrong. "It is a boat," says Bala. "It cannot read."
budi|Benny|Buffalo first, breakfast second|2,18|buffalo_curd,clay_toy_buffalo,sweet_corn,buffalo_bell|animal,veg,grain|gem,bug|mountain.home6|6 m.barn,11 f.lane,16 v.plaza,20 home
> My buffalo is called Minister. She does nothing, and everybody listens to her.|I do not sell animals. I find them a family, and the family gives me money.|Pat them every day. A happy animal gives better milk. So does a sad one, but you can taste it.|When it rains they will not go out. You have to bring them their dinner. They will act as if this is normal.|Build a coop or a barn first. No animals in your bedroom. I am telling you because I tried it.|Minister does not like the mayor. She sat on his car. It was a small car after that.
+ I talk to Minister about you. She chewed slower. That is a yes.|I go up the hill to think. Then I come down again, and it was about buffalo.|You walk like somebody who has mucked out a barn. It is a compliment. It is the biggest one I have.
* When I am too old, Minister goes to you. I have put it in writing. She has stepped on it. That is her signature.|You complain about the weather correctly now. You are a farmer.
s The young ones are born now. I have not slept. Look at his ears, though. Look.|She is standing in the creek and she is not coming out until autumn.|A buffalo in golden leaves. If I could paint, I would still rather just look.|Extra hay. Extra blankets. One of them is for me.
4 Benny lets you ride Minister. She walks four steps, sits down in a puddle and refuses to move. Benny takes his hat off. "She has never sat for anybody before," he whispers.
8 It is Minister's birthday. Nobody knows how old she is, so there is one candle and she eats it. Benny says a few words. They are mostly her name.
ravi|Ravi|Cook. He used to count other people's money|1,24|truffle_noodles,vanilla_pod,cloudberry,mushroom_risotto|veg,spice,fish|trash,gem|village.cafe|8 v.cafe,15 v.plaza,17 v.cafe,23 home
> Taste this. Now taste it again, but believe in it.|I was an accountant for nine years. Then one day I ate a very good soup, stood up, and never went back. They are still holding my umbrella.|I sell recipes. I do not sell secrets. The secret is patience, and also butter.|My food is for tonight. Bonnie's is for the day that you remember. We do not fight about it. We do fight about the oven.|Eat before you go into the caves. Courage is mostly lunch.|There are two kinds of people. The ones who say that they are not hungry, and the ones who tell the truth.
+ I dream in recipes. Last night was a soup that I cannot spell.|I made too much. I always make too much when I see you on the road.|I still count things. Forty-one plates today. Six people said thank you with their eyes shut.
* I named a dish after you. It is a bit spicy and it refuses to sit down.|Come after closing. That is when the good food comes out, and the good stories, and me without the hat.
s Young onions, young peas, young everything. In spring I hardly cook. I only introduce them to each other.|Nobody wants soup in this heat. I made soup. It is cold. They are suspicious of it.|Mushrooms! Do not talk to me, I am thinking about mushrooms.|Winter is the season for things that take six hours and smell for nine.
4 Ravi ties a cloth over your eyes and gives you eleven spoons, one after another. You guess nine of them. The tenth was the cloth. "Nobody gets the tenth," he says kindly.
8 Under the counter there is a small notebook. It is not recipes. It is dates, and names, and one word each: smiled, laughed, asked for more. He turns to a page with your name on it. It is full.
melur|Jasmine|Sells flowers. She will not say how they smell|0,15|snowdrop,lavender,snow_lotus,tulip_essence,perfume_of_senja|flower,fruit|drop,material|village.home3|8 v.flowers,15 j.glade,19 v.bridge,21 home
> Red ones for courage, white ones for sorry. I sell a lot of white ones.|Put a beehive near your flowers. The honey remembers what grew next to it.|This one? It is very yellow. How does it smell? It is very, very yellow.|Orchids do well if you ignore them. I respect that.|Give flowers for no reason. That is the best reason, and I also make more money.|A flower is only a plant that wants to be looked at. There is nothing wrong with that.
+ I press one flower every day. My diary weighs four kilos.|People tell a florist everything. I know about three weddings that have not been told to the husbands.|You brought me that one with the roots still on. You did not know that it was the right way. That is why I liked it.
* The garden talks about you when you are out. I pass it on. I am terrible.|I do not need to know how you smell. I can tell when it is you.
s Do you see the trees? People keep saying "breathe in". I just nod.|In summer the flowers open at five in the morning and close at the sight of me at nine.|I sell branches now. People will pay for a branch if you tie something round it.|Snow lotus. It opens in the dark, in the cold, for nobody at all. That is my favourite one.
4 You ask her what a rose smells like. Jasmine changes the subject three times. Then she says, "I had a fever when I was twelve. I remember nine smells. I used to have more." She has the nine written on a card, in case.
8 "Do you want to know what you are like?" says Jasmine. "Not the smell. The other thing." She thinks about it for a long time. "You are like when somebody has just opened a window."
rimba|Old Moss|Lives in the forest. Two hundred years old, or seventy|2,13|moonfruit,truffle_noodles,petrified_wood|forage,gem,drop|trash,tool|jungle.hut|7 j.river,13 j.glade,18 j.hutfront,21 home
> The forest was talking about you. Kindly, mostly.|I am two hundred years old. Or seventy. Trees are bad at birthdays.|Go slowly here. The things worth picking up do not like to be run at.|Did you see something shine on the ground? Walk to it. Always walk to it.|There is an old house on the west side. I do not go there in autumn. It is not my business who bakes at night.|You talk a lot. No, you have not said anything yet. I meant your boots.
+ Trees remember who planted them. They forget who cut them. They are better than us.|I had an important job once, in a city, in a very straight chair. I am not going to tell you. Look, a beetle.|Sit there. That log likes you.
* You do not walk through the forest any more. It walks with you.|I told the oldest tree about the election. She said, wait eighty years and it does not matter. But she likes you.
s Every tree is wearing a dress. Do not stare. Well. Stare a little.|The creek shows its floor in summer. Go up it. Every week, a bit further up. Somebody left a door open.|Listen to that. That is not wind. That is ten thousand leaves saying goodnight.|Everything sleeps. I also sleep. This is me asleep. Go away.
4 Old Moss pours you tea. The steam goes up in the shape of a fish. "Good. It likes you," he says. "Last month it made a very rude shape for a man from the tax office."
8 He shows you a stump that is wider than your cabin. "I planted her mother," says Old Moss, and for once he is not joking. You both stand there for a while. It seems polite.
mei|Mei Lin|Makes tools that last longer than people|3,6|starmetal_bar,lucky_dumplings,ruby,bronze_bar|gem,material|flower|village.smith|8 v.forge,17 v.plaza,20 home
> Bring me bars and coins. I will bring the hammer.|A better tool does not only save your arms. It does something that the old one could not do. Otherwise, why would I bother?|Copper first, then iron, then gold. You cannot skip a step with metal. Or with people.|I give every hammer a name. This one is Auntie.|The forge is hot and the tea is cold. Every single day.|When the chimney fell in, I saved the anvil. That is not a brave story. It is an anvil.
+ I still have the first nail that I ever made. It is terrible. I love it.|My mother says that a forge is no place for a girl. She also brings me her pan to mend. Every week.|You notice how quiet it is when the hammering stops? I only like that when you are here.
* I made something for you. It is a hinge. It is a very good hinge.|I am good at making things strong. I am still learning the other thing.
s Everybody wants a new hoe on the same morning. There is one of me. There are two of my arms.|It is forty degrees outside and I came in here to cool down. Think about that.|Good weather for a fire. Finally, my job makes sense.|People come in to "look at the pans". It is winter. They are looking at the fire. They can stay.
4 Mei Lin lets you hit the anvil. You turn a good bar into something like a prawn. She laughs so hard that she has to sit down. Then she hangs it on the wall, above her certificates.
8 The forge is dark, and only the coals are awake. Mei Lin leans on your shoulder and does not say anything. It is the longest thing that she has ever said to you.
nurul|Nora|Museum. She likes people who are gone and still talking|3,17|cave_painting_slab,explorers_ration,moon_dial,writing_ink|artifact,gem,book|fish,drop|village.museum|9 v.museum,16 v.bridge,20 home
> One of everything, please. The shelves are ambitious.|Stones, bones, bugs, fish, shells. If it is new to us, I want it.|A treasure map is a very short book with a very good ending.|This spoon is nine hundred years old. Somebody lost it, and was told off for it, and that is why I cannot throw it away.|Be careful with that vase. It lived through nine hundred years and one tornado, and it is only Tuesday.|People think that I like old things. I like people. They just answer more slowly.
+ Everything in here was once an ordinary Wednesday for somebody.|I fell asleep on the drum again. It hums if you snore at it.|You have dust on your cheek. The expensive kind.
* If I could put one thing in a glass case, it would be this afternoon.|I wrote you into the village book. Under important discoveries.
s Rain is good. The old things come up out of the ground to see what the noise is.|Whatever you find on the bottom of the creek, please, please, do not clean it with a spoon.|The archive smells best in autumn. I know how that sounds.|Nobody comes in when it snows. I read to the exhibits. They are a very good audience.
4 Nora reads you a letter that is four hundred years old. It is a love letter, and it is terrible. He compares her to a goat, twice. Nora is crying anyway. "He tried so hard," she says.
8 There is an empty case in the last room, with a lamp on it. The little card says: The Year That Everybody Came Back. "It has no object yet," says Nora. "I am still in it."
anjali|Dr. Anjali|Came for one year. That was eleven years ago|2,5|ginger_tea,edelweiss,mushroom_cream_soup,wild_salve|spice,forage|artisan,drop|village.clinic|8 v.clinic,17 v.tree,20 home
> If you faint in the caves, somebody carries you to me. Usually it is somebody with a bad back. Think of their back.|Drink water. Not tonic. Water.|Be in bed before two, or your body will choose a place for you, and it has no taste.|Your blood pressure is excellent. Your boots are not.|Every old remedy works a little. That is the annoying part.|I have a jar of sweets for brave patients. Bala takes two.
+ I came for one year. I still have the return ticket. It is a very good bookmark.|I keep a list of the plants that Granny Joy has taught me. It is longer than my degree.|You look rested. I am writing that down as a miracle.
* Somebody once paid me with a pumpkin. I realised that I was not going back to the city.|You are the reason why the clinic has flowers in it, and one patient less.
s Everybody is sneezing. It is not a disease. It is a season.|Hat. Water. Shade. I am going to have it printed on you.|Mushrooms. Please, show me before you eat it, and not after.|Everybody slips once in winter. After that they walk like penguins, and I get to sleep.
4 Dr. Anjali is asleep on a pile of papers. You put a blanket on her and the kettle on the stove. When she wakes up she looks at the cup for a long time. "Nobody has done that in eleven years," she says.
8 There is a new sign on the clinic wall, written by hand. PERMANENT. "The post was temporary," says Dr. Anjali. "I was not."
dewi|Talia|Weaver. There is a joke in every hem|2,22|silk_cloth,indigo_dye,purple_yam_cake,spider_cord|flower,animal,artisan|bug,drop|village.dewi|8 v.weaving,17 v.lane,21 home
> Every hat in my shop does something. Fashion with a job.|Blue does not take to the cloth the first time that you dip it. Neither do people.|Your hat is crooked. No, leave it. It suits you.|The wind took three hundred metres of cloth. I still find it in the trees. Last week a goat was wearing some.|I ruined forty before I made a good one. I kept all forty.|Bring me silk and I will make you something that you are afraid to sit down in.
+ My grandmother hid a prayer in every hem. I hide jokes. Yours says: made for somebody with very long arms.|You come in even when you need nothing. I noticed.|I hold things closer than I used to. It is nothing. It is so that I can see them.
* I started a cloth on the day that you arrived. I keep finding reasons not to finish it.|Two threads and one knot. That is all it is. The rest is patience.
s I hung the new cloths outside, and the bees tried to visit them. It is the best review that I have ever had.|Thin cloth, wide sleeves, and nothing in black. You will thank me at noon.|I dye with leaves now. Look at my hands. I am a tree.|Do not say that you are not cold. I can hear your teeth. Take the shawl.
4 Talia shows you the forty that she ruined. Each one has a date and a small apology stitched on the inside. You ask for the worst one. She gives it to you, and she is blushing.
8 The cloth is finished. It is you, standing in a field, holding something. "I made your nose kinder," says Talia. "The rest I left as it is."
hana|Hana|Counts everything that flies|3,23|atlas_moth,honey,blue_morpho,orchid_mantis|bug,forage,flower|trash,drop|village.home4|8 j.river,13 g.deck,18 v.meadow,22 home
> Walk, do not run. Butterflies can feel panic.|There are twenty-six kinds of insect here, and I have been bitten by nineteen of them.|Moths and fireflies come out at night. So do I.|Net up, breathe out, swing. That is the whole trick.|Do not step there! That was a very rare nobody.|I write to a university every month. They write back, "please stop".
+ I named a beetle after you. It is a compliment. It is very shiny.|I like to talk to insects because they never interrupt. You do not either.|My notebook used to say, day four hundred and twelve, alone. It does not say that any more.
* A butterfly landed on you and stayed. It took me two years to earn that.|I have studied everything that flies away. I would like to study something that stays.
s Everything hatches at once. I need four more eyes. Some of them have offered.|Listen. That is one cricket. Listen. That is his argument with the other one.|The spiders make their best webs in autumn. Go round. Please go round.|They are all still here, you know. Under the bark. Asleep. The whole orchestra.
4 You and Hana lie in the mud for three hours to see one moth. It lands on Hana's nose. Neither of you breathes. "Worth it," she says, without moving her lips.
8 Hana shows you her field notebook. The last forty pages are not about insects.
suri|Ada|A very serious scientist. She is eight|3,12|blueberry_roti,moonstone,horseshoe_crab,glass_pane|gem,bug,book|drop,trash|village.home2|9 v.bank,13 b.pierfoot,17 v.tree,20 home
> I am doing an experiment. Please stand still for one hour.|Statistically, you are due to catch something good.|I am eight. Finn is seven. It is a big difference. It is an entire year.|Finn ate my control group.|The tide goes out twice a day. I have written a letter to complain.|I asked the mayor how the tornado started. He said, "wind". I have lost confidence in him.
+ I measured our friendship. It does not fit on the chart. I am making a bigger chart.|I am not afraid of the dark. I am afraid of not knowing what is in it.|You explained it nearly correctly. I am proud.
* When I win a prize I am going to thank you, gravity, and lunch.|I think that you may be magic. It has not been tested yet. Hold still.
s I have planted forty peas and I am shouting at half of them.|I drew a line on the bridge to see how fast the creek goes down. It has gone below my line. The line was not wrong. The creek is wrong.|Why do leaves go red? I know why. I wanted to see if you know why.|No two snowflakes are the same. I have checked nine.
4 Ada launches a rocket. It goes sideways, through Auntie Rosie's washing. "Useful," she says, writing it down and running at the same time.
8 Ada has named a star after you. She shows it to you through a tube of cardboard. It is a lamp post. You do not say so.
lani|Lani|Keeps sounds in jars|0,26|bone_flute,singing_bellflower,mango_sticky_rice,whale_song_stone|flower,dish,forage|material,fish|village.home3|9 v.bank,14 b.sand2,18 v.plaza,22 home
> The caves hum in B flat. I checked.|I write songs about snacks. The sad ones are about finished snacks.|Listen to the frogs before the rain. That is an orchestra with nobody in charge.|My ukulele has three strings and a lot of heart.|Hum while you water. The cabbages like it. The carrots pretend that they do not.|This jar? It is a door closing in 1974. It is a very good door.
+ A big band from the city sent me a letter. I put it under the table leg. The table is much better now.|I have one song that I never play. It has a hole in the middle, for somebody else.|You tap your foot when I play. Do not stop doing that.
* I finished the song. You fit in the hole.|I am keeping a jar for you. No, it is not empty. It is you, being quiet.
s On the day of the Rain Song, stand next to somebody. You will hear why.|At night the whole village has its windows open. I can hear eleven people pretending that they do not snore.|Autumn is in a minor key, and it is so happy about it.|Snow is not silent. Snow is the sound of everybody listening.
4 Lani takes you to the mouth of the cave and sings one note. The mountain sings back, a little lower. "Told you," she whispers. "It is shy. But it is never late."
8 Lani plays the song with the hole in it. She stops, and waits, and looks at you. You hum. It fits. Outside, somebody has stopped on the road to listen, and nobody ever finds out who.
rosnah|Bonnie|Cakes for the days that matter|0,22|vanilla_pod,butter,strawberry,pineapple_tarts|artisan,animal,fruit|drop|village.bakery|7 v.bakery,16 v.plaza,20 home
> That is not a cake, that is a small building. We had to ask Miles.|Ravi feeds you on a Tuesday. I am for birthdays, weddings, and the day after something terrible.|I bake one cake every day for nobody. Somebody always turns out to need it.|Lick the spoon. Quickly. The cat is watching.|A cake cannot fix anything. But have you ever seen anybody shout with a mouth full of cake?|Never trust a thin slice. It is hiding something.
+ I know everybody's birthday. I also know who says that they do not care, and then walks past my window four times.|The bread is not mine. I only do cakes. Somebody else's bread used to be the best thing in this village. That was before your time.|I burned one cake in my life. I do not talk about it.
* I put a candle on yours every day, in my head.|You eat like somebody who was hungry for a long time and did not tell anybody.
s Strawberries! Get out of my way, I love you, get out of my way.|I bake at four in the morning, before the oven and the sun start working together against me.|Pumpkin, and butter, and a good knife. That is the whole of autumn.|In winter a cake keeps for a week. In theory. I have never seen it happen.
4 Bonnie makes you hold up one layer while she builds four more on top of it. Your arms shake for an hour. You get the top piece, with the sugar bird on it.
8 It is not your birthday, and there is a cake with your name on it. "Somebody always needs it," says Bonnie. "I looked out of the window this morning, and today it was you."
kasim|Gus|Eleven cats. He never wanted one|3,28|smoked_fish,wool_cloth,grilled_fish,buffalo_cream|fish,animal|flower,dish|village.home5|8 v.guspath,12 v.lowbridge,18 v.guspath,20 home
> What.|I do not like people. I do not like you. Sit down, you are standing in the cat's sun.|Eleven cats. I never wanted one.|That one is called Trouble. That one is also called Trouble. It saves time.|I was a ticket man. Forty years. I can still see it on people, if they are staying or leaving.|Do not give them fish. Give me fish. I will decide.
+ If you die in those caves, I am not feeding your animals. I would. But I would complain.|She likes you. The cat. I have no opinion.|You came back. Hm. People mostly say that they will.
* I told it to go away every day for fourteen years. The first cat. It is a stupid way to say please stay.|There is a second chair now. It is for the cat. You can use it when she is out.
s Kittens. Four. Do not say anything. Do not smile.|I lost something in that creek, years ago. No. I threw it. There is a difference.|They all come in at night now. All eleven. I sleep on four centimetres of bed.|If you see one of them sitting on the ice, tell her that she is an idiot. Tell her nicely.
4 Gus is asleep in his chair with nine cats on him. He opens one eye. "Tell nobody," he says. He cannot move.
8 There is a cup on the table with your name on it, in very bad handwriting. "It was on sale," says Gus. There is only one cup shop, and it does not have sales.
lampu|Wick|Lights the lamps. Afraid of the dark|3,14|storm_lantern,firefly,honey,lanternfish|gem,dish|drop|village.home1|10 v.hill,17 v.plaza,19 v.bridge,21 v.lane,23 home
> I light thirteen lamps every night. I run between the last six.|I am not afraid of the dark. I am afraid of what is standing in it, being polite.|You can walk home without a lantern. I have seen you do it. I have written it down as brave, or foolish.|A lamp is not for seeing. It is so that somebody far away knows that there is somebody here.|I took the night job so that nobody else would have to.|If you hear whistling, it is me. If the whistling stops, please come and look.
+ I count them. Thirteen. If I count fourteen, I go home.|You have a good lantern voice. Warm. You can hear it round corners.|My grandfather was the village head. People think that I am brave too. I have never corrected them.
* I walked past the last six tonight. Walked! I looked back, and all of them were just lamps.|If I could light only one, it would be the one by your gate.
s In spring the moths come to my lamps. I say good evening. It would be rude not to.|In summer it gets dark so late that I am nearly bored. It is wonderful.|Autumn is my worst one. The dark comes early, and it brings leaves with it, and they walk.|Snow helps. The whole ground is a small lamp.
4 Wick asks you to hold the ladder. At the last lamp the match goes out. You both stand there in the dark, and nothing happens. Nothing at all. "Oh," says Wick. "It is only night."
8 Wick brings you to the hill, and he has no lantern. You lie in the grass until the sky fills up. "Somebody lights those too," he says. He does not reach for a match once.
tukang|Old Cog|Invents things that nearly work|2,20|gear,engine,clockwork_buffalo,kampung_coffee|material,artisan|flower|village.home2|8 v.bank2,15 v.hallsteps,20 home
> It is a kettle that stirs itself. Stand back. Further.|I have burned down four sheds. The fifth one is stone. I learn!|A machine is a question with screws in it.|My eyebrows are drawn on. I do not discuss it.|I said that one of my machines made the tornado. Nobody believes me. It is a little insulting.|Ada checks my sums. She is eight. She has a red pencil and no mercy.
+ You made a gear out of a rock? With your own hands? Marry my shed.|The clock on the hall is late. I know that it is late. We do not need to talk about why I have not climbed up there.|I only ever made one thing that worked properly. It was a music box. I did not improve it. That was the secret.
* I put a second seat on the walking chair. It is not for luggage.|One day something is going to work the first time, and I will not know what to do with my face.
s I have invented an umbrella that opens by itself. It opens in bed.|I built a fan. We have found most of the hats.|It is a machine that rakes leaves. It has started to rake cats. Do not tell Gus.|I made a chair that keeps you warm. It is on fire. But it is warm.
4 Old Cog's walking chair walks. It walks through the fence, and the pond, and the notice board. He sits in it the whole way, saluting.
8 He gives you a small box to repair. There is nothing wrong with it. It only wants winding. You both sit very still until the last note. "There," says Old Cog. "Now two people know the tune."
laut|Elder Marlin|Reads the tide|0,20|whale_song_stone,seaweed_soup,oyster_omelette,canoe_prow|fish,forage|trash|mangrove.home7|7 g.pole,12 g.marlin,17 g.deck,20 home
> Morning, the water goes out, and you can walk. Noon, it comes back, and you can row. It is not complicated. It is only always true.|If the water comes while you are out there, do not run. The boat will come to you. It always does. I trained it.|Never turn your back on the sea. She finds it rude.|Water wood does not rot. It is the only wood that is happier when it is wet. I am also like that.|If you cut one, plant one. I count them. I have a lot of time.|The land people say that I live in the mud. I live in the middle of dinner.
+ I can hold my breath for four minutes. My stories are longer.|There are a hundred thousand fireflies here at night, and they all blink together. Nobody taught them. Bring somebody that you like.|Put your ear on this stone. Whales. Gossiping. It is mostly about boats.
* I showed you where the oysters are. I have not shown my own nephew where the oysters are.|The water is higher every year. I am not afraid of it. But I wanted one person to know that I know.
s The small fish hide between the roots in spring. Walk like a heron. Slowly, and a bit offended.|The creek is thirsty, and so the mud is wide. It is a good time for clams, and a bad time for clean trousers.|The tide brings me red leaves from your forest. I keep the best ones. I send nothing back. I feel bad about it.|The mangrove does not freeze. It just stops talking so much.
4 Elder Marlin lets you hold a stone that hums when you put it to your ear. "It is not the sea," he says. "That is what people say about shells. This one really is somebody."
8 He shows you the pole, and all the small cuts in it, one for each year. Then he gives you the knife. "My hands shake," says Elder Marlin. They do not shake at all.
tuah|Old Arthur|Sweeps the old steps. The wind undoes it|3,27|steamed_rice,jade,tofu,dried_tea|dish,spice,veg|weapon|mountain.home6|6 m.steps,12 m.ridge,17 m.steps,20 home
> I sweep the steps. The wind undoes it. I sweep the steps. It is a good arrangement.|Swords? I would not know. I am good with a broom.|The leaves are never finished. Isn't that nice?|Nobody knows what was at the top of these steps. I like that. It means that they were for walking.|In the caves, do not swing at everything. Wait. It comes to you, and then it is its own fault.|You are holding that blade like a fish. No, it is fine. Fish are also dangerous.
+ I was quite well known once. It was very loud.|A strong man wins. A wise man is somewhere else, having soup.|Benny and I share a house. He talks to a buffalo and I talk to a broom. We never argue.
* I heard that you went down to the bottom of the caves and came back. Good. The second half is the hard half.|I made a second broom. No reason. It is about your size.
s Blossoms on the steps. This week I am not sweeping.|Too hot to sweep. I am standing here with the broom so that the leaves know.|Now it is my turn. Everything comes down, all of it. I have been waiting for this the whole year.|Snow. I sweep it to the left. Tomorrow I sweep it to the right.
4 A pine cone falls straight at your head. The broom is simply there, and there are two halves on the ground. "Ah," says Old Arthur mildly. "Kindling."
8 There are two brooms on the steps now. You sweep, and you do not talk. After an hour he stops and points at a corner that you missed. You have never been so proud of a corner.
teo|Teo|Has a cart. The cart has a goose|2,9|diamond,trade_bead_string,cocoa_powder,sailors_map|gem,artifact,artisan|trash,forage|village.home4|8 v.cart
> Everything is for sale except the cart. Make me an offer on the cart.|I never have the same things twice. Buy it now or dream about it later.|I walked here from very far away. Do not ask how. Ask the goose.|Strange seeds, strange charms, one goose. The goose is not for sale. She has made that clear.|I never haggle. I pause, and I look sad.|Somebody asked me for a refund once. The goose dealt with it.
+ I have a price for friends. It is the same price, but I smile.|I have been to eleven places. This one has the best soup and the worst wind.|I keep a small room for this village in my head. It has a window.
* One day I will stop walking. I will need a neighbour.|You have never tried to cheat me. It has been very confusing.
s Blossom everywhere. It sticks to the goose. She looks like a wedding. Do not say so.|In summer I sell shade. It is an umbrella. But I call it shade, and I can ask for more.|People buy odd things in autumn. Somebody asked me for a loaf of bread that is not burnt. I said, who burns bread?|The cart has skis now. The goose steers. I scream.
4 Teo unrolls a cloth. There are eleven keys in it, from eleven places. "Houses that I nearly bought," he says. He turns one over slowly, and then he rolls them up again. There is room for one more.
8 Teo gives you the goose. "She chose you," he says. The goose bites you. The goose goes back to the cart. "She has changed her mind," says Teo. "But for a minute there, you were somebody."
kai|Kai|A surfer in a place without waves|1,16|sushi_boat,conch_shell,coconut_water,flying_fish|fruit,forage,fish|book,material|village.home4|8 b.sand2,14 b.pierfoot,19 v.plaza,22 home
> There are no waves here. None. I moved here in the wrong month, and then I made friends.|You farm the land. I farm the foam. There is not much foam.|I taught a crab to high five. He taught me patience.|Bottles wash in at night. Read them. People are poets when they are far away.|Shoes? On sand?|Sunset from the pier. Tonight. No excuses.
+ I failed every test that they ever gave me, except swimming.|I stand on the board anyway. Elder Marlin calls it "very calm surfing".|You know the quiet bit just before a wave? I am still in that. It has been three years.
* I used to follow the waves from one coast to the next. It is funny. I stopped, and I did not even notice.|If a big one came tomorrow, I would want you to see it. That is new. I used to want to be on it.
s The water is cold, so I scream when I go in. That is not fear. That is breathing.|On Splash Day, do not trust anybody. Do not trust Granny Joy. She has done this before.|Good wind, and no waves. I flew a towel.|I went in. In winter. Ask me how it was. I still cannot feel you asking.
4 Kai teaches you to stand on a board. You stand for two seconds, on perfectly flat water, and fall off. Kai cheers as if you had crossed an ocean.
8 Kai has painted something on the bottom of the board, where nobody ever sees it. It is the village, with every roof on. "So that they know where I am from," he says, "if it ever turns over."
barnaby|Mayor Barnaby|The mayor. He will tell you so|2,2|caviar_gift_box,gold_pendant,chocolate_cake,silver_ring|artisan,gem|trash,bug|village.hall|10 v.hallsteps,14 v.plaza,18 v.hallsteps,20 home
> Ah! The young one with the shovel. Charming. Charming! Do not touch the car.|I was the first to leave when the wind came. Somebody had to go and look for help. I looked for three days. In a hotel.|I signed eleven papers this morning. I have no idea what they were. That is called trust.|When people are unhappy, I give a speech. Then they stop telling me. It works every time.|My poster is on the board. It is a very good likeness. It is from nineteen ninety-six.|You carry things. Yourself! With your hands! Is that a strategy? Who told you that?
+ They used to wave at me. Now they wave at you, and I wave back, just in case.|Between us. How do you remember all their names? I call them all "friend". They have noticed.|I went to look at the creek yesterday. By myself. On foot. It is quite nice down there. Why did nobody tell me?
* If I lose, I would like to lose to somebody with dirty shoes. I had dirty shoes once. There is a photograph.|I read a paper before I signed it. The whole thing. It took all morning. It was awful. I think that I will do it again.
s My allergies and I welcome you to spring. Please move the flowers further away.|It is far too hot to govern. I am governing from the creek, up to the ankles.|I have ordered the leaves to be removed. They have ignored me. It is a pattern.|Somebody has built a snowman that looks like me. It is quite flattering. It is twice as big. I built it.
4 You find Mayor Barnaby at the back of the hall, eating a sandwich in the dark. "I like to eat before the dinners," he says. "At the dinners, everybody wants something." He looks at the sandwich. He gives you half.
8 He shows you the photograph. There are twelve people around a table, all of them muddy to the knees, all of them laughing. It takes you a moment to find him. "That one," says Mayor Barnaby. "With the shovel."
otto|Otto|Sleeps where he likes. Nobody asks|1,11|country_loaf,coconut_bun,burnt_loaf,cheese_toast|dish,forage|gem|village.otto|7 v.bakeryside,11 v.lowbridge,16 v.tree,21 v.ottobench
> Morning. Or evening. I am not fussy.|I was a baker, they tell me. My hands think so. They wake up at three.|I am fine here. I have a tree. How many people have a tree?|You always stop. Most people get very interested in their shoes.|There is a smell, some nights in autumn. Somebody is burning a loaf. I always think, turn it, turn it now.|I do not remember very well. It is all right. I remember you. You had a shovel.
+ I was looking for somebody. I looked for such a long time that I forgot what I would say.|Bonnie leaves a cake by the wall. She says that it is for nobody. I am quite good at being nobody.|I dreamed about a door with flour on the handle.
* It is on the tip of my tongue. All of it. I think that it tastes like bread.|If I ever remember the rest, you will be the first to know. Well. The second.
s It is warm enough to sleep outside again. I say again. I mean, still.|The creek goes so low that you can hear stones talk. I sleep under the lower bridge. It is the best room in the house.|I do not like autumn. I could not tell you why. I walk to the edge of the forest, and then I stand there, and then I walk back.|The doctor lets me sleep in the waiting room when it snows. I said that I was only waiting.
4 Otto takes a piece of your bread, and looks at it, and knocks on the bottom of it with one finger. "Four minutes more," he says. Then he looks at his finger, as if it belongs to somebody else.
8 It is three in the morning, and Otto is sitting up straight on his bench. His hands are moving on his knees: fold, turn, fold, turn. He is asleep. You stay until it is finished.
nell|Nell|Bakes at night. She has had practice|3,3|nells_loaf,butter,wheat_flour,sunflower|grain,artisan,animal|drop|jungle.oldhouse|6 j.oldhouse,14 v.bakeryside,18 j.oldhouse,21 home
> You are the one who kept leaving things on my step. You have no idea how loud a carrot is, when it is the first thing in years.|I was never angry. I was in the middle of baking.|Bread for every day. Bonnie does the cakes. We have an agreement, and it is written in sugar.|He turns the loaves now. He turns them exactly on time. I have stopped looking at the clock.|Sorry about that night with the running. You were very fast.|The door is open. It always was. People saw the house and did not try the handle.
+ I burned the same loaf every autumn. It was the one that was in the oven when he went to look for me.|It is a strange thing to be missed by somebody who does not know that he is missing you.|The donkey still comes in through the wall sometimes. Old habit.
* When you are in between, you cannot taste anything. The first thing that I tasted was your dreadful bread. It was wonderful.|We are putting your name on the oven. On the inside, where it is warm.
s Flour in the air, blossom in the air. I sweep up half of each.|We bake at night in summer. I feel quite at home.|This was my season. I used to have it all to myself. I like it better with the lamps on.|Put your hands on the oven door. That is all that winter is for.
4 Nell shows you the wall of the bakery. There is a mark for every person who ever came in for bread. There are a great many. The last one is new, and it is you, and it is a small drawing of a carrot.
8 Two people are asleep on the bakery stairs, leaning on each other, covered in flour. There are nine loaves on the table. One of them is a little burnt. Nobody has thrown it away.
`;
// ---- the small things that people ask. No heavy bags to carry: you go, you look, you wait, you choose. Same marks as in 07f-happenings.js
const ASKS2 = `
# fav_harun|The Dance|harun|open fav
o "Fifty-one years ago I was going to ask Joy to dance," says Elder Henry. "In the square, under the tree. I went to get my good shoes. When I came back she was dancing with a broom." He looks at his feet. "I would like to try again. But first I need to practise with somebody who will not laugh."
> Practise with Elder Henry under the old tree in the evening | look village.greattree dusk | One, two, turn. He is very good. He is so good that you nearly forget not to laugh, and then you laugh, and then so does he. "Now go and ask her for me. I will be here. Holding on to this tree."
> Ask Granny Joy | talk wan | "Henry?" says Granny Joy. "With the shoes? Fifty-one years I have waited for that man to find his shoes." She is already untying her apron.
> Come to the square in the evening | be village 1080-1320 | Under the old tree an old man is dancing with an old woman, very slowly, and somebody has opened every window so that the lamps shine on them. She is leading.
$ harun+200 wan+120 g200
% wan | He still counts out loud when he dances. One, two. I pretend that I do not hear it.
# fav_siti|Next Year|siti|open fav
o Auntie Rosie puts two spoons in front of you. "My mother never said that my jam was good. Thirty-one years. She only said, next year. So. One of these is hers, the last jar that she ever made. One is mine. Close your eyes."
? Which one is better?
- The first one | She does not say anything. She goes into the back room for a moment, and you hear her blow her nose. "That was mine," she says. | siti+100
- The second one | "That was hers," says Auntie Rosie. She nods, slowly. "It is. It is better. I am so glad. I thought that I was only remembering it that way." | siti+100
> Give Auntie Rosie a day or two | wait 2 | A note comes from Auntie Rosie: "I found something. Come to the shop."
> Look behind the counter at the seed shop | look village.store | Her mother's recipe book. Two pages are stuck together with thirty-one years of syrup. Between them, in pencil, next to Rosie's jam, is one word: Good.
$ siti+150 g200 i:strawberry_jam*2
% siti | I put the page in a frame. I dust it twice a day. It is not dusty.
# fav_jaya|Eleven Seconds|jaya|open fav
o "I need a witness," says Miles. "I am scared of the sea. I fell in when I was six. Today I am going to put one foot in it. If I scream, that was a seagull."
> Meet Miles at the end of the pier before nine in the morning | look beach.pier dawn | One boot off. One sock off. One foot in. He counts. At eleven he gets out, and he is grey. "Write it down," he says. "Eleven. Sign it."
> Give Miles time to be proud of himself | wait 2 | A plank has been pushed under your door. On it is written: BOTH FEET. TOMORROW. BRING A TOWEL.
> Meet Miles on the pier again in the morning | look beach.pier dawn | A child's doll rolls off the edge, and Miles is in the water before he has thought about it. He stands there up to his chest with the doll over his head. "Oh," he says. "It is only wet."
$ jaya+200 g250 i:hardwood*10
% jaya | Forty-four seconds this morning. And I whistled.
# fav_wan|The Kettle|wan|open fav
o "I have not spoken to my sister since nineteen sixty-one," says Granny Joy. "It was about a kettle. I would like to write to her now. I have written: Dear Pearl. Then I got angry about the kettle again. You write it."
? How should it go on?
- "The kettle was yours. I am sorry." | "That is not true," says Granny Joy. "But it is a good sentence. Send it."
- "Come and shout at me in person." | Granny Joy laughs until she has to hold on to the table. "Yes. She will not be able to resist that."
> Wait for an answer | wait 3 | The donkey has brought a very small envelope to the steel cabin. It has one word in it. "When?"
> Come home to the farm around midday | be farm 660-900 | A very old and very small woman is sitting in Granny Joy's best chair with a kettle in her lap. They are both shouting. It is the happiest noise that you have ever heard. Finn is selling tickets.
$ wan+200 aiman+60 g150 i:banana_fritters*3
% wan | Pearl comes every month now. We have found eleven new things to fight about.
# fav_aiman|The Password|aiman|open fav
o "You can be in my club," says Finn. "There are three tests. The first one is the password. It is mango. Now I have told you, so I have to change it. That was the test. You passed."
> The second test: be brave and touch an animal | do pet:* 1 | "You touched it with your actual hand," says Finn, who has been watching from behind a barrel.
> The third test: find something under the ground | do dig:* 1 | Finn looks into the hole for a long time. "There is more hole down there," he says. You have passed all the tests.
> See the club house, under the old tree in the village | look village.greattree | There is a sign. It used to say ONE PERSON. That has been crossed out, and now it says TWO PEOPLE. Below, smaller: GRANNY ON SUNDAYS.
$ aiman+220 g60 i:watermelon_ice*2
% aiman | The new password is a secret. It is papaya. NO. Wait.
# fav_budi|Minister Goes for a Walk|budi|open fav
o "She used to win every race," says Benny. "She is old now. She still wants to go up to the ridge and see the sun come up, but she is slow, and I walk too fast because I am worried. Would you walk with her?"
> Walk with Minister on Highridge before nine in the morning | be mountain 300-540 | You walk so slowly that the fog overtakes you. She stops to look at a snail. You stop to look at a snail. It turns out that you have never really seen a snail.
? Nearly at the top, a young buffalo comes running past. Minister looks at you.
- Run with her | She runs. It is four steps, and it is magnificent. Then she stands there and lets the young one admire her. | xp:farming+80
- Let the young one win | The young one gets to the top first, and looks round, and comes back down to walk with you. | budi+60
> Tell Benny how it went | talk budi | "She is late," says Benny, who has been standing in the same place for two hours. Minister puts her head against his chest and pushes. "All right," he says. "All right. Late is fine."
$ budi+150 g250 i:buffalo_milk*3
% budi | Minister walks in front now. I have learned the names of nine snails.
# fav_ravi|The Last Table|ravi|open fav
o "I have cooked in that kitchen for six years," says Ravi, "and I have eaten every meal of my life standing up next to the bin. Do you know what I have never done? I have never sat at my own table." He wipes it, though it is clean. "Come after closing. Somebody has to bring the food."
> Come to Ravi's Kitchen after dark | look village.cafe night | You carry the plate out to him, and you do it wrong, from the left. He sits down. He does not know what to do with his hands.
? He is looking at the plate as if it belonged to somebody else.
- "Is everything all right with your meal, sir?" | He laughs so loudly that a window opens across the street. Then he eats, slowly, all of it. "My compliments," he says. "To whoever that was."
- Say nothing and sit down too | You eat from the same plate without talking. When it is empty he looks up. "So that is what it is for," says Ravi.
$ ravi+200 g200 i:mushroom_risotto*2 en60
% ravi | I sit down now. Every night, table six. The service is terrible.
# fav_melur|The Tenth Bottle|melur|open fav
o Jasmine shows you nine small bottles. "These are the smells that I remember. I had a fever when I was twelve, and after that, nothing. I would like to try again. In good places. Would you go with me? I am tired of being disappointed by myself."
> Walk with Jasmine to the pines on Highridge | look mountain.ridge | She breathes in. She waits. She shakes her head, and smiles, to be kind to you.
> Walk with her to the end of the pier | look beach.pier | "Salt?" you ask. "I know that it is salt," says Jasmine. "I can read."
> Stand with her behind Bonnie's bakery, early | look village.bakery dawn | Something has gone wrong in there. There is a shout. Jasmine grabs your arm. "Smoke," she says. "And oranges. Smoke, and ORANGES." It lasts four seconds. She writes your name on the tenth bottle.
$ melur+220 rosnah+40 g200 i:tulip_essence*1
% melur | Four seconds. I have been back to that bakery every morning. Bonnie thinks that I love cake.
# fav_rimba|Two Hundred or Seventy|rimba|open fav
o "People keep asking how old I am," says Old Moss. "It would be polite to know. There is a stump in the north-east. It was planted on the day that I was born. Go and count the rings. I tried. I fell asleep at forty."
> Count the rings of the wide stump in the forest | look jungle.stump | You count for an hour. A squirrel sits down next to you and seems to be counting as well.
? Old Moss is waiting. How old is he?
- "Seventy-one" | "Seventy-one!" He is delighted. "I have been so tired, and I am only seventy-one!" He does a small jump. | rimba+60
- "Two hundred and four" | "I knew it," says Old Moss, and sits up very straight. "Now I can say whatever I like." He already did. | rimba+60
- "I lost count" | He puts his hand on your shoulder. "Good," he says. "So did I. It was the best part."  | rimba+100
$ rimba+120 g200 i:hardwood*8 xp:foraging+80
% rimba | The squirrel says that you were off by three. I told it to mind its own business.
# fav_mei|A Pan Every Week|mei|open fav
o "My mother thinks that this is no job for me," says Mei Lin. "But every single week she comes with the same pan, bent in the same place. What is she doing to it? Nobody cooks that badly. Would you find out? She walks past the forge at night."
> Watch the road by the forge after dark | look village.smith night | An old woman comes along with a pan. She looks left. She looks right. She takes a stone out of her bag, hits the pan twice, very hard, and puts the stone back.
? She has seen you.
- Ask her why | "How else am I supposed to visit?" she says. "I told her that it was no job. I cannot just walk in and say that it is beautiful."
- Hold the pan for her | She thinks about it, and then she hits it. It goes better with two. "She is very good, you know," she says to the pan.
> Talk to Mei Lin | talk mei | Mei Lin listens to all of it. Then she puts a second chair next to the fire. The next week her mother comes with nothing broken at all, and sits down, and watches.
$ mei+220 g300 i:iron_bar*3
% mei | She said that my hammer is too light. She is right. It is so annoying.
# fav_nurul|A Terrible Letter|nurul|open fav
o "You remember the love letter," says Nora. "The one with the goat. He says that he is going to put it under the old steps on Highridge, and wait. It has been four hundred years. I want to know if she ever answered. Do not tell anybody that this is why I became a scientist."
> Look under the old steps on Highridge | look mountain.steps | There is a flat stone that is not like the others. Under it is a small clay box, and in the box a strip of bark, folded very small.
> Take it to Nora | talk nurul | She reads it once, quickly, and then once slowly, out loud: "Your spelling is terrible. I am not a goat. Yes." Nora has to sit down on the drum. It hums.
$ nurul+220 g350 xp:mining+60
% nurul | It is in the first room now, right by the door. People come out of there holding hands. It is very bad for the carpet.
# fav_anjali|One Night Off|anjali|open fav
o "I have not slept a whole night since the wind," says Dr. Anjali. "I am not complaining. I put salt in my tea this morning and I thought it was nice. That is when I got worried. Could you sit in the clinic for one evening? If somebody comes, just be calm. Being calm is most of it."
> Sit in the clinic in the evening | look village.clinic night | It is quiet. Then the door opens. It is Finn, holding one finger out in front of him as if it might explode. It is a splinter.
? What do you do?
- Take it out while telling him about the crab | He is so busy asking about the crab that he does not notice. "Is it still in there?" It is not. He is almost disappointed. | aiman+40
- Let him take it out himself | It takes him nine minutes and a great deal of breathing. When he goes out of the door he is a head taller. | aiman+40
$ anjali+220 g200 i:wild_salve*2
% anjali | I slept for eleven hours. When I woke up I did not know who the prime minister was, and I did not mind.
# fav_dewi|With the Lamp Off|dewi|open fav
o Talia turns the needle in her fingers. "I am going to tell you something, and you are not going to make a face. My eyes are getting worse. Not soon. Slowly. I have a few years, and I want to put the right things in there. Go and look at something for me. Look at it properly."
> Look at the sea from the pier between six and nine in the evening | look beach.pier dusk | You stand there until it is over. You did not know that there were so many colours before the dark one.
? How will you tell her?
- "Like a fire that is being kind" | She shuts her eyes, and her hands start to move. "Yes," says Talia. "I have a thread for that."
- "Like the inside of a peach" | "The part next to the stone?" she asks. "The red part?" You nod. Then you remember, and you say it out loud. "Yes."
> Give Talia time to weave | wait 3 | A lamp is on at the weaving house, and then it goes off, and the loom does not stop.
> Visit Talia | talk dewi | She puts a cloth in your hands and blows out the lamp. "Now look," she says. Under your fingers there is water, and a pier, and something small and warm going down. "I can do it in the dark," says Talia. "I wanted to be sure before I needed to."
$ dewi+230 g300 i:dyed_cloth*1
% dewi | I do the hems with my eyes shut now. The jokes have got better.
# fav_hana|The One That Glows|hana|open fav
o "There is something in the mangrove," whispers Hana. "At night. It glows, and it is a colour that I do not have a word for. I saw it once for two seconds. I need another person there, so that I know that I am not simply very tired."
> Lie very still in the mangrove after dark | be mangrove 1200-1439 | One hour. Two. Something walks over your hand. Then, between the roots, there it is, for as long as a breath. "Did you," says Hana. "I did," you say.
? It is a new kind. Nobody in the world knows about it. Hana looks at her notebook.
- Write to the university | They write back: "Please stop." The week after that they write again: "Please do not stop. Please send a drawing. Please."
- Leave it alone | Hana closes the notebook. "Good," she says after a while. "Some things should have one place where nobody counts them."
$ hana+220 g250 i:firefly*2 xp:foraging+60
% hana | I went back. It was there. It has a small one with it now. I did not write that down.
# fav_suri|Uncle|suri|open fav
o "This is confidential," says Ada. "My best friend is a dolphin. He has a scar like a smile, and he is called Uncle. He comes every evening. He has not come for eleven days. I have made a chart. I do not like the chart."
> Wait with Ada at the end of the pier after dark | look beach.pier night | Nothing. Ada writes a zero in her notebook, very neatly. You put your jacket round her. She writes that down as well.
> Give it one more day | wait 1 | There is a note on your door in very straight handwriting. "Tonight. Statistically."
> Go back to the pier at night | look beach.pier night | A splash. A scar like a smile. And next to it, very close, a very small one that has no idea how to swim straight. Ada stands up. "I WAS WRONG," she shouts across the whole bay. "UNCLE IS AN AUNTIE!"
$ suri+230 g150 i:moonstone*1
% suri | The small one is called Data. It bit me. I have never been so happy.
# fav_lani|Three Sounds|lani|open fav
o "I need three sounds for the big jar," says Lani, "and I cannot get them alone, because I breathe too loudly when I am excited. You hold the lid. All right? Do not sneeze."
> Hold the jar at the mouth of the caves | look mountain.caves | The mountain is humming in its sleep. You close the lid on it. One.
> Hold the jar on the farm before nine in the morning | be farm 300-540 | A door, a yawn, a pan, a small voice asking if there is more. You close the lid. Two.
> Hold the jar in the village while it rains | be village 360-1380 wet | Rain on eleven roofs. No two of them are the same. You know them all, because you put half of them up. You close the lid. Three.
$ lani+230 g250 i:mango_sticky_rice*2
% lani | I open the big jar when I cannot sleep. It is the three of us and a mountain.
# fav_rosnah|The Cake for Nobody|rosnah|open fav
o "One cake every day, for nobody," says Bonnie, "and somebody always needs it. I have never got it wrong. But today I looked out of the window for an hour, and I do not know. You know people now. Who is it?"
? Who needs a cake today?
- Gus | "Gus!" says Bonnie. "He will throw it at you." He does not. He looks at it for a long time, and then he shuts the door very quietly. In the morning the plate is on your step, washed. There is a cat hair on it. | kasim+60
- Mayor Barnaby | "For HIM?" says Bonnie. You find him on the steps of the hall. He looks behind himself to see who it is for. Then his whole face goes strange. "It is not even my birthday," he says. | barnaby+60
- Otto | He holds the plate with both hands. "Too much sugar," says Otto. "And the oven was in a hurry." He eats every crumb. Bonnie hears about it and does not speak for an hour. Then she says, "He is right." | otto+60
- You | Bonnie looks at you. "Oh," she says. "Oh, sit down." It is lemon. You did not know that you were so tired.  | en120
$ rosnah+200 g200 i:chocolate_cake*1
% rosnah | I look for you in the window first now, and then for the others.
# fav_lampu|The Last Six|lampu|open fav
o "I have a professional problem," says Wick. "Thirteen lamps. Seven are fine. And then it gets dark behind me, and I run. A lamplighter should not run. It looks bad. Would you walk behind me? Only tonight. You do not have to do anything. You only have to be a person."
> Walk with Wick to the bridge after dark | look village.bridge night | Eight. Nine. He talks the whole time, about string. Ten. He stops talking. You can hear the water.
? At the eleventh lamp the match goes out.
- Give him another match | His hands shake, and yours do not, and after a moment his do not either. Eleven. Twelve. Thirteen.
- Wait | Nobody lights anything. The dark stands there. It is quite large, and it does not do anything at all. "Oh," says Wick after a while. "Is that all that it does?"
$ lampu+230 g200 i:firefly*2
% lampu | I walked it alone last night. I said good evening to the dark. It did not answer. That was a relief.
# fav_tukang|The Late Clock|tukang|open fav
o "The hall clock is nine years late," says Old Cog. "People think that it is waiting for a part. It is not waiting for a part. The part is in my pocket. It is up there. And I am afraid of up." He puts a very small wheel into your hand.
> Look up at the clock on the village hall | look village.hall | You climb. It is higher than it looks. The wheel goes in with a click, and nothing happens, and then something the size of a cart takes a breath next to your ear.
> Be in the village at six in the evening | be village 1078-1110 | Six. Everybody comes out of their doors. Nobody says anything. Old Cog takes off his goggles, and his drawn-on eyebrows have run. "It is late," he says. "But it is right."
$ tukang+230 harun+60 g300 i:gear*3
% tukang | I have been up there. One step. The first one. It is a very good step.
# fav_laut|The Highest Cut|laut|open fav
o "Come to the pole tonight," says Elder Marlin, quite low, though there is nobody there except a crab. "I measure the water when it is dark, so that nobody sees me do it. I would like somebody to see me do it."
> Meet Elder Marlin at the tide pole after dark | look mangrove.tidepole night | He puts his thumb on the wood. "My father," he says, and moves it up. "Me, a young man." Up. "Last year." Then he looks at where the water is.
? He is waiting for you to say something.
- "You should tell the others" | "And then?" he says. "Then they will be afraid, and the water will be the same." He thinks. "But they will be afraid together. That is better. Yes."
- "We will build it higher" | "We," says Elder Marlin. He says it again, to hear how it sounds over the water. "My house has very old legs. But it has always liked a new idea."
> Come back in two days | wait 2 | The whole village is standing in the mud. Miles has brought beams. Nobody asked them to. Elder Marlin only told Gus, and Gus told nobody, which means everybody.
> See the house on its new legs | look mangrove.home7 | It is as high as a tall man now, and a little crooked. Elder Marlin gives you the knife. The first new cut in the pole is yours.
$ laut+230 g250 i:water_wood*8
% laut | The water came up to the old floor last night. I was above it, drinking tea.
# fav_tuah|Three Mornings|tuah|open fav
o "You want to learn to fight," says Old Arthur. You had not said so. "Good. There is a broom. Come to the steps early. There is no rush. The leaves are always there."
> Sweep the old steps with Old Arthur before nine in the morning | look mountain.steps dawn | You sweep. The wind undoes it. He says nothing. Your arms hurt in a place where you did not know that you had arms.
> Come back another morning | wait 1 | You wake up early by yourself. It is a little annoying.
> Sweep the steps again | look mountain.steps dawn | You start at the bottom, and he starts at the top. In the middle a leaf falls between you. You both let it.
? "So," says Old Arthur. "What have you learned?"
- "Not to hurry" | "Hm," says Old Arthur, and hits you on the foot with the broom, quite fast. "And also to look," he says. | xp:combat+200
- "Nothing. It is only sweeping" | He is so pleased that he has to lean on the broom. "My best pupil needed eleven years to say that," he says. | xp:combat+200
$ tuah+220 g200
% tuah | When you hold the blade now you are not holding it. Very nice. Do not think about it, or it stops.
# fav_teo|The Goose Has Opinions|teo|open fav
o Teo is standing in the road without a hat. "The goose has gone. She took the hat. I am not worried about the goose. The goose is worried about nothing. But that is my hat for serious business."
> Find the goose on the bridge in the village | look village.bridge | The goose is sitting on the hat. She looks at you. She looks at your ankles.
? The goose is not moving.
- Offer her some respect | You bow. She thinks about it. She stands up, bows back, and hands over the hat with a certain amount of spit. | teo+60
- Take the hat and run | You get the hat. The goose gets a piece of your trousers. In a way you both win. | teo+40
$ teo+180 g250 i:scrap_map*1
% teo | She talks about you. I cannot repeat it. It was mostly a hiss, but with feeling.
# fav_kai|The One Wave|kai|open fav
o "Ada has done the maths," says Kai. "There is one wave here every year. One. She says that it comes in very early, two mornings from now, and that it is this high." He holds his hand at about his knee. He is shaking. "Will you come and watch?"
> Two days | wait 2 | A shell is lying on your step. On the inside is written: TODAY.
> Be on the beach before nine in the morning | be beach 300-540 | There it is, far out, one long line of light. Kai stands up. He sees you on the sand, and he takes one hand off the board to wave. The wave goes under him without him. It is beautiful. It breaks on the beach at your feet, and it is over.
? Kai comes out of the water. "I missed it," he says.
- "You were waving at me" | "I was," says Kai. He looks at the flat, flat sea, and he starts to laugh. "Next year," he says. "I am going to be here next year. Did you hear that? I said next year!" 
- "There is one next year" | "Next year," says Kai, as if it were a new word. "I have never known where I would be next year." He sits down in the sand. "Here," he says.
$ kai+230 suri+40 g200 i:conch_shell*2
% kai | Three hundred and something days until the wave. I have started to paint the board.
# fav_barnaby|A Very Good Likeness|barnaby|open fav
o "You have hands," says Mayor Barnaby. "Hold this ladder. I am putting up a new poster. It has to go higher than the others." The poster says: VOTE BARNABY. HE IS ALREADY HERE.
> Hold the ladder at the notice board | look village.board | He is up there for a long time. "Is it straight?" It is not. A small piece of card falls out of his jacket and lands on your shoe.
? It is a photograph. Twelve people round a table, muddy to the knees. One of them is a very thin young man with a shovel, and he is laughing.
- Give it back without a word | He puts it away quickly. Then he comes down the ladder, much slower than he went up. "I had a very good spade," he says. "I wonder where it is." | barnaby+80
- "Who is that?" | "Nobody," says Mayor Barnaby. "A very annoying young person. He carried things. He kept asking me what people needed." He looks at you for quite a long time. | barnaby+80
$ barnaby+150 g300
% barnaby | I found the spade. It was in the car. It has been in the car for twenty-six years. I do not wish to discuss it.
`;
// ---------- the lists above become the people. Anybody who is not on the list steps back: a name still finds them, but nobody meets them ----------
const PLACE2 = { v: ['village', { hallsteps: [52, 21], tree: [54, 30], bridge: [31, 25], lowbridge: [32, 45], store: [8, 22], plaza: [50, 29], workshop: [19, 22], bank: [38, 31], bank2: [39, 34], forge: [77, 25], lane: [58, 45], museum: [66, 20], clinic: [45, 20], weaving: [65, 43], cafe: [42, 43], bakery: [55, 43], bakeryside: [50, 43], flowers: [62, 30], hill: [41, 9], meadow: [13, 31], guspath: [22, 45], ottobench: [52, 31], cart: [53, 26] }], b: ['beach', { pier: [41, 29], pierfoot: [39, 14], shed: [54, 12], sand: [18, 14], sand2: [62, 15] }], j: ['jungle', { river: [35, 34], glade: [65, 40], hutfront: [55, 13], oldhouse: [12, 30] }], m: ['mountain', { barn: [52, 26], steps: [39, 16], ridge: [31, 21] }], g: ['mangrove', { deck: [21, 22], pole: [23, 23], marlin: [14, 13] }], f: ['farm', { yard: [26, 14], lane: [62, 25] }] };
const HOME2 = { store: [7, 21], carpenter: [17, 21], clinic: [43, 17], hall: [54, 19], museum: [65, 19], smith: [76, 24], cafe: [40, 42], bakery: [54, 42], dewi: [64, 42], home1: [41, 55], home2: [72, 42], home3: [53, 55], home4: [66, 55], home5: [21, 44], otto: [52, 31], container: [25, 12], fishshop: [53, 11], home6: [52, 24], home7: [13, 12], hut: [54, 12], oldhouse: [12, 29] };
Object.assign(SPOTS, { village: { plaza: [50, 30], bridge: [33, 25], lowbridge: [32, 45], hill: [40, 9], meadow: [13, 32] }, beach: { pier: [42, 29] }, jungle: { river: [35, 34], glade: [65, 40], stump: [66, 11] }, mountain: { steps: [38, 16], ridge: [31, 21], caves: [18, 12] }, mangrove: { deck: [21, 22] }, farm: { yard: [26, 14] } });
const LOOK2 = {
  barnaby: { skin: 'f0c8a0', hair: '4a2a18', hs: 'quiff', face: 'round', eyes: 'small', nose: 'round', mouth: 'grin', brow: 'raised', beard: '4a2a18', bs: 'goatee', shirt: 'f4ecd8', pants: '3a3048', out: 'coat', trim: 'c8a040', sash: 'c83a4a', body: 'big' },
  otto: { skin: 'e0ac80', hair: 'b8b0a8', hs: 'wild', face: 'long', eyes: 'droop', nose: 'long', mouth: 'soft', beard: 'b8b0a8', bs: 'long', shirt: '7a6a5a', pants: '5a5048', out: 'coat', trim: '6a5a48', age: 1, ex: 'wrinkles' },
  nell: { skin: 'f4cfa8', hair: 'e8d8c8', hs: 'updo', face: 'round', eyes: 'kind', nose: 'button', mouth: 'smile', shirt: 'c86a5a', apron: 'fdf4e4', trim: 'fdf4e4', dress: 1, age: 1 },
};
const CUTPEOPLE = Object.create(null); { // what a cut person was, for old names in old rules
  const keep = {}; let cur = null; const hide = (o, bag) => { const p = {}; for (const k of Object.keys(o)) if (bag(k)) { Object.defineProperty(p, k, { value: o[k], enumerable: false, configurable: true, writable: true }); delete o[k]; } Object.setPrototypeOf(o, p); };
  for (const raw of CAST2.split('\n')) {
    const l = raw.trim(); if (!l) continue; const m = l[0], r = l.slice(2);
    if (/^[a-z0-9]+\|/.test(l)) { const [id, n, role, b, love, like, dis, home, day] = l.split('|'), old = NPCS[id] || {}, [hm, hk] = home.split('.'), at = HOME2[hk];
      const s = day.split(',').map(q => q.trim().split(' ')).map(([h, w]) => { if (w === 'home') return [+h, 'home']; const [k, sp] = w.split('.'), [map, L] = PLACE2[k]; if (!L[sp]) { console.error('no place', id, w); return [+h, 'home']; } return [+h, map, ...L[sp]]; });
      const lk = LOOK2[id] || old.look; if (!lk) console.error('no look', id); keep[id] = cur = { n, role, look: lk, b: b.split(',').map(Number), love: love.split(',').filter(i => ITEMS[i] || console.error('no gift', id, i)), like: like.split(','), dis: dis.split(','), home: [at[0], at[1], hm], s, l: ['', '', ''], sl: ['', '', '', ''], marry: old.marry ? 1 : 0, id }; }
    else if (m === '>') cur.l[0] = r; else if (m === '+') cur.l[1] = r; else if (m === '*') cur.l[2] = r; else if (m === 's') cur.sl = r.split('|').map(q => q.trim()); else if (m === '4' || m === '8') SCENES[cur.id + m] = r; else console.error('cast line', l.slice(0, 40));
  }
  hide(NPCS, () => true); for (const id in keep) NPCS[id] = keep[id]; hide(FAVOURS, () => true); hide(SCENES, k => !keep[k.slice(0, -1)]);
}
TEO_DAYS.splice(0, 9, 5, 0);
Object.assign(HATES, { barnaby: ['soggy_newspaper', 'tangled_net'], otto: ['charcoal_block', 'tin_can'], nell: ['soggy_newspaper', 'salted_roe'] });
for (const id in NPCS) { const L = (HATES[id] || []).filter(i => inTwo(i) && !NPCS[id].love.includes(i)); HATES[id] = L.length > 1 ? L : [...L, ...['soggy_newspaper', 'tin_can', 'broken_flipflop', 'bone_shard'].filter(i => !L.includes(i))].slice(0, 2); }

NPCN = Object.keys(NPCS).length;
{ const live = new Set(Object.keys(NPCS)); for (const id of Object.keys(FANCY)) if (!live.has(id)) delete FANCY[id]; }
