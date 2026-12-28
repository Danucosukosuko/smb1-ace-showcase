"""Escritorio compartido por varias escenas"""
import math
from script_engine import *
from scene_boot_sequence import mv,clic
BGP=[(0x11,0x39,0x2A,0x1A),(0x36,0x17,0x0F),(0x30,0x21,0x0F),(0x27,0x17,0x0F)]
SPP=[(0x16,0x27,0x18),None,(0x0F,0x30,0x17),(0x30,0x27,0x19)]
CL=[[0x80,0x81,0x82],[0x83,0x84,0x85]]
def escritorio():
    c=C();c.pal(0,0,15,15,2)
    hh=[max(0,min(4,int(round(2.2+1.6*math.sin((x-3)/5.2)+0.6*math.sin(x/2.3))))) for x in range(33)]
    for x in range(1,33):hh[x]=max(hh[x-1]-1,min(hh[x-1]+1,hh[x]))
    for r in range(4):
        lv=4-r;c.row(22+r,0,[0x26 if min(hh[x],hh[x+1])>=lv else 0x30 if hh[x+1]>=lv else 0x33 if hh[x]>=lv else 0x24 for x in range(32)])
    c.pal(11,0,12,15,0);c.rect(26,0,3,32,0x26).text(27,2," INICIO ").text(27,24," 13.37 ")
    c.pic(1,5,CL).pic(1,10,CL).pic(2,1,[[0x61]]).text(6,1,"MI PC").pic(5,1,[[0x12,0x13]]).text(12,1,"BASURA").pic(8,1,[[0xC0]]).text(18,1,"MARIO")
    return c
def pop(c,r,x,w,lines,h=None,x_=True):
    """Ventana emergente; lines: {desplazamiento de fila: texto}"""
    h=h or (max(lines)+3);h+=h&1;c.box(r,x,h,w);c.pal(r//2,x//2,(r+h-1)//2,(x+w-1)//2,2)
    if x_:c.row(r,x+w-2,[0x29])
    for k,t in lines.items():c.text(r+k,x+(w-len(t))//2,t)
    return c
def boton(c,r,x,t):return c.row(r,x,[0x26]+txt(t)+[0x26])
def ding(s,k=0):s.tone(0,0x84,880 if k%2 else 1175);s.tone(1,0x86,587)
def buzz(s):s.tone(0,0xB8,110);s.tone(1,0xB8,116);s.wait(24);s.poke(0x4000,[0x30]);s.poke(0x4004,[0x30])
def raton(s,x,y):return A(s,0,x,y,CUR)
def desk(s):
    """Escritorio limpio con el raton; si ya estamos en el, solo recoge lo que sobra"""
    if getattr(s,"dk",None):
        d,cur,shp,reg=s.dk;q=[i for i in list(s.O) if i]
        if q:s.kill(*q)
        s.lines=[];s.shp=dict(shp);s.reg=[list(r) for r in reg]
        if bytes(s.nt[0])!=d.bytes():s.paint(d)
        return d,cur
    d=escritorio();s.scene("escritorio",BGP,SPP,d);cur=raton(s,200,150);s.show();s.wait(30);s.dk=(d,cur,dict(s.shp),[list(r) for r in s.reg]);return d,cur
GWK=[[4,11,2,4],[4,219,194,-2],[4,86,66,6],[9,217,2,2],[5,86,66,7],[11,225,66,1],[-6,45,194,-1],[-6,45,130,7],[13,45,194,0],[1,210,2,2],[1,210,66,4],[5,210,194,3],[6,210,194,6]]
CLIPO=tuple(tuple(q) for q in mos(GWK)[0])
ART=""".#####.
#.....#
#ab.ab#
#cd.cd#
#.....#
#.#.#.#
#.#.#.#
#.#.#..
#.###..
#......
.####..""".split("\n")
def clipo(c,ojo="d",r=12,x=23):
    """Clip a base de bloques; los ojos miran a uno de los cuatro lados"""
    c.pal(r//2,x//2,(r+10)//2,(x+6)//2,2);k={"i":"c","d":"d","I":"a","D":"b","-":"","_":"ab"}[ojo]
    for y,l in enumerate(ART):
        for i,q in enumerate(l):
            if q=="#":c.row(r+y,x+i,[0x27])
            elif q in"abcd":c.row(r+y,x+i,[(0x24 if q in"ab" else 0x27) if ojo=="_" else 0x27 if q in k else 0x25])
    return c
