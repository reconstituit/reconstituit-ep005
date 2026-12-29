"""Antonov An-2, construit după desenul în trei vederi al lui Kaboldy (Wikimedia Commons, CC BY-SA 3.0; doar cote citite, desenul nu apare în film).
Cote: 18,18 m anvergura de sus, 14,24 m cea de jos, elice 3,6 m. Vederea laterală: 109,7 px/m. x înainte, z în sus; originea = axul roților principale, pe linia elicei (z=0)."""
import bpy,math,bmesh
import maine as K
from mathutils import Vector as V
D=bpy.data; S=109.7; X=lambda p:(305-p)/S; Z=lambda p:(431-p)/S
JOS_ROTI=Z(697)          # talpa roților, în linie de zbor
PANTA=math.atan2(185,873) # pe sol stă cu coada jos: 12 grade
def it(T,x):
    for (a,p),(b,q) in zip(T,T[1:]):
        if a<=x<=b: return p+(q-p)*(x-a)/(b-a)
    return T[0][1] if x<T[0][0] else T[-1][1]
SUS=[(45,362),(52,355),(180,340),(192,330),(330,278),(600,277),(1010,285),(1100,292),(1283,350),(1300,372)]
JOS=[(45,498),(55,504),(180,521),(250,530),(480,530),(640,522),(800,508),(930,482),(1085,450),(1283,404),(1300,398)]
LAT=[(45,.64),(60,.67),(178,.80),(336,.905),(610,.88),(775,.86),(827,.83),(1018,.58),(1115,.44),(1290,.13),(1300,.08)]
def coaja(n,xs,zt,zb,w,ex,m,cap=True,M=44):
    v=[];f=[]
    for p in xs:
        a,b,h=Z(zt(p)),Z(zb(p)),w(p); c,q=(a+b)/2,(a-b)/2; e=ex(p)
        for k in range(M):
            t=2*math.pi*k/M; C,Q=math.cos(t),math.sin(t); v.append((X(p),h*math.copysign(abs(C)**e,C),c+q*math.copysign(abs(Q)**e,Q)))
    for i in range(len(xs)-1): f+=[(i*M+k,i*M+(k+1)%M,(i+1)*M+(k+1)%M,(i+1)*M+k) for k in range(M)]
    if cap: f+=[tuple(range(M))[::-1],tuple(range((len(xs)-1)*M,len(xs)*M))]
    o=K.add(n,v,f,m,True); o.data.set_sharp_from_angle(angle=math.radians(40)); return o
def aripa(n,y0,y1,le,te,z0,z1,t,m,rot=1.1):
    """panou de aripă cu vârful rotunjit; le/te în px din vederea laterală"""
    U=[.5-.5*math.cos(math.pi*i/14) for i in range(15)]; T=lambda u:5*t*(.2969*math.sqrt(u)-.126*u-.3516*u*u+.2843*u**3-.1036*u**4); C=lambda u:.03*(1-(2*u-1)**2); c0=(te-le)/S; v=[];f=[]; ys=[y0+(y1-rot-y0)*i/10 for i in range(11)]+[y1-rot+rot*math.sin(math.pi/2*i/8) for i in range(1,9)]
    for y in ys:
        k=max(0,(y-(y1-rot))/rot); g=math.sqrt(max(0,1-k**2.6)) if k<1 else .0; g=max(.12,g); c=c0*g; x0=X(le)-(c0-c)*.42; z=z0+(z1-z0)*(y-y0)/(y1-y0); th=.35+.65*g
        v+=[(x0-u*c,y,z+c*(C(u)+T(u)*th)) for u in U]+[(x0-u*c,y,z+c*(C(u)-T(u)*th)) for u in U[::-1]]
    q=30; f=[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(len(ys)-1) for j in range(q)]+[tuple(range(q))[::-1],tuple(range((len(ys)-1)*q,len(ys)*q))]
    for s in(-1,1): o=K.add(n,[(a,s*b,c) for a,b,c in v],[p if s<0 else p[::-1] for p in f],m,True); o.data.set_sharp_from_angle(angle=math.radians(50))
