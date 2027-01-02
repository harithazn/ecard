# Start here (Codex and every other AI worker)
This is Banana Creek 2, an offline pixel farming game. Work only inside `pulau-senja/`, on branch `banana-creek-v2`. Everything outside that folder belongs to another project.

1. Read `pulau-senja/docs/CONTINUE-HERE.md`: how to start, what to do next in order, how the owner wants it.
2. Read the top of `pulau-senja/docs/CRUMBS.md`: what was done last and why, what the owner decided, the table of sizes.
   **Before you draw or recolour anything, read `.claude/skills/banana-creek-art/SKILL.md` from the repository root**, and look at the sheets in `pulau-senja/docs/art/`.
3. Do the list "What to do next" from the top. Do not ask for permission in the middle. List what the owner should look at when you are finished.
4. After every piece of work add a crumb on top of `CRUMBS.md`, commit and push. If you can only open a pull request, open it against `banana-creek-v2`, never against `main`.

## Set up an empty computer
```
cd pulau-senja
npm install --no-save --no-package-lock playwright@1.63.0
npx playwright install --with-deps chromium
pip install pillow numpy scipy        # only for drawing pictures
node build.js && node tools/names-check.js
```
If the internet is closed while you work, put these lines in the setup script of the environment. Without Chromium the game still builds, but no check and no picture can run. Then say so, and do not call anything "tested".

## Never
- Never change the first game (branch `claude/clever-darwin-w5okn2`). People are testing it.
- Never edit `dist/` by hand. Change `src/`, then build.
- Never commit a key, `node_modules`, personal details, or anything from another game. This repository is public.
- Never say that something looks right without a picture of the running game next to the approved one, and never say that you listened to a sound when you did not.

## Checks after a change
```
node tools/names-check.js && node build.js
node tools/crawl-check.js rich 0 3      # then 1 3 and 2 3: presses every button, 40 seconds each
node tools/look/doors.js new            # and old: touches everything on every map
node tools/look/play.js out.png "go('village',30,24,0)"    # a picture, then look at it
```
Some older checks still fail only because they know the first game. The newest crumb says which.
