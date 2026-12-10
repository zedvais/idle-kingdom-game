# UI icons, painted. Each function draws on a 100 x 100 grid.
import math
from painter import shade, mix

GOLD = (246, 196, 72); GOLD_D = (168, 112, 30); GOLD_L = (255, 236, 160)
STEEL = (214, 222, 234); STEEL_D = (110, 122, 142); STEEL_M = (160, 172, 190)
WOOD = (150, 98, 56); WOOD_D = (92, 58, 34); WOOD_L = (196, 140, 86)
RED = (222, 64, 58); RED_D = (132, 28, 32); BLUE = (70, 136, 226); BLUE_D = (30, 66, 140)
GREEN = (84, 196, 104); GREEN_D = (32, 112, 60); PURPLE = (168, 104, 236); PURPLE_D = (84, 40, 150)
PAPER = (236, 222, 186); PAPER_D = (184, 158, 110); STONE = (176, 182, 196); STONE_D = (104, 110, 126)
DARK = (24, 26, 34); WHITE = (244, 246, 250); ORANGE = (250, 130, 40); YELLOW = (255, 214, 64)
CYAN = (96, 216, 238); CYAN_D = (30, 120, 170); CLAY = (200, 110, 62); CLAY_D = (120, 58, 30)
BRONZE = (214, 136, 74); BRONZE_D = (120, 66, 30); SILVER = (222, 228, 238)

I = {}


def icon(name):
    def deco(fn):
        I[name] = fn
        return fn
    return deco


def sword_shape(p, cx, base, length, width, blade=STEEL, guard=GOLD, grip=WOOD_D):
    tip = base - length
    p.poly([(cx - width / 2, base), (cx - width / 2, tip + width), (cx, tip), (cx + width / 2, tip + width), (cx + width / 2, base)], (shade(blade, 0.3), STEEL_D, 0))
    p.poly([(cx - 1, base), (cx - 1, tip + width), (cx, tip + 2), (cx + 1, tip + width), (cx + 1, base)], STEEL_D, 0.6, False)
    p.rrect(cx, base + 3, width * 3.4, 6.5, 3, (GOLD_L, GOLD_D))
    p.rrect(cx, base + 13, width * 0.75, 15, 2, (WOOD_L, grip, 0))
    p.circle(cx, base + 22, width * 0.75, (GOLD_L, GOLD_D))


@icon("swords")
def _(p):
    for t in (-40, 40):
        p.tilt = t
        sword_shape(p, 50, 66, 58, 11)
    p.tilt = 0


@icon("sword")
def _(p):
    p.tilt = 35
    sword_shape(p, 50, 64, 56, 12)


@icon("dagger")
def _(p):
    p.tilt = 32
    sword_shape(p, 50, 58, 40, 14)


@icon("shield")
def _(p):
    outer = [(16, 14), (84, 14), (84, 46), (76, 68), (50, 90), (24, 68), (16, 46)]
    m = p.poly(outer, (GOLD_L, GOLD_D))
    inner = [(23, 20), (77, 20), (77, 46), (70, 64), (50, 82), (30, 64), (23, 46)]
    m2 = p.poly(inner, (shade(BLUE, 0.1), BLUE_D), sil=False)
    p.rrect(50, 50, 8, 62, 1, (GOLD_L, GOLD_D), sil=False)
    p.rrect(50, 40, 54, 8, 1, (GOLD_L, GOLD_D), sil=False)
    p.circle(50, 40, 8, (GOLD_L, GOLD_D), sil=False)
    p.gloss(m, 0.3)


@icon("coin")
def _(p):
    for i, y in enumerate((80, 72, 64)):
        p.ellipse(60, y, 30, 10, (GOLD, GOLD_D))
        p.ring(60, y - 1, 30, 10, 1.4, GOLD_D, 0, 180, 0.8, False)
    m = p.circle(38, 44, 30, (GOLD_L, GOLD_D, 60))
    p.circle(38, 44, 23, (GOLD_D, GOLD, 60), sil=False)
    p.circle(38, 44, 21, (GOLD, shade(GOLD, -0.1), 60), sil=False)
    p.poly(p.star(38, 44, 12, 5, 5), (GOLD_L, GOLD_D), sil=False)
    p.gloss(m, 0.35)


@icon("check")
def _(p):
    p.line([(18, 52), (40, 74), (84, 26)], 17, (shade(GREEN, 0.25), GREEN_D))


@icon("star")
def _(p):
    m = p.poly(p.star(50, 53, 44, 19), (GOLD_L, GOLD_D))
    p.poly(p.star(50, 53, 30, 13), (shade(GOLD, 0.3), GOLD), sil=False)
    p.gloss(m, 0.3)


