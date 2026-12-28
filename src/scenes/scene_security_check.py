"""Control de seguridad"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).rect(2,4,3,24,0x26).text(3,6," CONTROL DE TUBERIAS ")
    for x in(7,8,9,10):c.mt(9,x,0x61)
    c.pic(11,14,[[0x10,0x11]]).pic(12,14,[[0x14,0x15]]).pal(11,14,12,15,2)
    for x in range(16):c.mt(13,x,0x54,True)
    c.rect(20,21,6,1,0x26).rect(20,14,6,1,0x26)
    s.scene("control",[(0x0F,0x30,0x12,0x10),(0x36,0x17,0x07),(0x2A,0x1A,0x0A),(0x28,0x16,0x07)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c)
    k=A(s,0,184,184,"k1",pal=3,voz="poli");m=A(s,1,2,192,"st",("w1","w2"),voz="mario",put=False);m.x,m.y=2,192;s.sh("w1","w2");s.show();s.wait(20)
    G=lambda t,r=8,**q:k.say(t,r,**q);R=lambda t,r=11,**q:s.say(m,t,r,**q)
    def pita():
        m.walk(136,1.75)
        for q in range(3):s.tone(0,0xBA,1200);s.str(0x3F02,[0x16]);s.wait(9);s.poke(0x4000,[0x30]);s.str(0x3F02,[0x12]);s.wait(7)
    def atras():m.walk(64,2);m.flip=0;m.put();s.wait(8)
    pita();G("LAS MONEDAS.",hold=20);atras();co=s.sh("co")
    for q in range(12):s.obj(3+q%5,co,60+q%4*5,180,(-1,-.5,.5,1)[q%4],-3,4);s.snd("sq2",1);s.wait(9)
    s.wait(34);s.kill(3,4,5,6,7);pita();G("Y LA SETA?",hold=20);atras();u=A(s,3,64,176,"mu",pal=2);u.put(vx=-1.5,vy=-2,g=3);s.snd("sq2",2);R("ES PARA CONSUMO PROPIO.",hold=34,hop=False);s.kill(3)
    pita();G("Y ESO QUE PITA?",hold=26);R("EL BIGOTE. ES DE HIERRO.",hold=44);G("PASE.",hold=10);s.kill(0);m.walk(228,2);s.kill(1);s.snd("sq1",0x10);s.wait(20);k.put(x=184,y=184)
    s.hush();l=A(s,2,2,192,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=2,192;l.walk(136,1.25);s.wait(50);s.grillos(1)
    L=lambda t,**q:l.say(t,11,**q);L("NO PITO.",hold=44);G("NI PINTA.",hold=20);s.badum();s.wait(20);L("...",rate=8,hold=30,hop=False);s.hush()
