"""Scenele de zbor ale ep. 005 (modelul: an2.py, după plan). PLAN=m_an2_porn | m_an2_decolare | m_an2_jos | m_an2_razant | m_an2_cabluri | m_an2_porumb | m_an2_sus | m_an2_constr ; sufix _v = vertical"""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
# unghiuri noi: nume -> (scena de bază, decalaj în secunde, cameră(t,x,y,z), ruliu, ridicare)
UNGHI={
"m_an2_fata":("m_an2_constr",4.2,lambda t,x,y,z:((15-1.1*t,.9,1.3),(0,0,2.7),30),0,0),
"m_an2_aripi":("m_an2_constr",4.2,lambda t,x,y,z:((5-1.2*t,-11.5,8.2),(-.5,0,3.0),27),0,0),
"m_an2_motor":("m_an2_constr",4.2,lambda t,x,y,z:((8.4-.4*t,-4.6+.3*t,3.1),(2.0,0,2.7),34),0,0),
"m_an2_coada":("m_an2_decolare",.8,lambda t,x,y,z:((x-16,-3.8,2.2),(x+6,0,2.4),28),0,0),
"m_an2_roti":("m_an2_decolare",2.0,lambda t,x,y,z:((x+3.6,-5.0,.7),(x-.2,-.8,.8),30),0,0),
"m_an2_desprinde":("m_an2_decolare",3.2,lambda t,x,y,z:((x+3.5-.5*t,-8.6,.55),(x-.3,0,z+.55),27),0,0),
"m_an2_umbra":("m_an2_jos",.5,lambda t,x,y,z:((x-20,-10,z+15),(x+6,-3,0),28),0,0),
"m_an2_lateral":("m_an2_jos",.6,lambda t,x,y,z:((x-10+1.2*t,-18,z+2.2),(x-1.5,0,z+.1),30),0,0),
"m_an2_cerc":("m_an2_jos",1.5,lambda t,x,y,z:((x+13,-15,z-6),(x,0,z+.3),30),24,11),
"m_an2_sub_fir":("m_an2_cabluri",2.4,lambda t,x,y,z:((190,-9,2.4),(x,0,z+2.8),24),0,1.2),
"m_an2_ating":("m_an2_porumb",0,lambda t,x,y,z:((x+5,-10.8,1.2),(x-.6,0,1.7),27),0,0),
"m_an2_porumb2":("m_an2_porumb",2.9,lambda t,x,y,z:((43,5.5,3.3),(x,y,2.0),28),0,0),
"m_an2_final":("m_an2_jos",0,lambda t,x,y,z:((x-20,3.2,z-.7),(x+10,0,z+1.4),27),0,0),
"m_an2_titlu":("m_an2_razant",.4,lambda t,x,y,z:((66,-29,3.0),(x+4,0,z-1.2),22),0,9.5),
"m_an2_peste":("m_an2_jos",.3,lambda t,x,y,z:((x+9-2.2*t,-31,3.6),(x+1,0,z-3.6),27),0,7.5),
"m_an2_merge":("m_an2_porn",30,lambda t,x,y,z:((8.4-.3*t,5.2,1.0),(.5,.5,2.7),29),0,0),
"m_an2_asambl":("m_an2_constr",0,lambda t,x,y,z:((14.6-.5*t,-12.6+.5*t,4.0),(-2.2,0,2.5),32),0,0),
"m_an2_stropit":("m_an2_jos",.4,lambda t,x,y,z:((x+14.5-1.5*t,-15,6.6),(x-4,0,z-1.6),25),0,5.2)}
NUME=os.environ.get("PLAN","m_an2_jos"); VERT=NUME.endswith("_v"); PL=NUME[:-2] if VERT else NUME; BZ,OFF,NC,RUL,SUS=UNGHI.get(PL,(PL,0,None,0,0)); PL=BZ; os.environ["PLAN"]="m_racheta"
import maine as K, racheta3d as Q, an2 as A
from mathutils import Vector as V, noise
D=bpy.data; R=random.Random(1980); ss=Q.ss; mix=Q.mix; nod=Q.nod; W0=44.   # ~160 km/h
SOL=A.JOS_ROTI
def leg(o): bpy.context.scene.collection.objects.link(o); return o
def cer(elev,az,tarie,sun,cs,unghi=.01,nori=(.50,.74),cn=(6.2,5.7,5.2)):
    sc=bpy.context.scene; w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; sk=t.nodes.new("ShaderNodeTexSky"); sk.sky_type="MULTIPLE_SCATTERING" if "MULTIPLE_SCATTERING" in sk.bl_rna.properties["sky_type"].enum_items else "NISHITA"; sk.sun_elevation=math.radians(elev); sk.sun_rotation=math.radians(az); sk.sun_disc=False; b=next(n for n in t.nodes if n.type=="BACKGROUND"); b.inputs[1].default_value=tarie
    tc=nod(t,"ShaderNodeTexCoord"); mp=nod(t,"ShaderNodeMapping"); mp.name="NM"; mp.inputs["Scale"].default_value=(1,1,3.6); n=nod(t,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=2.1; n.inputs["Detail"].default_value=12; n.inputs["Roughness"].default_value=.58; t.links.new(tc.outputs["Generated"],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs["Vector"]); r=nod(t,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value,r.inputs[2].default_value=nori; r.inputs[4].default_value=.9; t.links.new(n.outputs[0],r.inputs[0]); mx=nod(t,"ShaderNodeMixRGB"); mx.inputs[2].default_value=(*cn,1); t.links.new(r.outputs[0],mx.inputs[0]); t.links.new(sk.outputs[0],mx.inputs[1]); t.links.new(mx.outputs[0],b.inputs[0])
    l=D.lights.new("soare","SUN"); l.energy=sun; l.color=cs; l.angle=unghi; o=leg(D.objects.new("soare",l)); e,a=math.radians(elev),math.radians(az); o.rotation_euler=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))).to_track_quat("Z","Y").to_euler()
