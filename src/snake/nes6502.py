"""Mini ensamblador + simulador 6502 (solo lo que usa el Snake) con una NES minima: vblank, VRAM y mandos."""
import re
T="""ADC im69.2 zp65.3 ab6D.4 ax7D.4|AND im29.2 zp25.3 ax3D.4|ASL ac0A.2 zp06.5 ab0E.6|BIT zp24.3 ab2C.4|CLC ip18.2|CLD ipD8.2|SEI ip78.2
CMP imC9.2 zpC5.3|CPY imC0.2|CPX imE0.2|DEC zpC6.5 abCE.6|INC zpE6.5 abEE.6|DEX ipCA.2|DEY ip88.2|INX ipE8.2|INY ipC8.2|EOR im49.2 zp45.3
JMP ab4C.3|JSR ab20.6|RTS ip60.6|LDA imA9.2 zpA5.3 zxB5.4 abAD.4 axBD.4 ayB9.4|LDX imA2.2 zpA6.3 abAE.4|LDY imA0.2 zpA4.3 abAC.4 axBC.4
LSR ac4A.2 zp46.5 ab4E.6|ORA im09.2 zp05.3|ROL ac2A.2 zp26.5|STA zp85.3 zx95.4 ab8D.4 ax9D.5 ay99.5 iy91.6|STX zp86.3 ab8E.4|STY zp84.3 ab8C.4
TAX ipAA.2|TXA ip8A.2|TAY ipA8.2|TYA ip98.2|TXS ip9A.2|BPL re10.2|BMI re30.2|BCC re90.2|BCS reB0.2|BNE reD0.2|BEQ reF0.2"""
OPS={};DEC={}
for e in re.split(r"[|\n]",T):
    m,*fs=e.split()
    for f in fs:
        OPS[m,f[:2]]=int(f[2:4],16);DEC[int(f[2:4],16)]=(m,f[:2],int(f[5:]))
LEN=dict(im=2,zp=2,zx=2,ab=3,ax=3,ay=3,iy=2,ip=1,ac=1,re=2)

def asm(src,org):
    """Devuelve ({direccion: byte}, etiquetas)."""
    lab={}
    def val(s):
        s=s.strip()
        if s[0] in"<>": v=val(s[1:]);return v&255 if s[0]=="<" else v>>8
        m=re.fullmatch(r"(.+?)([+-])(\d+)",s)
        if m:return val(m[1])+int(m[2]+m[3])
        if s[0]=="$":return int(s[1:],16)
        if s[0]=="%":return int(s[1:],2)
        return int(s) if s.isdigit() else lab[s]
    for p in(0,1):
        pc=org;out={}
        for ln in src.splitlines():
            ln=ln.split(";")[0].strip()
            if not ln:continue
            m=re.match(r"(\w+):\s*",ln)
            if m:lab[m[1]]=pc;ln=ln[m.end():]
            if not ln:continue
            m=re.match(r"(\w+)\s*=\s*(.+)",ln)
            if m:lab[m[1]]=val(m[2]);continue
            op,_,a=ln.partition(" ");a=a.strip()
            if op==".org":pc=val(a);continue
            if op==".db":
                for x in a.split(","):out[pc]=val(x)&255 if p else 0;pc+=1
                continue
            op=op.upper()
            def V(s):
                try:return val(s)
                except KeyError:
                    if p:raise
                    return 0x7fff
            if not a:md="ac" if(op,"ac")in OPS else"ip";v=0
            elif a[0]=="#":md,v="im",V(a[1:])&255
            elif(op,"re")in OPS:
                md="re";v=V(a)-pc-2
                if p and not-128<=v<128:raise ValueError("salto largo "+ln)
                v&=255
            elif a.endswith("),Y"):md,v="iy",V(a[1:-3])
            elif a.endswith(",X")or a.endswith(",Y"):
                v=V(a[:-2]);md=("zx"if v<256 and a[-1]=="X"and(op,"zx")in OPS else"a"+a[-1].lower())
            else:v=V(a);md="zp"if v<256 and(op,"zp")in OPS else"ab"
            if p and pc in out:raise ValueError(f'solape en {pc:04X}')
            out[pc]=OPS[op,md]
            for i in range(1,LEN[md]):out[pc+i]=v>>(8*(i-1))&255
            pc+=LEN[md]
    return out,lab

