#!/usr/bin/env python3
"""Generate print.png and demo.gif for ARA 1434 (PIL only, offline, deterministic)."""
import os, math
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACCENT="#a78bfa"; ACCENT2="#38bdf8"
def font(s,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,s) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(t=0.0):
    W,H=1200,750; img=Image.new("RGB",(W,H),(7,11,22)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H): d.line([(0,y),(W,y)],fill=(7+8*y//H,11+10*y//H,22+22*y//H))
    d.ellipse([-160,-200,420,320],fill=hx(ACCENT)+(52,)); d.ellipse([840,430,1360,900],fill=hx(ACCENT2)+(42,))
    d.rounded_rectangle([48,34,620,92],28,fill=(255,255,255,18),outline=(255,255,255,45))
    d.text((72,48),"ARA 1434 · Radio Telescope Notebook",font=font(25,True),fill=(238,242,255))
    for i,lab in enumerate(["EN","PT","ES"]):
        x=930+i*72; d.rounded_rectangle([x,34,x+60,92],28,fill=hx(ACCENT) if i==0 else (255,255,255,20))
        d.text((x+15,50),lab,font=font(20,True),fill=(17,24,39) if i==0 else (220,240,250))
    d.text((52,116),"dish array field",font=font(30,True),fill=(240,250,255))
    d.rounded_rectangle([48,176,700,692],32,fill=(255,255,255,15),outline=(255,255,255,48),width=2)
    hero="dish array field"
    if "dish" in hero:
        for r in range(3):
            for c in range(4):
                x,y=150+c*150,285+r*150; rad=52+int(4*math.sin(t*6+r+c))
                d.ellipse([x-rad,y-rad,x+rad,y+rad],fill=hx(ACCENT)+(150,),outline=(255,255,255,200),width=3)
                d.line([(x,y),(x+42,y-42)],fill=(255,255,255),width=5); d.ellipse([x+36,y-48,x+50,y-34],fill=hx(ACCENT2))
    elif "spectrum" in hero:
        cols=[(180,83,9),(250,204,21),(34,197,94),(56,189,248),(129,140,248),(232,121,249)]
        for i,col in enumerate(cols): d.rectangle([90+i*94,300,90+(i+1)*94,470],fill=col+(225,))
        x=120+480*t; d.line([(x,270),(x,510)],fill=(255,255,255),width=7)
        for i,lab in enumerate(["radio","micro","IR","vis","UV","X/gamma"]): d.text((96+i*94,492),lab,font=font(19,True),fill=(230,240,255))
    elif "accretion" in hero:
        cx,cy=374,434
        for k in range(90):
            ang=k/90*math.pi*5+t*2; rad=58+k*2.1
            x,y=cx+rad*math.cos(ang),cy+rad*0.62*math.sin(ang)
            d.ellipse([x-9,y-9,x+9,y+9],fill=hx(ACCENT) if k%3 else hx(ACCENT2))
        d.ellipse([cx-62,cy-62,cx+62,cy+62],fill=(0,0,0),outline=hx(ACCENT2),width=6)
    else:
        for r in range(3):
            for c in range(3):
                cx,cy=165+c*205,300+r*150
                for k in range(46):
                    ang=k/46*math.pi*4+t*1.5+r+c; rad=4+k*1.5
                    x,y=cx+rad*math.cos(ang),cy+rad*0.66*math.sin(ang)
                    d.ellipse([x-5,y-5,x+5,y+5],fill=hx(ACCENT) if k%3 else hx(ACCENT2))
                d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=(255,255,255))
    cards={"1434":[("BAND","L"),("FREQ","1420 MHz"),("DISH","25 m")],"1435":[("BAND","visible"),("WAVE","500 nm"),("ENERGY","2.48 eV")],"1436":[("MASS","10 Msun"),("Rs","29.5 km"),("ISCO","88.6 km")],"1437":[("GALAXIES","10"),("NEAREST","LMC"),("FARTHEST","29 Mly")]}["1434"]
    for i,(lab,val) in enumerate(cards):
        y=176+i*132; d.rounded_rectangle([732,y,1152,y+112],28,fill=(255,255,255,18),outline=(255,255,255,45))
        d.text((762,y+18),lab,font=font(19,True),fill=hx(ACCENT)); d.text((762,y+48),val,font=font(37,True),fill=(255,255,255))
    d.rounded_rectangle([732,572,1152,692],28,fill=hx(ACCENT)+(230,))
    d.text((762,606),"EN · PT · ES",font=font(34,True),fill=(17,24,39))
    return img
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(0.35).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets ok")
if __name__=="__main__": main()
