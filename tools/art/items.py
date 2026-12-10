# Gear and chest pictures, painted on a 100 x 100 grid.
import math
from painter import shade, mix
from icons import (GOLD, GOLD_D, GOLD_L, STEEL, STEEL_D, STEEL_M, WOOD, WOOD_D, WOOD_L, RED, RED_D, BLUE, BLUE_D,
                   GREEN, GREEN_D, PURPLE, PURPLE_D, PAPER, PAPER_D, STONE, STONE_D, DARK, WHITE, ORANGE, YELLOW,
                   CYAN, CYAN_D, chest_shape)

LEATHER = (150, 100, 62); LEATHER_D = (88, 56, 34)
BONE = (236, 226, 200); BONE_D = (160, 140, 110)
IRON = (130, 138, 152); IRON_D = (70, 76, 90)
BLACK = (52, 50, 62); BLACK_D = (20, 20, 28)

def g(c, a=0.3, b=-0.35):
    return (shade(c, a), shade(c, b))

# ---------------------------------------------------------------- weapons

def sword(p, blade=STEEL, guard=GOLD, grip=LEATHER, length=64, width=14, gem=None, tilt=40, fuller=True):
    p.tilt = tilt
    base = 66
    tip = base - length
    p.poly([(50 - width / 2, base), (50 - width / 2, tip + width * 1.2), (50, tip), (50 + width / 2, tip + width * 1.2), (50 + width / 2, base)], (shade(blade, 0.35), shade(blade, -0.3), 0))
    if fuller:
        p.rrect(50, (base + tip) / 2 + 6, width * 0.22, length * 0.7, 1, shade(blade, -0.3), sil=False)
    p.rrect(50, base + 3, width * 3.4, 7, 3, g(guard))
    p.rrect(50, base + 14, width * 0.8, 16, 2, g(grip, 0.2, -0.3))
    p.circle(50, base + 24, width * 0.75, g(guard))
    if gem:
        p.circle(50, base + 3, 3.2, g(gem, 0.4, -0.2), sil=False)
    p.tilt = 0

def greatsword(p, blade=STEEL, guard=GOLD, grip=LEATHER, gem=None):
    sword(p, blade, guard, grip, length=70, width=14, gem=gem)

def spear(p, shaft=WOOD, head=STEEL, wing=False, collar=None, tilt=40, headshape="leaf"):
    p.tilt = tilt
    p.rrect(50, 58, 8, 84, 3, g(shaft, 0.25, -0.3))
    if headshape == "leaf":
        p.poly([(50, 0), (58, 14), (54, 28), (46, 28), (42, 14)], g(head))
    else:  # long point
        p.poly([(50, 0), (56, 22), (50, 30), (44, 22)], g(head))
    p.line([(50, 4), (50, 24)], 1.2, shade(head, -0.35), sil=False)
    if wing:
        p.rrect(50, 32, 24, 5, 2, g(head))
    p.rrect(50, 31 if not wing else 37, 9, 6, 2, g(collar or GOLD))
    p.tilt = 0

def axe(p, shaft=WOOD, head=STEEL, double=False, beard=False, trim=None, tilt=30):
    p.tilt = tilt
    p.rrect(50, 56, 9, 84, 3, g(shaft, 0.25, -0.3))
    if beard:
        blade = [(52, 14), (80, 10), (86, 30), (78, 52), (66, 40), (52, 32)]
    else:
        blade = [(52, 14), (74, 6), (84, 24), (74, 42), (52, 32)]
    p.poly(blade, g(head))
    p.line([(76, 8), (84, 24), (75, 42)], 2, shade(head, 0.5), sil=False)
    if double:
        p.poly([(100 - x, y) for x, y in blade], g(head))
    if trim:
        p.rrect(50, 23, 10, 22, 2, g(trim))
    p.tilt = 0

def mace(p, shaft=WOOD, head=IRON, flanged=False, tilt=35):
    p.tilt = tilt
    p.rrect(50, 60, 7, 70, 3, g(shaft, 0.25, -0.3))
    if flanged:
        for a in (0, 45, 90, 135):
            p.rrect(50, 22, 8, 40, 2, g(head), deg=a)
        p.circle(50, 22, 11, g(head))
    else:
        for a in range(0, 360, 45):
            r = math.radians(a)
            p.poly([(50 + math.cos(r) * 12 - math.sin(r) * 4, 22 + math.sin(r) * 12 + math.cos(r) * 4), (50 + math.cos(r) * 24, 22 + math.sin(r) * 24), (50 + math.cos(r) * 12 + math.sin(r) * 4, 22 + math.sin(r) * 12 - math.cos(r) * 4)], g(head))
        p.circle(50, 22, 15, g(head))
    p.rrect(50, 92, 10, 6, 2, g(GOLD))
    p.tilt = 0

