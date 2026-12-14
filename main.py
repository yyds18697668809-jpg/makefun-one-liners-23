import math
import os
import struct
import zlib
from pathlib import Path

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c, rot=0.0):
    cr, sr = math.cos(rot), math.sin(rot)
    R = int(max(rx, ry)) + 2
    for y in range(int(cy - R), int(cy + R) + 1):
        for x in range(int(cx - R), int(cx + R) + 1):
            dx, dy = x - cx, y - cy
            u = (dx * cr + dy * sr) / rx
            v = (-dx * sr + dy * cr) / ry
            if u * u + v * v <= 1:
                set_px(x, y, c)


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            set_px(x, y, c)


def rrect(x0, y0, x1, y1, r, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            dx = max(x0 + r - x, 0, x - (x1 - r - 1))
            dy = max(y0 + r - y, 0, y - (y1 - r - 1))
            if dx * dx + dy * dy <= r * r:
                set_px(x, y, c)


def line(x0, y0, x1, y1, w, c):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        ellipse(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, w, w, c)


def draw():
    # warm kitchen wall + counter
    for y in range(H):
        t = y / H
        c = (int(252 - 30 * t), int(214 - 45 * t), int(160 - 40 * t))
        rect(0, y, W, y + 1, c)
    ellipse(512, 300, 430, 300, (255, 232, 190))          # warm glow
    rect(0, 800, W, H, (146, 92, 58))                      # counter
    rect(0, 800, W, 826, (176, 118, 76))
    ellipse(512, 838, 330, 42, (110, 66, 40))              # shadow
    # flour sack spilled left
    ellipse(150, 790, 105, 70, (238, 226, 205))
    ellipse(150, 742, 62, 34, (255, 252, 244))
    ellipse(265, 822, 120, 26, (255, 252, 244))
    # robot legs / feet
    line(445, 760, 430, 835, 26, (90, 110, 128))
    line(580, 760, 600, 835, 26, (90, 110, 128))
    ellipse(425, 845, 58, 20, (70, 88, 105))
    ellipse(605, 845, 58, 20, (70, 88, 105))
    # body + apron
    rrect(360, 520, 665, 800, 90, (116, 168, 188))
    rrect(405, 565, 620, 800, 60, (250, 246, 236))
    ellipse(512, 690, 70, 46, (255, 255, 255))             # flour on apron
    ellipse(455, 625, 34, 22, (255, 255, 255))
    ellipse(575, 745, 40, 24, (255, 255, 255))
    # arms raised holding board
    line(380, 580, 285, 330, 30, (116, 168, 188))
    line(645, 580, 745, 310, 30, (116, 168, 188))
    ellipse(282, 325, 34, 34, (90, 110, 128))
    ellipse(748, 305, 34, 34, (90, 110, 128))
    # head
    rrect(345, 285, 680, 545, 110, (150, 196, 212))
    rrect(380, 320, 645, 510, 85, (38, 52, 72))            # face screen
    ellipse(512, 300, 120, 34, (255, 255, 255))            # flour cap
    ellipse(430, 282, 55, 26, (255, 255, 255))
    # antenna with flour puff
    line(512, 290, 512, 215, 10, (90, 110, 128))
    ellipse(512, 200, 30, 30, (255, 176, 84))
    ellipse(488, 188, 22, 16, (255, 255, 255))
    # eyes: one wide, one squinting with pride; rosy cheeks; proud smile
    ellipse(455, 405, 34, 42, (140, 240, 255))
    ellipse(455, 405, 15, 20, (20, 40, 60))
    ellipse(465, 390, 7, 9, (255, 255, 255))
    line(545, 405, 600, 392, 9, (140, 240, 255))           # squint
    ellipse(415, 460, 30, 16, (255, 150, 140))
    ellipse(612, 460, 30, 16, (255, 150, 140))
    for a in range(15, 166, 3):                            # smile arc
        r = math.radians(a)
        ellipse(512 + 52 * math.cos(r), 440 + 40 * math.sin(r), 7, 7, (255, 220, 150))
    ellipse(395, 350, 26, 15, (255, 255, 255))             # flour dust face
    ellipse(630, 490, 30, 16, (255, 255, 255))
    # board tilted + lopsided loaf sliding
    ellipse(512, 278, 300, 34, (196, 140, 88), rot=-0.10)
    ellipse(500, 195, 235, 105, (214, 145, 72), rot=-0.16)  # loaf body
    ellipse(610, 210, 130, 82, (196, 122, 58), rot=-0.16)   # sagging side
    ellipse(470, 150, 165, 62, (232, 172, 96), rot=-0.16)   # top crust
    for i, (cx, cy) in enumerate([(400, 148), (490, 132), (580, 142)]):
        ellipse(cx, cy, 42, 13, (250, 226, 180), rot=-0.5)  # scores
    ellipse(700, 270, 26, 18, (214, 145, 72))              # crumb escaping
    ellipse(742, 302, 16, 12, (232, 172, 96))
    # flour cloud puffs
    for cx, cy, r in [(250, 300, 42), (790, 270, 48), (835, 340, 34), (205, 385, 30)]:
        ellipse(cx, cy, r, int(r * 0.7), (255, 252, 244))


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def main():
    draw()
    data = png_bytes()
    assert len(data) <= 1024 * 1024
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_bytes(data)
    os.chmod(tmp, 0o644)
    tmp.replace(out)
    print(len(data), "bytes", W, "x", H)


if __name__ == "__main__":
    main()