def mat_sol(n,c1,c2,randuri=0,dir="Y"):
    m=K.mat(n,c1,.95); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); g=nod(nt,"ShaderNodeNewGeometry"); a=nod(nt,"ShaderNodeTexNoise"); a.inputs["Scale"].default_value=.35; a.inputs["Detail"].default_value=11; a.inputs["Roughness"].default_value=.66; nt.links.new(g.outputs["Position"],a.inputs["Vector"]); r=nod(nt,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); nt.links.new(a.outputs[0],r.inputs[0]); src=r.outputs[0]
    if randuri:
        w=nod(nt,"ShaderNodeTexWave",bands_direction=dir); w.inputs["Scale"].default_value=randuri; w.inputs["Distortion"].default_value=.6; nt.links.new(g.outputs["Position"],w.inputs["Vector"]); mx=nod(nt,"ShaderNodeMixRGB",blend_type="MULTIPLY"); mx.inputs[0].default_value=.32; nt.links.new(src,mx.inputs[1]); nt.links.new(w.outputs[0],mx.inputs[2]); src=mx.outputs[0]
    nt.links.new(src,b.inputs["Base Color"]); return m
def frunze(n,c,tr=.35):
    m=K.mat(n,c,.88); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); oi=nod(nt,"ShaderNodeObjectInfo"); g=nod(nt,"ShaderNodeNewGeometry"); h=nod(nt,"ShaderNodeHueSaturation"); h.inputs["Color"].default_value=(*c,1); r=nod(nt,"ShaderNodeMapRange"); r.inputs[3].default_value=.65; r.inputs[4].default_value=1.35; nt.links.new(g.outputs["Random Per Island"],r.inputs[0]); nt.links.new(r.outputs[0],h.inputs["Value"]); nt.links.new(h.outputs[0],b.inputs["Base Color"]); b.inputs["Specular IOR Level"].default_value=.22; b.inputs["Transmission Weight"].default_value=0.; return m
def petic(sd,fel,L=3.):
    """o parcelă de 3x3 m: porumb, grâu, iarbă"""
    r=random.Random(sd); v=[];f=[]
    def fir(x,y,h,w,b,lean,cu,seg=3):
        c,s=math.cos(b),math.sin(b); q=(-s*w,c*w); k=len(v)
        for i in range(seg+1): u=i/seg; g=lean*h*u**cu; t=1-u*.85; zz=h*(u-.38*lean*u*u); v.extend([(x+c*g-q[0]*t,y+s*g-q[1]*t,zz),(x+c*g+q[0]*t,y+s*g+q[1]*t,zz)])
        f.extend([(k+2*i,k+2*i+1,k+2*i+3,k+2*i+2) for i in range(seg)])
    if fel=="porumb":
        for i in range(4):
            for j in range(12):
                x,y=(i+.5)*L/4-L/2+r.uniform(-.06,.06),(j+.5)*L/12-L/2+r.uniform(-.05,.05); H=r.uniform(1.75,2.25); b=r.uniform(0,6.28); fir(x,y,H,.017,b,.03,1,2); fir(x,y,H,.017,b+1.57,.03,1,2)
                for l in range(9):
                    z=H*(.16+.085*l); a=b+(l%2)*math.pi+r.uniform(-.4,.4); c,s=math.cos(a),math.sin(a); q=.045; le=r.uniform(.55,.8)*(1-.04*l); k=len(v)
                    for u in(0,.3,.65,1): g=le*u; zz=z+le*(.62*u-.95*u*u); t=q*(1-u)**.6 if u else q*.5; v.extend([(x+c*g+s*t,y+s*g-c*t,zz),(x+c*g-s*t,y+s*g+c*t,zz)])
                    f.extend([(k+2*i_,k+2*i_+1,k+2*i_+3,k+2*i_+2) for i_ in range(3)])
                for a in range(5): b2=a*1.26; fir(x+.0,y,H+.0,.004,b2,.0,1,1); k=len(v); v.extend([(x,y,H),(x+.01,y,H),(x+.13*math.cos(b2),y+.13*math.sin(b2),H+.26)]); f.append((k,k+1,k+2))
    else:
        n,h0,h1,w=(620,.62,.86,.006) if fel=="grau" else(520,.10,.34,.006)
        for _ in range(n): fir(r.uniform(-L/2,L/2),r.uniform(-L/2,L/2),r.uniform(h0,h1),w,r.uniform(0,6.28),r.uniform(.08,.35) if fel=="grau" else r.uniform(.2,.9),2,2 if fel!="grau" else 3)
        if fel=="grau":
            for _ in range(420): x,y=r.uniform(-L/2,L/2),r.uniform(-L/2,L/2); h=r.uniform(.66,.85); b=r.uniform(0,6.28); k=len(v); c,s=math.cos(b)*.012,math.sin(b)*.012; v.extend([(x-c,y-s,h),(x+c,y+s,h),(x+c+.05,y+s,h+.09),(x-c+.05,y-s,h+.09)]); f.append((k,k+1,k+2,k+3))
    me=D.meshes.new(fel); me.from_pydata(v,[],f); me.materials.append(K.M[fel]); return me