@icon("sparkle")
def _(p):
    p.poly(p.star(46, 54, 40, 9, 4, -90), (GOLD_L, GOLD))
    p.poly(p.star(78, 22, 16, 4, 4, -90), (GOLD_L, GOLD))
    p.circle(46, 54, 6, WHITE, sil=False)


def lock_body(p):
    m = p.rrect(50, 64, 66, 48, 8, (GOLD_L, GOLD_D))
    p.circle(50, 59, 7, DARK, sil=False)
    p.poly([(46, 62), (54, 62), (56, 76), (44, 76)], DARK, sil=False)
    p.gloss(m, 0.3)


@icon("lock")
def _(p):
    p.ring(50, 38, 19, 22, 9, (STEEL, STEEL_D), 180, 360)
    p.line([(31, 38), (31, 46)], 9, STEEL_D)
    p.line([(69, 38), (69, 46)], 9, STEEL_D)
    lock_body(p)


@icon("unlock")
def _(p):
    p.ring(70, 26, 19, 20, 9, (STEEL, STEEL_D), 180, 360)
    p.line([(89, 26), (89, 34)], 9, STEEL_D)
    p.line([(51, 26), (51, 42)], 9, STEEL_D)
    lock_body(p)


@icon("crown")
def _(p):
    pts = [(12, 74), (14, 32), (32, 52), (50, 20), (68, 52), (86, 32), (88, 74)]
    m = p.poly(pts, (GOLD_L, GOLD_D))
    p.rrect(50, 78, 80, 14, 4, (GOLD, GOLD_D))
    for x, y in ((14, 30), (50, 18), (86, 30)):
        p.circle(x, y, 6, (GOLD_L, GOLD))
    p.circle(50, 60, 8, (shade(RED, 0.3), RED_D), sil=False)
    p.circle(30, 64, 5.5, (shade(BLUE, 0.3), BLUE_D), sil=False)
    p.circle(70, 64, 5.5, (shade(GREEN, 0.3), GREEN_D), sil=False)
    p.gloss(m, 0.3)


def chest_shape(p, band=GOLD, wood=WOOD, wood_d=WOOD_D, gem=None):
    body = p.rrect(50, 66, 80, 40, 4, (wood, wood_d))
    lid = p.poly(p.ellipse_pts(50, 46, 40, 22, 0, 40, 180, 360) + [(90, 48), (10, 48)], (shade(wood, 0.15), wood_d))
    for x in (22, 78):
        p.rrect(x, 58, 9, 58, 2, (shade(band, 0.3), shade(band, -0.35)), sil=False)
    p.rrect(50, 48, 82, 5, 1, (shade(band, 0.2), shade(band, -0.4)), sil=False)
    p.rrect(50, 84, 82, 5, 1, (shade(band, 0.2), shade(band, -0.4)), sil=False)
    p.rrect(50, 56, 16, 18, 3, (GOLD_L, GOLD_D), sil=False)
    p.rrect(50, 58, 4, 7, 1, DARK, sil=False)
    if gem:
        p.circle(50, 34, 6, (shade(gem, 0.4), shade(gem, -0.3)), sil=False)
    p.gloss(lid, 0.25)


@icon("chest")
def _(p):
    chest_shape(p)


@icon("bolt")
def _(p):
    m = p.poly([(60, 6), (22, 56), (46, 56), (36, 94), (80, 40), (54, 40), (66, 6)], (shade(YELLOW, 0.4), ORANGE))
    p.gloss(m, 0.3)


@icon("scroll")
def _(p):
    p.rrect(50, 50, 60, 64, 2, (PAPER, PAPER_D))
    for y in (18, 82):
        p.rrect(50, y, 74, 13, 6.5, (shade(PAPER_D, 0.2), shade(PAPER_D, -0.35)))
        p.circle(14, y, 4, WOOD_D)
        p.circle(86, y, 4, WOOD_D)
    for y in (34, 44, 54, 64):
        p.rrect(48, y, 38 if y != 64 else 24, 3, 1.5, PAPER_D, sil=False)
    p.circle(66, 68, 8, (shade(RED, 0.2), RED_D), sil=False)


@icon("helmet")
def _(p):
    p.poly([(44, 22), (52, 4), (62, 8), (56, 24)], (shade(RED, 0.2), RED_D))
    m = p.poly(p.ellipse_pts(50, 50, 32, 34, 0, 40, 180, 360) + [(82, 86), (18, 86)], (STEEL, STEEL_D))
    p.rrect(50, 56, 52, 7, 3, DARK, sil=False)
    p.rrect(50, 72, 7, 26, 2, (STEEL_M, STEEL_D), sil=False)
    p.rrect(50, 34, 6, 28, 2, (STEEL, STEEL_D, 0), sil=False)
    for x in (30, 70):
        for y in (70, 78):
            p.circle(x, y, 2.2, DARK, sil=False)
    p.gloss(m, 0.35)


