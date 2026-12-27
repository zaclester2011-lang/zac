# Jacob — logo

The name in silver letters, with the **O** drawn as a disco ball, lit by one big
spotlight thrown from above and outside the frame — the beam is drawn, the lamp is not.

## Files

| File | Use |
| --- | --- |
| `jacob-logo.svg` | Master artwork. Vector — scales to any size, best for print (invitations, signage, banners). |
| `jacob-logo.png` | 1600 × 700 — screens, social, email. |
| `jacob-logo@3x.png` | 4800 × 2100 — large print, or anything that needs real resolution. |
| `build_logo.py` | Builds the SVG. |
| `render.js` | Rasterises an SVG to PNG at a given scale. |

## How it is drawn

- The spotlight is three nested cones of decreasing spread, so the beam has a hot core
  and soft edges, with dust hanging in the light, a bloom where it crosses the top of the
  frame and a pool on the floor. Its source sits well above the artboard, so the light
  enters already spread.
- The shine on the letters is a soft diagonal sweep of light clipped to the letterforms,
  laid over the chrome gradient — so the metal catches the beam rather than just sitting
  in it.
- The letters are vector paths rather than type set in a font, so the SVG looks identical
  everywhere and needs no font files installed. The chrome gradient runs across the cap
  band in page coordinates, so the highlight and shadow bands line up across all four
  letters.
- The disco ball is a real orthographic sphere. Tiles sit in latitude rows whose count
  follows the circumference at that height, so every mirror comes out roughly square the
  way a real ball is built, and tiles facing away are dropped.
- Tiles are shaded as mirrors, not as matte surfaces: the camera ray is bounced off each
  facet and that bounced ray samples the room (dark surroundings, a lit ceiling, two cool
  side bounces, and the key light). Each facet's angle is nudged at random, because no
  hand-glued mirror ball has perfectly aligned tiles. That is what produces the scattered,
  high-contrast glitter instead of a smoothly shaded sphere — nothing on the ball is a
  drawn-on sparkle.

## Rebuilding

```bash
cd logo
python3 build_logo.py
node render.js jacob-logo.svg jacob-logo.png 1
node render.js jacob-logo.svg jacob-logo@3x.png 3
```

`render.js` needs Playwright (`npm i playwright`). Worth knowing in `build_logo.py`:
`LETTERS` holds the letterforms, `BALL` its centre and radius, `LAMP_X` / `LAMP_Y` and
`SPREAD` the spotlight's position and how wide it opens, `KEY` the light direction on the
ball, and the `bg` / `silver` gradients the background and metal colours.
