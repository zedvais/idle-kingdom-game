# Big pictures (2:1): Keep levels, Estate buildings, holdings, realm tiers.
# Grid: 200 wide, 100 tall. Moody dusk light, lit windows.
import math, random
from painter import shade, mix

SKY_TOP = (16, 22, 44); SKY_MID = (54, 58, 96); SKY_LOW = (214, 132, 84)
STONE = (126, 126, 138); STONE_D = (70, 72, 86); STONE_L = (162, 160, 168)
WOOD = (126, 86, 54); WOOD_D = (70, 46, 30); ROOF = (150, 58, 46); ROOF_D = (86, 30, 28)
SLATE = (70, 84, 110); SLATE_D = (38, 46, 64); GOLD = (240, 196, 80); GOLD_D = (160, 110, 30)
GRASS = (54, 82, 50); GRASS_D = (26, 44, 30); LIGHT = (255, 200, 110); WATER = (60, 100, 140)
DIRT = (110, 86, 60); DARK = (18, 18, 26); SNOW = (220, 226, 236); LAVA = (255, 110, 40)

S = {}
def scene(name):
    def deco(fn):
        S[name] = fn
        return fn
    return deco

def grad(a, b, ang=90):
    return (a, b, ang)

def backdrop(p, sky=(SKY_TOP, SKY_MID, SKY_LOW), hills=((40, 52, 74), (30, 40, 56)), ground=(GRASS, GRASS_D), seed=1, moon=True):
    rnd = random.Random(seed)
    top, mid, low = sky
    p.rrect(100, 30, 204, 62, 0, (top, mid), sil=False)
    p.rrect(100, 66, 204, 40, 0, (mid, low), sil=False)
    for _ in range(40):
        p.circle(rnd.uniform(0, 200), rnd.uniform(2, 40), rnd.uniform(0.2, 0.5), (255, 250, 230), rnd.uniform(0.3, 0.9), False)
    if moon:
        p.glow(160, 18, 22, (255, 240, 200), 0.25)
        p.circle(160, 18, 4.5, (250, 244, 224), 0.95, False)
    for layer, col in enumerate(hills):
        pts = [(-2, 100)]
        base = 62 + layer * 8
        for i in range(0, 41):
            x = i * 5
            y = base - 10 * math.sin(i * 0.33 + seed + layer) - 5 * math.sin(i * 0.9 + layer * 2)
            pts.append((x, y))
        pts.append((202, 100))
        p.poly(pts, (col, shade(col, -0.3)), sil=False)
    p.p_ground = ground
    p.poly([(-2, 82), (60, 78), (140, 80), (202, 77), (202, 100), (-2, 100)], (ground[0], ground[1]), sil=False)

def finish_scene(p):
    # vignette and warm horizon haze
    p.glow(100, 50, 150, DARK, 0.0)
    import numpy as np
    d = np.sqrt(((p.ux - 100) / 120) ** 2 + ((p.uy - 50) / 70) ** 2)
    m = np.clip((d - 0.55) / 0.6, 0, 1) * 0.55
    fill = np.broadcast_to(np.array(DARK, np.float32), p.rgb.shape)
    p.paint(m, fill, 1, False)

def window(p, x, y, w=3, h=5, lit=True):
    if lit:
        p.glow(x, y, w * 3, LIGHT, 0.35)
        p.rrect(x, y, w, h, w / 2, (shade(LIGHT, 0.3), (230, 140, 50)), sil=False)
    else:
        p.rrect(x, y, w, h, w / 2, DARK, sil=False)

def blocks(p, x, base, w, h, col):
    for row, y in enumerate(range(int(base - h) + 4, int(base), 5)):
        off = 0 if row % 2 else 4
        for bx in range(int(x - w / 2) + off, int(x + w / 2), 8):
            p.line([(bx, y), (bx, y + 4)], 0.5, shade(col, -0.25), 0.5, False)
        p.line([(x - w / 2, y), (x + w / 2, y)], 0.5, shade(col, -0.25), 0.5, False)

