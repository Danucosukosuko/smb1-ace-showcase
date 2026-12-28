"""Soporte tecnico"""
from script_engine import *
def escena(s):
    c=C();c.pal(0,0,15,15,0)
    c.rect(2,15,16,2,0x26)
    for x in range(7):c.mt(8,x,0x54)
    for x in range(9,16):c.mt(8,x,0x61)
    c.pic(3,1,[[0xC0,0,0,0x51,0xC0]]).pic(7,0,[[0x02,0x03,0x04]]).pic(7,5,[[0x10,0x11]])
    for y in range(1,4):
        for x in range(9,16):c.mt(y,x,0x47)
    c.pic(6,10,[[0x61]]).pic(7,10,[[0x61]]);c.pal(3,1,3,5,1).pal(7,0,7,6,3);c.rect(4,20,3,10).text(5,21,"SOPORTE",0)
    s.scene("soporte",[(0x0F,0x30,0x2D,0x10),(0x17,0x07,0x0F),(0x35,0x16,0x06),(0x2A,0x1A,0x0A)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c)
    s.rowpal=dict(luigi=3,tele=0,toad=2);l=A(s,1,64,112,"st",("w1","w2"),pal=3,voz="luigi");to=A(s,2,200,104,"to",pal=2,voz="toad",put=False);s.sh("de");s.show();s.wait(26)
    def ring(n):
        for k in range(n):s.tone(0,0xA0,440);s.tone(1,0xA0,480);s.wait(44);s.poke(0x4000,[0x30]);s.poke(0x4004,[0x30]);s.wait(28)
    ring(2);T=lambda t,r=20,**k:s.say("tele",t,r,**k);L=lambda t,r=22,**k:l.say(t,r,**k)
    T("SOPORTE TECNICO DEL REINO.");T("SI ES MARIO - PULSE 1.",hold=34);T("SI ES LA PRINCESA - PULSE 2.",hold=34);T("SI ES LUIGI - CUELGUE.",hold=70)
    L("...",rate=7,hold=30,hop=False);L("SOY MARIO.",hold=50);T("SU VOZ SUENA VERDE.",hold=60);s.hush();s.wait(20)
    T("ES USTED EL NUMERO 1985",hold=6);T("EN LA COLA.",22,keep=True,hold=40);s.mute=True;s.snd("area",2);s.wait(60)
    T("SU LLAMADA ES IMPORTANTE.",hold=70);T("PARA USTED.",hold=90);s.hush();s.wait(60)
    s.lines=[];s.say("narr","TRES HORAS DESPUES...",20,hold=60,rate=3);l.put("de");s.wait(70);T("YA CASI ESTA.",hold=70);s.hush();s.wait(50)
    s.callar();s.mute=False;to.x,to.y=200,104;to.put(x=200,y=104);s.snd("sq2",0x20);l.put("st");l.hop();s.wait(14)
    D=lambda t,r=20,**k:to.say(t,r,**k)
    D("SOPORTE. DIGAME.");L("ME SALE TODO AZUL.");D("HA PROBADO A APAGARLO",hold=6);D("Y VOLVER A ENCENDERLO?",22,keep=True,hold=36,p=2)
    L("SI.",hold=40);D("Y A SER MARIO?",hold=70);L("...",rate=7,hold=44,hop=False)
    D("LO SIENTO MUCHO.",hold=30);D("SU TECNICO ESTA",hold=4);D("EN OTRO CASTILLO.",22,keep=True,hold=36,p=2)
    s.kill(2);s.snd("sq1",2);s.wait(20)
    for k in range(4):s.tone(0,0xBA,425);s.wait(12);s.poke(0x4000,[0x30]);s.wait(12)
    s.hush();s.badum();s.wait(20)