def person(p, cx, top, s, body, skin=(232, 196, 160)):
    p.rrect(cx, top + 44 * s, 50 * s, 36 * s, 18 * s, (shade(body, 0.2), shade(body, -0.35)))
    p.circle(cx, top + 16 * s, 15 * s, (skin, shade(skin, -0.25)))


@icon("person")
def _(p):
    person(p, 50, 12, 1.5, BLUE)


@icon("people")
def _(p):
    person(p, 66, 14, 1.2, BLUE_D)
    person(p, 38, 20, 1.3, BLUE)


@icon("mage")
def _(p):
    person(p, 50, 20, 1.4, PURPLE)
    p.poly([(26, 30), (74, 30), (54, 2), (46, 2)], (shade(PURPLE, 0.2), PURPLE_D))
    p.rrect(50, 31, 56, 7, 3, (shade(PURPLE, 0.1), PURPLE_D))
    p.poly(p.star(52, 16, 6, 2.5), GOLD_L, sil=False)


@icon("spy")
def _(p):
    person(p, 50, 18, 1.45, (70, 76, 92))
    p.ellipse(50, 26, 32, 6, (60, 62, 72))
    p.rrect(50, 18, 32, 14, 5, (70, 72, 84), sil=False)
    p.rrect(50, 38, 30, 6, 2, DARK, sil=False)


@icon("castle")
def _(p):
    p.rrect(50, 64, 46, 46, 1, (STONE, STONE_D))
    for x in (20, 80):
        p.rrect(x, 58, 26, 64, 1, (shade(STONE, 0.1), STONE_D))
        for dx in (-9, 0, 9):
            p.rrect(x + dx, 24, 6, 8, 0.5, (STONE, STONE_D))
    for dx in (-14, -5, 5, 14):
        p.rrect(50 + dx, 39, 6, 7, 0.5, (STONE, STONE_D))
    p.poly(p.ellipse_pts(50, 76, 9, 10, 0, 30, 180, 360) + [(59, 87), (41, 87)], DARK, sil=False)
    for x in (20, 80):
        p.rrect(x, 46, 6, 12, 3, DARK, sil=False)
    p.line([(80, 22), (80, 4)], 2.5, WOOD_D)
    p.poly([(81, 4), (96, 8), (81, 13)], (RED, RED_D))


def heart_pts():
    pts = []
    for i in range(100):
        t = 2 * math.pi * i / 100
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((50 + x * 2.7, 48 - y * 2.7))
    return pts


@icon("heart")
def _(p):
    m = p.poly(heart_pts(), (shade(RED, 0.25), RED_D))
    p.gloss(m, 0.35)


@icon("brokenHeart")
def _(p):
    m = p.poly(heart_pts(), (shade(RED_D, 0.2), shade(RED_D, -0.3)))
    p.line([(50, 20), (42, 40), (56, 52), (46, 70), (50, 86)], 4, DARK, sil=False)


@icon("scales")
def _(p):
    p.rrect(50, 52, 6, 66, 2, (GOLD_L, GOLD_D))
    p.rrect(50, 22, 80, 6, 3, (GOLD_L, GOLD_D))
    p.circle(50, 16, 7, (GOLD_L, GOLD_D))
    p.rrect(50, 88, 44, 8, 3, (GOLD, GOLD_D))
    for x in (18, 82):
        p.line([(x, 24), (x - 14, 60)], 1.6, GOLD_D, sil=False)
        p.line([(x, 24), (x + 14, 60)], 1.6, GOLD_D, sil=False)
        p.poly(p.ellipse_pts(x, 58, 18, 12, 0, 30, 0, 180), (GOLD, GOLD_D))


@icon("map")
def _(p):
    p.poly([(8, 20), (36, 12), (36, 82), (8, 90)], (PAPER, PAPER_D, 0))
    p.poly([(36, 12), (64, 20), (64, 90), (36, 82)], (shade(PAPER_D, 0.2), PAPER_D, 0))
    p.poly([(64, 20), (92, 12), (92, 82), (64, 90)], (PAPER, PAPER_D, 0))
    p.ellipse(24, 40, 9, 7, GREEN, alpha=0.5, sil=False)
    p.ellipse(78, 64, 9, 8, BLUE, alpha=0.5, sil=False)
    for x, y in ((18, 70), (30, 62), (42, 56), (54, 48), (64, 40)):
        p.circle(x, y, 2.5, RED, sil=False)
    p.line([(72, 28), (82, 38)], 3.5, RED, sil=False)
    p.line([(82, 28), (72, 38)], 3.5, RED, sil=False)


