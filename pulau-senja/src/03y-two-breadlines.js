// ---------- Banana Creek 2: every word of the ghost who bakes. What happens is in 14z-two-sheet.js ----------
const GHOSTNAME = 'THE GHOST';
const GHOSTMAIL = [ // the threats get worse and worse at being threats
  'TO THE NEW POLITICIAN.\nI KNOW who you are. I know where you SLEEP. In the cabin. It creaks.\nYou have walked past my HOUSE. Whoever walks past my house must bring OFFERINGS, or they will SUFFER.\nBring me FLOUR. Bring me EGGS, six of them, and not in your pocket. Bring me MILK, if it is fresh.\nThere is a key in this letter. Do not ask why a ghost has a key.\nTHE GHOST (of the old house, at the edge of the forest)',
  'YOU AGAIN.\nThe flour was not bad. I mean: the flour SCREAMED.\nNow bring me HONEY, or your toes will be COLD. Bring me two PUMPKINS, or you will hear a NOISE.\nBring me JAM. Strawberry. It is for a very old and very terrible RITUAL. It does not matter if there are pips in it.',
  'MORTAL.\nNobody has ever brought all of it before. So now I have to be EXTRA frightening.\nBring me WOOD, the dry sort. Bring me a WARM BLANKET. It is for a CURSE.\nBring me MANDARINS, or something bad will happen. I have not decided what. I am busy.',
  'This is the LAST letter.\nBring me one more thing. I do not mind what. Something that YOU like to eat. It is not for a curse.\nCome after SIX, when it is dark. It is more frightening then.\nP.S. Wipe your feet.',
];
const GHOSTBACK = 'YOU.\nI have WAITED. All winter. All SPRING. All SUMMER. I said that you would SUFFER, and then it got warm, and I let the oven go out.\nIt is lit again. Now. Where were we.\n#';
const GHOSTASK = ['Bring me FLOUR and EGGS and MILK.', 'Bring me HONEY and PUMPKINS and JAM. Strawberry.', 'Bring me WOOD and a WARM BLANKET and MANDARINS.', 'Bring me something that YOU like to eat. After six.'];
const GHOSTWANTS = [[['wheat_flour', 4], ['egg', 6], ['cow_milk', 2]], [['honey', 3], ['pumpkin', 2], ['strawberry_jam', 1]], [['wood', 40], ['wool_cloth', 1], ['mandarin', 4]]];
const GHOSTNOTE = ['A note is pinned to the cloth: "PUT IT IN THE BOWLS. DO NOT TOUCH THE CANDLES. THEY ARE HOT."', 'The note is new: "STILL HUNGRY. FOR SOULS. AND JAM."', 'The note is new: "THE BLANKET SHOULD BE SOFT. FOR THE CURSE."', 'The note is new: "AFTER SIX, I SAID. I AM NOT READY."'];
const GHOSTNOISE = ['Upstairs, something says "Ooooh". It sounds a little like somebody who has read how to do it.', 'A chain rattles upstairs. It could also be a set of measuring spoons.', 'A cold hand touches your neck. No. It was the tap.', 'Something upstairs says "Thank y... BEWARE!"', 'There are steps above you. They go to a cupboard, and back.'];
const GHOSTFULL = ['All three bowls are full. Upstairs, something drops a spoon.', 'The bowls are full again. Somebody upstairs is humming, and then remembers not to.', 'Wood, a blanket and mandarins. For a moment it is so quiet that you can hear somebody trying not to cry.'];
const HOUSELOOK = { // what is in the room before you know, and after
  oven: ['The bricks are warm. You always thought that ghosts were supposed to be cold.', 'It has your name on the inside of the door, where it is warm.'],
  rack: ['Loaves, in a very straight line. One of them is black. It lies there as if it had been burned with care.', 'Nine loaves. One is for the birds.'],
  floor: ['There are footprints in the flour. They are small, and they wear house shoes.', 'Two sorts of footprints in the flour now.'],
};
// ---- outside
const HOUSESHUT = ['It is locked, and it is dark. The doormat is very clean.', 'Locked. It does not look as if anybody has lived here for a long time. It does smell a bit like toast.'];
const SILLSAY = 'A loaf lies on the window sill, as black as a boot. The birds seem to think that it is for them.';
// ---- the man with a tree has talked about it since the first day
const OTTOWIFE = {
  0: ['I have a wife, you know. I am nearly sure of it.', 'My wife burns the first loaf on purpose. For the birds. You do not make up a thing like that.'],
  1: ['She laughs when the dough is too wet. I can hear it. I cannot see who is laughing.', 'We had wheels. I remember wheels. And a bell, for when the bread was ready.'],
  2: ['There is a ghost in that old house. Everybody knows that. No, thank you. I stand at the edge of the forest, and that is near enough.', 'It smells of my wife over there. That is a stupid thing to say about a haunted house.', 'She always said, if we lose each other, we wait at the... And then it stops. It always stops there.'],
  3: ['She has cold feet in the winter. That is the whole thing that I know about her today.', 'I would know her bread. In the dark, I would know it.'],
};
const GHOSTTALK = { // what the village says about the house, in the autumn, once each
  aiman: 'There is a ghost in the old house. I left her a biscuit. The next day the plate was WASHED.', lampu: 'I do not light a lamp near the old house. I went once. Something in there sneezed, and it said "excuse me" to itself.',
  suri: 'Ghosts do not need chimneys. I have looked it up.', rimba: 'That house was empty when I was a boy. It is not empty now. The mice have got fat.', barnaby: 'There is no ghost. I have signed a paper about it. If you see it, please tell it.',
  rosnah: 'Somebody out there bakes better than I do. I can smell it when the wind is right. I am not frightened, I am jealous.', harun: 'In my time ghosts wanted gold. Yours wants butter? Then I would look at that one more closely.', wan: 'Write back to her, my dear. If somebody writes in letters that big, they are lonely.',
  siti: 'I know everybody who buys flour from me, except one. That one pays with coins that smell of smoke.', kasim: 'Two of my cats go there at night. They come back with butter on them. Tell your ghost that I said thank you.', anjali: 'Hauntings are nearly always a kettle. Go and see. Take a scarf.',
};
// ---- caught
const CAUGHTIN = ['There is a woman standing at the oven. She has flour up to her elbows, and she is singing to a loaf.\nShe is about as see-through as a door.', 'She turns round. She looks at you. She looks at the bed sheet, which is hanging on a hook.', '"Oh," she says. "You are early. No. I am late."\nShe pulls the sheet over her head, back to front. "OOOOOH," says the sheet, and runs out of the door.'];
const CHASEBITS = ['Ooooh!', 'Beware!', 'Mind the root!', 'I am very old!', 'Go home, it is cold!', 'Oh, my knee.', 'You will suffer!', 'Have you eaten?'];
const CAUGHT = [
  [null, 'She sits down on a root, all at once. The sheet lifts up and down.\n"Seventy-one," says the sheet. "I am seventy-one, and I have just jumped over a log."'],
  ['nell', 'She takes the sheet off. She folds it. It is a very nice sheet.\n"Nell," she says. "I am not dead. I am a baker."'],
  ['nell', '"We had a wagon, my husband and I. One horse, one oven, and a different village every week. And then we saw this house, empty, with a good chimney, and we said: here. Here we stop."'],
  ['nell', '"We had one rule. If we ever lose each other, we wait at the house."\n"There was a storm that night, and the creek came over the bridge. The wagon went in with both of us. I came out on this side."'],
  ['nell', '"So I waited at the house. That was the rule. But it is not my house, and I was afraid that somebody would send me away before he came. Nobody sends away a ghost. They walk round you."'],
  ['nell', '"I only light the oven when it gets cold. I burn the first loaf, on purpose, for the birds. He always laughed at that."\n"Twelve autumns. And then you came, and you brought me jam."'],
  ['nell', 'She takes something out of her apron, wrapped in a cloth. It is still warm. She must have run with it the whole time.\n"If you ever meet him, give him this. He will know."'],
];
const NELLWAITS = ['"Have you met anybody?" she asks. She asks it to the oven.', '"The door is open now. I do not need the sheet. I still jump when it knocks."', '"He holds a loaf up to his ear before he cuts it. If you see a man who does that, do not let him walk away."'];
const NOTFORYOU = 'It is not for them. You know it as soon as you hold it out.';
// ---- one bite
const BITE = {
  before: 'Otto takes the loaf. He knocks on the bottom of it with one finger. He holds it up to his ear.\n"Who made this," he says. It is not really a question.',
  shots: ['He takes one bite. Then he does not chew for a long time.', 'There were wheels. There was a bell. There was somebody next to him who sang to the dough, and out of tune.', 'There was a storm, and the creek came over the bridge.', '"Nell," says Otto. "She is called Nell."', 'He has been afraid of that house for years. He runs all the way.', 'Nobody says anything for a while. Then Nell says, "You are late."', '"I know," says Otto. "I took the wrong side of the creek."\nBehind them something begins to burn. For once, nobody meant it to.'],
  after: 'They have asked nobody if they may stay. They have hung a sign on the door, and it says "Bread", and that seems to answer it.',
};
const BAKERSMAIL = 'Dear you,\nHe turns the loaves now. He turns them exactly on time.\nThere will be a loaf on your door handle every morning, for as long as we have flour. Do not argue. You have carried enough of it.\nCome in whenever you like. You do not need the key. Keep it anyway.\nNell and Otto';
const NELLAFTER = ['He asks me every evening what I am called. He knows it. He only likes to be told.', 'We have painted a wagon on the shelf. It is enough wagon for me.'];
const OTTOAFTER = ['I had a wife the whole time. She was four hundred steps away.', 'I sleep in a bed now. I still wake up at three, and somebody is already awake.', 'I used to say that I am quite good at being nobody. I have stopped practising.'];
const BIRDSAY = ['The birds come before you have even stood up again. One of them leaves you something. It must be how they pay.', 'They eat it all, and they shout about it.'];
