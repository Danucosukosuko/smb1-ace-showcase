"""Escena poscreditos y final"""
from script_engine import *
def escena(s):
    s.mute=False
    if s.on:s.callar()
    s.scene("poscreditos",[(0x0F,0x30,0x10,0)]*4,[None]*4,C());s.show();s.say("narr","ESCENA POSCREDITOS",13,rate=1,hold=30);s.say("narr","AHORA SON OBLIGATORIAS.",15,rate=1,keep=True,hold=70);s.lines=[]
    c=C();c.rect(4,0,3,32,0x47).rect(22,0,8,32,0x47).pal(2,0,2,15,1).pal(3,0,3,15,0).pal(11,0,14,15,1);c.text(2,3,"LUIGI").text(2,18,"WORLD").text(2,25,"TIME").text(3,3,"000000").text(3,19,"8-4")
    c.text(2,3,"MARIO").text(3,3,"999950")
    s.scene("castillo2",[(0x0F,0x30,0x10,0),(0x30,0x10,0),(0x27,0x16,0x07),(0x2A,0x1A,0x0A)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x1A,0x30,0x27)],c)
    s.rowpal=dict(princesa=0,mario=2,luigi=3,bowser=2);pr=A(s,1,120,152,"pr",pal=2,voz="princesa");F="bof";R="bor";s.sh(F);s.sh(R);s.sh("st");s.sh("w1","w2");s.sh("ju");s.show();s.wait(50)
    P=lambda t,**k:pr.say(t,9,**k);P("YA SE HA IDO?",hold=30)
    # Bowser son dos piezas que se mueven juntas
    def bow(x,y,vx=0,vy=0,g=0):s.obj(2,s.sh(F),x,y,vx,vy,g,pal=3,flip=1);s.obj(3,s.sh(R),x+16,y+8,vx,vy,g,pal=3,flip=1)
    s.obj(2,s.sh(F),238,144,-.5,pal=3,flip=1);s.wait(30);x=238-15;s.obj(3,s.sh(R),x+16,152,-.5,pal=3,flip=1);n=(x-168)*2;s.wait(n);bow(168,144);s.wait(12)
    s.say("bowser","SI - CARIÑO.",11,x=18,hold=40);P("HAS FREGADO?",hold=50);s.say("bowser","...",11,x=21,rate=15,hold=50)
    P("VETE DE AQUÍ!",rate=0,hold=0,hop=False);s.snd("sq2",8,"noise",1);s.flash([0x16,0x0F,0x16,0x0F]);bow(168,144,4,-6,5);s.snd("sq2",0x80);s.shake(10,6);s.wait(50);s.kill(2,3);s.hush();s.wait(50)
    s.str(0x3F1D,[0x30,0x27,0x19]);l=A(s,3,2,160,"st",("w1","w2"),pal=3,voz="luigi",put=False);l.x,l.y=2,160;l.walk(56,.75);s.wait(16)
    I=lambda t,**k:l.say(t,11,**k);I("HOLA. SOY LUIGI...",hold=40);P("TU FRIEGAS?",hold=44);I("SI!",rate=0,hold=30);l.hop();s.wait(10);s.hush();s.wait(40);P("PASA.",hold=30);s.hush();l.walk(96,1);s.wait(10)
    s.mute=True;s.snd("event",4);s.str(0x2000+2*32+3,txt("LUIGI"));s.str(0x2000+3*32+3,txt("999999"));s.solo("st","w1","w2","pr","ju");co=s.sh("co");P("GRACIAS LUIGI!",hold=0)
    for k in range(8):s.obj(4+k%5,co,(40+k*53)%240,60,0,1,2,pal=0);l.hop(-2,4);s.wait(3)
    s.wait(60);s.callar();s.mute=False;s.kill(4,5,6,7,8);m=A(s,0,2,160,"st",("w1","w2"),voz="mario",put=False);m.x,m.y=2,160;m.walk(36,1);s.wait(10);m.say("Y MI BESO?",11,x=2,hold=44)
    s.say("princesa","VETE DE AQUÍ!",9,rate=0,hold=0);s.snd("sq2",8,"noise",1);s.flash([0x16,0x0F,0x16,0x0F],2);m.fly(-2,-6,5,"ju");s.snd("sq2",0x80);s.shake(8,5);s.wait(70);s.lines=[]
    c=big(C(),6,None,"FIN",0x25);c.pal(0,0,15,15,0).text(14,None,"HECHO SOLO CON 2 MANDOS").text(17,None,"PUERTA DEL 1-2").text(19,None,"MIKOLA LYSENKO",1).text(24,None,"PULSA START")
    s.scene("fin",[(0x0F,0x30,0x10,0),(0x28,0,0)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c);s.sh("st");l=A(s,1,106,184-60,"st",pal=3) if 0 else None;s.show();s.wait(10)
    ck,_=asm(".org $0100\n LDA $1A\n AND #$10\n BEQ r\n JMP $8000\nr: RTS");a=s.alloc(len(ck));s.poke(a,[ck[k] for k in sorted(ck)]);s.wait(2);s.fin=(a,)
def cierre(s):
    """Lo ultimo: deja de leer ordenes y Start vuelve al juego de verdad"""
    a,=s.fin;s.poke(kl["hook2"],[0x20,a&255,a>>8]);s.t+=2;s.poke(kl["run"],[0x4C,kl["done"]&255,kl["done"]>>8]);s.t+=1
