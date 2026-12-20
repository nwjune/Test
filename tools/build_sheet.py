"""Build assets/sprites.png: Gen 1-2 Gold sprites (PokeAPI) in a 16x16 grid,
recoloured to the 4-shade Game Boy palette. Usage: python3 build_sheet.py SPRITE_DIR OUT"""
import sys
from PIL import Image

PAL = [(0x9b, 0xbc, 0x0f), (0x8b, 0xac, 0x0f), (0x30, 0x62, 0x30), (0x0f, 0x38, 0x0f)]
SIZE, COLS = 56, 16
src, out = sys.argv[1], sys.argv[2]
sheet = Image.new("RGBA", (SIZE * COLS, SIZE * COLS), (0, 0, 0, 0))
for n in range(1, 252):
    im = Image.open(f"{src}/{n}.png").convert("RGBA")
    px = im.load()
    for y in range(SIZE):
        for x in range(SIZE):
            r, g, b, a = px[x, y]
            if a < 128:
                px[x, y] = (0, 0, 0, 0)
                continue
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            idx = 0 if lum > 200 else 1 if lum > 130 else 2 if lum > 60 else 3
            px[x, y] = PAL[idx] + (255,)
    i = n - 1
    sheet.paste(im, ((i % COLS) * SIZE, (i // COLS) * SIZE))
sheet.save(out, optimize=True)
