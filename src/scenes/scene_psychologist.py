"""El goomba en el psicologo"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).box(3,3,5,10).text(5,4,"DOCTOR").text(6,4,"LAKITU")
    for x in range(16):c.mt(13,x,0x61)
    for x in(9,10,11):c.mt(12,x,0x61)
    c.mt(11,12,0x61);c.mt(12,12,0x61)
    s.scene("psicologo",[(0x0C,0x30,0x27,0x10),(0x28,0x16,0x07)],[(0x16,0x27,0x18),None,(0x0F,0x36,0x17),(0x1A,0x30,0x27)],c)
    d=A(s,0,56,160,"la",pal=3,voz="tele");g=A(s,1,168,176,"go",pal=2,voz="goomba");s.sh("gf","ju");s.show();s.wait(30)
    D=lambda t,r=10,**k:d.say(t,r,**k);G=lambda t,r=13,**k:g.say(t,r,**k)
    D("CUENTEME.",hold=20);G("SIEMPRE ME PISAN.",hold=34);D("Y COMO SE SIENTE?",hold=20);G("PLANO.",rate=4,hold=60)
    D("QUIEN LE PISA?",hold=16);G("UN FONTANERO.",hold=30);D("Y NO ARREGLA NADA?",hold=16);G("JAMAS LE HE VISTO UN GRIFO.",hold=50)
    D("HA PROBADO A APARTARSE?",hold=30);s.hush();s.grillos(2);G("ESO SE PUEDE?",rate=3,hold=60);D("PRUEBE. AQUI ESTA A SALVO.",hold=30);s.hush()
    s.snd("area",2);g.put(vx=-.5,an=0x80);s.wait(44);x,y=g.at();g.put(x=x,y=y);s.wait(6);G("ME SIENTO LIBRE!",hold=20,hop=False)
    m=A(s,2,x,3,"ju",voz="mario",put=False);m.x,m.y=x,3;m.put("ju",x=x,y=3,vy=3,g=5);n=0;Y=3.;v=3.
    while Y<164:Y+=v;v=min(v+5/16,7.9);n+=1
    s.wait(n);g.put("gf",x=x,y=184);s.snd("event",0x80);s.snd("sq1",4);m.put("ju",x=x,y=168,vx=-1,vy=-3,g=4);s.wait(24);s.kill(2);m.put("st",x=x-24,y=192);s.hush();s.wait(50)
    D("SE ACABO EL TIEMPO.",hold=24);D("SON 99.98.",hold=20);s.badum();m.say("YO TENIA CITA A LAS CINCO.",13,hold=60);s.hush()
