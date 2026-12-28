"""SETA-DOS y Sonic en el 1-1 (aqui se carga de verdad el motor de scroll)"""
import math
from script_engine import *
CHK=0x4F4;from level_data import level;LEVEL=level()
SC,sl=asm(open(paths.ENGINE/"sonic_scroll.asm").read(),dict(GL=W16(0x88DE),GH=W16(0x88E3),CHK=CHK,SPA=0x7D0,**{x:kl[x] for x in("endvb","get","done","wt","sxl","sxh","spd","sv")}))
BA=max(a for a in SC if 0x400<=a<0x500)+1;assert BA+49<=0x500,hex(BA)
def rr(rx,rm):r,_=asm(f".org $0100\n LDA #{rx}\n STA $26\n LDA #{rm}\n STA $27\n LDA #0\n STA $10\n STA $12\n LDA #3\n STA $11\n STA $13\n RTS");return [r[a] for a in sorted(r)]
trozo=lambda lo,hi:[SC[a] for a in sorted(SC) if lo<=a<hi]
QUITA=set()
for k in range(0,224,48):QUITA|=set(range(k+27,k+32))|set(range(k+8,k+11))|(set(range(k+36,k+40)) if k%96 else set())
def colcmd(c):
    L=list(LEVEL[c]);e=[];r=0
    if c>=18 and c<208 and c in QUITA:L[:5]=[0 if 0x80<=x<=0x85 else x for x in L[:5]]
    while r<11:
        if L[r]:
            k=r
            while k+1<11 and L[k+1]==L[r]:k+=1
            e+=[r<<4|k-r,L[r]];r=k
        r+=1
    return [0x40|(0x20 if L[11] else 0)|len(e)//2]+e
def dos(s):
    s.scene("dos",[(0x0F,0x10,0x30,0x30),(0x2A,0,0),(0x16,0,0),(0x28,0,0)],[None]*4,C());s.show();s.tone(0,0x82,1000);s.wait(20)
    D=lambda t,r,x=1,**k:s.say("dos",t,r,x,keep=True,**k);P=lambda t,r,**k:s.say("clipo","C~"+t,r,1,keep=True,rate=k.pop("rate",3),**k)
    D("SETA-DOS 3.30",1,rate=0,hold=6);D("640 BYTES - BASTA PARA TODOS.",2,rate=0,hold=50)
    for r,a,b,ha,hb in((4,"DIR","NADA. ES UN CARTUCHO.",16,50),(7,"CD PRINCESA","ACCESO DENEGADO.",20,40),(10,"CD PRINCESA POR FAVOR","QUE NO.",30,60),(13,"DEL LUIGI","LUIGI NO EXISTE.",20,60)):
        P(a,r,hold=ha,rate=1 if len(a)>12 else 3);D(b,r+1,3,rate=0,hold=hb,p=2 if r==7 else None)
    P("FORMAT C",16,hold=16);D("BORRANDO TODO...",17,3,rate=1,hold=30);P("ERA BROMA",19,rate=0,hold=14);D("ESO NO EXISTE. COMO LUIGI.",20,3,rate=0,hold=80)
    P("SONIC.EXE",22,hold=20);D("CARGANDO AL RIVAL...",23,3,rate=1,hold=0)
    a=s.data(rr(0,0));s.lines=[];s.wait(4);s.reset(a,True);s.wait(20);blob=[]
    for lo,hi in((0x400,0x500),(0x100,0x1A8)):x=trozo(lo,hi);blob+=[(lo+k,x[k:k+56]) for k in range(0,len(x),56)]
    pct=lambda p:s.str(0x2000+23*32+25,txt("%3d"%p))
    for i,(a,x) in enumerate(blob):
        s.poke(a,x);s.wait(1);pct(int(5+88*(i+1)/len(blob)));s.snd("sq2",0x10);s.wait(1)
        if i==2:s.say("dos","AVISANDO A LOS ABOGADOS...",25,3,rate=0,hold=0,keep=True)
    st=MOS["stand"];nst,sy,sx0=mos(st);SA,SB=BA,0x7D0;s.until(s.twend+2)
    s.poke(SA,shape(nst[:12]));s.poke(SB,shape(nst[12:]));s.poke(0x2A,[0,0,0,7,0x8C]);s.poke(0x36,[0]*16);s.poke(kl["ocp"]+1,[0xC8]);s.poke(0xE9,[1,0,0x83,0,0]);s.poke(0xC8,shape(M(SH["go"])));pct(99);s.wait(90);pct(100);s.snd("sq2",0x40);s.wait(40)
    return SA,SB,sx0,sy
def nivel(s,SA,SB,sx0,sy):
    s.nocheck=True;s.until(s.twend+1);s.off();s.mark("nivel");s.lines=[];s.str(0x3F00,[0x0F]);s.fill(0x2000,0x800,0x24);s.fill(0x23C0,8,0xAA);s.str(0x23C2,[0xEA])
    T=lambda r,x,t:s.str(0x2000+r*32+x,txt(t))
    T(2,3,"SONIC");T(2,18,"WORLD");T(2,25,"TIME");T(3,3,"000000");s.str(0x206B,[0x2E]+txt("x00"));T(3,19,"1-1");T(3,26,"400")
    s.poke(0x200,[0x18,0xFF,0x23,0x58]);s.poke(kl["hook1"],[0x20,sl["colflush"]&255,sl["colflush"]>>8]);s.t+=1
    def col(c):s.g.setdefault(s.t,bytearray()).extend(colcmd(c));s.cost[s.t]=99999;s.ppu[s.t]=True;s.colt.add(s.t);s.t+=2
    for c in range(18):col(c)
    s.t+=2;s.fill(0x23D0,8,0xAA)
    s.pal([(0x22,0x29,0x1A,0x0F),(0x36,0x17,0x0F),(0x30,0x21,0x0F),(0x27,0x17,0x0F)],[(0x12,0x36,0x30),(0x16,0x12,0x0F),(0x30,0x22,0x30),(0x0F,0x36,0x17)])
    Y0=208-29;s.obj(0,SA,40+sx0,Y0+sy);s.obj(1,SB,40+sx0,Y0+sy);s.poke(kl["tb"]+1,[0xB0,1]);s.poke(kl["hook1"],[0x20,kl["tw"]&255,kl["tw"]>>8]);s.t+=1
    s.split=True;s.poke(0x1C,[0x1E,1]);s.on=True;s.t+=1;s.snd("area",1);s.wait(100)
    s.tbuf=0x1B0;s.dsl=(11,10);s.dpal=2;s.dad={0x832:0x8E9};s.rowpal={}
    # el goomba se extrana
    g=A(s,2,250,192,0x8C8,walk="flip",pal=3,put=False,voz="goomba");g.x=250;g.pose=0x8C8;g.put(0x8C8,x=250,y=192,vx=-.75,an=0x80);s.wait(152);g.put(0x8C8);s.snd("event",0x80);s.wait(20)
    g.say("TU NO ERES MARIO.",9,x=10,hold=50);s.say("sonic","NO. YO TENGO PRISA.",9,x=4,hold=50,rate=1);s.hush();s.wait(10)
    # carga del giro y del resto del motor
    s.poke(kl["hook1"],[0x20,sl["colflush"]&255,sl["colflush"]>>8]);s.wait(2)
    bb,by,bx=mos(MOS["ball"]);B1=BA;GO=0xC8;s.mark("carga");s.kill(0,1);s.poke(B1,shape(bb));s.poke(CHK,shape([(0,0x84,3,0)]));s.poke(0x24,[3]);s.obj(0,B1,44+bx,192+by,an=0x80)
    lg=[(a,trozo(a,b)) for a,b in((0x771,0x7B0),(0x7D0,0x800))]
    for i,(a,x) in enumerate([(a+k,x[k:k+22]) for a,x in lg for k in range(0,len(x),22)]):s.snd("sq1",0x80);s.poke(a,x);s.obj(3+i%4,CHK,40,194,-2.5,-1.5-i*.3,3);s.wait(14)
    s.poke(kl["hook2"],[0x20,0x71,0x07]);s.wait(16);s.kill(3,4,5,6);s.wait(2)
    # carrera: todo sincronizado con el scroll, frame a frame
    s.mark("carrera");L0=s.t;plan=[2]*8+[4]*8+[6]*8+[8]*392+[6]*8+[4]*8+[2]*8;px=[0]
    for v in plan:px.append(px[-1]+v)
    assert px[-1]==3328;ev=collections.defaultdict(list);cols={};c=18;last=-9
    for f in range(len(plan)):
        if c<224 and 16*c<=px[f]+280 and f-last>=2 and f+1 not in(26,416) and plan[min(f+1,439)]==plan[f]:cols[f]=c;c+=1;last=f
        if f==0 or plan[f]!=plan[f-1]:ev[f].append((3,[0x20,0,1,plan[f]]))
    assert c>=223,c
    free=lambda f:next(g for g in range(f,f+9) if g-1 not in cols and sum(len(b) for _,b in ev[g])<26);Pk=lambda a,*b:(3,[a&255,a>>8,len(b),*b])
    ev[0].append((1,[0x3F,0,1,0x30]));ev[3].append((1,[0x3F,0,1,0x22]));ev[0]+=[Pk(0xFE,8),Pk(0x23,1),Pk(0xFB,1),Pk(0x56,v44(2))];ev[26].append(Pk(0x56,0))
    ev[0].append(Pk(0x64+0,GO,8,1,g.x,3,190,v44(4),0,v44(-6),5))
    slot=0
    for wx in(27,42,58,75,92,109,126,143,160,177):
        f=next(i for i in range(len(plan)) if wx*16-px[i]<=244);f=free(f);x=wx*16-px[f]
        if plan[f]!=8 or f>400:continue
        i=2+slot%4;slot+=1;y=191 if slot%3 else 150;ev[f].append(Pk(0x50+10*i,GO,8,0,x&255,3,y,0x80,0,0,0));h_=free(f+math.ceil((x-108)/8));ev[h_]+=[Pk(0x56+10*i,v44(3),0,v44(-7),6),Pk(0xFF,8)]
    for k,f in enumerate((60,250)):ev[free(f)].insert(0,(1,[0x20,0x63]+[4]+txt("%04d"%min(9999,(k+1)*4610))))
    ev[416].append(Pk(0x56,v44(7)))
    for f in range(len(plan)):
        b=bytearray()
        for op,x in sorted(ev.get(f,[]),key=lambda e:e[0]):b+=bytes([op]+x)
        if f in cols:b+=bytes(colcmd(cols[f]));s.colt.add(L0+f)
        if b:
            s.g[L0+f]=b;s.cost[L0+f]=99999;s.ppu[L0+f]=True
            if f:s.hard.add(L0+f)
    s.t=L0+len(plan)+1;s.O={};s.poke(0x20,[0]);s.poke(0x23,[0]);s.poke(0x24,[7])
    # radar
    s.mark("radar");s.snd("event",0x80);T(2,3,"RADAR ");T(3,3,"480 KM");s.snd("noise",1,"sq2",1);s.flash([0x30,0x22,0x30,0x22],4);s.wait(50)
    for k in range(3):
        s.tone(0,0xB1,740);s.str(0x3F00,[0x12]);s.wait(14);s.tone(0,0xB1,587);s.str(0x3F00,[0x16]);s.wait(14)
def vuelve(s):
    """Devuelve el motor a su estado normal (anillo grande, textos, 16 objetos) y tapa la carga con una sirena"""
    s.poke(0x1C,[0,0]);s.t+=2;s.on=False;s.split=False;s.O={};s.str(0x3F00,[0x0F]);s.poke(kl["hook1"],[0x2C]);s.poke(kl["hook2"],[0x2C]);s.poke(0x1E,[0,0,0]);s.t+=1
    r,_=asm(".org $0100\n LDX #160\n LDA #0\nl: STA $4F,X\n DEX\n BNE l\n STA $10\n STA $12\n LDA #7\n STA $26\n LDA #1\n STA $27\n LDA #3\n STA $11\n STA $13\n RTS")
    s.poke(0x100,[r[a] for a in sorted(r)]);s.tone(0,0xB2,740);s.t+=1;s.reset(0x100,False);a=[K[x] for x in range(0x773,max(K)+1)]
    s.poke(0x32,DECOB);s.poke(0x773,a);s.poke(kl["ocp"]+1,[0xF0]);s.poke(kl["hook1"],[0x20,kl["tw"]&255,kl["tw"]>>8])
    s.tone(0,0xB4,587)
    for p in(0,1):s.fill(0x2000+p*1024,960,0x24);s.fill(0x23C0+p*1024,64,0)
    s.tbuf=0x7D0;s.dsl=(15,14,13,12);s.dpal=1;s.dad={};s.lines=[];s.newmem()
    s.poke(0x200,[0xF0]);s.pal([(0x0F,0x30,0x10,0)]*4,[None]*4)
    s.paint(big(C(),12,None,"NI",0x25));s.tone(0,0xB6,740);s.paint(big(C(),12,None,"NO",0x25),1);s.show()
    for k in range(12):s.flip(k%2);s.col(0,0x16 if k%2 else 0x12);s.tone(0,0xB8,587 if k%2 else 740);s.wait(15)
    s.poke(0x4000,[0x30]);s.nocheck=False;s.off();s.fill(0x2180,160,0x24);s.str(0x3F00,[0x0F]);s.flip(0);s.show();s.say("narr","LE HAN PILLADO.",13,hold=120);s.lines=[]
def escena(s):
    q=dos(s);nivel(s,*q);vuelve(s)
    from scene_highway_patrol import escena as e;e(s)
