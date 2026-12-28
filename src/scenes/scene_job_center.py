"""Oficina de empleo"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).box(2,6,5,21,0x26).text(4,8,"OFICINA DE EMPLEO")
    for x in range(16):c.mt(13,x,0x54)
    for x in(9,10):c.mt(12,x,0x61)
    s.scene("empleo",[(0x0C,0x30,0x10,0x2D),(0x36,0x17,0x07)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c)
    k=A(s,0,184,184,"k1",pal=3,voz="poli");l=A(s,1,2,192,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=2,192;s.sh("w1","w2");s.show();l.walk(120,1.5);s.wait(10)
    K_=lambda t,r=9,**q:k.say(t,r,**q);L=lambda t,**q:l.say(t,12,**q)
    K_("SIGUIENTE. NOMBRE?",hold=20);L("LUIGI.",hold=30);K_("CON V?",hold=40);L("CON LUIGI.",hold=40);K_("PROFESION?",hold=16);L("HERMANO.",hold=50)
    K_("IDIOMAS?",hold=16);L("WAHOO. NIVEL MEDIO.",hold=50);K_("A VER QUE HAY...",hold=20);s.hush()
    for q in range(14):s.noise(1,4+q%3);s.wait(5)
    s.snd("sq2",0x20);K_("VACANTE DE LUIGI.",hold=40);L("ESE SOY YO!",rate=0,hold=16);l.hop(-3,4);l.hop(-3,4);K_("PIDEN EXPERIENCIA.",hold=20);L("40 AÑOS SIENDOLO!",hold=30)
    K_("LO SIENTO. YA ESTA DADA.",hold=30);L("A QUIEN?",hold=20);s.hush();s.wait(20)
    m=A(s,2,250,192,"st",("w1","w2"),pal=3,flip=1,voz="mario",put=False);m.x,m.y=250,192;m.walk(216,1);m.say("HOLA. SOY LUIGI.",12,hold=70);K_("BIENVENIDO!",hold=20);s.snd("sq2",0x40);s.wait(30);l.put("de");s.wait(60);s.hush()
