# Banana Creek: design audit

What was looked at: the built game (`dist/index.html`), played by scripts through real key presses and taps, plus the source. **No person has play-tested it yet.** "Verified" below means a script measured it. "Needs people" means only a human can judge it. A passing check does not mean the game is fun.

Grades: **Satisfactory**, **Partly**, **Deficient**, **Not built**.

| # | Area | Grade | Evidence | What changed or remains |
|---|---|---|---|---|
| 1 | Core enjoyment | Partly | Till, plant, water, harvest, ship, fish, fight and shop all work by keys and by touch (`play-check.js`). | Fixed: quick taps were dropped, and the pet stole the button from the watering can. Feel needs people. |
| 2 | Feature bloat | Satisfactory | 195 functional items, each with its own use (`purpose-audit.js`). No dead-end raw goods in 180 workshop recipes (`chain-audit.js`). Every one of 1,710 items has a source (`obtain-check.js`). | No new item types unless they do something new. |
| 3 | Emotional attachment | Partly | 100 people with their own tastes, scenes at 4 and 8 hearts, and a personal favour. 47 adults can be courted, each with a married life of their own. | Whether the writing moves anybody needs people. |
| 4 | Freedom | Satisfactory | Daily tasks are never forced. Friendship no longer fades when ignored. Tales can be declined. | None. |
| 5 | Pacing and variety | Partly | One simulated real year at three island days a day: 73% quiet days, longest calm 7 days, 17 to 24 new things every month, mystery ends on real day 354 (seed 1; seeds 2 and 3 also pass). | A simulated schedule is not a felt one. Needs people. |
| 6 | Complexity and access | Partly | Smart tool choice, help page, hints in the journal. All 74 screens fit on desktop, tablet and phone with 44 px buttons. Phones and tablets always play wide, even held upright. | Fixed: "five" read as "Ave", and capital B read as G. Screen reader use of the canvas world is not supported. |
| 7 | World identity | Satisfactory | Own art, own music, tropical crops, people and festivals. | Artistic judgement is the owner's. |
| 8 | Long-term play | Partly | 48 mystery parts, 100 city years, 211 tales, 365 tide doors. | The oil rig is built: nine jobs, three kinds of agreement, a drill to work by ear (`oil-check.js`). |
| 9 | Progression | Satisfactory | Day 7 money is 1,771 for a casual player and 6,603 for a near perfect one (`economy-model.js`). | Rechecked after the oil rig: unchanged. A well run with care earns about 490 to 810 coins a day before the platform. |
| 10 | Reliability | Partly | Two island years: 174 KB save, about 80 MB of memory, mornings under 20 ms. Frame work under 3 ms on every map in software drawing. No network requests. | Fixed: a damaged save now comes back as the day before. Real phones and Safari are untested. |
| 11 | Relationships | Satisfactory | `hearts-check.js`: all 100 taste profiles differ, and all 47 courtships can be finished and saved. | See below. |
| 12 | Audio | Partly | Every sound is measured (`AUDIO-REGISTER.md`). | Nobody has listened. Waiting for the owner. |

## Relationships, checked against the brief
- Five levels: loves, likes, does not mind, dislikes, cannot stand. Hated things come from each person's story.
- Nine hearts takes 44 island days with varied loved gifts and daily talk, 58 when repeating one loved gift, 94 with talk alone, 190 with one repeated gift and no talk.
- The same gift again is worth 100%, 80%, 60%, then 40%. The memory halves each season.
- Friendship falls only because of something the player did.
- The 8-heart scene waits for that person's own favour. A proposal needs nine hearts, that favour, that scene, and two to four evenings out depending on temperament.
- The People page shows hearts, what has been learned, and whether things are growing closer or hurt.

## Checkpoints (for people to judge, not enforced by the game)
| When | What the game offers then | Status |
|---|---|---|
| 5 minutes | Letter, first tilled soil, first seeds, a pet | Mechanics verified |
| 30 minutes | First harvest, village, first fish | Mechanics verified |
| 2 hours | Caves, lighthouse, first treasure map, mystery begun | Reachable by script |
| 10 hours | Coop, better tools, machines, first scenes | Economy modelled |
| 50 hours | Isles, workshops, courtship, first city projects | Economy modelled |
| 100 hours | Deep floors, marriage, heavy machines | Partly modelled |
| 300 hours and more | Mystery ending, metropolis, full collection | Schedule simulated only |

## Finished when
1. The oil rig is built and every check in `DEVELOPMENT_HANDOVER.md` passes.
2. The zip opens and plays with the network off.
3. At least one person outside the build has played two hours on a computer and one hour on a phone, and anything that stopped them is fixed.
4. The owner has listened to the sound room and approved or changed it.

Items 3 and 4 cannot be done by scripts.

## Risks
- Some browsers block saving for local files. The game says so and offers save codes.
- iPhones handle local HTML files poorly.
- Balance after day 28 rests on a model, not on play.
