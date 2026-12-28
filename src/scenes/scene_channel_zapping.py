"""Zapping"""
from script_engine import *
GR=(0x30,0x10,0x00)
def prep(s):
    """Solo para probar este archivo suelto: deja una escena con la nieve lista"""
    if not s.on:s.scene("previa",[(0x0F,0x30,0x10,0)]*4,[None]*4,C());s.ruido();s.newmem();s.show();s.wait(100)
def escena(s):
    prep(s);s.poke(0x7F0,EST)
    # ------------------------------------------------------------ el tiempo
    c=C();c.pal(0,0,15,15,2);c.rect(2,0,3,32,0x26).text(3,11," EL TIEMPO ").mt(3,2,0x88).text(7,7,"NORTE").mt(5,2,0xC0).text(11,7,"CENTRO").mt(7,2,0x69).text(15,7,"SUR").pal(5,2,5,2,1);c.p[7][2]=1
    c.rect(26,0,4,32,0x26);z=s.canal(40,"tiempo",[(0x21,0x39,0x2A,0x1A),(0x36,0x17,0x07),(0x30,0x12,0x0F),GR],[(0x16,0x27,0x18),(0x30,0x21,0x30),(0x0F,0x36,0x17),(0x1A,0x30,0x27)],c);next(z)
    l=A(s,0,196,60,"la",pal=3,voz="tele",put=False);l.x,l.y=196,60;s.sh("la","go");s.sh("sp");next(z);s.wait(1);l.put(x=196,y=60);s.wait(20)
    T=lambda t,r=20,**k:l.say(t,r,**k)
    T("HOLA. SOY LAKITU.",hold=24);T("EN EL NORTE - GOOMBAS.",hold=0)
    for k in range(4):A(s,2+k,70+k*24,2,"go",pal=2).put(vy=1,g=2);s.wait(10)
    s.wait(36);T("EN EL CENTRO - NI IDEA.",hold=34);T("EN EL SUR - LAVA. QUE RARO.",hold=40)
    T("MAXIMAS DE MARIO.",hold=16);T("MINIMAS DE LUIGI.",22,keep=True,hold=50);T("SALGAN CON CASCO.",hold=16);s.hush()
    b=A(s,6,196,2,"sp",pal=0);b.put(vy=2,g=4);s.wait(17);s.snd("sq1",8);b.put(vx=-1.5,vy=-3,g=4);l.fly(.3,1,4,"la");s.shake(5,4);s.wait(34)
    # ------------------------------------------------------------ documental
    c=C();c.pal(0,0,15,15,2)
    for x in range(16):c.mt(13,x,0x54);c.mt(14,x,0x54)
    c.pic(12,1,[[0x02,0x03,0x04]]).pic(12,11,[[0x02,0x03,0x03,0x04]]).pic(1,10,[[0x80,0x81,0x82],[0x83,0x84,0x85]]).mt(11,6,0x0E).mt(12,6,0x25)
    z=s.canal(36,"documental",[(0x22,0x29,0x1A,0x0F),(0x36,0x17,0x0F),(0x30,0x21,0x0F),GR],[(0x16,0x27,0x18),(0x30,0x22,0x30),(0x0F,0x36,0x17),(0x30,0x27,0x19)],c);next(z);s.sh("go","gf");s.sh("ju","st");s.sh("w1","w2");next(z)
    g=A(s,0,236,192,"go",walk="flip",pal=2);g.put(vx=-.25,an=0x80);s.mute=True;s.snd("area",2);s.wait(20)
    def voz():
        for t,h_ in(("EL GOOMBA IBERICO.",60),("NO TIENE BRAZOS.",60),("NO TIENE PLAN.",60),("SOLO SABE IR A LA IZQUIERDA.",44),("ES FELIZ.",64)):
            e=s.say("narr",t,8,wait=False,rate=1);yield e-s.t+h_
    s.run(voz());gx,_=g.at();m=A(s,1,gx,3,"ju",voz="mario");m.put("ju",vy=3,g=5);n=0;y=3.;v=3.
    while y<184:y+=v;v=min(v+5/16,7.9);n+=1
    s.wait(n);g.put("gf",x=gx,y=200);s.snd("event",0x80);s.snd("sq1",4);m.put("ju",x=gx,y=184,vy=-2.5,g=4);s.wait(24);m.put("st",x=gx+4,y=192);s.wait(50);s.mute=False
    s.say("narr","ERA FELIZ.",8,hold=44);s.kill(0);m.walkp=("w1","w2");m.walk(gx+44,1.25,wait=False);s.wait(34)
    # ------------------------------------------------------------ teletienda
    c=C();c.pal(0,0,15,15,0).rect(2,0,3,32,0x26).text(3,10," TELESETA ").pal(1,0,1,15,1)
    for x in range(16):c.mt(13,x,0x61)
    z=s.canal(36,"teletienda",[(0x0F,0x30,0x16,0x28),(0x28,0x16,0x07),(0x2A,0x1A,0x0A),GR],[(0x16,0x27,0x18),None,(0x30,0x27,0x16),(0x30,0x27,0x19)],c);next(z);s.sh("st","mu");s.sh("bst","ju");s.sh("de");next(z)
    m=A(s,0,120,192,"st",voz="mario");s.mute=True;s.snd("area",0x40);s.wait(14);V=lambda t,r=8,**k:s.say("tele",t,r,rate=1,**k)
    V("ERES BAJITO?",hold=40);V("TE MATAN DE UN TOQUE?",hold=44);V("PRUEBA LA SETA 3000!",hold=16);u=A(s,1,120,2,"mu",pal=2);u.put(vy=1,g=2);s.wait(48);u.put(x=120,y=176);s.snd("sq2",2);s.kill(1)
    for k in range(3):m.put("st",x=120,y=192);s.wait(4);m.put("bst",x=120,y=176);s.wait(4)
    V("ESTABA EN EL SUELO!",hold=36);V("ANTES 99.99",10,hold=24);V("AHORA 99.98!",12,keep=True,hold=44)
    V("LLAMA YA Y TE REGALAMOS",8,hold=2);l=A(s,2,164,192,"st",pal=3,voz="luigi",put=False);l.x,l.y=164,192;l.put(x=164,y=192);V("UN LUIGI!",10,keep=True,hold=24);l.hop();s.wait(8);s.snd("event",0x80);s.hush();s.wait(56)
    V("NO HA LLAMADO NADIE.",8,hold=24);s.grillos(3);s.wait(10);l.put("de");s.wait(44)
    # ------------------------------------------------------------ carta de ajuste
    c=C()
    for k,(p,t) in enumerate(((0,0x25),(0,0x26),(0,0x27),(1,0x25),(1,0x26),(1,0x27),(2,0x25),(3,0x27))):c.rect(2,k*4,26,4,t).pal(0,k*2,15,k*2+1,p)
    c.rect(12,8,4,16).pal(6,4,7,11,0);z=s.canal(34,"ajuste",[(0x0F,0x30,0x28,0x2C),(0x2A,0x24,0x16),(0x12,0x30,0x30),GR],[None]*4,c);next(z);next(z);s.tone(0,0xB3,1000);s.wait(50);
    s.say("mudo","SIN SEÑAL.",13,x=11,hold=80);s.say("mudo","SIN GANAS.",13,x=11,hold=80);s.poke(0x4000,[0x30])
    # ------------------------------------------------------------ cine
    c=C();c.pal(0,0,15,15,0)
    for x in range(5,16):c.mt(12,x,0x61)
    c.pal(12,0,12,15,1)
    for r,x in((3,4),(5,26),(13,2),(2,17),(17,3),(19,1),(15,28),(27,9),(26,24),(28,16)):c.row(r,x,[0xAF])
    z=s.canal(30,"cine",[(0x0F,0x30,0x10,0),(0x10,0x00,0x2D),(0x2A,0x1A,0x0A),GR],[(0x16,0x27,0x18),None,(0x16,0x27,0x18),(0x30,0x27,0x19)],c);next(z);s.sh("st","ju");s.sh("w1","w2");next(z)
    m=A(s,0,96,176,"st",("w1","w2"),voz="mario");l=A(s,1,168,176,"st",("w1","w2"),pal=3,flip=1,voz="luigi");s.rowpal=dict(mario=0,luigi=2)
    for k in range(3):s.noise(0x0D,12,0x18);s.wait(34)
    l.say("MARIO...",8,rate=5,hold=30);l.say("YO SOY TU HERMANO.",8,rate=3,hold=50);m.say("NO.",11,hold=40);l.say("BUSCA EN TU INTERIOR.",8,rate=3,hold=40)
    m.flip=1;m.put();s.say("mario","NOOOOOOOOOOOOOOOOOOO!",11,rate=1,hold=0,hop=False,wait=False);m.salta(60,176,-3.5,4);x,y=m.at();m.fly(-.4,0,2,"ju");s.snd("event",1);s.wait(60);s.kill(0);s.wait(30)
    s.hush();l.say("SE LO HA TOMADO BIEN.",8,hold=54)
