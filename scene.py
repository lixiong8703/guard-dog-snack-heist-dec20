"""The snack-heist scene, drawn in a 1024x1024 design space.

Wordless sight gag: a dopey, proud guard dog boosts a smug raccoon's
overflowing snack sack on the kitchen counter instead of guarding it.
All coordinates below are design units; S scales to the supersampled
canvas. Original characters, flat shapes, bold outlines for thumbnails.
"""

import math

S = 2  # supersample factor (canvas is 2048x2048, output 1024x1024)

INK = bytes((59, 42, 32))
WALL = bytes((246, 227, 197))
FLOOR = bytes((181, 121, 79))
FLOOR_LINE = bytes((150, 96, 60))
TEAL = bytes((46, 125, 116))
TEAL_DARK = bytes((35, 99, 92))
WOOD = bytes((217, 160, 102))
WOOD_DARK = bytes((138, 90, 54))
CREAM = bytes((255, 244, 219))
DOG = bytes((232, 169, 76))
DOG_DARK = bytes((176, 113, 47))
BELLY = bytes((255, 236, 200))
PINK = bytes((240, 128, 140))
RED = bytes((203, 62, 58))
GRAY = bytes((139, 147, 161))
GRAY_DARK = bytes((84, 90, 104))
MASK = bytes((52, 56, 68))
SACK = bytes((196, 154, 96))
COOKIE = bytes((201, 138, 75))
CHIP = bytes((92, 58, 34))
GLASS = bytes((183, 222, 226))
NIGHT = bytes((38, 52, 92))
MOON = bytes((250, 226, 140))
WHITE = bytes((255, 255, 255))


def _p(points):
    return [(x * S, y * S) for x, y in points]


def ell(c, cx, cy, rx, ry, color):
    c.ellipse(cx * S, cy * S, rx * S, ry * S, color)


def circ(c, cx, cy, r, color):
    c.circle(cx * S, cy * S, r * S, color)


def rect(c, x0, y0, x1, y1, color):
    c.rect(x0 * S, y0 * S, x1 * S, y1 * S, color)


def poly(c, points, color):
    c.polygon(_p(points), color)


def line(c, points, width, color):
    c.thick_line(_p(points), width * S, color)


def arc(c, cx, cy, rx, ry, a0, a1, width, color):
    c.arc(cx * S, cy * S, rx * S, ry * S, a0, a1, width * S, color)


def outlined_ell(c, cx, cy, rx, ry, color, outline=7):
    ell(c, cx, cy, rx + outline, ry + outline, INK)
    ell(c, cx, cy, rx, ry, color)


def cookie(c, cx, cy, r):
    circ(c, cx, cy, r + 3, INK)
    circ(c, cx, cy, r, COOKIE)
    for dx, dy in ((-0.4, -0.3), (0.35, -0.45), (0.1, 0.3), (-0.45, 0.4)):
        circ(c, cx + dx * r, cy + dy * r, max(3, r * 0.16), CHIP)


def heart(c, cx, cy, r, color):
    circ(c, cx - r * 0.55, cy - r * 0.3, r * 0.62, color)
    circ(c, cx + r * 0.55, cy - r * 0.3, r * 0.62, color)
    poly(c, [(cx - r * 1.1, cy - r * 0.1), (cx + r * 1.1, cy - r * 0.1),
             (cx, cy + r * 1.25)], color)