@icon("skull")
def _(p):
    m = p.circle(50, 42, 34, (WHITE, PAPER_D))
    p.rrect(50, 72, 38, 24, 6, (PAPER, PAPER_D))
    p.ellipse(36, 46, 9, 10, DARK, sil=False)
    p.ellipse(64, 46, 9, 10, DARK, sil=False)
    p.poly([(50, 56), (45, 66), (55, 66)], DARK, sil=False)
    for x in (40, 50, 60):
        p.rrect(x, 80, 2.5, 12, 1, PAPER_D, sil=False)
    p.gloss(m, 0.25)


@icon("foe")
def _(p):
    p.poly([(26, 38), (6, 6), (40, 28)], (PAPER, PAPER_D))
    p.poly([(74, 38), (94, 6), (60, 28)], (PAPER, PAPER_D))
    m = p.poly(p.ellipse_pts(50, 50, 34, 34, 0, 40, 180, 360) + [(84, 60), (66, 92), (34, 92), (16, 60)], (shade(RED_D, 0.25), shade(RED_D, -0.35)))
    p.poly([(26, 48), (44, 54), (42, 60), (28, 56)], YELLOW, sil=False)
    p.poly([(74, 48), (56, 54), (58, 60), (72, 56)], YELLOW, sil=False)
    for x in (40, 60):
        p.poly([(x - 5, 76), (x + 5, 76), (x, 88)], WHITE, sil=False)
    p.gloss(m, 0.2)


@icon("bow")
def _(p):
    p.ring(62, 50, 38, 44, 7, (WOOD_L, WOOD_D), 90, 270)
    p.line([(62, 6), (62, 94)], 1.6, WHITE, sil=False)
    p.line([(10, 50), (86, 50)], 3.5, (WOOD_L, WOOD))
    p.poly([(84, 42), (98, 50), (84, 58)], (STEEL, STEEL_D))
    p.poly([(8, 50), (20, 40), (24, 46), (14, 50)], RED)
    p.poly([(8, 50), (20, 60), (24, 54), (14, 50)], RED_D)


@icon("wheat")
def _(p):
    for ang in (-18, 0, 18):
        p.tilt = ang
        p.line([(50, 92), (50, 30)], 3, GOLD_D)
        for y in (14, 26, 38):
            p.ellipse(44, y + 4, 5, 9, (GOLD_L, GOLD), -25)
            p.ellipse(56, y + 4, 5, 9, (GOLD_L, GOLD), 25)
        p.ellipse(50, 10, 4.5, 8, (GOLD_L, GOLD))
    p.tilt = 0
    p.rrect(50, 66, 30, 8, 3, (WOOD_L, WOOD_D))


@icon("book")
def _(p):
    p.rrect(52, 52, 66, 82, 4, (PAPER, PAPER_D))
    m = p.rrect(48, 50, 66, 82, 4, (shade(RED_D, 0.3), shade(RED_D, -0.3)))
    p.rrect(18, 50, 7, 82, 2, (GOLD, GOLD_D), sil=False)
    p.rrect(52, 38, 34, 22, 3, (GOLD_L, GOLD_D), sil=False)
    p.rrect(52, 38, 26, 14, 2, shade(RED_D, 0.1), sil=False)
    p.gloss(m, 0.2)


@icon("books")
def _(p):
    p.rrect(24, 56, 18, 70, 2, (shade(BLUE_D, 0.3), BLUE_D))
    p.rrect(46, 52, 18, 78, 2, (shade(RED_D, 0.3), RED_D))
    p.rrect(72, 60, 18, 64, 2, (shade(GREEN_D, 0.3), GREEN_D), deg=12)
    for x, y1, y2 in ((24, 34, 78), (46, 28, 76)):
        p.rrect(x, y1, 18, 4, 0.5, GOLD, sil=False)
        p.rrect(x, y2, 18, 4, 0.5, GOLD, sil=False)


@icon("horseshoe")
def _(p):
    p.ring(50, 44, 30, 36, 15, (STEEL, STEEL_D), 0, 180)
    p.line([(20, 44), (22, 14)], 15, (STEEL, STEEL_D))
    p.line([(80, 44), (78, 14)], 15, (STEEL, STEEL_D))
    for x, y in ((21, 22), (79, 22), (21, 46), (79, 46), (32, 70), (68, 70)):
        p.circle(x, y, 2.5, DARK, sil=False)


