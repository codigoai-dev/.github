from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
ROOT=Path(__file__).resolve().parents[1] if Path(__file__).name=='render-banner.py' else Path('/Users/ai/Desktop/resources/github-profiles')
fontroot=Path('/System/Library/Fonts/Supplemental')
def font(size,bold=False): return ImageFont.truetype(str(fontroot/('Arial Bold.ttf' if bold else 'Arial.ttf')),size)
for slug,title,sub,labels in [('aileensuarez',['Build. Connect.','Keep it dependable.'],'FULL-STACK ENGINEERING', ['INTERFACE','SERVICES','DATA']),('codigoai-dev',['Useful software.','Room to grow.'],'PROJECTS / TOOLS / DEVELOPER RESOURCES',['APP','CORE','FEATURES'])]:
 if ROOT.name in ('aileensuarez', 'codigoai-dev') and ROOT.name != slug: continue
 root=ROOT if ROOT.name==slug else ROOT/slug
 frames=[]
 for frame in range(40):
  im=Image.new('RGB',(960,300),'#0c162b');d=ImageDraw.Draw(im)
  for y in range(300):
   t=y/300;d.line((0,y,960,y),fill=(int(15+9*t),int(23+4*t),int(46+10*t)))
  for x in range(0,961,32):d.line((x,0,x,300),fill='#1a2941')
  for y in range(0,301,32):d.line((0,y,960,y),fill='#1a2941')
  d.rounded_rectangle((1,1,958,298),radius=22,outline='#475574',width=2)
  d.line((38,39,95,39),fill='#d18ce9',width=3)
  d.text((38,56),sub,font=font(13,True),fill='#c5a6e8')
  for i,line in enumerate(title):d.text((36,93+i*50),line,font=font(39,True),fill='#f1edfc' if i==0 else '#d79bec')
  d.text((38,232),'Thoughtful engineering. Practical choices.',font=font(17),fill='#b9c6dc')
  pts=[(660,95),(850,95),(755,215)]
  for a,b in [(0,1),(1,2),(2,0)]:
   start,end=pts[a],pts[b];d.line((start,end),fill='#526786',width=2)
   t=(frame/40+a/3)%1;x=start[0]+(end[0]-start[0])*t;y=start[1]+(end[1]-start[1])*t
   d.ellipse((x-5,y-5,x+5,y+5),fill='#d79bec')
  for i,(x,y) in enumerate(pts):
   d.rounded_rectangle((x-69,y-27,x+69,y+27),radius=13,fill='#172940',outline='#9eb5da',width=1)
   text=labels[i];box=d.textbbox((0,0),text,font=font(14,True));w=box[2]-box[0];d.text((x-w/2,y-8),text,font=font(14,True),fill='#e8f0ff')
  frames.append(im)
 palette=frames[0].quantize(colors=96)
 frames=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
 (root/'assets').mkdir(parents=True,exist_ok=True)
 frames[0].convert('RGB').save(root/'assets/engineering.png',optimize=True)
 frames[0].save(root/'assets/engineering.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=1)
 print(slug,(root/'assets/engineering.gif').stat().st_size,'bytes')
