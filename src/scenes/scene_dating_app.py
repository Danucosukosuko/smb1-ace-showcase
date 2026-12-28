"""Setinder"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).rect(2,0,3,32,0x26).text(3,11," SETINDER ").box(6,3,13,26)
    for x in range(16):c.mt(13,x,0x61)
    s.scene("setinder",[(0x0F,0x30,0x15,0x10),(0x28,0x16,0x07),(0x2A,0x1A,0x0A)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x1A,0x30,0x27)],c)
    p=A(s,0,40,184,"pr",pal=2,voz="princesa");s.sh("st");s.show();s.wait(30)
    P=lambda t,**k:p.say(t,21,keep=True,**k);F=lambda t,r,**k:s.say("tele",t,r,rate=1,**k)
    def ficha(sh,pal,nom,bio,resp,h=16):
        s.hush();s.snd("sq2",0x10)
        a=A(s,1,120,88-h,sh,pal=pal) if sh else None
        F(nom,12,hold=8);F(bio,15,keep=True,hold=36);P(resp,hold=34)
        if a:a.fly(-4,0);s.snd("sq1",2);s.wait(32);s.kill(1);s.solo("pr")
    ficha("st",0,"MARIO. 40 AÑOS.","ME GUSTAN LOS TUBOS.","OTRA VEZ ESTE...")
    ficha("la",3,"LAKITU. CON PISO.","EL PISO ES UNA NUBE.","ESTE NO TOCA SUELO.",24)
    ficha(None,0,"LUIGI.","PERFIL NO ENCONTRADO.","SIGUIENTE.")
    s.hush();s.snd("sq2",0x10);g=A(s,1,120,72,"go",pal=0,voz="goomba");F("GOOMBA. SOLTERO.",12,hold=8);F("SIN BRAZOS. CON AMOR.",15,keep=True,hold=50)
    P("...",rate=10,hold=30,hop=False);s.hush();P("ES EL.",rate=4,hold=30);s.hush()
    s.snd("sq2",0x40);F("ES UN MATCH!",12,hold=0);f=s.sh("fl")
    for k in range(8):s.obj(2+k%5,f,(24+k*61)%230,20,0,1.5,2,pal=2);s.wait(10)
    s.wait(50);F("ESTA ESCRIBIENDO...",12,hold=150);F("SIGUE ESCRIBIENDO...",12,hold=120);s.hush();s.wait(16)
    P("CLARO. SIN BRAZOS.",hold=20);s.badum();s.wait(30);s.lines=[]
