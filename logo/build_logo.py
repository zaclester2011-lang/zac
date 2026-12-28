#!/usr/bin/env python3
"""
Builds the JACOB logo: the name in silver letters, with the O as a disco ball,
lit by one big spotlight thrown from above and outside the frame.

Everything is vector. The letters are drawn as paths rather than set in a font,
so the SVG renders identically anywhere with nothing installed, and the ball is
a real sphere whose mirror tiles are shaded individually.

    python3 build_logo.py
"""
import math
import random

W, H = 1600, 700                      # artboard
TOP, BOT = 209.4, 490.6             # cap band of the letters
BALL = (1035.6, 350.4, 142.7)      # centre x, centre y, radius

# The spotlight. Its source sits well above the artboard so the beam is already
# spread by the time it enters the frame: only the light is drawn, never a lamp.
LAMP_X, LAMP_Y = 800.0, -300.0
SPREAD = 46.0                         # half-angle of the cone, in degrees

# A version with the name underlined is a little taller, to keep the margins even.
UNDERLINE_Y = 574.0                   # centre line of the rule
UNDERLINE_EXTRA = 40                  # added artboard height when it is drawn

SEED = 11


# --- small helpers ----------------------------------------------------------
def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def unit(v):
    m = math.sqrt(sum(c * c for c in v)) or 1.0
    return tuple(c / m for c in v)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def hexcolour(r, g, b):
    return "#%02x%02x%02x" % tuple(int(clamp(c, 0, 255)) for c in (r, g, b))


def cone(spread, length):
    """The spotlight cone as a polygon, from the source down to `length`."""
    half = length * math.tan(math.radians(spread))
    return [(LAMP_X - 18, LAMP_Y), (LAMP_X + 18, LAMP_Y),
            (LAMP_X + half, LAMP_Y + length), (LAMP_X - half, LAMP_Y + length)]


# --- the letters ------------------------------------------------------------
# Raleway Black, converted to outlines, so the artwork carries no font dependency.
# The ball takes the O's place and its own width, and the letters keep the font's
# own advances, so the name spaces exactly as the typeface intends.
LETTERS = [
    # J
    "M151.63 414.54Q154.01 416.12 166.68 421.27Q179.35 426.42 196.37 426.42Q208.65 426.42 216.17 422.26Q223.69 418.1 227.45 409.39Q231.22 400.68 232.6 386.63Q233.99 372.57 233.99 352.38V209.44H311.2V352.38Q311.2 384.45 307.44 410.58Q303.68 436.71 292.19 455.72Q280.71 474.72 257.74 484.82Q234.78 494.92 196.37 494.92Q178.16 494.92 163.11 490.56Q148.07 486.21 135.4 477.5Z",
    # A
    "M426.02 209.44H512.34L601.83 490.56H523.43L506.4 435.53H431.57L414.94 490.56H336.14ZM494.13 384.05 469.18 285.06 443.05 384.05Z",
    # C
    "M614.5 347.62Q614.5 321.89 624.2 297.14Q633.9 272.39 652.51 252.2Q671.12 232.01 697.84 219.93Q724.57 207.85 758.23 207.85Q798.61 207.85 828.71 224.68Q858.8 241.51 873.45 269.23L814.45 311.2Q809.3 297.34 799.6 289.82Q789.9 282.29 778.62 279.32Q767.33 276.35 756.64 276.35Q740.01 276.35 727.94 282.89Q715.86 289.42 708.14 300.11Q700.42 310.8 696.66 323.87Q692.9 336.93 692.9 350Q692.9 364.65 697.25 378.11Q701.61 391.57 709.92 402.07Q718.24 412.56 730.31 418.5Q742.39 424.44 757.44 424.44Q768.13 424.44 779.21 421.07Q790.3 417.71 799.41 410.18Q808.51 402.66 813.26 389.99L876.22 427.61Q867.91 448.2 848.5 462.85Q829.1 477.5 804.55 485.22Q780 492.94 755.85 492.94Q724.57 492.94 698.64 480.47Q672.7 467.99 653.89 447.21Q635.09 426.42 624.79 400.48Q614.5 374.55 614.5 347.62Z",
    # B
    "M1455.1 418.5Q1455.1 443.84 1441.44 459.68Q1427.78 475.52 1404.82 483.04Q1381.85 490.56 1354.13 490.56H1215.95V209.44H1379.08Q1398.88 209.44 1413.33 219.93Q1427.78 230.42 1435.5 247.05Q1443.22 263.68 1443.22 281.5Q1443.22 300.9 1433.13 319.12Q1423.03 337.33 1402.84 346.44Q1426.99 353.56 1441.04 371.38Q1455.1 389.2 1455.1 418.5ZM1376.7 402.66Q1376.7 395.53 1374.13 390.19Q1371.56 384.84 1367.2 381.68Q1362.84 378.51 1356.91 378.51H1293.16V425.63H1354.13Q1360.47 425.63 1365.62 422.86Q1370.76 420.08 1373.73 414.94Q1376.7 409.79 1376.7 402.66ZM1293.16 275.17V318.32H1345.82Q1350.97 318.32 1355.72 316.54Q1360.47 314.76 1363.64 310.01Q1366.8 305.26 1366.8 296.55Q1366.8 288.63 1364.23 284.07Q1361.66 279.52 1357.5 277.34Q1353.34 275.17 1348.19 275.17Z",
]