def wall(p, x, base, w, h, col=STONE, lines=True):
    p.rrect(x, base - h / 2, w, h, 0.3, (shade(col, 0.15), shade(col, -0.35)), sil=False)
    if lines:
        blocks(p, x, base, w, h, col)

def roof(p, x, base, w, h, col=ROOF):
    p.poly([(x - w / 2 - 2, base), (x, base - h), (x + w / 2 + 2, base)], (shade(col, 0.2), shade(col, -0.4), 0), sil=False)
    p.line([(x, base - h), (x + w / 2 + 2, base)], 0.8, shade(col, -0.5), 0.6, False)

def merlons(p, x, top, w, col=STONE):
    n = max(2, int(w / 6))
    step = w / n
    for i in range(n):
        if i % 2 == 0:
            p.rrect(x - w / 2 + step * (i + 0.5), top - 2, step * 0.9, 4, 0.2, (shade(col, 0.1), shade(col, -0.3)), sil=False)

def tower(p, x, base, w, h, col=STONE, cap="cone", capcol=SLATE, windows=2, flag=None):
    wall(p, x, base, w, h, col)
    top = base - h
    if cap == "cone":
        roof(p, x, top, w + 2, w * 1.3, capcol)
    elif cap == "crenel":
        p.rrect(x, top - 1, w + 3, 3, 0.3, (shade(col, 0.2), shade(col, -0.3)), sil=False)
        merlons(p, x, top - 2, w + 3, col)
    for i in range(windows):
        window(p, x, top + 8 + i * 10, 2.4, 4.5)
    if flag:
        ftop = top - (w * 1.3 if cap == "cone" else 4)
        p.line([(x, ftop), (x, ftop - 10)], 0.6, WOOD_D, sil=False)
        p.poly([(x, ftop - 10), (x + 8, ftop - 8), (x, ftop - 6)], flag, sil=False)

def gate(p, x, base, w, h):
    p.poly(p.ellipse_pts(x, base - h + w / 2, w / 2, w / 2, 0, 24, 180, 360) + [(x + w / 2, base), (x - w / 2, base)], DARK, sil=False)
    p.glow(x, base - 3, w, LIGHT, 0.25)

def house(p, x, base, w, h, wallc=(200, 180, 140), roofc=ROOF, lit=True):
    p.rrect(x, base - h / 2, w, h, 0.3, (wallc, shade(wallc, -0.4)), sil=False)
    for bx in (x - w / 2 + 1, x + w / 2 - 1):
        p.line([(bx, base), (bx, base - h)], 0.8, WOOD_D, sil=False)
    p.line([(x - w / 2, base - h + 0.5), (x + w / 2, base - h + 0.5)], 0.8, WOOD_D, sil=False)
    roof(p, x, base - h, w, h * 0.8, roofc)
    window(p, x - w / 4, base - h / 2, 2.5, 3, lit)
    p.rrect(x + w / 5, base - 3, 3.5, 6, 0.5, WOOD_D, sil=False)

def tree(p, x, base, s=1, kind="pine", col=(40, 74, 50)):
    p.rrect(x, base - 3 * s, 2 * s, 6 * s, 0.3, WOOD_D, sil=False)
    if kind == "pine":
        for i, (w, y) in enumerate(((10, 6), (8, 12), (5.5, 17))):
            p.poly([(x - w * s, base - y * s + 4 * s), (x, base - (y + 9) * s), (x + w * s, base - y * s + 4 * s)], (shade(col, 0.1), shade(col, -0.4)), sil=False)
    else:
        p.circle(x, base - 12 * s, 8 * s, (shade(col, 0.15), shade(col, -0.35)), sil=False)

def palisade(p, x1, x2, base, h):
    x = x1
    while x <= x2:
        p.poly([(x - 1.6, base), (x - 1.6, base - h + 2), (x, base - h - 1), (x + 1.6, base - h + 2), (x + 1.6, base)], (shade(WOOD, 0.1), WOOD_D, 0), sil=False)
        x += 3.4

def smoke(p, x, y):
    for i in range(4):
        p.circle(x + i * 2.5, y - i * 5, 2 + i, (120, 120, 130), 0.25 - i * 0.05, False)

