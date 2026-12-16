"""Art direction for The Healthier Choice Recovery site. Everything is drawn here, so it stays
consistent and deterministic (the same page always gets the same picture).

  sprout_svg()     the mark: a sprout whose two leaves make a heart (the brand's green heart)
  hero_leaf()      the mark, drawn in on load in page heroes
  watermark()      a large, faint sprout in the corner of mist sections
  scene()          a flat, layered drawing of the hills around the San Fernando Valley with the
                   California sun, used where a photograph would go until real photos are added
  interlude(...)   a full-width band partway down long pages: a scene plus a line about the setting

To use a real photo for a page instead of a scene, put it in site/img/ and set img= and alt= on
the page in content.py."""
import math
import zlib

# ───────────── the sprout-heart mark ─────────────
# viewBox 0 0 200 200; the stem meets both leaves at (100, 120)
BX, BY = 100, 120


def _leaf(side):
    """Outline, midrib and veins of one leaf. side = -1 (left) or 1 (right)."""
    s = side
    x = lambda v: BX + s * (v - BX)  # noqa: E731  mirror around the stem
    outline = (f"M{BX},{BY} C{x(60)},{105} {x(26)},{78} {x(40)},{48} "
               f"C{x(52)},{24} {x(84)},{26} {x(97)},{52} C{x(103)},{66} {x(104)},{94} {BX},{BY} Z")
    # midrib: quadratic from the stem to the leaf tip
    p0, p1, p2 = (BX, BY), (x(72), 92), (x(50), 46)
    mid = f"M{p0[0]},{p0[1]} Q{p1[0]},{p1[1]} {p2[0]},{p2[1]}"
    veins = []
    n = 6
    for i in range(n):
        t = .24 + .6 * i / (n - 1)
        mx = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        my = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        ln = 24 * math.sin(math.pi * t) + 3
        # outer veins sweep outward and up; short inner veins toward the notch
        for k, ang in ((1, 198), (-1, 292)):
            a = math.radians(ang if s > 0 else 180 - ang)
            ll = ln if k == 1 else ln * 0.42
            ex, ey = mx + math.cos(a) * ll, my + math.sin(a) * ll
            cx, cy = mx + math.cos(a) * ll * 0.35, my + math.sin(a) * ll * 0.35 - 3
            veins.append(f"M{mx:.1f},{my:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}")
    return outline, mid, veins


def sprout_svg(cls, title=""):
    lab = f'role="img" aria-label="{title}"' if title else 'aria-hidden="true" focusable="false"'
    parts = []
    i = 0
    for side in (-1, 1):
        outline, mid, veins = _leaf(side)
        parts.append(f'<path class="go" pathLength="1" d="{outline}"/>')
        parts.append(f'<path class="gv" style="--i:{i}" pathLength="1" d="{mid}"/>')
        i += 1
        for d in veins:
            parts.append(f'<path class="gv" style="--i:{i}" pathLength="1" d="{d}"/>')
            i += 1
    stem = f"M{BX},{BY} C{BX - 2},{BY + 22} {BX + 6},{BY + 46} {BX - 4},{BY + 70}"
    return f'<svg class="{cls}" viewBox="10 10 180 190" {lab}><g>{"".join(parts)}<path class="gs" pathLength="1" d="{stem}"/></g></svg>'


# kept for build.py, which calls the mark a leaf
leaf_svg = sprout_svg


def hero_leaf():
    return sprout_svg("gk gk-hero")


def watermark(seed):
    side = "l" if zlib.crc32(seed.encode()) % 2 else "r"
    return f'<div class="gwm gwm-{side}" aria-hidden="true">{sprout_svg("gk")}</div>'


# ───────────── scenes: the hills around the Valley ─────────────
MOODS = {
    #        sky        sun        far → near hills
    "dawn": ("#F8E6C6", "#F2B544", ["#D6E4C4", "#A7CB98", "#5E9874", "#1E4A3A"], "#12352B"),
    "day": ("#E7F0DF", "#F7CE7A", ["#C9DDB9", "#8CBE88", "#2B7449", "#12352B"], "#0A251D"),
    "dusk": ("#1B4537", "#F2B544", ["#2E6450", "#245442", "#18402F", "#0A251D"], "#061A14"),
}


def _ridge(rng, w, base, amp, n=7):
    """A smooth hill line: a few sines with phases from rng, closed to the bottom edge."""
    ph = [rng() * 6.28 for _ in range(4)]
    fr = [1 + rng() * 1.2, 2.2 + rng() * 1.5, 4 + rng() * 2, 7 + rng() * 3]
    am = [1, .45, .2, .08]
    pts = []
    steps = 48
    for i in range(steps + 1):
        u = i / steps
        y = base - amp * sum(a * math.sin(f * u * math.pi + p) for a, f, p in zip(am, fr, ph)) / 1.7
        pts.append((u * w, y))
    d = f"M0,{pts[0][1]:.1f} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts[1:])
    return d, pts


