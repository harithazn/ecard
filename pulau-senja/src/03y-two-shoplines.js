// ---------- Banana Creek 2: the words of the shops. Every shop does one thing that no other shop does. What happens is in 14z-two-shops.js ----------
// ---- Bonnie: a cake with somebody's name on it. What is on top, and what they write back
const CAKEFOR = {
  harun: ['Forty candles, one for every year in the hall, and a very small marzipan chair.', 'I sat down next to it and we looked at each other for a while. Then I ate the chair.'],
  siti: ['A sugar shop with a sugar door. The door opens. Behind it is one real seed.', 'I have planted the seed. I am not telling you what I think it is. I am telling everybody else.'],
  jaya: ['Four layers, perfectly level. Bonnie borrowed his own ruler to do it.', 'I checked it. It is level. Nobody has ever made me something level.'],
  wan: ['Banana, with nothing on top, because she says that toppings are for people who are hiding something.', 'It needed two more minutes in the oven. I have eaten all of it. Finn had to be quick.'],
  aiman: ['A crab on top, with a tear made of sugar.', 'THE CRAB IS CRYING!!! I did not eat him. I ate everything around him.'],
  bala: ['Plain, and shaped like a boat. Written on the side: DO NOT MENTION IT.', 'I will not mention it.'],
  budi: ['A buffalo in brown sugar, with a very serious face.', 'Minister and I shared. She got the half with the face. She earned it.'],
  ravi: ['A receipt made of sugar paper. Total: nothing. Thank you, come again.', 'Usually I count who smiles at my food. Today I had to go and find a mirror.'],
  melur: ['Sugar petals, each one a different kind. No smell at all, on purpose.', 'Nobody ever makes me something that I can have all of. You did. I had all of it.'],
  rimba: ['Moss made out of green tea. There is a biscuit beetle under it.', 'I let the beetle go first. Then I remembered. He was very good.'],
  mei: ['Baked in her own pan, the one that she mended. Dark, with sparks of sugar.', 'I have looked at the edge with a glass. That is a clean edge. Tell Bonnie to come and work for me.'],
  nurul: ['Seven layers, like old ground. Something is buried in the fourth one.', 'It was a biscuit in the shape of a pot. I drew it, I gave it a number, and then I ate it. Do not tell the museum.'],
  anjali: ['A return ticket in icing. Valid until: whenever you like.', 'I have eaten the date. So now I suppose I have to stay.'],
  dewi: ['Woven. Real strips of dough, over and under. On the bottom, in tiny letters, a joke.', 'I turned it over before I cut it. I always look at the back. I have not laughed like that since spring.'],
  hana: ['A shiny green beetle on every slice.', 'I counted them first. Eight. Then seven. I have written down where they went.'],
  suri: ['Cut in advance into eight pieces of exactly the same size, with proof.', 'I weighed them. The difference is less than a crumb. Please send my respect to the baker.'],
  lani: ['Hollow in the middle. If you tap it, it says "tok".', 'I have put the "tok" in a jar. The rest I have put in me.'],
  rosnah: ['She has to bake it herself, and she knows it. She does it anyway, and she cries into the sieve.', 'Nobody orders me a cake. They think that I have cake. Thank you. I burned nothing.'],
  kasim: ['Eleven biscuit fish on top. Next to it, one plate, for him.', 'They ate the fish in the time it takes to say so. They left me the plate. That is progress.'],
  lampu: ['One big lantern of yellow sugar, with a real candle in it.', 'I ate it with the lamp off. All of it. In the dark. I wanted you to know.'],
  tukang: ['It turns. Nobody asked for it to turn.', 'It fell off the table at the fourth turn. I have found the mistake. The mistake was the table.'],
  laut: ['Salt on the edge, white on top, like the sea on a morning when it is thinking.', 'I put my ear on it. Nothing. Good. A cake should not gossip.'],
  tuah: ['No writing. Bonnie wanted to write FAMOUS on it, and then she thought better of it.', 'It was very quiet. I liked that most of all.'],
  teo: ['Eleven little flags, one for each place that he has been to. A twelfth without a name.', 'The goose ate the flag without a name. I take that as a sign to stay out of the twelfth place.'],
  kai: ['A wave, in blue sugar. The first one that this creek has ever had.', 'I stood in front of it for a long time. Then I took it from the left. Best ride in three years.'],
  barnaby: ['His own portrait. Bonnie made the chin a little smaller. She says that he will notice.', 'You made my chin smaller. You did it so kindly that I have cut it out and kept it.'],
  otto: ['It says NOBODY on it, the way it always does. But this time the word has been crossed out.', 'I read it twice. Then I went and washed my face. Thank you.'],
  nell: ['Slightly burned, on one side only. It took Bonnie four tries to burn it nicely.', 'That side was the best. We both said so. We nearly had a fight about it.'],
};
const CAKESAY = { ask: 'One oven, one cake a week. Tell me the name and I will do the rest. I walk it over myself in the morning.', busy: 'I am already thinking about one. One at a time, or I start putting salt in.', bday: 'And on the right day! ' };
// ---- Ravi: eat it at the counter
const RAVISEES = ['Ravi pretends to wipe the counter. He is watching your face. He writes something down.', 'Ravi puts the plate down and does not go away. "Well?" he says. He has a pencil ready.', '"Eat it hot," says Ravi. "I counted the steps from the pan to you. Seven. It is still hot at seven."', 'Ravi has given you the wobbly chair. He says that people who lean forward taste more.', 'You close your eyes at the second spoon. You hear a pencil.', '"In my old job," says Ravi, "nobody ever shut their eyes because of something that I did."'];
// ---- Jasmine: she cannot smell a flower, but she knows who it is for
const JASMINEKNOWS = ['She turns the # round twice. "This is not for you," she says. "I will tell you who it reminds me of." And she does.', '"A # is an answer," she says. "Somebody only has to ask." She tells you what she has seen people look at.', 'She puts the # behind her ear. "People come in here and talk to the flowers. They forget that I am standing behind them."'];
const JASMINETHREAD = ['She takes the five flowers and does not ask who it is for. "You have gone red," she says, and ties the knot twice.', '"Five," says Jasmine, and threads them without looking. "Four is for a hospital. Six is showing off. Five is the one that means it."', 'She holds it up, pulls out one flower, and puts it back the other way round. "Now it looks as if you made it," she says. "That is better."'];
const JASMINEASK = 'Give me one flower, any flower, and I tell you something that somebody loves. People tell a florist everything.';
// ---- Dr. Anjali: wild plants for medicine
const ANJALISWAP = 'I have a diploma and an empty cupboard. Granny Joy has the plants in her head. Bring me four wild plants, any four, and take one bottle with you.';
// ---- Nora: her books stay in the house
const NORAREAD = 'No book leaves this room. Nora is friendly about it, but she is standing in front of the door. For every few finds that you put on show, she unlocks one more.';
// ---- Teo and the goose
const TEOCLOTH = { ask: 'There is something under the cloth. Teo does not say what. "Six hundred," he says. "For the cloth, too? No. The cloth is mine."', honk: 'The goose looks under the cloth, looks at you, and honks.', quiet: 'The goose looks under the cloth, looks at you, and says nothing at all.', rule: '"She is right four times out of five," says Teo. "I am right less often."', good: 'Teo bites his lip. "I knew it," he says. "I always sell the good one."', bad: 'The goose gives you a look. She did what she could.', gone: 'The cloth is flat now. Next time there will be something new under it.' };
// ---- Old Cog
const COGBENCH = 'Half price, because it nearly works. The noise is normal. If the noise stops, please tell me at once.';
// ---- the glasshouse
const GLASSSAY = ['Broken panes, and weeds that are very brave. The frame is still straight, though. Miles would call that a good sign.', 'You could mend it yourself. Inside, it is always the right season.', 'The last pane goes in with a click. Something in there has already started to grow.'];
Object.assign(ITEMS.sambal_in_ten_lessons, { n: 'Soup in Ten Lessons' }); ITEMS.a_year_of_rice.d = 'Crops next to open water never need watering. Reading it again gives Farming experience.'; ARTIFACTS.whale_song_stone.zone = 'mangrove'; ARTIFACTS.moon_dial.zone = 'jungle'; for (const k of ['whale_song_stone', 'moon_dial']) ITEMS[k].src = `Dig spots and treasure in ${MAPNAMES[ARTIFACTS[k].zone]}`;
for (const i of Object.values(ITEMS)) { if (/^Island Fig/.test(i.n)) i.n = i.n.slice(7); if (/island fig/.test(i.d)) i.d = i.d.replace('island fig', 'fig'); }
// ---- hats and charms that did the same as a tool. Now they do something of their own
{ const now = { golden_farmer_hat: [{ finecrop: 1 }, 'Whatever you pick comes out one step finer.'], fishers_bucket_hat: [{ quickbite: 1 }, 'Fish take you for one of them. They bite twice as soon.'], star_compass: [{ safe: 1, homeward: 1 }, 'If you fall in the caves you lose nothing, and the way back down starts where you fell.'], sapphire_diver_amulet: [{ chesty: 1 }, 'Twice as often there is a chest hanging on the line, next to the fish.'] };
  for (const id in now) if (Object.hasOwn(ITEMS, id)) { ITEMS[id].eff = now[id][0]; ITEMS[id].d = now[id][1]; } }