def copac(sd,h=9.,plop=False):
    r=random.Random(sd); e=Q.sub(Q.gol("copac")); K.tube("tr",(0,0,-.3),(0,0,h*.45),.18,"trunchi",.10,8); K.ROOT=None; ob=[e]
    for i in range(16 if plop else 11):
        u=i/15 if plop else r.random(); me=Q.tufa(sd*31+i,h*(.13 if plop else .21),"frunza2" if i%2 else "frunza"); o=leg(D.objects.new("t",me)); o.parent=e; rr=h*(.05 if plop else .22); a=r.uniform(0,6.28); o.location=(rr*math.cos(a)*r.random(),rr*math.sin(a)*r.random(),h*(.16+.80*u) if plop else h*(.38+.42*u))
    return Q.uneste(e,"copac")
def pune(me,x,y,z=0,r=0,s=1.): o=leg(D.objects.new("i",me)); o.location=(x,y,z); o.rotation_euler=(0,0,r); o.scale=(s,s,s); return o
PET={}
def camp(x0,x1,y0,y1,fel,rar=1.,gol=None,rot=0):
    """umple dreptunghiul cu parcele"""
    if fel not in PET: PET[fel]=[petic(i*7+len(fel),fel) for i in range(5)]
    L=[]; nx,ny=int((x1-x0)/3),int((y1-y0)/3)
    for i in range(nx):
        for j in range(ny):
            x,y=x0+3*i+1.5,y0+3*j+1.5
            if gol and gol(x,y): continue
            if rar<1 and R.random()>rar: continue
            L.append(pune(PET[fel][(i*3+j*5+i*j)%5],x,y,0,rot+math.pi*((i+j)%2),R.uniform(.92,1.08)))
    return L
def stalp(x,y,h=8.5,rz=0):
    e=Q.sub(Q.gol("stalp")); K.tube("s",(0,0,-.5),(0,0,h),.16,"betonst",.09,10); K.tube("b",(0,-1.1,h-.5),(0,1.1,h-.5),.05,"betonst",n=8); [K.tube("iz",(0,yy,h-.5),(0,yy,h-.25),.045,"izolator",n=10) for yy in(-1.,0,1.)]; K.ROOT=None; e.location=(x,y,0); e.rotation_euler=(0,0,rz); return e
def pilon(x,y,h=24.):
    e=Q.sub(Q.gol("pilon")); b=2.6; t=.55
    P=lambda sx,sy,u:(sx*(b+(t-b)*u),sy*(b+(t-b)*u),h*u)
    for sx in(-1,1):
        for sy in(-1,1): K.tube("p",P(sx,sy,0),P(sx,sy,1),.085,"zincat",.06,6)
    N=9
    for i in range(N):
        u,w=i/N,(i+1)/N
        for (a,c) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): K.tube("d",P(*a,u),P(*c,w),.035,"zincat",n=5); K.tube("d",P(*c,u),P(*a,w),.035,"zincat",n=5)
    for z,l in((h*.70,5.4),(h*.84,4.2),(h*.97,3.2)):
        for s in(-1,1): K.tube("br",(0,s*.6,z+.5),(0,s*l,z),.05,"zincat",n=6); K.tube("br",(0,s*.6,z-.45),(0,s*l,z),.05,"zincat",n=6); K.tube("iz",(0,s*l,z),(0,s*l,z-1.6),.09,"izolator",n=10)
    K.ROOT=None; e.location=(x,y,0); return e
