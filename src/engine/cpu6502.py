"""6502 completo (oficiales) para ejecutar rutinas de la ROM fuera del emulador y extraer datos."""
T="""ADC 69im 65zp 75zx 6Dab 7Dax 79ay 61ix 71iy;AND 29im 25zp 35zx 2Dab 3Dax 39ay 21ix 31iy;ASL 0Aac 06zp 16zx 0Eab 1Eax;BIT 24zp 2Cab
BPL 10re;BMI 30re;BVC 50re;BVS 70re;BCC 90re;BCS B0re;BNE D0re;BEQ F0re;CMP C9im C5zp D5zx CDab DDax D9ay C1ix D1iy;CPX E0im E4zp ECab;CPY C0im C4zp CCab
DEC C6zp D6zx CEab DEax;EOR 49im 45zp 55zx 4Dab 5Dax 59ay 41ix 51iy;CLC 18ip;SEC 38ip;CLI 58ip;SEI 78ip;CLV B8ip;CLD D8ip;SED F8ip;INC E6zp F6zx EEab FEax
JMP 4Cab 6Cin;JSR 20ab;LDA A9im A5zp B5zx ADab BDax B9ay A1ix B1iy;LDX A2im A6zp B6zy AEab BEay;LDY A0im A4zp B4zx ACab BCax;LSR 4Aac 46zp 56zx 4Eab 5Eax;NOP EAip
ORA 09im 05zp 15zx 0Dab 1Dax 19ay 01ix 11iy;TAX AAip;TXA 8Aip;DEX CAip;INX E8ip;TAY A8ip;TYA 98ip;DEY 88ip;INY C8ip;ROL 2Aac 26zp 36zx 2Eab 3Eax;ROR 6Aac 66zp 76zx 6Eab 7Eax
RTI 40ip;RTS 60ip;SBC E9im E5zp F5zx EDab FDax F9ay E1ix F1iy;STA 85zp 95zx 8Dab 9Dax 99ay 81ix 91iy;TXS 9Aip;TSX BAip;PHA 48ip;PLA 68ip;PHP 08ip;PLP 28ip;STX 86zp 96zy 8Eab;STY 84zp 94zx 8Cab"""
import re
OP={};ENC={}
for e in re.split("[;\n]",T):
    m,*fs=e.split()
    for f in fs:OP[int(f[:2],16)]=(m,f[2:]);ENC[m,f[2:]]=int(f[:2],16)
LEN=dict(im=2,zp=2,zx=2,zy=2,ix=2,iy=2,re=2,ab=3,ax=3,ay=3,**{"in":3},ip=1,ac=1)
class CPU:
    def __init__(s,prg):s.m=bytearray(65536);s.m[0x8000:]=prg;s.a=s.x=s.y=s.c=s.z=s.n=s.v=0;s.sp=0xFF
    def rd(s,a):return s.m[a&0x7FF] if a<0x2000 else 0x80 if a==0x2002 else s.m[a&65535]
    def wr(s,a,v):
        if a<0x2000:s.m[a&0x7FF]=v&255
    def call(s,addr,lim=2000000):
        s.push(0xFF);s.push(0xFE);s.pc=addr
        while s.pc!=0xFFFF:
            s.step();lim-=1
            if lim<0:raise RuntimeError(hex(s.pc))
    def push(s,v):s.m[256+s.sp]=v&255;s.sp=s.sp-1&255
    def pop(s):s.sp=s.sp+1&255;return s.m[256+s.sp]
    def nz(s,v):v&=255;s.z=int(v==0);s.n=v>>7;return v
    def step(s):
        m,md=OP[s.m[s.pc] if s.pc>=0x8000 else s.rd(s.pc)];L=LEN[md];b=s.rd(s.pc+1);w=b|s.rd(s.pc+2)<<8;s.pc+=L
        zw=lambda z:s.m[z&255]|s.m[z+1&255]<<8
        ea={"im":lambda:s.pc-1,"zp":lambda:b,"zx":lambda:b+s.x&255,"zy":lambda:b+s.y&255,"ab":lambda:w,"ax":lambda:w+s.x,"ay":lambda:w+s.y,"ix":lambda:zw(b+s.x),"iy":lambda:zw(b)+s.y}.get(md,lambda:0)()
        if md=="re":
            f={"BPL":not s.n,"BMI":s.n,"BVC":not s.v,"BVS":s.v,"BCC":not s.c,"BCS":s.c,"BNE":not s.z,"BEQ":s.z}[m]
            if f:s.pc+=b-256 if b>127 else b
        elif m[:2]=="LD":setattr(s,m[2].lower(),s.nz(s.rd(ea)))
        elif m in("STA","STX","STY"):s.wr(ea,getattr(s,m[2].lower()))
        elif m in("AND","ORA","EOR"):r=s.rd(ea);s.a=s.nz(s.a&r if m=="AND" else s.a|r if m=="ORA" else s.a^r)
        elif m in("ADC","SBC"):
            r=s.rd(ea)^(255 if m=="SBC" else 0);t=s.a+r+s.c;s.v=int((s.a^t)&(r^t)&128>0);s.c=int(t>255);s.a=s.nz(t)
        elif m in("CMP","CPX","CPY"):r=getattr(s,{"M":"a","X":"x","Y":"y"}[m[1] if m=="CMP" else m[2]]);t=s.rd(ea);s.c=int(r>=t);s.nz(r-t)
        elif m=="BIT":t=s.rd(ea);s.z=int(not t&s.a);s.n=t>>7;s.v=t>>6&1
        elif m in("ASL","LSR","ROL","ROR","INC","DEC"):
            t=s.a if md=="ac" else s.rd(ea)
            if m=="ASL":s.c,t=t>>7,t<<1
            elif m=="LSR":s.c,t=t&1,t>>1
            elif m=="ROL":s.c,t=t>>7,t<<1|s.c
            elif m=="ROR":s.c,t=t&1,t>>1|s.c<<7
            else:t+=1 if m=="INC" else -1
            t=s.nz(t)
            if md=="ac":s.a=t
            else:s.wr(ea,t)
        elif m in("INX","INY","DEX","DEY"):r=m[2].lower();setattr(s,r,s.nz(getattr(s,r)+(1 if m[0]=="I" else -1)))
        elif m in("TAX","TXA","TAY","TYA"):setattr(s,m[2].lower(),s.nz(getattr(s,m[1].lower())))
        elif m=="TXS":s.sp=s.x
        elif m=="TSX":s.x=s.nz(s.sp)
        elif m=="PHA":s.push(s.a)
        elif m=="PLA":s.a=s.nz(s.pop())
        elif m=="PHP":s.push(s.n<<7|s.v<<6|0x30|s.z<<1|s.c)
        elif m=="PLP":p=s.pop();s.n=p>>7;s.v=p>>6&1;s.z=p>>1&1;s.c=p&1
        elif m=="JMP":s.pc=w if md=="ab" else s.rd(w)|s.rd(w+1)<<8
        elif m=="JSR":s.push(s.pc-1>>8);s.push(s.pc-1);s.pc=w
        elif m=="RTS":l=s.pop();s.pc=(l|s.pop()<<8)+1&65535
        elif m in("CLC","SEC"):s.c=int(m[0]=="S")
