// ---------- a line of its own for every gem, monster drop and scrap ----------
rows(`
river_quartz|Clear as the stream it rolled down.
beach_glass|Once a bottle. The sea took the sharpness out.
amber_drop|There is a gnat inside. It looks annoyed.
moss_agate|A tiny forest that never needs watering.
tiger_eye|Tilt it and it blinks.
carnelian|The orange of a good sambal.
rose_quartz|Given in pairs, or not at all.
citrine|Holds a little afternoon.
amethyst|Purple all through. The caves grow it like fruit.
smoky_quartz|Look through it and everything is evening.
turquoise|Sailors sewed it into their hems for luck.
malachite|Its rings look like a tree that dreamed of the sea.
moonstone|Cold on one side, always.
garnet|A pomegranate seed that got serious.
peridot|Volcanoes spit these out by accident.
topaz|Warms your palm before you notice.
aquamarine|Drop it in the shallows and you will not find it again.
lapis_lazuli|Old painters traded houses for this blue.
jade|Rings softly when you tap it. Fakes only click.
imperial_jade|The palace counted these every night.
spinel|Spent centuries being mistaken for a ruby.
zircon|Older than the island. Older than most things.
tourmaline|Pink at one end, green at the other, like a melon.
black_opal|A thunderstorm the size of a thumbnail.
fire_opal|Never set it down near paper. Just in case.
sapphire|The deep water, holding still.
emerald|Nearly always cracked. The cracks are called its garden.
ruby|Glows in the last light before dark.
diamond|Only coal that was very patient.
alexandrite|Green by day, red by lamplight. It keeps two secrets.
blue_garnet|Everybody says garnets are red. This one was not told.
tanzanite|From one hill in the whole world, and now this one.
sunstone|Navigators found the sun with it, through cloud.
obsidian_shard|Sharper than Mei Lin's best knife. She has checked.
volcanic_glass|Cooled too fast to become a stone.
pink_diamond|Nobody knows what makes them blush.
red_beryl|For every one of these there are a hundred thousand diamonds.
dragon_tear|Still warm. Somebody was very sad, very long ago.
star_of_senja|Six rays, one for each hour the sunset seems to last.
prismatic_pearl|Every colour, taking turns.
white_pearl|An oyster's answer to a small problem.
black_pearl|From oysters that keep to themselves.
golden_pearl|The lagoon makes perhaps three a year.
naga_eye|Put it on a shelf and it faces the door by morning.
slime_jelly|Wobbles for an hour after you put it down.
bat_wing|Thin as umbrella silk, and almost as waterproof.
crab_claw_tip|Still pinches a bit. Hold it by the other end.
cave_moss|Drinks from the air and never lets go of it.
spore_dust|Do not sneeze. Do not make anyone else sneeze.
bone_shard|Ground up, it is the best thing a field can eat.
spider_silk|Stronger than wire, and far harder to put away.
snake_fang|Hollow, curved, and best kept in a tin.
ghost_wisp|Weighs a little less than an empty hand.
golem_core|A stone heart that hums when it is near machinery.
lizard_scale|Overlaps neatly, like roof tiles.
shadow_ink|Writes darker than black. Keep the lid on.
temple_bandage|Three hundred years old and still has not come loose.
cursed_coin|Always lands on its edge.
frog_croak_sac|Squeeze it for a very short song.
jelly_tentacle|Carries a spark long after the jellyfish is gone.
imp_horn|Tiny. The imp insisted it was bigger.
fire_essence|A flame that forgot to need wood.
ash_feather|Falls upward if you let go near a fire.
magma_glob|Soft in the middle. Do not check.
toyol_sock|Just the one. It is always just the one.
mimic_splinter|Looks like wood. Tastes, apparently, like wood.
king_crab_crown|It grew this. It was very proud of it.
stone_guardian_eye|It watched one door for nine hundred years.
bone_naga_spine|Each link is carved with a name.
echo_queen_veil|Whisper near it and it answers a moment later.
priest_kings_staff|The top turns, but nobody has found out what it opens.
leviathan_scale|Big enough to eat dinner from.
molten_heart|Beats about once a day.
naga_gold_horn|Shed, not taken. The naga let you have it.
egg|White, warm and slightly surprised.
brown_egg|Same hen, different mood.
broken_flipflop|The left one. The right one is in another ocean.
soggy_newspaper|The headline is about rain.
tin_can|Labelled peaches. Contains a small crab, who has left.
plastic_bottle|It will outlive the lighthouse unless you recycle it.
tangled_net|A good net, once. Free whatever is in it first.
`).forEach(([id, d]) => { if (!ITEMS[id]) console.error('lore', id); else { ITEMS[id].lore = ITEMS[id].d; ITEMS[id].d = d; } });