def fir(a,b,sag,r=.022,n=22):
    a,b=V(a),V(b); q=[a.lerp(b,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]; [K.tube("fir",tuple(p),tuple(w),r,"cablun",n=5,cap=False) for p,w in zip(q,q[1:])]
def norisor(nume,col,dens,dim):
    m=D.materials.new(nume); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); pv=nod(nt,"ShaderNodeVolumePrincipled"); pv.inputs["Color"].default_value=(*col,1); pv.inputs["Anisotropy"].default_value=.3; nt.links.new(pv.outputs[0],o.inputs["Volume"]); tc=nod(nt,"ShaderNodeTexCoord"); n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name="N"; n.inputs["Scale"].default_value=2.6; n.inputs["Detail"].default_value=7; nt.links.new(tc.outputs["Object"],n.inputs["Vector"]); ln=nod(nt,"ShaderNodeVectorMath",operation="LENGTH"); nt.links.new(tc.outputs["Object"],ln.inputs[0])
    a=nod(nt,"ShaderNodeMath",operation="MULTIPLY_ADD"); a.inputs[1].default_value=-1.7; a.inputs[2].default_value=1.55; nt.links.new(n.outputs[0],a.inputs[0]); s=nod(nt,"ShaderNodeMath",operation="SUBTRACT"); nt.links.new(a.outputs[0],s.inputs[0]); nt.links.new(ln.outputs["Value"],s.inputs[1]); mx=nod(nt,"ShaderNodeMath",operation="MAXIMUM"); mx.inputs[1].default_value=0; nt.links.new(s.outputs[0],mx.inputs[0]); k=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); k.name="K"; k.inputs[1].default_value=dens; nt.links.new(mx.outputs[0],k.inputs[0]); nt.links.new(k.outputs[0],pv.inputs["Density"])
    bpy.ops.mesh.primitive_cube_add(size=2); b=bpy.context.object; b.scale=dim; b.data.materials.append(m); return b,m
def ceata_strop(nume,dim):
    """dâra de stropit: con de ceață care se lărgește și se stinge în spate și jos (în spațiul obiectului: x=1 la aripă)"""
    m=D.materials.new(nume); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; M=lambda op,a,b=None,c=None: (lambda n:[L(v,n.inputs[i]) if hasattr(v,"links") or not isinstance(v,(int,float)) else setattr(n.inputs[i],"default_value",v) for i,v in enumerate((a,b,c)) if v is not None] and n.outputs[0])(nod(nt,"ShaderNodeMath",operation=op))
    o=nod(nt,"ShaderNodeOutputMaterial"); pv=nod(nt,"ShaderNodeVolumePrincipled"); pv.inputs["Color"].default_value=(.97,.98,1,1); pv.inputs["Emission Color"].default_value=(.92,.96,1,1); L(pv.outputs[0],o.inputs["Volume"]); tc=nod(nt,"ShaderNodeTexCoord"); sp=nod(nt,"ShaderNodeSeparateXYZ"); L(tc.outputs["Object"],sp.inputs[0]); n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name="N"; n.inputs["Scale"].default_value=3.; n.inputs["Detail"].default_value=6; L(tc.outputs["Object"],n.inputs["Vector"])
    x,y,z=sp.outputs; u=M("MULTIPLY",M("SUBTRACT",1.,x),.5); raza=M("MULTIPLY_ADD",u,.80,.10); zc=M("MULTIPLY_ADD",u,-.62,.72); d=M("SQRT",M("ADD",M("POWER",M("ABSOLUTE",y),2.),M("POWER",M("ABSOLUTE",M("SUBTRACT",z,zc)),2.))); f=M("MAXIMUM",M("SUBTRACT",1.,M("DIVIDE",d,raza)),0.); f=M("MULTIPLY",f,M("MAXIMUM",M("SUBTRACT",1.,u),0.)); f=M("MULTIPLY",f,M("MAXIMUM",M("MULTIPLY_ADD",n.outputs[0],2.4,-.55),0.)); k=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); k.name="K"; L(f,k.inputs[0]); L(k.outputs[0],pv.inputs["Density"]); L(M("MULTIPLY",k.outputs[0],.75),pv.inputs["Emission Strength"])
    bpy.ops.mesh.primitive_cube_add(size=2); b=bpy.context.object; b.scale=dim; b.data.materials.append(m); return b,m
