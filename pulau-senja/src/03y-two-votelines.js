// ---------- Banana Creek 2: every word of the vote, of Granny Joy's house and of the winter dinner. What happens is in 14z-two-vote.js and 14z-two-home.js ----------
// ================= before the vote =================
const VOTENEWS = { week: 'In one week the village votes. The notice board shows who would say yes to you, and why the others would not.', eve: 'Tomorrow the village votes. The box is opened in the square at five in the afternoon.', day: 'Today the village votes. The box is opened in the square at five. Somebody has put out a chair for you.' };
// why somebody would not say yes yet. The first that fits is shown
const VOTEWHY = {
  home: { harun: 'His house still has no roof. He says that it is fine. It is not fine.', lampu: 'His house still has no roof, and it is very dark in a tent.', bala: 'His shed is still lying on the beach.', budi: 'He sleeps in a tent. The buffalo sleeps in the tent too.', tuah: 'He sweeps the steps of a house that is not there.', ravi: 'He cooks on a camping stove. He says that he is not crying, it is the onions.', melur: 'The pink house is still a pink heap.', lani: 'The pink house is still a pink heap.', mei: 'Her fire is burning out in the rain.', nurul: 'Two hundred years of history are standing under a blanket.', anjali: 'She sees her patients in a tent.', dewi: 'Her loom is in forty pieces.', hana: 'She lives behind boards.', teo: 'He lives behind boards.', kai: 'He lives behind boards.', rosnah: 'She has no oven. She draws cakes instead.', kasim: 'Eleven cats, and no door.', tukang: 'His workshop blew away. Some of it landed in your field.', barnaby: '',
    wan: 'She has lived in a steel box for nine years. Somebody could build her a house.', siti: 'There is something that she has asked for. You have not done it yet.', jaya: 'There is something that he has asked for. You have not done it yet.', rimba: 'There is something that he has asked for. You have not done it yet.', laut: 'There is something that he has asked for. You have not done it yet.', otto: 'He is still looking for something, and he does not know what it is.', nell: '', kids: 'One of them still has no proper bed. They have drawn you a plan.', nico: '' },
  gus: 'He has a roof. But there is somebody whom he still waits for.',
  stranger: ['You have hardly ever talked.', 'Knows your name. That is all.', 'Has seen you run past, often.'],
  soon: ['Likes you, and would like to know you a little longer.', 'Is thinking about it. Really thinking.', 'Would say yes to a friend, and you are nearly one.'],
  coin: ['Wants to see more roofs before saying anything.', 'Says that half of the village is still broken. That is true.'],
  barnaby: 'He is voting for Mayor Barnaby. He has practised his signature.',
};
const VOTEYES = { home: ['You built the roof. That was enough.', 'Sleeps well now, because of you.'], heart: ['Would have said yes without being asked.', 'You are a friend. That is the whole reason.', 'Yes. Do not make a face, says yes.'], some: ['A quiet yes. But a yes.', 'Has thought about it for a long time, and says yes.'], barnaby: 'He is voting for you. He has told nobody, and he will be very angry that it says so here.', nico: 'You knocked on a door with him.', nell: 'Yes. She has written it in flour.' };
// ================= the day =================
const VOTELOOK = 'Elder Henry is sitting on the key, and he has been sitting on it since six in the morning.\n"Everybody writes one name," he says. "At five I open it. Until then you can walk up and down. They all do."';
const VOTESTART = [
  ['harun', 'It is five. Before I open the box, everybody who wants to be mayor may say something. Barnaby has brought eleven pages.', ['Listen to all eleven']],
  ['barnaby', 'Friends! Dear friends! In my hand I hold a promise. On page two I hold another one.\nI see a great road. I see a fountain, with me in it. I mean, as a statue. I see...\nWhy is everybody looking at the food?', ['Clap politely']],
  ['harun', 'Thank you, Barnaby. That was all of it. Now you. You have no paper. Good. Why should it be you?', null],
];
// what you say, who likes it, and what comes back
const SPEECHES = [
  ['"I do not know if it should. But I am here tomorrow morning."', 'old', 'Old Arthur stops sweeping. "That is the first time that somebody has said tomorrow and meant tomorrow," he says.'],
  ['"Tell me what is still broken. I will write it down."', 'work', 'It takes forty minutes. Nobody goes home. You have to ask for more paper.'],
  ['"Can we do this faster? There is a goose in the cake."', 'young', 'There IS a goose in the cake. It is the shortest speech that this village has ever had, and it gets the longest applause.'],
];
const VOTESHOTS = ['Elder Henry reads every paper out loud. Then he reads it again, for Old Arthur.', 'One name. And another one.'];
const VOTEMAKE = { win: (a, b) => `${a} for you. ${b} for Mayor Barnaby.`, lose: (a, b) => `${b} for Mayor Barnaby. ${a} for you.` };
// ================= not this year =================
const LOSESHOTS = ['"Friends!" says Mayor Barnaby. "I never doubted it." He holds on to the table with both hands.', 'People go home slowly. Some of them stop at your chair first. Nobody knows what to say, so they put food on it.'];
const LOSETALK = n => [
  ['barnaby', n < 1 ? 'Nobody wrote down your name. Not one of them.\nI should be pleased. I had practised my surprised face, and I did not need it. Come with me, I have a sandwich, and it is too big for one.' : `Well. Well, well. ${n === 1 ? 'One person wrote' : `${n} people wrote`} down your name. Nobody has ever written down another name before.\nI was reading page seven, and I looked up, and they were all looking at your hands. There is mud on them. Did you know that?`, ['"Yes."']],
  ['barnaby', 'I shall see you next winter, then.\nBring more paper. I would like to hear the forty minutes again. For research.', ['Go home']],
];
const LOSELETTER = (a, need, L) => `I have counted it a third time, because I could not sleep. ${a} for you. You needed ${need}.\n${L.length ? `Some of them stood in front of the box for a very long time: ${L}. I would start there.` : 'Nobody was close to changing their mind. So start with coffee. Everything starts with coffee.'}\nPeople here do not give you their trust. They lend it to you, one cup at a time.\nElder Henry`;
const MISSEDVOTE = 'Yesterday the village voted, and your chair was empty. They waited until eight. Elder Henry says that nobody can say yes to a chair. Next winter, then.';
// ================= you have won =================
const WINSHOTS = [
  'For a moment nobody says anything. Then everybody says everything.',
  'Mayor Barnaby comes over. He takes off the sash, and he looks at it, and he puts it in his pocket. "It itches," he says. "You do not want it."',
  '"This is the real one." It is a spade. It is old, and it has been in the back of a car for twenty-six years. "I had it on the day they chose me. Then I put it down for a moment."',
];
const MAYORSAYS = [
  'He does not sit down. "There is one more thing," he says. "I want to read you a paper. I signed it, years ago. I am reading it out loud today for the first time."',
  'It is a short paper. It says that a ship may empty its tanks into the sea in front of Banana Creek. At the bottom it says: Mayor Barnaby.',
  '"The fish went away that year. You all thought that it was the people on the rig. I let you think so. I had found the paper by then. It was me. I had not read it. I am so sorry."',
];
const MAYORSAYS2 = ['Nobody moves. You can hear the creek.', '"That was a very stupid thing to do," says Auntie Rosie at last. She pulls out a chair. "Sit down, Barnaby. Your soup is getting cold."'];
const MAYORPIER = 'Later that night he walks down to the pier by himself. Nobody knows what he says there. When they come back up, Bala is carrying his coat for him.';
const FEASTSHOT = 'They eat until the lamps go out. Then Wick lights them again.';
const WINTHANKS = 'Elder Henry gives you the key to the village hall. It does not open the village hall. "It never did," he says. "You have to push the door a little, and lift it."\nThere are no more votes now. You are the mayor of Banana Creek for as long as you like. They have asked you to like it for a long time.';
const WINASK = 'This is where the story ends. The village does not.\nYou can stop here, with the lamps on. Or you can go home, and get up tomorrow, and water something.';
// ================= the credits: where everybody is, one evening later. [map, x, y, who stands there, words]. A function is asked first =================
const CREDITS = [
  ['village', 8, 23, [['siti', 0, 0, 'talk1'], ['jaya', 34, 4, 'nod']], 'Auntie Rosie orders everything twice now. Once for the shop, and once for whoever is going to need it.'],
  ['village', 42, 45, [['ravi', 0, 0, 'offer'], ['mei', 30, 8, 'laugh'], ['anjali', -32, 6, 'eat']], 'Ravi has written down one of his recipes. It says: put in enough. Dr. Anjali came for one year. She has stopped counting.'],
  ['village', 55, 45, [['rosnah', 0, 0, 'offer'], ['otto', 30, 6, 'nod', 'bakers'], ['nell', 52, 4, 'laugh', 'bakers']], 'Bonnie has baked a cake for a day that does not matter at all. It was the best one so far.'],
  ['village', 66, 22, [['nurul', 0, 0, 'read'], ['tukang', 32, 6, 'talk2'], ['suri', -28, 8, 'look']], 'There is a new shelf in the museum. It says NOW. There is a muddy shoe on it.'],
  ['village', 65, 45, [['dewi', 0, 0, 'talk1'], ['hana', 30, 6, 'look'], ['teo', -34, 6, 'laugh']], 'Talia has woven the whole evening into one blanket. In the corner there is a goose, and it is eating.'],
  ['village', 54, 58, [['lani', 0, 0, 'listen'], ['melur', 30, 4, 'nod'], ['kai', -32, 6, 'look']], 'Lani has a new jar. There is the sound of a whole village in it, going quiet because somebody is about to speak.'],
  ['village', 21, 46, [['kasim', 0, 0, 'talk1'], ['nico', 30, 6, 'laugh', 'gus']], 'Gus still says that he never wanted a cat. There are twelve now.'],
  ['mountain', 52, 27, [['budi', 0, 0, 'nod'], ['tuah', 34, 6, 'wipe']], 'Benny has explained the whole vote to the buffalo. Old Arthur has swept the steps. In the night the wind undid it, and he was glad.'],
  ['jungle', 55, 15, [['rimba', 0, 0, 'listen'], ['laut', 34, 6, 'nod']], 'Old Moss told the oldest tree who won. She said that she would wait and see.'],
  ['beach', 41, 27, [['bala', 0, 0, 'look', 'bala']], () => S.two.sea && S.two.sea.told ? 'Captain Bala does not look at the sea so much any more. He looks at who is coming down the pier.' : 'Captain Bala voted. He says that he did not. He came down to the square by accident, with a pencil.'],
  ['village', 41, 57, [['harun', 0, 0, 'sit'], ['lampu', 32, 4, 'lantern']], 'Elder Henry has gone to bed early, for the first time in fifty years. Wick goes round once more. He is not afraid. He only likes to check.'],
  ['village', 55, 21, [['barnaby', 0, 0, 'read']], 'Barnaby comes to the village hall every morning. He reads everything twice before he signs it. Yesterday he read the menu.'],
  ['farm', 24, 14, [['wan', 0, 0, 'nod'], ['aiman', 26, 4, 'cheer'], ['me', -30, 4, 'stand']], 'And you still sleep in a wooden cabin that creaks. You said that you would not have a better bed than anybody else. Nobody has ever forgotten it.'],
];
const CREDITEND = 'Banana Creek. Thank you for staying.';
// ================= afterwards =================
const AFTERBARNABY = ['I have read it. All of it. Twice. On page four there is a mistake, and I found it. ME.', 'They wave at me again. I had forgotten that you wave back with the whole arm.', 'Somebody asked me yesterday what I need. I did not know what to say. I said, a sandwich. We ate it together, in the light.', 'You will be asked to sign things. When somebody says that it is only a formality, sit down and read it out loud. Slowly. They hate that.', 'I walked up to the pier this morning. He threw a fish at me. I believe that it was a present.'];
const AFTERSAY = ['Good morning, Mayor. No, I will not stop saying it.', 'Do you know what I like about our mayor? You can borrow your shovel.', 'My roof is fine, my soup is hot, and I have nothing to ask you. I only wanted to say that, for once.', 'The old mayor used to have a car. You have a donkey. Things are looking up.', 'I voted for you. I also spilled something on the paper. Elder Henry counted it anyway.'];
const HALLDESK = ['There are two chairs at this desk. One is for whoever signs. The other one is for Barnaby, who reads it first.', 'A paper lies on top. It asks if a bench may be moved by one metre, because of the sun. Under it Barnaby has written: YES. I SAT ON IT AND CHECKED.', 'A paper lies on top. Finn asks for a law against bedtime. Barnaby has read it twice, and he thinks that it is very well written.', 'A paper lies on top, from far away. It is about a ship. Under it, in large letters, underlined three times: NO.'];
const SPADESIGN = 'The mayor\'s spade. There is a small sign: IF YOU NEED IT, TAKE IT. BRING IT BACK DIRTY.';
// ================= Granny Joy's house =================
const HOUSETALK = [
  ['jaya', 'Come here. Not so loud. She has ears like a bat.\nNine years in a steel box, and the little one for all of his. I have offered five times. Do you know what she says? She says that a house creaks, and the box does not.', ['"That is the reason?"']],
  ['jaya', 'That is what she SAYS. The real one is that she thinks a house is for people who have earned one.\nThere is a good piece of ground on the west side of the creek, a little below Gus. Morning sun. I have looked at it for years, with my measuring tape in my pocket.', ['"What do you need?"']],
  ['jaya', 'I need wood, and brick, and glass. And I need you to answer three things, because I am good at walls, and you are the one who has eaten at their table.', ['Look at the plan']],
];
const HOUSEPICK = [
  ['What goes upstairs, for Finn?', [['A bed with a slide', 'slide', '"A ladder is only half of a good idea," says Miles, and he writes down SLIDE. He underlines it.'], ['A window for looking at the sky', 'stars', '"With something on legs to look through," says Miles. "Cog owes me a telescope. It is a long story, and it is upside down."'], ['Shelves for everything that crawls', 'bugs', '"With lids," says Miles. He looks at you. "With very good lids."']]],
  ['And for Granny Joy?', [['A stove that is far too big', 'stove', '"She will say that it is far too big," says Miles. "And then there will be food for twelve every week."'], ['A chair that rocks, by the fire', 'chair', '"She has not sat down since I have known her," says Miles. "We will need a good cushion."'], ['A bed for herbs, under the window', 'herbs', '"So that she can shout at something that grows," says Miles. "Good. She will like that."']]],
  ['One more thing. The stairs. Should they creak?', [['Not a sound', 'quiet', '"Not a sound," says Miles. "Then she has no excuse left."'], ['One step. Only one', 'creak', 'Miles puts down his pencil. "One step," he says. "The third one. So that you can hear when somebody comes home." He looks out of the window for a while.']]],
];
const HOUSEREADY = '"Good," says Miles. "I build at night. If the little one asks, it is a hen house. A very big one, for very shy hens."\nHe holds out his hand. "Not one word."';
const HOUSENEWS = ['Miles has put four pegs and a string on the west side of the creek. Finn asks what they are for. You say: hens.', 'There is a wooden frame on the west side of the creek. Finn thinks that they are going to be very tall hens.'];
const HOUSEDONE = 'It stands. Miles has put the key in your left boot, and he has drawn an arrow on the right one. Go and fetch the two of them.';
const HENTALK = ['Miles is building a hen house below Gus. It has WINDOWS. Why do hens need windows? What are they looking at?', 'I asked Miles if I can have the smallest hen. He got something in his eye.', 'I am not allowed to go near the hen house. That is how I know that it is a good one.'];
const HENTALKJOY = ['That Miles whistles when he is hiding something. He has whistled for three days.', 'A hen house. Hm. I have had hens for sixty years, and I never put up curtains for them.'];
const FETCHJOY = [['wan', 'Come where? Now? I have something on the stove.\nI ALWAYS have something on the stove, that is not a reason to laugh.', ['"Close your eyes."']], ['aiman', 'Are mine closed? Look, they are closed. I can see your shoes.', ['Take them by the hand']]];
const HOUSESHOTS = [
  'It takes a long time to walk through a whole village with your eyes closed. Finn says "Is it the hens?" eleven times.',
  '"Now," you say. Granny Joy opens her eyes. "That is a nice house," she says. "Whose is it?"',
  'Nobody answers. Miles looks at his shoes. Finn looks at the door, and at the small hook next to the door, at the height of a boy who is seven and three quarters.',
];
const HOUSEIN = { quiet: 'Finn runs up the stairs, and down, and up. Then he stops, and he listens. "Granny," he whispers. "It does not creak."', creak: 'Finn runs up the stairs. The third one creaks. Everybody stands still. "That one is so that you can hear me come home," says Finn, and he goes back down, to do it again.' };
const HOUSEFORFINN = { slide: 'Upstairs there is a bed. The bed has a SLIDE. For a while nobody can talk to him at all.', stars: 'Upstairs there is a window, and a thing on legs in front of it. "Granny," says Finn, very quietly. "The moon has holes in it."', bugs: 'Upstairs there are nineteen glass boxes with lids. Finn has already forgotten that there is a bed.' };
const HOUSEFORJOY = { stove: 'Granny Joy looks at the stove. "That is far too big," she says. She puts her hand on it, and she does not take it away.', chair: 'Granny Joy sits down in the chair, only to try it. Nobody says anything. She sits there for an hour.', herbs: 'Granny Joy opens the window, and there is a bed of herbs under it. "Those are planted too close together," she says. Her voice is not quite right.' };
const DEEDSHOTS = ['Later she takes a paper out of her apron. It has been folded so often that it is nearly four papers. "I cannot build you a house," she says. "But I do have a farm."', 'Her name was on it. She has crossed it out with one line, and under it, in the same pencil, there is yours. "It was never much of a farm. Two beds and a view. And then you came."'];
const DEEDTALK = ['wan', 'Do not say anything. If you say something, I will have to go and look at the stove.\nThe steel box is yours too. Put your things in it. But leave the wall next to the door the way it is.', ['"I will."']];
const HEIGHTSAY = ['Seven lines, one for every birthday. Each one has its own colour. He has grown most in the year of the yellow one.', 'High above the seven lines there is one more, in white. It is exactly as high as you are. Somebody must have stood on a chair.'];
const NEWHOMESAY = { wan: ['I woke up at five, and it was quiet, and I did not know where I was. And then I did.', 'I still put my shoes outside the door. The door is so nice.', 'Miles comes by every day, to see if the house is still standing. He stays for lunch. It is always still standing.'], aiman: ['I have a DOOR. I can close it. I closed it eleven times.', 'You can see the farm from my window, if you know where to look. I wave every evening. You never look up.', 'I told everybody that I knew it was not hens. I did not know.'] };
const JOYGIVES = { stove: ['She sent it over in a pot. "There was too much," says the note. There is always too much now.', 'Granny Joy'], chair: ['She sits in the chair now, and she sews. There were some things on your doorstep this morning, folded very neatly.', 'Granny Joy'], herbs: ['A bunch of herbs hangs on your door. "They were too close together," says the note.', 'Granny Joy'] };
const FINNGIVES = { slide: 'Whee. You are the mayor of a slide.', stars: ['I SAW SOMETHING FALL OUT OF THE SKY. I RAN. IT WAS STILL WARM. GRANNY SAYS IT IS A STONE. IT IS NOT A STONE.\nFINN', 'Finn'], bugs: ['There is a jar in front of your door, with a lid on it. A very good lid. "I have two of these," says the note, "so you can have the better one."', 'Finn'] };
// ================= the dinner =================
const DINNERLETTER = y => y > 1 ? 'TOMORROW IS THE DINNER. YOU KNOW WHICH ONE. COME WHEN IT GETS DARK, AT SIX. I MADE SOMETHING. I CANNOT SAY WHAT. IT IS ROUND.\nFINN' : 'GRANNY SAYS YOU ARE INVITED FOR DINNER TOMORROW. IT IS NOT A PARTY. IT IS ONLY US. COME WHEN IT GETS DARK, AT SIX. YOU DO NOT HAVE TO BRING ANYTHING. (YOU CAN BRING SOMETHING.)\nFINN';
const DINNERSHOTS = [
  'It smells of ginger, and of something that has been in the oven since the morning. There are three plates on the table.',
  '"Granny always puts out three," says Finn. "Every year. There are only two of us. I asked her why." He moves your fork a little, so that it is straight.',
  '"You never know who comes," she said to him, every year. For eight years nobody came.',
  'You sit down at the third plate. Granny Joy looks at the table for a moment, and counts, and it is right.',
];
const DINNERSHOTS2 = ['It smells of ginger, and of something that has been in the oven since the morning. There are three plates on the table.', '"Do not look yet," says Finn. "Now look." He has painted the third plate. It took him four evenings, and one of the letters looks the wrong way.', '"Now nobody else can come," he says. "Because it is taken."'];
const DINNERTALK = ['wan', 'Eat. There is more. There is always more, that is how you know that it is a dinner.\nYou are thinner than when you came. No, do not argue. Eat.', ['Eat']];
const DINNERGIFT = [['Put something on the table', 'What did you bring?'], ['"I brought nothing."', '"You brought your feet over the snow," says Granny Joy. "That is the longest way to bring anything."']];
const GIFTSAID = { love: 'She does not say anything. She puts it in the middle of the table, and she moves the soup to make room for it.', dish: '"You cooked," says Granny Joy. She tastes it. She looks at you. "Who taught you that?" It was her, and she knows it.', flower: 'Finn gets a glass of water for it at once, and spills half of it on the way.', other: '"Oh," says Granny Joy. "How practical." She means it. She puts it on the shelf where the good things are.' };
const ROOMLOOK = { stove: 'A stove with six places. All six are taken.', chair: 'It rocks a little by itself. The cushion is still warm.', herbs: 'Mint, ginger, and one that she calls "that one".', loft: 'The ladder is dusty. The slide is not.', stars: 'You look through it. The moon has holes in it. Finn was right.', bugs: 'Nineteen glass boxes. One of them is open. Do not think about it.' };
const FARMSIGN = 'Finn is painting a new sign for the gate. "What is it called now?" he asks. "It has to be your name. Or a good name."';
const PLATESAY = 'Three plates are drying next to the sink. One of them has your name on it.';
const STAIRSAY = { quiet: 'The third step. It does not make a sound. Miles tried it forty times.', creak: 'Creak. Upstairs somebody calls: "WHO IS THERE?"' };
