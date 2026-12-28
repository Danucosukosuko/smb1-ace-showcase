"""La Guardia Setil"""
from script_engine import *
def escena(s):
    c=C();c.pal(0,0,15,15,0)
    for x in range(16):c.mt(13,x,0x54);c.mt(14,x,0x54)
    for r,x,n in((2,3,1),(4,11,1),(1,20,1),(5,28,1),(3,30,1)):c.row(r,x,[0xAF])
    # senal de 30 y coche patrulla
    c.pal(8,1,9,2,3).box(16,2,4,4,0x26).text(17,3,"30").row(20,4,[0x9A]).row(21,4,[0x9A]).row(22,4,[0x9A]).row(23,4,[0x9A]).row(24,4,[0x9A]).row(25,4,[0x9A])
    c.pal(10,10,12,15,2).rect(21,23,2,5,0x26).rect(23,20,2,11,0x25).text(24,21,"SETIL",2).row(21,25,[0x27]).row(25,21,[0xCF,0x24,0x24,0x24,0x24,0x24,0x24,0xCF])
    s.scene("guardia",[(0x0F,0x30,0x10,0),(0x36,0x17,0x07),(0x30,0x1A,0x12),(0x21,0x16,0)],[(0x12,0x36,0x30),(0x16,0x12,0x0F),(0x1A,0x30,0x27),None],c)
    s.ruido();s.newmem();s.dpal=3;s.rowpal=dict(poli=0,sonic=3);nst,sy,sx=mos(MOS["stand"]);a,b=tuple(nst[:12]),tuple(nst[12:]);X=64;Y=208-29
    s1=s.obj(0,s.sh(a),X+sx,Y+sy);s.obj(1,s.sh(b),X+sx,Y+sy);co=A(s,2,150,184,"h1",("h1","h2"),pal=2,flip=1,voz="poli",put=False);co.x,co.y=150,184;s.sh("h1","h2");co.flip=1
    s.show();co.put(x=172,y=184)
    for k in range(3):s.tone(0,0xB8,740);s.col(0,0x02);s.wait(12);s.tone(0,0xB8,587);s.col(0,0x06);s.wait(12)
    s.poke(0x4000,[0x30]);s.col(0,0x0F);co.walk(120,1);co.flip=1;co.put();s.wait(10)
    P=lambda t,r=8,**k:co.say(t,r,**k);Z=lambda t,r=11,**k:s.say("sonic",t,r,rate=1,**k)
    P("ALTO! GUARDIA SETIL!",hold=40);P("SABE A CUANTO IBA?",hold=44);Z("NO. IBA MUY RAPIDO.",hold=60);P("A 480 EN ZONA DE 30.",hold=46)
    Z("ES QUE LLEGO TARDE",hold=4);Z("A 1991.",12,keep=True,hold=60);P("DOCUMENTACION DEL ERIZO.",hold=40);Z("SOLO LLEVO ANILLOS.",hold=6)
    cs=s.sh("co")
    for k in range(4):s.snd("sq2",1);s.obj(3+k,cs,X+4+k*4,Y+8,.4+k*.35,-3.2+k*.3,3,pal=2);s.wait(9)
    s.wait(40);s.kill(3,4,5,6);P("HA BEBIDO AGUA?",hold=36);Z("JAMAS. ME AHOGO.",hold=60);P("SOPLE AQUI.",hold=36);s.hush();s.wait(16)
    # sopla
    for v,p in((2,3),(6,5),(11,8),(15,10)):s.noise(0x30|v,p);s.wait(10)
    s.shake(6,3);co.fly(4.5,-1.5,-1,"h1");s.snd("sq1",8)
    for k in range(6):s.noise(0x3F,8+k%3);s.wait(6)
    for v in(11,7,3,0):s.noise(0x30|v,9);s.wait(8)
    s.kill(2);s.wait(50);Z("HE DADO POSITIVO?",hold=24);s.badum();s.hush()
    # y llega el dueno del juego
    s.kill(3,4,5,6);s.solo(a,b,"co");s.str(0x3F19,[0x16,0x27,0x18]);s.rowpal["mario"]=3;s.col(13,0x27)
    m=A(s,2,24,3,"st",("w1","w2"),pal=2,voz="mario",put=False);s.sh("st");s.sh("ju");m.x,m.y=24,3;m.put("ju",vy=3,g=5);y=3.;v=3.;n=0
    while y<112:y+=v;v=min(v+5/16,7.9);n+=1
    s.wait(n);m.put("st",x=24,y=112);s.snd("noise",1);s.shake(5,3);s.wait(16);m.say("ESTE ES MI JUEGO!",11,hold=36)
    m.salta(X+6,Y-14,-4,4);s.snd("sq1",4,"noise",1);m.put("ju",vy=-3,g=4,vx=-.75);s.obj(0,s.shp[a],X+sx,Y+sy,4,-5,4);s.obj(1,s.shp[b],X+sx,Y+sy,4,-5,4)
    for k in range(5):s.obj(3+k,cs,X+8,Y+8,-2+k,-4-k%3,4,pal=2)
    s.snd("sq2",1);s.shake(5,4)
    while 1:
        p=s.pos(2)
        if p is None or p[1]>=190:break
        s.wait(1)
    m.put("st",y=192);s.wait(40);s.kill(0,1,3,4,5,6,7);s.hush();s.wait(20);s.str(0x3F11,[0x30,0x27,0x19]);s.rowpal["luigi"]=3;s.col(13,0x2A)
    l=A(s,3,252,192,"st",("w1","w2"),pal=0,voz="luigi",put=False);l.x,l.y=252,192;l.walk(200,1.25);s.wait(8);l.say("HOLA! YO SOY LU",11,hold=0,hop=False)
