# perfectionish monthly end card

Last slide of every carousel and last 3 seconds of every Reel. A new one each month.

- `template/card.html` + `template/render.py`: the layout, design B "scrapbook" (chosen 2026-12-13): Warm Bone background, taped instant photo of Stephanie (src/site_graded.jpg, her harperclinicutah.com headshot with the brand grade), seasonal Kittl element on the photo's corner, olive sticky note with three "this month" lines, headline "Welcome to the good enough club.", italic promise, Espresso follow button. Renders a 1080x1350 carousel slide and a 1080x1920 Reel frame whose content sits inside Instagram's safe zone (x 60 to 940, y 270 to 1440).
- Each month changes: the note's month label, the seasonal element (Kittl, real-photo look, transparent background), the three lines and the promise. Photo, layout, headline, colors and the follow button stay the same. Text lives in card.html ids month, lines, promise.
- `YYYY-MM/`: that month's files (`-carousel.png`, `-reel.png`, `-reel.mp4` 2 s clip, and the seasonal element).

- `template-b/`: template B "club card" (2026-12-22), a new design offered as January 2027 option B: Espresso ground, wordmark, headline, taped Warm Bone member card with her headshot and the month's lines, glitter snowflake stickers from the kit. See template-b/README.md. Stephanie picks A or B on the board.
- `2027-01/`: option A (same layout, glitter snowflakes instead of cocoa) at the standard paths; option B under `2027-01/option-b/`. Whichever she picks is what gets swapped onto January posts.
