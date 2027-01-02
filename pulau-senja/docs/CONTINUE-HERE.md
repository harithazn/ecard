# Continue here

**Drawing? The whole art style and way of working is a skill: `.claude/skills/banana-creek-art/SKILL.md`.** Finished sheets to measure yourself against: `docs/art/`. Looking tools: `tools/art/hand/look/`.
A note for whoever works on Banana Creek 2 next, a person or an AI. Written 31 December 2026, changed 1 January 2027. It needs nothing but this branch.

## In one minute
- **The game:** a tropical pixel farming game for a family. One HTML file, no internet, PC browser and phone (phones always sideways). It is played in Malay and English.
- **Where:** branch `banana-creek-v2`, folder `pulau-senja/`. Everything outside that folder is another project of the owner. Do not touch it.
- **State:** a first draft that can be played from the first day to the end of the year. Four seasons, ten festivals, 28 people, the big stories, all shops and all rooms are in.
- **Do not touch** the first game on branch `claude/clever-darwin-w5okn2`. People are testing it. Bug fixes only.
- **Rule of the owner:** after every piece of work, write a crumb on top of `CRUMBS.md` and push. What is not in git is lost.

## Start
```
git clone -b banana-creek-v2 --single-branch https://github.com/harithazn/ecard.git
cd ecard/pulau-senja
node build.js                               # 4 seconds, makes dist/index.html and the zip
node tools/names-check.js                   # run this before every build
node tools/look/play.js out.png "go('village',30,24,0)"   # a picture of the running game
```
The checks need Node with Playwright and Chromium. Drawing pictures needs Python with pillow, numpy and scipy (`uv` is used when it is there).

**Tried from a fresh copy on 31 December:** build, `names-check` and `crawl-check rich 0 3` all work.

## Read in this order
1. This page.
2. `CRUMBS.md`: what was done and why, newest on top. The part "What the owner decided" and the table of sizes matter most.
3. `RULES.md`, `STORY.md`, `PLACES.md`, `CAPTAIN-BALA.md`, `seasons/`: the locked design. Do not change it without the owner.

## What to do next, in this order
1. **The game, the help book (wiki) and the Malay are complete** (2 January). All checks pass except the two below. New text needs a Malay line, see the crumb "the whole game in Malay".
2. **Known, small:** `ways-check` trips over the card of the night, `source-check` does not know the crab pot and five dishes, `powers-play-test.js` has two old hats.
3. **The big test is done** (1 January 2027): every item, tool, recipe, dish, shop, monster, piece of furniture, all ten festivals over five years, all stories and 134 ways to break it, in three rounds. `bash tools/full/all.sh ROUND` repeats it (25 minutes a round), `tools/full/BUGS.md` lists what it found, `node tools/full/report.js FOLDER` makes the page for the owner. A person has still not played the game from start to end.
4. **Dead code of the first game** in `14-shops.js`, `14y-hunt.js` and others that nobody can reach. It can go, it does no harm.
5. **Look at it:** grass that bends when you walk through, a pond that is being dug.
6. Later, when the owner says so: the move to raylib, a voice, more places.

To make a download: `node build.js`, then `ANDROID_JAR=... node apps/build-apps.js`, then `node tools/wiki-build.js`, then `node build.js` once more, because the wiki lies in the zip. Commit `dist` only then.

## Never checked
A real phone, a real PC, an iPhone, a weak phone. How anything sounds. Whether it is fun. Say so when you report.

## How the owner wants it
- Do not ask for permission in the middle of the draft. Do what is right, write down what needs a look, and show that list at the end.
- Answers short, in plain words. Do not simply agree. Check the code before you say how something is.
- Quality over quantity. Every person, shop and map has a purpose. No fillers, no slop.
- No durian, kampung, curry or laksa clichés. Fantasy things are welcome.
- Stardew Valley is the least it must reach in colour and richness, but nothing may be a copy: no pictures, no faces, no mechanics taken over one to one. All art and sound is our own.
- Every pixel is a visible square. No smooth or perfectly round shapes, no perfect squares of ground.
- Insides of houses look like Auntie Rosie's store. People look like the approved ones in `src/10x-two-folk.js`. Things have a sensible size beside a person.
- **Before you say "done", put the game beside the approved picture.** Most of the trouble so far came from skipping that.
- In the game: no em dashes, buttons at least 44 px, everything works with the keyboard. Never call the player "he" or "she".
- Do not say that you listened to a sound when you did not. The sounds in `src/11b-sounds.js` are approved and stay.

## Things for the owner to decide when the draft is ready
- The new thunder and the music of the Rain Song.
- Names: Mayor Barnaby, Otto, Nell, Nico, Odd and Even, the kitten Ticket, the rig crew.
- Who can be married. Today only women can be asked: Mei Lin, Nora, Talia, Hana, Lani. Miles, Ravi, Kai and Wick have the lines for it too, and one rule in the code keeps them out.
- Room furniture went to the Rosie style although the single cards were marked "keep". The old drawings are still in the code.
- The winter: snow on the land, the frozen creek with holes, sliding, footprints, heaps, bare trees. The trees without dark outlines. The sounds of steps in snow and of cracking ice.
- The redrawn farm buildings (Processing Shed, Pickle House, Dairy, Smokery), the old places on a new farm and the building stages.
- Windows in the player's house, prices, the final lists of crops and dishes, the new whole map.
- **The engine is decided:** finish on our own, try a move to raylib afterwards.
- **The drone and the merged machines are built** (1 January 2027). See the top of CRUMBS. Numbers and look wait for the owner.

## Making the files for players
```
node build.js
ANDROID_JAR=/path/to/android-all-13.jar node apps/build-apps.js
node build.js                               # again! the zip takes in the new exe and apk only now
```
- The jar: `repo1.maven.org`, `org.robolectric`, `android-all`, `13-robolectric-9030017`. The other tools are named on top of `apps/build-apps.js`.
- **The Android key** `apps/key/banana-creek.p12` is not in git and must never be. The owner has it as "KEEP - Banana Creek app key.p12". Ask for it. With another key the new app cannot be installed over the old one.
- Commit `dist/` only when players should get a new version. The links stay the same:
  - https://github.com/harithazn/ecard/raw/banana-creek-v2/pulau-senja/dist/banana-creek-2.zip
  - https://github.com/harithazn/ecard/raw/banana-creek-v2/pulau-senja/dist/Banana%20Creek%202.exe
  - https://github.com/harithazn/ecard/raw/banana-creek-v2/pulau-senja/dist/Banana%20Creek%202.apk

## Good to know
- This repository is public. No personal details, no keys, no pictures from other games.
- The game uses a store of its own in the browser (`creek2_...`), so it never touches the saves of the first game.
- `dist/index.html` is made. Never edit it by hand, change `src/`.
- Pictures: `tools/art/make.sh` draws everything (one and a half to three minutes), `pack.py` packs all, `pack3.py` only the rooms. Run `make.sh` once before you use the packers in a fresh copy, because the single parts are not in git.
- To change something old, wrap it in a new file: `{ const plain = fn; fn = (...a) => { ... plain(...a) ... }; }`. New files are called `14z-two-*.js`, new words `03y-two-*.js`.
- A cut item is not gone from the code, only from the game: `inTwo(id)` says if it is in, `standIn(id)` gives what comes instead.
- Tried from a fresh copy: `make.sh` gives the same 838 pictures in the same sizes. In the houses under 2 % of the dots come out a shade different. That is only rounding.