def sparkle(c, cx, cy, r, color):
    poly(c, [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
             (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
             (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
             (cx - r * 0.28, cy - r * 0.28)], color)


def paw_print(c, cx, cy, r, color):
    ell(c, cx, cy + r * 0.35, r * 0.85, r * 0.65, color)
    for dx, dy in ((-0.85, -0.45), (-0.3, -0.8), (0.3, -0.8), (0.85, -0.45)):
        ell(c, cx + dx * r, cy + dy * r, r * 0.34, r * 0.44, color)


def kitchen(c):
    rect(c, 0, 0, 1024, 770, WALL)
    rect(c, 0, 770, 1024, 1024, FLOOR)
    for x in range(0, 1024, 128):
        line(c, [(x, 770), (x - 60, 1024)], 5, FLOOR_LINE)
    line(c, [(0, 770), (1024, 770)], 8, INK)
    ell(c, 470, 950, 360, 62, bytes((178, 84, 72)))
    ell(c, 470, 950, 300, 46, bytes((203, 110, 92)))
    # window with moon (night heist)
    rect(c, 56, 70, 296, 330, INK)
    rect(c, 72, 86, 280, 314, NIGHT)
    circ(c, 222, 150, 40, MOON)
    circ(c, 205, 138, 36, NIGHT)
    for x, y in ((110, 130), (150, 220), (255, 255), (105, 285)):
        sparkle(c, x, y, 13, MOON)
    line(c, [(176, 86), (176, 314)], 10, INK)
    line(c, [(72, 200), (280, 200)], 10, INK)
    # wall cabinets, top right
    rect(c, 600, 60, 990, 250, TEAL_DARK)
    rect(c, 616, 76, 782, 234, TEAL)
    rect(c, 798, 76, 974, 234, TEAL)
    circ(c, 762, 155, 10, MOON)
    circ(c, 818, 155, 10, MOON)
    # hanging lamp
    line(c, [(470, 0), (470, 90)], 8, INK)
    poly(c, [(408, 160), (532, 160), (492, 88), (448, 88)], RED)
    circ(c, 470, 168, 20, MOON)
    # counter, right half
    rect(c, 566, 636, 1024, 918, TEAL_DARK)
    rect(c, 586, 664, 742, 890, TEAL)
    rect(c, 762, 664, 918, 890, TEAL)
    circ(c, 720, 778, 10, MOON)
    circ(c, 786, 778, 10, MOON)
    rect(c, 540, 596, 1024, 640, WOOD_DARK)
    rect(c, 540, 596, 1024, 622, WOOD)
    line(c, [(540, 596), (1024, 596)], 7, INK)


def cookie_jar(c):
    # tipped jar on the counter, mouth facing the raccoon
    ell(c, 902, 554, 62, 46, INK)
    ell(c, 902, 554, 54, 39, GLASS)
    for x, y, r in ((888, 566, 24), (926, 550, 22), (902, 534, 18)):
        cookie(c, x, y, r)
    ell(c, 846, 554, 17, 42, INK)
    ell(c, 846, 554, 11, 34, bytes((220, 242, 244)))
    arc(c, 902, 540, 40, 26, 200, 320, 7, WHITE)
    # lid rolled away, cookies spilling toward the sack
    ell(c, 985, 588, 30, 13, INK)
    ell(c, 985, 586, 30, 11, RED)
    cookie(c, 812, 578, 24)
    cookie(c, 772, 588, 19)
    for x, y in ((828, 600), (792, 606), (748, 600), (700, 608)):
        circ(c, x, y, 5, CHIP)
    sparkle(c, 830, 478, 20, MOON)
    sparkle(c, 962, 462, 15, MOON)


def raccoon(c):
    # striped tail curling up behind
    line(c, [(782, 560), (852, 520), (866, 440), (824, 392)], 52, INK)
    line(c, [(782, 560), (852, 520), (866, 440), (824, 392)], 40, GRAY)
    for x, y in ((848, 500), (862, 448), (842, 408)):
        line(c, [(x - 20, y + 8), (x + 18, y - 10)], 17, MASK)
    # body seated on the counter
    outlined_ell(c, 724, 528, 76, 72, GRAY)
    ell(c, 712, 552, 46, 46, CREAM)
    ell(c, 782, 592, 42, 20, GRAY_DARK)  # foot
    # head with mask and smug grin
    poly(c, [(664, 392), (688, 338), (716, 384)], INK)
    poly(c, [(672, 386), (690, 352), (708, 382)], GRAY)
    poly(c, [(742, 384), (770, 338), (794, 392)], INK)
    poly(c, [(750, 382), (768, 352), (786, 386)], GRAY)
    outlined_ell(c, 728, 430, 72, 62, GRAY)
    ell(c, 728, 452, 52, 36, CREAM)
    poly(c, [(656, 414), (800, 414), (786, 452), (728, 438), (670, 452)], MASK)
    circ(c, 700, 430, 13, WHITE)
    circ(c, 756, 430, 13, WHITE)
    circ(c, 704, 434, 7, INK)   # sideways glance at the loot
    circ(c, 760, 434, 7, INK)
    ell(c, 728, 458, 13, 9, INK)
    arc(c, 728, 458, 30, 22, 15, 150, 7, INK)  # grin
    circ(c, 664, 466, 13, PINK)
    circ(c, 792, 466, 13, PINK)
    # arms are drawn later, over the sack (see raccoon_arms)


def snack_sack(c):
    # overflowing sack the dog is boosting from below
    poly(c, [(566, 548), (700, 548), (724, 676), (542, 676)], INK)
    poly(c, [(576, 556), (690, 556), (712, 668), (554, 668)], SACK)
    line(c, [(576, 590), (696, 590)], 9, WOOD_DARK)
    cookie(c, 596, 540, 27)
    cookie(c, 646, 522, 31)
    cookie(c, 692, 542, 25)
    # a donut and a candy stick poking out (no lettering anywhere)
    circ(c, 618, 500, 24, PINK)
    circ(c, 618, 500, 10, SACK)
    line(c, [(676, 530), (706, 462)], 15, RED)
    line(c, [(684, 512), (696, 486)], 15, WHITE)
    paw_print(c, 632, 634, 20, bytes((166, 124, 72)))


def raccoon_arms(c):
    # drawn over the sack so the hug reads at a glance
    line(c, [(668, 500), (618, 556)], 34, INK)
    line(c, [(668, 500), (618, 556)], 24, GRAY)
    circ(c, 614, 562, 17, GRAY_DARK)
    line(c, [(776, 506), (700, 564)], 34, INK)
    line(c, [(776, 506), (700, 564)], 24, GRAY)
    circ(c, 696, 570, 17, GRAY_DARK)


def dog(c):
    # wagging tail sweeping out on the left, motion arcs beside it
    line(c, [(268, 812), (168, 792), (122, 700)], 46, INK)
    line(c, [(268, 812), (168, 792), (122, 700)], 34, DOG)
    circ(c, 120, 692, 24, CREAM)
    arc(c, 108, 726, 56, 56, 140, 250, 9, WOOD_DARK)
    arc(c, 108, 726, 84, 84, 150, 240, 9, WOOD_DARK)
    # hind legs and big feet
    ell(c, 300, 884, 74, 44, INK)
    ell(c, 300, 880, 68, 38, DOG)
    ell(c, 478, 884, 74, 44, INK)
    ell(c, 478, 880, 68, 38, DOG)
    for x in (262, 300, 338, 440, 478, 516):
        line(c, [(x, 862), (x, 892)], 7, INK)
    # body standing tall, belly out with pride
    outlined_ell(c, 388, 682, 138, 188, DOG)
    ell(c, 388, 716, 92, 138, BELLY)
    # raised paw waving the raccoon on ("go, go!")
    line(c, [(282, 600), (196, 492)], 58, INK)
    line(c, [(282, 600), (196, 492)], 44, DOG)
    circ(c, 190, 478, 40, INK)
    circ(c, 190, 478, 33, DOG)
    for dx, dy in ((-26, -30), (0, -40), (26, -30)):
        circ(c, 190 + dx, 478 + dy, 15, DOG)
    paw_print(c, 190, 486, 20, PINK)
    arc(c, 150, 420, 44, 44, 120, 250, 8, WOOD_DARK)
    arc(c, 150, 420, 70, 70, 130, 240, 8, WOOD_DARK)
    # other paw boosting the sack from underneath
    line(c, [(486, 612), (578, 668)], 58, INK)
    line(c, [(486, 612), (578, 668)], 44, DOG)
    circ(c, 592, 672, 38, INK)
    circ(c, 592, 672, 31, DOG)
    # floppy ears
    ell(c, 272, 392, 46, 104, INK)
    ell(c, 272, 392, 38, 96, DOG_DARK)
    ell(c, 504, 392, 46, 104, INK)
    ell(c, 504, 392, 38, 96, DOG_DARK)
    # head: closed happy eyes, tongue out, dopey pride
    outlined_ell(c, 388, 388, 122, 108, DOG)
    ell(c, 388, 442, 76, 52, BELLY)
    ell(c, 388, 420, 30, 21, INK)          # nose
    circ(c, 378, 413, 8, WHITE)
    arc(c, 316, 372, 30, 24, 180, 360, 11, INK)   # closed eye L
    arc(c, 460, 372, 30, 24, 180, 360, 11, INK)   # closed eye R
    arc(c, 316, 330, 34, 20, 200, 340, 9, DOG_DARK)  # brows up
    arc(c, 460, 330, 34, 20, 200, 340, 9, DOG_DARK)
    arc(c, 388, 438, 52, 36, 10, 170, 9, INK)     # big open grin
    poly(c, [(362, 462), (414, 462), (406, 528), (370, 528)], INK)
    poly(c, [(368, 466), (408, 466), (402, 520), (374, 520)], PINK)
    line(c, [(388, 474), (388, 512)], 6, RED)
    circ(c, 282, 436, 20, PINK)
    circ(c, 494, 436, 20, PINK)
    # collar with a plain round tag (no lettering)
    arc(c, 388, 478, 104, 62, 25, 155, 26, RED)
    circ(c, 388, 540, 24, INK)
    circ(c, 388, 540, 19, MOON)
    paw_print(c, 388, 542, 11, WOOD_DARK)
    # tilted night-guard cap with a paw badge: he is on duty, sort of
    poly(c, [(300, 316), (316, 248), (462, 248), (478, 316)], INK)
    poly(c, [(310, 310), (324, 258), (454, 258), (468, 310)], NIGHT)
    ell(c, 389, 318, 104, 20, INK)
    ell(c, 389, 314, 104, 18, bytes((52, 72, 120)))
    circ(c, 389, 282, 21, MOON)
    paw_print(c, 389, 284, 11, WOOD_DARK)
    # proud little hearts
    heart(c, 356, 208, 24, RED)
    heart(c, 548, 232, 20, PINK)
    heart(c, 596, 316, 15, RED)


def floor_story(c):
    # empty dog bowl: he gave his own snacks away too
    poly(c, [(84, 906), (252, 906), (226, 966), (110, 966)], INK)
    poly(c, [(94, 912), (242, 912), (220, 958), (116, 958)], TEAL)
    ell(c, 168, 906, 84, 17, INK)
    ell(c, 168, 904, 76, 13, TEAL_DARK)
    paw_print(c, 168, 938, 17, CREAM)
    # bone beside the bowl
    line(c, [(292, 952), (356, 924)], 26, INK)
    line(c, [(292, 952), (356, 924)], 17, CREAM)
    for x, y in ((288, 940), (288, 964), (360, 912), (360, 936)):
        circ(c, x, y, 17, CREAM)
    # crumb trail from counter to bowl, paw prints alongside
    for x, y in ((700, 700), (652, 756), (596, 812), (528, 862), (448, 900)):
        circ(c, x, y, 6, CHIP)
    cookie(c, 612, 876, 21)
    paw_print(c, 806, 952, 26, FLOOR_LINE)
    paw_print(c, 906, 902, 26, FLOOR_LINE)


def draw(c):
    kitchen(c)
    cookie_jar(c)
    raccoon(c)
    snack_sack(c)
    raccoon_arms(c)
    dog(c)
    floor_story(c)
