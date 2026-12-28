"""Caja de autoservicio"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).box(2,1,10,30,0x26).text(2,8," AUTOSERVICIO ")
    for x in range(16):c.mt(13,x,0x61)
    for x in(6,7,8,9):c.mt(12,x,0x61)
    s.scene("autoservicio",[(0x0F,0x30,0x1A,0x10),(0x28,0x16,0x07)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c)
    m=A(s,0,64,192,"st",voz="mario");u=A(s,1,104,176,"mu",pal=2);s.show();s.wait(30)
    T=lambda t,r=5,**k:s.say("tele",t,r,rate=1,**k);M_=lambda t,**k:m.say(t,15,**k)
    T("PASE EL ARTICULO.",hold=24);s.run(u.gmv(136,176,30));s.tone(0,0x84,1900);s.wait(20);T("SETA. 99.98.",hold=30)
    T("DEPOSITELA EN LA BOLSA.",hold=10);u.salta(184,192,-3,4,pose="mu",snd=1);s.wait(20);s.hush()
    l=A(s,2,250,192,"st",("w1","w2"),pal=3,flip=1,voz="luigi",put=False);l.x,l.y=250,192;l.walk(208,1.5);l.hop();s.wait(10)
    for k in range(3):s.tone(0,0xBA,330);s.wait(10);s.poke(0x4000,[0x30]);s.wait(8)
    T("ELEMENTO INESPERADO",hold=2);T("EN LA ZONA DE EMBOLSADO.",7,keep=True,hold=60)
    l.say("HOLA!",15,x=22,hold=30);T("RETIRE EL ELEMENTO.",hold=40);l.say("SOY SU HERMANO.",15,x=16,hold=40);T("ARTICULO NO RECONOCIDO.",hold=50)
    M_("NO ES MIO.",hold=50);T("BUSCANDO PRECIO...",hold=90);s.snd("sq2",0x20);T("OFERTA! LUIGI GRATIS",hold=2);T("POR LA COMPRA DE UNA SETA.",7,keep=True,hold=50)
    M_("Y SIN LUIGI?",hold=50);T("SIN LUIGI - 5 MAS.",hold=40);M_("LOS PAGO.",rate=0,hold=10);s.snd("sq2",1);s.wait(20);s.badum();l.put("de");s.wait(50);s.hush()
