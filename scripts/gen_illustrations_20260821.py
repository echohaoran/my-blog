from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random

OUT = Path('assets/ai-news-20260821')
OUT.mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
REG = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'

def font(size, bold=True): return ImageFont.truetype(FONT if bold else REG, size)

def bg(size, c1, c2):
    w,h=size; im=Image.new('RGB',size); px=im.load()
    for y in range(h):
        t=y/(h-1)
        for x in range(w):
            u=x/(w-1); q=(u*.72+t*.28)
            px[x,y]=tuple(int(c1[i]*(1-q)+c2[i]*q) for i in range(3))
    return im.convert('RGBA')

def rounded(draw, box, fill, radius=30, outline=None, width=1): draw.rounded_rectangle(box,radius,fill=fill,outline=outline,width=width)

def robot_scene(im, seed=1):
    d=ImageDraw.Draw(im); w,h=im.size; random.seed(seed)
    # city/grid floor
    for x in range(int(w*.48),w,90): d.line((x,int(h*.70),x+170,h),fill=(120,180,220,80),width=2)
    for y in range(int(h*.72),h,55): d.line((int(w*.45),y,w,y),fill=(120,180,220,70),width=2)
    # exchange board
    rounded(d,(int(w*.58),int(h*.12),int(w*.94),int(h*.44)),(18,43,78,210),25,(94,202,219,180),2)
    # The cover's verified keyword layer is rendered separately; keep the market board text-free.
    d.line((int(w*.62),int(h*.30),int(w*.86),int(h*.30)),fill=(188,239,255,180),width=5)
    # humanoid
    cx=int(w*.70); base=int(h*.86); scale=min(w,h)/900
    col=(170,220,234,255); dark=(44,87,125,255); hi=(226,250,255,255)
    d.ellipse((cx-62,base-440,cx+62,base-316),fill=dark,outline=hi,width=4)
    d.ellipse((cx-32,base-414,cx+32,base-365),fill=(56,180,206,255))
    rounded(d,(cx-105,base-315,cx+105,base-80),col,42,dark,5)
    d.line((cx-75,base-250,cx+75,base-250),fill=dark,width=8)
    d.line((cx-70,base-80,cx-145,base+10),fill=col,width=28)
    d.line((cx+70,base-80,cx+145,base+10),fill=col,width=28)
    d.ellipse((cx-160,base-10,cx-120,base+30),fill=hi,outline=dark,width=4)
    d.ellipse((cx+120,base-10,cx+160,base+30),fill=hi,outline=dark,width=4)
    d.line((cx-85,base-160,cx-180,base-65),fill=col,width=26); d.line((cx+85,base-160,cx+180,base-65),fill=col,width=26)
    d.ellipse((cx-200,base-82,cx-165,base-47),fill=hi,outline=dark,width=4); d.ellipse((cx+165,base-82,cx+200,base-47),fill=hi,outline=dark,width=4)

def datacenter_scene(im, seed=2):
    d=ImageDraw.Draw(im); w,h=im.size
    # skyline/data halls
    for i,x in enumerate(range(int(w*.48),w-80,130)):
        top=int(h*(.26+(i%3)*.08)); rounded(d,(x,top,x+100,int(h*.82)),(35,72,113,230),18,(104,220,226,180),2)
        for yy in range(top+35,int(h*.76),42): d.rounded_rectangle((x+18,yy,x+82,yy+12),6,fill=(94,220,222,170))
    # energy
    d.line((int(w*.50),int(h*.84),int(w*.94),int(h*.84)),fill=(105,215,211,180),width=5)
    for x in [int(w*.55),int(w*.73),int(w*.88)]:
        d.line((x,int(h*.84),x,int(h*.50)),fill=(105,215,211,170),width=4)
        d.ellipse((x-14,int(h*.48),x+14,int(h*.54)),fill=(255,203,86,230))
    d.arc((int(w*.53),int(h*.10),int(w*.93),int(h*.62)),190,350,fill=(255,203,86,220),width=4)

def cover(path, kind, portrait=False):
    size=(736,1312) if portrait else (1312,736)
    im=bg(size,(17,50,86),(27,116,128)) if kind=='robot' else bg(size,(12,48,78),(38,126,120))
    d=ImageDraw.Draw(im); w,h=size
    # non-black translucent left panel blended into scene
    rounded(d,(int(w*.05),int(h*.14),int(w*.47),int(h*.86)),(22,62,101,175),34)
    if portrait:
        # rearrange panel top, scene below
        im=bg(size,(17,50,86),(27,116,128)) if kind=='robot' else bg(size,(12,48,78),(38,126,120))
        d=ImageDraw.Draw(im); rounded(d,(int(w*.08),int(h*.06),int(w*.92),int(h*.39)),(22,62,101,170),34)
    if kind=='robot': robot_scene(im,1)
    else: datacenter_scene(im,2)
    d=ImageDraw.Draw(im); labels = ['宇树上市','人形机器人','629%'] if kind=='robot' else ['AI算力','亚太数据中心','26.5GW']
    fs=64 if not portrait else 56; x=int(w*.10); ys=[.25,.40,.55] if not portrait else [.11,.20,.29]
    for lab,y in zip(labels,ys): d.text((x,int(h*y)),lab,font=font(fs),fill=(245,250,250,255),stroke_width=1,stroke_fill=(10,40,65,255))
    im.convert('RGB').save(path)

def inline(path, kind, n):
    im=bg((1152,864),(24,66,102),(31,128,133)) if kind=='robot' else bg((1152,864),(17,61,93),(43,139,123))
    d=ImageDraw.Draw(im); w,h=im.size
    # abstract editorial scene, no labels
    if kind=='robot': robot_scene(im,10+n)
    else: datacenter_scene(im,20+n)
    # add thematic overlays, no text
    for i in range(5):
        x=80+i*210; d.ellipse((x,80+i*30,x+16,96+i*30),fill=(255,215,110,210))
    im.convert('RGB').save(path)

cover(OUT/'unitree-robotics-ipo-cover.png','robot')
cover(OUT/'unitree-robotics-ipo-cover-portrait.png','robot',True)
cover(OUT/'apac-ai-data-centers-cover.png','data')
cover(OUT/'apac-ai-data-centers-cover-portrait.png','data',True)
for kind, stem in [('robot','unitree-robotics-ipo'),('data','apac-ai-data-centers')]:
    for n in range(1,5): inline(OUT/f'{stem}-section-{n}.png',kind,n)
print('generated', len(list(OUT.glob('*.png'))), 'PNG files in', OUT)
