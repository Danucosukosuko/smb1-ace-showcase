"""Concurso, telediario, huelga de goombas y persecucion"""
from script_engine import *
from scene_channel_zapping import prep,GR
def buzz(s):s.tone(0,0xB8,110);s.tone(1,0xB8,116);s.wait(26);s.poke(0x4000,[0x30]);s.poke(0x4004,[0x30])
def escena(s):
    if not s.on:prep(s);s.poke(0x7F0,EST)
    # ------------------------------------------------------------ concurso
    c=C();c.pal(0,0,15,15,0).rect(2,0,3,32,0x26).text(3,7," SABE O NO EXISTE ").pal(1,0,1,15,1)
    for x in range(16):c.mt(13,x,0x61)
    for x in(8,9,12,13):c.mt(12,x,0x61)
    c.text(27,18,"LUIGI").text(27,25,"GOOMBA").pal(13,8,13,15,2);z=s.canal(30,"concurso",[(0x02,0x30,0x12,0x28),(0x28,0x16,0x07),(0x30,0x12,0x0F),GR],[(0x0F,0x36,0x17),None,(0x16,0x30,0x27),(0x30,0x27,0x19)],c);next(z);s.sh("to","st");s.sh("go","co");next(z)
    to=A(s,0,40,184,"to",pal=2,voz="toad");l=A(s,1,136,176,"st",pal=3,voz="luigi",flip=1);g=A(s,2,200,176,"go",walk=None,voz="goomba")
    s.rowpal={};D=lambda t,r=8,**k:to.say(t,r,**k);s.snd("sq2",0x20);s.wait(24)
    D("POR UN MILLON DE MONEDAS.",hold=26);D("COMO SE LLAMA",hold=2);D("EL HERMANO DE MARIO?",10,keep=True,hold=6)
    for k in range(5):s.snd("sq2",0x10);s.wait(16)
    l.hop(-3,4);l.say("LUIGI! SOY YO!",14,x=12,rate=0,hold=26);buzz(s);D("INCORRECTO.",hold=30);g.say("NO TIENE.",14,x=20,hold=20)
    s.snd("sq2",0x40);D("CORRECTO!",rate=0,hold=0)
    cs=s.sh("co")
    for k in range(9):s.snd("sq2",1);s.obj(3+k%6,cs,(28+k*67)%236,4,0,1.5,3);s.wait(9)
    s.wait(50);l.say("PERO SI YO...",14,x=12,hold=0)
    # ------------------------------------------------------------ telediario
    c=C();c.pal(0,0,15,15,0).box(4,16,10,12,0x26,0x24).rect(20,0,4,32,0x26).rect(24,0,2,32,0x25).rect(26,0,4,32,0x27).pal(10,0,11,15,1).pal(12,0,14,15,1).text(22,3," SETA NOTICIAS ").pal(2,8,6,13,1)
    c.text(27,2,"LA SETA SUBE 1 UP EN BOLSA");z=s.canal(30,"telediario",[(0x01,0x30,0x12,0x28),(0x30,0x16,0x06),(0x30,0x12,0x0F),GR],[(0x0F,0x36,0x17),None,(0x16,0x30,0x27),(0x1A,0x30,0x27)],c);next(z);s.sh("k1");s.sh("go");next(z)
    k=A(s,0,56,140,"k1",pal=3,voz="tele",beh=1);gs=[A(s,2+i,144+i*20,72+(i%2)*4,"go") for i in range(3)];s.tone(0,0x84,880);s.wait(8);s.tone(0,0x84,1175);s.wait(24)
    K_=lambda t,r=15,**q:k.say(t,r,x=2,**q)
    K_("BUENAS NOCHES.",hold=20);K_("LUIGI DICE QUE EXISTE.",hold=34);K_("LA POLICIA LO NIEGA.",hold=44);K_("ULTIMA HORA...",hold=20);K_("HUELGA DE GOOMBAS.",hold=36);K_("CONECTAMOS EN DIRECTO.",hold=20)
    # ------------------------------------------------------------ huelga
    c=C();c.pal(0,0,15,15,2)
    for x in range(16):c.mt(13,x,0x54);c.mt(14,x,0x54)
    c.pic(12,0,[[0x03,0x04]]).pic(1,6,[[0x80,0x81,0x82],[0x83,0x84,0x85]]).rect(2,1,3,12,0x26).text(3,2,"EN DIRECTO").pal(1,0,2,6,3);c.mt(12,9,0x61);c.box(14,20,5,12,0x25).text(16,21,"BRAZOS YA!").row(19,26,[0x9A]).row(20,26,[0x9A]).row(21,26,[0x9A])
    z=s.canal(26,"huelga",[(0x22,0x29,0x1A,0x0F),(0x36,0x17,0x0F),(0x30,0x21,0x0F),(0x30,0x16,0x0F)],[(0x16,0x27,0x18),None,(0x0F,0x36,0x17),(0x30,0x27,0x19)],c);next(z);s.sh("go","st");s.sh("w1","w2");s.sh("ju");next(z)
    G=[A(s,1+i,(144,172,200,228)[i],192 if i else 176,"go",pal=2,voz="goomba") for i in range(4)];b=G[0]
    def coro(t):
        s.say("goomba",t,10,rate=0,hold=0,hop=False)
        for q in range(2):
            for x in G:s.vel(x.i,0,-1.5,4)
            s.wait(13)
            for x in G:s.vel(x.i)
            s.wait(5)
    s.wait(20);b.say("QUE QUEREMOS?",10,hold=6);coro("BRAZOS!");b.say("CUANDO LOS QUEREMOS?",10,hold=6);coro("AYER!");s.wait(20)
    b.say("40 AÑOS SIN COBRAR!",10,hold=30);b.say("Y NOS PISAN",9,hold=2);b.say("EN HORARIO LABORAL!",11,keep=True,hold=44);s.hush();s.wait(10)
    m=A(s,0,2,192,"st",("w1","w2"),voz="mario",put=False);m.x,m.y=2,192;m.walk(72,1);s.wait(10);m.say("HOLA CHICOS!",10,x=4,hold=30);s.hush();s.grillos(2);s.wait(10)
    b.say("ES EL.",10,x=18,rate=3,hold=30);s.hush();s.snd("sq2",2);m.hop(-3,4);s.wait(6)
    # persecucion
    s.mark("persecucion");s.kill(4);b.salta(136,192,-2,4,pose="go");s.paint(C(c.bytes()).rect(14,20,8,12).rect(24,18,2,2));s.mute=True;s.poke(0x23,[1]);s.snd("area",0x40);s.poke(0x24,[3]);W=s.sh("w1","w2");an=W[0]^W[1]
    def corre(a,x,v,d=0,**k):
        a.flip=int(v<0);a.put(a.walkp[0] if a.walkp else None,x=x,y=192,vx=v,an=an if a.walkp else 0x80);s.wait(d)
    x0=m.at()[0];corre(m,x0,-2.5,12);[corre(g,g.at()[0],-2.5) for g in G[:3]];s.wait(94);s.kill(0,1,2,3)
    for i in range(3):corre(G[i],2,3.25,9)
    s.wait(14);s.snd("sq2",0x40);corre(m,2,3.25,72);s.wait(24);s.kill(0,1,2,3)
    corre(m,250,-3.75,12)
    for i in range(3):corre(G[i],250,-3.75,8)
    s.wait(22);l=A(s,5,250,192,"st",("w1","w2"),pal=3,voz="luigi",put=False);corre(l,250,-2,0);s.say("luigi","ESPERADME!",10,hold=50,hop=False);s.wait(34);s.kill(0,1,2,3,5);s.poke(0x24,[7]);s.poke(0x23,[0]);s.wait(10)