FRAME=29781
class NES:
    """pads(frame)->(p1,p2), con A en el bit 7 y Derecha en el bit 0."""
    def __init__(s,pads):
        s.m=bytearray(65536);s.v=bytearray([0x24])*0x4000;s.pads=pads;s.cyc=0;s.frame=0;s.vbl=False
        s.a=s.x=s.y=0;s.sp=0xFD;s.c=s.z=s.n=0;s.pc=0;s.va=0;s.w=0;s.sh=[0,0];s.st=0;s.mask=0;s.bad=[];s.polls=0
    def rd(s,a):
        if a==0x2002:r=0x80 if s.vbl else 0;s.vbl=False;s.w=0;return r
        if a in(0x4016,0x4017):
            i=a&1;r=s.sh[i]>>7&1;s.sh[i]=(s.sh[i]<<1|1)&255;return 0x40|r
        return s.m[a&0x7FF if a<0x2000 else a]
    def wr(s,a,v):
        if a<0x2000:s.m[a&0x7FF]=v
        elif a==0x2001:s.mask=v
        elif a==0x2006:s.va=(s.va&255|(v&63)<<8)if not s.w else(s.va&0xFF00|v);s.w^=1
        elif a==0x2007:
            if s.mask&0x18 and s.cyc%FRAME>2270:s.bad.append((s.frame,hex(s.va)))
            s.v[s.va&0x3FFF]=v;s.va+=1
        elif a==0x4016:
            if s.st and not v&1:s.sh=list(s.pads(s.frame));s.polls+=1
            s.st=v&1
        elif a>=0x8000:raise RuntimeError("escritura en ROM")
    def nz(s,v):s.z=v==0;s.n=v>>7;return v
    def step(s):
        o=s.rd(s.pc)
        if o not in DEC:raise RuntimeError(f"opcode {o:02X} en {s.pc:04X}")
        m,md,cy=DEC[o];p=s.pc+1;s.pc+=LEN[md]
        if o==0x2C and not s.vbl and s.m[p&0x7FF:(p&0x7FF)+4]==b"\x02\x20\x10\xfb":   # espera de vblank: saltar al siguiente
            s.cyc=(s.cyc//FRAME+1)*FRAME+3;s.frame+=1;s.vbl=True
        b=s.rd(p) if LEN[md]>1 else 0;w=b|(s.rd(p+1)<<8 if LEN[md]>2 else 0)
        ea=dict(im=p,zp=b,zx=b+s.x&255,ab=w,ax=w+s.x,ay=w+s.y,iy=(s.m[b]|s.m[b+1&255]<<8)+s.y).get(md)
        if md=="re":
            t={"BPL":not s.n,"BMI":s.n,"BCC":not s.c,"BCS":s.c,"BNE":not s.z,"BEQ":s.z}[m]
            if t:s.pc=s.pc+(b-256 if b>127 else b);cy+=1
        elif m in("LDA","LDX","LDY"):setattr(s,m[2].lower(),s.nz(s.rd(ea)))
        elif m in("STA","STX","STY"):s.wr(ea,getattr(s,m[2].lower()))
        elif m=="AND":s.a=s.nz(s.a&s.rd(ea))
        elif m=="ORA":s.a=s.nz(s.a|s.rd(ea))
        elif m=="EOR":s.a=s.nz(s.a^s.rd(ea))
        elif m=="ADC":t=s.a+s.rd(ea)+s.c;s.c=int(t>255);s.a=s.nz(t&255)
        elif m in("CMP","CPX","CPY"):r=s.a if m=="CMP"else getattr(s,m[2].lower());t=s.rd(ea);s.c=int(r>=t);s.nz(r-t&255)
        elif m=="BIT":t=s.rd(ea);s.z=(s.a&t)==0;s.n=t>>7
        elif m in("ASL","LSR","ROL","INC","DEC"):
            t=s.a if md=="ac"else s.rd(ea)
            if m=="ASL":s.c,t=t>>7,t<<1&255
            elif m=="ROL":s.c,t=t>>7,(t<<1|s.c)&255
            elif m=="LSR":s.c,t=t&1,t>>1
            else:t=t+(1 if m=="INC"else-1)&255
            s.nz(t)
            if md=="ac":s.a=t
            else:s.wr(ea,t)
        elif m in("INX","INY","DEX","DEY"):r=m[2].lower();setattr(s,r,s.nz(getattr(s,r)+(1 if m[0]=="I"else-1)&255))
        elif m in("TAX","TXA","TAY","TYA"):setattr(s,m[2].lower(),s.nz(getattr(s,m[1].lower())))
        elif m=="TXS":s.sp=s.x
        elif m=="JMP":s.pc=w
        elif m=="JSR":
            r=s.pc-1;s.m[0x100+s.sp]=r>>8;s.m[0x100+(s.sp-1&255)]=r&255;s.sp=s.sp-2&255;s.pc=w
        elif m=="RTS":s.sp=s.sp+2&255;s.pc=(s.m[0x100+(s.sp-1&255)]|s.m[0x100+s.sp]<<8)+1
        elif m=="CLC":s.c=0
        f=s.cyc//FRAME;s.cyc+=cy
        if s.cyc//FRAME!=f:s.vbl=True;s.frame+=1
    def until(s,cond,maxf):
        lim=s.frame+maxf
        while not cond(s):
            s.step()
            if s.frame>lim:raise RuntimeError(f"sin respuesta tras {maxf} frames, pc={s.pc:04X}")
