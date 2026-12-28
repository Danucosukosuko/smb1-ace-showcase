"""El ascensor"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    c=C();c.pal(0,0,15,15,0).box(12,5,14,22,0x26).box(3,12,5,8,0x26).text(5,14,"PB")
    for x in range(3,13):c.mt(11,x,0x61)
    c.rect(24,5,2,22,0x26)
    s.scene("ascensor",[(0x0F,0x30,0x10,0x2D),(0x28,0x16,0x07)],[(0x16,0x27,0x18),None,(0x16,0x30,0x27),(0x1A,0x30,0x27)],c)
    m=A(s,0,56,160,"st",voz="mario");l=A(s,1,184,160,"st",pal=3,flip=1,voz="luigi")
    def bow(f):
        a,b=(112,128) if f else (128,112)
        s.obj(2,s.sh("bof"),a,144,pal=3,flip=f);s.obj(3,s.sh("bor"),b,152,pal=3,flip=f)
    bow(1);s.show();s.mute=True;s.snd("area",2);s.wait(50)
    B=lambda t,**k:s.say("bowser",t,9,**k);X=lambda a,t,**k:a.say(t,9,**k);piso=lambda n:(s.str(0x2000+5*32+14,txt(n)),s.snd("sq2",1))
    B("SUBE?",hold=26);X(m,"SUBO.",hold=40);s.hush();s.shake(6,2);piso("01");s.wait(110)
    X(m,"QUE CALOR.",hold=30);B("ES UN CASTILLO CON LAVA.",hold=50);s.hush();piso("02");s.wait(110)
    B("Y LA FAMILIA?",hold=30);X(m,"TENGO UN HERMANO.",hold=20);X(l,"SI! HOLA!",hold=20);X(m,"CREO.",rate=4,hold=50);s.hush();piso("03");s.wait(60)
    # el incidente
    s.callar();s.mute=False
    for k in range(9):s.tone(0,0x3C,95-k*3+k%2*14);s.noise(0x35,13);s.wait(5)
    for v in(8,4,0):s.poke(0x4000,[0x30|v]);s.noise(0x30|v,14);s.wait(4)
    s.wait(90);X(m,"YO NO HE SIDO.",hold=40);B("YO ECHO FUEGO. NO ESO.",hold=40);s.hush();s.wait(20);bow(0);s.snd("sq1",2);s.wait(40)
    B("HA SIDO EL DE VERDE.",hold=40);X(m,"SI. LUIGI.",hold=40);X(l,"AHORA SI ME VEIS?!",rate=0,hold=60);s.hush();piso("04");s.tone(1,0x84,1320);s.wait(30)
    X(m,"YO ME BAJO AQUI.",hold=20);B("Y YO.",hold=20);s.kill(0,2,3);s.snd("sq1",0x10);s.hush();s.wait(70);l.flip=0;l.put()
    X(l,"HA MERECIDO LA PENA.",rate=2,hold=40);s.hush();s.badum();s.wait(20)