def field(p, x1, x2, base, rows=5, col=(200, 170, 70)):
    for i in range(rows):
        y = base - 1 - i * 2.2
        p.line([(x1 + i * 3, y), (x2 - i * 3, y)], 1.4, shade(col, -0.1 * i), sil=False)

def river(p, y=90):
    p.poly([(-2, y - 3), (60, y - 5), (140, y - 4), (202, y - 6), (202, y + 6), (-2, y + 6)], (shade(WATER, 0.2), shade(WATER, -0.4)), sil=False)
    for x in range(10, 200, 22):
        p.line([(x, y), (x + 8, y)], 0.6, (200, 220, 240), 0.5, False)

def rocks(p, x, base, s=1, col=STONE):
    p.poly([(x - 18 * s, base), (x - 12 * s, base - 14 * s), (x - 2 * s, base - 20 * s), (x + 10 * s, base - 12 * s), (x + 18 * s, base)], (shade(col, 0.15), shade(col, -0.4)), sil=False)
    p.line([(x - 2 * s, base - 20 * s), (x + 2 * s, base - 6 * s)], 0.6, shade(col, -0.45), 0.7, False)

def ground_line(p, base=84):
    pass

# ---------------------------------------------------------------- Keep levels

@scene("keep1")  # Timber Hall
def _(p):
    backdrop(p, seed=1)
    for x in (20, 36, 172, 186):
        tree(p, x, 84, 1.3)
    house(p, 100, 84, 46, 18, (150, 110, 70), ROOF)
    window(p, 88, 74); window(p, 112, 74)
    house(p, 64, 86, 18, 10, (170, 130, 90), (110, 70, 40))
    smoke(p, 112, 54)
    finish_scene(p)

@scene("keep2")  # Palisade Fort
def _(p):
    backdrop(p, seed=2)
    tree(p, 14, 84, 1.2); tree(p, 190, 84, 1.3)
    house(p, 100, 78, 36, 16, (150, 110, 70))
    tower(p, 132, 80, 10, 28, WOOD, "cone", ROOF, 1)
    palisade(p, 36, 164, 88, 16)
    p.rrect(100, 80, 14, 16, 0.5, WOOD_D, sil=False)
    finish_scene(p)

@scene("keep3")  # Stone Tower
def _(p):
    backdrop(p, seed=3)
    tower(p, 100, 84, 26, 52, STONE, "crenel", SLATE, 3, (200, 40, 40))
    house(p, 70, 86, 18, 10, (180, 150, 110))
    palisade(p, 40, 64, 88, 10); palisade(p, 136, 166, 88, 10)
    tree(p, 180, 86, 1.2)
    finish_scene(p)

@scene("keep4")  # Motte Castle
def _(p):
    backdrop(p, seed=4)
    p.poly([(50, 90), (80, 64), (120, 64), (150, 90)], (GRASS, GRASS_D), sil=False)
    tower(p, 100, 66, 30, 34, STONE, "crenel", SLATE, 2, (200, 40, 40))
    palisade(p, 20, 60, 92, 12); palisade(p, 140, 184, 92, 12)
    house(p, 36, 92, 14, 8); house(p, 166, 92, 14, 8)
    finish_scene(p)

@scene("keep5")  # Curtain-Wall Keep
def _(p):
    backdrop(p, seed=5)
    wall(p, 100, 86, 120, 18)
    merlons(p, 100, 68, 120)
    for x in (40, 160):
        tower(p, x, 88, 16, 32, STONE, "cone", SLATE, 2)
    tower(p, 100, 70, 30, 40, STONE_L, "crenel", SLATE, 3, (200, 40, 40))
    gate(p, 100, 86, 10, 12)
    finish_scene(p)

@scene("keep6")  # Fortress of the Vale
def _(p):
    backdrop(p, seed=6)
    river(p, 93)
    wall(p, 100, 86, 150, 20)
    merlons(p, 100, 66, 150)
    for x in (26, 70, 130, 174):
        tower(p, x, 88, 14, 34, STONE, "cone", SLATE, 2, (40, 80, 180) if x in (70, 130) else None)
    tower(p, 100, 66, 34, 46, STONE_L, "crenel", SLATE, 3, (200, 40, 40))
    gate(p, 100, 86, 12, 14)
    finish_scene(p)

