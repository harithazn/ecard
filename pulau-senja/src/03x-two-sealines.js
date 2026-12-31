// ---------- Banana Creek 2: everything that is said in Captain Bala's story (docs/CAPTAIN-BALA.md and docs/seasons/AUTUMN.md are locked) ----------
const SEAHINT = { // what he lets slip between spring and autumn, once you have mended the boat with him
  0: ['There is a house out there. On the sea. Mine. It leaks. Do not ask.', 'You held that plank straight. Most people hold it like a baby.'],
  1: ['The house out there needs a new wall. It has needed one for eleven years. I am thinking about it.', 'In summer nobody wants to hear about winter. I do. Quietly.'],
  2: ['When it gets cold the salmon come past my house. Salmon do not knock.', 'One bunk. One stove. One man. It is a good number.', 'I have started to count my nails. You need a lot of nails for a wall. You also need hands.'],
};
const HANDSNOTE = 'Need hands. Not friends. Hands.\n30 wood. 20 plant fiber, for rope. My boat, on the beach.\nI leave when autumn is over. I do not wait.\nBala', HATNOTE = 'First day of winter. Six in the morning. I come to you.\nBring a hat.\nBala';
const HANDSTALK = [ // the village mentions it while there is still time. One of these to a person, and only once
  'Captain Bala asked me how you spell "hands". I think that was about you.', 'Have you been down to the beach? He is counting. Out loud. It frightens the gulls.', 'He bought two hats. He only has one head. I have checked.',
  'If you mean to help the Captain, help him now. He leaves with the last day of autumn, and he has never in his life been late.', 'Thirty pieces of wood and some rope. That is nearly a love letter, from him.', 'He told me it does not matter if you come. He told me four times.'];