def hammer(p, shaft=WOOD, head=IRON, trim=GOLD, tilt=-35):
    p.tilt = tilt
    p.rrect(50, 60, 8, 76, 3, g(shaft, 0.25, -0.3))
    m = p.rrect(50, 22, 66, 26, 4, g(head))
    p.rrect(50, 22, 18, 30, 3, g(trim))
    p.rrect(20, 22, 6, 28, 1, shade(head, -0.3), sil=False)
    p.rrect(80, 22, 6, 28, 1, shade(head, -0.3), sil=False)
    p.tilt = 0

def halberd(p, shaft=WOOD, head=STEEL, tilt=30):
    p.tilt = tilt
    p.rrect(50, 56, 6, 88, 3, g(shaft, 0.25, -0.3))
    p.poly([(50, 0), (55, 14), (45, 14)], g(head))
    p.poly([(52, 16), (76, 10), (82, 26), (76, 40), (52, 34)], g(head))
    p.poly([(48, 20), (30, 24), (36, 30), (48, 30)], g(head))
    p.rrect(50, 38, 9, 5, 2, g(GOLD))
    p.tilt = 0

def bow(p, wood=WOOD, string=WHITE, tips=None, curve=False, tilt=35):
    p.tilt = tilt
    if curve:
        p.ring(56, 50, 28, 40, 6, g(wood, 0.3, -0.3), 110, 250)
        p.line([(42, 13), (36, 6), (40, 2)], 5, g(wood))
        p.line([(42, 87), (36, 94), (40, 98)], 5, g(wood))
    else:
        p.ring(62, 50, 34, 46, 8, g(wood, 0.3, -0.3), 100, 260)
    p.line([(54 if curve else 56, 6), (54 if curve else 56, 94)], 1.4, string, sil=False)
    p.rrect(32 if not curve else 30, 50, 7, 14, 2, g(LEATHER, 0.2, -0.3))
    if tips:
        p.circle(56, 5, 4, g(tips))
        p.circle(56, 95, 4, g(tips))
    p.tilt = 0

def staff(p, wood=WOOD, orb=PURPLE, claw=GOLD, tilt=25):
    p.tilt = tilt
    p.rrect(50, 60, 7, 80, 3, g(wood, 0.25, -0.3))
    p.line([(42, 26), (40, 14), (46, 6)], 4, g(claw))
    p.line([(58, 26), (60, 14), (54, 6)], 4, g(claw))
    p.circle(50, 16, 11, p.radial(shade(orb, 0.6), shade(orb, -0.4), 46, 12, 13))
    p.circle(46, 12, 3.5, WHITE, 0.7, False)
    p.rrect(50, 28, 12, 5, 2, g(claw))
    p.tilt = 0

# ---------------------------------------------------------------- armor

def torso(p, body, trim=None, sleeves=True, collar=None):
    if sleeves:
        p.rrect(18, 40, 18, 40, 7, g(body, 0.15, -0.4), deg=12)
        p.rrect(82, 40, 18, 40, 7, g(body, 0.15, -0.4), deg=-12)
    m = p.poly([(26, 20), (40, 14), (50, 22), (60, 14), (74, 20), (76, 60), (70, 90), (30, 90), (24, 60)], g(body, 0.3, -0.35))
    if collar:
        p.poly([(40, 14), (50, 30), (60, 14), (56, 12), (50, 22), (44, 12)], g(collar), sil=False)
    if trim:
        p.rrect(50, 88, 42, 5, 2, g(trim), sil=False)
    return m

def jerkin(p, body=LEATHER, lace=PAPER):
    m = torso(p, body, collar=shade(body, -0.2))
    for y in (34, 44, 54, 64):
        p.line([(46, y), (54, y + 6)], 1.6, lace, sil=False)
        p.line([(54, y), (46, y + 6)], 1.6, lace, sil=False)
    p.rrect(50, 74, 52, 6, 2, g(LEATHER_D), sil=False)
    p.rrect(50, 74, 8, 8, 1, g(GOLD), sil=False)
    p.gloss(m, 0.15)

