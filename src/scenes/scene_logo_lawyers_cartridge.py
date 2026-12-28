"""SEGA, los abogados y soplar el cartucho"""
from script_engine import *
def escena(s):
    if s.on:s.callar()
    s.mute=False;L0=big(C(),9,None,"SEGA",0x27);L1=big(C(),9,None,"SETA",0x27);s.scene("sega",[(0x30,0x0F,0x16,0x12)]*4,[(0x16,0x30,0x27),(0x0F,0x30,0x0F),None,None],L0);s.show();s.wait(10)
    def ac(a,b,c,v):s.tone(0,v,a);s.tone(1,v,b);s.tone(2,0xFF,c,0)
    def fin():s.poke(0x4000,[0xB0]);s.poke(0x4004,[0xB0]);s.poke(0x4008,[0x80])
    ac(392,330,196,0xBA);s.wait(38);ac(330,262,131,0xBA);s.wait(60);ac(330,262,131,0xB4);s.wait(12);fin();s.wait(44)
    s.say("mudo","LOS ABOGADOS DE NINTENDO",18,rate=0,hold=0);s.say("mudo","SE HAN UNIDO A LA PARTIDA.",20,rate=0,keep=True,hold=0);s.snd("sq2",0x10);s.wait(8);s.snd("sq2",0x10);s.wait(90);s.hush()
    for k,n in enumerate((26,5,18,5,9,5,5,4)):s.paint(L0 if k%2 else L1);s.snd("sq1",2);s.wait(n)
    s.paint(L1);s.wait(20);mu=[A(s,k,60+k*44,2,"mu") for k in range(4)]
    for k,m in enumerate(mu):m.put(vy=1+k*.3,g=1)
    ac(392,330,196,0xBA);s.wait(38);ac(311,247,123,0xBA);s.wait(60);fin();s.wait(20);s.say("mudo","ASI MEJOR.",18,hold=60);s.hush()
    # ------------------------------------------------------------ cartucho
    s.scene("cartucho",[(0x0F,0x30,0x10,0)]*4,[None]*4,C());s.ruido(0xFF,0);s.newmem();s.show()
    PS=([0x0F,0x16,0x28,0x30,0x0F,0x2A,0x12,0x24,0x0F,0x30,0x05,0x1C,0x0F,0x27,0x11,0x3A],[0x21,0x0F,0x16,0x30,0x21,0x07,0x2A,0x28,0x21,0x30,0x14,0x02,0x21,0x36,0x17,0x0F],[0x05,0x30,0x0F,0x21,0x05,0x28,0x1A,0x0F,0x05,0x24,0x30,0x12,0x05,0x0F,0x27,0x2C])
    def basura(k,n,f):
        s.str(0x3F00,PS[k]);s.flip(1);s.poke(0x4E,[k*70+5]);s.tone(0,0x36,f);s.tone(1,0x35,f*1.03);s.wait(n)
        for q in range(2):s.poke(0x1C,[0]);s.wait(12);s.poke(0x1C,[0x1E]);s.wait(12)
        s.poke(0x4000,[0x30]);s.poke(0x4004,[0x30]);s.poke(0x4E,[0]);s.flip(0);s.str(0x3F00,[0x0F,0x30,0x10,0]);s.wait(16)
    def sopla(n):
        s.say("mudo","F"*min(28,6+2*n),14,x=4,rate=1,wait=False,hold=0)
        for v,p in((3,5),(8,8)):s.noise(0x30|v,p);s.wait(5)
        for k in range(n):s.noise(0x3D+k%2,9+k%3);s.wait(6)
        for v in(8,3,0):s.noise(0x30|v,10);s.wait(5)
        s.hush();s.wait(8);s.snd("sq1",2);s.wait(14)
    N=lambda t,rate=1,**k:s.say("narr",t,14,rate=rate,**k)
    basura(0,60,622);N("SOPLA EL CARTUCHO.",hold=24);s.hush();sopla(4);basura(1,26,466);N("MAS FUERTE.",hold=20);s.hush();sopla(10);basura(2,26,740)
    N("SIN ESCUPIR.",hold=34);s.hush();sopla(5);N("AHORA PONLO TORCIDO.",hold=24);s.hush();s.snd("sq1",2,"noise",1);s.wait(40);s.snd("sq2",0x40);N("PERFECTO. NO LO TOQUES.",hold=60);s.hush();basura(0,40,622);N("QUE NO LO TOQUES!",rate=0,hold=60)
