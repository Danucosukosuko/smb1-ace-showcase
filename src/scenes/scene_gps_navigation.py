"""El GPS"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,2)
    for x in range(16):
        if x not in(9,10):c.mt(13,x,0x54);c.mt(14,x,0x54)
    c.pic(12,1,[[0x02,0x03,0x04]]).pic(1,11,[[0x80,0x81,0x82],[0x83,0x84,0x85]])
    s.scene("gps",[(0x22,0x29,0x1A,0x0F),(0x36,0x17,0x0F),(0x30,0x21,0x0F),(0x30,0x16,0x0F)],[(0x16,0x27,0x18),None,(0x0F,0x30,0x10),(0x30,0x27,0x19)],c)
    m=A(s,0,2,192,"st",("w1","w2"),voz="mario",put=False);m.x,m.y=2,192;s.sh("w1","w2");s.sh("ju","de");s.show();m.walk(40,1.25);s.wait(10)
    G=lambda t,r=8,**k:s.say("tele",t,r,rate=1,**k)
    G("SIGA A LA DERECHA.",hold=20);m.say("COMO SIEMPRE.",11,hold=24);m.walk(96,1.25);G("A 3 METROS - SALTE.",hold=40);m.say("OIDO.",11,hold=14);s.hush();s.wait(6)
    m.walk(142,1.25);m.fly(.5,.5,4,"ju");s.snd("event",1);s.wait(34);s.kill(0);s.wait(50);G("SALTE AHORA.",hold=80);G("HA LLEGADO A SU DESTINO.",hold=60);s.hush()
    l=A(s,1,2,192,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=2,192;l.walk(104,1.5);l.say("YO VOY SIN GPS.",11,hold=30);s.hush();l.walk(126,1.5);l.salta(196,192,-5,4,snd=0x80);l.put("st");s.wait(10)
    l.say("LO LOGRE!",11,rate=0,hold=10);l.hop();l.hop();s.wait(20);G("RECALCULANDO...",hold=40);G("BALA A 10 METROS.",hold=0)
    b=A(s,2,250,192,"bu",pal=2,flip=1,put=False);b.x,b.y=250,192;s.sh("bu");s.snd("sq1",8);b.put(x=250,y=192,vx=-4);s.wait(10);l.fly(-2,-5,5,"de");s.snd("event",1);s.wait(60);s.kill();s.wait(30);G("GRACIAS POR CONDUCIR.",hold=60);s.hush()
