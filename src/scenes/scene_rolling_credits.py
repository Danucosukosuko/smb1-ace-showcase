"""Creditos rodantes: el scroll va solo y cada fila se escribe mientras esta tapada por el borde"""
from script_engine import *
T=[("DIRECTOR","UN DESBORDAMIENTO DE BUFER"),("PROTAGONISTA","MARIO"),("LA PRINCESA","SIGUE DICIENDO QUE NO"),("EL AZUL","CEDIDO SIN PERMISO"),("EL VERDE","NO SABEMOS QUIEN ES"),("CLIPO","SIGUE EN LA BASURA"),("ESPECIALISTAS","GOOMBA 1 - GOOMBA 2","GOOMBA 3 - Q.E.P.D."),("BRAZOS","NO HUBO PRESUPUESTO"),("PRESUPUESTO","3 MONEDAS Y UNA SETA"),("EFECTOS ESPECIALES","2 KB DE RAM"),("ABOGADOS","HAN PERDIDO LA PARTIDA"),("PUERTA DE ENTRADA AL 1-2","MIKOLA LYSENKO"),("NINGUN GOOMBA HA SUFRIDO","EN ESTE JUEGO."),(None,"BUENO."),(None,"QUINCE.")]
def escena(s):
    L=[]
    for e in T:
        for i,t in enumerate(e):
            if t:L.append((t,1 if i==0 and len(e)>1 and e[0] else 0))
        L+=[("",0)]*(1 if e[0] is None else 2)
    L+=[("",0)]*8
    s.scene("creditos",[(0x0F,0x30,0x10,0),(0x28,0,0)],[(0x16,0x27,0x18),None,(0x0F,0x36,0x17),(0x30,0x27,0x19)],C());s.sh("w1","w2");s.sh("st","go");s.sh("ju")
    r,_=asm(".org $07C0\n LDA $21\n AND #1\n BNE r\n INC $4E\n LDA $4E\n CMP #240\n BNE r\n LDA #0\n STA $4E\nr: RTS");a=s.alloc(len(r));s.poke(a,[r[k] for k in sorted(r)])
    s.show();s.mute=True;s.snd("area",2);s.wait(20);s.poke(kl["hook2"],[0x20,a&255,a>>8]);t0=s.t;ev=[]
    for i,(t,p) in enumerate(L):ev.append((t0+32*i+4,"f",(2*i)%30,t,p))
    q=lambda k:t0+32*next(i for i,(t,_) in enumerate(L) if t.startswith(k))+240
    def luigi():
        l=A(s,3,248,120,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=248,120
        yield from l.gwalk(212,1.5);yield 6
        for k in range(9):l.vel_(-2,4);yield 17;l.vel_(0,0);yield 5
        yield from l.gwalk(248,1.5);l.off()
    def goombas():
        g=A(s,1,250,206,"go",pal=2,put=False);g.x,g.y=250,206
        for k in range(3):A(s,1+k,250,206,"go",pal=2,put=False).put(x=250,y=206,vx=-1,an=0x80);yield 30
        yield 190;s.kill(1,2,3)
    def mario():
        m=A(s,0,2,206,"st",("w1","w2"),put=False);m.x,m.y=2,206;yield from m.gwalk(120,1);yield 40;m.flip=1;m.put();yield 40;yield from m.gwalk(2,1.5);m.off()
    def filas():
        for t,_,r,x,p in ev:
            yield max(0,t-s.t);c=s.view();c.rect(r,0,2,32);c.pal(r//2,0,r//2,15,p)
            if x:c.text(r,None,x)
            s.paint(c)
        s.poke(kl["hook2"],[0x2C])
    def luego(t,g):
        yield max(0,t-s.t)
        yield from g
    n0=len(s.g);keep=set(s.g);s.par(filas(),luego(q("MARIO"),mario()),luego(q("NO SABEMOS"),luigi()),luego(q("GOOMBA 1"),goombas()))
    s.hard|={t for t in s.g if t>t0}
    s.wait(60);s.hush();s.lines=[]
A.vel_=lambda a,vy,g:a.s.vel(a.i,0,vy,g,a.an)