def lume(corid,porumb=True):
    """câmpurile din Banat/Panonia: benzi mari, copaci pe margini; corid = funcție (x,y)->fel aproape de cameră"""
    mat_sol("s_grau",(.34,.24,.09),(.50,.37,.15),.5); mat_sol("s_miriste",(.36,.28,.14),(.48,.38,.20),.35); mat_sol("s_porumb",(.035,.065,.018),(.07,.115,.03),.42); mat_sol("s_iarba",(.040,.066,.018),(.085,.112,.034)); mat_sol("s_arat",(.10,.062,.036),(.17,.11,.065),.6); mat_sol("s_lucerna",(.05,.11,.03),(.09,.17,.05),.3); mat_sol("s_drum",(.22,.16,.10),(.33,.25,.17))
    F=["s_grau","s_porumb","s_miriste","s_lucerna","s_porumb","s_arat","s_grau","s_iarba"]
    for i in range(-12,26):
        for j in range(-14,15):
            x,y=i*130.,j*90.; k=corid(x+65,y+45) if corid else None; m=k or F[(i*5+j*3+i*j*2)%8]; K.add("lot",[(x,y,0),(x+130,y,0),(x+130,y+90,0),(x,y+90,0)],[(0,1,2,3)],m)
    K.add("zare",[(-9000,-9000,-.4),(9000,-9000,-.4),(9000,9000,-.4),(-9000,9000,-.4)],[(0,1,2,3)],"s_lucerna")
def liniar(T,x0,x1,y,pas=9,j=3.,s=(.8,1.3)):
    x=x0
    while x<x1: pune(R.choice(T),x,y+R.uniform(-j,j),0,R.uniform(0,6.28),R.uniform(*s)); x+=pas*R.uniform(.5,1.6)
