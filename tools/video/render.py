import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import numpy as np,json,sys,subprocess
S="";a=sys.argv
R0=int(a[1]);R1=int(a[2]);SAL=a[3]
rom=open(paths.rom(),"rb").read();chr_=rom[16+32768+0x1000:]
def gl(i):
    o=np.frombuffer(chr_[i*16:i*16+16],"u1");return (np.unpackbits(o[:8]).reshape(8,8)|np.unpackbits(o[8:]).reshape(8,8)).astype(bool)
G={c:gl(i) for i,c in enumerate("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
def bm(*r):
    g=np.zeros((8,8),bool)
    for y,l in enumerate(r):
        for x,c in enumerate(l):g[y,x]=c=="#"
    return g
G.update({" ":bm(),".":bm("","","","","","  ##","  ##"),",":bm("","","","","","  ##","  ##"," ##"),":":bm("","  ##","  ##","","","  ##","  ##"),"-":bm("","",""," #####"),"!":bm("  ##","  ##","  ##","  ##","","  ##","  ##"),
"$":bm("  ##"," #####","# ##"," #####","  ## #"," #####","  ##"),">":bm(" ##","  ##","   ##","    ##","   ##","  ##"," ##"),"(":bm("   ##","  ##"," ##"," ##"," ##","  ##","   ##"),")":bm(" ##","  ##","   ##","   ##","   ##","  ##"," ##"),"/":bm("     ##","    ##","   ##","  ##"," ##","##"),"+":bm("","  ##","  ##","######","  ##","  ##"),"=":bm("",""," #####",""," #####"),"?":bm(" #####","##   ##","    ##","   ##","   ##","","   ##"),
"\"":bm(" ## ##"," ## ##"," #  #"),"#":bm(" ## ##","#######"," ## ##"," ## ##","#######"," ## ##")})
B={"Á":"A","É":"E","Í":"I","Ó":"O","Ú":"U","Ñ":"N"}
W=960;H=540;CV=np.zeros((H,W,3),"u1")
def T(x,y,s,c=(235,235,235),k=1,bg=None,w=None):
    if w is not None:CV[y-2:y+8*k,x:x+w]=BG if bg is None else bg
    for ch in s:
        g=G[B.get(ch,ch)]
        if k>1:g=np.kron(g,np.ones((k,k),bool))
        CV[y:y+8*k,x:x+8*k][g]=c
        if ch in B:
            if ch=="Ñ":CV[y-2*k:y-k,x+2*k:x+6*k]=c
            else:CV[y-2*k:y-k,x+3*k:x+6*k]=c
        x+=8*k
BG=np.array((13,14,24),"u1");CV[:]=BG
BL=(235,235,235);GR=(130,135,155);AM=(255,200,60);RO=(255,85,75);AZ=(80,170,255);VE=(90,220,120)
P=[l.split("|") for l in open(paths.SHOWCASE) if l.startswith("|")]
bt=lambda c:sum(1<<i for i,x in enumerate(c[:8]) if x not in ". ")
R=[(0,0)]+[(bt(l[2]),bt(l[3])) for l in P];NR=len(P)
R+=[(16,0) if NR+180<i<=NR+186 else (0,0) for i in range(NR+1,NR+2000)]
IX=[l.split() for l in open("idx.txt")];VI=[int(l[0]) for l in IX];MO=[int(l[2]) for l in IX];N=len(IX)
ram=np.memmap("ram.bin","u1","r")[:N*2048].reshape(N,2048);SZ=11+256*240*4
vid=np.memmap("vid.bin","u1","r")
A0,B0,C0,D0=3451,3557,3675,4088;FIN=NR+1
ERA=lambda i:0 if i<A0 else 1 if i<B0 else 2 if i<C0 else 3 if i<4078 else 4 if i<=NR+183 else 5
marks=json.load(open("rows_full.json"))["marks"]
TI=dict(castillo="EL CASTILLO",bios="LA BIOS",xp="WINDOWS XP",usuarios="ELIGE USUARIO",bienvenido="BIENVENIDO",escritorio="EL ESCRITORIO",cookies="LAS COOKIES",captcha="EL CAPTCHA",clipo="CLIPO",ventana="LA VENTANA",luigi="LUIGI",update="ACTUALIZACIONES",cuelgue="EL CUELGUE",bsod="PANTALLA AZUL",soporte="SOPORTE TÉCNICO",setinder="SETINDER",videollamada="VIDEOLLAMADA",dos="SONIC",nivel="SONIC: EL NIVEL",carga="SONIC: CARGANDO",carrera="SONIC: LA CARRERA",radar="EL RADAR",guardia="LA GUARDIA",tiempo="EL TIEMPO",documental="EL DOCUMENTAL",teletienda="LA TELETIENDA",ajuste="CARTA DE AJUSTE",cine="EL CINE",concurso="EL CONCURSO",telediario="EL TELEDIARIO",huelga="HUELGA DE GOOMBAS",persecucion="LA PERSECUCIÓN",combate="EL COMBATE",masterseta="MASTERSETA",autoservicio="AUTOSERVICIO",control="CONTROL DE TUBERÍAS",psicologo="EL PSICÓLOGO",juicio="EL JUICIO",ascensor="EL ASCENSOR",empleo="OFICINA DE EMPLEO",gps="EL GPS",sega="SEGA",cartucho="EL CARTUCHO",creditos="LOS CRÉDITOS",poscreditos="POSCRÉDITOS",castillo2="VUELTA AL CASTILLO",fin="FIN")
def fase(i):
    e=ERA(i)
    if e==0:
        if i<3343:return "1. EL MARIO DE SIEMPRE",("EL MANDO 1 MUEVE A MARIO. EL JUEGO GUARDA LOS","BOTONES EN $06FC Y $06FD, COMO SIMPLES DATOS.","TODO ESTO ES EL JUEGO NORMAL, SIN TRUCOS.")
        if i<3450:return "2. EL FALLO DEL 1-2",("CABEN 63 BYTES EN LA LISTA DE DIBUJO Y ENTRAN 86.","LO QUE SOBRA PISA OTRAS VARIABLES DEL JUEGO:","$03EE DEBERÍA SER 0 O 1 Y ACABA VALIENDO $47.")
        return "3. EL SALTO",("EL JUEGO SE PIERDE Y ACABA EJECUTANDO $06FC,","QUE ES JUSTO DONDE GUARDA LOS BOTONES.","")
    if e==1:return "3. LOS BOTONES SON CÓDIGO",("MANDO 1 = LA INSTRUCCIÓN.  MANDO 2 = LA DIRECCIÓN.","UNA POR FRAME, FABRICAN A MANO UN PROGRAMITA","EN $0080. MARIO YA NO PINTA NADA AQUÍ.")
    if e==2:return "4. EL PRIMER CARGADOR",("YA NO SON INSTRUCCIONES, SINO DATOS: EL MANDO 1 DA","EL BYTE Y EL MANDO 2 DICE DÓNDE SE GUARDA.","ASÍ ESCRIBE OTRO CARGADOR MÁS RÁPIDO.")
    if e==3:return "5. SE CARGA EL MOTOR",("CADA FRAME ENTRAN 2 BYTES, UNO POR MANDO.","ES EL PROGRAMA QUE VA A MOVER TODO LO QUE","VIENE DESPUÉS: 807 BYTES EN $0487.")
    if e==4 and i<FIN:
        n=[k for f,k in marks if f<=i-D0-1] or ["castillo"]
        return "6. "+TI.get(n[-1],n[-1].upper()),("LOS MANDOS SON UN CABLE DE DATOS: 2 BYTES POR","FRAME QUE CAEN EN UN BUFFER. EL MOTOR LOS LEE Y","DIBUJA, MUEVE Y HACE SONAR LO QUE LE PIDEN.")
    if i<=NR+180:return "7. SE ACABÓ LA PELÍCULA",("NADIE TOCA YA LOS MANDOS.","AHORA PULSO START, Y EL MOTOR DEVUELVE","LA CONSOLA AL JUEGO ORIGINAL.")
    return "8. VUELVE EL MARIO DE VERDAD",("EL CARTUCHO NUNCA SE HA TOCADO:","TODO HA OCURRIDO EN ESTOS 2048 BYTES.","")
# nombres de las variables
NJ={0x86:"MARIO: POSICIÓN X",0xCE:"MARIO: ALTURA",0x57:"MARIO: VELOCIDAD X",0x9F:"MARIO: VELOCIDAD Y",0x1D:"MARIO: QUÉ HACE",0x6D:"PANTALLA DEL NIVEL",0x33:"MARIO: HACIA DÓNDE MIRA",0x0E:"MARIO: ESTADO",0x756:"MARIO: TAMAÑO",0x75A:"VIDAS",0x75E:"MONEDAS",0x75F:"MUNDO",0x75C:"NIVEL",0x7F8:"RELOJ: CENTENAS",0x7F9:"RELOJ: DECENAS",0x7FA:"RELOJ: UNIDADES",0x7DD:"PUNTOS",0x7DE:"PUNTOS",0x7DF:"PUNTOS",0x7E0:"PUNTOS",0x7E1:"PUNTOS",0x7E2:"PUNTOS",0x6FC:"BOTONES DEL MANDO 1",0x6FD:"BOTONES DEL MANDO 2",0x776:"PAUSA",0x770:"MODO DE JUEGO",0x772:"TAREA DEL JUEGO",0x300:"LISTA DE DIBUJO: LARGO",0x340:"SEGUNDA LISTA: LARGO",0x3EE:"LADRILLO GOLPEADO",0x71A:"CÁMARA: PANTALLA",0x71C:"CÁMARA: BORDE X",0x16:"ENEMIGO 1: TIPO",0x17:"ENEMIGO 2: TIPO",0x87:"ENEMIGO 1: X",0x88:"ENEMIGO 2: X",0x89:"ENEMIGO 3: X",0xCF:"ENEMIGO 1: ALTURA",0x7B1:"MÚSICA",0x7A7:"NÚMERO AL AZAR",0x09:"CONTADOR DE FRAMES"}
NM={0x10:"POR DÓNDE VA LEYENDO",0x12:"DÓNDE CAE LO DEL MANDO",0x14:"ESPERA",0x1A:"BYTE DEL MANDO 1",0x1B:"BYTE DEL MANDO 2",0x1C:"PANTALLA ENCENDIDA",0x1E:"DESPLAZAMIENTO X",0x21:"CONTADOR DE FRAMES",0x48:"LETRA QUE ESCRIBE",0x47:"TEXTO: POSICIÓN",0x4C:"LETRAS QUE FALTAN",0x4D:"CÁMARA X",0x4E:"CÁMARA Y"}
CA=("DIBUJO","DIBUJO","ORIENTACIÓN","X","PALETA","Y","VELOCIDAD X","VELOCIDAD Y","CAÍDA","GRAVEDAD")
def nombre(d,e):
    i=IA
    if 0x200<=d<0x300:return "SPRITE %d: %s"%((d-0x200)//4,("Y","DIBUJO","COLOR","X")[d&3])
    if e==0 or e==5 and i>NR+186 or e==1:
        if 0x80<=d<0x93 and e==1:return "PROGRAMITA EN CONSTRUCCIÓN"
        if d in NJ:return NJ[d]
        if 0x100<=d<0x200:return "PILA" if d>=0x160 else "TEXTOS FLOTANTES"
        if 0x300<=d<0x3A3:return "LISTA DE DIBUJO"
        if 0x500<=d<0x6A0:return "MAPA DEL NIVEL"
        if 0x7B0<=d<0x7C8:return "SONIDO"
        if 0x780<=d<0x7A7:return "TEMPORIZADOR"
        if 0x7A7<=d<0x7AF:return "NÚMERO AL AZAR"
        if 0xF0<=d<0x100:return "SONIDO"
        return "VARIABLE DEL JUEGO"
    if e==2:return "CARGADOR 2" if 0x90<=d<0xF0 else "CARGADOR 1" if d>=0x80 and d<0x90 else NJ.get(d,"BYTE DEL MANDO" if d<2 else "VARIABLE")
    if e==3:return "MOTOR" if d>=0x487 else "PUNTERO DE CARGA" if d in(2,3) else "BYTE DEL MANDO" if d<2 else "VARIABLE"
    if d in NM:return NM[d]
    if 0x50<=d<0xF0:return "ACTOR %d: %s"%((d-0x50)//10+1,CA[(d-0x50)%10])
    if 0xF0<=d<0x100 or 0x7B0<=d<0x7C8:return "SONIDO"
    if 0x300<=d<0x500:return "ENTRADA: MANDO %d"%(1+(d&1))
    if 0x7D0<=d<0x800:return "TEXTO DE LA ESCENA"
    if 0x100<=d<0x1D0:return "FORMAS DE LOS DIBUJOS"
    if 0x1D0<=d<0x200:return "PILA"
    if d>=0x500:return "PROGRAMA"
    return "VARIABLE DEL MOTOR"
HX=["%02X"%v for v in range(256)]
# regiones: (hasta, color, rotulo)
RJ=[(0x100,(60,190,190),"VARIABLES"),(0x200,(150,150,165),"PILA"),(0x300,(225,90,200),"SPRITES"),(0x400,(240,150,50),"DIBUJO"),(0x500,(130,130,230),"OTROS"),(0x6A0,(90,200,90),"MAPA"),(0x800,(215,205,80),"SISTEMA")]
RM=[(0x100,(60,190,190),"VARIABLES"),(0x200,(150,150,165),"FORMAS/PILA"),(0x300,(225,90,200),"SPRITES"),(0x500,(240,150,50),"ENTRADA"),(0x800,(90,200,90),"MOTOR")]
def lut(rg):
    c=np.zeros((2048,3));p=0
    for h,k,_ in rg:c[p:h]=k;p=h
    return c
LJ,LM=lut(RJ),lut(RM)
VAL=(.16+.5*(np.arange(256)//16)/15)
FL=np.array([1,.75,.5,.25,0]);age=np.full(2048,99);who=np.zeros(2048,int)
FC=np.array([(255,255,235),RO,AZ],float)
MX,MY=568,76
def mapa(m,e):
    base=(LM if e in(3,4) else LJ)*VAL[m][:,None];k=FL[np.minimum(age//3,4)][:,None]
    c=(base*(1-k)+FC[who]*k).astype("u1").reshape(32,64,3)
    CV[MY:MY+192,MX:MX+384]=BG
    q=CV[MY:MY+192,MX:MX+384].reshape(32,6,64,6,3);q[:,:5,:,:5]=c[:,None,:,None]
def leyenda(e):
    CV[270:282,532:956]=BG;x=568
    for _,c,t in(RM if e in(3,4) else RJ):T(x,272,t,c);x+=8*len(t)+8 if e in(3,4) else 8*len(t)+4
for k in range(8):T(532,MY+k*24+8,"$%03X"%(k*256),GR)
# mandos
def mando(j,v):
    x=8+j*260;y=462;c=(RO,AZ)[j]
    CV[y:y+72,x:x+252]=(38,40,56);CV[y:y+3,x:x+252]=c;of=(78,82,104)
    q=lambda x0,y0,w,h,b:CV.__setitem__((slice(y+y0,y+y0+h),slice(x+x0,x+x0+w)),c if v>>b&1 else of)
    q(26,14,16,18,3);q(26,48,16,18,2);q(8,32,18,16,1);q(42,32,18,16,0);CV[y+32:y+48,x+26:x+42]=(60,63,82)
    q(74,44,26,9,5);q(106,44,26,9,4);T(75,y+56,"SEL",GR) if 0 else None
    for t,xx in(("SEL",75),("STA",107)):T(x+xx,y+56,t,GR)
    q(142,34,20,20,6);q(168,34,20,20,7);T(x+148,y+40,"B",(20,20,30) if v>>6&1 else BL);T(x+174,y+40,"A",(20,20,30) if v>>7&1 else BL)
    T(x+74,y+12,"MANDO %d"%(j+1),c);T(x+198,y+18,"BYTE",GR);T(x+196,y+34,"$"+HX[v],BL if v else GR,2)
def hexv(y,ad,filas,m,punt=None):
    for r in range(filas):
        d=(ad+r*16)&0x7FF;CV[y+r*13-2:y+r*13+10,532:956]=BG;T(532,y+r*13,"$%03X"%d,GR)
        for k in range(16):
            q=(d+k)&0x7FF;f=age[q]<14;x=584+k*23
            if f:
                CV[y+r*13-2:y+r*13+9,x-2:x+18]=FC[who[q]].astype("u1") if age[q]<14 else BG
            T(x,y+r*13,HX[m[q]],(10,10,20) if f else BL if m[q] else (85,88,105))
OPS={0x0E:"ASL (DOBLA)",0x4E:"LSR (PARTE POR 2)",0xCE:"DEC (RESTA 1)",0xEE:"INC (SUMA 1)",0x4C:"JMP (SALTA A)"}
INV={i:c for i,c in enumerate("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ")};INV.update({0x24:" ",0x28:"-",0x2B:"!",0xAF:".",0x29:"X"})
def frase(b):
    s="".join(INV.get(x,"") for x in b);o=""
    for k,c in enumerate(s):o+="?" if c=="7" and k and s[k-1].isalpha() else c
    return o.strip()
def ordenes(p,m):
    """Decodifica lo que el motor ha leido del buffer entre dos frames"""
    r=int(p[0x10])|int(p[0x11])<<8;f=int(m[0x10])|int(m[0x11])<<8;rx=int(p[0x26]);b=[];g=0
    if not(0x300<=r<0x500 and 0x300<=f<0x500):return []
    while r!=f and g<512:
        b.append(int(m[r]) if r!=0 else 0);r+=1;g+=1
        if r&255==0:r=((r-256)&0xFF00)^(rx<<8)
    if g>=512:return []
    o=[];k=0;n=len(b)
    while k<n:
        c=b[k];k+=1
        if c==0:continue
        if c>=128:o.append((0,"ESPERA %d FRAMES"%(c-128)));continue
        if c in(1,2):
            if k+3>n:break
            ad=b[k]<<8|b[k+1];q=b[k+2];d=b[k+3:k+3+(q if c==1 else 1)];k+=3+(q if c==1 else 1)
            if ad>=0x3F00:o.append((2,"CAMBIA COLORES DE LA PALETA"))
            elif ad&0x3FF>=0x3C0:o.append((1,"COLOREA %d ZONAS DEL FONDO"%q))
            else:
                t=frase(d) if c==1 else ""
                if c==1 and len(t)>3 and len(t)>.7*q and any(z.isalpha() for z in t):o.append((3,"ESCRIBE \""+t+"\""))
                else:o.append((1,("DIBUJA %d TILES" if c==1 else "RELLENA %d TILES")%q+" EN FILA %d"%((ad&0x3FF)//32)))
            continue
        if c==3:
            if k+3>n:break
            ad=b[k]|b[k+1]<<8;q=b[k+2];d=b[k+3:k+3+q];k+=3+q
            if 0x4000<=ad<0x4018:o.append((1,"SONIDO: "+("PULSO 1","PULSO 2","TRIÁNGULO","RUIDO","")[min((ad-0x4000)//4,4)]))
            elif 0x7D0<=ad<0x800:
                t=frase(d)
                o.append((4 if t and all(z in INV or z in(7,23) for z in d) and IA<NR-60 else 0,"DICE \""+t+"\"" if t and IA<NR-60 else "PREPARA TEXTO"))
            elif 0x50<=ad<0xF0:o.append((2,"MUEVE AL ACTOR %d"%((ad-0x50)//10+1)))
            elif ad in(0xFA,0xFB,0xFC,0xFD,0xFE,0xFF):o.append((2,"TOCA MÚSICA O EFECTO"))
            elif 0x100<=ad<0x1D0:o.append((1,"CARGA LA FORMA DE UN DIBUJO"))
            elif ad>=0x300 and ad<0x800:o.append((2,"CARGA %d BYTES DE PROGRAMA"%q))
            else:o.append((0,"AJUSTA $%04X"%ad))
            continue
        if c==4:o.append((3,"EJECUTA RUTINA $%02X%02X"%(b[k+1],b[k]) if k+1<n else "EJECUTA RUTINA"));k+=2;continue
        o.append((1,"DIBUJA UNA COLUMNA DEL NIVEL"));break
    return o
# linea de tiempo con dos pausas explicadas
PAU=(3345,3451);PAU_N=390
NOTA={3345:("EL DESBORDAMIENTO","ACABA DE ROMPER EL LADRILLO: 86 BYTES DONDE CABEN 63.","AHORA $03EE VALE $47, Y SOLO DEBERÍA VALER 0 O 1.","DOS LADRILLOS MÁS Y EL JUEGO PERDERÁ EL CONTROL."),
3451:("EL MANDO YA ES CÓDIGO","EL PROCESADOR HA SALTADO A $06FC: LOS BOTONES.","ACABA DE EJECUTAR EE 90 = SUMA 1 A LA DIRECCIÓN $0090.","ES LA PRIMERA INSTRUCCIÓN ESCRITA CON LOS MANDOS.")}
ff=None
def limpia(q,i):
    if i<260:q=q.copy();q[203:214,0:32]=q[203:214,32:64]
    elif 51975<i<=52170:q=q.copy();q[203:214,0:120]=0
    return q
def abre():
    return subprocess.Popen(["ffmpeg","-y","-hide_banner","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","960x540","-r","60","-i","-","-vf","scale=1920:1080:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=nv12","-c:v","h264_qsv","-preset","slow","-global_quality",Q,"-g","120","-bf","2","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",SAL],stdin=subprocess.PIPE)
Q=a[4] if len(a)>4 else "27"
SHOT=[int(x) for x in a[5].split(",")] if len(a)>5 else None
if not SHOT:ff=abre()
log=[];ord_=[];ult=None;lf=None;oe=None;pm=None;MODO=0;IA=0
import zlib
rec=np.zeros(2048,int)
ini=max(1,R0-130)
for i in range(ini,R1):
    m=np.array(ram[i]);p=np.array(ram[i-1]);e=ERA(i);IA=i;MODO=MO[i];ch=m!=p;age+=1;age[ch]=0;ds=np.flatnonzero(ch);who[ds]=0
    b1,b2=R[i]
    if e==4:
        w=int(p[0x12])|int(p[0x13])<<8;w2=int(m[0x12])|int(m[0x13])<<8
        if w!=w2 and 0x300<=w<0x4FF:
            for k in(0,1):age[w+k]=0;who[w+k]=k+1
        for t in ordenes(p,m):ord_.append((i,)+t)
    elif e==3:
        w=int(p[2])|int(p[3])<<8
        if 0x487<=w<0x7FF:
            for k in(0,1):age[w+k]=0;who[w+k]=k+1
    elif e==2 and b2:age[b2]=0;who[b2]=1
    elif e==1 and 0x80<=b2<0x93:age[b2]=0;who[b2]=1
    if e<=1:
        for d,k in((0x6FC,1),(0x6FD,2)):who[d]=k
    # registro de cambios: 1 linea cada 6 frames, lo menos repetido primero
    if i%6==0 and len(ds):
        cs=[d for d in ds if nombre(d,e) not in("VARIABLE","VARIABLE DEL JUEGO","VARIABLE DEL MOTOR","CONTADOR DE FRAMES","PILA","ESPERA")] or list(ds)
        d=min(cs,key=lambda d:(rec[d],(d*37+i)%97));rec[d]=i;log=[(d,int(p[d]),int(m[d]),nombre(d,e))]+log[:11];nl=True
    else:nl=i==ini
    if e==1:
        t="%s %s 00  %s $00%s"%(HX[b1],HX[b2],OPS.get(b1,"?"),HX[b2]);ord_.append((i,9,t))
    if i<R0:continue
    q=np.asarray(vid[VI[i]*SZ+11:(VI[i]+1)*SZ]).reshape(240,256,4)[8:232,:,1:]
    q=limpia(q,i)
    CV[8:456,8:520]=q.repeat(2,0).repeat(2,1)
    if (b1,b2)!=pm:mando(0,b1);mando(1,b2);pm=(b1,b2)
    f=fase(i)
    if f!=lf:
        CV[4:56,532:956]=BG;T(532,8,f[0],AM,1)
        for k,l in enumerate(f[1]):T(532,24+k*11,l,BL)
        lf=f
    if e!=oe:leyenda(e);CV[284:404,532:956]=BG;oe=e;T(532,408,"ÚLTIMOS CAMBIOS (UNA MUESTRA)",AM);nl=True
    T(532,64,"RAM DE LA NES: 2048 BYTES",AM)
    T(772,64,"CAMBIAN AHORA: %d"%len(ds),BL,w=184)
    mapa(m,e)
    if e==4:tt,ad="LO QUE ENTRA POR LOS MANDOS",(((int(m[0x12])|int(m[0x13])<<8)-2)&0x7F0)-32
    elif e==3:tt,ad="EL MOTOR, ESCRIBIÉNDOSE",((int(m[2])|int(m[3])<<8)-2&0x7F0)-32
    elif e==2:tt,ad="EL SEGUNDO CARGADOR, ESCRIBIÉNDOSE",0x90
    elif e==1:tt,ad="EL PROGRAMITA, EN CONSTRUCCIÓN",0x80
    elif i>=3300 and i<A0:tt,ad="LA LISTA QUE SE DESBORDA Y $03EE",0x300
    else:tt,ad="MARIO EN LA MEMORIA",None
    T(532,288,tt,AM,w=300)
    if e!=5 and e:T(836,288,"MANDO 1",RO);T(900,288,"MANDO 2",AZ)
    if ad is None:
        L=[("POSICIÓN X",0x86),("ALTURA",0xCE),("VELOCIDAD",0x57),("QUÉ HACE",0x1D),("MONEDAS",0x75E),("VIDAS",0x75A),("MUNDO",0x75F),("MODO",0x770),("PANTALLA",0x6D),("BOTONES 1",0x6FC)]
        CV[298:402,532:956]=BG
        for k,(n,d) in enumerate(L):
            x=532+(k%2)*216;y=304+k//2*19;T(x,y,n,GR);T(x+88,y,"$%03X"%d,(85,88,105));v=int(m[d]);fl=age[d]<8
            T(x+136,y-4,HX[v],AM if fl else BL,2);T(x+176,y,"%d"%v,GR)
    else:
        if ad==0x300 and e==0:
            CV[298:402,532:956]=BG;hexv(304,0x300,6,m);T(532,304+6*13,"$3E0",GR)
            hexv(304+6*13,0x3E0,1,m);x=584+14*23;y=304+78
            CV[y+10:y+12,x-2:x+18]=RO;T(532,y+14,"LARGO DE LA LISTA: %d   $03EE = $%s"%(m[0x300],HX[m[0x3EE]]),RO if m[0x3EE]>1 else BL)
        else:
            if e==4:ad=ad if 0x300<=ad else 0x300
            hexv(304,ad,3 if e!=2 else 6,m)
            if e in(1,4) :
                CV[346:404,532:956]=BG;T(532,350,"ÓRDENES AL MOTOR" if e==4 else "INSTRUCCIONES ESCRITAS CON LOS MANDOS",AM)
                if e==4:
                    ord_=[o for o in ord_ if o[0]>i-150][-60:]
                    # el texto dura mas en pantalla; del resto, lo ultimo
                    tx=[o for o in ord_ if o[1]>=3][-1:];re=[];vis=set()
                    for o in reversed(ord_):
                        if o in tx or o[2] in vis:continue
                        if o[0]//8*8<=i//8*8 and o[0]<=i//8*8:re.append(o);vis.add(o[2])
                        if len(re)==3-len(tx):break
                    sh=[(o[2],VE) for o in tx]+[(o[2],BL) for o in re]
                else:sh=[(o[2],BL if k else VE) for k,o in enumerate(ord_[:-4:-1])]
                for k,(t,c) in enumerate(sh):T(532,364+k*13,t[:52],c)
    if nl:
        CV[418:538,532:956]=BG
        for k,(d,v,w,n) in enumerate(log[:10]):
            c=BL if k<3 else (170,172,185) if k<7 else (110,113,130);y=422+k*11-0
            T(532,y,"$%04X"%d,c);T(588,y,HX[v]+">"+HX[w],AM if k<3 else c);T(644,y,n[:38],c)
    if SHOT is not None:
        if i in SHOT:
            from PIL import Image;Image.fromarray(CV).resize((1920,1080),0).save(f"s{i}.png")
    else:ff.stdin.write(CV.tobytes())
    if i in NOTA and i in PAU:
        sv=CV.copy();CV[150:290,20:508]=(20,20,34);CV[150:153,20:508]=AM;CV[287:290,20:508]=AM
        n=NOTA[i];T(36,166,n[0],AM,2)
        for k,l in enumerate(n[1:]):
            ws=l.split();ln="";y=196+k*28
            for z in ws:
                if len(ln)+len(z)>56:T(36,y,ln,BL);y+=11;ln=""
                ln+=z+" "
            T(36,y,ln,BL)
        T(36,276,"(VÍDEO EN PAUSA)",GR)
        if SHOT:
            from PIL import Image;Image.fromarray(CV).save(f"n{i}.png")
        else:
            for _ in range(PAU_N):ff.stdin.write(CV.tobytes())
        CV[:]=sv
if ff:
    ff.stdin.close();assert ff.wait()==0
