"""Build the poster frame for the breakfast video from a photo of the room.

The video sits in a 16:9 box and the photograph is 4:3, so a quarter of its
height has to go. Cropping it here rather than leaving it to object-fit means
the choice is deliberate and no pixels are shipped only to be hidden.

CROP_Y is where the kept strip sits vertically: 0.5 is centred, lower numbers
keep more ceiling, higher numbers keep more floor. The room reads best with
the strip just above centre, which keeps the screen at the back and the faces
on the far tables while losing the empty ceiling and the foreground chairs.

Usage:
    python3 scripts/event-photo.py
"""

from PIL import Image
import os

SRC = "originals/breakfast-room.jpg"
OUT = "assets/img"
STEM = "breakfast"
WIDTHS = (1280, 760)      # the box never renders above ~620 CSS px
RATIO = 16 / 9
CROP_Y = 0.46


def build():
    im = Image.open(SRC).convert("RGB")
    w, h = im.size

    keep = round(w / RATIO)
    if keep > h:                       # already wider than 16:9
        keep = h
    top = round((h - keep) * CROP_Y)
    im = im.crop((0, top, w, top + keep))
    print(f"cropped {w}x{h} to {w}x{keep}, {top}px off the top")

    os.makedirs(OUT, exist_ok=True)
    for width in WIDTHS:
        r = im.resize((width, round(width / RATIO)), Image.LANCZOS)
        r.save(f"{OUT}/{STEM}-{width}.jpg", quality=82, optimize=True, progressive=True)
        r.save(f"{OUT}/{STEM}-{width}.webp", quality=78, method=6)
        j = os.path.getsize(f"{OUT}/{STEM}-{width}.jpg") // 1024
        wp = os.path.getsize(f"{OUT}/{STEM}-{width}.webp") // 1024
        print(f"  {width:5}  jpg {j:3}KB   webp {wp:3}KB")


if __name__ == "__main__":
    build()