@icon("house")
def _(p):
    p.rrect(50, 66, 60, 44, 1, (PAPER, PAPER_D))
    m = p.poly([(8, 50), (50, 12), (92, 50), (82, 52), (50, 24), (18, 52)], (shade(RED, 0.1), RED_D))
    p.poly([(18, 52), (50, 24), (82, 52)], (PAPER, PAPER_D), sil=False)
    p.rrect(50, 74, 14, 28, 3, (WOOD, WOOD_D), sil=False)
    for x in (32, 68):
        p.rrect(x, 62, 12, 12, 1, (shade(BLUE, 0.3), BLUE_D), sil=False)
    p.rrect(70, 22, 8, 16, 1, (STONE, STONE_D))


def medal(p, disc, dark):
    p.poly([(26, 4), (42, 4), (56, 44), (40, 44)], (shade(RED, 0.2), RED_D))
    p.poly([(74, 4), (58, 4), (44, 44), (60, 44)], (shade(BLUE, 0.2), BLUE_D))
    m = p.circle(50, 64, 28, (shade(disc, 0.35), dark))
    p.circle(50, 64, 21, (dark, shade(disc, 0.1)), sil=False)
    p.poly(p.star(50, 65, 14, 6), (shade(disc, 0.45), disc), sil=False)
    p.gloss(m, 0.3)


@icon("medal")
def _(p):
    medal(p, GOLD, GOLD_D)


@icon("medalSilver")
def _(p):
    medal(p, SILVER, STEEL_D)


@icon("medalBronze")
def _(p):
    medal(p, BRONZE, BRONZE_D)


@icon("tree")
def _(p):
    p.rrect(50, 86, 12, 18, 2, (WOOD, WOOD_D))
    for y, w in ((70, 40), (50, 32), (30, 24)):
        p.poly([(50 - w, y + 8), (50, y - 24), (50 + w, y + 8)], (shade(GREEN, 0.1), GREEN_D))


@icon("flame")
def _(p):
    outer = [(50, 4), (62, 26), (78, 40), (82, 62), (74, 82), (50, 94), (26, 82), (18, 62), (24, 44), (34, 52), (38, 30)]
    p.poly(outer, (YELLOW, (220, 50, 30)))
    p.poly([(50, 40), (62, 58), (64, 74), (50, 86), (36, 74), (38, 60), (46, 62)], (WHITE, YELLOW), sil=False)


@icon("trophy")
def _(p):
    p.ring(20, 36, 12, 14, 6, (GOLD, GOLD_D))
    p.ring(80, 36, 12, 14, 6, (GOLD, GOLD_D))
    m = p.poly([(22, 14), (78, 14), (76, 40), (64, 58), (36, 58), (24, 40)], (GOLD_L, GOLD_D))
    p.rrect(50, 66, 12, 16, 2, (GOLD, GOLD_D))
    p.rrect(50, 80, 40, 10, 3, (GOLD, GOLD_D))
    p.rrect(50, 90, 52, 8, 3, (WOOD, WOOD_D))
    p.poly(p.star(50, 34, 11, 5), GOLD_L, sil=False)
    p.gloss(m, 0.35)


def arrow(p, color, ang):
    p.tilt = ang
    p.poly([(50, 8), (86, 46), (64, 46), (64, 90), (36, 90), (36, 46), (14, 46)], (shade(color, 0.3), shade(color, -0.35)))
    p.tilt = 0


@icon("up")
def _(p):
    arrow(p, GREEN, 0)


@icon("down")
def _(p):
    arrow(p, RED, 180)


@icon("right")
def _(p):
    arrow(p, STEEL, 90)


@icon("left")
def _(p):
    arrow(p, STEEL, -90)


@icon("hourglass")
def _(p):
    p.poly([(26, 14), (74, 14), (56, 50), (74, 86), (26, 86), (44, 50)], CYAN, 0.45)
    p.poly([(34, 70), (66, 70), (72, 84), (28, 84)], (GOLD_L, GOLD), sil=False)
    p.poly([(36, 26), (64, 26), (52, 44), (48, 44)], (GOLD_L, GOLD), sil=False)
    for y in (10, 90):
        p.rrect(50, y, 64, 8, 3, (WOOD_L, WOOD_D))
    for x in (22, 78):
        p.rrect(x, 50, 5, 78, 2, (WOOD, WOOD_D))


@icon("flag")
def _(p):
    p.rrect(24, 54, 6, 84, 2, (WOOD_L, WOOD_D))
    p.circle(24, 10, 6, (GOLD_L, GOLD_D))
    m = p.poly([(27, 16), (90, 20), (78, 36), (90, 52), (27, 52)], (shade(RED, 0.15), RED_D))
    p.poly(p.star(52, 34, 9, 4), GOLD_L, sil=False)
    p.gloss(m, 0.2)


@icon("whiteFlag")
def _(p):
    p.rrect(24, 54, 6, 84, 2, (WOOD_L, WOOD_D))
    p.poly([(27, 16), (90, 20), (78, 36), (90, 52), (27, 52)], (WHITE, STONE))


