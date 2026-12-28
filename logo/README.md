# Jacob — logo

The name in silver letters, with the **O** drawn as a disco ball, lit by one big
spotlight thrown from above and outside the frame — the beam is drawn, the lamp is not.

Four versions, built from the same artwork: plain, with the name underlined by a tapered
chrome rule, without the spotlight at all, and with no background at all. The underlined artboard is a little taller
so the margins stay even. The unlit version keeps the gleam across the letters, pulled
back a little — the metal still catches light, there is just no beam drawn.

The transparent version is not simply the others with the background deleted. Chrome runs
to white at the top of each letter, which dissolves into white paper, so that version
gets a thin dark contour and a chrome ramp that starts a shade below white. It is checked
against white, cream and near-black. Its drop shadow also loses the blue glow, which only
makes sense over a dark ground.

## Files

| File | Use |
| --- | --- |
| `jacob-logo.svg` | Master artwork. Vector — scales to any size, best for print (invitations, signage, banners). |
| `jacob-logo.png` | 1600 × 700 — screens, social, email. |
| `jacob-logo@3x.png` | 4800 × 2100 — large print, or anything that needs real resolution. |
| `jacob-logo-underline.svg` | Underlined version, 1600 × 740. |
| `jacob-logo-underline.png` | Underlined, 1600 × 740. |
| `jacob-logo-underline@3x.png` | Underlined, 4800 × 2220. |
| `jacob-logo-underline.pdf` | Underlined, print-ready PDF. |
| `jacob-logo-no-spotlight.svg` | No spotlight: just the name and the ball on the dark ground. |
| `jacob-logo-no-spotlight.png` | No spotlight, 1600 × 700. |
| `jacob-logo-no-spotlight@3x.png` | No spotlight, 4800 × 2100. |
| `jacob-logo-no-spotlight.pdf` | No spotlight, print-ready PDF. |
| `jacob-logo-transparent.svg` | No background at all — drop it onto any colour or photo. |
| `jacob-logo-transparent.png` | Transparent, 1600 × 700 (RGBA). |
| `jacob-logo-transparent@3x.png` | Transparent, 4800 × 2100 (RGBA). |
| `jacob-logo-transparent.pdf` | Transparent, print-ready PDF — no page background is painted. |
| `font-options.png` | Specimen sheet: the name in 50 lettering options, the disco ball standing in for the O in each. |
| `build_logo.py` | Builds both SVGs. |
| `render.js` | Rasterises an SVG to PNG at a given scale. |
| `topdf.js` | Writes an SVG out as a PDF at its own size. |

## How it is drawn

- The spotlight is three nested cones of decreasing spread, so the beam has a hot core
  and soft edges, with dust hanging in the light, a bloom where it crosses the top of the
  frame and a pool on the floor. Its source sits well above the artboard, so the light
  enters already spread.
- The shine on the letters is a soft diagonal sweep of light clipped to the letterforms,
  laid over the chrome gradient — so the metal catches the beam rather than just sitting
  in it.
- The letters are Raleway Black, converted to outlines and baked into `build_logo.py` as
  path data. Nothing is set as live text, so the artwork carries no font dependency and
  looks identical everywhere. The letters keep the typeface's own advance widths and the
  ball takes the O's own width, so the name spaces exactly as Raleway intends.
  (Raleway is by Matt McInerney, Pablo Impallari and Rodrigo Fuenzalida, under the SIL
  Open Font License.) The chrome gradient runs across the cap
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
python3 build_logo.py                        # writes both SVGs
for v in "" "-underline" "-no-spotlight"; do
  node render.js "jacob-logo$v.svg" "jacob-logo$v.png" 1
  node render.js "jacob-logo$v.svg" "jacob-logo$v@3x.png" 3
  node topdf.js "jacob-logo$v.svg" "jacob-logo$v.pdf"
done

# the transparent one needs the alpha flag, or the PNG comes out on black
node render.js jacob-logo-transparent.svg jacob-logo-transparent.png 1 alpha
node render.js jacob-logo-transparent.svg jacob-logo-transparent@3x.png 3 alpha
node topdf.js jacob-logo-transparent.svg jacob-logo-transparent.pdf
```

`render.js` needs Playwright (`npm i playwright`). Worth knowing in `build_logo.py`:
`LETTERS` holds the outlined letterforms, `BALL` its centre and radius, `LAMP_X` / `LAMP_Y` and
`SPREAD` the spotlight's position and how wide it opens, `KEY` the light direction on the
ball, the `bg` / `silver` gradients the background and metal colours, and `UNDERLINE_Y` where
the rule sits.

## Picking a different face

`font-options.png` shows the name in 50 options — the current hand-drawn letterforms as
01, then 49 open-source families grouped by feel (heavy display, retro, rounded, clean
sans, elegant serif, script). The disco ball stands in for the O in every sample, so each
is a real preview of the logo rather than a type specimen. All are free for this use. Whichever gets picked, the
letters get converted to outlines so the SVG stays self-contained and needs no font
installed, exactly as the drawn version does now.
