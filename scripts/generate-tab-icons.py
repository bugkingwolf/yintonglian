"""Build the mini-program's native tab icons. Development dependency: Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1] / 'miniprogram/assets/tabbar'
ROOT.mkdir(parents=True, exist_ok=True)
SIZE, SCALE = 81, 4

def build(name, selected):
    image = Image.new('RGBA', (SIZE * SCALE, SIZE * SCALE))
    draw = ImageDraw.Draw(image)
    ink = '#89601f' if selected else '#777970'
    def points(values):
        return [(round(x*SCALE), round(y*SCALE)) for x, y in values]
    def line(values, width=4):
        p = points(values)
        draw.line(p, fill=ink, width=width*SCALE, joint='curve')
        for x, y in (p[0], p[-1]):
            r = width*SCALE/2
            draw.ellipse((x-r, y-r, x+r, y+r), fill=ink)
    def rounded(box, radius, fill=None, outline=None, width=3):
        draw.rounded_rectangle(tuple(round(v*SCALE) for v in box), radius=radius*SCALE,
                               fill=fill, outline=outline, width=width*SCALE)
    if selected:
        rounded((3, 3, 78, 78), 25, '#f5ecda')
    if name == 'home':
        line([(17,37),(40.5,17),(64,37)])
        line([(22,35),(22,62),(34,62),(34,47),(47,47),(47,62),(59,62),(59,35)])
    elif name == 'cases':
        for x,y in [(19,19),(45,19),(19,45),(45,45)]:
            rounded((x,y,x+18,y+18),5, '#dfc58d' if selected else None, ink)
    elif name == 'platforms':
        line([(16,32),(40.5,19),(65,32),(40.5,45),(16,32)])
        line([(18,43),(40.5,56),(63,43)])
        line([(18,54),(40.5,67),(63,54)])
    elif name == 'about':
        draw.ellipse(tuple(v*SCALE for v in (30,17,51,38)),fill='#dfc58d' if selected else None,outline=ink,width=4*SCALE)
        draw.arc(tuple(v*SCALE for v in (19,43,62,84)),180,360,fill=ink,width=4*SCALE)
        line([(19,63),(62,63)])
    image.resize((SIZE,SIZE),Image.Resampling.LANCZOS).save(ROOT / f'{name}{"-active" if selected else ""}.png', optimize=True)

for name in ['home','cases','platforms','about']:
    for selected in [False,True]: build(name, selected)