def materiale():
    K.mats()
    def pinza(n,c,ro=.55,rib=0):
        m=K.mat(n,c,ro); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); tc=nt.nodes.new("ShaderNodeTexCoord"); no=nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=1.6; no.inputs["Detail"].default_value=9; no.inputs["Roughness"].default_value=.62; nt.links.new(tc.outputs["Object"],no.inputs["Vector"])
        r=nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*[x*.72 for x in c],1); r.color_ramp.elements[1].color=(*[min(1,x*1.08) for x in c],1); nt.links.new(no.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs["Base Color"])
        if rib:
            w=nt.nodes.new("ShaderNodeTexWave"); w.bands_direction="Y"; w.inputs["Scale"].default_value=.95; nt.links.new(tc.outputs["Object"],w.inputs["Vector"]); bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; bp.inputs["Distance"].default_value=.02; nt.links.new(w.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
        return m
    pinza("vopsea",(.50,.53,.50),.42); m=pinza("corp",(.50,.53,.50),.42); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); src=b.inputs["Base Color"].links[0].from_socket; tc=next(x for x in nt.nodes if x.type=="TEX_COORD"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"],sp.inputs[0])
    def ma(op,a,c):
        q=nt.nodes.new("ShaderNodeMath"); q.operation=op
        for i,z in enumerate((a,c)): (nt.links.new(z,q.inputs[i]) if hasattr(z,"links") else setattr(q.inputs[i],"default_value",z))
        return q.outputs[0]
    def linie(p0,z0,p1,z1): k=(Z(z1)-Z(z0))/(X(p1)-X(p0)); return ma("ADD",ma("MULTIPLY",sp.outputs[0],k),Z(z0)-k*X(p0))
    k=ma("MULTIPLY",ma("LESS_THAN",sp.outputs[2],linie(178,404,1190,398)),ma("GREATER_THAN",sp.outputs[2],linie(178,446,1190,404))); k2=ma("MULTIPLY",ma("LESS_THAN",sp.outputs[2],linie(178,455,1150,412)),ma("GREATER_THAN",sp.outputs[2],linie(178,461,1150,416)))
    mx=nt.nodes.new("ShaderNodeMixRGB"); mx.inputs[2].default_value=(.045,.11,.21,1); nt.links.new(ma("ADD",k,k2),mx.inputs[0]); nt.links.new(src,mx.inputs[1]); nt.links.new(mx.outputs[0],b.inputs["Base Color"])
    pinza("panza",(.52,.55,.51),.6,1); pinza("dunga",(.05,.12,.22),.42); K.mat("capota",(.44,.47,.45),.35,.3); K.mat("negru2",(.012,.012,.013),.7); K.mat("sticla",(.03,.05,.06),.04,.0); K.mat("cauc",(.018,.018,.02),.85); K.mat("otel2",(.30,.31,.32),.35,.85); K.mat("pala",(.028,.028,.03),.4); K.mat("galbenv",(.62,.42,.04),.5); K.mat("rosuv",(.45,.03,.03),.5); K.mat("albastruv",(.02,.06,.32),.5); K.mat("interior",(.10,.11,.10),.7); K.mat("sticlav",(.62,.72,.74),.05)
    g=K.M["sticla"]; b=next(x for x in g.node_tree.nodes if x.type=="BSDF_PRINCIPLED"); b.inputs["Coat Weight"].default_value=1.; b.inputs["Coat Roughness"].default_value=.02
def disc(n,c,ax,r,m,r2=None,seg=40):
    """disc (sau inel) cu axa ax"""
    a=V(ax).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); P=lambda q:[tuple(V(c)+u*q*math.cos(2*math.pi*i/seg)+w*q*math.sin(2*math.pi*i/seg)) for i in range(seg)]
    if r2 is None: return K.add(n,P(r),[tuple(range(seg))],m)
    return K.add(n,P(r)+P(r2),[(i,(i+1)%seg,(i+1)%seg+seg,i+seg) for i in range(seg)],m)