def gambeson(p, body=(196, 172, 128)):
    m = torso(p, body)
    for x in (34, 42, 50, 58, 66):
        p.line([(x, 24), (x, 88)], 1.2, shade(body, -0.3), sil=False)
    for y in (36, 52, 68):
        p.line([(28, y), (72, y)], 1.2, shade(body, -0.3), sil=False)

def chain(p, body=STEEL_M, trim=None, dense=True):
    m = torso(p, body, trim=trim)
    step = 6 if dense else 8
    for y in range(24, 90, step):
        for x in range(30, 72, step):
            off = (step // 2) if (y // step) % 2 else 0
            p.ring(x + off, y, 2.2, 2.2, 1, shade(body, -0.35), alpha=0.8, sil=False)
    p.gloss(m, 0.25)

def scale(p, body=STEEL_M, trim=None):
    m = torso(p, body, trim=trim)
    for row, y in enumerate(range(26, 88, 8)):
        for x in range(28 + (4 if row % 2 else 0), 74, 8):
            p.ring(x, y, 4, 4, 1.2, shade(body, -0.35), 0, 180, sil=False)
    p.gloss(m, 0.25)

def plate(p, body=STEEL, trim=GOLD, pauldrons=True):
    if pauldrons:
        p.ellipse(22, 26, 16, 12, g(body), -15)
        p.ellipse(78, 26, 16, 12, g(body), 15)
    m = torso(p, body, trim=trim, sleeves=False)
    p.poly([(30, 24), (50, 30), (70, 24), (70, 54), (50, 62), (30, 54)], g(shade(body, 0.1)), sil=False)
    p.line([(50, 30), (50, 60)], 2, shade(body, -0.3), sil=False)
    for y in (66, 76):
        p.rrect(50, y, 40, 3, 1, shade(body, -0.35), sil=False)
    if trim:
        p.line([(30, 24), (50, 30), (70, 24)], 2.5, trim, sil=False)
    if pauldrons:
        p.ring(22, 26, 16, 12, 2, trim or shade(body, -0.3), 180, 360, sil=False)
        p.ring(78, 26, 16, 12, 2, trim or shade(body, -0.3), 180, 360, sil=False)
    p.gloss(m, 0.35)

def brigandine(p, body=(130, 40, 40), rivets=GOLD):
    m = torso(p, body, collar=shade(body, -0.25))
    for y in range(30, 86, 9):
        for x in range(32, 72, 9):
            p.circle(x, y, 1.6, rivets, sil=False)
    p.gloss(m, 0.15)

def coat_of_plates(p, body=(80, 70, 110)):
    m = torso(p, body)
    for y in range(28, 86, 12):
        p.rrect(50, y, 40, 9, 2, g(STEEL_M), sil=False)
    p.gloss(m, 0.2)

def robe(p, body=PURPLE, trim=GOLD, hood=False):
    p.rrect(18, 44, 18, 46, 7, g(body, 0.15, -0.4), deg=14)
    p.rrect(82, 44, 18, 46, 7, g(body, 0.15, -0.4), deg=-14)
    m = p.poly([(30, 16), (50, 22), (70, 16), (78, 96), (22, 96)], g(body, 0.3, -0.35))
    if hood:
        p.poly(p.ellipse_pts(50, 22, 20, 18), g(body, 0.2, -0.3))
        p.ellipse(50, 26, 11, 11, DARK, sil=False)
    p.rrect(50, 56, 50, 6, 2, g(trim), sil=False)
    p.line([(50, 22), (50, 94)], 2.5, trim, sil=False)
    p.gloss(m, 0.15)

def hood(p, body=GREEN_D):
    m = p.poly([(22, 96), (26, 46), (34, 22), (50, 8), (66, 22), (74, 46), (78, 96)], g(body, 0.3, -0.35))
    p.poly(p.ellipse_pts(50, 44, 17, 22), (BLACK_D, BLACK), sil=False)
    p.ellipse(44, 46, 3, 2, (200, 230, 150), sil=False)
    p.ellipse(56, 46, 3, 2, (200, 230, 150), sil=False)
    p.rrect(50, 74, 40, 6, 2, g(LEATHER_D), sil=False)
    p.gloss(m, 0.15)

# ---------------------------------------------------------------- mounts (head and neck, facing left)

def horse(p, coat=(150, 100, 60), mane=(60, 40, 26), barding=None, eye=DARK, blaze=False, small=False, ears=8, flame=None, horn=None):
    s = 0.86 if small else 1
    def P(x, y):
        return (50 + (x - 50) * s, 56 + (y - 56) * s)
    neck = [P(56, 30), P(80, 50), P(86, 96), P(44, 96), P(48, 66)]
    p.poly(neck, g(coat, 0.15, -0.35))
    head = [P(44, 14), P(58, 22), P(60, 38), P(40, 64), P(22, 76), P(10, 72), P(10, 60), P(32, 30)]
    m = p.poly(head, g(coat, 0.3, -0.3))
    p.poly([P(42, 16), P(46, 16 - ears), P(52, 18)], g(coat))
    mane_pts = [P(46, 12), P(60, 20), P(84, 48), P(90, 90), P(80, 90), P(74, 54), P(56, 32)]
    p.poly(mane_pts, flame if flame else g(mane, 0.2, -0.3))
    p.ellipse(*P(36, 38), 4 * s, 3.2 * s, eye, sil=False)
    if blaze:
        p.poly([P(30, 32), P(36, 34), P(18, 70), P(12, 66)], WHITE, 0.9, False)
    p.ellipse(*P(14, 68), 2.5 * s, 2 * s, DARK, sil=False)
    if barding:
        p.poly([P(30, 30), P(44, 16), P(54, 24), P(46, 46), P(30, 58), P(20, 64)], g(barding, 0.35, -0.3))
        p.ellipse(*P(36, 38), 4 * s, 3.2 * s, eye, sil=False)
        p.poly([P(48, 66), P(82, 52), P(86, 96), P(44, 96)], g(barding, 0.2, -0.35))
    p.rrect(*P(30, 56), 30 * s, 3 * s, 1, LEATHER_D, deg=-48, sil=False)
    if horn:
        p.poly([P(38, 22), P(30, 2), P(44, 20)], g(horn))
    p.gloss(m, 0.2)

def mule(p, coat=(130, 116, 100), packs=False):
    horse(p, coat, (70, 60, 50), small=True, ears=20)
    if packs:
        p.rrect(76, 80, 26, 24, 5, g(LEATHER))
        p.rrect(76, 74, 26, 5, 2, g(LEATHER_D), sil=False)
        p.line([(64, 70), (88, 70)], 2, PAPER_D, sil=False)

def stag(p, coat=(150, 104, 64), antler=BONE, big=False):
    horse(p, coat, shade(coat, -0.25), ears=7)
    k = 1.25 if big else 1
    for side in (0, 1):
        base = (44, 16) if side == 0 else (52, 18)
        pts = [base, (base[0] + 8 * k, base[1] - 10 * k), (base[0] + 4 * k, base[1] - 22 * k), (base[0] + 14 * k, base[1] - 30 * k)]
        p.line(pts, 4, g(antler))
        p.line([pts[1], (pts[1][0] + 12 * k, pts[1][1] - 4 * k)], 3.5, g(antler))
        p.line([pts[2], (pts[2][0] - 8 * k, pts[2][1] - 6 * k)], 3.5, g(antler))

def griffin(p, feathers=(200, 160, 90), beak=GOLD, crest=None):
    p.poly([(56, 30), (82, 48), (88, 96), (42, 96), (46, 64)], g(feathers, 0.1, -0.35))
    for y in range(52, 96, 9):
        p.ring(66, y, 10, 5, 2, shade(feathers, -0.35), 0, 180, sil=False)
    m = p.poly(p.ellipse_pts(46, 36, 22, 20), (shade(feathers, 0.35), shade(feathers, -0.1)))
    p.poly([(28, 30), (6, 44), (14, 52), (30, 46)], g(beak))
    p.line([(8, 46), (26, 44)], 1.5, shade(beak, -0.4), sil=False)
    p.circle(38, 30, 4, (240, 190, 50), sil=False)
    p.circle(38, 30, 2, DARK, sil=False)
    p.poly([(52, 18), (66, 2), (64, 22)], g(crest or feathers))
    p.poly([(60, 24), (80, 12), (70, 32)], g(crest or feathers))
    p.gloss(m, 0.2)

def salamander(p, skin=(220, 90, 40), belly=YELLOW):
    p.poly([(52, 36), (84, 52), (90, 96), (44, 96), (46, 62)], g(skin, 0.15, -0.35))
    m = p.poly([(10, 50), (24, 34), (50, 28), (62, 40), (54, 58), (24, 62)], g(skin, 0.3, -0.3))
    p.poly([(14, 56), (50, 54), (54, 60), (24, 64)], g(belly), sil=False)
    p.circle(36, 38, 4.5, YELLOW, sil=False)
    p.ellipse(36, 38, 1.5, 4, DARK, sil=False)
    for x, y in ((60, 26), (72, 36), (82, 48)):
        p.poly([(x - 6, y + 4), (x, y - 12), (x + 6, y + 4)], (YELLOW, ORANGE))
    p.gloss(m, 0.2)

# ---------------------------------------------------------------- the list

SET = {
    "briar": (GREEN, GREEN_D), "saltreaver": ((70, 150, 190), (30, 80, 120)),
    "cinderveil": ((240, 110, 50), (140, 50, 20)), "ironbaron": ((150, 154, 166), (80, 84, 96)),
    "hollowcrown": ((150, 90, 210), (70, 30, 120)),
}
ROYAL_RED = (190, 40, 50)

ITEMS = {
    # market
    "Sword": lambda p: sword(p),
    "Spear": lambda p: spear(p),
    "War Axe": lambda p: axe(p),
    "Mace": lambda p: mace(p),
    "Longbow": lambda p: bow(p),
    "Halberd": lambda p: halberd(p),
    "Jerkin": lambda p: jerkin(p),
    "Chainmail": lambda p: chain(p),
    "Brigandine": lambda p: brigandine(p),
    "Plate Harness": lambda p: plate(p, trim=None),
    "Scale Mail": lambda p: scale(p),
    "Mule": lambda p: mule(p),
    "Pony": lambda p: horse(p, (190, 150, 100), (240, 230, 200), small=True),
    "Warhorse": lambda p: horse(p, (110, 70, 44), (40, 28, 20), blaze=True),
    "Elk": lambda p: stag(p),
    "Griffin": lambda p: griffin(p),
    # chests
    "Bastard Sword": lambda p: sword(p, length=68, width=12, grip=(70, 50, 90)),
    "Boar Spear": lambda p: spear(p, wing=True),
    "Bearded Axe": lambda p: axe(p, beard=True),
    "Flanged Mace": lambda p: mace(p, flanged=True),
    "Recurve Bow": lambda p: bow(p, (110, 60, 40), curve=True),
    "Oak Staff": lambda p: staff(p, (120, 84, 50), GREEN, WOOD_D),
    "Gambeson": lambda p: gambeson(p),
    "Ringmail Hauberk": lambda p: chain(p, dense=False, trim=LEATHER),
    "Coat of Plates": lambda p: coat_of_plates(p),
    "Pilgrim's Robe": lambda p: robe(p, (150, 130, 100), LEATHER_D, hood=True),
    "Destrier": lambda p: horse(p, (90, 60, 40), (30, 22, 16), barding=STEEL_M),
    "Palfrey": lambda p: horse(p, (220, 210, 200), (170, 160, 150)),
    "Pack Mule": lambda p: mule(p, packs=True),
    "Great Elk": lambda p: stag(p, (120, 84, 52), big=True),
    # premium
    "Royal Greatsword": lambda p: greatsword(p, STEEL, GOLD, ROYAL_RED, RED),
    "Dragonbone Spear": lambda p: spear(p, BONE_D, BONE, collar=RED, headshape="long"),
    "Kingsfall Axe": lambda p: axe(p, BLACK, (80, 84, 100), double=True, trim=GOLD),
    "Sunforged Hammer": lambda p: hammer(p, WOOD_D, GOLD, ORANGE),
    "Starlight Longbow": lambda p: bow(p, (170, 190, 230), CYAN, CYAN),
    "Archmage Staff": lambda p: staff(p, BLACK, PURPLE, GOLD),
    "Royal Plate": lambda p: plate(p, STEEL, GOLD),
    "Gilded Chainmail": lambda p: chain(p, GOLD, trim=ROYAL_RED),
    "Dragonscale Mail": lambda p: scale(p, (190, 50, 40), GOLD),
    "Archmage Robe": lambda p: robe(p, PURPLE_D, GOLD, hood=True),
    "Royal Griffin": lambda p: griffin(p, (240, 200, 110), GOLD, ROYAL_RED),
    "Silver Warhorse": lambda p: horse(p, (200, 206, 220), (240, 244, 250), barding=(230, 230, 240)),
    "White Stag": lambda p: stag(p, (240, 236, 228), GOLD_L, big=True),
    "Moonlit Nightmare": lambda p: horse(p, (40, 44, 70), (90, 120, 220), eye=CYAN, flame=((150, 200, 255), (60, 80, 200))),
    # sets
    "Briar Shortbow": lambda p: bow(p, (90, 120, 60), tips=GREEN, curve=True),
    "Briar Hood": lambda p: hood(p, (60, 110, 60)),
    "Briar Stag": lambda p: stag(p, (130, 100, 64), (120, 170, 90)),
    "Saltreaver Axe": lambda p: axe(p, (60, 80, 100), (150, 200, 220), beard=True, trim=(40, 120, 160)),
    "Saltreaver Hauberk": lambda p: chain(p, (120, 160, 180), trim=(40, 120, 160)),
    "Saltreaver Destrier": lambda p: horse(p, (70, 90, 110), (200, 230, 240), barding=(60, 130, 170)),
    "Cinderveil Staff": lambda p: staff(p, (60, 30, 20), ORANGE, (200, 80, 30)),
    "Cinderveil Robes": lambda p: robe(p, (170, 60, 30), YELLOW),
    "Cinderveil Salamander": lambda p: salamander(p),
    "Ironbaron Warhammer": lambda p: hammer(p, BLACK, IRON, STEEL_D),
    "Ironbaron Plate": lambda p: plate(p, IRON, STEEL_D),
    "Ironbaron Charger": lambda p: horse(p, (80, 76, 72), (30, 28, 26), barding=IRON),
    "Hollow Crown Blade": lambda p: sword(p, (190, 170, 230), (110, 60, 160), BLACK, gem=PURPLE, length=66),
    "Hollow Crown Mail": lambda p: scale(p, (110, 80, 150), (190, 150, 240)),
    "Hollow Crown Nightmare": lambda p: horse(p, (30, 28, 40), (120, 60, 180), eye=(220, 120, 255), flame=((200, 120, 255), (80, 30, 140)), horn=(150, 90, 210)),
}

RARITY = {
    "Common": (190, 190, 185), "Uncommon": (110, 200, 110), "Rare": (90, 150, 240), "Epic": (180, 100, 230),
    "Legendary": (245, 165, 50), "Mythic": (240, 70, 90), "Divine": (255, 240, 150),
}

def sack(p):
    m = p.poly([(30, 30), (70, 30), (86, 60), (80, 92), (20, 92), (14, 60)], g((190, 160, 110), 0.2, -0.35))
    p.poly([(36, 30), (30, 10), (44, 20), (50, 6), (56, 20), (70, 10), (64, 30)], g((190, 160, 110)))
    p.rrect(50, 30, 40, 6, 2, g(LEATHER_D))
    p.circle(50, 64, 12, g(GOLD), sil=False)
    p.poly(p.star(50, 64, 7, 3), GOLD_L, sil=False)
    p.gloss(m, 0.15)

def strongbox(p):
    m = p.rrect(50, 60, 78, 54, 5, g((90, 140, 200), 0.2, -0.45))
    p.rrect(50, 38, 80, 12, 3, g(IRON))
    for x in (24, 76):
        p.rrect(x, 62, 8, 52, 1, g(IRON), sil=False)
    p.rrect(50, 60, 18, 20, 3, g(GOLD), sil=False)
    p.circle(50, 57, 3, DARK, sil=False)
    for x in (20, 80):
        for y in (40, 84):
            p.circle(x, y, 2, GOLD_L, sil=False)
    p.gloss(m, 0.2)

def coffer(p, elite=False):
    band = GOLD if not elite else (250, 220, 120)
    chest_shape(p, band, (150, 30, 40) if not elite else (60, 30, 110), (80, 14, 20) if not elite else (30, 12, 60), gem=CYAN if elite else RED)
    # crown on top
    p.poly([(34, 22), (36, 8), (43, 16), (50, 4), (57, 16), (64, 8), (66, 22)], g(GOLD_L, 0.2, -0.3))

CHESTS = {}
for rid, col in RARITY.items():
    wood = WOOD if rid in ("Common", "Uncommon", "Rare") else ((70, 50, 40) if rid != "Divine" else (240, 236, 226))
    wood_d = WOOD_D if rid in ("Common", "Uncommon", "Rare") else ((36, 26, 22) if rid != "Divine" else (180, 170, 150))
    CHESTS[rid] = (lambda col=col, wood=wood, wood_d=wood_d, rid=rid: (lambda p: chest_shape(p, col, wood, wood_d, col if rid in ("Legendary", "Mythic", "Divine") else None)))()
CHESTS["sack"] = sack
CHESTS["strongbox"] = strongbox
CHESTS["warchest"] = lambda p: chest_shape(p, (190, 120, 230), (90, 50, 110), (44, 20, 60), PURPLE)
CHESTS["coffer"] = lambda p: coffer(p)
CHESTS["elite"] = lambda p: coffer(p, True)
