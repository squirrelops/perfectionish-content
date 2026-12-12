# perfectionish monthly end card

Last slide of every carousel and last 3 seconds of every Reel. A new one each month.

- `template/card.html` + `template/render.py`: the layout (Espresso card, photo circle, seasonal Kittl element, three "this month" lines, italic promise, follow button). Renders a 1080x1350 carousel slide and a 1080x1920 Reel frame whose content sits inside Instagram's safe zone (x 140 to 940, y 270 to 1440).
- Each month changes: the month label, the seasonal element (Kittl, real-photo look, transparent background), the three lines and the promise. Photo, layout, colors and the follow button stay the same.
- `YYYY-MM/`: that month's files (`-carousel.png`, `-reel.png`, `-reel.mp4` 3 s clip, and the seasonal element).
