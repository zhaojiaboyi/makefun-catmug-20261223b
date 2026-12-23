"""Build-time only: render entry.png with Pillow. Never imported by main.py."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
img = Image.new("RGB", (W, H), (246, 231, 205))
d = ImageDraw.Draw(img, "RGBA")

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(FONT if bold else FONT_R, size)


# Wall tiles
for x in range(0, W, 128):
    d.line([(x, 0), (x, 640)], fill=(232, 211, 175), width=3)
for y in range(0, 640, 128):
    d.line([(0, y), (W, y)], fill=(232, 211, 175), width=3)

# Window with morning light
d.rounded_rectangle([64, 64, 400, 400], 18, fill=(190, 224, 238), outline=(120, 92, 60), width=10)
d.line([(232, 64), (232, 400)], fill=(120, 92, 60), width=8)
d.line([(64, 232), (400, 232)], fill=(120, 92, 60), width=8)
d.ellipse([110, 100, 190, 180], fill=(255, 214, 90))
d.ellipse([270, 130, 380, 175], fill=(255, 255, 255, 210))
d.ellipse([90, 290, 220, 335], fill=(255, 255, 255, 190))

# Shelf with jars
d.rectangle([560, 250, 960, 272], fill=(140, 100, 62))
for i, (jx, col) in enumerate([(600, (214, 120, 90)), (700, (120, 170, 130)), (800, (230, 190, 90))]):
    d.rounded_rectangle([jx, 160, jx + 70, 250], 10, fill=col, outline=(90, 64, 40), width=4)
    d.rectangle([jx + 8, 146, jx + 62, 162], fill=(90, 64, 40))

# Counter
d.rectangle([0, 640, W, H], fill=(168, 118, 76))
d.rectangle([0, 640, W, 672], fill=(196, 146, 96))
for y in range(720, H, 72):
    d.line([(0, y), (W, y)], fill=(150, 104, 64), width=3)

# Coffee spill puddle
d.ellipse([120, 800, 560, 920], fill=(92, 56, 32, 235))
d.ellipse([200, 780, 470, 880], fill=(110, 68, 38, 235))
d.ellipse([520, 860, 640, 905], fill=(92, 56, 32, 220))
d.ellipse([70, 880, 170, 920], fill=(92, 56, 32, 200))
for sx, sy, r in [(610, 800, 14), (650, 845, 10), (90, 790, 11), (585, 760, 8)]:
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(92, 56, 32, 220))

# Tipped-over mug on its side
d.rounded_rectangle([250, 720, 470, 830], 26, fill=(198, 62, 52), outline=(120, 34, 28), width=6)
d.ellipse([430, 722, 492, 828], fill=(140, 44, 36), outline=(120, 34, 28), width=6)
d.ellipse([446, 742, 478, 808], fill=(70, 40, 24))
d.arc([205, 735, 285, 820], start=95, end=265, fill=(120, 34, 28), width=16)
d.text((300, 758), "NOT\nME", font=font(34), fill=(255, 240, 220), align="center")

# Cat sitting innocently, one paw raised
cx, cy = 740, 700
# tail
d.arc([cx + 90, cy + 40, cx + 260, cy + 230], start=300, end=130, fill=(70, 70, 78), width=34)
# body
d.ellipse([cx - 130, cy - 60, cx + 130, cy + 240], fill=(88, 88, 98), outline=(52, 52, 60), width=6)
d.ellipse([cx - 70, cy + 30, cx + 70, cy + 225], fill=(226, 226, 232))
# stripes on body
for i in range(3):
    yy = cy + 10 + i * 46
    d.arc([cx - 128, yy, cx - 40, yy + 60], start=200, end=320, fill=(52, 52, 60), width=9)
    d.arc([cx + 40, yy, cx + 128, yy + 60], start=220, end=340, fill=(52, 52, 60), width=9)
# front legs + paws
d.rounded_rectangle([cx - 78, cy + 150, cx - 28, cy + 255], 22, fill=(88, 88, 98), outline=(52, 52, 60), width=5)
d.rounded_rectangle([cx + 28, cy + 150, cx + 78, cy + 255], 22, fill=(88, 88, 98), outline=(52, 52, 60), width=5)
d.ellipse([cx - 88, cy + 238, cx - 18, cy + 272], fill=(226, 226, 232), outline=(52, 52, 60), width=4)
d.ellipse([cx + 18, cy + 238, cx + 88, cy + 272], fill=(226, 226, 232), outline=(52, 52, 60), width=4)
# raised paw (swearing innocence)
d.line([(cx - 105, cy + 30), (cx - 185, cy - 95)], fill=(88, 88, 98), width=44)
d.ellipse([cx - 222, cy - 140, cx - 148, cy - 66], fill=(226, 226, 232), outline=(52, 52, 60), width=5)
for i in range(3):
    px = cx - 205 + i * 22
    d.line([(px, cy - 128), (px, cy - 104)], fill=(52, 52, 60), width=4)
# head
d.ellipse([cx - 118, cy - 235, cx + 118, cy - 5], fill=(96, 96, 106), outline=(52, 52, 60), width=6)
# ears
d.polygon([(cx - 105, cy - 185), (cx - 88, cy - 300), (cx - 25, cy - 225)], fill=(96, 96, 106), outline=(52, 52, 60))
d.polygon([(cx + 105, cy - 185), (cx + 88, cy - 300), (cx + 25, cy - 225)], fill=(96, 96, 106), outline=(52, 52, 60))
d.polygon([(cx - 88, cy - 205), (cx - 80, cy - 268), (cx - 42, cy - 222)], fill=(244, 170, 180))
d.polygon([(cx + 88, cy - 205), (cx + 80, cy - 268), (cx + 42, cy - 222)], fill=(244, 170, 180))
# forehead stripes
for i in (-1, 0, 1):
    d.line([(cx + i * 34, cy - 228), (cx + i * 34, cy - 190)], fill=(52, 52, 60), width=8)
# wide innocent eyes looking away from the mug
for ex in (cx - 52, cx + 52):
    d.ellipse([ex - 30, cy - 165, ex + 30, cy - 105], fill=(255, 255, 255), outline=(52, 52, 60), width=4)
    d.ellipse([ex + 2, cy - 152, ex + 26, cy - 118], fill=(40, 40, 46))
    d.ellipse([ex + 8, cy - 148, ex + 18, cy - 138], fill=(255, 255, 255))
# nose + mouth (small, unbothered)
d.polygon([(cx - 13, cy - 92), (cx + 13, cy - 92), (cx, cy - 76)], fill=(226, 120, 135))
d.arc([cx - 34, cy - 92, cx, cy - 58], start=20, end=160, fill=(52, 52, 60), width=5)
d.arc([cx, cy - 92, cx + 34, cy - 58], start=20, end=160, fill=(52, 52, 60), width=5)
# whiskers
for sgn in (-1, 1):
    for i, dy in enumerate((-88, -72, -56)):
        d.line([(cx + sgn * 60, cy + dy), (cx + sgn * 165, cy + dy - 14 + i * 14)],
               fill=(240, 240, 244), width=4)

# Speech bubble
d.rounded_rectangle([430, 60, 970, 190], 34, fill=(255, 255, 255), outline=(52, 52, 60), width=6)
d.polygon([(660, 188), (700, 188), (672, 252)], fill=(255, 255, 255), outline=(52, 52, 60))
d.rectangle([656, 180, 706, 196], fill=(255, 255, 255))
d.text((700, 125), "I was nowhere\nnear it.", font=font(52), fill=(40, 40, 46),
       anchor="mm", align="center")

# Caption banner
d.rectangle([0, 952, W, H], fill=(40, 40, 46))
d.text((W // 2, 988), "THE MUG FELL. THE CAT SAW NOTHING.", font=font(40),
       fill=(255, 240, 220), anchor="mm")

out = Path(__file__).resolve().parent / "entry.png"
img.save(out, "PNG", optimize=True)
print(out, out.stat().st_size)
