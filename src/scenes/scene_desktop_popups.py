"""Escritorio: anuncios, cookies y captcha"""
from desktop_ui import *
def escena(s):
    d,cur=desk(s)
    mv(s,cur,34,140,50);s.wait(12)
    p1=pop(d.copy(),8,8,20,{2:"ENHORABUENA!",4:"ERES EL VISITANTE",5:"NUMERO 1000000"});s.paint(p1);ding(s);s.wait(80)
    mv(s,cur,212,66,40);s.wait(6);clic(s)
    p2=pop(d.copy(),4,8,24,{2:"SETAS SOLTERAS",3:"EN TU ZONA!"});s.paint(p2);ding(s,1);s.wait(10)
    mu=[A(s,1+k,76+k*152,49,"mu") for k in(0,1)];p3=pop(p2.copy(),14,8,18,{2:"TU PC TIENE",3:"1985 VIRUS!"});s.paint(p3);ding(s)
    for k in range(3):mu[0].hop();mu[1].hop()
    s.wait(20);mv(s,cur,228,34,30);s.wait(4);clic(s);s.kill(1,2)
    p4=pop(pop(d.copy(),14,8,18,{2:"TU PC TIENE",3:"1985 VIRUS!"}),4,6,22,{2:"HAS GANADO UN MOVIL",3:"DE 8 BITS!"});s.paint(p4);ding(s,1);s.wait(14)
    p5=pop(p4.copy(),18,4,20,{2:"ESTO NO ES UN VIRUS"});s.paint(p5);ding(s);s.wait(14);p6=pop(p5.copy(),10,18,12,{2:"ESTO SI"});s.paint(p6);ding(s,1);s.wait(44)
    for x,y,n in((170,146,9),(190,34,9),(212,82,9),(150,114,8),(200,40,8)):mv(s,cur,x,y,n);clic(s);ding(s,x//10)
    s.wait(16);p7=pop(p6.copy(),8,6,20,{2:"VALE...",4:"YA PARAMOS."});s.paint(p7);ding(s);s.wait(76);s.paint(d);s.snd("sq1",0x10);s.wait(50)
    p8=pop(d.copy(),8,6,20,{2:"UNA ULTIMA COSA."},h=6);s.paint(p8);ding(s,1);s.wait(64)
    # ---------------------------------------------- cookies
    s.mark("cookies");b=d.copy();pop(b,6,4,24,{3:"ESTA PRINCESA",5:"USA COOKIES."},h=14);boton(b,16,6,"ACEPTAR");w=b.copy();boton(b,16,16,"RECHAZAR")
    s.paint(b);pr=A(s,1,40,64,"pr",pal=3);s.col(0x1D,0x16,0x30,0x27);ding(s);s.wait(70)
    act=b
    for (x,y,n),(r,q) in(((150,136,36),(18,6)),((84,146,22),(12,17)),((158,102,14),(2,20)),((184,30,12),(24,3)),((60,186,12),(20,21))):
        mv(s,cur,x,y,n);nw=w.copy();boton(nw,r,q,"RECHAZAR")
        if r>=22:nw.pal(12,1,12,6,2)
        s.paint(nw);s.snd("sq1",0x80);act=nw;s.wait(5)
    s.wait(50);mv(s,cur,196,150,40);s.wait(60);mv(s,cur,90,134,70);s.wait(10);clic(s);s.kill(1);s.col(0x1D,0x30,0x27,0x19)
    g=pop(d.copy(),6,4,24,{2:"GRACIAS!"},h=14);s.paint(g);s.snd("sq2",0x40);s.wait(50);s.lines=[]
    s.say("pc","YA SABEMOS TODO DE TI.",11,x=5,hold=50,rate=1);s.say("pc","LO DE AYER TAMBIEN.",15,x=6,hold=80,rate=1,keep=True);s.lines=[]
    s.paint(d);s.wait(30)
    # ---------------------------------------------- captcha
    s.mark("captcha");c=d.copy();c.box(2,4,24,24);c.pal(1,2,12,13,2);c.text(3,6,"NO ERES UN ROBOT").row(3,22,[7]).text(5,6,"MARCA LAS TUBERIAS")
    cel=[[[0x10,0x11],[0x14,0x15]],[[0x81,0x82],[0x84,0x85]],[[0,0],[0x12,0x13]],[[0x88,0x88],[0x88,0x88]],[[0x45,0x45],[0x47,0x47]],[[0x0E,0xC2],[0x25,0xC2]],[[0x10,0x11],[0x14,0x15]],[[0,0x61],[0x61,0x61]],[[0,0],[0,0]]]
    XY=[]
    for k,g in enumerate(cel):r,x=4+k//3*3,4+k%3*3;c.pic(r,x,g);c.pal(r,x,r+1,x+1,2) if k==8 else None;XY.append((x*16+10,r*16+12))
    q=mtiles(0x10);c.p[11][11]=0;c.row(23,23,[q[0]])
    s.paint(c);s.tildes(3,22,"?");ding(s);s.wait(90);sh=s.sh("c1")
    for i,k in enumerate((0,2,6)):
        x,y=XY[k];mv(s,cur,x,y,26);s.wait(4);clic(s);s.snd("sq2",1);s.obj(2+i,sh,x-8,y-10,pal=0);s.wait(16)
    x,y=XY[8];mv(s,cur,x+6,y+6,34);s.wait(30)
    s.kill(*range(12,16));s.str(0x20A6,txt("                  "));s.say("mario","Y ESE TROCITO CUENTA?",5,x=6,hold=20)
    for a,n in((XY[7],20),(XY[8],20),(XY[7],14),(XY[8],14),(XY[7],9),(XY[8],9)):mv(s,cur,a[0]+6,a[1]+6,n);s.wait(8)
    s.wait(40);clic(s);s.wait(16);buzz(s);s.hush();s.kill(2,3,4)
    e=c.copy();pop(e,10,4,24,{2:"INCORRECTO.",4:"ERES UN ROBOT."},h=8);s.paint(e);s.wait(90);s.say("clipo","BIP.",20,x=22,hold=70,rate=3,p=2);s.lines=[];s.paint(d);s.wait(30)