// ---- words that still belonged to the first game
{ const say = { koi: 'Somebody let it go, years ago, and it has done well.', mist_wisp_moth: 'Seen around Greenveil Forest, after dark, when it is cold.', hardwood: 'Dense heartwood from old trees.', starmetal_ore: 'It fell. You can still feel it wanting to.', coconut_milk: 'Pressed from grated coconut. Half of the cooking here starts with it.', plastic_bottle: 'It will outlive all of us unless you recycle it.', farm_parang: 'A long farm knife. A wide swing that clears weeds and twigs three tiles across.', wool_shawl: 'Good on the mountain. Too warm anywhere else.', kampung_radio: 'One station, all of it good.', twin_gate: 'Set two of them anywhere. Step into one and out of the other.' }, name = { jungle_vine: 'Forest Vine', jungle_honey: 'Forest Honey', jungle_antidote: 'Forest Antidote', island_fruitcake: 'Fruitcake', island_high_tea: 'High Tea' };
  for (const id in say) if (Object.hasOwn(ITEMS, id)) { const it = ITEMS[id], tail = /( Place it (outdoors|in your house)\.)$/.exec(it.d || ''); it.d = say[id] + (tail ? tail[1] : ''); } for (const id in name) if (Object.hasOwn(ITEMS, id)) ITEMS[id].n = name[id]; }
