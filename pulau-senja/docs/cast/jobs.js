// what they do for the player, and in the story. level 3 must have, 2 useful, 1 nothing yet | idea for a job when they have none
const G={
harun:[3,'You buy your animals at his Village Hall.'],siti:[3,'Sells your seeds. Hers is the first shop you use.'],jaya:[3,'Builds everything: houses, barns, your bigger home. Sells furniture too.'],
wan:[2,'Helps you bring back the henhouse, and teaches you recipes.'],aiman:[1,'Races you at the Coconut Scramble. That is all.','He leads the treasure hunts and digs with you.'],
anjali:[2,'Sells medicine at the clinic, and teaches you recipes.'],mei:[3,'Makes every tool better. Without her you stay with a basic axe.'],ravi:[2,'Sells hot meals and teaches you recipes. Takes over Kenji\'s fish counter.'],
nurul:[2,'Runs the museum, where you bring the things you find.'],dewi:[2,'Sells hats and cloth.'],lani:[1,'No job in the game today.','She plays at every festival, and writes the song for the night the light comes back.'],
hana:[1,'No job in the game today.','She pays you for bugs you have never caught before.'],budi:[2,'Helps you bring back the barn, and gives you a buffalo to ride.'],melur:[2,'Sells flowers. Takes over Violet\'s perfume.'],
suri:[1,'No job in the game today.','She gives you a small science job each week.'],lampu:[1,'Lights the street lamps every night. You do not get anything from him.'],tukang:[2,'Helps you bring back the shed where crops become better goods.'],
bala:[3,'His boat is the only way to the far islands. Sells bait too.'],rimba:[2,'Trades you gifts for the white pearls you find.'],salmah:[1,'You cannot buy anything from her.'],
lim:[1,'No job in the game today.','He opens the locked chests that nobody else can.'],dollah:[2,'Takes over Rocky\'s gym, where you train to fight better.'],rosnah:[2,'Sells cakes and recipes, and helps you bring back the dairy.'],
priya:[2,'Sells special seeds and machine parts.'],nadia:[1,'No job in the game today.','She prints the news each week, and you are in it.'],laut:[1,'No job in the game today.'],mutiara:[1,'No job in the game today.','She dives for things you dropped in the sea.'],
kumbang:[2,'Sells forbidden seeds, but only after seven at night.'],seri:[2,'Sells tea, recipes and things from the hills.'],langit:[1,'No job in the game today.','She tells you tomorrow\'s weather and luck.'],
rimau:[1,'No job in the game today.','She takes you into the deep jungle at night.'],sarnai:[1,'No job in the game today.','Her falcon finds buried treasure for you.'],zolzaya:[1,'No job in the game today.','She finds hidden places by feeling the ground.'],tuah:[1,'No job in the game today.','He teaches you fighting moves.']};
// their part in the lighthouse mystery, only for people who are in it
const S={
harun:'He told everyone it was a storm. He knew it was not.',jaya:'He builds the legs of the oil rig, in the sea he is afraid of, and finds the ship\'s doors under the houses.',wan:'She saw a man run past with no shoes on. She also knows the second verse of the old song.',
anjali:'She finds oil in the mangroves and cleans it up with you.',mei:'She makes the valve that closes the old well.',nurul:'She finds the page somebody cut from the newspaper.',hana:'She works out where the oil comes from.',suri:'She draws the giant thing that saved the boats.',
lampu:'He was nine, and he saw the light go out. In the end he lights it again with you.',tukang:'He knows why your clock stops at fourteen past seven, and he repairs the lost lamp.',bala:'He pulls up the first piece of the lost ship.',rimba:'He signed the wrong paper forty years ago, and he is the one who talks to the naga.',
salmah:'She has the ledger that shows one ship never arrived. She lets the whole island vote.',dollah:'He speaks for the workers when the island votes.',priya:'She tells you what the black water is.',nadia:'She finds out who hid the story.',
laut:'He was the lookout on the lost ship. He has been angry at your family for forty years.',mutiara:'She finds the lost ship, forty metres down, with its lamp still burning.',zolzaya:'She feels something beating under the dead land. That is how you find the old well.',
omar:'',tempang:'',intan:'',bayu:''};
// the people who join somebody else: what they do today
const W={
felix:'Knows the secret of your clock.',sofea:'Lets the island vote about the oil.',kabut:'The judge who signed the wrong paper.',jai:'Builds the water village and the legs of the oil rig.',hakim:'Builds the port and the deck of the oil rig.',
temuri:'Finds the empty boots and the empty ship.',cempaka:'Cleans the oil from the mangroves.',elok:'Runs the library, and finds the cut page. The library can be a shelf with a money tin.',puteh:'Knows the second verse of the old song.',
tariq:'Sells seeds on Ember Isle, and knows the evening wind.',melati:'Remembers the name of the lost ship.',pari:'Draws the giant thing that saved the boats.',hantu:'Tells you that the naga comes at night.',
kenji:'Runs the raw fish counter.',anis:'Runs the perfume shop.',bunga:'Runs the floating market. It can be a stall with a money tin.',wira:'Runs the gym.',nenas:'Helps you bring back the pickle house.',jati:'Builds in the hills.',inara:'Sings at the theatre some nights.'};
module.exports={G,S,W};
