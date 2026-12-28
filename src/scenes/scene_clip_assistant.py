"""Clipo, el clip que nadie ha pedido"""
from desktop_ui import *
def escena(s):
    d,cur=desk(s);s.mark("clipo");s.wait(20);mv(s,cur,40,110,40);X=3
    b=clipo(d.copy(),"i");s.paint(b);s.snd("sq2",4);s.wait(40);g=b.copy();pop(g,8,2,20,{},h=12,x_=False);s.paint(g);s.wait(8)
    def ojos(o):nonlocal g;g=clipo(C(s.nt[0]),o);s.paint(g)
    def parp():ojos("_");s.wait(7);ojos("i")
    L=lambda t,r=10,k=False,h=34,**q:s.say("clipo",t,r,x=X,keep=k,hold=h,rate=1,**q)
    L("HOLA! SOY CLIPO!");parp();s.wait(24)
    L("PARECE QUE QUIERES",h=0);L("SALVAR A UNA",12,True,0);L("PRINCESA.",14,True,50);ojos("d");s.wait(26);ojos("i");L("ELLA NO QUIERE.",h=60);parp()
    L("TE AYUDO A",h=0);L("SUPERARLO?",12,True,10);q=C(s.nt[0]);boton(q,16,4,"SI");boton(q,16,14,"NO");s.paint(q);s.wait(24)
    mv(s,cur,130,134,40);s.wait(8);clic(s);s.wait(16);s.hush();q=C(s.nt[0]);q.rect(16,3,1,18);s.paint(q);L("HE ENTENDIDO SI.",h=56);parp()
    L("CONSEJO 1.",h=6);L("NO TE MUERAS.",12,True,46);L("CONSEJO 2.",h=6);L("VER CONSEJO 1.",12,True,46);L("CONSEJO 3.",h=6);L("NO SEAS LUIGI.",12,True,50)
    s.hush();mv(s,cur,204,120,26);ojos("d");s.wait(10);clic(s);L("EH! QUE HACES?",h=20)
    # se lo lleva a la basura en version sprite
    s.hush();s.paint(d);s.lines=[];k=A(s,1,196,112,CLIPO);s.snd("sq1",0x80);s.wait(14)
    n=74;vx,vy=(22-196)/n,(52-112)/n;t0=s.t;cur.put(vx=vx,vy=vy);k.put(vx=vx,vy=vy);s.say("clipo","SUELTA! SOY RECICLABLE!",4,x=8,hold=0,rate=1);s.hard|={t for t in s.g if t>t0};s.until(t0+n);cur.put();k.put()
    s.wait(16);clic(s);k.beh=1;k.put(x=22,y=52,vy=.5,g=3);s.wait(16);s.kill(1);s.snd("sq1",0x10);s.hush();s.wait(30);s.str(0x2181,txt("LLENA "));s.wait(24)
    s.say("clipo","HACE FRIO AQUI...",14,x=1,hold=60,rate=1);s.hush()