@icon("dumbbell")
def _(p):
    p.rrect(50, 50, 72, 9, 4, (STEEL, STEEL_D))
    for x, h, w in ((26, 50, 13), (74, 50, 13), (13, 34, 10), (87, 34, 10)):
        p.rrect(x, 50, w, h, 3, (shade(DARK, 0.4), DARK))


@icon("urn")
def _(p):
    m = p.poly(p.ellipse_pts(50, 58, 28, 26) , (shade(CLAY, 0.2), CLAY_D))
    p.rrect(50, 26, 22, 18, 2, (CLAY, CLAY_D))
    p.rrect(50, 16, 36, 7, 3, (shade(CLAY, 0.2), CLAY_D))
    p.rrect(50, 88, 30, 8, 3, (CLAY, CLAY_D))
    p.ring(22, 44, 7, 10, 4, CLAY_D)
    p.ring(78, 44, 7, 10, 4, CLAY_D)
    p.rrect(50, 56, 56, 6, 2, (GOLD, GOLD_D), sil=False)
    p.rrect(50, 66, 50, 3, 1, DARK, alpha=0.6, sil=False)
    p.gloss(m, 0.3)


@icon("bunting")
def _(p):
    p.poly([(14, 92), (50, 30), (86, 92)], (shade(RED, 0.1), RED_D))
    p.poly([(38, 92), (50, 54), (62, 92)], DARK, sil=False)
    p.poly([(50, 30), (50, 92), (86, 92)], (WHITE, STONE), 0.25, sil=False)
    p.line([(50, 30), (50, 8)], 2.5, WOOD_D)
    p.poly([(51, 8), (66, 12), (51, 17)], GOLD)


@icon("stone")
def _(p):
    p.poly([(10, 86), (16, 60), (40, 52), (52, 70), (46, 88)], (STONE, STONE_D))
    p.poly([(44, 88), (54, 62), (78, 56), (92, 74), (86, 90)], (shade(STONE, 0.15), STONE_D))
    p.poly([(28, 56), (36, 26), (60, 18), (72, 40), (60, 58), (40, 60)], (shade(STONE, 0.25), STONE_D))


@icon("trident")
def _(p):
    p.rrect(50, 62, 7, 74, 3, (WOOD_L, WOOD_D))
    p.ring(50, 22, 22, 18, 6, (GOLD_L, GOLD_D), 0, 180)
    p.line([(50, 40), (50, 8)], 6, (GOLD_L, GOLD_D))
    for x in (28, 50, 72):
        p.poly([(x - 6, 12 if x == 50 else 22), (x, 0 if x == 50 else 10), (x + 6, 12 if x == 50 else 22)], (GOLD_L, GOLD_D))


@icon("ram")
def _(p):
    p.rrect(46, 44, 76, 20, 10, (WOOD_L, WOOD_D))
    p.rrect(88, 44, 12, 28, 3, (STEEL, STEEL_D))
    p.rrect(46, 62, 62, 7, 2, (WOOD, WOOD_D))
    for x in (26, 66):
        p.circle(x, 74, 12, (WOOD, WOOD_D))
        p.circle(x, 74, 4, (STEEL, STEEL_D), sil=False)


@icon("bank")
def _(p):
    p.poly([(6, 30), (50, 6), (94, 30)], (STONE, STONE_D))
    p.rrect(50, 33, 86, 8, 1, (shade(STONE, 0.1), STONE_D))
    for x in (20, 40, 60, 80):
        p.rrect(x, 60, 11, 44, 1, (WHITE, STONE))
    p.rrect(50, 86, 92, 10, 1, (STONE, STONE_D))
    p.circle(50, 21, 5, (GOLD_L, GOLD_D), sil=False)


@icon("ticket")
def _(p):
    p.tilt = -14
    m = p.rrect(50, 50, 84, 48, 6, (GOLD_L, GOLD_D))
    p.rrect(50, 50, 72, 36, 4, (GOLD, shade(GOLD, -0.2)), sil=False)
    for y in range(32, 72, 7):
        p.rrect(68, y, 2.5, 4, 0.5, GOLD_D, sil=False)
    p.poly(p.star(40, 50, 11, 5), (shade(RED, 0.2), RED_D), sil=False)
    p.tilt = 0


@icon("bag")
def _(p):
    p.ring(50, 20, 13, 11, 5, WOOD_D)
    m = p.rrect(50, 62, 66, 60, 14, (WOOD_L, WOOD_D))
    p.rrect(50, 44, 66, 24, 10, (WOOD, WOOD_D), sil=False)
    p.rrect(50, 56, 12, 12, 2, (GOLD_L, GOLD_D), sil=False)
    for x in (30, 70):
        p.rrect(x, 74, 14, 18, 3, (shade(WOOD, -0.1), WOOD_D), sil=False)
    p.gloss(m, 0.2)