@scene("keep7")  # Highcrown Citadel
def _(p):
    backdrop(p, sky=((12, 16, 36), (60, 50, 100), (240, 150, 90)), seed=7)
    p.poly([(30, 92), (60, 60), (140, 60), (170, 92)], ((90, 90, 104), (50, 50, 62)), sil=False)
    wall(p, 100, 64, 110, 14, STONE_L)
    merlons(p, 100, 50, 110, STONE_L)
    for x in (50, 80, 120, 150):
        tower(p, x, 66, 12, 38, STONE_L, "cone", SLATE, 3)
    tower(p, 100, 56, 22, 30, STONE_L, "cone", SLATE, 2, GOLD)
    finish_scene(p)

@scene("keep8")  # Sunspire Palace
def _(p):
    backdrop(p, sky=((20, 20, 50), (120, 70, 110), (255, 180, 90)), seed=8, moon=False)
    p.glow(100, 40, 70, (255, 210, 140), 0.35)
    wall(p, 100, 86, 150, 22, (196, 186, 170))
    for x in (30, 60, 140, 170):
        tower(p, x, 88, 12, 44, (206, 196, 178), "cone", (60, 90, 170), 3, GOLD)
    tower(p, 100, 70, 26, 34, (214, 204, 186), "cone", GOLD, 2)
    p.poly([(98, 6), (100, 0), (102, 6)], GOLD, sil=False)
    gate(p, 100, 86, 14, 16)
    finish_scene(p)

# ---------------------------------------------------------------- Estate buildings

@scene("lumbercamp")
def _(p):
    backdrop(p, seed=11)
    for x, s in ((14, 1.4), (30, 1.2), (164, 1.3), (182, 1.5), (196, 1.2)):
        tree(p, x, 84, s)
    house(p, 100, 84, 34, 14, (150, 110, 70), (110, 70, 40))
    for i in range(4):
        p.rrect(60, 86 - i * 3, 26, 3, 1.5, ((170, 120, 80), WOOD_D), sil=False)
    p.rrect(138, 84, 6, 6, 1, ((160, 120, 80), WOOD_D), sil=False)
    p.line([(136, 76), (142, 82)], 1, (180, 190, 200), sil=False)
    smoke(p, 108, 60)
    finish_scene(p)

@scene("quarry")
def _(p):
    backdrop(p, seed=12, ground=((110, 100, 90), (60, 56, 52)))
    rocks(p, 60, 86, 2.2); rocks(p, 140, 86, 2.6, STONE_L)
    for x, y in ((90, 88), (100, 90), (110, 88)):
        p.rrect(x, y, 8, 5, 0.5, (STONE_L, STONE_D), sil=False)
    p.line([(160, 86), (170, 50)], 1.2, WOOD_D, sil=False)
    p.line([(170, 50), (130, 56)], 1, WOOD_D, sil=False)
    p.line([(134, 56), (134, 70)], 0.4, (200, 200, 200), sil=False)
    p.rrect(134, 72, 5, 4, 0.5, STONE, sil=False)
    finish_scene(p)

@scene("farm")
def _(p):
    backdrop(p, seed=13)
    field(p, 10, 90, 96, 6)
    field(p, 120, 196, 96, 6, (120, 150, 60))
    house(p, 100, 84, 26, 12, (200, 180, 140))
    p.rrect(140, 74, 18, 20, 1, ((150, 50, 40), (90, 30, 26)), sil=False)
    roof(p, 140, 64, 18, 10, (90, 30, 26))
    tree(p, 180, 84, 1.2, "round")
    finish_scene(p)