def _palm(x, ground, h, lean, col):
    top = (x + lean, ground - h)
    trunk = f'<path d="M{x:.1f},{ground:.1f} Q{x + lean * .2:.1f},{ground - h * .55:.1f} {top[0]:.1f},{top[1]:.1f}" stroke="{col}" stroke-width="{max(2, h / 34):.1f}" fill="none" stroke-linecap="round"/>'
    fr = []
    for k, (a, l) in enumerate(((200, .34), (230, .3), (265, .22), (300, .3), (330, .34), (160, .26), (20, .26))):
        r = math.radians(a)
        ex, ey = top[0] + math.cos(r) * h * l, top[1] + math.sin(r) * h * l * .7 + h * .06
        cx, cy = top[0] + math.cos(r) * h * l * .5, top[1] - h * .05
        fr.append(f'<path d="M{top[0]:.1f},{top[1]:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}" stroke="{col}" stroke-width="{max(1.6, h / 46):.1f}" fill="none" stroke-linecap="round"/>')
    return trunk + "".join(fr)


def scene(seed, mood=None, title="", w=800, h=600, palms=True, sun_x=None, sun_y=None, cls="scene", palm_min=.12):
    """Flat layered hills with a sun. seed picks the shapes; mood picks the colors."""
    c = zlib.crc32(seed.encode())
    state = [c or 1]

    def rng():
        state[0] = (state[0] * 1103515245 + 12345) & 0x7FFFFFFF
        return state[0] / 0x7FFFFFFF

    mood = mood or ("dawn", "day", "dusk")[c % 3]
    sky, sun, hills, ink = MOODS[mood]
    sx = w * (.25 + rng() * .5)
    if sun_x is not None:
        sx = w * sun_x
    sy = h * (.3 + rng() * .14)
    if sun_y is not None:
        sy = h * sun_y
    sr = min(w, h) * (.11 + rng() * .05)
    out = [f'<rect width="{w}" height="{h}" fill="{sky}"/>', f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="{sun}"/>']
    # thin sun rings, the one flourish
    for k in (1.35, 1.7):
        out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr * k:.1f}" fill="none" stroke="{sun}" stroke-opacity=".35" stroke-width="1.5"/>')
    bases = [h * .5, h * .62, h * .74, h * .86]
    amps = [h * .1, h * .09, h * .07, h * .05]
    near_pts = None
    for i, (col, b, a) in enumerate(zip(hills, bases, amps)):
        d, pts = _ridge(rng, w, b, a)
        out.append(f'<path d="{d} L{w},{h} L0,{h} Z" fill="{col}"/>')
        if i == 2:
            near_pts = pts
    if palms and near_pts:
        for k in range(2 + c % 2):
            u = palm_min + rng() * (.88 - palm_min)
            idx = int(u * (len(near_pts) - 1))
            gx, gy = near_pts[idx]
            out.append(_palm(gx, gy + 2, h * (.2 + rng() * .12), (rng() - .4) * h * .05, hills[3] if mood != "dusk" else ink))
    lab = f'role="img" aria-label="{title}"' if title else 'aria-hidden="true" focusable="false"'
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" {lab}>{"".join(out)}</svg>'


def interlude(page, prefix):
    if page.get("no_interlude"):
        return ""
    return (f'<section class="interlude" aria-label="Where we are"><div class="wrap ilg">'
            f'<div class="iltx rv"><p class="kickd">The setting</p>'
            f'<p class="ilq">Care in Sherman Oaks, a short drive from across Los Angeles.</p>'
            f'<p class="ilc">Outpatient care means you sleep at home or in sober living and come to us for treatment. Our Morrison Street office sits just off the 101 and the 405.</p></div>'
            f'<figure class="ilf rv">{scene(page["path"] + "il", mood="dusk")}<figcaption>The Valley at dusk</figcaption></figure>'
            f'{sprout_svg("gk gk-il")}</div></section>')


# ───────────── THC brand art (December 2026 redesign) ─────────────
# Photos from the client's current site, in site/img/. Swap in their own photography by adding files
# here and to PHOTOS: (file stem, alt text, focal point for object-position).
PHOTOS = {
    "circle": ("A counselor talking with a small group of adults in a bright room", "55% 30%"),
    "smile": ("A smiling woman taking part in a group session", "72% 35%"),
    "support": ("A woman resting a hand on a man's shoulder in a support group", "60% 40%"),
}
ORDER = ["circle", "smile", "support"]


def pick(seed):
    return seed if seed in PHOTOS else ORDER[zlib.crc32(seed.encode()) % len(ORDER)]


def photo(seed, prefix, eager=False, cls="ph"):
    k = pick(seed)
    alt, pos = PHOTOS[k]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="{prefix}img/{k}.jpg" alt="{alt}" style="object-position:{pos}" {load}>'


def hero_mark(prefix):
    return f'<img class="hmark" src="{prefix}img/mark.png" alt="" aria-hidden="true">'


def watermark(seed, prefix=""):
    side = "l" if zlib.crc32(seed.encode()) % 2 else "r"
    return f'<div class="gwm gwm-{side}" aria-hidden="true"><img src="{prefix}img/mark.png" alt=""></div>'


def interlude(page, prefix):
    if page.get("no_interlude"):
        return ""
    return (f'<section class="interlude" aria-label="Where we are"><div class="wrap ilg">'
            f'<div class="iltx rv"><p class="kickd">You are not alone</p>'
            f'<p class="ilq">Real people, real support, in Sherman Oaks.</p>'
            f'<p class="ilc">Outpatient care means you sleep at home or in sober living, and come to us for treatment. Our Morrison Street office sits just off the 101 and the 405.</p></div>'
            f'<figure class="ilf rv">{photo(page["path"] + "il", prefix)}</figure></div></section>')