@icon("chain")
def _(p):
    p.ring(34, 56, 24, 14, 8, (STEEL, STEEL_D), deg=-45)
    p.ring(66, 44, 24, 14, 8, (STEEL_M, STEEL_D), deg=-45)


@icon("pick")
def _(p):
    p.tilt = 35
    p.rrect(50, 56, 8, 78, 3, (WOOD_L, WOOD_D))
    p.poly([(10, 30), (30, 16), (70, 16), (90, 30), (66, 24), (34, 24)], (STEEL, STEEL_D))
    p.rrect(50, 20, 14, 14, 2, (STEEL_M, STEEL_D))
    p.tilt = 0


@icon("hammer")
def _(p):
    p.tilt = -30
    p.rrect(50, 60, 10, 72, 4, (WOOD_L, WOOD_D))
    m = p.rrect(50, 22, 60, 24, 3, (STEEL, STEEL_D))
    p.rrect(50, 22, 14, 26, 2, (STEEL_M, STEEL_D), sil=False)
    p.tilt = 0


@icon("candle")
def _(p):
    p.rrect(50, 66, 24, 52, 3, (WHITE, PAPER_D))
    p.ellipse(50, 92, 26, 6, (GOLD, GOLD_D))
    p.poly([(50, 14), (58, 28), (54, 36), (46, 36), (42, 28)], (YELLOW, ORANGE))
    p.line([(50, 36), (50, 42)], 2, DARK, sil=False)


@icon("orb")
def _(p):
    p.poly([(26, 92), (34, 74), (66, 74), (74, 92)], (GOLD, GOLD_D))
    m = p.circle(50, 44, 34, None or (PURPLE, PURPLE_D))
    p.circle(50, 44, 34, p.radial((220, 180, 255), PURPLE_D, 42, 36, 36), sil=False)
    p.ellipse(38, 30, 10, 6, WHITE, -30, 0.6, False)


@icon("magnifier")
def _(p):
    p.line([(66, 66), (88, 88)], 11, (WOOD_L, WOOD_D))
    p.circle(42, 42, 30, CYAN, 0.35)
    p.ring(42, 42, 30, 30, 8, (STEEL, STEEL_D))
    p.ellipse(32, 32, 8, 5, WHITE, -40, 0.6, False)


@icon("sleep")
def _(p):
    p.poly([(14, 46), (56, 46), (56, 54), (28, 84), (56, 84), (56, 94), (14, 94), (14, 86), (42, 56), (14, 56)], (shade(BLUE, 0.4), BLUE_D))
    p.poly([(58, 8), (88, 8), (88, 14), (68, 36), (88, 36), (88, 42), (58, 42), (58, 36), (78, 14), (58, 14)], (STEEL, STEEL_D))


@icon("tag")
def _(p):
    p.tilt = -35
    p.poly([(10, 50), (30, 26), (88, 26), (88, 74), (30, 74)], (GOLD_L, GOLD_D))
    p.circle(30, 50, 6, DARK, sil=False)
    p.tilt = 0


@icon("campfire")
def _(p):
    p.rrect(50, 84, 74, 12, 6, (WOOD_L, WOOD_D), deg=14)
    p.rrect(50, 84, 74, 12, 6, (WOOD, WOOD_D), deg=-14)
    p.poly([(50, 8), (62, 30), (72, 46), (70, 66), (50, 76), (30, 66), (28, 48), (38, 36), (42, 52)], (YELLOW, (220, 60, 30)))
    p.poly([(50, 40), (60, 56), (58, 68), (50, 72), (42, 68), (42, 56)], (WHITE, YELLOW), sil=False)


@icon("envelope")
def _(p):
    p.rrect(50, 54, 84, 58, 4, (WHITE, PAPER_D))
    p.poly([(8, 28), (50, 60), (92, 28), (92, 26), (8, 26)], (PAPER, PAPER_D), sil=False)
    p.line([(10, 80), (40, 56)], 2, PAPER_D, sil=False)
    p.line([(90, 80), (60, 56)], 2, PAPER_D, sil=False)
    p.circle(50, 58, 9, (shade(RED, 0.2), RED_D), sil=False)


@icon("cross")
def _(p):
    p.circle(50, 50, 42, (WHITE, STONE))
    p.rrect(50, 50, 22, 62, 4, (shade(RED, 0.2), RED_D), sil=False)
    p.rrect(50, 50, 62, 22, 4, (shade(RED, 0.2), RED_D), sil=False)