@scene("mine")
def _(p):
    backdrop(p, seed=14, ground=((90, 80, 76), (50, 44, 42)))
    p.poly([(40, 90), (70, 40), (100, 30), (140, 44), (170, 90)], ((110, 106, 110), (60, 58, 66)), sil=False)
    p.poly(p.ellipse_pts(104, 76, 12, 14, 0, 24, 180, 360) + [(116, 90), (92, 90)], DARK, sil=False)
    p.glow(104, 80, 14, LIGHT, 0.3)
    for x in (91, 117):
        p.rrect(x, 78, 3, 24, 0.3, (WOOD, WOOD_D), sil=False)
    p.rrect(104, 66, 30, 3, 0.3, (WOOD, WOOD_D), sil=False)
    p.line([(40, 94), (100, 90)], 1, (140, 140, 150), sil=False)
    p.rrect(62, 88, 12, 6, 1, ((120, 90, 60), WOOD_D), sil=False)
    for x in (64, 70):
        p.circle(x - 2, 86, 2, (160, 160, 180), sil=False)
    finish_scene(p)

@scene("storehouse")
def _(p):
    backdrop(p, seed=15)
    p.rrect(100, 74, 60, 24, 0.5, ((170, 130, 90), WOOD_D), sil=False)
    roof(p, 100, 62, 60, 14, (110, 70, 40))
    p.rrect(100, 78, 14, 16, 0.5, WOOD_D, sil=False)
    for x in (52, 60, 148):
        p.rrect(x, 84, 7, 8, 1, ((170, 120, 80), WOOD_D), sil=False)
    p.ellipse(156, 82, 5, 6, ((150, 100, 60), WOOD_D), sil=False)
    window(p, 80, 72); window(p, 120, 72)
    finish_scene(p)

@scene("granary")
def _(p):
    backdrop(p, seed=16)
    field(p, 10, 70, 96, 5)
    p.rrect(110, 72, 30, 28, 0.5, ((200, 180, 140), (120, 100, 70)), sil=False)
    p.poly(p.ellipse_pts(110, 58, 17, 12, 0, 24, 180, 360), ((150, 60, 40), (90, 30, 26)), sil=False)
    for i in range(3):
        p.ellipse(150 + i * 9, 84, 5, 6, ((220, 200, 150), (150, 120, 80)), sil=False)
    window(p, 110, 70)
    finish_scene(p)

@scene("cellar")
def _(p):
    backdrop(p, seed=17)
    p.poly([(60, 88), (80, 66), (120, 66), (140, 88)], (GRASS, GRASS_D), sil=False)
    p.poly(p.ellipse_pts(100, 84, 14, 12, 0, 24, 180, 360) + [(114, 90), (86, 90)], (STONE, STONE_D), sil=False)
    p.poly(p.ellipse_pts(100, 84, 10, 9, 0, 24, 180, 360) + [(110, 90), (90, 90)], DARK, sil=False)
    p.glow(100, 84, 10, LIGHT, 0.4)
    p.rrect(100, 86, 14, 3, 0.3, (WOOD, WOOD_D), sil=False)
    tree(p, 40, 84, 1.3); tree(p, 160, 84, 1.3, "round")
    finish_scene(p)

@scene("walls")
def _(p):
    backdrop(p, seed=18)
    wall(p, 100, 88, 200, 26)
    merlons(p, 100, 62, 200)
    for x in (40, 160):
        tower(p, x, 90, 18, 40, STONE, "crenel", SLATE, 2)
    gate(p, 100, 88, 14, 18)
    finish_scene(p)

@scene("towers")
def _(p):
    backdrop(p, seed=19)
    wall(p, 100, 90, 200, 12)
    for x in (50, 100, 150):
        tower(p, x, 90, 20, 50 + (10 if x == 100 else 0), STONE, "cone", SLATE, 3, (200, 40, 40))
    for x in (46, 96, 146):
        p.line([(x, 46), (x - 20, 30)], 0.3, (220, 220, 220), 0.6, False)
    finish_scene(p)

# ---------------------------------------------------------------- Holdings

@scene("field")
def _(p):
    backdrop(p, seed=21)
    field(p, 0, 200, 98, 8)
    house(p, 160, 82, 18, 10)
    tree(p, 30, 82, 1.2, "round")
    finish_scene(p)

