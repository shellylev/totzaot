"""Draw the app icon: a potion bottle in a pastel sky (needs Pillow)."""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

N = 2048
def grad(top, bottom):
    g = Image.new('RGB', (1, N))
    for y in range(N):
        g.putpixel((0, y), tuple(round(a + (b - a) * y / N) for a, b in zip(top, bottom)))
    return g.resize((N, N))
def u(*v): return [x * N / 100 for x in v]
def star(d, x, y, r, fill):
    k = r * .2
    d.polygon([(p * N / 100, q * N / 100) for p, q in
               [(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k), (x, y + r), (x - k, y + k), (x - r, y), (x - k, y - k)]], fill=fill)
def bottle(grow):
    m = Image.new('L', (N, N)); d = ImageDraw.Draw(m)
    d.ellipse(u(25 - grow, 36 - grow, 75 + grow, 86 + grow), fill=255)
    d.rectangle(u(42 - grow, 27, 58 + grow, 45), fill=255)
    return m

img = grad((160, 216, 255), (236, 205, 250))
d = ImageDraw.Draw(img)
img.paste((255, 255, 255), mask=bottle(2.6))
img.paste((236, 243, 255), mask=bottle(0))
wave = Image.new('L', (N, N)); w = ImageDraw.Draw(wave)
w.rectangle(u(0, 56, 100, 100), fill=255)
w.ellipse(u(22, 52, 50, 61), fill=255); w.ellipse(u(50, 52, 78, 61), fill=0)
img.paste(grad((110, 205, 255), (150, 110, 240)), mask=ImageChops.multiply(wave, bottle(0)))
d.rounded_rectangle(u(37, 24, 63, 30), N * .03, fill=(255, 255, 255))
d.rounded_rectangle(u(42, 14, 58, 24.5), N * .025, fill=(255, 160, 210))
star(d, 50, 69, 12, (255, 255, 255))
star(d, 19, 28, 7, (255, 255, 255)); star(d, 82, 24, 9, (255, 246, 214)); star(d, 86, 80, 5, (255, 255, 255))
out = Path(__file__).parent.parent / 'icons'
for size in (180, 512):
    img.resize((size, size), Image.LANCZOS).save(out / f'icon-{size}.png')