@icon("warn")
def _(p):
    p.poly([(50, 6), (94, 88), (6, 88)], (shade(YELLOW, 0.3), ORANGE))
    p.rrect(50, 50, 10, 30, 4, DARK, sil=False)
    p.circle(50, 76, 6, DARK, sil=False)


@icon("cog")
def _(p):
    for i in range(4):
        p.rrect(50, 50, 18, 92, 3, (STEEL, STEEL_D), deg=i * 45)
    p.circle(50, 50, 34, (STEEL, STEEL_D))
    p.circle(50, 50, 22, (STEEL_D, STEEL), sil=False)
    p.circle(50, 50, 11, DARK, sil=False)


@icon("trash")
def _(p):
    p.poly([(22, 30), (78, 30), (72, 92), (28, 92)], (STEEL_M, STEEL_D))
    p.rrect(50, 24, 72, 9, 3, (STEEL, STEEL_D))
    p.rrect(50, 15, 24, 8, 3, (STEEL, STEEL_D))
    for x in (38, 50, 62):
        p.rrect(x, 62, 5, 44, 2, STEEL_D, sil=False)


@icon("spyglass")
def _(p):
    p.tilt = 40
    p.rrect(50, 72, 14, 40, 3, (GOLD_L, GOLD_D))
    p.rrect(50, 40, 20, 32, 3, (WOOD_L, WOOD_D))
    p.rrect(50, 16, 26, 16, 3, (GOLD_L, GOLD_D))
    p.tilt = 0


@icon("refresh")
def _(p):
    p.ring(50, 50, 34, 34, 10, (shade(GREEN, 0.3), GREEN_D), 200, 340)
    p.ring(50, 50, 34, 34, 10, (shade(GREEN, 0.3), GREEN_D), 20, 160)
    p.poly([(74, 30), (96, 30), (86, 50)], GREEN)
    p.poly([(26, 70), (4, 70), (14, 50)], GREEN)


@icon("calendar")
def _(p):
    p.rrect(50, 56, 78, 68, 6, (WHITE, STONE))
    p.rrect(50, 30, 78, 18, 6, (shade(RED, 0.2), RED_D))
    for x in (30, 70):
        p.rrect(x, 18, 7, 18, 3, (STEEL, STEEL_D))
    for r in range(3):
        for c in range(4):
            p.rrect(24 + c * 17, 50 + r * 13, 10, 8, 1.5, STEEL_D if (r, c) != (1, 2) else RED, sil=False)


@icon("gem")
def _(p):
    p.poly([(26, 18), (74, 18), (94, 40), (50, 92), (6, 40)], (shade(CYAN, 0.2), CYAN_D))
    p.poly([(26, 18), (40, 40), (6, 40)], shade(CYAN, 0.4), sil=False)
    p.poly([(40, 40), (60, 40), (50, 92)], shade(CYAN, 0.25), sil=False)
    p.poly([(74, 18), (94, 40), (60, 40)], shade(CYAN, -0.1), sil=False)
    p.poly([(26, 18), (74, 18), (60, 40), (40, 40)], shade(CYAN, 0.55), sil=False)


@icon("eye")
def _(p):
    pts = p.ellipse_pts(50, 50, 44, 26)
    p.poly([(6, 50), (28, 30), (50, 24), (72, 30), (94, 50), (72, 70), (50, 76), (28, 70)], (WHITE, STONE))
    p.circle(50, 50, 18, (shade(BLUE, 0.3), BLUE_D), sil=False)
    p.circle(50, 50, 8, DARK, sil=False)
    p.circle(44, 44, 4, WHITE, sil=False)


@icon("target")
def _(p):
    for r, c in ((44, RED), (34, WHITE), (24, RED), (13, WHITE), (6, RED)):
        p.circle(50, 50, r, (shade(c, 0.15), shade(c, -0.2)))


@icon("flower")
def _(p):
    p.line([(50, 92), (50, 46)], 4, GREEN_D)
    p.ellipse(38, 70, 10, 5, (GREEN, GREEN_D), -30)
    for i in range(5):
        a = math.radians(i * 72 - 90)
        p.circle(50 + math.cos(a) * 15, 34 + math.sin(a) * 15, 12, (shade(RED, 0.15), RED_D))
    p.circle(50, 34, 8, (GOLD_L, GOLD))


@icon("squareGreen")
def _(p):
    p.rrect(50, 50, 76, 76, 12, (shade(GREEN, 0.25), GREEN_D))


@icon("squareYellow")
def _(p):
    p.rrect(50, 50, 76, 76, 12, (shade(YELLOW, 0.25), ORANGE))


@icon("squareBlue")
def _(p):
    p.rrect(50, 50, 76, 76, 12, (shade(BLUE, 0.25), BLUE_D))
