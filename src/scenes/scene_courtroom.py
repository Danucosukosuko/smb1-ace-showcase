"""El juicio"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).rect(2,9,3,14,0x26).text(3,11," JUZGADO ")
    for x in range(16):c.mt(13,x,0x61)
    for x in(7,8):c.mt(12,x,0x61);c.mt(11,x,0x61)
    s.scene("juicio",[(0x0F,0x30,0x17,0x10),(0x28,0x16,0x07)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c)
    j=A(s,0,120,152,"to",pal=2,voz="toad");m=A(s,1,40,192,"st",voz="mario");s.sh("go","gf");s.sh("ju");s.show();s.wait(20)
    J=lambda t,r=8,**k:j.say(t,r,**k);M_=lambda t,**k:m.say(t,11,**k)
    def mazo(n=2):
        for k in range(n):s.noise(1,10);s.tone(2,0x18,130,0x18);s.wait(12)
    mazo(3);J("SILENCIO EN LA SALA!",hold=24);J("SE LE ACUSA DE PISAR",hold=2);J("A 4312 VECINOS.",10,keep=True,hold=40)
    J("COMO SE DECLARA?",hold=20);M_("SALTARIN.",hold=50);J("QUE PASE EL TESTIGO.",hold=16);s.hush()
    g=A(s,2,250,192,"go",walk="flip",voz="goomba",put=False);g.x,g.y=250,192;g.walk(184,1);g.say("FUE ESE. EL DEL BIG...",11,rate=2,hold=0)
    m.salta(184,180,-6,4);s.snd("sq1",4);g.put("gf",x=184,y=200);m.salta(212,192,-3,4,snd=0);m.flip=1;m.put("st");s.hush();s.wait(70)
    M_("PERDON. LA COSTUMBRE.",hold=60);J("HAY MAS TESTIGOS?",hold=30);M_("YA NO.",hold=50);J("EL JURADO DECLARA...",hold=10)
    for k in range(20):s.noise(0x32+k//4,3);s.wait(4)
    s.poke(0x400C,[0x30]);J("CULPABLE...",rate=3,hold=50);J("A LUIGI!",rate=0,hold=0);mazo(3);s.snd("sq2",0x40);s.wait(30);s.kill(2)
    l=A(s,3,2,192,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=2,192;l.walk(48,1.5);l.say("PERDON. HABIA ATASCO.",11,hold=26);l.say("QUE ME HE PERDIDO?",11,hold=40);s.hush();s.trombon();s.wait(10)
