// ---------- what each person does with their hands. clip, thing, thing in the other hand, then what comes off it (!) ----------
// the first three are their own; anybody may also look about, stretch, scratch or tap a foot
const HABITS = {}; for (const l of `harun:talk2|dance !note|hips
siti:inspect coin|offer sprout|hips
wan:pour kettle cup !steam|sweep broom !dust|wave
aiman:hold doll|dance !note|spy spyglass
mei:knock hammer !chip|inspect hammer|wipe
kai:look|stretch|drink cup
barnaby:bow|rub medal cloth|talk2
otto:doze|yawn|listen
nell:stir spoon bowl|read book|eat spoon
rimba:pour kettle cup !steam|listen|pipe flute !note
bala:haul rope|sew needle rope|look
jaya:saw saw !dust|inspect plank|strum guitar !note
anjali:write pen notes|listen|doze
ravi:stir ladle pot !steam|knock knife|ouch
nurul:rub brush bone|read scroll|joy gem
lani:strum uke !note|sing !note|write pen notes
dewi:sew needle hoop|hold hat|inspect thread
hana:look|write pen notes|hold leaf
budi:doze|read letter|hold buffalo
melur:hold flowers|pour bucket flowers !drip|offer flowers
suri:write pen notes|spy spyglass|cheer
teo:hold cloth|talk2|think coin
hakim:knock hammer !chip|tap|rub cloth plank
omar:sew needle net|sniff|haul net
mimi:inspect pearl|sew thread cloth|clap
nadia:write pen notes|inspect camera|hips
felix:inspect clock|inspect glass clock|tap clock
gemala:inspect glass gem|headshake|knock chisel stone !spark
dollah:hold crate|hold cat|squat crate
priya:pour flask jar !steam|toss|ouch flask
baba:haul noodle|stir ladle pot !steam|offer bowl
inara:hold lamp|sing !note|listen
raju:rub shears comb|inspect razor|bow
melati:sweep broom !dust|talk1|hips
kenji:knock knife !chip|pound bun|write pen notes
siew:dance fan !note|bow fan|think fan
ujang:salute|pipe horn !note|sew needle sock
rosnah:stir spoon bowl|hold cake|eat spoon
tariq:haul rope|spy spyglass|hips
elok:read book|hold book|drink cup
gopal:inspect glass cards|read cards|spy spyglass
wira:box|skip rope|sew knit wool
anis:pour flask bottle|listen bottle|inspect bottle
kasim:doze|hold cat|sulk
yuki:toss kite !up|sew needle kite|look
halim:sing notes|write pen notes|think pen
sofea:write pen notes|drink cup|read scroll
puteh:tap cane|sing !note|hold papaya
faris:toss cards|inspect coin|bow cards
laut:kneel stick|listen stone|hold stone
mutiara:inspect pearl|scratch|stretch
jai:knock hammer !chip|tap|look
bunga:row paddle|offer flowers|inspect coin
hantu:hold lamp|sneak|wave
dayang:row paddle|flex|point
sotong:hold squid|talk2|rub comb
cempaka:hold doll|pound stone bowl|wipe
bidin:haul rope|point|laugh
kumbang:look|hold bag|kneel sprout
intan:write chalk slate|clap|point
pari:pipe horn !note|stretch|skip
seri:pour kettle cup !steam|inspect leaf|drink cup
jati:kneel sprout|listen|bow
kabut:sulk|knock knife stick !chip|hold shroom
orked:sneak|hold flowers|look
bayu:skip|inspect wing|sew needle wing
nenas:stir spoon pot !steam|eat spoon|rub medal cloth
langit:spy spyglass|shiver|point
gading:hold papaya|hold hat|rub doll
sutera:sew needle cloth|rub cloth|tap cane
garam:hold scales|think|tap
gula:hold bird|hold bag|cry
dahan:squat|flex|hold crab
embun:write brush slate|rub brush cloth|think brush
suling:pipe flute !note|haul rope|point
batu:knock chisel stone !chip|inspect stone|rub brush stone
rimau:sneak|kneel knife|rub knife stone
nomad:pour bottle cup|point|laugh cup
altan:toss rope|cheer|hold bucket
sarnai:hold bird|pipe horn !note|offer fish
temuri:rub brush bone|inspect skull|knock bone bone
odval:pour kettle cup !steam|sew needle cloth|rub cloth kettle
zolzaya:drum stick drum !note|kneel|talk2
erden:point|squat|laugh
jebat:kata sword|kata spoon|bow sword
tuah:sweep broom !dust|knock mallet|bow
puspa:pour kettle cup !steam|sing !note|hold cup
gombak:cheer|talk2|hug cloth
delima:knock wrench !spark|inspect wrench|wave
kudin:ouch|look|hold coin
nila:inspect cloth|sew needle cloth|think pen
panjang:sneak|pour bottle|hold letter
kuntum:rub knife potato|wave|hold bucket
tempang:dig shovel !dust|hold flowers|inspect rope
dian:pound stamp bun|stir bun|spy
bongsu:hold flowers|sneak|hold bird
lampu:reach candle|inspect lamp|tap
tukang:rub wrench box !spark|inspect clock|listen box
serai:pound stone bowl|headshake|hold herb
gema:hold jar|listen|sing !note`.split('\n')) { const [id, v] = l.split(':'); HABITS[id] = v.split('|').map(s => { const [a, off] = s.split(' !'), [c, p, o] = a.split(' '); return { c, p: p === 'buffalo' ? 'doll' : p === 'shovel' ? 'paddle' : p, o, off }; }); }
const IDLES = ['look', 'scratch', 'stretch', 'tap', 'hips', 'think', 'yawn'];
CLIPS.sniff = CLIPS.stretch && { ...CLIPS.look, f: [[0, {}], [.2, { h: [0, -2], e: 1 }], [.45, { h: [1, -2] }], [.7, { h: [-1, -2] }], [1, { h: [0, 0], e: 0 }]], s: [[0, {}], [.2, { h: [0, -2], e: 1 }], [.5, { h: [1, -2] }], [.8, { h: [0, -1] }], [1, { h: [0, 0], e: 0 }]] };