@scene("mill")
def _(p):
    backdrop(p, seed=22)
    river(p, 93)
    p.rrect(100, 72, 22, 30, 0.5, ((210, 200, 180), (130, 120, 100)), sil=False)
    roof(p, 100, 57, 22, 12, (110, 70, 40))
    hub = (100, 52)
    for a in (20, 110, 200, 290):
        r = math.radians(a)
        p.rrect(hub[0] + math.cos(r) * 14, hub[1] + math.sin(r) * 14, 28, 5, 0.3, ((230, 220, 200), (150, 140, 120)), deg=a, sil=False)
    p.circle(*hub, 2.5, WOOD_D, sil=False)
    window(p, 100, 74)
    field(p, 130, 196, 88, 4)
    finish_scene(p)

@scene("tavern")
def _(p):
    backdrop(p, seed=23)
    house(p, 100, 86, 50, 24, (190, 160, 120), ROOF)
    window(p, 84, 76); window(p, 116, 76); window(p, 100, 66)
    p.line([(132, 66), (142, 66)], 0.8, WOOD_D, sil=False)
    p.rrect(140, 71, 8, 8, 1, ((220, 180, 90), (150, 110, 40)), sil=False)
    p.rrect(60, 86, 8, 8, 2, ((150, 100, 60), WOOD_D), sil=False)
    smoke(p, 116, 50)
    finish_scene(p)

@scene("smithy")
def _(p):
    backdrop(p, seed=24)
    house(p, 96, 86, 44, 18, (140, 130, 120), SLATE)
    p.rrect(124, 64, 8, 30, 0.3, (STONE, STONE_D), sil=False)
    smoke(p, 124, 46)
    p.glow(90, 80, 20, LAVA, 0.5)
    p.rrect(90, 80, 14, 10, 1, (LAVA, (180, 50, 20)), sil=False)
    p.poly([(140, 88), (156, 88), (152, 82), (160, 80), (136, 80), (144, 82)], ((80, 84, 96), (40, 42, 50)), sil=False)
    finish_scene(p)

@scene("quarry_h")
def _(p):
    S["quarry"](p)

@scene("tollbridge")
def _(p):
    backdrop(p, seed=26)
    river(p, 90)
    p.poly([(30, 84), (60, 72), (140, 72), (170, 84), (160, 84), (136, 76), (64, 76), (40, 84)], (STONE, STONE_D), sil=False)
    for x in (70, 100, 130):
        p.poly(p.ellipse_pts(x, 86, 9, 9, 0, 24, 180, 360) + [(x + 9, 86)], DARK, 0.6, False)
    tower(p, 100, 74, 14, 22, STONE, "cone", ROOF, 1, (200, 40, 40))
    p.rrect(60, 70, 1, 8, 0, WOOD_D, sil=False)
    finish_scene(p)

@scene("markethall")
def _(p):
    backdrop(p, seed=27)
    p.rrect(100, 70, 76, 24, 0.5, ((200, 180, 140), (120, 100, 70)), sil=False)
    roof(p, 100, 58, 76, 16, ROOF)
    for x in range(70, 132, 12):
        p.poly(p.ellipse_pts(x, 82, 4.5, 6, 0, 16, 180, 360) + [(x + 4.5, 86), (x - 4.5, 86)], DARK, sil=False)
        p.glow(x, 82, 6, LIGHT, 0.25)
    for x, c in ((40, (200, 60, 50)), (160, (60, 110, 200))):
        p.poly([(x - 12, 76), (x + 12, 76), (x + 14, 80), (x - 14, 80)], c, sil=False)
        p.rrect(x, 85, 24, 6, 0.5, (WOOD, WOOD_D), sil=False)
    finish_scene(p)

@scene("glassworks")
def _(p):
    backdrop(p, seed=28)
    house(p, 100, 86, 44, 20, (150, 140, 130), SLATE)
    p.poly(p.ellipse_pts(140, 72, 12, 16, 0, 24, 180, 360) + [(152, 86), (128, 86)], ((160, 100, 80), (90, 50, 40)), sil=False)
    p.glow(140, 78, 12, LAVA, 0.5)
    p.circle(140, 80, 3, LAVA, sil=False)
    smoke(p, 140, 52)
    for x, c in ((70, (90, 200, 220)), (78, (200, 120, 220)), (86, (120, 220, 140))):
        p.ellipse(x, 84, 2.5, 4, c, alpha=0.85, sil=False)
    finish_scene(p)