# --- the disco ball ---------------------------------------------------------
# Mirror tiles are not matte: each is a little flat mirror, so it is shaded by
# bouncing the camera ray off the facet and sampling whatever that bounced ray
# meets in the room. That is what gives a real ball its scattered, high
# contrast glitter rather than a smooth shaded sphere.
KEY = unit((-0.42, -0.70, 0.58))      # main light, high and to the left
FILL_L = unit((-0.92, -0.14, 0.37))   # cool bounce, left
FILL_R = unit((0.88, -0.10, 0.46))    # cool bounce, right

DARK = (54, 66, 92)                   # what a mirror sees away from the light
LIT = (255, 255, 255)


def room(ray):
    """Roughly how bright the room is along a reflected ray."""
    up = max(0.0, -ray[1])                              # y points down on screen
    v = 0.17 + 0.30 * up ** 1.3                         # lit ceiling
    v += 2.10 * max(0.0, dot(ray, KEY)) ** 20           # the key light itself
    v += 0.52 * max(0.0, dot(ray, KEY)) ** 3            # its broad falloff
    v += 0.42 * max(0.0, dot(ray, FILL_L)) ** 5
    v += 0.36 * max(0.0, dot(ray, FILL_R)) ** 5
    return v


def on_sphere(lat, lon):
    """lat/lon in degrees -> (screen point, outward normal), orthographic."""
    cx, cy, r = BALL
    a, b = math.radians(lat), math.radians(lon)
    n = (math.cos(a) * math.sin(b), -math.sin(a), math.cos(a) * math.cos(b))
    return (cx + r * n[0], cy + r * n[1]), n


def mirror_tiles():
    """Square-ish tiles in latitude rows, back faces dropped, each shaded."""
    cx, cy, r = BALL
    out = []
    rows = 17
    size = math.pi * r / rows                     # keeps tiles roughly square
    for i in range(rows):
        lat0 = -90.0 + 180.0 * i / rows
        lat1 = -90.0 + 180.0 * (i + 1) / rows
        mid = (lat0 + lat1) / 2.0
        cols = max(4, round(2 * math.pi * r * math.cos(math.radians(mid)) / size))
        for j in range(cols):
            lon0 = -180.0 + 360.0 * j / cols
            lon1 = -180.0 + 360.0 * (j + 1) / cols
            corners = [on_sphere(lat0, lon0), on_sphere(lat0, lon1),
                       on_sphere(lat1, lon1), on_sphere(lat1, lon0)]
            if min(c[1][2] for c in corners) <= 0.04:          # facing away
                continue

            pts = [c[0] for c in corners]
            mx = sum(p[0] for p in pts) / 4.0
            my = sum(p[1] for p in pts) / 4.0
            quad = [(mx + (p[0] - mx) * 0.9, my + (p[1] - my) * 0.9) for p in pts]

            # facet normal, jittered: mirror balls are glued by hand and no two
            # tiles sit at quite the same angle
            n = unit(tuple(sum(c[1][k] for c in corners) / 4.0
                           + random.uniform(-0.075, 0.075) for k in range(3)))
            ray = unit((2 * n[2] * n[0], 2 * n[2] * n[1], 2 * n[2] * n[2] - 1))

            v = room(ray)
            v *= 0.62 + 0.38 * n[2] ** 0.45        # edge-on tiles see the dark room
            v *= random.uniform(0.74, 1.26)        # tile to tile variation
            if random.random() < 0.07:             # the odd one catching a light
                v += random.uniform(0.35, 0.95)

            t = clamp(v)
            col = [DARK[k] + (LIT[k] - DARK[k]) * t for k in range(3)]
            if v > 1.0:                            # blown out highlight
                col = [min(255, c + (v - 1.0) * 90) for c in col]
            out.append((quad, hexcolour(col[0] * 0.99, col[1], col[2] * 1.03)))
    return out


