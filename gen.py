from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
img=Image.new('RGB',(W,H),(247,242,230)); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.load_default()
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); SAN=lambda s:F('DejaVuSans-Bold.ttf',s); REG=lambda s:F('DejaVuSans.ttf',s)
NAVY=(13,38,66); RED=(178,32,40); TEAL=(0,105,110); GOLD=(232,176,64); INK=(24,24,28); MUT=(92,88,80); CARD=(255,252,244); LINE=(205,196,176)
def wrap(t,f,w):
    words=t.split(); lines=[]; cur=''
    for x in words:
        s=(cur+' '+x).strip()
        if d.textlength(s,font=f)<=w: cur=s
        else: lines.append(cur); cur=x
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill=INK,w=300,lh=None,maxl=9):
    lh=lh or int(f.size*1.18)
    for ln in wrap(t,f,w)[:maxl]:
        d.text((x,y),ln,font=f,fill=fill); y+=lh
    return y
def pill(x,y,t,fill):
    f=SAN(9); w=d.textlength(t,font=f)+12
    d.rounded_rectangle([x,y,x+w,y+16],8,fill=fill); d.text((x+6,y+3),t,font=f,fill=(255,255,255)); return x+w+5
def num(x,y,n,fill=RED):
    d.ellipse([x,y,x+26,y+26],fill=fill); s=str(n); f=SAN(13)
    d.text((x+13-d.textlength(s,font=f)/2,y+5),s,font=f,fill=(255,255,255))
# header - dark masthead, gold rule (geometry variant b476)
d.rectangle([0,0,W,112],fill=NAVY); d.rectangle([0,112,W,118],fill=GOLD)
d.text((18,10),'THE WORLD IN A DAY',font=SER(44),fill=(255,250,235))
d.text((20,66),'Saturday 5 December 2026',font=SER(27),fill=GOLD)
d.text((742,18),'30 STORIES',font=SAN(22),fill=(255,255,255))
d.text((742,48),'13 PICTURED',font=SAN(22),fill=(255,255,255))
d.text((742,80),'ONE DAY • VERIFIED STATUS',font=SAN(11),fill=(190,205,225))
d.rectangle([0,118,W,144],fill=RED)
d.text((16,123),'BREAKING  •  GAMBIA VOTES  •  KYIV BARRAGE  •  FUJIAN TUNNEL FIRE  •  RIYADH MISSILE DOWNED  •  BITCOIN BELOW $50K',font=SAN(13),fill=(255,255,255))
# KPI strip
kpis=[('1.15M','Gambia voters'),('4','killed Kyiv/Kaniv'),('123','drones overnight'),('26','dead Fujian fire'),('5 + ~30','Reko Diq dead/hostages'),('1961','last US military execution'),('3rd','night over Riyadh')]
x=14
for v,l in kpis:
    w=138
    d.rounded_rectangle([x,152,x+w,200],7,fill=CARD,outline=LINE,width=2)
    d.text((x+8,156),v,font=SAN(19),fill=RED); text(x+8,180,l,REG(9),MUT,w-14,11,2)
    x+=w+7
def scene(x,y,w,h,kind):
    global d
    _layer=Image.new('RGBA',(W,H),(0,0,0,0)); _real=d; d=ImageDraw.Draw(_layer)
    _rw,_rh=(310,86) if w>150 else (200,122)
    _scene_draw(x,y,_rw,_rh,kind)
    _crop=_layer.crop((x,y,x+_rw,y+_rh)).resize((w,h))
    d=_real; img.paste(_crop,(x,y),_crop)
    d.rounded_rectangle([x,y,x+w,y+h],6,outline=LINE,width=1)