const COUNTDOWN = n => n > 1 ? `${n} days. Then I leave.` : 'Today. Then I leave.';
const GUILT = { // if you were not there. Every one of these is said once in a whole life, and never again
  harun: 'So I heard that you did not help Bala. I was not going to mention it. There, I have mentioned it.\nGo and sit with him in the evening. He is on the beach after dark. He will not talk. Stay anyway.',
  siti: 'I sold the Captain thirty nails, and he said, "One man\'s nails." I have been thinking about you ever since, dear.\nTake him something hot. After six, on the beach.',
  jaya: 'He did that wall alone. I have seen it. It looks like something a goat would build, if you made the goat angry.\nHe likes king crab. Everybody can be repaired. Start with soup.',
  wan: 'I am not angry with you about Bala. I am only cutting these onions very loudly.\nNext year, my darling. And until then, be nice to him where he can see it.',
  aiman: 'Did you forget Captain Bala? I forgot my shoes once. It was the same week, so maybe it was a forgetting week.\nYou could look for shells. That is what I do when I have done something.',
  budi: 'Minister heard that you did not go out with the Captain. He turned round and showed me his other end. He is a very moral animal.\nHe forgives you if you stay for breakfast. Most people do.',
  ravi: 'A table for one, he said. I had put out two plates. I washed the clean one, just to have something to do.\nWinter is long. Come and eat with people. It counts as an apology to everybody.',
  melur: 'I would have told you, but he told me not to tell you, and then I told everybody except you.\nPick him some flowers. No, wait. He hates flowers. Pick me some flowers.',
  rimba: 'The sea asked where you were. I said that you were busy. The sea does not know what busy is.\nWalk in the snow. There are still roots, for somebody who bends down.',
  mei: 'I made two hooks for the wall out there. One for his coat. I still have the other one. It is a very small hook to feel so guilty about.\nThe caves are warm. If you cannot work at sea, work under the ground.',
  nurul: 'I have an empty page in the book about this winter. I had already written your name at the top. In ink.\nBring me something old instead. I will turn the page the other way round.',
  anjali: 'He came in with a blue thumb. A hammer. He was holding the nail himself, you see. Usually somebody else does that.\nHe is healing. So will you. Talk to him in the evening.',
  dewi: 'He asked if I could make one glove. Only one. I gave him two, and he looked at the second one for a long time.\nMake something for somebody this winter. It helps. I know what I am talking about.',
  hana: 'I heard. It is fine. Bears also sleep through the important part of the year, and I like bears.\nThere is not much growing now, but under the big trees there is always something.',
  suri: 'My teacher says that everybody gets a second chance, except with scissors.\nIt was not scissors, was it? Then it is fine.',
  lani: 'He had ice cream before he left. In that cold. He ordered two and ate both, and he did not look as if he was enjoying the second one.\nYou can fish from the beach. The good ones are still there. He is there after six.',
  rosnah: 'He always buys one loaf. This year he bought two, and he brought one back. It had not been touched. I am not saying anything. I only sell bread.\nTake him one. Tell him that it was a mistake in the shop.',
  kasim: 'You did not go? Ah. I did not go somewhere once.\nIt does not get smaller if you leave it alone. Go down to the beach after dark and stand next to him. That is all that it takes.',
  lampu: 'I saw his light go out over the water. Just the one. I waved for both of us, but it was dark, so I do not think that it counted.\nHe is back at the pier in the evening. I would go with you, but it is dark there.',
  tukang: 'A clock with one hand still works, you know. It only cannot tell you when. That is Bala this winter.\nHe will be at it again next year. Be on time. I can lend you a clock.',
  laut: 'The tide comes twice a day. Bala comes once a year. You missed the slower one.\nNever mind. There are oysters in the mud every morning, and they do not hold it against you.',
  tuah: 'In my day we also let people down. We only had to walk further to do it.\nThe mountain is quiet now. Dig a bit. Think a bit. Go and see him.',
  teo: 'I offered him a helper made of tin. Ninety coins. He said that he had been hoping for one made of person.\nBuy something nice for him. I do not even mean from me. That is how serious I am.',
  kai: 'Oof, yeah, the boat thing. I missed a wave like that once. I think about that wave every day.\nThere is always another one, though. Next autumn. And he is on the beach in the evenings, so.',
  barnaby: 'I understand that you did not help our Captain! I did not either! I sent a card!\nIt had my face on it. He sent it back. I believe that you still have a better chance than I do.',
  otto: 'You were not there. I know about that. I was not there for eleven years.\nYou have it easier. He is only on the beach.',
};
const FAIRY = {
  hi: 'Oh good, you are asleep. I never know how to start when people are awake.\nI am the winter one. There are four of us. I got the cold one, because I was late when they were handed out.',
  ask: 'I have been watching you with people. Not in a strange way. From a tree.\nYou are good to them. That is a lot rarer than snow, and I would know. So, you get a second chance.\nDo you wish that you had helped Captain Bala?',
  no1: 'Are you sure? It will be a very boring winter.', no2: 'But it is great fun out there! There is so much to do! There are crabs!', no3: 'Well. That was three, and three is a real no. I have to write it down.\nIt is a good, quiet winter, too. Wrap up warm. I mean it.',
  yes: 'Ha! I knew it. I mean, I hoped it. We are not allowed to know things.\nSleep. I still have to visit him, and he snores.',
};
const FETCHED = '"I dreamed that I forgot something at home," says Captain Bala. He is standing at your door. He does not look as if he knows why.\n"I think it was you. Get in the boat."', FETCHED5 = 'It is six in the morning, and it is still dark. Captain Bala is standing at your door. There is ice in his beard.\n"You are late," he says. "It is six." He looks at your head. "Hat. Good. Get in the boat."';
const SEAFIRST = [
  'This is it. Do not say that it is nice. It is dry. That is better.',
  'Those are the pens. Salmon. Small ones go in, and somebody feeds them every day. That is you. After four days they are not small any more.\nLift the net when the swell lifts it. Not before. You cannot lift the sea. You have to let it do that itself.',
  'Eight buoys, four cages. King crabs. They walk. Every night a bit further round, always the same way, and never the way that you think. What came up is on the slate. Read the slate.',
  'There is a bunk. When the wind comes up in the evening, nobody goes home. I mean that. I am not going out twice.\nThe small boat is for the pots. You can work here in the winter. I sell what you leave on the deck, or you take it home. I do not care. Good.'];
