"""Graficele ep. 005. Hărțile: Natural Earth 1:10m. Traseul e schematic (se spune pe ecran). Cotele AN-2: aceleași ca în blender/an2.py."""
import math
from gfx import *
ARAD=(21.42,46.17); RES=(21.89,45.30); BAL=(17.75,46.83); LOC=(15.95,46.95); BUD=(19.05,47.50); VIE=(16.37,48.21)
COL={"ROU":(.95,.62,.30),"HUN":(.42,.36,.38),"AUT":(.40,.58,.70)}
RUTA=[ARAD,(20.9,46.32),(20.1,46.55),(19.2,46.72),(18.3,46.72),(17.75,46.70),(17.1,46.88),(16.4,46.98),LOC]
def _bg(c,t):
    for i in range(9): y=(i*140+t*9)%(H+140)-70; line(c,0,y,W,y,(.5,.6,.7),.05,1)
def nota(c,s,t,a0=.6): text(c,s,W/2,H-60,40,GREY,eo(pr(t,a0,.4)),MD,"c",1)
def pe_ruta(u):
    D=[math.dist(a,b) for a,b in zip(RUTA,RUTA[1:])]; q=u*sum(D)
    for i,d in enumerate(D):
        if q<=d or i==len(D)-1: k=min(1,q/d); a,b=RUTA[i],RUTA[i+1]; return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k),i
        q-=d
def ruta(c,P,u,col=ORG):
    (lo,la),i=pe_ruta(u); pts=[P(*q) for q in RUTA[:i+1]]+[P(lo,la)]
    for w_,a in((22,.15),(7,1)): c.new_path(); [c.line_to(*q) for q in pts]; c.set_line_join(1); c.set_line_cap(1); c.set_source_rgba(*col,a); c.set_line_width(w_); c.stroke()
    return pts[-1],pts[-2] if len(pts)>1 else pts[-1]
def avion(c,x,y,ang,s=1.,col=INK,a=1.):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    for ww,cc in((12,(0,0,0)),(0,col)):
        for r in((-5,-46,16,92),(-44,-17,10,34)): c.rectangle(*r); 
        c.new_path() if False else None; c.rectangle(-46,-5,78,10); c.set_source_rgba(*cc,a*(.5 if ww else 1)); 
        if ww: c.set_line_width(ww); c.stroke_preserve()
        c.fill()
    c.restore()
def loc(c,P,q,s,t,dx=24,dy=-16,z=50,al="l",col=INK): x,y=P(*q); pin(c,x,y,t,ORG,9); text(c,s,x+dx,y+dy,z,col,eo(t*2.5),SB,al)
def tari(c,P,a=1.,k=("ROU","HUN","AUT")):
    for n,s,q in(("ROU","ROMÂNIA",(23.2,46.2)),("HUN","UNGARIA",(19.3,46.98)),("AUT","AUSTRIA",(15.0,47.35))):
        if n in k: x,y=P(*q); text(c,s,x,y,58,INK,.55*a,B,"c",12,False)
def incercari(c,t,d,T): text(c,"PORNEȘTE",W/2,440,130,GREY,eo(t/.2),SB,"c",8); [ (text(c,"X",W/2-240+i*240,730,260,RED,eo(pr(t,.15+i*.35,.15)),B,"c")) for i in range(2)]; text(c,"?",W/2+240,730,260,INK,eo(pr(t,1.0,.2))*(.6+.4*math.sin(t*6)),B,"c")
def litri(c,t,d,T):
    for i,(v,s,col) in enumerate(((500,"primește pe zi",INK),(650,"îi trebuie",ORG))):
        y=400+i*270; k=eo(pr(t,.1+i*.5,.9)); rect(c,300,y,1320,120,(.16,.2,.25),.9); rect(c,300,y,1320*v/700*k,120,col,1); text(c,("~" if i==0 else "peste ")+str(v)+" l",300,y-24,96,col,eo(pr(t,.1+i*.5,.3))); text(c,s,1620,y-24,60,GREY,eo(pr(t,.2+i*.5,.3)),MD,"r")
