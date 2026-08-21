from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

OUT = Path('assets/ai-news-20260822')
OUT.mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
REG = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'

def f(size, bold=True): return ImageFont.truetype(FONT if bold else REG, size)

def gradient(size, left, right):
    w,h=size; im=Image.new('RGB', size); p=im.load()
    for y in range(h):
        for x in range(w):
            t=(x/(w-1))*.72+(y/(h-1))*.28
            p[x,y]=tuple(int(left[i]*(1-t)+right[i]*t) for i in range(3))
    return im.convert('RGBA')

def rr(d, box, fill, radius=28, outline=None, width=1): d.rounded_rectangle(box, radius, fill=fill, outline=outline, width=width)

def weather_scene(im):
    d=ImageDraw.Draw(im); w,h=im.size
    # ocean and island silhouette
    d.rectangle((0,int(h*.65),w,h), fill=(19,91,116,150))
    for y in range(int(h*.68),h,35): d.line((0,y,w,y+18), fill=(111,217,220,95), width=3)
    island=[(int(w*.52),int(h*.73)),(int(w*.62),int(h*.63)),(int(w*.74),int(h*.67)),(int(w*.91),int(h*.58)),(w,int(h*.63)),(w,h),(int(w*.52),h)]
    d.polygon(island, fill=(38,106,100,235))
    # satellite and signal arcs
    cx,cy=int(w*.75),int(h*.27)
    d.ellipse((cx-58,cy-30,cx+58,cy+30), fill=(195,232,237,235), outline=(36,84,118,255), width=4)
    d.line((cx-38,cy,cx+38,cy), fill=(39,91,120,255), width=4)
    d.line((cx,cy-17,cx,cy+17), fill=(39,91,120,255), width=4)
    for r in (100,150,200): d.arc((cx-r,cy-r,cx+r,cy+r),210,330,fill=(255,213,107,210),width=5)
    # warning marker over island
    x,y=int(w*.73),int(h*.66)
    d.polygon([(x,y-55),(x-42,y+28),(x+42,y+28)], fill=(248,189,73,245), outline=(255,240,190,255))
    d.line((x,y-25,x,y+5), fill=(34,72,97,255), width=8); d.ellipse((x-5,y+14,x+5,y+24), fill=(34,72,97,255))
    # rain
    for i in range(12):
        x=int(w*.48+i*w*.04); y=int(h*.33+(i%4)*34)
        d.line((x,y,x-18,y+38),fill=(139,226,239,180),width=4)

def datacenter_scene(im):
    d=ImageDraw.Draw(im); w,h=im.size
    # halls
    for i,x in enumerate(range(int(w*.48),w-90,120)):
        top=int(h*(.28+(i%3)*.07)); rr(d,(x,top,x+92,int(h*.82)),(31,72,112,235),18,(117,225,222,170),2)
        for yy in range(top+28,int(h*.76),38): d.rounded_rectangle((x+15,yy,x+77,yy+10),5,fill=(102,219,222,180))
    # power grid
    d.line((int(w*.48),int(h*.86),int(w*.94),int(h*.86)),fill=(248,205,94,215),width=6)
    for x in [int(w*.56),int(w*.72),int(w*.87)]:
        d.line((x,int(h*.86),x,int(h*.50)),fill=(248,205,94,190),width=4)
        d.ellipse((x-13,int(h*.47),x+13,int(h*.53)),fill=(255,225,130,240))
    # houses/community
    for x in range(80,int(w*.44),130):
        y=int(h*.78); d.polygon([(x,y-50),(x+48,y-86),(x+96,y-50)],fill=(229,184,100,220)); d.rectangle((x+10,y-50,x+86,y+18),fill=(67,117,132,225)); d.rectangle((x+37,y-15,x+58,y+18),fill=(244,218,140,220))
    # water drops
    for x,y in [(170,150),(260,185),(360,115),(400,230)]:
        d.ellipse((x-10,y-18,x+10,y+18),fill=(135,223,238,180))

def cover(path, kind, portrait=False):
    size=(736,1312) if portrait else (1312,736)
    im=gradient(size,(20,57,91),(30,137,132) if kind=='weather' else (54,140,118))
    d=ImageDraw.Draw(im); w,h=size
    if portrait:
        rr(d,(int(w*.07),int(h*.06),int(w*.93),int(h*.40)),(24,71,104,170),34)
    else:
        rr(d,(int(w*.05),int(h*.14),int(w*.47),int(h*.86)),(28,71,104,165),34)
    if kind=='weather': weather_scene(im)
    else: datacenter_scene(im)
    d=ImageDraw.Draw(im)
    labels=['MAZU','AI 气象预警','全球部署'] if kind=='weather' else ['AI 数据中心','社区反弹','水电成本']
    fs=58 if portrait else 64; x=int(w*.10); ys=[.105,.20,.295] if portrait else [.25,.40,.55]
    for label,y in zip(labels,ys): d.text((x,int(h*y)),label,font=f(fs),fill=(248,252,250,255),stroke_width=1,stroke_fill=(10,43,70,255))
    im.convert('RGB').save(path)

def inline(path, kind, n):
    im=gradient((1152,864),(24,69,104),(31,136,132) if kind=='weather' else (53,139,118))
    if kind=='weather': weather_scene(im)
    else: datacenter_scene(im)
    d=ImageDraw.Draw(im); w,h=im.size
    # deterministic per-section variation keeps each inline asset distinct.
    accents=[(255,218,120,205),(123,228,238,190),(239,154,94,190),(178,229,158,185)]
    accent=accents[(n-1)%len(accents)]
    d.rounded_rectangle((70+n*32,110+n*24,220+n*32,145+n*24),18,fill=accent)
    d.line((90+n*55,730,260+n*55,650-n*18),fill=accent,width=6)
    for i in range(6):
        x=90+i*180; y=90+(i%3)*45+n*9
        d.ellipse((x-7,y-7,x+7,y+7),fill=accent)
    im.convert('RGB').save(path)

cover(OUT/'mazu-ai-weather-cover.png','weather')
cover(OUT/'mazu-ai-weather-cover-portrait.png','weather',True)
cover(OUT/'us-ai-datacenter-backlash-cover.png','data')
cover(OUT/'us-ai-datacenter-backlash-cover-portrait.png','data',True)
for kind,stem in [('weather','mazu-ai-weather'),('data','us-ai-datacenter')]:
    for n in range(1,5): inline(OUT/f'{stem}-section-{n}.png',kind,n)
print('generated',len(list(OUT.glob('*.png'))),'PNG files in',OUT)