# --- assembly ---------------------------------------------------------------
def rule_path(y, left=190.0, right=1410.0, half=9.0, taper=70.0):
    """A tapered chrome bar: a long lozenge, blunt in the middle, pointed at the ends."""
    return (f"M{fmt(left)},{fmt(y)} L{fmt(left + taper)},{fmt(y - half)} "
            f"L{fmt(right - taper)},{fmt(y - half)} L{fmt(right)},{fmt(y)} "
            f"L{fmt(right - taper)},{fmt(y + half)} L{fmt(left + taper)},{fmt(y + half)} Z")


def build(underline=False, spotlight=True, background=True):
    random.seed(SEED)
    cx, cy, r = BALL
    h = H + (UNDERLINE_EXTRA if underline else 0)

    ground = f'<rect width="{W}" height="{h}" fill="url(#bg)"/>' if background else ""
    halo = (f'<ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(r * 2.1)}" '
            f'ry="{fmt(r * 2.1)}" fill="url(#halo)"/>') if background else ""
    lift = "lift" if background else "liftFlat"
    metal = "silver" if background else "silverSoft"
    outline = ('stroke="url(#edge)" stroke-width="2.5"' if background
               else 'stroke="#2c3448" stroke-width="3" stroke-opacity="0.6"')


    rule = ""
    if underline:
        rule = (f'<path d="{rule_path(UNDERLINE_Y)}" fill="url(#rule)" '
                f'stroke="#ffffff" stroke-opacity="0.45" stroke-width="1.5" '
                f'filter="url(#{"lift" if background else "liftFlat"})"/>')

    letters = "".join(
        f'<path d="{d}" fill="url(#{metal})" fill-rule="evenodd" '
        f'{outline} stroke-linejoin="round"/>'
        for d in LETTERS
    )
    beams = "" if not spotlight else "".join(
        f'<polygon points="%s" fill="url(#{grad})" filter="url(#{blur})"/>'
        % " ".join(f"{fmt(x)},{fmt(y)}" for x, y in cone(SPREAD * k, h - LAMP_Y + 40))
        for k, grad, blur in ((1.0, "beam", "wide"), (0.66, "beam", "wide"),
                              (0.3, "beamCore", "soft"))
    )

    haze = []
    for _ in range(90 if spotlight else 0):
        y = random.uniform(0, h)
        half = (y - LAMP_Y) * math.tan(math.radians(SPREAD)) * 0.95
        x = LAMP_X + random.uniform(-half, half)
        if 6 < x < W - 6:
            haze.append(
                f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(random.uniform(1.3, 3.4))}" '
                f'fill="#eef4ff" opacity="{random.uniform(0.05, 0.2):.2f}"/>'
            )

    light = "" if not spotlight else f'''<!-- the spotlight: beam, the dust in it, and the pool it throws -->
  <g>
    {beams}
    <ellipse cx="{fmt(LAMP_X)}" cy="{h - 24}" rx="760" ry="120" fill="url(#pool)"/>
    <ellipse cx="{fmt(LAMP_X)}" cy="0" rx="300" ry="110" fill="url(#flare)"/>
    {"".join(haze)}
  </g>'''

    tiles = "".join(
        '<polygon points="%s" fill="%s"/>'
        % (" ".join(f"{fmt(x)},{fmt(y)}" for x, y in quad), colour)
        for quad, colour in mirror_tiles()
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="Jacob, in silver letters, with the O drawn as a disco ball">
  <title>JACOB</title>
  <defs>
    <radialGradient id="bg" cx="0.5" cy="0.45" r="0.78">
      <stop offset="0" stop-color="#202a4e"/>
      <stop offset="0.55" stop-color="#0e1529"/>
      <stop offset="1" stop-color="#05070f"/>
    </radialGradient>
    <linearGradient id="silver" x1="0" y1="{TOP}" x2="0" y2="{BOT}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.18" stop-color="#e8eef8"/>
      <stop offset="0.42" stop-color="#9aa5b8"/>
      <stop offset="0.5" stop-color="#727d92"/>
      <stop offset="0.58" stop-color="#f4f7fc"/>
      <stop offset="0.82" stop-color="#c3cddd"/>
      <stop offset="1" stop-color="#7a8598"/>
    </linearGradient>
    <linearGradient id="silverSoft" x1="0" y1="{TOP}" x2="0" y2="{BOT}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#f4f7fb"/>
      <stop offset="0.18" stop-color="#d7e0ee"/>
      <stop offset="0.42" stop-color="#8c99ae"/>
      <stop offset="0.5" stop-color="#626d82"/>
      <stop offset="0.58" stop-color="#e8eef7"/>
      <stop offset="0.82" stop-color="#b3bfd2"/>
      <stop offset="1" stop-color="#6f7a8d"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="{TOP}" x2="0" y2="{BOT}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0.25"/>
    </linearGradient>
    <linearGradient id="rule" x1="0" y1="{fmt(UNDERLINE_Y - 9)}" x2="0" y2="{fmt(UNDERLINE_Y + 9)}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.35" stop-color="#dde4f0"/>
      <stop offset="0.55" stop-color="#8a95a9"/>
      <stop offset="0.75" stop-color="#eef3fa"/>
      <stop offset="1" stop-color="#6f7a8d"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#cfe0ff" stop-opacity="0.42"/>
      <stop offset="0.55" stop-color="#8da8e0" stop-opacity="0.11"/>
      <stop offset="1" stop-color="#6a80c0" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bloom" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="#e8f0ff" stop-opacity="0.17"/>
      <stop offset="1" stop-color="#dce8ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="shade" cx="0.34" cy="0.28" r="0.82">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.15"/>
      <stop offset="0.5" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="0.85" stop-color="#050914" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#03060e" stop-opacity="0.5"/>
    </radialGradient>
    <linearGradient id="beam" gradientUnits="userSpaceOnUse" x1="0" y1="{LAMP_Y}" x2="0" y2="{h}">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.62"/>
      <stop offset="0.45" stop-color="#e6eeff" stop-opacity="0.29"/>
      <stop offset="0.8" stop-color="#cfdcff" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#bccfff" stop-opacity="0.07"/>
    </linearGradient>
    <linearGradient id="beamCore" gradientUnits="userSpaceOnUse" x1="0" y1="{LAMP_Y}" x2="0" y2="{h}">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.64"/>
      <stop offset="0.6" stop-color="#f0f5ff" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#dfe9ff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="gleam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="0.3" stop-color="#ffffff" stop-opacity="0.85"/>
      <stop offset="0.72" stop-color="#ffffff" stop-opacity="0.85"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="pool" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#e9f1ff" stop-opacity="0.29"/>
      <stop offset="0.6" stop-color="#c3d4ff" stop-opacity="0.1"/>
      <stop offset="1" stop-color="#a8bdf5" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="flare" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.74"/>
      <stop offset="0.45" stop-color="#dfeaff" stop-opacity="0.27"/>
      <stop offset="1" stop-color="#b9cdff" stop-opacity="0"/>
    </radialGradient>
    <filter id="wide" x="-30%" y="-20%" width="160%" height="150%">
      <feGaussianBlur stdDeviation="22"/>
    </filter>
    <filter id="sweep" x="-40%" y="-300%" width="180%" height="700%">
      <feGaussianBlur stdDeviation="17"/>
    </filter>
    <filter id="soft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="7"/>
    </filter>
    <filter id="lift" x="-25%" y="-45%" width="150%" height="190%">
      <feDropShadow dx="0" dy="0" stdDeviation="14" flood-color="#9fc0ff" flood-opacity="0.3"/>
      <feDropShadow dx="0" dy="9" stdDeviation="15" flood-color="#000000" flood-opacity="0.55"/>
    </filter>
    <filter id="liftFlat" x="-20%" y="-35%" width="140%" height="170%">
      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#000000" flood-opacity="0.3"/>
    </filter>
    <clipPath id="wordClip">
      {"".join(f'<path d="{d}" clip-rule="evenodd"/>' for d in LETTERS)}
    </clipPath>
    <clipPath id="ballClip">
      <circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}"/>
    </clipPath>
  </defs>

  {ground}

  {light}

  {halo}

  <g filter="url(#{lift})">{letters}</g>
  {rule}

  <!-- the gleam lying across the metal -->
  <g clip-path="url(#wordClip)">
    <g transform="rotate(-16 800 350)">
      <rect x="-300" y="236" width="2200" height="74" fill="url(#gleam)" opacity="{0.52 if spotlight else 0.4}" filter="url(#sweep)"/>
      <rect x="-300" y="334" width="2200" height="22" fill="url(#gleam)" opacity="{0.46 if spotlight else 0.36}" filter="url(#soft)"/>
    </g>
  </g>

  <g clip-path="url(#ballClip)">
    <circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}" fill="#05070f"/>
    {tiles}
    <ellipse cx="{fmt(cx - r * 0.34)}" cy="{fmt(cy - r * 0.44)}" rx="{fmt(r * 0.6)}" ry="{fmt(r * 0.5)}" fill="url(#bloom)" filter="url(#soft)"/>
    <circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}" fill="url(#shade)"/>
  </g>
  <circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}" fill="none" stroke="#ffffff" stroke-opacity="0.28" stroke-width="2.5"/>
</svg>
'''


if __name__ == "__main__":
    for name, underlined, lit, ground in (
            ("jacob-logo.svg", False, True, True),
            ("jacob-logo-underline.svg", True, True, True),
            ("jacob-logo-no-spotlight.svg", False, False, True),
            ("jacob-logo-transparent.svg", False, False, False)):
        open(name, "w").write(build(underlined, lit, ground))
        print("wrote", name)
