from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math, random

OUT=Path('assets/ai-news-20260823'); OUT.mkdir(parents=True,exist_ok=True)
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
BOLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def font(size,bold=False): return ImageFont.truetype(BOLD if bold else FONT,size)

def rounded(draw,box,fill,rad=24,outline=None,width=2): draw.rounded_rectangle(box,radius=rad,fill=fill,outline=outline,width=width)
def grid(draw,w,h,step=64,color=(255,255,255,18)):
 for x in range(0,w,step): draw.line((x,0,x,h),fill=color,width=1)
 for y in range(0,h,step): draw.line((0,y,w,y),fill=color,width=1)

def cover(stem,labels,kind):
 w,h=1312,736
 im=Image.new('RGB',(w,h),(18,35,58)); px=im.load()
 left=(20,53,88) if kind=='infra' else (55,24,83)
 right=(11,129,151) if kind=='infra' else (207,83,68)
 for x in range(w):
  t=x/(w-1)
  # palette-matched smooth transition
  for y in range(h):
   glow=0.07*math.sin(y/80)+0.03*math.sin(x/55)
   u=max(0,min(1,(t-0.18)/0.82))
   c=tuple(int((1-u)*left[i]+u*right[i]+glow*255) for i in range(3))
   px[x,y]=c
 d=ImageDraw.Draw(im,'RGBA'); grid(d,w,h,64,(255,255,255,14))
 # right-side theme illustration
 if kind=='infra':
  for i in range(5):
   x=730+i*95; rounded(d,(x,245,x+62,570),(13,28,51,220),10,(95,230,220,160),2)
   for j in range(5): d.ellipse((x+15,275+j*48,x+28,288+j*48),fill=(63,225,205,220))
  d.line((690,390,1210,390),fill=(120,245,235,180),width=4)
  for x in [725,1020,1190]: d.ellipse((x-9,381,x+9,399),fill=(255,220,100,240))
  d.arc((700,150,1240,620),190,345,fill=(160,245,240,100),width=3)
 else:
  # playful abstract generated-character silhouettes, no model text
  for cx,cy,r,col in [(960,290,120,(242,166,92,220)),(1110,455,100,(110,220,198,220)),(820,500,90,(230,110,170,210))]:
   d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col,outline=(255,255,255,160),width=3)
   d.ellipse((cx-r//3,cy-r//5,cx-r//8,cy+r//12),fill=(24,35,65,220)); d.ellipse((cx+r//8,cy-r//5,cx+r//3,cy+r//12),fill=(24,35,65,220))
   d.arc((cx-r//3,cy, cx+r//3,cy+r//2),0,180,fill=(255,255,255,200),width=4)
  d.line((760,600,1180,170),fill=(255,255,255,80),width=5)
 # label group on left, vertically centered
 y0=270
 for i,txt in enumerate(labels):
  d.text((100,y0+i*76),txt,font=font(54,True),fill=(255,255,255,255),stroke_width=1,stroke_fill=(10,25,45,100))
 d.text((100,170),'AI 观察',font=font(23),fill=(210,245,240,220))
 im.save(OUT/f'{stem}-cover-20260823.png')
 # portrait from cover, retain theme and labels
 p=im.resize((736,413),Image.Resampling.LANCZOS)
 portrait=Image.new('RGB',(736,1312),(18,35,58)); portrait.paste(p,(0,350))
 pd=ImageDraw.Draw(portrait,'RGBA'); pd.rectangle((0,0,736,350),fill=(18,35,58,255))
 for i,txt in enumerate(labels): pd.text((48,75+i*73),txt,font=font(45,True),fill=(255,255,255,255))
 portrait.save(OUT/f'{stem}-cover-portrait-20260823.png')

def inline(stem,idx,kind):
 w,h=1152,864; im=Image.new('RGB',(w,h),(18,30,48)); d=ImageDraw.Draw(im,'RGBA'); grid(d,w,h,72,(255,255,255,13))
 if kind=='infra':
  palette=[(55,206,190,220),(75,135,235,200),(244,189,79,220),(132,100,220,200)]
  if idx==1:
   for x,y in [(180,280),(440,220),(700,350),(940,245)]: rounded(d,(x,y,x+150,y+220),(25,75,100,220),18,(100,230,220,180),3); d.ellipse((x+55,y+65,x+95,y+105),fill=(100,245,225,220))
   for a,b in [((330,390),(440,330)),((590,330),(700,420)),((850,460),(940,355))]: d.line((*a,*b),fill=(130,245,235,180),width=6)
  elif idx==2:
   for x in range(150,1000,170): rounded(d,(x,220,x+115,680),(12,29,51,235),16,(71,218,201,180),3)
   for x in range(205,1000,170):
    for y in range(285,620,70): d.ellipse((x,y,x+18,y+18),fill=(248,192,89,230))
   d.line((100,730,1050,730),fill=(80,210,230,180),width=5)
  elif idx==3:
   pts=[(120,600),(300,420),(455,500),(650,260),(830,350),(1040,180)]
   d.line(pts,fill=(75,225,210,230),width=10)
   for x,y in pts: d.ellipse((x-16,y-16,x+16,y+16),fill=(244,190,72,240))
   d.text((125,110),'SUPPLY  /  POWER  /  NETWORK',font=font(32,True),fill=(205,245,240,220))
  else:
   d.ellipse((220,180,630,590),fill=(35,95,125,220),outline=(90,232,214,200),width=5); d.ellipse((530,250,980,700),fill=(30,72,100,210),outline=(90,232,214,160),width=5)
   d.line((410,385,760,470),fill=(255,221,102,220),width=10); d.line((430,500,730,330),fill=(255,221,102,170),width=8)
 else:
  palette=[(225,111,138,220),(112,201,188,220),(244,175,84,220),(139,112,221,200)]
  if idx==1:
   for i,(x,y) in enumerate([(170,260),(460,180),(760,300)]):
    d.ellipse((x,y,x+220,y+220),fill=palette[i],outline=(255,255,255,140),width=4); d.ellipse((x+60,y+70,x+90,y+105),fill=(32,40,68,230)); d.ellipse((x+130,y+70,x+160,y+105),fill=(32,40,68,230)); d.arc((x+65,y+110,x+155,y+175),0,180,fill=(255,255,255,220),width=5)
   d.line((360,370,460,300),fill=(255,255,255,150),width=4); d.line((680,350,760,410),fill=(255,255,255,150),width=4)
  elif idx==2:
   d.rectangle((140,170,490,650),fill=(39,49,83,230),outline=(245,175,94,220),width=5); d.rectangle((660,210,1010,690),fill=(57,42,94,220),outline=(111,220,191,220),width=5)
   d.line((490,400,660,400),fill=(255,255,255,180),width=7); d.polygon((625,380,660,400,625,420),fill=(255,255,255,200))
   d.text((200,260),'IDEA',font=font(54,True),fill=(255,224,145,230)); d.text((720,300),'IMAGE',font=font(48,True),fill=(193,255,229,230))
  elif idx==3:
   for i in range(5): d.rectangle((140+i*190,530-i*60,290+i*190,650-i*60),fill=(45,65,95,240),outline=(125,220,205,200),width=3)
   d.arc((250,170,900,760),190,340,fill=(255,193,93,220),width=8)
   d.ellipse((555,430,595,470),fill=(255,232,130,240))
  else:
   d.polygon([(170,570),(350,240),(530,570)],fill=(94,73,141,230),outline=(244,164,108,220)); d.polygon([(620,570),(800,240),(980,570)],fill=(55,113,124,230),outline=(111,224,197,220)); d.line((350,400,800,400),fill=(255,255,255,160),width=7)
 d.text((58,58),f'{"APAC AI INFRA" if kind=="infra" else "AI ART RIGHTS"}  /  {idx:02d}',font=font(25,True),fill=(220,245,240,220))
 im.save(OUT/f'{stem}-section-{idx}-20260823.png')

cover('china-ai-infrastructure-apac',['亚洲 AI 算力','基础设施竞速'],'infra')
cover('ai-art-copyright-brainrot',['AI 角色版权','脑残梗争议'],'art')
for k in ['infra','art']:
 stem='china-ai-infrastructure-apac' if k=='infra' else 'ai-art-copyright-brainrot'
 for i in range(1,5): inline(stem,i,k)
print('generated',len(list(OUT.glob('*.png'))),'files in',OUT)
