"""Motor de guion v2: lienzo que solo envia diferencias, actores con posicion exacta y dialogos con voz."""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));import paths
import json,collections
from assembler import asm,runs
from level_data import tiles as mtiles
prg=open(paths.rom(),"rb").read()[16:]
W16=lambda a:prg[a-0x8000]|prg[a-0x7FFF]<<8
K,kl=asm(open(paths.ENGINE/"kernel.asm").read(),dict(logic=0x771,colcmd=0x400));BASE=min(K)
assert sorted(K)==list(range(BASE,max(K)+1)),runs(K)
FONT={c:i for i,c in enumerate("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
FONT.update({" ":0x24,"-":0x28,"x":0x29,"!":0x2B,".":0xAF,"@":0xCF,"#":0x27,"_":0x26,"~":0xCE,"|":0x9A,"=":0x99,"?":7,"Ñ":23,"Á":10,"É":14,"Í":18,"Ó":24,"Ú":30,"$":0x2E,"º":0})
DECO={"?":(0x832,0,2),"Ñ":(0x837,0,-8),"Á":(0x83C,1,-5),"É":(0x83C,1,-5),"Í":(0x83C,1,-5),"Ó":(0x83C,1,-5),"Ú":(0x83C,1,-5)}
DECOB=[1,0,0x83,0,0, 1,0,0xFF,0,0, 1,0,0xF3,0,0]
txt=lambda t:[FONT[c] for c in t]
H,V=0x40,0x80
def shape(o):return bytes([len(o)]+[b&255 for q in o for b in q])
def M(rows,mir=False,oy=0):
    o=[];w=max(map(len,rows))*8
    for y,r in enumerate(rows):
        for x,t in enumerate(r):
            f=0
            if isinstance(t,tuple):t,f=t
            if t!=0xFC:o.append((y*8+oy,t,f^(H if mir else 0),w-8-x*8 if mir else x*8))
    return o
h=lambda t:(t,H)
SH=dict(st=[[0x3A,0x37],[0x4F,h(0x4F)]],w1=[[0x32,0x33],[0x34,0x35]],w2=[[0x3A,0x37],[0x3B,0x3C]],ju=[[0x32,0x41],[0x42,0x43]],de=[[0x9E,h(0x9E)],[0x9F,h(0x9F)]],sk=[[0x3D,0x3E],[0x3F,0x40]],
 bst=[[0,1],[0x4C,0x4D],[0x4A,h(0x4A)],[0x4B,h(0x4B)]],cr=[[0xFC,0xFC],[8,9],[0x58,0x59],[0x5A,0x5A]],
 go=[[0x70,0x71],[0x72,0x73]],gf=[[0xEF,h(0xEF)]],pr=[[0x7A,0x7B],[0xDA,0xDB],[0xD8,h(0xD8)]],to=[[0xCD,h(0xCD)],[0xCE,h(0xCE)],[0xCF,h(0xCF)]],
 k1=[[0xFC,0xA5],[0xA6,0xA7],[0xA8,0xA9]],k2=[[0xFC,0xA0],[0xA1,0xA2],[0xA3,0xA4]],h1=[[0x7D,0x7C],[0xD1,0x8C],[0xD3,0xD2]],h2=[[0x7D,0x7C],[0x89,0x88],[0x8B,0x8A]],
 la=[[0xB9,0xB8],[0xBB,0xBA],[0xBC,h(0xBC)]],lh=[[0xFC,0xFC],[0xBD,h(0xBD)],[0xBC,h(0xBC)]],bu=[[0xE8,0xE7],[0xEA,0xE9]],mu=[[0x76,0x77],[0x78,0x79]],fl=[[0xD6,h(0xD6)],[0xD9,h(0xD9)]],
 sr=[[0x8D,h(0x8D)],[0xE4,h(0xE4)]],sp=[[0x96,0x97],[0x98,0x99]],ch=[[0x84]],co=[[0x60],[(0x60,V)]],ex=[[0x66,h(0x66)],[(0x66,V),(0x66,H|V)]],up=[[0xFD,0xFE]],c1=[[0xF6,0xFB]],m1=[[0xF6,0x50]],
 sh=[[0x6E,h(0x6E)],[0x6F,h(0x6F)]],pi=[[0xE5,h(0xE5)],[0xE6,h(0xE6)],[0xEB,h(0xEB)]],fi=[[0x51,0x52,0x53]],bl=[[0x5F]],ri=[[0x74]],ce=[[0xB2,0xB3],[0xB4,0xB5]],bof=[[0xBF,0xBE],[0xC1,0xC0],[0xC2,0xFC]],bor=[[0xC4,0xC3],[0xC6,0xC5],[0xC8,0xC7]])
BOW=M([[0xBF,0xBE],[0xC1,0xC0],[0xC2,0xFC]]);BOR=M([[0xC4,0xC3],[0xC6,0xC5],[0xC8,0xC7]])
v44=lambda v:int(round(v*16))&255
class C:
    """Lienzo de una pagina: 30x32 tiles y paleta por bloque de 2x2"""
    def __init__(c,src=None,t=0x24):
        c.n=[t]*960;c.p=[[0]*16 for _ in range(16)]
        if src is not None:
            c.n=list(src[:960])
            for r in range(16):
                for x in range(16):c.p[r][x]=src[960+(r//2)*8+x//2]>>((r%2)*4+(x%2)*2)&3
    def bytes(c):return bytes(c.n)+bytes(c.p[r*2][x*2]|c.p[r*2][x*2+1]<<2|c.p[r*2+1][x*2]<<4|c.p[r*2+1][x*2+1]<<6 for r in range(8) for x in range(8))
    def copy(c):return C(c.bytes())
    def row(c,r,x,l):
        for i,v in enumerate(l):
            if 0<=x+i<32 and 0<=r<30:c.n[r*32+x+i]=v
        return c
    def text(c,r,x,t,p=None):
        if x is None:x=(32-len(t))//2
        c.row(r,x,txt(t))
        if p is not None:c.pal(r//2,x//2,r//2,(x+len(t)-1)//2,p)
        return c
    def rect(c,r,x,hh,w,t=0x24):
        for k in range(hh):c.row(r+k,x,[t]*w)
        return c
    def box(c,r,x,hh,w,t=0x26,f=0x24):return c.rect(r,x,hh,w,t).rect(r+1,x+1,hh-2,w-2,f)
    def pal(c,r0,x0,r1,x1,p):
        for r in range(r0,r1+1):
            for x in range(x0,x1+1):c.p[r][x]=p
        return c
    def mt(c,r,x,m,p=True):
        q=mtiles(m)
        for (dr,dx),t in zip(((0,0),(1,0),(0,1),(1,1)),q):c.row(r*2+dr,x*2+dx,[t])
        if p:c.p[r][x]=m>>6
        return c
    def pic(c,r,x,g):
        for y,l in enumerate(g):
            for k,m in enumerate(l):
                if m:c.mt(r+y,x+k,m)
        return c
BIG=dict(S=["01111","10000","01110","00001","11110"],E=["11111","10000","11110","10000","11111"],G=["01111","10000","10011","10001","01111"],A=["01110","10001","11111","10001","10001"],T=["11111","00100","00100","00100","00100"],F=["11111","10000","11110","10000","10000"],I=["11111","00100","00100","00100","11111"],N=["10001","11001","10101","10011","10001"],P=["11110","10001","11110","10000","10000"],O=["01110","10001","10001","10001","01110"],V=["10001","10001","01010","01010","00100"],R=["11110","10001","11110","10010","10001"],L=["10000","10000","10000","10000","11111"],U=["10001","10001","10001","10001","01110"],C=["01111","10000","10000","10000","01111"],D=["11110","10001","10001","10001","11110"],M=["10001","11011","10101","10001","10001"],X=["10001","01010","00100","01010","10001"],K=["10001","10010","11100","10010","10001"],H=["10001","10001","11111","10001","10001"],Q=["01110","10001","10101","10010","01101"])
BIG[" "]=["00000"]*5;BIG["!"]=["1","1","1","0","1"];BIG["0"]=["01110","10011","10101","11001","01110"];BIG["8"]=["01110","10001","01110","10001","01110"];BIG["1"]=["01100","00100","00100","00100","01110"];BIG["9"]=["01110","10001","01111","00001","01110"];BIG["5"]=["11111","10000","11110","00001","11110"]
def big(c,r,x,w,t=0x27):
    n=sum(len(BIG[k][0])+1 for k in w)-1
    if x is None:x=(32-n)//2
    for k in w:
        for y in range(5):
            for i,b in enumerate(BIG[k][y]):
                if b=="1":c.row(r+y,x+i,[t])
        x+=len(BIG[k][0])+1
    return c
def enc(cur,new):
    """Programacion dinamica: minimo de bytes para pasar de cur a new"""
    N=len(new);out=[0.]*(N+1);ins=[0.]*(N+1);oc=[0]*N;ic=[0]*N;run=[0]*(N+1);lc=[0]*(N+1)
    for i in range(N-1,-1,-1):
        same=i+1<N and new[i]==new[i+1];run[i]=run[i+1]+1 if same else 1
        lc[i]=lc[i+1] if same and lc[i+1]>i+1 else (i+1 if cur[i]!=new[i] else i)
        ins[i],ic[i]=min((1.02+ins[i+1],1),(1.02+out[i+1],0))
        op=[(4.1+ins[i],-1)]
        if cur[i]==new[i]:op.append((out[i+1],0))
        j=max(lc[i],i+1);op.append((5.1+out[j]+.005*(j-i),j));out[i],oc[i]=min(op)
    cmds=[];i=0
    while i<N:
        k=oc[i]
        if k==0:i+=1
        elif k>0:cmds.append(("f",i,k-i,new[i]));i=k
        else:
            j=i
            while 1:
                q=ic[j];j+=1
                if not q or j>=N:break
            cmds.append(("s",i,list(new[i:j])));i=j
    return out[0],cmds
def _hr(n,r,x):
    a=b=x
    while a>0 and n[r*32+a-1]==n[r*32+x]:a-=1
    while b<31 and n[r*32+b+1]==n[r*32+x]:b+=1
    return b-a+1
def plano(cur,new,on=True):
    """Como enc(), pero probando tambien tiras verticales (sueltas y todas de golpe)"""
    cur=bytes(cur);cand=[];gr={};cv=lambda n:5.1+(10/max(1,980//(200+9*n)) if on else .3)
    for x in range(32):
        r=0
        while r<30:
            v=new[r*32+x];j=r
            while j<30 and new[j*32+x]==v:j+=1
            ch=[k for k in range(r,j) if cur[k*32+x]!=v]
            if len(ch)>=4 and sum(1 for k in ch if _hr(new,k,x)<8)>=4:cand.append((x,ch[0],ch[-1]+1,v))
            r=j
    for x,a,b,v in cand:
        l=gr.setdefault((a,b,v),[])
        if l and l[-1][-1]+1==x:l[-1].append(x)
        else:l.append([x])
    G=[(g,)+k for k,l in gr.items() for g in l]
    def coste(sel):
        t=bytearray(cur)
        for g,a,b,v in sel:
            for x in g:
                for k in range(a,b):t[k*32+x]=v
        e=enc(t,new);return e[0]+sum(len(g)*cv(b-a) for g,a,b,v in sel),e[1]
    m,cm=coste([]);mejor=(m,cm,[]);sel=[]
    for g in G[:40]:                                  # de una en una
        c,q=coste(sel+[g])
        if c<mejor[0]-.5:sel.append(g);mejor=(c,q,list(sel))
    if G:                                             # todas, y se quitan las que sobran
        sel=list(G);m,q=coste(sel)
        if m<mejor[0]*1.15:
            for g in G[:40]:
                w=[z for z in sel if z is not g];c,q2=coste(w)
                if c<m:sel,m,q=w,c,q2
            if m<mejor[0]-.5:mejor=(m,q,sel)
    return [(a*32+x,b-a,v) for g,a,b,v in mejor[2] for x in g],mejor[1]
class S:
    def __init__(s):
        s.t=0;s.g={};s.cost={};s.ppu={};s.hard=set();s.on=False;s.small=False;s.split=False;s.colt=set();s.marks=[];s.resets={};s.extra=0;s.y0=0
        s.nt=[bytearray([0x24]*960+[0]*64) for _ in(0,1)];s.O={};s.lines=[];s.twend=0;s.mute=False;s.checks=[];s.rowpal={};s.pg=0;s.P=[0x0F]*32;s.tbuf=0x7D0;s.dsl=(15,14,13,12);s.dpal=1;s.dad={};s.nocheck=False;s.rdir=[];s.nd=0;s.newmem()
    # ------------------------------------------------ tiempo y grupos
    def wait(s,n=1):s.t+=int(n)
    def until(s,t):s.t=max(s.t,int(t))
    def mark(s,n):s.marks.append((s.t,n))
    def cap(s,ppu):
        if not s.on:return 22000
        if ppu or s.ppu.get(s.t) or s.split and s.y0:return 1480-s.extra
        return 4200 if s.split else 17000
    def room(s,n,c,ppu=False):
        """Avanza hasta un frame con sitio para n bytes y c ciclos"""
        while 1:
            k=s.cost.get(s.t,0);assert c<=(1480-s.extra if ppu and s.on else 22000),(c,ppu)
            if k+c<=s.cap(ppu) and len(s.g.get(s.t,b""))+n<=(230 if s.small else 470):return
            s.t+=1
    def raw(s,b,c,ppu=False):
        s.room(len(b),c,ppu)
        if s.t not in s.g:
            s.g[s.t]=bytearray();s.cost[s.t]=0;s.ppu[s.t]=False
            if s.moving():s.hard.add(s.t)
        s.g[s.t]+=bytes(b);s.cost[s.t]+=c;s.ppu[s.t]|=ppu
    def moving(s):
        for i in list(s.O):s.adv(i)
        return any(o["vx"] or o["vy"] or o["g"] for o in s.O.values())
    # ------------------------------------------------ ordenes basicas
    def _sh(s,a,d):
        if 0x2000<=a<0x2800:
            pg,k=(a-0x2000)>>10,a&0x3FF;s.nt[pg][k:k+len(d)]=bytes(d)
        elif 0x3F00<=a<0x3F20:
            for i,v in enumerate(d):s.P[a-0x3F00+i]=v
    def str(s,a,d):
        d=list(d)
        while d:
            p,d=d[:32 if s.on else 120],d[32 if s.on else 120:]
            if s.on and len(p)*38+200>1480-s.extra:k=(1480-s.extra-200)//38;p,d=p[:k],p[k:]+d
            s.raw([1,a>>8,a&255,len(p)]+p,200+38*len(p),True);s._sh(a,p);a+=len(p)
    def fill(s,a,n,v):
        while n:
            p=min(n,256 if not s.on else 100);s.raw([2,a>>8,a&255,p&255,v],200+9*p,True);s._sh(a,[v]*p);a+=p;n-=p
    def poke(s,a,d):
        d=list(d)
        while d:
            k=64 if s.split else 200;p,d=d[:k],d[k:];s.raw([3,a&255,a>>8,len(p)]+p,200+47*len(p));a+=len(p)
    def call(s,a,c=150):s.raw([4,a&255,a>>8],c)
    def vfill(s,items):
        q=list(items)
        while q:
            b=[3,0,0x20,1,0x14];c=250
            while q and c+200+9*q[0][1]+250<=((1480-s.extra) if s.on else 20000) and len(b)<200:
                a,n,v=q.pop(0);b+=[2,a>>8,a&255,n,v];c+=200+9*n
                for k in range(n):s._sh(a+32*k,[v])
            b+=[3,0,0x20,1,0x10];s.raw(b,c+250,True)
    def off(s):
        s.t+=1;s.poke(0x1C,[0]);s.t+=1;s.on=False
    def show(s,m=0x1E):
        s.t+=1;s.poke(0x1C,[m]);s.t+=1;s.on=True
    def paint(s,c,pg=0,attr1=True):
        new=c.bytes() if isinstance(c,C) else bytes(c);cur=bytes(s.nt[pg]);base=0x2000+pg*0x400
        if not s.on:
            e0=enc(cur,new)[0];bl=bytes([0x24]*960+[0]*64);p0=collections.Counter(new[960:]).most_common(1)[0][0];bl=bytes([0x24]*960+[p0]*64)
            if enc(bl,new)[0]+25<e0:s.fill(base,960,0x24);s.fill(base+960,64,p0);cur=bytes(s.nt[pg])
        vs,cm=plano(cur,new,s.on)
        if vs:s.vfill([(base+a,n,v) for a,n,v in vs])
        if attr1:cm.sort(key=lambda q:(q[1]//128,1) if q[1]<960 else ((q[1]-960)//8,0))
        for q in cm:
            if q[0]=="f":s.fill(base+q[1],q[2],q[3])
            else:s.str(base+q[1],q[2])
        assert bytes(s.nt[pg])==new,[i for i in range(1024) if s.nt[pg][i]!=new[i]][:20]
    def view(s,pg=0):return C(s.nt[pg])
    def flip(s,pg):s.pg=pg;s.poke(kl["ctl"]+1,[0x10|pg])
    def pal(s,bg,spr=None):
        d=[];b0=bg[0][0]
        for i in range(4):
            p=bg[i] if i<len(bg) else (0x30,0x10,0);d+=[b0]+list(p[1:] if len(p)==4 else p)
        if spr:
            for i in range(4):
                p=spr[i] if i<len(spr) else None;d+=[b0]+list(p or (0x30,b0,0x30))
        s.str(0x3F00,d)
    def col(s,i,*v):s.str(0x3F00+i,v)
    def check(s):s.checks.append((s.t,bytes(s.nt[0]).hex(),bytes(s.nt[1]).hex()))
    # ------------------------------------------------ memoria de formas
    def newmem(s,*reg):s.shp={};s.ln={};s.reg0=reg or((0x100,0x1DF),(0x7F0,0x7FF));s.reg=[list(r) for r in s.reg0]
    def solo(s,*keep):
        """Olvida todas las formas menos estas y recupera su hueco"""
        s.shp={k:v for k,v in s.shp.items() if k in keep};us=sorted((v,v+s.ln[k]) for k,v in s.shp.items());s.reg=[]
        for a,b in s.reg0:
            for x,y in us:
                if a<=x<=b:
                    if x>a:s.reg.append([a,x-1])
                    a=y
            if a<=b:s.reg.append([a,b])
    def alloc(s,n):
        for r in sorted(s.reg,key=lambda r:r[1]-r[0]):
            if r[1]-r[0]+1>=n:a=r[0];r[0]+=n;return a
        raise MemoryError(n,s.reg,list(s.shp))
    def alloc2(s,n1,n2):
        """Dos formas seguidas en la misma mitad de pagina"""
        for r in sorted(s.reg,key=lambda r:r[1]-r[0]):
            for a in(r[0],(r[0]|0x7F)+1):
                if a+n1+n2-1<=r[1] and 0<(a^a+n1)<0x80:
                    if a>r[0]:s.reg.append([r[0],a-1])
                    r[0]=a+n1+n2;return a,a+n1
        raise MemoryError((n1,n2),s.reg,list(s.shp))
    def data(s,b):a=s.alloc(len(b));s.poke(a,b);return a
    def sh(s,*names):
        """Carga formas; si van dos seguidas comparten pagina para poder alternarse"""
        need=[n for n in names if n not in s.shp];F=lambda n:shape(n if isinstance(n,tuple) else M(SH[n.lstrip("<")],n[0]=="<"))
        if len(names)==2 and len(need)==2:
            b=[F(n) for n in names]
            for n,q,a in zip(names,b,s.alloc2(len(b[0]),len(b[1]))):s.poke(a,q);s.shp[n]=a;s.ln[n]=len(q)
            need=[]
        for n in need:b=F(n);a=s.alloc(len(b));s.poke(a,b);s.shp[n]=a;s.ln[n]=len(b)
        r=[s.shp[n] for n in names]
        if len(names)==2:assert 0<r[0]^r[1]<0x80,(names,r)
        return r if len(names)>1 else r[0]
    # ------------------------------------------------ objetos (misma aritmetica que el 6502)
    def adv(s,i):
        o=s.O.get(i)
        while o and o["t"]<s.t:
            for f,p,v in(("xf","x","vx"),("yf","y","vy")):
                q=o[f]+((o[v]&15)<<4);o[f]=q&255;u=o[p]+(o[v]>>4|(0xF0 if o[v]&0x80 else 0))+(q>>8);o[p]=u&255
                if (o[v]<0x80)==(u>255):o["dead"]=1
            if o.get("dead") or o["y"]>=0xF0:del s.O[i];return None
            sg=lambda b:b-256 if b>127 else b
            w=sg(o["vy"])+sg(o["g"])
            if -128<=w<128:o["vy"]=w&255
            o["t"]+=1
        return o
    def obj(s,i,sh,x,y,vx=0,vy=0,g=0,an=0,pal=0,flip=0,beh=0):
        s.room(14,900);x=int(round(x))&255;y=int(round(y))-1&255
        s.poke(0x50+10*i,[sh&255,sh>>8,flip,x,pal|beh<<2,y,v44(vx),an,v44(vy),g&255])
        s.O[i]=dict(t=s.t,xf=flip,x=x,yf=pal|beh<<2,y=y,vx=v44(vx),vy=v44(vy),g=g&255,an=an)
    def vel(s,i,vx=0,vy=0,g=0,an=0):
        s.room(8,500);o=s.adv(i);s.poke(0x56+10*i,[v44(vx),an,v44(vy),g&255])
        if o:o.update(vx=v44(vx),vy=v44(vy),g=g&255,an=an)
    def pos(s,i):
        o=s.adv(i);return (o["x"],o["y"]+1&255) if o else None
    def kill(s,*l):
        for i in(l or sorted(s.O)):s.poke(0x51+10*i,[0]);s.O.pop(i,None)
    # ------------------------------------------------ sonido
    def snd(s,*a):
        for ch,v in zip(a[::2],a[1::2]):s.poke(dict(area=0xFB,event=0xFC,noise=0xFD,sq2=0xFE,sq1=0xFF)[ch],[v])
    def tone(s,ch,ctl,freq,ln=8,sw=None):
        p=int(round(1789773/((16 if ch<2 else 32)*freq)-1));s.poke(0x4000+4*ch,[ctl,(8 if ch<2 else 0) if sw is None else sw,p&255,ln|p>>8])
    def noise(s,ctl,per,ln=8):s.poke(0x400C,[ctl,0,per,ln])
    def callar(s):s.snd("event",0x80);s.poke(0x4015,[0]);s.wait(1);s.poke(0x4015,[0x0F])
    # ------------------------------------------------ dialogos
    def hush(s,*rows):
        """Borra las lineas de dialogo (todas o las de esas filas)"""
        q=[l for l in s.lines if not rows or l[0] in rows]
        for l in q:
            s.fill(0x2000+s.pg*0x400+l[0]*32+l[1],l[2],l[4])
            if l[3]:s.kill(*l[3])
            s.lines.remove(l)
    def say(s,who,t,r,x=None,hold=None,p=None,rate=None,hop=True,keep=False,wait=True,v=None,bg=0x24):
        s.until(s.twend+1);a=who if isinstance(who,A) else None;vz=VOZ[a.voz if a else who]
        if not keep:s.hush()
        if x is None:x=(32-len(t))//2
        if p is None:p=s.rowpal.get(a.voz if a else who)
        if p is not None:
            c=s.view(s.pg)
            x0,x1=x//2,(x+len(t)-1)//2
            if any(q!=p for q in c.p[r//2][x0:x1+1]):c.pal(r//2,x0 if keep else 0,r//2,x1 if keep else 15,p);s.paint(c,s.pg)
        rm=vz[2] if rate is None else rate;d=txt(t);n=len(d);assert n<=32,t
        s.poke(s.tbuf,d);ad=0x2000+s.pg*0x400+r*32+x
        s.poke(0x46,[ad>>8,ad&255,0,vz[0],0 if s.mute or v==0 else vz[1],rm,n]);t0=s.t;s._sh(ad,d);ev=[];ds=[]
        for i,q in enumerate(t):
            if q in DECO:
                k=s.dsl[s.nd%len(s.dsl)];s.nd+=1;ds.append(k);sh,dx,dy=DECO[q];sh=s.dad.get(sh,sh);ev.append((t0+2+(rm+1)*i,lambda k=k,sh=sh,X=(x+i)*8+dx,Y=r*8+dy:s.obj(k,sh,X,Y,pal=s.dpal)))
        s.lines.append((r,x,n,ds,bg));end=t0+n*(rm+1)+2;s.twend=end
        if a and hop and a.i in s.O and not s.moving():
            for k in range(max(1,min(3,(end-t0)//26))):ev+=[(t0+1+k*22,lambda:s.vel(a.i,0,-1.5,4,a.an)),(t0+14+k*22,lambda:s.vel(a.i,0,0,0,a.an))]
        for q in sorted(ev,key=lambda q:q[0]):s.until(q[0]);q[1]()
        if wait:s.until(end);s.wait(26+1.7*n if hold is None else hold)
        return end
    # ------------------------------------------------ efectos
    def shake(s,n=8,am=4,st=2):
        for k in range(n):q=max(1,round(am*(n-k)/n));s.poke(0x4D,[0 if k%2 else q,q if k%4<2 else 0]);s.wait(st)
        s.poke(0x4D,[0,0]);s.wait(1)
    def flash(s,cols,st=3):
        for q in cols:s.str(0x3F00,[q]);s.wait(st)
    def trombon(s,v=0xBC):
        for f,d in((293.7,20),(277.2,20),(261.6,20)):s.tone(0,v,f);s.tone(2,0x7F,f/2,0x18);s.wait(d)
        s.tone(0,v,246.9,sw=0xB6);s.tone(2,0x7F,123.5,0x18);s.wait(48);s.poke(0x4000,[0x30]);s.poke(0x4008,[0x80])
    def grillos(s,n=2):
        for k in range(n):
            for j in range(3):s.tone(1,0x40,4300,0x08);s.wait(5)
            s.wait(26)
    def badum(s):
        s.tone(2,0x20,160,0x18);s.noise(2,9);s.wait(9);s.tone(2,0x20,110,0x18);s.noise(2,11);s.wait(14);s.poke(0x4008,[0x80]);s.noise(9,1,0x18);s.wait(30)
VOZ=dict(princesa=(90,8,1),mario=(168,8,1),luigi=(130,8,1),toad=(40,8,1),bowser=(0,0xA,3),goomba=(0,9,1),poli=(100,9,1),clipo=(20,8,0),pc=(60,8,0),narr=(60,0xA,3),sonic=(60,8,0),mudo=(0,0,1),tele=(60,9,1),dos=(10,8,3))
class A:
    """Actor: recuerda donde esta y como se dibuja"""
    def __init__(a,s,i,x,y,pose="st",walk=None,pal=0,flip=0,voz=None,beh=0,put=True):
        a.s,a.i,a.x,a.y,a.base,a.walkp,a.pal,a.flip,a.voz,a.beh=s,i,x,y,pose,walk,pal,flip,voz,beh;a.an=0;a.pose=pose
        if put:a.put()
    def at(a):
        p=a.s.pos(a.i)
        if p:a.x,a.y=p
        return a.x,a.y
    def put(a,pose=None,x=None,y=None,vx=0,vy=0,g=0,an=0):
        s=a.s;pose=pose or a.base;sh=s.sh(pose) if not isinstance(pose,int) else pose;s.room(14,900)
        if x is None or y is None:p=a.at();x=p[0] if x is None else x;y=p[1] if y is None else y
        a.x,a.y,a.an,a.pose=x,y,an,pose;s.obj(a.i,sh,x,y,vx,vy,g,an,a.pal,a.flip,a.beh);return a
    def walk(a,x,sp=1.25,wait=True,turn=True):
        s=a.s;x0,y0=a.at();d=x-x0;n=max(1,round(abs(d)/sp));v=round(d*16/n)/16;n=max(1,round(abs(d)/abs(v))) if v else 1
        if turn:a.flip=(1 if d<0 else 0)
        if a.walkp and len(a.walkp)==2:q=s.sh(*a.walkp);a.put(a.walkp[0],vx=v,an=q[0]^q[1])
        else:a.put(vx=v,an=0x80 if a.walkp=="flip" else 0)
        a.dst=(x,y0,s.t+n)
        if wait:a.fin()
        return a
    def fin(a):x,y,t=a.dst;a.s.until(t);return a.put(x=x,y=y)
    def fly(a,vx,vy=0,g=0,pose=None,an=0):return a.put(pose,vx=vx,vy=vy,g=g,an=an)
    def hop(a,vy=-1.5,g=4,wait=True):
        s=a.s;n=int(-2*vy*16/g)+1;s.vel(a.i,0,vy,g,a.an);s.wait(n);s.vel(a.i,0,0,0,a.an)
        return a
    def say(a,t,r,x=None,**k):a.s.say(a,t,r,x,**k);return a
    def off(a):a.s.kill(a.i);return a
def _reset(s,addr,small):
    """Cambia el tamano del anillo; lo siguiente que llega ha de ser solo una espera"""
    s.t+=1;s.call(addr);s.rdir.append((addr,252 if small else 508));s.resets[s.t]=252 if small else 508;s.small=small;s.t+=2;s.g[s.t]=bytearray();s.cost[s.t]=0;s.ppu[s.t]=False;s.t+=2
S.reset=_reset
def _scene(s,name,bg,spr=None,lienzo=None,mem=None):
    """Corte a negro, comprobacion de la pantalla anterior y pantalla nueva"""
    if s.on:s.until(s.twend+1);s.t+=3;s.nocheck or s.check();s.t+=3;s.off();s.kill()
    s.nocheck=False
    s.lines=[];s.newmem(*(mem or()));s.mark(name);s.poke(0x4D,[0,0])
    s.dk=None;s.mute=False;s.rowpal={}
    if s.pg:s.flip(0)
    if lienzo is not None:s.paint(lienzo)
    s.pal(bg,spr)
S.scene=_scene
def _tildes(s,r,x,t):
    """Interrogaciones y tildes de un texto fijo; devuelve los huecos usados"""
    q=[]
    for i,ch in enumerate(t):
        if ch in DECO:k=15-s.nd%4;s.nd+=1;sh,dx,dy=DECO[ch];s.obj(k,sh,(x+i)*8+dx,r*8+dy,pal=1);q.append(k)
    return q
S.tildes=_tildes
def _blink(s,r,x,n,t=0x26,per=16):
    """Cursor de texto parpadeante"""
    for k in range(n):s.fill(0x2000+s.pg*1024+r*32+x,1,t);s.wait(per);s.fill(0x2000+s.pg*1024+r*32+x,1,0x24);s.wait(per)
S.blink=_blink
MOS=json.load(open(paths.ENGINE/"mosaics.json"))
def mos(o,flip=False,w=16,h=16):
    if flip:o=[(h-8-y,t,a^0xC0,w-8-x) for y,t,a,x in o]
    my=min(q[0] for q in o);mx=min(q[3] for q in o);return [(y-my,t,a,x-mx) for y,t,a,x in o],my,mx
CUR=tuple(tuple(q) for q in mos(MOS["cur"])[0])

import heapq
def _run(s,g):
    for d in g:s.wait(d)
def _par(s,*gs):
    """Varias coreografias a la vez: cada generador hace cosas y cede los frames que espera"""
    q=[(s.t,i,g) for i,g in enumerate(gs)];heapq.heapify(q)
    while q:
        t,i,g=heapq.heappop(q);s.until(t)
        try:d=next(g);heapq.heappush(q,(s.t+d,i,g))
        except StopIteration:pass
S.run=_run;S.par=_par
def _gmv(a,x,y,n):
    x0,y0=a.at();a.put(a.pose,vx=(x-x0)/n,vy=(y-y0)/n);yield n
    a.put(a.pose,x=x,y=y)
def _gsalta(a,x,y,vy=-4,g=4,pose="ju",snd=0x80,fin=None):
    x0,y0=a.at();Y=y0*16;v=round(vy*16);n=0
    while 1:
        Y+=v;v=v+g if v+g<128 else v;n+=1
        if v>0 and Y>=y*16 or n>200:break
    if x!=x0:a.flip=int(x<x0)
    if snd:a.s.snd("sq1",snd)
    a.fly((x-x0)/n,vy,g,pose);yield n
    a.put(fin or a.base,x=x,y=y)
def _gwalk(a,x,sp=1.25,turn=True):
    a.walk(x,sp,wait=False,turn=turn);yield a.dst[2]-a.s.t
    a.fin()
A.gmv=_gmv;A.gsalta=_gsalta;A.gwalk=_gwalk
A.salta=lambda a,*l,**k:(a.s.run(a.gsalta(*l,**k)),a)[1]

def _ruido(s,mask=3,orr=0xEC):
    """Llena la pagina oculta de nieve (LFSR en el 6502, repetido aqui para poder comprobarla)"""
    a=s.alloc(34);c,_=asm(f".org ${a:04X}\n LDX #0\n LDA $2A\n STA $2006\n STX $2006\nl: LDA $2B\n ASL\n BCC n\n EOR #$1D\nn: STA $2B\n AND #{mask}\n ORA #{orr}\n STA $2007\n INX\n BNE l\n INC $2A\n RTS")
    c=[c[k] for k in sorted(c)];assert len(c)<=34,len(c);s.poke(a,c);s.poke(0x2A,[0x24,1]);r=1
    for q in range(4):
        s.call(a,8000)
        for x in range(256):r=(r<<1&255)^(0x1D if r&128 else 0);s.nt[1][q*256+x]=orr|r&mask
    if mask==3:s.fill(0x27C0,64,0xFF)
S.ruido=_ruido
EST=[0xA5,0x21,0x0A,0x0A,0x0A,0x65,0x4E,0x69,0x65,0x85,0x4E,0x60]
def _nieve(s):
    """Corta a nieve; la pagina 0 queda libre para dibujar el canal siguiente"""
    s.until(s.twend+1);s.kill();s.t+=2;s.poke(kl["ctl"]+1,[0x11]);s.poke(kl["hook2"],[0x20,0xF0,0x07]);s.noise(0x3F,2);s.col(0,0x0F);s.lines=[];s.snd("event",0x80);s.t0=s.t
def _canal(s,n,name,bg,spr,c,mem=((0x100,0x1DF),)):
    """Zapping: nieve minimo n frames mientras se pinta el canal y luego corte limpio"""
    _nieve(s);s.mark(name);s.newmem(*mem);s.rowpal={};s.dpal=1;s.mute=False;s.pg=0;s.paint(c,0);t0=s.t0
    yield
    s.until(t0+n);s.t+=1;s.pal(bg+[(0x30,0x10,0)]*(4-len(bg)),spr);s.poke(kl["ctl"]+1,[0x10]);s.poke(kl["hook2"],[0x2C]);s.poke(0x4D,[0,0]);s.noise(0x30,2);s.t+=1
    yield
S.nieve=_nieve;S.canal=_canal
