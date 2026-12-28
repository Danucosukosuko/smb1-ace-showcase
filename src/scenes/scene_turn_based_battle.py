"""Combate por turnos"""
from script_engine import *
def escena(s):
    if s.on:
        s.callar()
        for k in range(4):s.tone(0,0xBA,330*(1+k%2),sw=0x9B);s.str(0x3F00,[0x0F]);s.wait(5);s.str(0x3F00,[0x30]);s.wait(5)
        s.poke(0x4000,[0x30])
    c=C();c.pal(0,0,15,15,0);c.text(3,2,"GOOMBA").text(5,2,"PV").rect(5,5,1,10,0x26).rect(7,2,1,14,0x99);c.text(13,17,"LUIGI").text(15,17,"PV").rect(15,20,1,10,0x26).rect(17,16,1,14,0x99)
    c.rect(9,20,1,8,0x99).rect(19,2,1,9,0x99);c.box(20,0,8,32,0x27)
    s.scene("combate",[(0x30,0x0F,0x1A,0x12)]*4,[(0x0F,0x36,0x17),(0x0F,0x30,0x0F),(0x16,0x27,0x18),(0x2A,0x27,0x19)],c)
    s.mute=True;g=A(s,1,184,56,"go",pal=0,walk="flip",voz="goomba");l=A(s,2,40,136,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=40,136;s.sh("w1","w2");s.sh("st","ex");s.show();s.snd("area",8);s.wait(20)
    T=lambda t,r=22,**k:s.say("mudo",t,r,x=2,rate=1,**k)
    T("UN GOOMBA SINDICALISTA",hold=2);T("SALVAJE APARECIO!",24,keep=True,hold=40);T("MARIO ESTA COMUNICANDO.",hold=36);T("ADELANTE - LUIGI!",hold=8);l.x,l.y=2,136;l.walk(40,2);s.wait(30)
    T("LUIGI USA EXISTIR.",hold=20);l.hop();l.hop();s.wait(10);T("NO ES EFECTIVO.",24,keep=True,hold=50)
    T("GOOMBA USA CAMINAR.",hold=10);x,y=g.at();g.put(x=x,y=y,vx=-2,vy=1.1,an=0x80);s.wait(66);s.snd("sq1",8,"noise",1);s.shake(6,4);ex=A(s,3,42,136,"ex");s.wait(8);s.kill(3);g.put(x=184,y=56)
    T("ES MUY EFECTIVO!",24,keep=True,hold=0)
    for k in range(9):s.str(0x2000+15*32+29-k,[0x24]);s.snd("sq2",0x10);s.wait(5)
    s.wait(40);T("LUIGI USA SEGUIR EXISTIENDO.",hold=26);T("SIGUE SIN SER EFECTIVO.",24,keep=True,hold=56)
    T("LUIGI INTENTA HUIR.",hold=26);T("NADIE SE LO IMPIDE.",24,keep=True,hold=30);l.walk(4,.75);s.kill(2);s.wait(20);T("HAS GANADO 0 PUNTOS.",hold=20);s.callar();s.snd("sq2",0x40);s.wait(50)
