"""El juego dentro de la ventana; Mario se escapa y Luigi sale de la basura"""
from desktop_ui import *
from level_data import level;LEVEL=level()
def ventana(d,t="SUPER MARIO BROS"):
    c=d.copy();c.box(4,6,18,24);c.pal(2,3,10,14,2);c.text(5,8,t).row(5,26,[0x2A,0x29])
    for x in range(10):
        for y in range(7):
            k=LEVEL[20+x][5+y]
            if k:c.mt(3+y,4+x,k)
    return c
def escena(s):
    d,cur=desk(s);s.mark("ventana");mv(s,cur,32,140,30);clic(s);s.wait(5);clic(s);s.wait(16);w=ventana(d);s.paint(w);s.snd("area",1);mv(s,cur,150,206,40)
    m=A(s,1,66,128,"st",("w1","w2"),put=False,voz="mario");m.x=66;s.sh("ju");s.sh("st");m.put(x=66,y=128);m.walk(112);m.fly(0,-3.875,4,"ju");s.snd("sq1",0x80);s.wait(16)
    s.snd("sq2",1);s.str(0x2000+10*32+14,[0x57,0x59]);s.str(0x2000+11*32+14,[0x58,0x5A]);co=A(s,3,116,62,"co",pal=0);co.fly(0,-4.5,5);s.wait(15);m.put("st",x=112,y=128);s.wait(5);s.kill(3)
    g=A(s,2,180,128,"go",walk="flip",pal=2);g.put(vx=-.5,an=0x80);m.walk(126,.5);m.fly(1.25,-3.875,4,"ju");s.snd("sq1",0x80);s.wait(27);gx,_=g.at();g.put("gf",x=gx,y=136);m.fly(.6,-3,4,"ju");s.snd("sq1",4);s.wait(25);m.put("st",y=128);s.kill(2);s.wait(10)
    # sube a la tuberia y descubre que hay un borde
    m.walk(150,1.5);m.salta(200,96,-5.5,4);m.walk(214,1)
    for k in range(2):s.snd("sq1",2);s.wait(10);m.walk(207,1,turn=False);m.walk(214,1.5)
    s.snd("sq1",2);m.put("st");s.snd("area",0x80);s.wait(36);m.flip=1;m.put();s.wait(24);m.flip=0;m.put();s.wait(24)
    s.say("mario","ESTO ES UNA VENTANA?",7,x=8,hold=44);s.hush();s.wait(16)
    m.salta(150,192,-4,4,snd=1);s.wait(12);s.snd("sq2",0x40);m.say("LIBERTAD!",27,x=12,hold=20,bg=0x26,rate=0)
    # el raton le persigue por la barra de tareas
    def huye():
        yield 8
        yield from m.gsalta(116,192,-3.5,4)
        yield 6
        yield from m.gwalk(84,2)
        yield from m.gsalta(120,192,-4,4)
        yield 4
        yield from m.gwalk(70,2.5)
        yield from m.gsalta(38,192,-3.5,4)
    def caza():
        for x,y,n in((152,198,14),(118,196,30),(84,198,22),(122,196,34),(74,196,24),(44,196,34)):
            yield from cur.gmv(x,y,n)
            s.snd("sq2",0x10);yield 7
    s.par(huye(),caza());s.hush();s.wait(6);m.flip=0;s.snd("sq1",1);m.fly((24-38)/40,-7,3,"ju");s.wait(38);x,y=m.at();m.beh=1;m.put("ju",x=24,y=y,vy=1,g=4);s.wait(max(1,int(((96-y)*8)**.5)-3));s.kill(1);s.snd("sq1",0x10);s.wait(40)
    # basura -> Luigi
    s.mark("luigi");s.run(cur.gmv(44,92,30));clic(s);clic(s);s.wait(20);l=A(s,2,24,82,"st",("w1","w2"),pal=3,beh=1,voz="luigi",put=False);l.x,l.y=24,82;l.beh=1;l.put(x=24,y=82,vy=-.5);s.snd("sq1",0x10);s.wait(36);l.put(x=24,y=64);l.beh=0;l.put()
    s.wait(14);v=C(s.nt[0]);l.say("HOLA! SOY...",7,x=8,hold=0,rate=1);q=pop(v.copy(),10,8,18,{2:"ELIMINAR",3:"LUIGI.EXE?"},h=8);boton(q,15,10,"SI");boton(q,15,17,"CLARO");s.paint(q);ding(s);s.tildes(13,12,"         ?")
    s.wait(36);s.run(cur.gmv(98,126,24));s.wait(26);s.run(cur.gmv(150,126,20));s.wait(8);clic(s);s.hush();s.kill(*[i for i in s.O if i>11]);s.paint(v)
    l.put("de");s.snd("event",1);s.wait(26);l.fly(0,-4,3,"de");s.wait(70);s.kill(2);s.wait(14)
    q=pop(v.copy(),10,6,20,{2:"ESPACIO LIBERADO",4:"0 BYTES"},h=8);s.snd("event",0x80);s.paint(q);s.snd("sq2",0x40);s.wait(96);s.paint(v);s.wait(10);s.ven=v
