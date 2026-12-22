# End card template B, "club card" (2026-12-22)

Built as option B for January 2027 after Stephanie asked for "Cute snowflakes instead of hot chocolate. Maybe a whole new template design".

Espresso ground with grain, perfectionish wordmark (perfection Warm Bone upright, ish Light Cognac italic), headline "Welcome to the good enough club." (good enough in Light Cognac italic), a Warm Bone "member card" taped at the corner with kit masking tape: olive header "The good enough club · Member card", her graded headshot (../template/src/site_graded.jpg), the month label and three lines, "Hi, I'm Stephanie.", then the italic promise and a Warm Bone follow button. Three seasonal stickers from the kit (default: glitter snowflakes).

Render (needs Playwright chromium, ffmpeg, and fonts from `npm i @fontsource/dm-serif-display @fontsource/inter` in a scratch folder):

    python3 render.py --fonts /scratch/node_modules --out ../YYYY-MM --prefix YYYY-MM \
      --month "This February" --lines "line 1|line 2|line 3" --promise "..." \
      [--f1 ../../stickers/x.png --f2 ... --f3 ...] [--guide /scratch/reel-guide.png]

Outputs YYYY-MM-endcard-carousel.png (1080x1350), -reel.png (1080x1920, composition scaled into the safe zone x 60-940, y 270-1440; render.py prints a safe-zone check) and -reel.mp4 (2 s, H.264 veryfast, 30 fps, silent AAC). Keep lines short (about 24 characters) so they fit the card.