def grup(n,p=None): e=D.objects.new(n,None); bpy.context.scene.collection.objects.link(e); e.parent=p; K.ROOT=e; return e
def avion():
    """întoarce (rădăcina, elicea, discul estompat, părți{nume:empty}, roți)"""
    root=grup("an2"); P={}
    P["fuselaj"]=grup("fuselaj",root); xs=[45,47,50,55,62]+[62+118*i/6 for i in range(1,7)]+[180+100*i/8 for i in range(1,9)]+[280+(1300-280)*i/46 for i in range(1,47)]
    ex=lambda p:1. if p<100 else (1-.5*min(1,(p-100)/170) if p<700 else .5+.42*min(1,(p-700)/560))
    o=coaja("corp",xs,lambda p:it(SUS,p),lambda p:it(JOS,p),lambda p:it(LAT,p),ex,"corp"); o.data.materials.append(K.M["dunga"]); o.data.materials.append(K.M["capota"])
    for q in o.data.polygons:
        px=305-q.center.x*S; z=431-q.center.z*S
        if px<178: q.material_index=2
    # gura capotei, cilindrii motorului stelar, conul
    disc("gura",(X(44.2),0,Z(430)),(1,0,0),.60,"negru2"); disc("buza",(X(43.6),0,Z(430)),(1,0,0),.655,"capota",.52)
    for i in range(9):
        a=2*math.pi*i/9; K.tube("cil",(X(50),.16*math.cos(a),Z(431)+.16*math.sin(a)),(X(50),.50*math.cos(a),Z(431)+.50*math.sin(a)),.085,"otel2",n=12)
        for j in range(5): q=.24+.06*j; K.tube("arip",(X(50),q*math.cos(a),Z(431)+q*math.sin(a)),(X(50),(q+.018)*math.cos(a),Z(431)+(q+.018)*math.sin(a)),.105,"otel2",n=12)
    K.tube("carter",(X(56),0,0),(X(38),0,0),.17,"otel2",.13,24)
    K.box("radiator",X(204),X(132),-.20,.20,Z(552),Z(515),"capota"); K.box("rgr",X(131.5),X(131),-.17,.17,Z(548),Z(522),"negru2"); K.tube("priza",(X(62),0,Z(350)),(X(150),0,Z(345)),.12,"capota",.06,16); disc("pg",(X(61.5),0,Z(350)),(1,0,0),.095,"negru2")
    K.tube("evac",(X(170),-.80,Z(440)),(X(262),-.98,Z(520)),.085,"otel2",.10,16); K.tube("evac",(X(120),-.70,Z(430)),(X(170),-.80,Z(440)),.085,"otel2",n=16)
    for px in(180,374,580,818,1085): # liniile de îmbinare
        a,b,h=Z(it(SUS,px)),Z(it(JOS,px)),it(LAT,px); e=ex(px); c,q=(a+b)/2,(a-b)/2; pt=[(X(px),h*1.002*math.copysign(abs(math.cos(t))**e,math.cos(t)),c+q*1.002*math.copysign(abs(math.sin(t))**e,math.sin(t))) for t in(2*math.pi*k/36 for k in range(37))]
        for u,w in zip(pt,pt[1:]): K.tube("imb",u,w,.006,"negru2",n=5,cap=False)
    # cabina bombată
    C=[(196,365,340),(206,369,318),(232,373,297),(262,376,288),(330,374,281),(380,352,300)]; W=[.60,.80,.96,1.0,1.0,.93]; v=[];f=[]; M=22
    for (p,b,a),w in zip(C,W):
        for k in range(M+1): t=math.pi*k/M; v.append((X(p),w*math.copysign(abs(math.cos(t))**.42,math.cos(t)),Z(b)+(Z(a)-Z(b))*abs(math.sin(t))**.42))
    f=[(i*(M+1)+k,i*(M+1)+k+1,(i+1)*(M+1)+k+1,(i+1)*(M+1)+k) for i in range(5) for k in range(M)]+[tuple(range(M+1))]; o=K.add("cabina",v,f,"sticla",True); o.data.set_sharp_from_angle(angle=math.radians(35))
    for i,(p,b,a) in enumerate(C):
        q=[V(v[i*(M+1)+k]) for k in range(M+1)]; [K.tube("mont",tuple(x*1.0+V((0,x.y*.006,.004))),tuple(y*1.0+V((0,y.y*.006,.004))),.020,"vopsea",n=6) for x,y in zip(q,q[1:])]
    for k in(0,3,6,11,16,19,22): q=[V(v[i*(M+1)+k]) for i in range(6)]; [K.tube("mont",tuple(x+V((0,x.y*.006,.004))),tuple(y+V((0,y.y*.006,.004))),.020,"vopsea",n=6) for x,y in zip(q,q[1:])]
    # hublouri, uși
    for s in(-1,1):
        for px in(405,457,508,560)+((694,) if s>0 else ()): y=it(LAT,px)*1.004; disc("hub",(X(px),s*(y+.004),Z(387 if px<600 else 384)),(0,s,0),.150,"sticla"); disc("ram",(X(px),s*(y+.007),Z(387 if px<600 else 384)),(0,s,0),.180,"capota",.148)
    y=.872
    for a,b,c,d in((605,772,320,503),(655,745,337,494)):
        r=22; q=[]
        for cx,cz,t0 in((b-r,c+r,0),(a+r,c+r,90),(a+r,d-r,180),(b-r,d-r,270)): q+=[(X(cx+r*math.cos(math.radians(t0+15*i))),y+.006,Z(cz-r*math.sin(math.radians(t0+15*i)))) for i in range(7)]
        for u,w in zip(q,q[1:]+q[:1]): K.tube("usa",u,w,.009,"negru2",n=5,cap=False)
    # aripi, montanți, cabluri
    P["sus"]=grup("aripi_sus",root); aripa("sus",.0,9.09,334,604,1.33,1.66,.14,"panza",1.15); K.box("dunga_flaps",0,0,0,0,0,0,"negru2") if 0 else None
    P["jos"]=grup("aripi_jos",root); aripa("jos",.80,7.12,343,592,-.72,-.40,.14,"panza",1.0)
    P["montanti"]=grup("montanti",root)
    for s in(-1,1):
        a,b=V((X(432),s*5.59,1.45)),V((X(432),s*5.26,-.44))
        for dx in(0,): 
            v=[];pr=[(.0,.50),(.06,.30),(.16,.155),(.5,.12),(.84,.155),(.94,.30),(1,.50)]
            for u,h in pr: c=a.lerp(b,u); v+=[(c.x+h*math.cos(t),c.y+.042*math.sin(t),c.z) for t in(2*math.pi*k/14 for k in range(14))]
            K.add("mont",v,[(i*14+k,i*14+(k+1)%14,(i+1)*14+(k+1)%14,(i+1)*14+k) for i in range(6) for k in range(14)],"vopsea",True)
        for dx in(.45,-.35):
            K.tube("cab",(X(432)+dx,s*5.55,1.36),(X(432)+dx,s*1.0,-.70),.009,"otel2",n=6); K.tube("cab",(X(432)+dx,s*5.28,-.38),(X(432)+dx,s*.95,1.24),.009,"otel2",n=6)
        K.tube("caren",(X(350),s*.86,-.66),(X(590),s*.86,-.62),.20,"vopsea",.12,16)
        for px,pz in((.25,.0),): K.tube("far",(X(338),s*6.2,-.43),(X(343),s*6.2,-.43),.09,"sticlav",n=20)
        for yy in(2.4,4.1,5.0,6.4): K.box("susp",X(560),X(520),s*yy-.02,s*yy+.02,1.10+.033*yy,1.30+.036*yy,"vopsea") if 0 else None
    # ampenajul
    P["coada"]=grup("coada",root); F=[(1012,286),(1042,264),(1062,220),(1085,165),(1108,120),(1132,84),(1156,58),(1180,44),(1206,40),(1232,45),(1262,62),(1300,104),(1326,148),(1346,198),(1360,245),(1368,300),(1366,340),(1350,370),(1318,392),(1284,405),(1262,340),(1150,300)]
    n=len(F); g=lambda p:.085*math.sin(math.pi*min(1,max(0,(p-1010)/360)))**.6+.004; cx=sum(X(p) for p,_ in F)/n; cz=sum(Z(q) for _,q in F)/n; v=[];rs=[1,.93,.6,.0]
    for s in(1,-1):
        for r_ in rs[:-1]: v+=[(cx+(X(p)-cx)*r_,s*(.0 if r_==1 else g(p)*(.55 if r_>.9 else 1)),cz+(Z(q)-cz)*r_) for p,q in F]
        v.append((cx,s*.09,cz))
    B=3*n+1; f=[]
    for s,o in((1,0),(-1,B)):
        for i in range(2): f+=[(o+i*n+k,o+i*n+(k+1)%n,o+(i+1)*n+(k+1)%n,o+(i+1)*n+k) for k in range(n)]
        f+=[(o+2*n+k,o+2*n+(k+1)%n,o+3*n) for k in range(n)]
    K.add("deriva",v,f,"panza",True)
    for s in(-1,1):   # drapelul mic, pe derivă
        for i,c in enumerate(("albastruv","galbenv","rosuv")): x0=1168+i*24; K.add("drapel",[(X(x0),s*.102,Z(118)),(X(x0+24),s*.102,Z(118)),(X(x0+24),s*.102,Z(94)),(X(x0),s*.102,Z(94))],[(0,1,2,3)],c)
        K.tube("dir",(X(1283),s*.006,Z(400)),(X(1245),s*.006,Z(60)),.006,"negru2",n=4); K.tube("contra",(X(1228),s*.30,Z(375)),(X(1190),s*1.75,Z(262)),.045,"vopsea",.045,10)
        o=0
    aripa("stabilizator",.05,3.62,1112,1312,Z(253),Z(253),.10,"panza",.95)
    K.tube("rs",(X(1150),0,Z(445)),(X(1172),0,Z(480)),.035,"otel2",n=10); K.tube("rs2",(X(1140),0,Z(440)),(X(1200),0,Z(436)),.04,"otel2",n=10)
    K.tube("ant",(X(338),0,1.55),(X(341),0,Z(182)),.025,"otel2",.012,8); K.tube("fir",(X(341),0,Z(184)),(X(1130),0,Z(80)),.004,"otel2",n=4)
    # tren
    P["tren"]=grup("tren",root); R=[]
    for s in(-1,1):
        c=(0,s*1.77,Z(653)); K.tube("am",(X(335),s*1.30,Z(520)),(X(312),s*1.52,Z(615)),.065,"vopsea",.055,14); K.tube("am2",(X(312),s*1.52,Z(612)),(0,s*1.62,Z(650)),.042,"otel2",n=12); K.tube("v1",(X(292),s*.18,Z(529)),(X(306),s*1.60,Z(640)),.040,"vopsea",n=10); K.tube("v2",(X(382),s*.18,Z(530)),(X(306),s*1.60,Z(640)),.040,"vopsea",n=10); K.tube("ax",(0,s*1.55,Z(650)),c,.04,"otel2",n=10)
        w=grup("roata",P["tren"]); w.location=c; w.rotation_euler=(math.radians(-6*s),0,0); R.append(w); N=36; pr=[(-.10,.19),(-.13,.28),(-.12,.36),(-.07,.398),(.07,.398),(.12,.36),(.13,.28),(.10,.19)]
        K.add("cauc",[(r*math.cos(2*math.pi*i/N),y_,r*math.sin(2*math.pi*i/N)) for y_,r in pr for i in range(N)],[(a*N+i,a*N+(i+1)%N,(a+1)*N+(i+1)%N,(a+1)*N+i) for a in range(7) for i in range(N)],"cauc",True); K.tube("janta",(0,-.085,0),(0,.085,0),.195,"galbenv",n=28); K.tube("but",(0,-.12,0),(0,.12,0),.06,"otel2",n=16)
        for i in range(5): a=2*math.pi*i/5; K.tube("gaura",(.125*math.cos(a),-.088,.125*math.sin(a)),(.125*math.cos(a),.088,.125*math.sin(a)),.03,"negru2",n=10)
        K.ROOT=P["tren"]
    w=grup("roata_c",P["tren"]); w.location=(X(1178),0,Z(482)); R.append(w); K.tube("rc",(0,-.06,0),(0,.06,0),.255,"cauc",n=28); K.tube("rcj",(0,-.065,0),(0,.065,0),.12,"otel2",n=20)
    # elicea: patru pale curbate
    H=grup("elice",root); H.location=(X(30),0,0); P["elice"]=H
    K.lathe("con",0,0,[(.0,.38),(.10,.36),(.20,.27),(.27,.12),(.29,.0),(.28,-.08)],"rosuv",32); K.ROOT.children[-1].rotation_euler=(0,math.pi/2,0)
    for b in range(4):
        v=[];N=16
        for i in range(N+1):
            u=i/N; r=.22+1.58*u; w=(.11+.13*math.sin(math.pi*min(1,u*1.02)**.8))*(1-.0*u) if u<.97 else .06; cu=.30*(u**1.6)-.05*math.sin(math.pi*u); tw=math.radians(58-38*u); 
            for q,h in((-1,0),(-.3,.028),(1,0),(-.3,-.018)): y_=cu+q*w*math.cos(tw); v.append((q*w*math.sin(tw)*.9+h*(1-.6*u),y_,r))
        f=[(i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k) for i in range(N) for k in range(4)]+[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]; o=K.add("pala",v,f,"pala",True); o.rotation_euler=(b*math.pi/2,0,0)
        o=K.add("varf",[(x*1.02,y_,z) for x,y_,z in v[-12:]],[(i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k) for i in range(2) for k in range(4)],"galbenv"); o.rotation_euler=(b*math.pi/2,0,0); o.scale=(1.05,1.0,1.002)
    K.ROOT=root; m=D.materials.new("disc"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ou=nt.nodes.new("ShaderNodeOutputMaterial"); mx=nt.nodes.new("ShaderNodeMixShader"); tr=nt.nodes.new("ShaderNodeBsdfTransparent"); df=nt.nodes.new("ShaderNodeBsdfDiffuse"); df.inputs[0].default_value=(.03,.03,.035,1); mx.inputs[0].default_value=.13; nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(df.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],ou.inputs[0]); K.M["disc"]=m
    dk=disc("disc",(X(29),0,0),(1,0,0),1.80,"disc",.25,64); dk.visible_shadow=False; dk.hide_render=True; K.ROOT=None
    # frânele de lipire: liniile aripilor (flaps, bord de atac) ca benzi fine
    return root,H,dk,P,R