def _an2sus(c,x,y,s,a=1.,p=1.,col=INK):
    """AN-2 văzut de sus, la scară: anvergura 18,18 m, aripa de jos 14,24 m, lungimea 12,74 m (nas în sus); s = px pe metru"""
    c.save(); c.translate(x,y); c.set_line_width(5); c.set_line_join(1)
    def cale(pts): c.new_path(); [c.line_to(q[0]*s,q[1]*s) for q in pts]; c.close_path(); c.set_source_rgba(*col,.16*a); c.fill_preserve(); c.set_source_rgba(*col,a); c.stroke()
    cale([(-9.09,-2.6),(9.09,-2.6),(9.09,-.35),(-9.09,-.35)]); cale([(-7.12,-1.7),(7.12,-1.7),(7.12,.3),(-7.12,.3)]); cale([(-3.6,6.6),(3.6,6.6),(3.6,8.0),(-3.6,8.0)]); cale([(-.75,-4.4),(.75,-4.4),(.95,-2),(.95,2.4),(.35,8.3),(-.35,8.3),(-.95,2.4),(-.95,-2)]); c.restore()
def cota(c,x0,y0,x1,y1,s,t,dy=-22,z=80):
    k=eo(pr(t,0,.7)); mx,my=(x0+x1)/2,(y0+y1)/2; line(c,mx-(mx-x0)*k,my-(my-y0)*k,mx+(x1-mx)*k,my+(y1-my)*k,ORG,1,5)
    for x,y in((x0,y0),(x1,y1)): line(c,x-(14 if x0==x1 else 0),y-(14 if y0==y1 else 0),x+(14 if x0==x1 else 0),y+(14 if y0==y1 else 0),ORG,k,5)
    text(c,s,mx+(28 if x0==x1 else 0),my+(26 if x0==x1 else dy),z,INK,eo(pr(t,.35,.3)),B,"l" if x0==x1 else "c",2)
def cote(c,t,d,T): _bg(c,t); s=48; _an2sus(c,W/2,470,s,eo(t/.4)); cota(c,W/2-9.09*s,205,W/2+9.09*s,205,"18 metri",t-.3); cota(c,W/2+10.2*s,470-4.4*s,W/2+10.2*s,470+8.3*s,"",t-1.0); q=at(T,"e5b03","motor,",3.); text(c,"1 MOTOR · 1.000 CP",W/2-4.4*s,980,90,ORG,eo(pr(t,q-.2,.3)),B,"c",3)
def sfecla(c,t,d,T): _bg(c,t); text(c,"„BOMBARDIERUL",W/2,480,190,INK,eo(pr(t,.5,.3)),B,"c",5); text(c,"DE SFECLĂ”",W/2,680,230,ORG,eo(pr(t,.8,.3)),B,"c",5); nota(c,"porecla dată de austrieci",t,1.1)
def traseu(c,t,d,T): _bg(c,t); P=cam((21.0-.8*eo(t/d),46.5),215-10*t/d,.55,.52); harta(c,P,"ro",COL,1.); tari(c,P); loc(c,P,ARAD,"Arad",t-.1,26,14)
def traseu2(c,t,d,T):
    _bg(c,t); P=cam((18.9,46.9),225,.52,.52); harta(c,P,"ro",COL,1.); tari(c,P); loc(c,P,ARAD,"Arad",9,26,14); u=eo(pr(t,.1,d*.8)); (x,y),(x0,y0)=ruta(c,P,max(.02,u)); avion(c,x,y,math.atan2(y-y0,x-x0),.8); text(c,"~400 KM",W/2,H-140,120,INK,eo(pr(t,.4,.3)),B,"c",5); nota(c,"traseu schematic",t)
