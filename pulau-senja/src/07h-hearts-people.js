// ---------- what each person cannot stand: two things, taken from who they are ----------
const HATES = {}; `harun cursed_coin,palm_bomb|siti soggy_newspaper,tin_can|rimba hardwood,palm_bomb|bala tangled_net,plastic_bottle|mei driftwood,cloudberry|jaya charcoal_block,palm_bomb|anjali deadly_nightshade,cursed_coin|ravi soggy_newspaper,steamed_rice|nurul palm_bomb,broken_flipflop|kai plastic_bottle,tangled_net|lani palm_bomb,tin_can|dewi plastic_bottle,spider_silk|hana venus_flytrap,bug_meal|budi ruby,diamond|wan tin_can,explorers_ration|melur deadly_nightshade,bug_meal|aiman bitter_gourd,bitter_gourd_soup|suri soggy_newspaper,lucky_coin|teo plastic_bottle,broken_flipflop|salmah tangled_net,barnacled_bottle|hakim termite_mushroom,driftwood|zara broken_flipflop,durian|omar durian,tangled_net|lim royal_seal,ship_bell|mimi spider_silk,broken_flipflop|nadia soggy_newspaper,royal_seal|felix soggy_newspaper,wild_pegaga|gemala beach_glass,tin_can|dollah spider_silk,cursed_coin|priya steamed_rice,wild_pegaga|baba explorers_ration,pho|inara lucky_coin,tin_can|raju soggy_newspaper,coconut_helmet|melati plastic_bottle,soggy_newspaper|kenji grilled_fish,chili_crab|siew broken_flipflop,tin_can|ujang ghost_wisp,cursed_coin|rosnah steamed_rice,sea_salt|tariq anchor_charm,soggy_newspaper|elok soggy_newspaper,jamu_tonic|gopal lucky_coin,storm_cell|wira garnet,tin_can|anis plastic_bottle,durian|kasim grilled_squid,marigold|yuki storm_cell,stone|halim lucky_coin,soggy_newspaper|sofea cursed_coin,tin_can|puteh explorers_ration,tin_can|faris royal_seal,trade_bead_string|laut plastic_bottle,tangled_net|mutiara plastic_bottle,white_pearl|jai sea_purslane,plastic_bottle|bunga plastic_bottle,wild_pegaga|hantu ghost_wisp,lucky_coin|dayang anchor_charm,broken_flipflop|sotong tangled_net,fish_trap|cempaka deadly_nightshade,plastic_bottle|bidin sardine,message_in_a_bottle|kumbang royal_seal,wild_pegaga|intan soggy_newspaper,cursed_coin|pari tangled_net,fish_head_curry|seri iced_coffee,plastic_bottle|jati charcoal_block,hardwood_beam|kabut tin_can,palm_bomb|orked deadly_nightshade,plastic_bottle|bayu stone,storm_cell|nenas mango_jam,strawberry_jam|langit bamboo_torch,floor_lamp|gading bone_shard,palm_bomb|sutera wool_bundle,plastic_bottle|garam palm_sugar,coconut_candy|gula sea_salt,salted_fish_crisps|dahan bitter_gourd,wood|embun coal,plastic_bottle|suling palm_bomb,satay|batu glass_pane,plastic_bottle|rimau palm_bomb,bone_shard|nomad seaweed_soup,tin_can|altan steamed_rice,broken_flipflop|sarnai peacock_feather,satay|temuri soggy_newspaper,plastic_bottle|odval iced_coffee,fish_sauce|zolzaya tin_can,silk_cloth|erden bitter_gourd,ginger_tea|jebat bamboo_stick,lucky_dumplings|tuah iron_kris_blade,tin_can|puspa plastic_bottle,corpse_lily|gombak steamed_rice,tin_can|delima bronze_mirror,obsidian_mirror|kudin cursed_coin,palm_bomb|nila plastic_bottle,songket|panjang cursed_coin,tin_can|kuntum royal_seal,drowned_crown|tempang ghost_wisp,cursed_coin|dian iced_coffee,sunflower|bongsu palm_bomb,bone_shard|lampu cave_moss,coal|tukang soggy_newspaper,stone|serai jungle_antidote,ginger_tea|gema palm_bomb,cotton`.split('|').forEach(l => { const [id, v] = l.split(' '); HATES[id] = v.split(',').filter(i => ITEMS[i] && !NPCS[id].love.includes(i)); });
// ---------- one evening is not like another: how many each kind of person needs before they are sure ----------
const EVENINGS = { bold: 2, wry: 3, warm: 3, dreamy: 3, shy: 4 };
// ---------- married to this person, and nobody else ----------
const HOMELIFE = {}; `mei~I put a small anvil behind the hen house. The hens have opinions. I hammer in time with them now.
jaya~I counted the stairs. Then I fixed the third one. You always skip it. You can stop skipping it.
ravi~The warung was full tonight. I kept looking at the door anyway, in case you were hungry.
nurul~I have started a label for you. "Found on a farm. Condition: muddy. Not for loan."
kai~The swell was perfect this morning. I came back early. That has never happened before.
lani~I wrote a song in the kitchen. It has your kettle in it. You will know the bit.
dewi~I am weaving us a blanket. It will take a year. I am in no hurry to finish it.
hana~There are nineteen species living in our roof. Please do not fix the roof.
hakim~I built a boat for the bath. It floated. I was only a little bit sick.
zara~I danced for four people and a cat last night. Come tomorrow. I am better when you are in the third row.
nadia~I interviewed the neighbours about you. Off the record, they approve.
gemala~I have valued everything in this house. The chipped cup is priceless. Do not touch it.
priya~The hole in the shed was already there. The second hole was me. It was very blue.
inara~I told the old lighthouse story to the hens. They did not go home either.
kenji~I said "good morning" to three people today. Only one of them was you. I am practising.
tariq~I watched a storm go by today and let it. You should have seen its face.
elok~I finished the chapter on canals. You are in the thank-you page. You are most of the thank-you page.
wira~One of my students cried because he won. I cried because he cried. It was a good class.
anis~I still cannot smell anything. But I know when you come in. I have never worked out how.
yuki~I put a kite on the roof so that you can find the house from anywhere. It is the red one.
sofea~The council argued for five hours about a bench. I came home and sat on ours. No vote was needed.
faris~I told the truth all day. It was exhausting. A man gave me back my own wallet.
mutiara~I found a pearl today and put it back. I already have somebody to come up for.
jai~I crossed the bridge to the market without holding on. Well. With one finger.
bunga~I keep the flowers that nobody buys. The house is full of them. I think they like it better here.
dayang~I won. Again. I only raced fast so that I could be home for supper.
kumbang~There are eleven seeds in the blue jar. Do not water the blue jar. I love you. Do not water it.
intan~The children asked what you are like. I said "late, muddy and kind". They wrote it down as spelling words.
seri~I chose your tea this morning by the way you came down the stairs.
jati~I asked the old tree by the gate if it minded us. It dropped one leaf. I think that is a yes.
orked~I walked past an unguarded orchid today. I only told it that it was beautiful. Growth.
bayu~There was good wind at dawn. I flew over the farm. You waved. You were talking to a goose, but you waved.
langit~I found a new star, faint, near the harpoon. I gave it a number. I call it something else at home.
sutera~The house has your sound in the corners now. I could find you in any room with my eyes closed. That is a joke. You may laugh.
embun~I painted the farm again. It came out with the door open. It always comes out with the door open.
rimau~Tracks by the river this morning. Big ones. I sat with you in my head and nobody was afraid.
altan~My horse likes you more than me. I told her that we have that in common.
sarnai~The falcon sat on your chair while you were out. She does not sit on chairs. I pretended not to notice.
zolzaya~I can feel your boots through the floor from the other side of the house. Two beats, then the heavy one.
jebat~I looked for a worthy opponent for thirty years. Then you beat me at folding sheets.
delima~I put up a mirror. A small one. You left a note on it. I read the note instead.
nila~I sewed your pocket. It has a lining now. Nobody will ever see it. That is what makes it fashion.
kuntum~I washed the dishes! All of them! Two of them are still dishes!
dian~I sleep when you wake and you sleep when I wake, and there is one hour in the middle. I love that hour.
lampu~I left the lamp off last night to see if I could. You were snoring. It was not dark at all, really.
serai~Grandmother sent a list of herbs for a happy marriage. I burned it. It smelled wonderful. I think that was the plan.
gema~I caught an echo from our own valley. It was you, laughing, from last week. I am keeping it in the jar by the bed.`.split('\n').forEach(l => { const [id, t] = l.split('~'); HOMELIFE[id] = t; });
