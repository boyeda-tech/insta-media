"""Charte visuelle DB MOF pour stories et couvertures Instagram."""
from PIL import Image, ImageDraw, ImageFont

FD = '/home/claude/fonts/'
CREME = (244, 236, 222)
OR = (198, 164, 104)


def font(name, size, var=None):
    f = ImageFont.truetype(FD + name, size)
    if var:
        f.set_variation_by_name(var)
    return f


def spaced(d, text, y, f, fill, track=6, W=1080):
    widths = [d.textlength(c, font=f) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x = (W - total) / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + track


def centered(d, text, y, f, fill, W=1080):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def story_overlay(im, kicker, title, subtitle, footer='DAVID BOYER  ·  MEILLEUR OUVRIER DE FRANCE'):
    """im : image 1080x1920. Ajoute dégradés haut/bas et la typographie maison."""
    W, H = im.size
    mask = Image.new('L', (W, H), 0)
    md = ImageDraw.Draw(mask)
    for y in range(0, 260):  # voile haut léger
        md.line([(0, y), (W, y)], fill=int(120 * (1 - y / 260)))
    for y in range(1180, H):  # voile bas
        md.line([(0, y), (W, y)], fill=int(215 * min(1, (y - 1180) / 520)))
    im = Image.composite(Image.new('RGB', (W, H), (14, 11, 9)), im, mask)
    d = ImageDraw.Draw(im)
    spaced(d, kicker.upper(), 120, font('Montserrat.ttf', 26, 'Medium'), CREME, track=9)
    centered(d, title, 1470, font('PlayfairDisplay-Italic.ttf', 96, 'Italic'), CREME)
    d.line([(W / 2 - 60, 1610), (W / 2 + 60, 1610)], fill=OR, width=2)
    spaced(d, subtitle.upper(), 1645, font('Montserrat.ttf', 30, 'Regular'), CREME, track=6)
    spaced(d, footer, 1790, font('Montserrat.ttf', 20, 'Medium'), OR, track=5)
    return im