def materiale():
    A.materiale(); Q.K.M.update(K.M); m0=dict(K.M); Q.materiale(); K.M.update({k:v for k,v in m0.items() if k in("vopsea","panza","dunga","capota","negru2","sticla","cauc","otel2","pala","galbenv","rosuv","albastruv","interior","sticlav","corp")})
    frunze("porumb",(.075,.145,.028)); frunze("grau",(.50,.36,.13)); frunze("iarba2",(.09,.14,.035)); K.M["iarba"]=K.M["iarba2"]; K.mat("betonst",(.42,.40,.36),.85); K.mat("izolator",(.10,.16,.14),.15); K.mat("zincat",(.34,.36,.37),.45,.6); K.mat("cablun",(.03,.03,.032),.5)
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else(fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x"))
    if VERT: W,H=min(W,H),max(W,H)
    out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; materiale(); root,EL,DK,P,RO=A.avion(); K.ROOT=None; H0=-SOL
    solz=H0  # z-ul rădăcinii când roțile ating solul în linie de zbor
    X={}
    if PL!="m_an2_constr": T=[copac(i,R.uniform(8,11)) for i in range(4)]; TP=[copac(20+i,R.uniform(13,17),True) for i in range(2)]
    if PL in("m_an2_porn","m_an2_decolare"):
        lume(lambda x,y:"s_iarba" if abs(y-45)<200 and -400<x<900 else None); cer(7,64,.13,3.6,(1,.66,.38),cn=(6.8,4.9,3.6)); pista=lambda x,y:abs(y)<(5 if PL=="m_an2_decolare" else 0)
        camp(-30,150 if PL=="m_an2_porn" else 420,-24,24,"iarba",gol=lambda x,y:False,rar=1.); camp(-60,420,30,54,"porumb"); camp(-60,420,-66,-39,"grau") if PL=="m_an2_decolare" else None; liniar(T,-160,700,95); liniar(T+TP,-160,700,-120); liniar(T,-100,900,190,12)
        X["fum"]=[norisor(f"fum{i}",(.62,.62,.66),1.4,(.5,.5,.5)) for i in range(5)] if PL=="m_an2_porn" else [norisor("praf",(.55,.42,.28),.35,(7,3.2,1.6))]
    elif PL in("m_an2_jos","m_an2_razant"):
        por=lambda x,y:-170<x<620 and ((-60<y<0) if PL=="m_an2_jos" else (-60<y<60)); lume(lambda x,y:("s_porumb" if (x//130)%2 else "s_grau") if abs(y)<90 and -400<x<900 else None); cer(15,96 if PL=="m_an2_jos" else 78,.14,4.4,(1,.78,.55))
        if PL=="m_an2_jos":
            for i in range(-1,4): camp(i*130,i*130+129,-36,36,"porumb" if i%2 else "grau",gol=lambda x,y:abs(y+24)<3)
            liniar(T,-160,800,60,8); liniar(T+TP,-160,900,130,10); FIR=not NUME.startswith(("m_an2_peste","m_an2_stropit","m_an2_cerc")); [stalp(-80+i*48,-24,rz=0) for i in range(14) if FIR]
            for i in range(13 if FIR else 0):
                for yy in(-1,0,1): fir((-80+i*48,-24+yy,8.25),(-32+i*48,-24+yy,8.25),.7,.012,10)
        if NUME.startswith("m_an2_stropit"): X["strop"]=[ceata_strop(f"st{i}",(11,2.6,2.2)) for i in range(2)]
        if PL=="m_an2_razant": camp(-6,150,-21,21,"porumb",gol=lambda x,y:x<1 and abs(y)<4); liniar(T,120,130,0,3); [pune(R.choice(T),190+R.uniform(-9,9),y,0,R.uniform(0,6),R.uniform(.8,1.2)) for y in range(-160,160,8)]; [pune(R.choice(T),R.uniform(-40,180),s*R.uniform(40,60),0,R.uniform(0,6),R.uniform(.8,1.3)) for s in(-1,1) for _ in range(22)]
    elif PL=="m_an2_cabluri":
        lume(lambda x,y:"s_porumb" if abs(y)<90 and -400<x<900 else None); cer(38,-60,.15,4.2,(1,.90,.76),nori=(.44,.70)); camp(-20,330,-30,30,"porumb"); liniar(T,-100,800,-75,8); liniar(T+TP,-100,800,82,9)
        ys=(-150,-66,17,100)
        for q in ys: pilon(165,q).rotation_euler=(0,0,math.pi/2)
        for z,l,h in((24*.70-1.6,5.4,2.2),(24*.84-1.6,4.2,2.1),(24*.97-1.6,3.2,2.)):
            for d in(-1,1): [fir((165+d*l,p,z),(165+d*l,q,z),h) for p,q in zip(ys,ys[1:])]
    elif PL=="m_an2_porumb":
        lume(lambda x,y:"s_iarba" if abs(y)<90 and x<3 and x>-500 else ("s_porumb" if abs(y)<180 and x<700 and x>-300 else None)); cer(40,-48,.125,3.6,(1,.91,.78),.03,nori=(.40,.66),cn=(4.8,4.9,5.2)); camp(-75,3,-18,18,"iarba"); camp(3,75,-24,-9,"iarba"); X["lan"]=camp(3,78,-9,30,"porumb"); camp(-75,48,24,45,"porumb"); camp(-75,48,-48,-27,"porumb"); liniar(T,-200,500,70,8); liniar(T,-200,500,-90,9); [pune(R.choice(T),170+R.uniform(-6,6),y,0,R.uniform(0,6),R.uniform(.9,1.3)) for y in range(-90,90,7)]
        X["ap"]=[norisor(f"ap{i}",(.80,.84,.86),.5,(4,1.2,1.2)) for i in range(2)]
    elif PL=="m_an2_sus":
        lume(None); cer(24,70,.14,4.6,(1,.82,.62)); mat_sol("s_gran",(.16,.10,.06),(.24,.16,.10),.9,"X"); K.add("fasie",[(96,-400,.02),(112,-400,.02),(112,400,.02),(96,400,.02)],[(0,1,2,3)],"s_gran"); K.add("drumg",[(116,-400,.02),(120,-400,.02),(120,400,.02),(116,400,.02)],[(0,1,2,3)],"s_drum")
        for px in(94,114):
            for y in range(-120,121,4): K.tube("st",(px,y,0),(px,y,2.3),.06,"betonst",n=6)
            for z in(.5,1.1,1.7,2.2): K.tube("s",(px,-120,z),(px,120,z),.012,"cablun",n=4)
        for i in range(-1,4): camp(i*130+(0 if i!=0 else 0),i*130+(94 if i==0 else 129),-60,60,["porumb","grau"][i%2]) if i!=9 else None
        [pune(R.choice(T),R.uniform(-60,420),s*R.uniform(20,75),0,R.uniform(0,6),R.uniform(.8,1.2)) for s in(-1,1) for _ in range(46)]
    else:
        w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.03,.05,.08,1); w.node_tree.nodes["Background"].inputs[1].default_value=.7; m=K.mat("podea",(.028,.036,.048),.22); K.add("podea",[(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],"podea")
        for p,e,s,c in(((9,-12,13),5200,7,(1,.90,.76)),((-14,11,10),3600,6,(.55,.72,1)),((0,15,6),1500,9,(1,.7,.45))): l=D.lights.new("a","AREA"); l.energy=e*1.15; l.size=s; l.color=c; o=leg(D.objects.new("a",l)); o.visible_glossy=False; o.location=p; o.rotation_euler=(V((-2,0,2))-V(p)).to_track_quat("-Z","Y").to_euler()
        X["p0"]={k:tuple(e.location) for k,e in P.items()}
    c=D.cameras.new("c"); co=leg(D.objects.new("c",c)); sc.camera=co; c.clip_end=20000; c.clip_start=.05; c.dof.use_dof=True; c.dof.aperture_fstop=5.6
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=5; y.transparent_max_bounces=10; y.volume_bounces=1; y.sample_clamp_indirect=4; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.25; MB=PL not in("m_an2_constr","m_an2_porn"); r.use_motion_blur=MB; r.motion_blur_shutter=.35
    def rpm(t):
        """viteza elicei (rot/s) și unghiul, pentru pornirea ratată de două ori"""
        if PL!="m_an2_porn" or NUME.startswith("m_an2_merge"): return 28.,28.*t
        g=lambda t:(5.5*ss((t-.35)/.8)*(1-ss((t-1.75)/1.0)) if t<3.1 else 7.*ss((t-3.25)/.8)*(1-ss((t-4.85)/1.1))); return g(t),sum(g(i*t/200)*t/200 for i in range(200))
    def stare(t):
        if NUME.startswith("m_an2_asambl"): t*=1.9
        t+=OFF; stare0(t)
        if SUS: root.location.z+=(SUS(t) if callable(SUS) else SUS); root.rotation_euler.x+=math.radians(RUL)
    def stare0(t):
        n,u=rpm(t); EL.rotation_euler=(u*2*math.pi,0,0); DK.hide_render=n<7.5; [setattr(o,"hide_render",n>=9 and not o.name.startswith("con")) for o in EL.children]
        bob=.12*math.sin(t*1.9)+.05*math.sin(t*4.7); rol=math.radians(1.3*math.sin(t*1.3)); 
        if PL=="m_an2_porn": tr=.012*n/6*math.sin(t*46); root.location=(0,0,H0-.0+tr); root.rotation_euler=(tr*.3,-A.PANTA,0); 
        elif PL=="m_an2_decolare":
            s=19*t+1.1*t*t; up=ss((t-3.5)/3.2); k=ss((t-.4)/1.8); root.location=(s,0,H0+.03*math.sin(t*17)*(1-ss((t-3.5)/.3))+4.2*up*up); root.rotation_euler=(rol*.5*up,-A.PANTA*(1-k)-math.radians(5)*up,0); [setattr(w,"rotation_euler",(w.rotation_euler[0],(s if t<3.6 else 90+30*(t-3.6))/.4,0)) for w in RO]
        elif PL=="m_an2_jos": root.location=(W0*t-20,0,5.6+H0+bob); root.rotation_euler=(rol,math.radians(1.2+.5*math.sin(t*1.7)),0)
        elif PL=="m_an2_razant": root.location=(178-W0*t,0,3.6+H0+bob*.6+1.2*ss((t-3.)/1.2)); root.rotation_euler=(rol*.7,math.radians(1),math.pi)
        elif PL=="m_an2_cabluri": root.location=(W0*t-10,.0,4.4+H0+bob-1.1*math.exp(-((W0*t-10-165)/45)**2)); root.rotation_euler=(rol,math.radians(1+2.2*math.sin((t-3.3)*1.4)),0)
        elif PL=="m_an2_sus": root.location=(W0*t-40,0,8+H0+bob); root.rotation_euler=(rol,math.radians(1),0)
        elif PL=="m_an2_porumb":
            v0=30.; tt=t; s=-62+v0*tt-2.55*tt*tt if tt<5.7 else -62+v0*5.7-2.55*5.7**2; v=max(0,v0-5.1*tt); h=max(0,2.0*(1-ss(tt/1.15))); no=ss((t-4.3)/.9)-ss((t-5.4)/1.1); yaw=math.radians(9*ss((t-1.6)/2.6)+7*ss((t-3.6)/1.6)); root.location=(s,-1.2*ss((t-1.6)/3),H0+h+.05*math.sin(t*15)*min(1,v/14)-.18*ss((t-3.9)/.7)); root.rotation_euler=(math.radians(3.5*math.sin(t*2.1))*min(1,v/12),math.radians(1.5)+math.radians(15)*no-A.PANTA*ss((t-5.4)/1.1),yaw)
            for o in X["lan"]:
                dx=s+1.2-o.location.x; dy=o.location.y-root.location.y; k=ss((dx+1.5)/3.0)*(1 if abs(dy)<2.2 else (.0 if abs(dy)>7.6 else .42)); o.rotation_euler=(0,math.radians(80)*k,0) if k>.01 else (0,0,o.get("rz",0)); 
        elif PL=="m_an2_constr":
            for i,(k,d) in enumerate((("fuselaj",(0,0,0)),("coada",(-7,0,1)),("tren",(0,0,-3)),("jos",(0,0,-6)),("sus",(0,0,8)),("montanti",(0,0,14)),("elice",(7,0,0)))): u=1-ss((t-.15-i*.42)/.95); q=X["p0"][k]; P[k].location=(q[0]+d[0]*u,q[1]+d[1]*u,q[2]+d[2]*u); [setattr(o,"hide_render",u>.985) for o in P[k].children_recursive if not o.name.startswith("disc")]
            EL.rotation_euler=(2*math.pi*max(0,t-3.6)*.35,0,0); DK.hide_render=True; root.location=(0,0,H0+.0); root.rotation_euler=(0,-A.PANTA,math.radians(-14+20*t/6))
        if PL!="m_an2_constr": sc.world.node_tree.nodes["NM"].inputs["Location"].default_value=(t*.006,0,0)
        if PL=="m_an2_porn":
            for i,(o,m) in enumerate(X["fum"]):
                t0=(.55,1.05,1.75,3.6,4.9)[i]; q=t-t0; o.hide_render=q<=0; q=max(.001,q); g=.18+.75*q**.7; o.location=(.35-1.5*q-.2*q*q,-1.15-.35*q,H0-1.0+.38*q); o.scale=(g*1.5,g,g*.9); m.node_tree.nodes["K"].inputs[1].default_value=3.2*math.exp(-q*1.15)*ss(q/.15); m.node_tree.nodes["N"].inputs["W"].default_value=t*.6+i*7
        if PL=="m_an2_decolare": o,m=X["fum"][0]; o.location=(root.location.x-9,0,1.0); m.node_tree.nodes["K"].inputs[1].default_value=.28*(1-ss((t-3.3)/1.2)); m.node_tree.nodes["N"].inputs["W"].default_value=t*1.4
        for i,(o,m) in enumerate(X.get("strop",[])): o.location=(root.location.x-11.6,-3.4+6.8*i,root.location.z-1.9+SUS); m.node_tree.nodes["K"].inputs[1].default_value=4.5; m.node_tree.nodes["N"].inputs["W"].default_value=t*3+i*5
        if PL=="m_an2_porumb":
            for i,(o,m) in enumerate(X["ap"]): o.location=(root.location.x-3.2,root.location.y+(-1.8 if i else 1.8),.5); m.node_tree.nodes["K"].inputs[1].default_value=.7*ss((t-1.1)/.2)*(1-ss((t-4.4)/.9)); m.node_tree.nodes["N"].inputs["W"].default_value=t*2+i*5
    def cam(t):
        x,yy,z=root.location; u=ss(t/6)
        if NC:
            p_,q_,l_=NC(t,x,yy,z); return (p_,(q_[0],q_[1],q_[2]-(.9 if PL!="m_an2_constr" else .5)),l_*.66) if VERT else (p_,q_,l_)
        if PL=="m_an2_porn": return ((mix((8.6,-5.6,.75),(7.6,-6.3,.95),u),(.6,-.5,2.6),30) if not VERT else (mix((8.8,-4.6,.7),(8.0,-5.2,.9),u),(.9,-.3,3.0),25))
        if PL=="m_an2_decolare": return ((x+mix((9,),(3,),u)[0],-10.5,1.05),(x-.6,0,2.3+(z-H0)*.75),30) if not VERT else ((x+10-4*u,-8.6,.95),(x-.5,0,2.9+(z-H0)*.8),25)
        if PL=="m_an2_jos": return ((x+mix((13,),(2,),u)[0],mix((-15,),(-18,),u)[0],mix((4.8,),(6.6,),u)[0]),(x-1.4,0,z-.1),29) if not VERT else ((x+15-6*u,-9.5-3*u,4.6+1.2*u),(x-1,0,z+.4),25)
        if PL=="m_an2_razant": k=ss((t-2.6)/1.5); return ((0,-1.2,1.75),(mix((60,0,6.),(max(-30,min(60,x)),0,z+.2),k) if x>14 else (max(x,6-40*max(0,t-3.7)),0,z+1.5)),21 if not VERT else 20) if 0 else ((-3,-1.6,1.9),(40,0,7.4+7*ss((t-3.1)/.7)),20 if not VERT else 18)
        if PL=="m_an2_cabluri": return ((x-23,-4.6,z+2.6),(x+9,.4,z+.7),27) if not VERT else ((x-21,-3.2,z+2.2),(x+9,.2,z+2.0),25)
        if PL=="m_an2_sus": return ((x+4,-7,z+34),(x+6,0,0),26) if not VERT else ((x+2,-6,z+36),(x+4,0,0),25)
        if PL=="m_an2_porumb": return (mix((22,-14.5,1.7),(37,-13.0,2.7),ss(t/5.5)),(mix((x,yy*.5,2.0),(x+1,yy,2.1),u)),25) if not VERT else (mix((28,-13.5,1.6),(39,-12.5,2.8),ss(t/5.5)),(x,yy,2.8),23)
        return ((15.5-2*u,-13.5+1.5*u,4.2+.6*u),(-2.6,0,2.5),32) if not VERT else ((17,-15,4.6),(-2.4,0,2.9),24)
    for f in range(a,b+1):
        t=(f-1)/30
        if PL=="m_an2_porumb" and f==a: [o.__setitem__("rz",o.rotation_euler[2]) for o in X["lan"]]
        if MB:
            for dt in(-1,1,0):
                stare(t+dt/30); p,to,le=cam(t+dt/30); c.lens=le; co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler(); [o.keyframe_insert(q,frame=f+dt) for o in(root,co) for q in("location","rotation_euler")]
        else: stare(t); p,to,le=cam(t); c.lens=le; co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler()
        c.dof.focus_distance=max(2,(root.location-V(p)).length); sc.frame_set(f); r.filepath=f"{out}/{NUME}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
if __name__=="__main__": main()
