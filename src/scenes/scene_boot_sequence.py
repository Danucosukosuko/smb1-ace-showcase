"""BIOS, arranque de XP, usuarios y bienvenida"""
from script_engine import *
def escena(s):
    # -------------------------------------------------- BIOS
    c=C();c.pal(0,0,14,15,0);c.text(2,1,"~ SETA BIOS V1.985",1);t3="@ 1985 CHAMPIÑONES REUNIDOS";c.text(3,1,t3)
    s.scene("bios",[(0x0F,0x10,0x00,0x30),(0x28,0x16,0x30),(0x16,0,0),(0x2A,0,0)],[None]*4,c);s.show();s.tildes(3,1,t3);s.tone(0,0x82,1000);s.wait(40)
    D=lambda r,t,**k:s.say("dos",t,r,1,keep=True,**k)
    D(5,"PROCESADOR ... RICOH 1.79 MHZ",rate=0,hold=14);D(6,"MEMORIA ...... 0000 BYTES",rate=0,hold=8)
    for k in range(1,9):s.str(0x20D0,txt("%04d"%(k*256)));s.snd("sq2",0x10);s.wait(5)
    s.wait(16);D(7,"               SOBRA LA MITAD.",rate=0,hold=40,v=0)
    D(9,"DISCO DURO ... NO",rate=0,hold=22);D(10,"DISCO BLANDO . TAMPOCO",rate=0,hold=22);D(11,"CARTUCHO ..... SIN SOPLAR",rate=0,hold=30);D(12,"TECLADO ...... ",rate=0,hold=60);s.say("dos","NO HAY",12,16,keep=True,rate=0,hold=26,p=2)
    s.tone(0,0xB8,220);s.wait(14);s.poke(0x4000,[0x30])
    D(15,"ERROR - NO HAY TECLADO.",hold=20);D(17,"PULSE F1 PARA CONTINUAR.",hold=0);s.blink(18,1,5)
    D(19,"HE DICHO F1.",rate=3,hold=0);s.blink(20,1,4);D(21,"...",rate=7,hold=50)
    D(23,"AH - CLARO. QUE NO HAY.",hold=60);D(25,"BUENO - YA LO PULSO YO.",hold=40);s.tone(0,0x82,1000);s.wait(20)
    # -------------------------------------------------- arranque
    s.lines=[];c=C()
    for y0,cc in((6,(0x26,0x27)),(10,(0x26,0x27))):
        for k,os in enumerate(((1,0,0,0),(1,1,1,0))):
            for x,o in enumerate(os):
                for y in range(3):c.row(y0+o+y,11+x+k*5,[cc[k]])
    c.text(16,11,"MICROSOFT").text(18,11,"WINDOWS XP").pal(5,0,6,15,1).pal(3,0,4,7,0).pal(3,8,4,15,0).pal(9,9,9,10,2)
    # cuatro colores: arriba rojo/verde (pal 0), abajo azul/amarillo (pal 1)
    c.rect(20,10,1,12,0x99).rect(22,10,1,12,0x99).row(21,9,[0x9A]).row(21,22,[0x9A]).pal(10,4,11,11,3)
    s.scene("xp",[(0x0F,0x30,0x16,0x2A),(0x30,0x12,0x28),(0x27,0x27,0x27),(0x10,0x02,0x21)],None,c)
    bar,_=asm(""".org $0100
 LDA $21
 AND #7
 BNE e
 LDA #$22
 STA $2006
 LDA #$AA
 STA $2006
 LDX #0
l: TXA
 SEC
 SBC $2A
 CMP #3
 LDA #$24
 BCS n
 LDA #$40
n: STA $2007
 INX
 CPX #12
 BNE l
 INC $2A
 LDA $2A
 CMP #12
 BNE e
 LDA #$FD
 STA $2A
e: JMP $%04X"""%kl["tw"])
    b=[bar[a] for a in sorted(bar)];a=s.data(b);assert a==0x100;s.poke(0x2A,[0xFD]);s.show();s.poke(kl["hook1"]+1,[0,1]);s.extra=430;s.wait(50)
    def disco(n=3):
        for k in range(n):s.noise(1,5+k%3*3);s.wait(5)
    for t,hh in(("CARGANDO SETAS...",36),("DESATASCANDO TUBERIAS...",32),("ESCONDIENDO A LUIGI...",46),("BUSCANDO LA PRINCESA...",22),("NO QUIERE.",44)):
        disco();s.say("mudo",t,25,hold=hh)
        if t[0]=="N":s.snd("sq1",2);s.wait(20)
        elif t[0]=="D":s.snd("sq1",0x10);s.wait(10)
    for t,hh in(("FALTAN 2 MINUTOS",44),("FALTAN 14 HORAS",40),("FALTAN 5 SEGUNDOS",40),("FALTAN 3 SIGLOS",74),("BUENO - PASA.",50)):s.snd("sq2",0x10);s.say("mudo",t,25,hold=hh,rate=0)
    s.snd("sq2",1);s.wait(20)
    s.wait(4);s.poke(kl["hook1"]+1,[kl["tw"]&255,kl["tw"]>>8]);s.extra=0;s.wait(2)
    # -------------------------------------------------- usuarios
    s.lines=[];c=C();c.rect(0,0,4,32,0x26).rect(4,0,1,32,0x27).rect(25,0,1,32,0x27).rect(26,0,4,32,0x26).rect(7,14,16,1,0x9A)
    c.text(13,1,"ELIGE TU").text(15,1,"USUARIO");c.box(8,16,4,4,0x27).text(8,21,"MARIO").text(10,21,"FONTANERO");c.box(17,16,4,4,0x27).text(17,21,"LUIGI").text(19,21,"SUSPENDIDO")
    c.pal(4,8,5,15,0)
    s.scene("usuarios",[(0x11,0x30,0x02,0x21)],[(0x16,0x27,0x18),None,(0x0F,0x30,0x16),(0x30,0x27,0x19)],c)
    m=A(s,1,136,72,"st",("w1","w2"),voz="mario");l=A(s,2,136,144,"st",("w1","w2"),pal=3,voz="luigi")
    cur=A(s,0,60,190,CUR,pal=0);s.sh("ju");s.show();s.wait(30)
    mv(s,cur,150,176,34);s.wait(8);clic(s);s.snd("sq1",2);s.wait(10);s.say("luigi","SI! YO! YO!",22,x=17,hold=8,hop=False);l.hop();l.hop();s.wait(20)
    clic(s);s.snd("sq1",2);s.wait(14);s.str(0x2275,txt("POR VERDE "));s.wait(80)
    s.hush();mv(s,cur,152,104,44);s.wait(4);clic(s);s.wait(6);m.hop();s.say("luigi","SIEMPRE IGUAL...",22,x=15,hold=60,rate=3,hop=False)
    # -------------------------------------------------- bienvenido
    s.lines=[];c=C();c.rect(0,0,5,32,0x26).rect(5,0,1,32,0x27).rect(24,0,1,32,0x27).rect(25,0,5,32,0x26).text(14,None,"BIENVENIDO")
    s.scene("bienvenido",[(0x11,0x30,0x02,0x21)],None,c);s.show()
    for f,d in((1244.5,14),(622.3,14),(932.3,14),(830.6,26),(1244.5,14),(932.3,40)):
        s.tone(0,0x86,f);s.tone(1,0x47,f/2);s.tone(2,0x7F,f/8 if f/8>60 else f/4,0x18);s.wait(d)
    s.poke(0x4008,[0x80]);s.say("mudo","NO TOQUES NADA.",17,hold=70)
def mv(s,cur,x,y,n):
    """Lleva el raton a (x,y) en n frames"""
    x0,y0=cur.at();cur.put(vx=(x-x0)/n,vy=(y-y0)/n);s.wait(n);cur.put(x=x,y=y)
def clic(s):s.snd("sq2",0x10);s.wait(6)
