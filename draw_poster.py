#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news poster (1024x1024 PNG).

Pure standard library, deterministic: no network, no randomness, no clock.
Renders entry.png from the seven stories listed in STORIES.
"""

import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
PAPER = (244, 239, 230)
INK = (20, 28, 46)
NAVY = (20, 33, 61)
CREAM = (244, 239, 230)
RED = (178, 34, 34)
TEAL = (14, 116, 144)
GOLD = (212, 160, 32)
GREEN = (34, 120, 70)
ORANGE = (214, 96, 24)
PURPLE = (94, 64, 140)
SLATE = (90, 100, 116)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
LIGHT = (232, 226, 214)
SKY = (163, 205, 226)
SEA = (24, 90, 130)
DARKGOLD = (146, 104, 10)

# ------------------------------------------------------- 5x7 bitmap font
# Each glyph: 7 rows of 5 bits, '#' = on.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    '*': ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
}
BLANK = ("00000",) * 7


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def wrap_text(s, scale, max_w):
    """Greedy word wrap; returns a list of lines."""
    words = s.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def hline(self, x0, x1, y, c):
        for xx in range(x0, x1 + 1):
            self.set(xx, y, c)

    def vline(self, x, y0, y1, c):
        for yy in range(y0, y1 + 1):
            self.set(x, yy, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill:
                    if d2 <= r * r:
                        self.set(xx, yy, c)
                else:
                    if abs(d2 - r * r) <= r * 2:
                        self.set(xx, yy, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for t in range(360):
            import math
            a = math.radians(t)
            self.set(int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a)), c)

    def triangle(self, p0, p1, p2, c):
        xs = [p0[0], p1[0], p2[0]]
        ys = [p0[1], p1[1], p2[1]]
        for yy in range(min(ys), max(ys) + 1):
            for xx in range(min(xs), max(xs) + 1):
                d0 = (xx - p1[0]) * (p0[1] - p1[1]) - (p0[0] - p1[0]) * (yy - p1[1])
                d1 = (xx - p2[0]) * (p1[1] - p2[1]) - (p1[0] - p2[0]) * (yy - p2[1])
                d2 = (xx - p0[0]) * (p2[1] - p0[1]) - (p2[0] - p0[0]) * (yy - p0[1])
                neg = (d0 < 0) or (d1 < 0) or (d2 < 0)
                pos = (d0 > 0) or (d1 > 0) or (d2 > 0)
                if not (neg and pos):
                    self.set(xx, yy, c)

    def text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            glyph = FONT.get(ch.upper(), BLANK)
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == '1':
                        self.rect(cx + col * scale, y + row * scale, scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, y, s, scale, c):
        x = (self.w - text_width(s, scale)) // 2
        self.text(x, y, s, scale, c)

    def text_block(self, x, y, s, scale, max_w, c, leading=None):
        if leading is None:
            leading = 9 * scale
        yy = y
        for line in wrap_text(s, scale, max_w):
            self.text(x, yy, line, scale, c)
            yy += leading
        return yy


# -------------------------------------------------------------- pictograms
def draw_ship(cv, x, y, w, h):
    """Oil tanker on waves with a burst of fire above it."""
    cv.rect(x, y, w, h, SKY)
    cv.rect(x, y + h - 46, w, 46, SEA)
    for k in range(4):
        cv.circle(x + 30 + k * 62, y + h - 40, 12, (120, 190, 220))
    # hull
    hx, hy, hw, hh = x + 24, y + h - 108, w - 48, 62
    cv.rect(hx, hy, hw, hh, (52, 58, 74))
    cv.rect(hx, hy, hw, 8, (178, 34, 34))
    # deck containers
    cols = [RED, GOLD, TEAL, GREEN]
    for i in range(4):
        cv.rect(hx + 12 + i * 52, hy - 34, 46, 34, cols[i])
    # bridge tower
    cv.rect(hx + hw - 52, hy - 78, 40, 78, WHITE)
    cv.rect(hx + hw - 52, hy - 78, 40, 10, RED)
    for r in range(3):
        cv.rect(hx + hw - 46, hy - 66 + r * 20, 28, 10, NAVY)
    # funnel
    cv.rect(hx + 8, hy - 56, 26, 56, (240, 200, 60))
    cv.rect(hx + 8, hy - 56, 26, 10, INK)
    # explosion star above the deck
    ex, ey = x + w // 2 - 30, y + 18
    cv.circle(ex, ey, 26, ORANGE)
    cv.circle(ex, ey, 16, GOLD)
    for a, b in ((0, -34), (24, -24), (34, 0), (24, 24), (0, 34),
                 (-24, 24), (-34, 0), (-24, -24)):
        cv.triangle((ex, ey), (ex + a - 8, ey + b - 8), (ex + a + 8, ey + b + 8), ORANGE)
    # mine in the water
    cv.circle(x + w - 40, y + h - 24, 10, INK)
    for a, b in ((0, -12), (12, 0), (0, 12), (-12, 0)):
        cv.line(x + w - 40, y + h - 24, x + w - 40 + a, y + h - 24 + b, INK)


def draw_chip(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    cx, cy = x + w // 2 - 42, y + 22
    # chip body
    cv.rect(cx, cy, 84, 84, INK)
    cv.rect(cx + 15, cy + 15, 54, 54, TEAL)
    cv.text(cx + 25, cy + 26, "AI", 3, WHITE)
    for i in range(4):
        cv.rect(cx - 10, cy + 10 + i * 18, 10, 7, SLATE)
        cv.rect(cx + 84, cy + 10 + i * 18, 10, 7, SLATE)
        cv.rect(cx + 10 + i * 18, cy - 10, 7, 10, SLATE)
        cv.rect(cx + 10 + i * 18, cy + 84, 7, 10, SLATE)
    # red down arrow
    ax = x + w // 2
    ay = y + h - 46
    cv.rect(ax - 7, ay - 20, 14, 24, RED)
    cv.triangle((ax - 22, ay + 4), (ax + 22, ay + 4), (ax, ay + 28), RED)


def draw_jobs(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    bx, by = x + 16, y + h - 30
    cv.rect(bx, by, w - 32, 4, INK)
    heights = [96, 70, 44]
    for i, bh in enumerate(heights):
        cv.rect(bx + 10 + i * 42, by - bh, 32, bh, (TEAL if i < 2 else RED))
    # falling trend line with dots
    pts = [(bx + 26, y + 26), (bx + 62, y + 48), (bx + 98, y + 70), (bx + 124, y + 92)]
    for (ax, ay), (bx2, by2) in zip(pts, pts[1:]):
        cv.line(ax, ay, bx2, by2, RED)
    for (px, py) in pts:
        cv.circle(px, py, 5, RED)


def draw_bitcoin(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    cx, cy = x + w // 2, y + h // 2 - 8
    cv.circle(cx, cy, 62, GOLD)
    cv.circle(cx, cy, 52, (240, 200, 60))
    cv.text(cx - 21, cy - 28, "B", 8, DARKGOLD)
    # small red down arrow at the lower right
    ax, ay = x + w - 30, y + h - 42
    cv.rect(ax - 5, ay - 14, 10, 16, RED)
    cv.triangle((ax - 14, ay + 2), (ax + 14, ay + 2), (ax, ay + 18), RED)


def draw_atom(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    cx, cy = x + w // 2, y + h // 2 - 6
    cv.circle(cx, cy, 10, RED)
    cv.ellipse(cx, cy, 58, 22, NAVY)
    cv.ellipse(cx, cy, 22, 58, NAVY)
    cv.ellipse(cx, cy, 46, 46, NAVY)
    # warning triangle
    tx, ty = x + w - 52, y + h - 52
    cv.triangle((tx, ty), (tx + 40, ty), (tx + 20, ty - 34), GOLD)
    cv.text(tx + 16, ty - 26, "!", 2, INK)


def draw_flame(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    cv.text(x + w // 2 - 24, y + 10, "62", 5, RED)
    cx, cy = x + w // 2, y + h // 2 + 34
    cv.triangle((cx - 46, cy + 30), (cx + 46, cy + 30), (cx, cy - 44), ORANGE)
    cv.triangle((cx - 26, cy + 30), (cx + 26, cy + 30), (cx, cy - 16), RED)
    cv.circle(cx, cy + 12, 13, GOLD)


def draw_parliament(cv, x, y, w, h):
    cv.rect(x, y, w, h, LIGHT)
    bx, by = x + 18, y + h - 40
    cv.rect(bx, by - 74, w - 36, 8, NAVY)
    cv.rect(bx, by, w - 36, 10, NAVY)
    for i in range(4):
        cv.rect(bx + 10 + i * 34, by - 66, 14, 66, NAVY)
    cv.triangle((bx - 6, by - 74), (bx + w - 30, by - 74), (bx + (w - 36) // 2, by - 108), RED)
    cv.circle(bx + (w - 36) // 2, by - 92, 7, GOLD)


STORIES = [
    dict(tag="MARKETS - TECH", color=TEAL, draw=draw_chip,
         head="NVIDIA DELAY HITS AI STOCKS",
         body="Nvidia delayed its report; US stocks fell 1.5%."),
    dict(tag="ECONOMY - USA", color=GREEN, draw=draw_jobs,
         head="US LOST 6,000 JOBS IN NOVEMBER",
         body="Far below the 90,000 expected. Unemployment eased to 4.0%."),
    dict(tag="CRYPTO", color=GOLD, draw=draw_bitcoin,
         head="BITCOIN FALLS BELOW $50,000",
         body="Down about 13.6% on the day, its lowest since 2024, on quantum fears."),
    dict(tag="RUSSIA", color=RED, draw=draw_atom,
         head="BLAST AT NUCLEAR CENTRE KILLS 5",
         body="Blast at the Sarov weapons centre, reported today; no radiation leaked."),
    dict(tag="INDONESIA", color=ORANGE, draw=draw_flame,
         head="PAPUA RIOTS: DEATH TOLL REACHES 62",
         body="Police confirm 62 dead, 69 injured; over 11,000 displaced."),
    dict(tag="AFRICA - ETHIOPIA", color=PURPLE, draw=draw_parliament,
         head="ETHIOPIA VOTES FOR PRESIDENTIAL RULE",
         body="Parliament approves a shift to a presidential system."),
]


def draw_poster():
    cv = Canvas(W, H, PAPER)

    # ---- header
    cv.rect(0, 0, W, 146, NAVY)
    cv.text_center(34, "FRIDAY 4 DECEMBER 2026", 6, CREAM)
    cv.text_center(102, "THE WORLD IN ONE IMAGE", 3, (200, 210, 225))
    cv.rect(0, 146, W, 6, RED)

    # ---- lead story: Hormuz
    cv.rect(12, 164, W - 24, 260, CARD)
    cv.rect(12, 164, W - 24, 4, RED)
    draw_ship(cv, 28, 180, 268, 228)
    tx = 320
    cv.text(tx, 186, "CONFLICT - STRAIT OF HORMUZ", 2, RED)
    y = cv.text_block(tx, 216, "THREE TANKERS HIT MINES IN THE STRAIT OF HORMUZ",
                      4, 660, INK)
    cv.text_block(tx, y + 14,
                  "Iran's Revolutionary Guard says the ships struck naval "
                  "mines overnight and caught fire. A vital oil route is "
                  "under strain as the US blockade grinds on.",
                  2, 660, SLATE)

    # ---- grid of six stories
    cell_w, cell_h = 496, 180
    gap = 8
    x0, y0 = 12, 436
    for i, st in enumerate(STORIES):
        col, row = i % 2, i // 2
        cx = x0 + col * (cell_w + gap)
        cy = y0 + row * (cell_h + gap)
        cv.rect(cx, cy, cell_w, cell_h, CARD)
        cv.rect(cx, cy, cell_w, 4, st["color"])
        icon_w = 150
        st["draw"](cv, cx + 8, cy + 12, icon_w, cell_h - 24)
        tx = cx + icon_w + 20
        tw = cell_w - icon_w - 32
        cv.text(tx, cy + 16, st["tag"], 2, st["color"])
        y = cv.text_block(tx, cy + 40, st["head"], 3, tw, INK)
        cv.text_block(tx, y + 8, st["body"], 2, tw, SLATE)

    # ---- footer
    cv.text_center(1006, "SOURCES: AP, REUTERS, DOW JONES, BBC - 4 DECEMBER 2026", 2, SLATE)
    return cv


# ------------------------------------------------------------------- PNG
def chunk(typ, data):
    c = struct.pack(">I", len(data)) + typ + data
    c += struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
    return c


def write_png(cv, path):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)
        raw += cv.buf[yy * cv.w * 3:(yy + 1) * cv.w * 3]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    cv = draw_poster()
    n = write_png(cv, out)
    print(f"wrote {out}: {n} bytes, {W}x{H}")


if __name__ == "__main__":
    main()
