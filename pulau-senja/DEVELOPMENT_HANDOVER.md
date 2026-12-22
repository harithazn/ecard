# Banana Creek: development handover

Read this first when picking the work up again. Update it at every checkpoint.

## State
- Branch `claude/clever-darwin-w5okn2`, folder `pulau-senja/`. The newest commit that touches this file is the current stable build (`git log -1 -- DEVELOPMENT_HANDOVER.md`).
- The game is playable from title to ending. `dist/index.html` is the whole game in one offline file.
- Usage percentage cannot be read from inside a session, so a checkpoint is committed after every finished piece of work.

## Commands (Node 22; the checks also need Playwright with Chromium)
| Command | What it does | Last result |
|---|---|---|
| `node build.js` | builds `dist/index.html` and `dist/sound-room.html` | OK |
| `node tools/play-check.js [desktop\|phone]` | first days with real input | PASS on both |
| `node tools/hearts-check.js` | all relationships | PASS |
| `node tools/strain-check.js` | speed, memory, saves, reachable doors | PASS |
| `node tools/obtain-check.js` | every item has a source | PASS |
| `node tools/tales-check.js parts`, `year 1`, `year 2`, `year 3` | every tale, and a simulated year | PASS |
| `node tools/purpose-audit.js`, `powers-play-test.js` | every item has a use, and it works | PASS, 91 of 91 |
| `node tools/chain-audit.js`, `economy-model.js` | recipes and money | PASS |
| `node tools/audio-check.js` (over a minute), `audio-play-test.js` | sound measurements | see `docs/AUDIO-REGISTER.md`; 28 of 28 |

Run heavy checks two or three at a time. More than that can cause false failures.

## Architecture
- `src/*.js` are joined in file name order into one shared scope, so names must be unique across files.
- 01 to 03 data, 04 to 05 art, 06 maps, 07 people and stories, 08 state, tales and courtship, 09 play, 10 drawing, 11 sound, 12 to 15 screens and input.
- `shell/` holds the page and CSS. `font/` holds the fonts. `tools/make-digits.js` draws the game's own digits and round capitals.
- Saves: `senja_slot_N` in localStorage, with the day before in `senja_back_N`. `upgradeSave` fills in anything an older save lacks. Never rename an item id without handling it there.
- Money lives in `01b-economy.js`. Sound is data in 11b, 11c-ambience and 11c-music, and is only called by name.

## Decisions to keep
- All art, sound and text are original. The game never touches the network.
- Depth over item count: a new item must do something no other item does.
- About three quarters of days are quiet on purpose.
- Audio is measured, not approved. Do not claim anybody listened.
- No em dashes in game text, buttons at least 44 px, everything usable by keyboard.
- No pull request, publishing or paid services unless the owner asks.

## Not done, in order
1. Oil rig, onshore then offshore. It opens through the mystery: flags `surveyed`, `oil_permit`, `oil_sea`, and the choice `pact_green`, `pact_shared` or `pact_bold` must change its terms. Crude leads to fuel, plastic, asphalt and wax, which feed machines, Heavy Works and New Senja.
2. Example mods in `mods/` (the folder is empty), README, zip step in `build.js`.
3. Full check on all screen sizes, offline, then delivery.

**Next task:** write `src/07i-oil-rig.js` (data and rules), then its map art and screen.

## Known gaps
- No human play-test. Real phones and Safari untested.
- Balance after day 28 is modelled only.