@scene("mint")
def _(p):
    backdrop(p, seed=29)
    p.poly([(56, 60), (100, 42), (144, 60)], ((220, 210, 190), (140, 130, 110)), sil=False)
    p.rrect(100, 62, 92, 5, 0.3, ((230, 220, 200), (150, 140, 120)), sil=False)
    for x in range(62, 140, 13):
        p.rrect(x, 74, 5, 20, 0.3, ((240, 232, 214), (160, 150, 130)), sil=False)
    p.rrect(100, 86, 96, 5, 0.3, ((210, 200, 180), (130, 120, 100)), sil=False)
    p.glow(100, 74, 30, GOLD, 0.35)
    for i, (x, y) in enumerate(((150, 88), (156, 86), (162, 88), (156, 84))):
        p.ellipse(x, y, 4, 1.6, (GOLD, GOLD_D), sil=False)
    finish_scene(p)

# ---------------------------------------------------------------- Realm tiers

@scene("realm1")  # Hamlets: cottage and windmill
def _(p):
    backdrop(p, seed=31)
    field(p, 0, 80, 98, 5)
    house(p, 70, 84, 26, 12)
    p.poly([(116, 86), (120, 50), (132, 50), (136, 86)], ((210, 200, 180), (130, 120, 100)), sil=False)
    roof(p, 126, 50, 16, 10, (110, 70, 40))
    for a in (30, 120, 210, 300):
        r = math.radians(a)
        p.rrect(126 + math.cos(r) * 13, 48 + math.sin(r) * 13, 26, 4.5, 0.3, ((230, 220, 200), (150, 140, 120)), deg=a, sil=False)
    tree(p, 170, 84, 1.3, "round")
    finish_scene(p)

@scene("realm2")  # Greywatch Marches: stone watchtower
def _(p):
    backdrop(p, seed=32, sky=((14, 20, 36), (60, 70, 96), (150, 150, 170)))
    rocks(p, 60, 88, 1.6); rocks(p, 150, 88, 1.8, STONE_D)
    tower(p, 104, 86, 22, 52, STONE, "crenel", SLATE, 3, (120, 130, 150))
    p.glow(104, 30, 10, LIGHT, 0.4)
    finish_scene(p)

@scene("realm3")  # Ember Wilds: forge
def _(p):
    backdrop(p, sky=((30, 10, 14), (110, 40, 30), (240, 110, 50)), hills=((70, 30, 26), (40, 18, 16)), ground=((70, 40, 30), (30, 16, 14)), seed=33, moon=False)
    p.poly([(140, 80), (160, 40), (170, 36), (190, 80)], ((70, 40, 36), (30, 16, 14)), sil=False)
    p.glow(165, 36, 16, LAVA, 0.6)
    house(p, 90, 88, 46, 20, (110, 90, 80), (50, 30, 26))
    p.glow(90, 82, 20, LAVA, 0.5)
    p.rrect(90, 82, 14, 10, 1, (LAVA, (180, 50, 20)), sil=False)
    smoke(p, 108, 54)
    finish_scene(p)

@scene("realm4")  # Iron Baronies: iron gatehouse
def _(p):
    backdrop(p, sky=((14, 16, 26), (50, 56, 76), (130, 130, 150)), seed=34)
    wall(p, 100, 88, 180, 22, (110, 114, 126))
    merlons(p, 100, 66, 180, (110, 114, 126))
    for x in (78, 122):
        tower(p, x, 90, 22, 46, (110, 114, 126), "crenel", SLATE, 2, (90, 90, 100))
    gate(p, 100, 88, 18, 22)
    for x in range(92, 110, 4):
        p.line([(x, 70), (x, 88)], 0.8, (60, 62, 70), sil=False)
    finish_scene(p)

@scene("realm5")  # Crownlands: palace
def _(p):
    S["keep8"](p)
