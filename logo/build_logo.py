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
TOP, BOT = 220.0, 480.0               # cap band of the letters
BALL = (1049.0, 350.0, 160.0)         # centre x, centre y, radius

# The spotlight. Its source sits well above the artboard so the beam is already
# spread by the time it enters the frame: only the light is drawn, never a lamp.
LAMP_X, LAMP_Y = 800.0, -300.0
SPREAD = 46.0                         # half-angle of the cone, in degrees

# A version with the name underlined is a little taller, to keep the margins even.
UNDERLINE_Y = 564.0                   # centre line of the rule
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
# A bold geometric face. Each glyph is a filled path; counters are extra
# subpaths knocked out with the even-odd rule.
LETTERS = [
    # J : stem into a hook
    "M257,220 H317 V390 A90,90 0 0 1 137,390 H197 A30,30 0 0 0 257,390 Z",
    # A : splayed legs, flat apex, triangular counter
    "M351,480 L436,220 L496,220 L581,480 L521,480 L508,440 L424,440 L411,480 Z "
    "M442,385 L490,385 L466,312 Z",
    # C : open ring, terminals cut on the diagonal
    "M826.9,266.4 A120,130 0 1 0 826.9,433.6 L781,395 A60,70 0 1 1 781,305 Z",
    # B : stem with two bowls
    "M1243,220 H1373 A62,65 0 0 1 1373,350 H1398 A65,65 0 0 1 1398,480 H1243 Z "
    "M1305,265 H1357.5 A32.5,32.5 0 0 1 1357.5,330 H1305 Z "
    "M1305,370 H1385.5 A32.5,32.5 0 0 1 1385.5,435 H1305 Z",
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


def build(underline=False):
    random.seed(SEED)
    cx, cy, r = BALL
    h = H + (UNDERLINE_EXTRA if underline else 0)

    rule = ""
    if underline:
        rule = (f'<path d="{rule_path(UNDERLINE_Y)}" fill="url(#rule)" '
                f'stroke="#ffffff" stroke-opacity="0.45" stroke-width="1.5" '
                f'filter="url(#lift)"/>')

    letters = "".join(
        f'<path d="{d}" fill="url(#silver)" fill-rule="evenodd" '
        f'stroke="url(#edge)" stroke-width="2.5" stroke-linejoin="round"/>'
        for d in LETTERS
    )
    beams = "".join(
        f'<polygon points="%s" fill="url(#{grad})" filter="url(#{blur})"/>'
        % " ".join(f"{fmt(x)},{fmt(y)}" for x, y in cone(SPREAD * k, h - LAMP_Y + 40))
        for k, grad, blur in ((1.0, "beam", "wide"), (0.66, "beam", "wide"),
                              (0.3, "beamCore", "soft"))
    )

    haze = []
    for _ in range(90):
        y = random.uniform(0, h)
        half = (y - LAMP_Y) * math.tan(math.radians(SPREAD)) * 0.95
        x = LAMP_X + random.uniform(-half, half)
        if 6 < x < W - 6:
            haze.append(
                f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(random.uniform(1.3, 3.4))}" '
                f'fill="#eef4ff" opacity="{random.uniform(0.05, 0.2):.2f}"/>'
            )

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
    <clipPath id="wordClip">
      {"".join(f'<path d="{d}" clip-rule="evenodd"/>' for d in LETTERS)}
    </clipPath>
    <clipPath id="ballClip">
      <circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}"/>
    </clipPath>
  </defs>

  <rect width="{W}" height="{h}" fill="url(#bg)"/>

  <!-- the spotlight: beam, the dust hanging in it, and the pool it throws -->
  <g>
    {beams}
    <ellipse cx="{fmt(LAMP_X)}" cy="{h - 24}" rx="760" ry="120" fill="url(#pool)"/>
    <ellipse cx="{fmt(LAMP_X)}" cy="0" rx="300" ry="110" fill="url(#flare)"/>
    {"".join(haze)}
  </g>

  <ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(r * 2.1)}" ry="{fmt(r * 2.1)}" fill="url(#halo)"/>

  <g filter="url(#lift)">{letters}</g>
  {rule}

  <!-- the gleam the spotlight lays across the metal -->
  <g clip-path="url(#wordClip)">
    <g transform="rotate(-16 800 350)">
      <rect x="-300" y="236" width="2200" height="74" fill="url(#gleam)" opacity="0.52" filter="url(#sweep)"/>
      <rect x="-300" y="334" width="2200" height="22" fill="url(#gleam)" opacity="0.46" filter="url(#soft)"/>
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
    for name, underlined in (("jacob-logo.svg", False),
                             ("jacob-logo-underline.svg", True)):
        open(name, "w").write(build(underlined))
        print("wrote", name)