def _scene_draw(x,y,w,h,kind):
    # sky bands vary by kind hash for luminance diversity
    pal=[(183,214,232),(250,214,165),(198,226,205),(240,198,198),(210,205,238),(255,230,180)]
    bg=pal[sum(map(ord,kind))%len(pal)]
    d.rounded_rectangle([x,y,x+w,y+h],6,fill=bg)
    d.ellipse([x+w-42,y+8,x+w-14,y+36],fill=(255,214,90))
    gy=y+h-14; d.rectangle([x,gy,x+w,y+h],fill=(90,120,90))
    cx=x+w//2
    if kind=='vote':
        d.rectangle([cx-42,gy-42,cx+42,gy],fill=(255,255,255),outline=NAVY,width=3); d.rectangle([cx-30,gy-52,cx+30,gy-42],fill=NAVY)
        d.rectangle([cx-16,gy-86,cx+16,gy-52],fill=(255,255,255),outline=RED,width=3); d.text((cx-7,gy-82),'✓',font=SAN(22),fill=RED)
        for i in range(5): d.ellipse([x+14+i*16,gy-10,x+26+i*16,gy+2],fill=[RED,TEAL,GOLD,NAVY,(120,60,160)][i])
    elif kind=='city':
        for i,hh in enumerate([52,78,62,88,48]):
            bx=x+12+i*((w-24)//5); d.rectangle([bx,gy-hh,bx+30,gy],fill=(52,64,86))
            for r in range(3): d.rectangle([bx+6,gy-hh+8+r*16,bx+14,gy-hh+16+r*16],fill=GOLD)
        for i in range(4): d.line([x+20+i*38,y+12,cx,gy-70],fill=RED,width=3); d.ellipse([cx-12+i*8,gy-84,cx+16+i*8,gy-56],fill=(245,130,40))
    elif kind=='tunnel':
        d.pieslice([cx-78,gy-96,cx+78,gy+40],180,360,fill=(70,70,78)); d.pieslice([cx-58,gy-76,cx+58,gy+30],180,360,fill=(25,25,30))
        d.rectangle([cx-34,gy-34,cx+34,gy-8],fill=(200,60,40)); d.rectangle([cx+20,gy-46,cx+44,gy-8],fill=(160,40,30))
        for i in range(6): d.polygon([(cx-40+i*16,gy-34),(cx-32+i*16,gy-66-(i%3)*10),(cx-24+i*16,gy-34)],fill=(245,140,30) if i%2 else (230,60,30))
    elif kind=='missile':
        for i,hh in enumerate([38,58,44,66]): bx=x+14+i*((w-28)//4); d.rectangle([bx,gy-hh,bx+26,gy],fill=(214,190,150))
        d.line([x+16,y+h-24,x+w-30,y+18],fill=RED,width=4); d.polygon([(x+w-30,y+18),(x+w-52,y+20),(x+w-34,y+36)],fill=RED)
        d.arc([cx-52,y+8,cx+52,y+92],200,340,fill=TEAL,width=5); d.text((cx-8,y+22),'✕',font=SAN(26),fill=TEAL)
    elif kind=='court':
        d.polygon([(cx-70,gy-72),(cx,gy-98),(cx+70,gy-72)],fill=(240,235,220),outline=NAVY)
        for i in range(5): bx=cx-56+i*28; d.rectangle([bx,gy-68,bx+12,gy-12],fill=(255,255,255),outline=MUT)
        d.rectangle([cx-72,gy-12,cx+72,gy],fill=NAVY)
    elif kind=='jet':
        d.polygon([(x+18,gy-38),(cx+30,gy-62),(x+w-18,gy-70),(cx+18,gy-34),(cx+44,gy-12),(cx-6,gy-28),(x+30,gy-10)],fill=(70,90,120),outline=NAVY)
        d.line([x+10,gy-8,x+w-10,gy-8],fill=(40,110,180),width=6)
        for i in range(4): d.arc([x+18+i*44,gy-22,x+58+i*44,gy+2],0,180,fill=(255,255,255),width=3)
    elif kind=='mine':
        d.polygon([(x+8,gy),(cx-30,gy-92),(cx+24,gy)],fill=(130,105,85)); d.polygon([(cx-6,gy),(cx+52,gy-74),(x+w-8,gy)],fill=(105,85,70))
        d.pieslice([cx-28,gy-44,cx+28,gy+16],180,360,fill=(30,25,22)); d.line([cx-60,gy-70,cx-60,gy],fill=INK,width=4); d.polygon([(cx-60,gy-70),(cx-34,gy-60),(cx-60,gy-50)],fill=RED)
    elif kind=='btc':
        pts=[(x+16,gy-66),(x+52,gy-52),(x+86,gy-70),(x+120,gy-34),(x+w-20,gy-16)]
        d.line(pts,fill=RED,width=5)
        for px,py in pts: d.ellipse([px-5,py-5,px+5,py+5],fill=NAVY)
        d.ellipse([cx-24,y+10,cx+24,y+58],fill=GOLD,outline=(180,130,20),width=3); d.text((cx-9,y+20),'₿',font=SAN(28),fill=(90,60,0))
    elif kind=='power':
        d.line([cx,gy,cx,gy-92],fill=INK,width=5); d.line([cx-46,gy-82,cx+46,gy-82],fill=INK,width=4); d.line([cx-38,gy-62,cx+38,gy-62],fill=INK,width=4)
        d.line([cx-46,gy-82,cx,gy],fill=INK,width=3); d.line([cx+46,gy-82,cx,gy],fill=INK,width=3)
        d.polygon([(cx+34,gy-88),(cx+18,gy-54),(cx+32,gy-54),(cx+16,gy-24),(cx+48,gy-60),(cx+34,gy-60)],fill=GOLD,outline=RED)
    elif kind=='forum':
        d.rectangle([cx-72,gy-70,cx+72,gy],fill=(245,240,225),outline=NAVY,width=2)
        for i in range(6): bx=cx-62+i*22; d.rectangle([bx,gy-58,bx+10,gy-10],fill=TEAL)
        d.polygon([(cx-78,gy-70),(cx,gy-96),(cx+78,gy-70)],fill=NAVY)
    elif kind=='ship':
        d.polygon([(x+16,gy-26),(x+w-16,gy-26),(x+w-38,gy-4),(x+38,gy-4)],fill=(60,70,90))
        d.rectangle([cx-44,gy-52,cx+44,gy-26],fill=(190,70,50)); d.rectangle([cx+48,gy-72,cx+66,gy-26],fill=(240,240,240))
        for i in range(4): d.polygon([(cx-30+i*20,gy-52),(cx-20+i*20,gy-82-(i%2)*12),(cx-10+i*20,gy-52)],fill=(245,130,30))
        d.line([x+8,gy+4,x+w-8,gy+4],fill=(40,110,180),width=6)
    elif kind=='factory':
        d.rectangle([cx-66,gy-48,cx+30,gy],fill=(170,160,150)); d.rectangle([cx+36,gy-92,cx+56,gy],fill=(140,130,120))
        for i in range(4): d.ellipse([cx+34+i*8,gy-112-i*4,cx+58+i*8,gy-88-i*4],fill=(210,210,210))
        d.ellipse([cx-30,gy-78,cx+18,gy-34],fill=(245,140,40)); d.text((cx-8,gy-70),'!',font=SAN(30),fill=RED)
    elif kind=='dam':
        d.rectangle([x+14,gy-58,x+w-14,gy-30],fill=(160,160,165))
        for i in range(5): d.rectangle([x+24+i*36,gy-58,x+36+i*36,gy-30],fill=(120,120,128))
        d.rectangle([x+14,gy-30,x+w-14,gy],fill=(60,140,200))
        for i in range(4): d.arc([x+22+i*44,gy-24,x+62+i*44,gy],0,180,fill=(255,255,255),width=3)
    else:
        d.ellipse([cx-34,gy-84,cx+34,gy-16],fill=GOLD)
heroes=[
 (1,'AFRICA • ELECTION','Gambia votes as Barrow seeks a third term','1.15M voters, marbles, 7 candidates. WHY: rare ballot tests incumbent.','CONFIRMED','Wire reports','vote'),
 (2,'EUROPE • WAR','Russian barrage hits Kyiv and Kaniv overnight','123 drones, 25 cruise missiles, 4 killed. WHY: mass night attack.','CONFIRMED','Officials + wire','city'),
 (3,'ASIA • DISASTER','Fujian tunnel truck fire kills 26','Truck fire in a tunnel. WHY: tunnel safety and rescue in focus.','CONFIRMED','Wire reports','tunnel'),
]
x=14
for n,kick,head,body,st,src,kind in heroes:
    w=326; y=208; h=196
    d.rounded_rectangle([x,y,x+w,y+h],9,fill=CARD,outline=LINE,width=2)
    scene(x+8,y+8,w-16,70,kind); num(x+12,y+12,n)
    d.text((x+12,y+84),kick,font=SAN(10),fill=TEAL)
    yy=text(x+12,y+98,head,SER(17),INK,w-24,20,2)
    yy=text(x+12,yy+2,body,REG(11),MUT,w-24,14,2)
    pill(x+12,y+h-22,st,TEAL if st=='CONFIRMED' else (200,130,20)); d.text((x+118,y+h-19),src,font=REG(10),fill=MUT)
    x+=w+9
cards=[
 (4,'MIDDLE EAST • DEFENCE','Houthi missile downed over Riyadh','Third night; intercepted.','REPORTED','missile'),
 (5,'AMERICAS • JUSTICE','Fort Hood execution set for 1pm CST','Hasan squad scheduled.','CONFIRMED','court'),
 (6,'MIDDLE EAST • AVIATION','US F-16 down near Hormuz off Oman','Pilot rescued by drone boat.','CLAIM','jet'),
 (7,'ASIA • SECURITY','Reko Diq mine attack: 5 killed','24–30 hostages held.','REPORTED','mine'),
 (8,'MARKETS • CRYPTO','Bitcoin falls below $50,000','Range $41k–$45k intraday.','REPORTED','btc'),
 (9,'EUROPE • ENERGY','Ukraine faces all-day power cuts','Grid strikes, wide outages.','CONFIRMED','power'),
 (10,'MIDDLE EAST • DIPLOMACY','Doha Forum opens amid stalemate','Iran–US deadlock leads.','REPORTED','forum'),
 (11,'MIDDLE EAST • SHIPPING','Tankers hit and burning off Fujairah','Fire near Hormuz lanes.','REPORTED','ship'),
 (12,'EUROPE • INCIDENT','Sarov explosion kills 5','Radiation readings reported normal.','REPORTED','factory'),
 (13,'EUROPE • WAR','Kaniv dam hit, traffic closed','Dam strike is a claim; crossings shut.','CLAIM','dam'),
]
# 10 scene cards: 2 cols x 5 rows left, map+ALSO right rail
for i,(n,kick,head,body,st,kind) in enumerate(cards):
    col=i%2; row=i//2; x=14+col*318; y=414+row*74; w=310; h=68
    d.rounded_rectangle([x,y,x+w,y+h],7,fill=CARD,outline=LINE,width=1)
    scene(x+6,y+6,92,56,kind); num(x+8,y+8,n,NAVY)
    d.text((x+106,y+5),kick,font=SAN(8),fill=TEAL)
    yy=text(x+106,y+15,head,SAN(11),INK,w-114,13,2)
    text(x+106,yy,body,REG(9),MUT,w-114,11,2)
    pill(x+w-86,y+h-20,st,TEAL if st=='CONFIRMED' else (200,130,20) if st=='REPORTED' else RED)
# map panel right rail
mx,my,mw,mh=652,414,358,196
d.rounded_rectangle([mx,my,mx+mw,my+mh],9,fill=(18,52,86))
d.text((mx+14,my+10),'WORLD MAP — PIN = STORY No.',font=SAN(13),fill=GOLD)
# stylised continents
cont=[[(20,70),(90,52),(128,78),(105,118),(58,132),(28,108)],[(92,138),(128,132),(138,168),(112,188),(94,164)],[(168,58),(238,44),(300,62),(318,96),(262,112),(205,104),(172,84)],[(196,112),(238,108),(252,142),(226,178),(202,150)],[(286,132),(330,126),(342,152),(306,166)]]
for poly in cont: d.polygon([(mx+px,my+py) for px,py in poly],fill=(96,150,110),outline=(180,220,190))
pins=[(1,202,134),(2,224,62),(3,304,90),(4,240,98),(5,68,90),(6,260,106),(7,276,86),(9,212,54),(10,248,116),(11,270,118),(12,254,54),(13,236,76)]
for n,px,py in pins:
    d.ellipse([mx+px-11,my+py-11,mx+px+11,my+py+11],fill=RED,outline=(255,255,255),width=2)
    s=str(n); d.text((mx+px-d.textlength(s,font=SAN(10))/2,my+py-6),s,font=SAN(10),fill=(255,255,255))
# ALSO dark panel
ax,ay,aw,ah=652,618,358,166
d.rounded_rectangle([ax,ay,ax+aw,ay+ah],9,fill=(74,24,36))
d.text((ax+14,ay+10),'ALSO TODAY',font=SER(20),fill=GOLD)
also=[(27,'Bolton sentenced to 6 months in prison — 4 Dec final.','REPORTED'),(28,'US jobs fell 6,000 in November — 4 Dec final.','REPORTED'),(29,'Tunisia migrants: 23 dead — 4 Dec final.','REPORTED'),(30,'Sarov radiation reported normal after blast.','REPORTED')]
yy=ay+40
for n,t,st in also:
    num(ax+12,yy,n,GOLD); d.text((ax+12,yy),str(n),font=SAN(1),fill=(74,24,36))
    yy=text(ax+46,yy+2,t,REG(10),(255,240,225),aw-140,12,2)
    pill(ax+aw-92,yy-14,st,(200,130,20)); yy+=4
# bottom briefs 14-26 in 3 columns
briefs=[
 (14,'Gambia marble ballot: 1.15M voters.','CONFIRMED'),(15,'Seven candidates challenge Barrow.','CONFIRMED'),
 (16,'Farasan pier hit; limited damage.','REPORTED'),(17,'First US military execution since 1961.','CONFIRMED'),
 (18,'2009 Fort Hood attack killed 13.','CONFIRMED'),(19,'F-16 cause disputed: friendly fire vs SAM.','CLAIM'),
 (20,'Reko Diq: 950+ people secured.','REPORTED'),(21,'Hostages include foreigners.','REPORTED'),
 (22,'Bitcoin $41k–$45k intraday range.','REPORTED'),(23,'Quantum/AI fears hit crypto sentiment.','REPORTED'),
 (24,'Waltz named White House press secretary.','REPORTED'),(25,'Hezbollah Qassem protest campaign.','REPORTED'),
 (26,'Artex hack claim; China denies.','CLAIM'),
]
by=792
d.rectangle([0,by-8,W,by-2],fill=NAVY)
d.text((14,by),'MORE BRIEFS 14–26',font=SAN(14),fill=NAVY)
cols=[briefs[0:5],briefs[5:9],briefs[9:13]]
for ci,col in enumerate(cols):
    x=14+ci*338; yy=by+24
    for n,t,st in col:
        num(x,yy,n,TEAL); yy2=text(x+34,yy+3,t,REG(11),INK,210,13,2)
        pill(x+248,yy+4,st,TEAL if st=='CONFIRMED' else (200,130,20) if st=='REPORTED' else RED)
        yy=max(yy+30,yy2+4)
# date check + footer
d.rounded_rectangle([14,958,650,1008],7,fill=(255,244,205),outline=GOLD,width=2)
d.text((26,964),'DATE CHECK',font=SAN(13),fill=RED)
text(26,982,'Bolton, US jobs and Tunisia are 4 December finals — kept out of the leads. Hormuz cause and Kaniv dam remain CLAIM.',REG(11),INK,610,14,2)
d.rounded_rectangle([662,958,1010,1008],7,fill=NAVY)
text(674,964,'LEGEND  ● CONFIRMED  ● REPORTED  ● CLAIM — status shown on every story. Sources: wire + officials.',REG(11),(255,255,255),324,14,3)
os.makedirs('out',exist_ok=True); img.save('out/entry.png'); print('saved',img.size)
