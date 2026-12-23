// ---------- The Long Tide: one mystery in twelve chapters of four parts, about one part each real week ----------
// # title | who starts it      o opening      > goal | what to do | what happens      ? question  - answer | result | effects      $ reward      % who | a line they say afterwards
const LONGTIDE = `
== The Key With No Door
# Fourteen Past Seven|mail
o The wall clock in your house has started ticking. It has not moved since you arrived. It ticks for one minute, from thirteen past seven to fourteen past, and stops again. Something inside it rattles.
> Look at the wall clock in your house | look house.wall | Behind the pendulum hangs a brass key, wrapped in a strip of lamp wick. It is too big for a door and too small for a gate. One letter is stamped on it. C.
$ g60 f:key
# A Clock That Was Told to Stop|mail
o A note from Merbau Port, in very neat handwriting. "I hear your grandfather's clock moved. I sold it to him. Please come. I will be late, but come. Felix."
> Show the key to Felix in Merbau Port | talk felix | Felix does not touch the key. He opens the clock drawing instead, and points at a tiny peg. "It is not broken. Somebody set this peg so that it can never pass fourteen minutes past seven. That is hard to do. You would have to want it very much."
> Bring Felix 2 copper bars for a new spring | bring copper_bar*2 felix | "The key is not clock work," Felix adds. "It is harbour brass. The harbour office had a set. Try there, before somebody tells you not to."
$ g90 felix+60
% felix | I have not touched your clock. I would like to. But I think it is waiting for a reason, not a repair.
# Three Wrong Doors|felix
o "I asked about your key and three people changed the subject," says Felix. "In my experience that means three doors."
> Try the key at the village hall | look village.hall | It goes in halfway. Behind the door somebody stops humming. Nobody opens.
> Try the key at the Old Lighthouse | look beach.lighthouse | It does not fit the front door. But the lock plate has been polished, recently, by a thumb.
> Try the key at the harbour office | look bandar.office | Lady Sterling takes one look. "C is not a door. Our keys were stamped for the things that they lit. A for the pier. B for the buoys." She stops. "C was the little lamp. The harbour lamp, under the big one. There is no little lamp any more."
$ g120 salmah+60 i:scrap_map*1
# The Boy Who Was Nine|lampu
o Wick is lighting the street lamps earlier than usual. "You are asking about the little lamp," he says. "I was nine. I had a bet with myself every evening, that I could count to a hundred before it came on."
> Meet Wick's old counting place on the beach at dusk | look beach.pier dusk | From here you would have seen both lights. Wick has scratched a row of marks into the wood. One for each night that he counted. The last mark is not finished.
> Ask Wick about the last mark | talk lampu | "It came on. Then somebody put it out. Both of them, the big one as well. Not a storm, not an accident. Somebody walked up, and I saw a lantern on the stairs, and it went dark. Fourteen past seven. I have never told anyone that I saw the lantern."
$ g200 lampu+100 p1
% lampu | I still count, you know. I get to a hundred and nothing comes on. I light a street lamp instead.
== The Night It Went Dark
# What Granny Joy Remembers|wan
o "Sit," says Granny Joy. "Wick told me that he told you. Good. That boy has been carrying a lantern for forty years. Now listen. An old woman remembers better with something to chew."
> Bring Granny Joy 2 banana fritters | bring banana_fritters*2 wan | "I was dancing. Do not laugh. Someone ran past the hall with no shoes on, up the beach road. A man does not leave his shoes for a small thing. Ask Henry. He was the one standing at the door."
$ g110 wan+60
# A Very Bad Storm|harun
o Elder Henry has tidied the same stack of papers three times. "The lamp? A storm," he says. "Very bad storm. Terrible. Anyway! Lovely weather today."
> Old Cog writes down the weather every day. Ask him about that night | talk tukang | He has forty-six notebooks. He finds the page at once, and frowns. "Clear. No wind. New moon. I remember, I was testing a kite that did not need wind. It needed wind."
> Look at the village notice board after dark | look village.board night | Under eleven years of notices is an older one, painted over. You can feel the letters with a finger. MISSING, it says. Then a word with six letters. Then the paint wins.
$ g140 tukang+60
# The Kind Way to Say Liar|harun
o Elder Henry sees you coming, and sees the weather notebook under your arm. He sits down on the hall steps like a man putting down something heavy.
? How do you say it?
- Tell him that you know there was no storm | He nods for a long time. "No. There was no storm. I have said it so often that I can hear the wind." | harun+20 f:blunt
- Sit down beside him and say nothing | You watch the hens for a while. "There was no storm," he says at last, to the hens. | harun+80 f:gentle
- Say that he may keep his secret | He looks at you with such relief that it is worse than shouting. "Your grandfather said the same thing to me once. Tomorrow. Come tomorrow." | harun+50 f:patient
> Give Elder Henry one night to think | wait 1 | In the morning there is an envelope under your door. Inside is a page from the lighthouse log. Your grandfather's name is on the watch for that night.
$ g160
# The Lantern on the Stairs|harun
o "He was my best friend," says Elder Henry. "He ran up there with no shoes on, and he put out both lamps with his own hands. He came down grey. He said, Henry, if I tell you why, you will have to carry it as well. So I never asked. I told everybody it was a storm."
> Look up at the lighthouse at night, from the beach | look beach.lighthouse night | You try to imagine it. A good man, a clear night, both lamps burning. What do you see from up there, that makes you choose the dark?
> Write to Felix with what you know | talk felix | "Fourteen past seven," says Felix. "He came to me the next week. He asked if I could make a clock that did not go past it. I thought it was grief for a person. I never thought it was guilt."
$ g260 harun+100 p1
% harun | I have told the hall committee that there was no storm. Eleven people said that they knew. Eleven! Nobody said a word to me in forty years. I love this village. I could strangle it.
== Forty-One Ships
# Forty-One In, Forty Out|salmah
o Lady Sterling has a ledger open. "I looked up your night. I wish that I had not. Forty-one ships asked to come in that week. Forty went out. In my office that is not a mystery, that is a grave."
> Read the ledger in the harbour office | look bandar.office | One line has been gone over so many times in ink that the paper has a hole. You can read it from the back of the page. AURORA. It means the first light of morning.
> Ask Marisol what the street remembers | talk melati | "Aurora? People stop talking when I sweep near it. Eighty-one passengers. Families. They were moving here. Somebody had painted their names on the doors already."
$ g170 salmah+60 melati+40
# The Page That Was Cut|elok
o Paige is awake, which is alarming. "Somebody cut a page out of the newspaper for that week. In MY library. With a blade. Do you know what that is? That is violence."
> Search the library shelves | look bandar.library | The blade went through to the next sheet and left a ghost of the words. Four lines of it. "...no light at the harbour mouth... captain's last signal... WHO PUT OUT THE LAMPS?"
> Ask Nadia who would cut it | talk nadia | "My editor's editor. Look at the initials. He sold more papers with the question than he ever could with an answer. Then the village asked him to stop, and he did, and he cut out his own best page. People are complicated. I hate it."
$ g190 elok+60 nadia+40
# Something in the Net|omar
o Old Otis has a net across both knees and one hand flat on something. "Smell that," he says. You smell net. "That," says Otis, "is teak from a passenger deck. Forty years under. Captain Bala pulled it up on Tuesday and gave me the hole to fix."
> Ask Captain Bala where he was fishing | talk bala | "Off the water village. Where my father told me never to drop a line. He never said why. He was not a man who said why."
> Catch 4 fish at the water village | do fish:* 4 @stilt | On the last cast the hook comes up with a scrap of blue paint on it. It is the same blue as nearly every door in the water village.
$ g210 omar+60 bala+40
# Forty Metres|mutiara
o Pearl is sitting on the jetty with her hair wet, not diving. "I told somebody at last, and I chose you, so do not make me sorry. There is a light at forty metres. It should not be there. It has been there my whole life."
> Bring Pearl a glow for the dive: 3 fireflies | bring firefly*3 mutiara | She goes down with the jar under her arm. You count. You get to a hundred and ninety. She comes up with a brass plate and no colour in her face at all.
> Read the plate at the end of the jetty | look stilt.jetty | AURORA, it says. And under it, smaller: OUT OF THE DARK. "It is all there," says Pearl. "The whole ship. The light is her own lamp. It has been burning for forty years on something that comes up out of the seabed. Bubbles. They burn blue."
$ g320 mutiara+120 p1
% mutiara | I dive past her every day now. I say good morning. It seemed rude not to.
== The Thing That Keeps Time
# Your Ribs Understand|zolzaya
o Zolzaya puts your hand on the big drum, then on the ground, then on the drum. "Same!" she signs, delighted, then not delighted. "Drum stopped. Ground did NOT stop."
> Lie down and listen in the dead land in the west | look city | Nothing. Wind. Then, through your back teeth: one, two, three, and a long breath. One, two, three, and a long breath. Something under there is working.
$ g180 zolzaya+80
# Counting With Your Feet|zolzaya
o Zolzaya has drawn a map with a stick. Three crosses. "Loud here, loud here, loud here. You go at night. At night the ground is not shy." She gives you three pegs with ribbons on them.
> Peg the first loud place, at the red tents | look padang.camp night | One, two, three, breath. A buffalo looks at you. The buffalo has known for years.
> Peg the second, at the old ruins | look padang.ruins night | Stronger here. The dust on the steps jumps with every beat. Old Arthur has been sweeping it back into place for a decade.
> Peg the last one, in the dead land | look city night | The peg hums in your hand like a fork that has been struck. When you look back, the three ribbons make a perfectly straight line. It points at the sea.
$ g230 zolzaya+60 i:storm_cell*1
# Not a Heart, a Pump|felix
o Felix taps the beat on his desk with one finger, then two, then gets up and closes the door. "Three strokes and a rest. I know this. It is not music. It is a machine that was never told to stop. We used to call it a nodding donkey."
> Bring Old Cog 3 iron bars to build a listening horn | bring iron_bar*3 tukang | It is a trumpet with a bucket on the end. It works perfectly, which upsets him. "It is pulling something up," he whispers. "There is nothing at the top to catch it. So where does it go?"
$ g230 felix+40 tukang+60
# The Iron Wheel|mail
o A page of notebook, folded small. "I used the horn on the line of your ribbons. There is something iron, very close to the surface. I did not dig. I am an inventor, not an idiot. Cog."
> Dig where the horn pointed, in the dead land | look city | An iron wheel as wide as a cart, lying flat under the dust, locked with a chain. A name is cast into the rim. SUNDOWN DEEP DRILLING COMPANY. It is warm. Next to it, burned into the ground, is the outline of a building that is not there.
> Show the brass key to Lady Sterling again | talk salmah | She lays it on a letterhead from her oldest drawer. The same C, in the same circle. "The Company paid for the little lamp," she says slowly. "It was for their barges. Oh, I do not like this."
$ g360 salmah+60 p1
% zolzaya | They told me I imagined it! For years! I am going to be unbearable about this. I have already started.
== Black Water
# The Crabs Have Moved|cempaka
o Magnolia is standing in the mangroves with her skirt tied up, not smiling. "The crabs have moved house. All of them, in one night. Crabs do not do that for fun. Come and see what they left."
> See what is wrong in the mangroves | look mangrove | A skin on the water, thin as breath. It is every colour. It is quite beautiful. A small fish swims into it and stops being interested in anything.
> Soak it up: bring Magnolia 30 plant fibre and 5 coal | bring plant_fiber*30,coal*5 cempaka | You both work until your arms are black to the elbow. She washes the small fish in a bowl, one at a time, and scolds each of them. Most of them get better.
$ g240 cempaka+120
# Do Not Smoke Near Priya|priya
o Priya holds your jar up to the window, tilts it, and slowly moves a candle to the other side of the room. Then she moves the candle out of the room. "Where," she says, "did you get this?"
> Bring Priya 4 coconut oil, to compare | bring coconut_oil*4 priya | "Yours burns yellow and smells of dinner. This one burns blue and smells of thunder. It is crude oil. Raw. It has been under the ground since before there were flowers. Somebody made a hole, and never closed it."
$ g250 priya+80
# Following a Colour|hana
o "Insects cannot stand on it," says Hana. "Water striders fall through. So I made a map of where there are no striders." She turns it round. It is a line, coming down out of the hills.
> Check the river in Greenveil Jungle | look jungle.river | Clean. Striders everywhere, skating about like tiny gentlemen. So it does not come down the river. It goes underneath.
> Check the old quarry in the highlands | look highland.quarry2 | A crack in the stone, no wider than a hand. A tin cup hangs beside it on a nail, stained black. Somebody has been collecting it drop by drop for a very long time.
> Ask Fogarty whose cup it is | talk kabut | "Mine. Forty years ago I was a judge. The Company asked me for one signature, and I read it too quickly. I come up here and catch what I can. I know that it is a cup against the sea. It is still a cup."
$ g280 hana+40 kabut+100
# The Signature|kabut
o Fogarty has brought a box down the hill. It is the first time anybody has seen this hermit carry something downwards. "The Company's papers. I kept them so that I could not pretend."
> Read the papers at the museum with Nora | look village.museum | Nora reads until the lamp needs filling. "They hit a gas pocket. They wrote it in the small print. They knew it could come up. They asked permission to leave it for one summer, until the money came." She closes the folder carefully. "It did not wait for the money."
? What should be done with Fogarty's papers?
- Put them in the museum, with every name | Nora hangs them by the door, at eye height. Fogarty comes on the first day, stands in front of the signature for an hour, and then goes to buy bread like a person. | f:papers_shown kabut+60 nurul+60
- Give them to Nadia for the newspaper | It runs on the front page, under the old headline. WHO PUT OUT THE LAMPS? Under that, in smaller type: WE ARE ASKING AGAIN. | f:papers_printed nadia+100
- Let Fogarty decide | "Nobody has let me decide anything since," says Fogarty, and thinks about it for a whole week. Then the judge reads them aloud, from the hall steps, to everybody. | f:papers_read kabut+140
$ g400 p1
% kabut | I go up the hill to sleep. I come down it for breakfast. It is a start.
== The One Bad Summer
# Boots With No Miner|temuri
o Temuri has arranged a pair of boots on a clean cloth. "I found them in the west. No bones in them. That is the best thing I can ever say about boots. He walked away. Look at the soles, though."
> Look at the place where the boots were found | look city | The ground is glass. Not sand, not stone. Something was so hot here that the earth melted, and ran, and then cooled with a footprint in it. The footprint is pointing away. It is running.
$ g260 temuri+80
# The Song Nobody Finishes|puteh
o Granny Snow is cross. "You all sing the first verse. The harbour, the little light, la la la. Nobody sings the second verse. It is not a nursery song, you know. It is a report."
> Bring Granny Snow something soft to eat: 2 kaya toast | bring kaya_toast*2 puteh | She sings it, thin and steady. The hill breathed out. It had no smell. It came down with the evening, along the ground, to where the lights were. "I was there," she says. "Now you know it as well. Good. That is two of us."
> Ask Drake which way the evening wind blows | talk tariq | "From the west hills to the harbour mouth. Every evening, same time. Sailors set clocks by it. It gets to the lighthouse at about..." He stops smiling. "Quarter past seven."
$ g290 puteh+100
# What Is Under the Mountain|mail
o A torn page, delivered by nobody that you can see. "The Company's surveyor went into Echo Caves to measure the gas. He left his notes on the tenth floor. He did not want them found. I would like them found. Boo."
> Go down to floor 10 of Echo Caves | reach caves 10 | Wedged behind a rib of rock is a tin with a surveyor's last page in it. "It lies along the ground like water. ONE FLAME AT THE HARBOUR AND IT GOES. Tell the lighthouse. Somebody run."
$ g320 hantu+80 i:royal_jamu*1
# Somebody Ran|harun
o You read the surveyor's page to Elder Henry. He reads it again himself. Then he takes off his glasses, and he does not put them back on.
> Stand where your grandfather stood, at the top of the beach, at dusk | look beach.lighthouse dusk | Now you can see it. The gas coming down with the evening, along the ground, to the only two open flames in the harbour. A village asleep under them. He had perhaps four minutes, and no shoes on.
> Tell Elder Henry | talk harun | "He saved us," says Henry. "All of us. I thought that he had gone mad and I loved him anyway. He saved every person in this village, and he never said." Then you both think of it, in the same second. Out there in the dark was a ship with eighty-one people on it, looking for a light.
$ g460 harun+100 p1
% harun | I keep wanting to tell him that I understand. Then I go and tell the hens.
== What the Island Wants
# The Mayor Asks a Question|sofea
o Sophia has not slept. "There is an open well under my city. It is poisoning the mangroves and feeding a flame on the sea floor. I can close it. I can use it. I can pretend that I did not hear. I was elected to know which, and I do not. Would you go and ask people? They lie to mayors."
> Ask Elder Marlin of the water village | talk laut | "The sea is already higher on my poles. Oil did some of that. Now you ask the poles for an opinion." The elder thinks. "Close it properly, or watch it properly. Never again leave it alone."
> Ask Big Duke on the docks | talk dollah | "My cousins left to find work. All six. If there was work here, careful work, they could come home." He looks at his hands. "Careful is possible. I once carried a wedding cake up nine floors."
> Ask Magnolia in the mangroves | talk cempaka | "I plant one tree every year for somebody who I lost. I would rather not plant them for the whole forest. But I burn lamp oil too, child. I am not a saint. I am a midwife."
> Go back to Sophia | talk sofea | She writes it all down, even the part about the cake.
$ g330 sofea+80
# The Survey|sofea
o "Before anybody votes I want to know how big it is," says Sophia. "Not how big somebody hopes that it is. We need rods, and somebody patient to put them in."
> Bring Mei Lin 4 steel bars for the survey rods | bring steel_bar*4 mei | "Finally! Something straight," says Mei Lin. She tests one by leaning on it. It does not bend. She looks at you as if you had brought flowers.
> Set a rod in the dead land | look city | It sinks to the ribbon and sings. One, two, three, breath.
> Set a rod at the padang track | look padang.track | Silence. The edge of it is here.
> Set a rod by the water village | look stilt.deck | It sings again. Louder. It does not end at the shore. Most of it is under the sea.
$ g420 mei+60 f:surveyed
# The Loudest Meeting|sofea
o Everybody has come. The hall is so full that children are sitting on the roof beams. Sophia bangs a coconut for silence. "There are three proposals. The farmer walked the ground, so the farmer speaks last."
? What do you tell the island?
- The Watchful Well. Take a little, slowly, and spend half on the mangroves | Magnolia cries and denies it. The vote takes ten seconds. "Slow," says Elder Marlin. "I like slow. Slow has never drowned anybody." | f:pact_green cempaka+100 laut+80
- The People's Well. Everybody works it, everybody owns it | Big Duke stands up to clap and hits the ceiling. Six letters go out that evening, to six cousins. | f:pact_shared dollah+120 sofea+40
- The Bold Well. Build the best rig there has ever been, and use it to build a city | Old Cog shouts "YES" so loudly that he has to be taken outside. Fogarty raises a hand: "On one condition. I read every page." Everybody agrees that this is fair. | f:pact_bold tukang+100 kabut+40
$ g380 sofea+60
# First, Close It|sofea
o "Whatever we build," says Sophia, "we do the thing that they never did. First we close it. Then we ask it nicely." Mei Lin has drawn a valve the size of a cow.
> Bring the valve parts to Mei Lin: 6 steel bars, 4 gears, 10 cement mix | bring steel_bar*6,gear*4,cement_mix*10 mei | It takes four people to lift, and Big Duke.
> Close the old well in the dead land | look city | You lean on the wheel. It does not want to. Then it does. Under your feet something that has been working for forty years takes one more breath, and stops. Far away Zolzaya looks up and signs one word. Quiet.
> Listen for one night | wait 1 | In the morning Magnolia sends a crab, in a basket, with a ribbon on it. The note says: THEY ARE BACK.
$ g700 f:oil_permit cempaka+60 mei+60 p2
% sofea | I sleep now. Some nights. I had forgotten that ceilings are so interesting.
% cempaka | The crabs are back. They have not apologised for leaving. Crabs do not.
== Iron on the Sea
# A House That Floats and Does Not Mind|hakim
o Hank has drawn a platform. Then he has drawn it again, with a railing. "Everything I ever built was meant to leave," says the shipwright. "This one has to stay. In the sea. On purpose. I feel ill and I am very excited."
> Bring Hank 20 hardwood beams and 2 steel frames | bring hardwood_beam*20,steel_frame*2 hakim | He builds a model. It floats in a bucket. He shakes the bucket for one hour and has to lie down, but the model is fine.
$ g420 hakim+100
# The Man Who Fell In When He Was Six|jai
o "They want me to build the legs," says Jai. "I am the best. I know that I am the best. Every pole in this village is mine. I have never once looked down while I did it."
? What do you say?
- "Then do not look down. I will look down for you." | You lie on the planks and call out what you see. Fish. Fish. A shoe. Fish. By evening he is laughing. | jai+100 f:jai_look
- "What was your brother's name?" | Nobody has asked him in years. He tells you. Then he paints it on the first leg, below the waterline, where only the sea will read it. | jai+140 f:jai_name
> Keep Jai company at the water village deck in the evening | look stilt.deck dusk | He puts one foot in the water. Just the one. He counts to ten, and takes it out, and looks at it as though it was somebody else's foot. "Cold," he says, amazed.
$ g380
# Ask the Storm|bayu
o "Everybody tests a thing on a nice day," says Gale. "Then they are surprised." The windmill keeper hands you a long ribbon on a pole. "Hold this over the sea in the worst weather that you can stand. If the ribbon breaks, so would the rig."
> Stand on the beach in a rainstorm | be beach 360-1500 wet | You hold on. The ribbon screams. Your hat is in another country. The ribbon holds.
> Take the ribbon back to Gale | talk bayu | Gale counts the threads. "Four broke. Out of four hundred. Build it."
$ g400 bayu+80
# What Is Already There|mutiara
o Pearl swims up very fast. "Your drawing. The place where the legs go. I went to look." She draws in the wet sand with a finger: four legs, coming down, and under them the shape of a ship. "They would go straight through her."
? The best place for the platform is on top of the Aurora.
- Move the platform. It will be harder to build | Hank tears up a month of work without one word. It is a better drawing the second time. Pearl hugs you so hard that you are both wet. | f:rig_moved mutiara+120 hakim+40
- Raise the ship first, gently, all of her | It takes every boat on the island and nine days. She comes up in the dawn with her own lamp still burning. Nobody cheers. Everybody takes off their hat. | f:ship_raised mutiara+60 hakim+80
> Look at the sea at night, from the jetty | look stilt.jetty night | You can see the blue light from here, now that you know. All of those evenings people must have looked at it, and thought that it was the moon.
$ g900 f:oil_sea p2
% hakim | I went out to see the platform. I was sick four times. It was the best day of my life.
== The Crew of the Aurora
# Eighty-One and None|temuri
o Temuri went down with Pearl, in a diving bell made out of a pot. The bone collector comes back very quiet. "I looked in every cabin. I am good at this. I am the best at this. There is nobody there."
> Ask Pearl what else was missing | talk mutiara | "The lifeboats. All six. The ropes were not broken. They were cut, neatly, with a knife. And the piano is gone. Who takes a piano?"
$ g340 temuri+60 mutiara+40
# Blue Doors|jai
o "You are going to think that I am mad," says Jai. "I was replacing a pole. An old one, one of the first. I took off the paint." He is holding a plank. There is a number carved into it. Cabin 14.
> Look at the poles under the water village | look stilt.deck | Cabin 9. Cabin 22. LADIES. A brass porthole, used as a window for forty years. The whole village is standing on her bones. They built it out of the ship.
> Ask Gemma why the school has a piano | talk intan | "It has always been here," she says. It is a very good piano. There is a brass C on the lid. She looks at it. You look at it. "Oh," says Gemma.
$ g380 jai+60 intan+60
# The Elder Does Not Answer|laut
o You ask Elder Marlin one question. The elder looks at the water until you feel the tide turn. "Come back when it is out," is all that you are given.
> Bring Elder Marlin a guest's gift: 3 grilled fish and 3 steamed rice | bring grilled_fish*3,steamed_rice*3 laut | It is accepted. You are given tea. You are not given a word.
> Wait for the tide | wait 2 | A small boat is tied to your side of the river in the morning. There is a cushion in it. It is an invitation.
$ g300 laut+60
# What They Believed|laut
o Elder Marlin is standing on the lowest step, where the water comes to the ankle. "I was nineteen. I was the lookout. I saw the light. I called it out. LIGHT, I said, and my mother picked up her bag. Then it went out. I saw it put out. We all did."
> Stay and listen, at the water village after dark | look stilt.deck night | "There were stories then about villages who put out lamps so that ships would break, and they could have what floated in. We came ashore in the mangrove, all eighty-one of us. We looked at your chimneys, and we decided that you were those people. We never told you that we were alive. We thought that you knew, and were disappointed."
> Tell Elder Marlin about the gas, and the four minutes | talk laut | The elder is silent for so long that a heron lands. "He ran up without shoes," Elder Marlin says at last. "And we have hated him for forty years, from three miles away."
$ g800 laut+160 p1
% laut | Eighty-one of us. Somebody should have counted out loud. It would have saved a great deal of time.
== The Letter He Never Sent
# Under the Floorboard|mail
o Your pet has been scratching at the same floorboard for three days. This morning it sat down next to it, and looked at you as if you were slow.
> Look at the floor inside your house | look house | A biscuit tin. Forty envelopes, one for each year. All have the same address. To the families of the Aurora. All of them are sealed. None of them has a stamp.
$ g300 f:letters
# Forty Envelopes|wan
o "So he wrote them after all," says Granny Joy. She holds one up against the light, and puts it down again without looking. "I told him to. Every year. He said, tomorrow. Be careful with that word, child."
? They are not addressed to you.
- Read the first one | "I put out the light. I would do it again. I have not slept. Both of those are true, and I do not know how to send a letter with both of them in it." You put it back, very gently. | f:letters_read wan+20
- Leave them sealed | Granny Joy pats your cheek, twice. The second one is nearly a slap. That is how you know she is proud. | f:letters_sealed wan+120
$ g320
# Delivered|mail
o You find that you have put your good shoes on. The tin is by the door. It is only a walk through the mangroves. He managed it as far as the gate, once a year, for forty years.
> Take the letters to Elder Marlin | talk laut | The elder calls the whole village out. They read them on the steps, passing them along. It takes until evening. Somebody laughs at one. Somebody has to go inside. At the end Elder Marlin folds the last page very small, and puts it in a shirt pocket, on the left.
$ g500 laut+100
% siti | I sent a cake to the water village. They sent the plate back with fish on it. We are at war now. I have never been happier.
# One Long Table|harun
o "They are coming to dinner," says Elder Henry. "All of them. Here. In the square. We have not had them to dinner in forty years. What do you even SAY? Do we have enough chairs?"
> Bring Elder Henry something for each end of the table: 5 nasi lemak and 5 grilled fish | bring nasi_lemak*5,grilled_fish*5 harun | "It is too much," he says. "Good."
> Be in the village square in the evening | be village 1080-1380 | At first there are two sides. Then Little Ray asks Finn if he has ever ridden a dolphin, and he says no, and she says, neither have you, in a very superior way, and somebody laughs. After that there is only a table. The last guests go home at dawn. They all go the long way, together.
$ g900 harun+80 laut+80 siti+40 p2 f:two_villages
% harun | The water village has asked to join the hall committee. We now have twice as many meetings. I am so happy.
== The Naga's Debt
# Something Very Long|pari
o "I drew it for school," says Little Ray, "and Teacher Gemma went a funny colour." It is a picture of six small boats in a black sea. Under them, holding all six up, is something very long, with whiskers.
> Ask Elder Marlin about the drawing | talk laut | "We rowed nowhere," the elder admits. "It was a new moon. We could not see our hands. Then the sea lifted. We were set down in the mangrove like eggs into a basket. I put it in the log as a current."
$ g420 pari+100
# A Ghost Is a Good Listener|hantu
o Mister Boo is waiting for you, transparent with tiredness and nothing else. "She comes up when it is properly dark. I am the only one who is out then. She talks. I thought for years that I had really died, because nobody else ever seemed to have met her."
> Take a gift for something very large to the mangroves: look there at night | look mangrove night | You leave a pink lotus on the water. In the morning it is gone. Where it was there is a single gold scale, as big as a plate, with the water already beading on it.
$ g480 hantu+100 i:naga_gold_horn*1
# Her Side of It|rimba
o Old Moss pours three cups. There are two of you. "She was going to the light as well, you know," says the mystic. "Every night, up from the deep, to look at it. The queen who loved a sailor lit the first one so that he could find the way. And the naga was so far down, and so old, and it was the only thing that ever looked back at her."
> Sit with Old Moss at the jungle glade in the dark | look jungle.glade night | The third cup empties itself, politely. "She thinks that she did something wrong," says Old Moss. "The light went out, and on the same night people fell in the sea. She carried them. She has waited forty years to be told whether it was enough."
$ g500 rimba+120
# Tell Her|rimba
o "Somebody should tell her," says Old Moss. "Not me. I only ever get to talk about tea."
> Go to the end of the beach pier, late at night | look beach.pier night | The sea goes flat. Two lamps come up behind the reef, except that they are not lamps.
? What do you tell the naga?
- "It was enough. All eighty-one." | The water shivers all the way to the horizon. It takes you a moment to understand that she is laughing, or the other thing. | f:naga_enough
- "Thank you" | Nobody has ever said it to her in a language with so few teeth. She tries it herself. Every window in the village rattles. | f:naga_thanks
- "We are going to light it again" | The two lamps go very wide. Then she is gone, quickly, like somebody who has just remembered that the house is a mess. | f:naga_light
$ g1100 p3
% hantu | She asked after you. She calls you the short one. Do not be offended. She calls the mountain the short one as well.
== Fourteen Past Seven
# The Lock|felix
o Felix is early. You check, twice. "I have been thinking about your key all year," he says. "We kept looking for a door. The little lamp was not thrown away. A man who writes forty letters does not throw away a lamp."
> Look under the lighthouse with the key | look beach.lighthouse | Behind the lowest step is a brass box, with one lock, and a C. The key turns as if it had been oiled every year. It had. Inside is the harbour lamp, wrapped in a pair of shoes.
$ g600 felix+100
# A Lens and a Wick|tukang
o The glass has cracked and the wick is dust. Old Cog carries the lamp as though it was asleep. "My wife's music box and this," he says. "I am going to make two things that work. I am going to do it if it kills me."
> Bring Old Cog 4 glass panes, 2 gold bars and 5 damar resin | bring glass_pane*4,gold_bar*2,damar_resin*5 tukang | He works for three days. It lights on the first try. He sits down on an egg.
> Tell Wick | talk lampu | The lamplighter cannot speak. He holds up nine fingers. Then he holds up one more, and points at you, and then at himself. You will do it together.
$ g700 tukang+100 lampu+100 f:lamp_ready
# Everybody Who Should Be There|harun
o "Tomorrow, or the next day, or whenever you like," says Elder Henry. "It has waited this long. But ask them yourself. It should not come from the hall. It should come from his house."
> Invite Elder Marlin | talk laut | "I will stand where I stood," says the elder. "In a boat. Facing in. I want to be the one who calls it."
> Invite Granny Joy | talk wan | "I was dancing when it went out," she says. "So."
> Invite Fogarty | talk kabut | The judge has already ironed a shirt.
> Invite Zolzaya | talk zolzaya | "I will play the ground," she signs. "Somebody should. It has got nothing to do now."
$ g500
# Light|lampu
o The whole island is on the beach. Nobody told them what time. Everybody knows what time.
> Be on the beach at a quarter past seven in the evening | be beach 1145-1200 | Wick counts, out loud, and by thirty the children have joined in, and by sixty it is everyone. At a hundred you turn the key. It is such a small light. It goes all the way out across the water, to a boat. And across all that dark an old voice, cracked right down the middle, calls back what it called at nineteen. LIGHT.
> Go home and look at the clock | look house.wall | It is ticking. It says fourteen past seven. You put your finger on the little peg.
? What time is it?
- Pull out the peg and let it run | Quarter past. The clock sounds surprised. You leave the door open so that the whole house can hear it. | f:clock_runs felix+100
- Leave it, one more night | You sit with it for a while, the two of you. In the morning you find that the peg has fallen out by itself. Or your pet has a very guilty look. | f:clock_rests
$ g5000 p6 i:crown_of_first_tide*1 lampu+100 laut+100 felix+60 f:long_tide
% lampu | I got to a hundred, and it came on.
% felix | I started mine as well. It is much later than I thought. It is also quite a nice day.
`;
// ---------- the twelve moons: each lasts thirty real days and leans the island gently one way ----------
const MOONS = rows(`
The Settling Moon|Everybody is a little more curious about a new neighbour.|frn:20
The Heron Moon|The water is clear and the fish are not careful.|fsh:2
The Moth Moon|Warm nights. Wild things grow where you just looked.|for:2
The Kite Moon|There is always wind behind you.|spd:5
The Iron Moon|Stone splits as if it was tired of being stone.|min:2
The Mango Moon|Sweet air, patient soil.|far:1
The Trader Moon|Ships are waiting, and prices know it.|gold:4
The Tiger Moon|You sleep lightly, and hit harder.|atk:8
The Rain Moon|Even your bruises heal faster.|reg:1
The Scholar Moon|Everything that you try teaches you something extra.|xp:12
The Lucky Moon|Gopal says so. For once he may be right.|lck:2
The Homecoming Moon|A whole year. The island knows your step.|nrg:20
`).map(([n, d, e]) => { const [k, v] = e.split(':'); return { n, d, eff: { [k]: +v } }; });
