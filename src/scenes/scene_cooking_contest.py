"""Masterseta"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).rect(2,0,3,32,0x26).text(3,10," MASTERSETA ").pic(11,7,[[0x10,0x11]]).pic(12,7,[[0x14,0x15]])
    c.pal(11,7,12,8,2)
    for x in range(16):c.mt(13,x,0x61)
    s.scene("masterseta",[(0x0F,0x30,0x16,0x28),(0x28,0x16,0x07),(0x2A,0x1A,0x0A)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c)
    to=A(s,0,72,184,"to",pal=2,voz="toad");m=A(s,1,184,192,"st",flip=1,voz="mario");s.sh("mu","ju");s.show();s.wait(30)
    T=lambda t,r=8,**k:to.say(t,r,**k);M_=lambda t,r=8,**k:m.say(t,r,**k)
    T("HOY - SOPA DE SETAS.",hold=30);T("SE ECHA UNA SETA...",hold=0);u=A(s,2,120,40,"mu",pal=2);u.put(vy=1,g=2);s.wait(40);s.kill(2);s.snd("sq1",0x10);s.wait(26)
    T("ESPERA.",rate=3,hold=30);T("ESE ERA MI PRIMO.",rate=3,hold=20);s.hush();s.trombon()
    m.walk(148,1);s.wait(10);s.sh("bst")
    for k in range(3):m.put("bst",y=176);s.wait(5);m.put("st",y=192);s.wait(5)
    m.put("bst",y=176);s.snd("sq2",0x20);s.wait(50);M_("LE FALTA SAL.",hold=50,hop=False)
    T("ERA PADRE DE FAMILIA!",hold=40);M_("Y DE SEGUNDO?",hold=50,hop=False);T("...",rate=9,hold=30,hop=False)
    T("MAÑANA - TARTA DE LUIGI.",hold=30);l=A(s,3,2,192,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=2,192;l.walk(32,1.25);l.say("POR FIN SALGO EN ALGO!",10,hold=50);s.hush();s.badum();s.wait(20)
