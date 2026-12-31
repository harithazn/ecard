// ---------- Banana Creek 2: every word of Gus, the tin box, his son, and the place where lost things go ----------
const GUSSHOUTS = ['Out of my creek!', 'There is nothing in there! Nothing!', 'That mud is private!', 'I can SEE you.', 'Go and be a politician somewhere dry!', 'You will wake the cats!'];
const TINFOUND = 'A tin box, and it is heavier than it looks. Somebody scratched three letters into the lid with a nail: DAD.';
const TINASK = 'You show the box. "That is not mine," they say, and they turn it over once, and give it back very carefully. "But there is one man in this village who shouts at everybody who goes near that creek. Did you never ask yourself why?"';
const TINSCENE = [ // who, what they say, the answers
  [null, 'Gus is telling a cat to go away. Then he sees what you have in your hands, and he stops in the middle of the word.', ['Hold it out']],
  ['kasim', '"Where did you get that," says Gus. Then: "No. I know where. Put it back."', ['It says DAD on the lid', 'Do you know what is in it?']],
  ['kasim', '"I do not. I have not known it for fourteen years. I am good at it."\nHe looks at his hands as if they belong to somebody else.', ['Open it with him']],
];
const TINSHOTS = [
  '"He was twenty," says Gus. "He wanted to see the city. I said: then go, and stay gone. I was very loud. I had been a ticket man for forty years, and I had never once been on the boat."',
  'He came back up from the landing, in all that rain, and he gave me a box. "Open it," he said. "Please."',
  '"I thought it was something to hurt me with. So I threw it in the creek, and I went inside, and I was right. I was right for the whole evening."',
  'There are two tickets in the box. One says NICO. The other one says DAD.',
  '"He did not want to go away from me," says Gus. "He wanted me to come."',
  'He sits down in the mud, just like that. The first cat comes. Then the others. Nobody has called them.',
];
const TINAFTER = 'It takes a while.\n"I can write a timetable," says Gus. "I cannot write this. You do it. You write speeches. This is the same, only true."';
const LETTERPICK = [ // what you write for him, and what he says about it
  ['How does it begin?', [['Nico. This is your father.', '"He knows who I am," says Gus. "That is the whole problem. Leave it in."'], ['Nico. I opened the box.', '"Fourteen years late," says Gus. "Write that too. No. Do not. He can count."'], ['Nico. The cats are asking about you.', '"They are not," says Gus. "Well. The old one is."']]],
  ['And then?', [['I was wrong. I have been wrong for fourteen years, and I got very good at it.', 'Gus reads it three times. He does not say that it is not true.'], ['I thought that it was only one ticket. I never looked.', '"That is the bit," says Gus. "That is the bit, there."'], ['I kept your chair. A cat sits on it. She can move.', '"She cannot," says Gus. "But I will ask her."']]],
  ['And the end?', [['The ticket is still good. I checked. Dad.', '"I did check," says Gus. "I know the man who made the rules. It was me."'], ['You do not have to answer. I would understand it. Dad.', '"I would complain," says Gus. "But I would understand it."'], ['Come home. Dad.', 'Gus does not say anything about that one. He folds it, and he does it badly.']]],
];
const LETTERSENT = 'Gus puts the letter into an envelope. He licks the stamp. He puts it on, takes it off, and puts it on again, straighter.\n"If you tell anybody, I will deny it," he says. "And I will deny the cats."';
const GUSWAITS = ['Has the post come? I am not asking. The cat is asking.', 'The post goes on Tuesdays and Fridays. It takes three days. I am only saying it because it is a fact.', 'I have swept the step. It was dirty. It had nothing to do with anything.', 'What if he has moved. What if he has a beard. Go away.', 'I washed the second cup. It is for the cat.', 'Forty years I told people when the boat comes in. Now nobody can tell me.'];
const SONNEWS = 'Somebody got off the early boat this morning, with one suitcase. He is standing at the edge of the village, and he does not go in.';
const SONTALK = [
  ['nico', '"Excuse me," he says. "I am looking for a house. It used to have no cats at all."', ['It has eleven now', 'You must be Nico']],
  ['nico', '"Eleven," he says. "He told me that he was allergic."\nHis coat moves. He puts his hand on it, and it stops.', ['Walk with him']],
];
const SONSHOTS = [
  'You walk through the village together. He asks what is new. You start with the storm, and you do not get far. He is looking at every door.',
  'He knocks. He used to have a key.',
  '"What," says Gus. And then he does not say anything else.',
  '"I found it on the road," says Nico. His coat has two ears.',
  '"Well," says Gus, after a long time. "Come in, then. You are letting the cats out."',
];
const SONAFTER = 'The door closes. Then it opens again, about as wide as a hand.\n"You too, politician," says Gus. "There are three chairs. I do not know why. There have always been three chairs."';
const TROUBLEMAIL = 'There are twelve cats now, and that is one too many. I have counted them twice.\n\nI am sending you Trouble. She is the one who looks at birds as if they owe her money. Let her sit where she wants. She will anyway. No bird will touch your fields.\n\nThe boy says that I should write "thank you". So. He says it.\n\nGus\n\nP.S. The boat goes again. Ring the bell by the creek. The first ticket is on the house, and every ticket after that too, because he will not let me charge you.';
const NICO = { n: 'Nico', r: 'Gus\'s son. He rows, his father sells the tickets' };
const NICOSAYS = {
  first: 'He has painted the name on the boat already: GUS & SON.\n"He wanted SON & GUS," says Nico. "No. He did not. He wanted no name at all. Then he went to buy the paint."',
  any: ['I was a waiter, then a painter, then I sold umbrellas. It rained for four years. I did very well.', 'He stamps every ticket twice. He says that it is the rule. I think he likes the sound.', 'I came back for one week. That was a while ago. Do not tell him that I noticed.', 'The kitten is called Ticket. He pretends that he does not know it.', 'He talks in his sleep. He says the timetable. The old one, with all the stops.', 'In the city I had a window. You could see eleven other windows. Here I have a creek.', 'I asked him why he never moved the box, all that time. He said that he did not know that it could be moved.', 'Forty years he sold tickets, and he had never sat in the boat. Now he complains about the bench. He sits on it every evening.'],
  0: ['Hold on in the bend. After all that rain the creek thinks that it is a river.'], 1: ['Too low. The boat is sitting in the mud, and he has written a sign: DELAYED. It does not say until when.', 'In summer I mend things. It is a very quiet boat company.'], 2: ['Leaves in the water, all the way. It is like rowing over a carpet.'], 3: ['He gives everybody a blanket. Then he stands on the landing and shouts that they should give it back.'],
};
const GUSAFTER = ['The boy snores. I had forgotten that. It is terrible. I lie awake and listen to it.', 'He burned the rice. I ate it. Do not tell him that I noticed.', 'Twelve cats. I said eleven, and not one more. Look at me.', 'I went on the boat. It is wet.', 'He told me about the city. The whole evening. I had fourteen years of questions, and I asked him about the weather.', 'I still have the two tickets. They are on the wall. They are not for sale.'];
const GUSBAD = ['Do not shout at people near the creek? Who said that. I never shouted.'];
const DELAYED = 'A sign hangs on the bell: "DELAYED." Under it, in another hand: "By summer." Under that, in the first hand: "I KNOW."', NOSTOP = 'The bell rings. It is after nine, and somebody shouts from very far away that people are asleep.';
// ---- the summer after: a door
const DOORNEWS = 'The creek has never been this low. Nico walked all the way up to the top of it, and he came back very quiet. "There is something standing there," he says.';
const DOORGUS = 'My boy always said that there is a door up there. Since he was four. I told him not to talk nonsense.\nGo and look. I am not going. I am asking you to go.';
const DOORNICO = 'I saw it when I was four, and when I was nine. I put a letter under it once. It said: what are you?\nI got an answer. It said: LATE.';
const DOORFIRST = 'It is a door. There is no wall. It stands in the mud at the top of the creek, and it is dry, and somebody is humming on the other side of it.';
const DOORSHUT = 'It is gone. There is only a dry square in the mud, just as big as a door.';
const ODDNAME = 'Odd';
const ODDFIRST = [
  ['odd', '"Oh!" says somebody. "You are not lost at all."\nShe is about as tall as Finn, and she wears three hats, one on top of the other. She walks round you once, to make sure.', ['Where am I?']],
  ['odd', '"Under the creek. Everything that falls in comes here in the end. Everything that you put down for just a moment. It is a lot of socks."\nShe holds out her hand. "I am Odd. I had a brother, he was called Even. I put him down somewhere."', ['I am sorry', 'Are you the finder?']],
  ['odd', '"I am the keeper. If it was found, it would not be here." She points at the table. "Those four have been here too long. They want to go. I only take the old coins out of the mud. It was theirs before it was mine."', ['Look at the table']],
];
const ODDSAYS = ['You again. Good. I had put you down somewhere, and I could not remember where.', 'I have nine hundred and four left shoes. People think that they lose the right one. They never do.', 'The keys do not open anything any more. They only like to hang together.', 'Listen. That is the creek, up there. When it rains, I put out a bucket, out of politeness.', 'Somebody once lost his temper here. I keep it in a jar. It is quite small when you look at it.', 'A letter came under my door, a long time ago, from a very small person. Did he grow up? They do that when you put them down.', 'If you meet somebody with three hats, and none of them is on straight, that is him. That is Even.', 'You can look round. Take what belongs to somebody. I would never know who.'];
const ODDSHOP = 'Four things, and only until the rain comes. Next summer there are others.';
const ODDBYE = '"The rain is coming," says Odd. "Off you go. Do not leave anything here. I mean it. I have no room."';
const PILELOOK = { lostpile0: 'Left shoes. Hundreds of them. Somebody has sorted them by how much they miss the other one.', lostpile1: 'Umbrellas. All of them are open, which is very bad luck, and nobody here has noticed.', lostpile2: 'Keys, in a heap. A few of them turn when you are not looking.', keytree: 'A tree without leaves. It has keys instead. When you walk past, it sounds like somebody coming home.', sockline: 'Odd socks. Every sock in the world that is missing is on this line, or it has been.', suitcases: 'Five suitcases. There is a label on the top one: IF FOUND, PLEASE DO NOT TELL MY MOTHER.', lostclock: 'It is ten past something. This is where the time went.', lightjar: 'Buttons, marbles, and a few ends of sentences. It hums.', umbrlamp: 'An umbrella the wrong way up. It has caught some light, and nobody told it that this does not work.' };
// what lies in the piles and belongs to somebody whom you know. Three every summer: [who, which pile, what it is, what you see, what they say when they get it back]
const LOSTTHINGS = [
  ['aiman', 0, 'A small left boot', 'A small boot, with FINN in it, and a frog. The frog is alive and does not want to be disturbed.', 'MY BOOT! It went off the roof in the wind! I looked for it for a YEAR. Is there still a frog in it? There was a frog in it.'],
  ['lampu', 2, 'A lamp key', 'A brass key with a number on it: 14.', 'Fourteen? But I light thirteen lamps. There are thirteen. I have always counted ...\nI do not want to know. Yes, I do. Will you walk up there with me? Not today. Not in the dark.'],
  ['nurul', 1, 'A purple umbrella', 'A purple umbrella with a museum number on it. Somebody has put it into the collection.', 'Number 31! I wrote a report about it. I accused a goat.\nI will have to write another report. I will have to write to the goat.'],
  ['barnaby', 0, 'A very good left shoe', 'A very good shoe. A speech has been folded up in it, to make it fit.', 'My speaking shoe! I have stood on one leg at every speech since then. People thought that it was dignity.\nYou have not read what was in it? You have. Well. It was a draft.'],
  ['jaya', 0, 'A left work boot', 'A work boot with a chisel in it. There is sawdust in the laces.', 'So that is where it went. I have been wearing two right ones for four years. I thought that my foot had grown strange.'],
  ['rosnah', 1, 'A paper umbrella', 'A paper umbrella as big as your thumb. There is icing on the handle.', 'From the anniversary cake! The whole creek was full of icing that day. I cried, and then I ate the bridge. The one on the cake. It was marzipan.'],
  ['harun', 2, 'A tiny silver key', 'A very small silver key. It is for something that you wind up.', 'He takes it, and goes in, and does not come back for a while. Then you hear a music box. It plays four notes, and stops, and he winds it up again.\n"She used to hum the rest," he says.'],
  ['ravi', 1, 'A black umbrella', 'A big black umbrella. There is a note on it: BACK IN FIVE MINUTES.', 'Oh, that is the best customer I ever had. He went out for five minutes, nine years ago. I have kept his soup.\nNot the same soup.'],
  ['bala', 2, 'A rusty key', 'A rusty key on a cork. The cork says BOAT HOUSE.', 'Hah. I broke that door down with my shoulder. My shoulder still talks about it. And now the sea gives me the key.\nIt was the creek? Same family.'],
];
const PILEFREE = 'Nothing in there belongs to anybody whom you know. That is the sad part of it.', LOSTTAKE = 'You put it in your pocket. Give it back when you see them.';
// three letters that fell into the creek. Odd sells one every summer, for one coin: [for whom, what it is, what is in it, what they say]
const LOSTPOST = [
  ['kasim', 'A postcard with a wet corner', 'FATHER, BANANA CREEK, it says, and nothing else.\n"Dad. It is raining here. I sell umbrellas now. I am quite good at it. You do not have to answer. N."\nThe stamp is eleven years old.', 'Gus reads it. He turns it over, and reads the stamp.\n"He wrote," he says. "He wrote, and it was the POST." He goes in, and you can hear him read it out loud, to everybody who has a tail.'],
  ['tukang', 'A big brown envelope', 'Plans for a machine that finds things. Somebody stamped them forty years ago: REFUSED. REASON: LOST IN THE POST.', 'HA! I knew it! They did not refuse it. They lost it. No, wait. They refused it because they lost it.\nThat is the best reason that I have ever had. I will hang it up.'],
  ['nell', 'One page of a recipe', '"OUR BREAD. Step one: do not listen to Nell. Step two: Nell was right, listen to Nell."', 'She laughs until she has to sit down on a sack of flour.\n"Step three was in the oven," she says. "That is why nobody knows how it ends."'],
];
const NICOTODAY = 'The boat company opens tomorrow. We are still looking for the paint.';
const TROUBLESAYS = ['Trouble looks at you as if you owe her money.', 'Trouble lets you do that twice. The third time she only looks at your hand.', 'A bird looks at your field, sees Trouble, and remembers that it has to be somewhere else.', 'Trouble is lying on the only plant that has no thorns. She has tried all of them.'];