if __name__=="__main__":
    import sys,os; out=sys.argv[-1]; bpy.ops.wm.read_factory_settings(use_empty=True); materiale(); root,H,dk,P,R=avion(); sc=bpy.context.scene; w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.62,.70,.80,1); w.node_tree.nodes["Background"].inputs[1].default_value=.9
    l=D.lights.new("s","SUN"); l.energy=3.4; l.angle=.02; o=D.objects.new("s",l); o.rotation_euler=(.7,.35,.5); sc.collection.objects.link(o); c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; r=sc.render; r.engine="CYCLES"; sc.cycles.samples=14; sc.cycles.use_denoising=True; r.resolution_x,r.resolution_y=900,500; r.image_settings.file_format="JPEG"
    for n,p,t,lens,ort in(("fata",(11,8.5,1.2),(-2.2,0,.1),35,0),("lat",(X(690),30,Z(368)),(X(690),0,Z(368)),35,13.6),("front",(30,0,0),(0,0,0),35,19.4),("spate",(-13,7,3.2),(-3,0,.4),32,0)):
        co.location=p; co.rotation_euler=(V(t)-V(p)).to_track_quat("-Z","Y").to_euler(); c.lens=lens; c.type="ORTHO" if ort else "PERSP"; c.ortho_scale=ort or 6; r.filepath=f"{out}/{n}.jpg"; bpy.ops.render.render(write_still=True)
