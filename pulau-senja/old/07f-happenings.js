// ---------- happenings: things that come up while you are busy farming ----------
// # id | title | who | rules       same o > ? - $ % marks as the Long Tide, plus   x what happens if it runs out     & how it opens when it comes round again
// rules: day (gone tonight), n4 (four days), open (waits until done), long (a project, stays until finished), rumour (nobody minds if you ignore it), spark=event:id (begins because of something you did), again (comes back if missed), knock or mail (how it reaches you), s=BSMH seasons, wx=wet, from=day, met=person, seen=map, if=flag, not=flag, cool=days, mood
const HAPPENINGS = `
# goose|The Goose Has Opinions|teo|day knock again funny
o Teo is on your doorstep without a hat. "The goose has gone. She took the hat. I am not worried about the goose. The goose is worried about nothing. But that is my negotiating hat."
> Find the goose in the village | look village | The goose is sitting on the hat. She looks at you. She looks at your ankles.
? The goose will not move.
- Offer her some respect | You bow. She considers it. She stands up, bows back, and hands over the hat with a certain amount of spit. | teo+60 f:goose_friend
- Take the hat and run | You get the hat. The goose gets a piece of your trousers. You are both, in a way, winners. | teo+40 f:goose_enemy
$ g90 i:sailors_map*1
x Teo did business today without a hat. He sold a diamond for eleven coins and a bun.
& Teo is on your doorstep without any trousers. "Do not ask," he says. "It is the goose."
# goose2|The Goose Remembers|mail|open if=goose_enemy cool=200 funny
o An envelope with no stamp, slightly damp. Inside is a scrap of your own trousers, neatly folded.
> Bring a peace offering of 5 kangkung to Teo for the goose | bring kangkung*5 teo | The goose eats all of it while keeping her eyes on you. Then she waddles over and leans, very briefly, on your shin. It is like being forgiven by a queen.
$ g140 teo+60 f:goose_friend
# goose3|A Letter of Reference|teo|open if=goose_friend cool=200 funny
o "I have had an enquiry," says Teo. "A gentleman goose. Good family. He has asked for somebody to vouch for her character."
? What do you say about the goose?
- "Honest and direct" | The gentleman goose arrives, meets her, and is thrown in the pond. They are very happy. | teo+60
- "A great leader" | She now has six followers. Traffic on the bridge has become political. | teo+60 harun+-20
$ g120 i:egg*6
# clouds|Cloud School|suri|rumour day s=BS wonder
o Ada is lying in the grass with a clipboard. "I am counting the clouds that look like buffalo," she says. "You can lie there. You are not allowed to talk."
> Lie down on the farm for a while in the middle of the day | be farm 660-900 | Nine buffalo, one teapot, and one that you both agree not to discuss. You have done nothing at all for a whole hour. It was excellent.
$ suri+60 en40
# lostkid|Finn Has Discovered America|siti|day knock from=8 tense again
o Auntie Rosie is out of breath. "Finn left a note. It says, GONE TO DISCOVER, HOME BY SOUP. It is nearly soup."
> Look for small footprints in Greenveil Jungle | look jungle | He is up a tree, and has been for some time. "I am not stuck. I am discovering how high it is." He discovers how high it is all the way down, on your back.
> Bring Finn home before the day ends | talk siti | Auntie Rosie hugs him, shouts at him, hugs him, and gives you soup.
$ g120 siti+80 aiman+80 i:laksa*1
x Finn came home at midnight, by himself, with leaves in his ears. Auntie Rosie has not decided whether to be angry or proud. She is doing both, loudly.
& Auntie Rosie is out of breath. "Another note. It says, GONE TO DISCOVER, THIS TIME PROPERLY."
# laundry|The Night Laundry|melati|n3 from=6 eerie again
o "Somebody is doing the washing," says Marisol. "At night. Everybody's. It is folded by morning, beautifully, and nobody will say that it was them. I do not like mysteries on my street. Even clean ones."
> Watch the washing lines at Merbau Port after dark | look bandar.plaza night | It is Barney, the port guard, in his uniform, folding a very small pair of socks. "It is so dark," he whispers. "I needed something to do with my hands."
? What do you tell Marisol?
- That it was a very tidy ghost | She looks at you for a long time. She leaves a lamp out that night, by the washing lines. And a flask. | melati+60 ujang+100
- The truth, quietly | She nods. "Every guard has a street that guards him back." On the next night she just happens to be sweeping there. All night. | melati+100 ujang+60
$ g180
x The folding has stopped. Marisol says that the street looks lonely now, which is a strange thing to say about socks.
# whale|Something Very Large Breathing|bala|n2 from=20 s=SM wonder again
o "Whale," says Bala. He has not even said hello. "Close in. She is sick or she is singing, and I never learned which is which."
> Go and listen on the beach at dawn | look beach.pier dawn | A long, low, rising note that you feel in your knees. Lani is already here, writing it down with her eyes closed.
> Ask Harper what an echo collector makes of it | talk gema | "Not sick," says Harper. "That is the end of a question. She has been asking it since the southern ocean, and she is waiting to see if anyone here knows the rest."
> Go back in the evening to answer her | look beach.pier dusk | Lani plays the last four notes on a borrowed trumpet. Badly. The whole bay goes still. Then the tail comes up, taller than a house, and waves like somebody on a train.
$ g260 bala+60 lani+100 gema+40 i:whale_song_stone*1
x By the time that anybody thought of an answer, she had gone. Bala says they come back. Lani is practising.
& "She is back," says Bala. "Same whale. She has brought another one."
# egghunt|The Egg That Is Not an Egg|spark|spark=got:dragon_egg_fossil open wonder
o The stone egg that you dug up is warm this morning. It was not near the fire. You put it by the window. It is now by the door.
> Ask Old Moss about it | talk rimba | "Do not cook it," says Old Moss, after careful thought.
> Keep it company for three nights | wait 3 | On the third night it cracks, very politely, along one side. It is empty. There is a small, clean, spiral stair of scratches on the inside. And your window is open.
$ g200 i:dragon_tear*1 f:something_hatched
# hatchling|Something in the Rafters|mail|open if=something_hatched cool=30 wonder
o Things have been moving in your house. Only shiny things. A spoon. A button. They are being arranged on a roof beam, in order of size.
> Leave it a gift: hold a citrine and look in your house at night | hold citrine house night | A tail, thin as a bootlace. A noise like a kettle that has been told a secret. In the morning the citrine is gone, and in its place, very straight, is every coin you ever dropped.
$ g900 f:rafter_friend
# rain3|The Man Who Ordered Rain|gopal|n3 s=SH funny again
o Gopal the astrologer has sold somebody a guarantee of rain. "In writing," he says faintly. "For Thursday. I have never been right before. I do not know why I thought that this was a good time to begin."
? How do you save Gopal?
- Fill the sky by hand: a sprinkler on his client's roof | Technically it is raining on one house. The client is delighted. The neighbours are confused. |
- Tell the client the truth, with Gopal beside you | Gopal goes white. Then he does it himself. "I cannot see the future," he says. "I say kind things and hope." The client thinks. "Do me a kind one, then." | gopal+140 g60 end
> Bring Gopal a sprinkler of any sort | bring simple_sprinkler*1 gopal | He has framed the wet contract. "My first success," he says. "And my last."
$ g240 gopal+80
x It did not rain. Gopal gave the money back and has taken up gardening. The garden is, he says, unpredictable.
# bees|A Swarm With Manners|mail|day knock s=B tense again
o A sound like a very large cat. There are about four thousand bees on your gate. In the middle of them is a queen, looking for a home, and running out of ideas.
? The bees are waiting.
- Build them a home today | You can feel them all listening. |
- Walk them to the jungle | You walk very slowly, with a branch held out in front of you, and four thousand passengers. Tiny takes the branch at the other end as gently as a tray of glasses. | bongsu+100 g40 end
> Set down a bee hive box on the farm | do place:beehive_box 1 @farm | One goes in. She comes out. There is a pause. Then all of them pour in, like water going down a drain. Your gate hums for a week.
$ g160 i:honey*4 hana+60
x In the morning the gate is empty. There is a little wax on the hinge, in the shape of an apology.
# postcard|Wrong Address|mail|open cool=300 warm
o A postcard, forty years late. The stamp is from a country that has changed its name. "Dear M. I got your letter. The answer is YES. Sorry for the handwriting, I am shaking. Your O."
> Ask Marisol who M could be. She knows everybody | talk melati | "M. O. Forty years ago." She counts on her fingers and stops. "Not Otis. He was already married. Not me, I was three. Try the one who waits for things."
> Ask Lady Sterling | talk salmah | "No, dear. Mine is only eleven years late." She turns the card over, twice. "But I know that hand. That is how they taught girls to write in the highlands."
> Ask Camille in the highlands | talk seri | "Orchid House, class of the green ribbon," says Camille. "O is for Odval. She came to us for one winter. She was in love with a kettle maker, and he never answered her."
> Take it to Grandmother Odval | talk odval | She reads it. She reads it again. "So it was not him that did not answer," she says. "It was the post." Then she laughs until her whole tent shakes. "Forty years I was angry with that man. What a waste of a good temper."
$ g300 odval+140 seri+40
% odval | I wrote back. YES, I said, sorry for the delay. He is eighty. He is coming on Thursday.
# ghostrent|The Ghost Who Pays Rent|sofea|n5 from=25 eerie funny
o "One house in the port has been empty for sixty years," says Sophia. "The rent has arrived every month, in old money. I would like to know who to thank. And also I would very much like to know HOW."
> Visit the empty house at night | look bandar.home night | A table set for two. A lamp that lights itself, a little late, as if somebody was getting up from a chair.
? A very faint voice asks whether the rent is all right.
- "It is perfect. Thank you" | The lamp brightens. A chair pulls itself out for you. You stay for tea. There is no tea. It is still very nice. | f:ghost_guest
- "You do not have to pay any more" | There is a long silence. "But then," says the voice, "it would not be my house." Oh. | f:ghost_tenant
> Tell Sophia | talk sofea | Sophia thinks about it, and then has the roof mended, and sends the bill to nobody.
$ g280 sofea+60 inara+40
x The rent came again this month. Sophia has written THANK YOU on the receipt, and left it on the step. It was gone by morning.
# tigertrack|Fresh Tracks|rimau|n3 s=MH from=15 tense again
o Leona is whispering. "She is close. The last one. If the hunters see these tracks before we have covered them, she is finished. I cannot be in three places."
> Sweep out the tracks by the river in Greenveil Jungle | look jungle.river | Each print is wider than your hand. You put your hand in one. It is still warm.
> Sweep out the tracks in the highland woods | look highland.woods | There are more here. And beside them, smaller, rounder, and falling over a great deal, another set.
> Tell Leona | talk rimau | You say it twice, because the first time Leona does not seem to be breathing. "Small ones," says Leona. "You are sure. SMALL ones." The ranger sits down in the leaves and starts to laugh, with both hands over their mouth so as not to frighten anybody.
$ g300 rimau+160 f:tiger_cubs
x Leona covered two of the three trails. The third was found. She got away. Leona has not slept, and will not say how close it was.
% rimau | Not counting down any more. Counting up. Do you know how different that feels?
# cubs|Three, Actually|rimau|open if=tiger_cubs cool=60 warm
o "Three," says Leona, as soon as you are close. "Three cubs. They need a mountain, not a map. The village would have to agree to leave the high woods alone. For ever. For ever is a big word."
> Bring Cliff 40 stone for the boundary markers | bring stone*40 batu | He carves a paw on each. "No words," says Cliff. "Tigers cannot read. And people do not."
> Set the first marker in the highland woods | look highland.woods | That night, from very far up, comes a sound like a mountain clearing its throat. Every dog on the island sits down.
$ g420 rimau+100 batu+60 f:tiger_woods p1
# soupwar|The Soup War|ravi|n4 from=12 funny again
o "Baba Chang says that my broth is 'nice'," says Ravi. He is holding a ladle like a sword. "NICE. There will be a contest. You are the judge. You are the only one of us who is not family, afraid, or bribed."
? Who should win the Soup War?
- Ravi, for courage | Ravi weeps into the pot, which honestly improves it. Baba Chang bows, and steals the recipe. | ravi+120 baba+-20
- Baba Chang, for patience | "Forty years," says Baba, "and one judge with a tongue." Ravi asks if he can come and learn. Baba says no, and then holds the door open. | baba+120 ravi+20 f:ravi_learns
- Mix the two together | Silence. Two spoons. Then a noise from both of them that you will remember for the rest of your life. | ravi+60 baba+60 f:peace_soup
$ g150 en60
x The Soup War went ahead without a judge. Both of them won. They are extremely unhappy about it.
# peacesoup|Peace Soup|baba|open if=peace_soup cool=60 warm
o "People ask for it," says Baba Chang. "Your mixed-up soup. Ravi and I, we cannot remember which of us made which half. We would have to cook it together. Every week." He sounds horrified. He does not look horrified.
> Bring them 6 straw mushrooms and 3 ginger to begin | bring straw_mushroom*6,ginger*3 baba | They argue for five hours without stopping. The soup is perfect. There is somebody to stir.
$ g260 baba+120 ravi+80
% baba | You remember what I worry about? Stirring? I do not worry about it now. I worry about his knife skills.
# kite|The Kite From Nowhere|mail|n3 s=BH wonder again
o There is a kite stuck in your tallest tree. It has no string. On its tail somebody has written, very small: IS ANYBODY THERE?
> Take it to Yuki the kite maker | talk yuki | "Not mine. This paper is from the other side of the sea." Yuki holds the edge to the light. "It has flown for eleven days with nobody holding on. Do you know how much I...? Never mind. Shall we answer?"
> Bring Yuki 5 paper for the answer | bring paper*5 yuki | You write YES. You both think about it for a long time, and then you add, ARE YOU? Yuki runs with it, actually runs, down the whole length of the pier, and lets go.
$ g200 yuki+120 f:kite_sent
x The wind changed in the night and took the kite with it. Whoever it was is still asking.
# kite2|Two Kites|yuki|open if=kite_sent cool=90 wonder
o Yuki is standing in the street with two kites. "It came back. It says, YES. I AM NINE. HOW DO YOU MAKE THEM TURN? I have been drawing diagrams since four in the morning."
> Watch the reply go up at the port pier | look bandar.pier | Eleven diagrams, folded into a kite. "I used to think that flying was going somewhere," says Yuki. "It is mostly just being answered."
$ g220 yuki+140
# shadowp|The Puppet That Moved|spark|spark=got:shadow_puppet n6 eerie
o You put the shadow puppet on the shelf, facing left. It is facing right. You turn it back. In the morning there is a very small, very clear shadow on your wall, and it is bowing.
> Let it perform: bring it before a crowd. Look at the stage in Merbau Port at night | look bandar.stage night | You hold up one lamp and nobody holds the puppet. It plays an old story, about a queen and a sailor, right to the end. Then it takes a bow, and does not get up again. It is only leather now. Madam Siew is standing at the back, crying without spoiling her make-up.
$ g260 siew+120 zara+40
x The puppet has stopped moving. It is facing the wall. You have the feeling that you missed a very good show.
# dragonfly|One Hundred Dragonflies|hana|rumour n3 s=SM warm
o "They all hatch in the same three days," says Hana. "I am not asking you to do anything. I am only telling you, because you would be sorry if you did not know."
> Look at the pond in the village in the morning | look village.pond dawn | They come up out of the water, climb out of their old selves, and hang there drying, like washing made of glass. You and Hana do not say one word for an hour. It is the best conversation that you have had all week.
$ hana+100 en60
# ringfound|A Ring in the Fish|spark|spark=fish:* rare open warm
o There is something hard inside this fish. It is a wedding ring. Inside it, almost worn away: O + F, STILL HERE.
> Ask Old Otis | talk omar | He holds it against his nose, of all things. "Salt," he says. "And her soap." He puts it on. It does not fit his finger any more, so he puts it on a bit of net cord round his neck, and goes back to mending. Her side first.
$ g60 omar+200
% omar | I talk to the ring. I know that it is a ring. She always said I would talk to anything.
# stormnight|Lights in the Storm|tariq|day knock wx=storm from=10 tense
o Drake does not even knock. "There is a boat out there. I can see its lamp. It is going up and down much too much. I am going out. I need somebody on the beach with a light. If I cannot see the shore, I cannot come home."
> Stand on the beach after dark and hold a light | be beach 1140-1500 | You stand there with your arms over your head until you cannot feel them. You think of a different night, and a different light. Then there are two lamps. Then three wet people are lying on the sand, laughing, and one of them is Drake.
$ g380 tariq+160 bala+40
x Drake came home in the grey of the morning, alone, towing an empty boat. Nobody had been lost. They had been picked up further down. But he did not know that, all night.
# cookwan|One Recipe Missing|wan|n4 from=18 warm
o "I have forgotten it," says Granny Joy. She has said it so lightly that you nearly miss it. "My mother's sambal. I had it on Tuesday. I went to get it, and there was only the shelf."
> Ask Auntie Rosie what she remembers of it | talk siti | "Sour at the start. Then the garlic comes in late, like an uncle."
> Ask Ravi, who has eaten it eleven times | talk ravi | "Belacan. Toasted, not fried. She hits it. She does not grind it, she HITS it."
> Bring Granny Joy 5 red chilies and 2 lemongrass | bring red_chili*5,lemongrass*2 wan | She closes her eyes. You read out the pieces and her hands remember all by themselves. "There," she says. "There you are, Mama." Then, to you: "Write it down. Quickly. You write, I hit."
$ g220 wan+160 siti+40
x Granny Joy says that it does not matter. She has made a different one. She hums very loudly while she does it.
% wan | You still have it written down? Good. I do not need it today. I am just asking.
# fakefarmer|There Is Another You|nadia|n4 from=30 funny
o "You sold me a mango this morning," says Nadia. "Except that you did not, because you were here. Somebody in Merbau Port has your hat, your walk, and your terrible whistle. I am going to need a comment."
> Find the other you in the port market | look bandar.market | It is Frankie, the con artist in recovery, with straw in his hair. "I wanted to know what it was like," he says. "Being somebody that people are pleased to see."
? What do you say to Frankie?
- "Then come and work with me for a day" | He is a dreadful farmer. He talks to every single plant. Nobody has to ask who he is. | faris+160 f:faris_farm
- "My whistle is not terrible" | He does your whistle. It is terrible. You laugh so hard that Nadia puts it in the paper. | faris+80 nadia+80
$ g190
x Your double has retired. Nadia's headline: FARMER FINALLY IN ONE PLACE.
# faris2|Frankie Grew a Tomato|faris|open if=faris_farm cool=40 warm
o Frankie is holding one tomato in both hands. It is not a good tomato. "I did not steal it," he says. "I keep checking. I have a receipt from the ground."
> Bring Frankie a seed for each season to come: 10 rich fertilizer | bring rich_fertilizer*10 faris | He has a sign now. It says FARIS, and underneath, after some thought, THE REAL ONE.
$ g200 faris+140 i:tomato*3
# quietday|Nobody Move|intan|rumour day s=BH funny
o "The children are playing the quiet game," whispers Gemma. "The whole boat. It has been two hours. I have never had two hours. If you see anybody, please, please do not ring anything."
> Sit with Gemma at the water village deck | look stilt.deck | You sit. She drinks a whole cup of tea while it is still hot. A tear runs down her face. Then Little Ray sneezes, and it is over.
$ intan+100 en30
# auction|The Auction of Unclaimed Things|dollah|day knock from=14 funny again
o Big Duke has the port's lost luggage out on the dock. Sixty-one trunks. "One each," he says. "Nobody is allowed to shake them. That was a rule because of me."
? Which trunk do you choose?
- The one that is humming | It is full of clockwork birds. All of them are slightly flat. Felix buys one back, and will not say why. | g60 i:gear*4 felix+40
- The one with a hundred stamps on it | It has been round the world nine times and never been opened. Inside is a map, and a note. YOUR TURN. | i:smugglers_map*1
- The very small one | One child's shoe, and a photograph. Duke looks at it. "That is my trunk," he says. "That is ME." | dollah+160 g40
$ g20
x The auction is over. Somebody else got the humming one.
& "More trunks," says Big Duke happily. "People are so careless. I love it."
# scarecrow|The Scarecrow Votes|spark|spark=place:scarecrow n5 eerie funny
o Your new scarecrow is standing in a different place this morning. The crows are standing round it in a ring. It appears to be a meeting.
> Look at the farm at night | look farm night | The crows are paying it. One seed each, in a neat pile. As far as you can tell your scarecrow has started to collect taxes.
? What is to be done?
- Share the seeds with the crows | An agreement is reached. You do not understand all of it. The crows seem very satisfied with the wording. | i:cosmos_seeds*8 f:crow_pact
- Turn the scarecrow round | It takes the hint. The crows leave, muttering. | i:marigold_seeds*4
$ g40
x The meeting has ended. You were not told what was decided.
# firstfrost|Ice on the Tea|seri|n3 s=H from=20 tense again
o "Frost," says Camille. "Tonight, or tomorrow. The old bushes will not survive it. In my mother's time we lit fires all along the terraces. My mother had eleven daughters."
> Bring Camille 8 charcoal blocks for the terrace fires | bring charcoal_block*8 seri | You light them in a long line down the hill, just as the stars come out.
> Keep the fires going on the terrace at night | look highland.terrace night | Everybody has come. Forrest with apologies to the wood. Fogarty with a blanket. You walk up and down between small fires until the sky goes pink, and the leaves are wet, not white.
$ g340 seri+140 kabut+40 jati+40
x They lost the bottom terrace. Camille has kept one black leaf in the best teapot, to remember it by. She says next year, more fires.
# wedding|The Cake That Burned|rosnah|open from=40 cool=300 warm
o "Jasmine and I were best friends," says Bonnie the baker. "I burned her wedding cake. She never married him, and we have not spoken since. It has been thirty years. I have made the cake again. I make it every year. It has never left this shop."
> Ask Jasmine what happened | talk melur | "Burned? She thinks that it was the CAKE?" Jasmine puts down her scissors. "I did not marry him because he shouted at her about it. In front of everybody. I thought that she was angry with ME."
> Bring Jasmine 6 flour-white tuberose for the top | bring tuberose*6 melur | She has not decorated a cake for thirty years. Her hands are shaking. The flowers are perfect.
> Take the news to Bonnie | talk rosnah | You do not get as far as the end of the sentence. A very large baker runs past you, in an apron, with a cake held over her head, all the way to the other village.
$ g380 rosnah+160 melur+160
% rosnah | We ate the whole cake. The two of us. On the floor. It was burned underneath. It was perfect.
% melur | Thirty years. We have so much gossip to catch up on that we have had to make a list.
# cat15|Gus's Fifteenth Cat|kasim|n4 warm again
o "I am not looking for a cat," says Gus, looking under a cart. "I have fourteen. I hate all of them. If you happen to see a small grey one with a bent ear, who does not like thunder, I am NOT looking for him."
> Find the small grey cat in Merbau Port | look bandar | He is inside a drum, inside a box, behind some barrels. He bites you, to say hello.
> Take him home to Gus | talk kasim | "Terrible animal," says Gus, doing up the cat inside his own shirt. "Awful. Look at his stupid ear." He has to stop talking for a while.
$ g130 kasim+140
x The grey cat found his own way home. Gus says he did not notice. There is a new sign on his door. It says GO AWAY, and under that is a very small second door.
# robbery|The Politest Robbery|spark|spark=rich:3000 n5 funny
o There is a gap where your second-best bucket used to be, and a note. "Dear farmer. I have robbed you. I am very sorry about it. I have also fixed the hinge on your gate, as it was bothering me. Yours, L.P."
> Speak to Slim about it | talk panjang | He gives back the bucket. He has polished it. "I am so bad at this," he says. "I have never kept anything for longer than a day. I lie awake and think of the person looking for it."
? What do you tell a thief like that?
- "You would make a wonderful locksmith" | He goes very still. "Letting people INTO things," he says. "Legally." He has a sign up by the end of the week. | panjang+160 f:locksmith
- "You can rob me on Thursdays" | He comes every Thursday. He takes one thing, mends it, and brings it back. It is the best arrangement you have ever had. | panjang+120
$ g90
x There is a second note. "You did not come. I have put the bucket back. I feel dreadful."
# lockbox|The Door Nobody Could Open|panjang|open if=locksmith cool=45 wonder
o "My first real job," says Slim. "Old Moss has a chest that has been locked since before this village had a name. I would like somebody to hold the lamp. I am nervous. I would normally be running by now."
> Hold the lamp at Old Moss's hut at night | look jungle.hut night | Click. Click. A very long pause. Click. Inside is another key, and a card that says, in Old Moss's own hand, WELL DONE. "I forgot what I had locked in it," says the mystic, "so I put in something nice."
$ g240 panjang+100 rimba+60 i:royal_map*1
# princess|Nobody Knows She Is a Princess|kuntum|open from=35 cool=300 funny
o "I am a perfectly ordinary person," Bella tells you, in a tiara. "Ordinary people have JOBS. Would you teach me one? Any one. I have a list of the ones which I have already set on fire."
> Bring Bella an ordinary person's things: 1 straw farmer hat and 5 worm bait | bring straw_farmer_hat*1,worm_bait*5 kuntum | She puts the hat on over the tiara. She names the worms. She will not hear of putting any of them on a hook. But she sits on the bank all day with a line in the water, and nothing on it, perfectly happy.
$ g180 kuntum+140 f:princess_fish
# princess2|The Man in the Very Clean Boots|mail|n5 if=princess_fish cool=60 tense
o A stranger is asking questions in the village. His boots are extremely clean. He is looking for a young lady of quality. He has a drawing. It is a very good drawing.
? He shows you the drawing.
- "Never seen her" | "Ah," he says, looking over your shoulder at a tiara in a straw hat. He takes a long time to fold up the drawing. "Neither have I," he says. "I shall write and tell them. She looks well, does she not? For somebody I have never seen." | kuntum+160 f:princess_free
- "Why don't you ask her?" | He takes off his hat to do it. They talk for an hour by the river. When he goes there is a letter in his hand, and it says NO in very beautiful handwriting. | kuntum+180 f:princess_free
$ g220
x The man in the clean boots has left. Bella hid in a barrel for two days. It was a pickle barrel.
% kuntum | I sent him a fish. The man who I was meant to marry. He wrote back that nobody had ever sent him a fish. He sounds quite nice, now that I do not have to.
# meteor|The Stone That Fell Up|langit|day knock from=22 wonder again
o Skye has run all the way down from the coldest hill. "Tonight! It was not in the tables. A thing in the sky, coming the wrong way. Bring a coat. Bring two, I forgot mine."
> Stand on the coldest hill at night | look highland.meadow night | It does not fall. It comes up, out of the valley, slow and gold, and joins the others. "It was one of ours," says Skye, holding the wrong end of the telescope. "It was going HOME."
$ g240 langit+140 i:starmetal_ore*3
x Skye says that you missed it. Skye is trying hard not to say it every time you meet.
& "Again," says Skye. "The wrong way. TONIGHT. And I have brought my own coat."
# deafdrum|A Party You Can Feel|zolzaya|n3 s=SH warm again
o "Party!" signs Zolzaya. "No music. Only drum. Everybody lies on the ground. You are bringing the ground food."
> Bring Zolzaya 6 roasted corn | bring roasted_corn*6 zolzaya | "Good. Loud food," she approves.
> Lie on the ground at the red tents in the evening | look padang.camp night | Thirty people on their backs under the stars. You do not hear it. It comes up through the grass and plays your ribs, one at a time, from the bottom to the top.
$ g180 zolzaya+140 nomad+40 en60
x The party happened. You could feel it, faintly, from your own bed. It was about a buffalo.
# duel|The Only Fair Fight|jebat|open from=28 cool=200 warm
o "I require a duel with somebody who will not let me win," says Ronan. "Everybody is afraid of me, or is being polite. I have looked at you carefully. You are neither."
? Choose the weapons.
- Fishing rods | He loses. He has never lost before. He walks about in a circle, saying "Hm!" It takes you some time to see that he is happy. | jebat+160
- Who can sit still for longest | You both sit. The sun goes down. The sun comes up. A bird builds on Ronan. "Draw," he whispers, so as not to wake the eggs. | jebat+140
- Swords | It lasts for one second. You are on the ground. He helps you up, dusts you off, and explains, kindly, all eleven things that you did wrong. | jebat+100 xp:combat+120
$ g120
# slimepet|The Slime That Followed You|spark|spark=kill:slime n6 rare from=12 funny
o One of the slimes has not run away, or attacked. It is sitting at the mouth of the caves with a leaf on its head. It appears to think that the leaf is a disguise.
> See if it is still outside Echo Caves | look mountain.caves | It is. It has two leaves on now. It has brought you a stone. It is a very ordinary stone.
? It is waiting.
- Accept the stone | It vibrates with joy until it is quite hard to look at. Then it goes home to tell everybody. | i:stone*1 f:slime_friend
- Give it something back | You give it a button. It has never owned anything. It holds it inside itself, where everybody can see. | f:slime_friend f:slime_button mimi+20
$ g40
x The slime has gone home. There is a leaf on your doorstep, with a pebble on top so that it does not blow away.
# slimeking|An Invitation, Somewhat Damp|mail|open if=slime_friend cool=50 wonder
o The envelope is sticky. The letter inside only says BLOOP, but somebody has gone over it several times to make it look official.
> Visit floor 5 of Echo Caves | reach caves 5 | They have lined up in order of size. In the middle, on a cushion made of moss, is your friend. The leaf on its head has been replaced by a slightly better leaf. It has been made king, because it owns a thing.
$ g200 i:slime_jelly*20 i:amethyst*2
# lampdark|The Lamplighter Is Ill|lampu|day knock from=16 warm again
o Wick has a fever and is trying to put on his boots. "They have to be lit," he says. "All of them. There is a boy at the end of the row who cannot sleep if they are not. It was me, but there is always a boy."
> Light the lamp by the village square after dark | look village.plaza night | It catches. Somewhere above you, a window that had been open closes quietly.
> Light the lamp on the hill | look village.hill night | From up here you can see all of them, one after another, down to the sea. You had not known that it was beautiful from this side.
> Tell Wick that it is done | talk lampu | He is asleep. He has been counting on his fingers, and they have stopped at a hundred.
$ g220 lampu+160
x The lamps were not lit last night. In the morning Wick was found asleep, sitting against the last one, with a match in his hand.
# inventory|Something Is Eating the Library|elok|n4 funny again
o "Page sixty-one," says Paige. "In every book. Somebody is eating page sixty-one. Only sixty-one! I have an exam on page sixty-one!"
> Search the library at night | look bandar.library night | A goat. It is wearing reading glasses. They cannot possibly be its own.
> Ask Piper the goatherd about it | talk suling | "That is Professor. He only likes the paper with the glue on it." Piper reads a corner of what is left. "He is on volume four. He is going to be upset. I know how it ends."
$ g170 elok+120 suling+60
x Page sixty-one is gone from the whole library. Paige wrote the exam from memory, and got the only full mark. "I suppose," says Paige, "I ate it as well."
# moonbun|Sunrise Delivery|dian|day knock warm again
o Luna is standing in your doorway with a tray, looking at the sky as if it might bite. "I have forty buns for the harbour and no cart. I have to go now. In the morning. While it is going to be... light."
> Meet Luna by the water at dawn | look beach.pier dawn | The sun comes up. Luna watches it through eleven fingers' worth of gaps. "It is not a thing ending," says Luna finally, with a mouth full of bun. "It is the oven door."
$ g130 dian+160 i:coconut_rice*2
x Luna delivered them in the dark, at a run, and was home before the sky changed. They were very good buns.
# bridge|The Bridge Is Tired|jaya|long from=18 cool=400 warm
o "The bridge is going to fall," says Miles, cheerfully. "Not today. I listened to it. It has about one season left. I can fix it with one season of wood. Whenever you have some. Bridges are patient, right up until they are not."
> Bring Miles 60 wood | bring wood*60 jaya | He puts it down piece by piece, tapping each one. "This one is a C sharp," he says.
> Bring Miles 20 hardwood | bring hardwood*20 jaya | Half the village walks across it to help test it. Benny brings Minister. It does not even creak.
> Bring Miles 10 iron bars | bring iron_bar*10 jaya | He lets you hammer in the last nail. He has scratched something on the underside, where only the fish will see. It is both of your names, and a small drawing of a guitar.
$ g900 jaya+160 harun+60 f:bridge p1
# orchardold|The Tree Before the Farm|mail|long from=10 cool=400 warm
o While you were clearing brambles you found a stump with a ring of white stones round it. Somebody loved this tree. There is one green shoot, no longer than a finger, growing out of the side.
> Bring Jasmine 3 rich fertilizer for it | bring rich_fertilizer*3 melur | "That is a mango which nobody has grown in fifty years," she says. "Do not breathe on it."
> Give it time | wait 14 | It is up to your knee. It has nine leaves. You have counted them more often than you would tell anybody.
> Give it more time | wait 21 | There is a flower. One. A bee has found it before you did. In the bark, stretched wide now by the years, you can read your grandfather's initials, and beside them, somebody's you do not know.
$ g500 melur+100 i:golden_mango*2 f:old_tree
# initials|R and S|wan|open if=old_tree cool=40 warm
o You ask Granny Joy who S was. She puts down her cup. "Oh," she says. "He kept the tree?"
> Bring Granny Joy a golden mango | bring golden_mango*1 wan | She eats all of it, slowly, with juice down to her elbows, like a girl. "Sari," she says at last. "My sister. She was on the Aurora, coming home to him." She sees your face. "She lived, silly. She was so angry with him about the lamp that she married a boat builder in the water village. Three streets from the sea. He never knew. Men never do ask the right question."
$ g400 wan+200 f:sari
# paintings|The Edges of Things|embun|long from=26 cool=400 warm
o "I want to paint the whole island," says Misty, "while I can still see where it stops. Would you go and look at things for me? Properly. And then come back and tell me what I got wrong."
> Look properly at the tea terrace at dawn | look highland.terrace dawn | The mist does not lift. It is poured away, from the top, by somebody careful.
> Look properly at the water village at dusk | look stilt.deck dusk | Every door is blue, and every blue is different, and every one of them is in the water twice.
> Look properly at the dead land | look city | It is not grey. You had always thought that it was grey. It is about nine kinds of brown, and one very small green.
> Tell Misty | talk embun | Misty paints while you talk, and does not once look at the canvas. The edges are all soft. It is the truest thing you have ever seen. "Good," says Misty. "I do not need the edges, then. I have got you."
$ g450 embun+200 p1
% embun | They hung it in the museum. I went and stood very close. I could smell the terrace.
# thief|Somebody Is Watering Your Crops|spark|spark=plant:* rare from=30 n5 eerie warm
o You overslept. You ran out, and your crops were already watered. All of them. There are very large footprints between the rows. Whoever it was walked on tiptoe.
> Look in Greenveil Jungle for someone with large feet | talk bongsu | Tiny turns a very deep red. "You looked tired," he says to the ground, a long way down. "I was careful of the little ones."
$ bongsu+180 g60
% bongsu | I still walk past sometimes. I do not come in. I only check that the little ones are all right.
# newspaper|Front Page|nadia|n3 from=20 funny again
o "Slow week," says Nadia. "Nothing has happened. NOTHING. I have a whole front page and one photograph of a crab. Get me a story by the day after tomorrow, or I am running the crab."
? What story do you give her?
- The truth: it was a nice quiet week | NOTHING HAPPENED, EVERYBODY FINE. It sells out by lunch. People have it framed. | nadia+100 f:nadia_quiet
- "I saw Granny Joy win an arm wrestle" | She calls it a rumour. Granny Joy calls it a rematch. | nadia+60 wan+60 wira+20
- The crab. Tell her to run the crab | The crab is now a celebrity. It has moved into the fountain. It will only pinch for a fee. | nadia+80 f:crab_star
$ g110
x CRAB, said the headline. The story underneath was very moving, considering.
# crabmayor|The Crab Is Standing for Office|sofea|n5 if=crab_star cool=60 funny
o "It has got forty signatures," says Sophia. She sounds very calm. "The crab. It is polling well with the docks. I need you to go and find out what its policies are."
> Interview the crab at the port fountain | look bandar.statue | It walks sideways past every question. When you put down your pen it pinches it. "Firm on crime," you write.
> Report to Sophia | talk sofea | She laughs until she has to hold on to the desk. It is the first time that you have heard it. The crab is made Deputy Mayor for Puddles. It takes the job very seriously.
$ g220 sofea+140
x The crab lost by one vote. The vote was Gus's. He says that he does not trust anything which walks sideways, and he should know.
# saltsugar|Which One Are You?|garam|n3 warm again
o Sal and Candy are standing back to back in the road, not speaking. This is remarkable, as they have never stopped before. "She said I was the older one," says Sal. "He said it like it was a BAD thing," says Candy.
? How do you settle it?
- Taste-test: one pinch from each jar | You are blindfolded. You get it wrong. So do they. After forty years of selling salt and sugar, neither can tell which is which when they are laughing. | garam+100 gula+100
- "You were born holding hands. Nobody was first" | You made that up. They look at each other. "That sounds like us," says Candy. | garam+120 gula+120
$ g140
x The twins made it up by themselves. Each has given the other half of the stock. All the salt in the highlands is now slightly sweet.
# falcon|The Falcon Did Not Come Back|sarnai|n4 s=BH tense
o Sarnai is standing with one arm held out. She has clearly been standing like that for a long time. "She can always leave," says Sarnai. "I say it to everybody. That is the whole point of a falcon." The arm does not come down.
> Look for the falcon at the old ruins | look padang.ruins | She is on the highest broken pillar, with a piece of fishing line round one foot. She looks at your knife. She looks at you. She holds out the foot.
> Go back and tell Sarnai | talk sarnai | You do not need to. There is a shadow, and a sound like a sheet being torn, and the arm that has been out since yesterday is not empty any more. "She came back," Sarnai says into the feathers, "she was only LATE."
$ g260 sarnai+180
x The falcon came home by herself, on the third day, with a bare patch on one leg. Sarnai has bought every fishing line in the port, and burned them.
# compass|A Compass That Points at People|spark|spark=got:mist_compass open wonder
o This compass is broken. It does not point north. This morning it pointed at Auntie Rosie's shop until she came out of the door, and then it followed her to the well.
> Ask Captain Lim what it is | talk lim | "Points at whoever needs somebody," says the old pirate at once. "I threw mine in the sea. It never once pointed at me, and then one day it did."
> See who it is pointing at now. It pulls towards the mangroves | look mangrove | There is nobody here at all. You turn round twice. Then you look down into the water, at the only person that you can see. "Oh," you say. You sit down for a while. It is allowed.
$ en80 lim+60 g150
# gigsinger|Opening Night|siew|n3 from=24 tense again
o "I have lost the third verse," says Madam Siew. The fan is hiding all of her face. "The curtain is in two days. Forty years on that stage, and nobody has ever seen me look for a word."
? How can you help?
- Sit in the front row and mouth the words | She finds you in the second line and does not look away once. Afterwards the papers say that she has never sung so directly to the heart. | siew+160
- Tell Inara, who knows every song on the coast | "Two voices," says Inara. "We will call it a new arrangement." It is. It is also the best that the song has ever been. | siew+120 inara+100
> Be at the stage in Merbau Port after dark | look bandar.stage night | Eleven curtain calls. Someone throws a cabbage by mistake. She catches it, and makes it look as if it was a rose.
$ g260 zara+40
x The show went on. In the third verse there was a gap exactly one breath long. Only you and Madam Siew know that it was not on purpose.
# tidepools|The Lowest Tide of the Year|sotong|day knock s=B wonder again
o Uncle Inky is vibrating. "The LOWEST tide. Of the YEAR. Today! You can walk where only squid have walked! Bring nothing! Bring a bucket!"
> Walk out on the wet sand by the beach pier at dawn | look beach.pier dawn | A garden. Things like flowers that shut when you breathe. Things like stones that walk. "Hello," says Uncle Inky softly, to all of it. "Hello, hello, hello."
$ g150 sotong+140 i:sea_grapes*5 i:starfish*2
x You missed it. Uncle Inky drew you a map of everything. It is mostly eyes.
# oldpirate|One More Door|lim|n4 from=32 warm
o "There is one that I never gave back," says Captain Lim. He puts a small brooch on the table, and does not look at it. "I could not find the door. I have been round this town with it for thirty-one years. My knees have retired."
> Ask Coco whose brooch it was | talk gemala | "It is hideous," she says with great respect. "Highland work. A wedding brooch. See the little bee? That is somebody who made jam."
> Take it to Auntie Clementine | talk nenas | It was her mother's. On the back, in letters that you need a pin to clean out, it says: FOR NENAS. IT WAS ALWAYS GOOD. She has to put down her spoon.
> Tell Captain Lim | talk lim | "Was it a nice door?" he asks. "Yellow," you say. He nods for a while. "Good," he says. "Then I am finished." He looks about ten years younger, and slightly at a loss.
$ g380 lim+180 nenas+180 gemala+40
x Captain Lim has gone out with the brooch again, on his own, in the rain, with his bad knees.
% nenas | I came second at the fair again. I do not mind. That is a lie. But I mind it much less.
# fog|The Day With No Edges|mail|rumour day s=MH from=9 wx=wet eerie
o You open the door, and there is no farm. Only white. Somewhere in the white, not far away, somebody is whistling a tune that your grandfather used to whistle.
> Walk out into Greenveil Jungle and follow it | look jungle | It is always ten steps ahead. Then it stops, and so do you, and the mist opens, and you are standing in front of a tree that you have never noticed, with the ripest fruit you have ever seen. Nobody is there. You say thank you anyway.
$ i:mango*4 i:durian*1 en50
# clown|The Unluckiest Man Has a Good Day|kudin|day knock funny again
o "Something is wrong," says Chance. He is standing very still in the middle of your path. "I found a coin. I caught my toast. A bird went OVER me. I think I am going to die. Will you walk with me until it stops?"
> See Chance safely to the red tents | look padang.camp | Nothing happens. It goes on happening. By the end he is walking with his arms a little way out, like somebody who has just been told that he can swim. Then he falls down a hole. "Oh, thank goodness," says Chance, from inside.
$ g110 kudin+160 i:lucky_coin*1
x Chance's lucky day ended at noon, when he won a buffalo. It sat on him.
# silkdress|What Colour Is It?|sutera|open from=30 cool=300 warm
o "I have a commission for a wedding cloth," says Silvia, "and they want it to be the colour of evening. I have woven for forty years and I have never seen one. Everybody tells me orange. That is a word. Bring me an evening."
> Bring Silvia something warm, something sweet and something far away: 1 citrine, 2 honey, 1 conch shell | bring citrine*1,honey*2,conch_shell*1 sutera | Silvia holds the stone until it is warm, and tastes the honey, and listens to the shell for a very long time. The cloth, when it comes, makes people stop in the road. Nobody can tell you what colour it is. They all say, it is like going home.
$ g360 sutera+180 i:royal_batik*1
# elephants|A Gate Left Open|gading|long from=45 cool=400 warm
o "Somebody saw her," says Ellis, the elephant whisperer without an elephant. The voice is very careful, like someone carrying a full bowl. "By the highland river. I let her go nine years ago. I am not going to call. I only want to leave the gate open, in case. It has rusted shut."
> Bring Ellis 8 iron bars and 30 wood for a new gate | bring iron_bar*8,wood*30 gading | It is a very wide gate. Ellis takes off the latch, looks at it, and throws it into the river.
> Leave out fruit: bring Ellis 20 bananas | bring banana*20 gading | "She likes the bruised ones. She is not proud."
> Wait | wait 10 | Every morning Ellis sweeps the path. Every morning there is only wind on it.
> Look at the highland meadow at dawn | look highland.meadow dawn | She is there, as big as weather. And behind her legs, looking out, is a second, much smaller trunk. She has not come back to stay. She has come to show somebody.
$ g700 gading+240 p1 f:elephant
% gading | She comes at mango time. She stays for as long as she likes. It is never very long. It is always enough.
# musicbox|Cog's First Invention|tukang|n5 from=22 warm again
o "It has stopped," says Old Cog. He has a music box in his hands. He has every tool on the island. He has not opened it. "I made it for her. If I open it and I cannot fix it, then I have broken it. If I do not open it..."
> Bring Old Cog 1 gear and 2 copper wire, just in case | bring gear*1,copper_wire*2 tukang | He opens it. It is only dust, and a dead moth, and, folded into the lid where he has never looked, a note in her handwriting. "You put the spring in backwards. It has played our song backwards for thirty years. I did not like to say."
$ g240 tukang+200
x He has put the music box on a high shelf. He can reach it. He does not.
# thankyou|A Table for You|mail|open from=90 hearts=12 cool=300 warm
o A card, signed by so many people that there is almost no room for the message. "SQUARE. TONIGHT OR ANY NIGHT. COME HUNGRY. DO NOT BRING ANYTHING. WE MEAN IT."
> Be in the village square in the evening | be village 1080-1380 | There is one empty chair, and it has your name on it. It has been carved, painted, polished, upholstered, blessed, and, on one leg, nibbled. Nobody makes a speech. Elder Henry stands up to make a speech and is pulled down. You eat until you cannot move. Nobody lets you wash up.
$ en100 harun+40 siti+40 wan+40 p2
`;
// ---------- small sentences for days when nothing is meant to happen ----------
const QUIETLINES = rows(`
Nothing on the calendar. Good.
A hen has looked at you and approved.
No letters. No knocks. The kettle is all yours.
The sort of day that forgets to have a name.
Somewhere a door is open and somebody is singing badly.
The tide came in, saw that all was well, and went out again.
Your boots are dry. It is a promising start.
Nobody needs you before noon. After that is also doubtful.
The clouds are in no hurry either.
You could mend the fence. You could also not mend the fence.
A slow wind, a full can, and a whole field to talk to.
Today has been left empty on purpose.
`).map(r => r[0]);