def ora2(c,t,d,T): text(c,"02:00",W/2,650,430,INK,eo(t/.2),B,"c",10); text(c,"noaptea",W/2,770,90,ORG,eo(pr(t,.3,.3)),SB,"c",4)
def ora655(c,t,d,T): k=eo(pr(t,.1,.4)); text(c,"06:55",W/2,650,430,ORG,k,B,"c",10); text(c,"a patra încercare",W/2,770,90,INK,eo(pr(t,.6,.3)),SB,"c",3)
def om(c,x,y,s,col,a=1.): circ(c,x,y-34*s,13*s,col,a); c.new_path(); c.arc(x,y,20*s,math.pi,0); c.line_to(x+20*s,y+26*s); c.line_to(x-20*s,y+26*s); c.close_path(); c.set_source_rgba(*col,a); c.fill()
def sectiune(c,t,d,T):
    _bg(c,t); s=112; c.save(); c.translate(230,560); c.set_line_join(1); c.new_path(); c.move_to(0,40); c.curve_to(0,-60,60,-130,190,-150); c.line_to(330,-230); c.line_to(520,-230); c.line_to(1230,-190); c.line_to(1460,-330); c.line_to(1480,-90); c.line_to(1240,60); c.line_to(300,170); c.line_to(60,150); c.close_path(); c.set_source_rgba(.13,.17,.22,.95); c.fill_preserve(); c.set_source_rgba(*INK,.9); c.set_line_width(6); c.stroke(); c.restore()
    n=int(20*eo(pr(t,.2,2.2))+.01)
    for i in range(n): sc=i<5; r,q=(0,i) if sc else (1+(i-5)//8,(i-5)%8); x=560+q*128+(28 if r==2 else 0); y=[455,560,650][r]; om(c,x,y,1. if i%2 else .86,ORG if sc else INK,eo((t-.2-i*.11)/.2))
    text(c,"5 PE SCAUNE",430,900,96,ORG,eo(pr(t,.4,.3))); text(c,"15 PE PODEA",1010,900,96,INK,eo(pr(t,1.4,.3)))
def paisprezece(c,t,d,T): text(c,"14",W/2-330,640,400,GREY,eo(t/.2),B,"c"); text(c,"locuri",W/2-330,740,72,GREY,eo(pr(t,.1,.3)),MD,"c"); text(c,"20",W/2+330,640,400,ORG,eo(pr(t,.7,.25)),B,"c"); text(c,"oameni",W/2+330,740,72,INK,eo(pr(t,.8,.3)),MD,"c")
def _radar(c,t,sus=0.):
    _bg(c,t); y0=860; rect(c,0,y0,W,H-y0,(.10,.13,.12),1); line(c,0,y0,W,y0,INK,.7,4); line(c,230,y0,230,y0-150,INK,1,10); circ(c,230,y0-165,30,INK,1,7)
    a=-.13-.10*(.5+.5*math.sin(t*1.6)); 
    for k,al in((0,.30),(1,.16)): g=cairo.LinearGradient(230,0,1750,0); g.add_color_stop_rgba(0,.5,.9,.7,al); g.add_color_stop_rgba(1,.5,.9,.7,0); c.new_path(); c.move_to(230,y0-165); c.line_to(230+1600*math.cos(-.16),y0-165+1600*math.sin(-.16)); c.line_to(230+1600*math.cos(-.75+.2*k),y0-165+1600*math.sin(-.75+.2*k)); c.close_path(); c.set_source(g); c.fill()
def radar(c,t,d,T): _radar(c,t); u=pr(t,0,d); x=1780-1150*u; avion(c,x,800-6*math.sin(t*3),math.pi,1.15,ORG); text(c,"RADARUL",W/2,220,110,(.6,.95,.75),eo(pr(t,.2,.3)),B,"c",6); text(c,"vede ce zboară sus",W/2,305,66,INK,eo(pr(t,.6,.3)),MD,"c",1)
def radar2(c,t,d,T): _radar(c,t); u=pr(t,0,d); x=1700-1250*u; y=800-330*math.sin(math.pi*cl(u*1.15)); v=y<690; avion(c,x,y,math.pi,1.15,RED if v else ORG); v and circ(c,x,y,70+40*((t*2)%1),RED,1-((t*2)%1),6); text(c,"câteva clipe la vedere",W/2,220,96,INK,eo(pr(t,.3,.3)),SB,"c",2)
def bloc(c,t,d,T):
    _bg(c,t); y0=900; m=44; rect(c,0,y0,W,H-y0,(.10,.13,.12),1); line(c,0,y0,W,y0,INK,.7,4); k=eo(pr(t,1.4,.7)); hb=11.2*m*k; rect(c,1180,y0-hb,420,hb,(.42,.40,.38),1)
    for r in range(4):
        for q in range(4):
            yy=y0-hb+34+r*2.75*m
            if yy+60<y0: rect(c,1216+q*96,yy,56,62,(1,.82,.5) if (r*3+q)%4==0 else (.18,.22,.27),k)
    z=5 if t<1.0 else 10; h_=5+5*eo(pr(t,.8,.5)); x=300+520*pr(t,0,d); avion(c,x,y0-h_*m,0,1.5,ORG); line(c,x,y0-h_*m+30,x,y0,ORG,.9,4); text(c,f"{h_:.0f} m",x+28,y0-h_*m/2+20,90,INK,1.); 
    [line(c,40,y0-q*m,62,y0-q*m,GREY,.8,4) or text(c,f"{q} m",76,y0-q*m+14,42,GREY,1.,MD) for q in(5,10,15)]
def harta_gata(c,t,d,T):
    P=cam((18.2,46.85),330,.5,.52); harta(c,P,"ro",COL,1.); x,y=P(17.55,46.8); g=cairo.LinearGradient(x-260,0,x+30,0); g.add_color_stop_rgba(0,.05,.07,.10,1); g.add_color_stop_rgba(1,.05,.07,.10,0); c.set_source(g); c.paint(); (px,py),(qx,qy)=ruta(c,P,.60+.03*pr(t,0,d)); avion(c,px,py,math.atan2(py-qy,px-qx),1.); bx,by=P(17.9,46.98); text(c,"Lacul Balaton",bx+10,by-26,56,BLU,eo(pr(t,.1,.3)),SB); text(c,"?",430,620,330,INK,eo(pr(t,.5,.4))*(.7+.3*math.sin(t*4)),B,"c")
def traseu3(c,t,d,T): _bg(c,t); P=cam((17.0,46.95),300+14*t/d,.5,.52); harta(c,P,"ro",COL,1.); tari(c,P,1.,("AUT",)); (x,y),(x0,y0)=ruta(c,P,.72+.26*eo(pr(t,0,d*.9))); avion(c,x,y,math.atan2(y-y0,x-x0),1.); nota(c,"traseu schematic",t)
def cercuri(c,t,d,T):
    _bg(c,t); P=cam((16.1,46.98),640+40*t/d,.5,.52); harta(c,P,"ro",COL,1.); a=t*1.9; pts=[]; cx,cy=P(*LOC)
    for i in range(90): q=a-i*.06; r=150+26*math.sin(q*.37); pts.append((cx+r*1.25*math.cos(q),cy+r*math.sin(q)))
    for i in range(88): line(c,*pts[i],*pts[i+1],ORG,(1-i/88)*.9,7)
    avion(c,*pts[0],math.atan2(pts[0][1]-pts[1][1],pts[0][0]-pts[1][0]),1.1); text(c,"~50 DE MINUTE",W/2,H-150,120,INK,eo(pr(t,.5,.3)),B,"c",5)
def piratul(c,t,d,T): text(c,"ACȚIUNEA",W/2,430,130,GREY,eo(pr(t,.1,.3)),SB,"c",14); text(c,"„PIRATUL”",W/2,690,300,RED,eo(pr(t,.7,.25)),B,"c",10)
def lumea(c,t,d,T):
    _bg(c,t); P=cam((8,48),13,.62,.50) if False else None
    for i,(s,x,y) in enumerate((("WASHINGTON",470,430),("LONDRA",960,640),("VIENA",1450,430))): k=eo(pr(t,.5+i*.6,.3)); text(c,s,x,y+(1-k)*30,120,INK if i%2==0 else ORG,k,B,"c",5); line(c,x-190,y+34,x+190,y+34,ORG,k,5,k)
    nota(c,"iulie 1980",t,1.2)
def trei_luni(c,t,d,T): text(c,"3 LUNI",W/2,560,300,INK,eo(t/.25),B,"c",6); text(c,"CU SUSPENDARE",W/2,710,120,ORG,eo(pr(t,.5,.3)),B,"c",6)
def douazeci(c,t,d,T): text(c,"~20 DE ANI",W/2,570,300,RED,eo(t/.25),B,"c",6); text(c,"în lipsă, fiecare",W/2,700,90,INK,eo(pr(t,.6,.3)),SB,"c",2)
def poze121(c,t,d,T): text(c,"121",W/2,640,480,INK,eo(t/.2),B,"c",6); text(c,"DE FOTOGRAFII",W/2,780,110,ORG,eo(pr(t,.2,.3)),SB,"c",8)
def _au(c,t,s,q,w): _bg(c,t); P=cam((133.5,-27),19+w,.5,.5); harta(c,P,"au",{"AUS":(.95,.62,.30)},eo(t/.4)); loc(c,P,q,s,t-.4,-26,60,60,"r"); return P
def australia(c,t,d,T): _bg(c,t); P=cam((133.5,-27),19+.8*t/d,.5,.5); harta(c,P,"au",{"AUS":(.95,.62,.30)},eo(t/.4)); text(c,"AUSTRALIA",W/2,H/2+30,170,INK,eo(pr(t,.2,.3)),B,"c",16)
def australia2(c,t,d,T): _au(c,t,"Ballarat",(143.85,-37.56),1.2*t/d); x,y=0,0
def ani33(c,t,d,T): text(c,"33",W/2,640,480,INK,eo(t/.3),B,"c",6); text(c,"DE ANI",W/2,780,110,GREY,eo(pr(t,.2,.3)),SB,"c",10)