const NOTYOURS = 'It is a sea chest with a big old lock. There are names cut into the wood, very small.\n"That is only for family," says Captain Bala. He has not turned round.';
const CHESTTALK = [
  ['bala', 'Sit down. No. Stand. I also stand.\nEverybody thinks I come out here for the fish. I do not even like fish.'],
  ['bala', 'My father went out in a storm. I was twenty-three. They found an oar. That is not a father, that is an oar.\nSo I built this. From here you can see everything that comes in. He would come in from there. I know what the boat looks like. I would see it.\nThat is all. It has been thirty-one winters.'],
  ['bala', 'Here. The key. It is his chest, and this is his rowing boat, the small one. He built it for the days when he did not want to talk to anybody. You can take it. You go where you like now, whenever you like.\nIt pulls a bit to the left. So did he.'],
  ['bala', 'And there is the wall. His father. Him. Me. There is room below that.\nThis is the knife. Your turn.'],
];
const CARVED = n => `The wood is so old that it is nearly stone. It takes you a while.\nSAMUDRA, it says there. BALA. And now, a little crooked: ${n.toUpperCase()}.\nCaptain Bala reads it twice. "It is crooked," he says. Then he goes out to look at the sea, and he stays out there for quite a long time.`;
const GHOST = {
  one: ['You can see me. Hm. He never can. I stand right next to him, every winter. He says "cold tonight," and he pulls his collar up.',
    'I am Samudra. I am his father, and I am dead. I say it so that somebody has said it. It is not so bad. My back has stopped.',
    'He is waiting for a boat. There is no boat. He is fifty-four, and he has spent it looking out of a window.\nTell him that I am dead, and that I am at peace. Tell him to stop looking. He should live a bit. He should be rude to more people.',
    'He will not take your word for it. He did not take mine when I was alive. Row over to the light. The big one, where they drill. He thinks that they are bad people.\nAsk them about me.'],
  two: ['It is you again. Good. And he is in there, at the window again. Not good.',
    'I am not somebody who begs. My wife could have told you that. Well. I am begging.\nPlease. He is my boy. He has grey in his beard, and he is still standing there like a boy who has been told to wait.',
    'You have been to the light, or you will go. There are letters. They are his. Give them to him, or tell him. Only do not let him wait for me again next year.'],
  kept: 'He is still at the window. You have the letters. I can hear them in your bag. Paper makes a noise when it is meant for somebody.',
  peace: 'He came out here tonight, and he said "Good night, Father." To the water, but I was standing quite near.\nI can go now. I only wanted to see who it was that did it. Crooked name. Good hands.',
};
const CREW = { // the people on the rig. They are only there, and nobody in the village knows them
  ingrid: { n: 'Ingrid', r: 'She runs the rig', lk: { skin: 'eeb890', hair: 'c4c0d0', hs: 'bob', shirt: 'e8702c', pants: '3a4a5e', out: 'coat', trim: 'ffd05a', f: 1, shoe: '4a3a34' } },
  tobias: { n: 'Tobias', r: 'He cooks', lk: { skin: '8a5434', hair: '9a9aa4', hs: 'crop', shirt: 'fbf6ea', pants: '5a5468', apron: '3a7a9a', body: 'big', beard: 'b8b8c0', shoe: '3e2c2c' } },
  marisol: { n: 'Marisol', r: 'She listens to the radio', lk: { skin: 'c88a5c', hair: '8a8494', hs: 'curly', shirt: '3ab0a8', pants: '4a5a86', out: 'overalls', trim: 'c8483a', f: 1, shoe: '5a3a2a' } },
};
const CREWHI = {
  ingrid: ['A visitor! We have had this mat for thirty years, and nobody has ever wiped a foot on it. Please.', 'We drill, we eat, we sleep, we look at the water. If you see the flame from the shore, that is us, saying good night.', 'Somebody lives in that boat house. We wave. He waved back once. It was with an oar, and I think that it was not a wave.'],
  tobias: ['Sit, sit. There is soup. There is always soup. I cook for twelve, and nine of them are on a diet.', 'You smell of outside! I mean that as something nice.', 'The crab soup is not my recipe. An old friend taught me. He said mine tasted like a wet rope.'],
  marisol: ['On clear nights I can hear your village band. The donkey is the best one in it.', 'Static, static, weather, static, a man in a harbour who sings to his wife. I am never bored.', 'I called the boat house on the radio for years. "Hello, neighbour." Then he took his radio down.'],
};
const RIGTALK = [
  ['ingrid', 'Samudra.\nPlease, sit down. Tobias, take the pot off. Marisol. Come here a moment.'],
  ['ingrid', 'We pulled him out of the storm. He was holding on to half a boat, and he was telling the sea exactly what he thought of it. We got him warm. We thought that we would have him home by the end of the week.'],
  ['marisol', 'The radio was gone, and so was our boat. That winter took everything that floats. We tried. We tried with a raft and we tried with a fire. He tried to swim once, and I held on to his boots.\nBy the time that a ship came, his heart was not good any more. He would not have lived through the trip. He knew it before we did.'],
  ['tobias', 'He was with us for quite some time. He taught me the soup. He sat by that window there. From that window you can see a light, on the water, every winter. A boat house.\nHe knew who it was. He knew exactly who it was.'],
  ['ingrid', 'He died here, in his sleep, in a warm bed, with all of us in that small room. We rowed over afterwards. To tell his son. The son stood on the deck with an oar and shouted that we had poisoned the sea. It was not us. But you cannot say that to a man with an oar.'],
  ['marisol', 'So we kept these. He wrote one every week. They are all to Bala.\nWe should not be the ones to give them to him. I think that you should.'],
];
const RIGAFTER = {
  ingrid: { told: 'He was here! He did not come in. He sat in his boat, down there by the ladder, for an hour. Then he shouted "Thank you", very angrily, and rowed home. We are all still quite moved.', kept: 'You have the letters. It is yours to decide, and nobody here will ask you. But I look at his light in the evening, and then I look at mine.' },
  tobias: { told: 'He sent the soup back. With a note! "More pepper. My father always forgot the pepper." So that is the recipe now.', kept: 'There is one bowl too many every night. I keep doing it. You sit in it, so to speak.' },
  marisol: { told: 'He has put his radio up again. This morning it said: "Neighbour." Nothing else. I have written it on the wall.', kept: 'It is very quiet on that side of the water. Not the good quiet.' },
};
const WELLTEXT = 'What we take out of the ground here is thick and black, and there is far more of it than twelve people need. Take a drum with you. Give your machines a cup of it in the evening. They will work through the night like somebody who is in love.';
const TELLBALA = {
  ask: 'He is looking at the sea. He is always looking at the sea. The letters in your bag are heavier than they were this morning.',
  give: ['What is that.', 'That is his writing.', 'He always made the B like that. Like a fat man with a hat on.'],
  say: 'You tell him. All of it. The storm, and the fire, and the raft. The window. The soup. That they were kind to him. That he saw the light in this house, every winter, and that he knew who had lit it.\nCaptain Bala does not say anything for a long time.',
  end: '"He knew," says Captain Bala.\nHe reads the first letter. Then he folds it up again, exactly the way it was.\n"All right," he says. "I can stop now." And then, much later: "I do not know what else to do at a window." You stand there with him, and the two of you find out.',
};
const LETTER1 = 'Bala. They say that you will not get this for a while. That is all right, you never read anything I gave you anyway.\nI can see your light. It is crooked. You have hung it on the short nail. I told you about that nail.\nI am warm, and the soup is getting better. If I do not get home, then I was not lost, do you hear me? I was only somewhere else, and I was looking at you.\nEat something. Father';
const BALATOLD = ['I read one every Sunday. I am not going to run out until I am eighty. He wrote a lot, for a man who never talked.', 'I hung the lamp on the long nail.', 'I went to the rig. I sat in the boat. It was a good hour.', 'I looked at the sea today, and it was only the sea. Nice. Wet.', 'They did not do it, you know. The black water. I shouted at the wrong people for a long time. I have started to say sorry. I am at number four of twelve.'];
const BALAHOPES = ['There was a boat this morning, far out. It was not him. Next time.', 'I still hope that my father is out there somewhere. It is stupid. Pass me the rope.', 'He would be eighty-six. That is not so old, for a man who hates doctors.', 'I left the lamp on. In case.', 'You are quiet today. Good. I am also quiet.'];
const BALASEA = ['Feed them. They do not care what day it is.', 'You wait for the swell now. Good. In the first week you pulled like a man with a tooth.', 'Salmon in the morning, crab in the afternoon, wind at night. That is a day.', 'You snore. It is fine. The sea is louder.', 'That light over there. The rig. They poisoned the sea. I do not look at it. I am not looking at it now.'];
const BALARIG = ['I saw where you rowed. I am not saying anything. You smell of soup.', 'Over there again. Hm. Wipe your boots. No. It is nothing. Go to bed.'];
const BALASORRY = ['You are here. I am also here. That is all.', 'The wall is up. It is not a good wall. The fish do not mind.', 'I am out there all day, and here in the evening. Now you know where I am. You also did in autumn.', 'Next year I ask again. I do not ask three times in one year. I asked once.'];
