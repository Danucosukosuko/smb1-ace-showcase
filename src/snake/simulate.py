"""Prueba aislada: RAM inicial aleatoria, sin ROM. ReadJoypads se sustituye por una version propia equivalente."""
import random,collections,sys
from nes6502 import NES,asm
import bootstrap as entrada
a,b,c,code,lab=entrada.build()
print("etapas (frames):",len(a),len(b),len(c),"| bytes del Snake:",len(code),"| total s:",round((len(a)+len(b)+len(c))/60.1,1))
rj=asm("""LDA #1
 STA $4016
 LSR
 TAX
 STA $4016
 JSR port
 INX
port: LDY #8
l: LDA $4016,X
 LSR
 ROL $00
 DEY
 BNE l
 LDA $00
 AND #$30
 AND $074A,X
 BEQ save
 LDA $00
 AND #$CF
 STA $06FC,X
 RTS
save: LDA $00
 STA $06FC,X
 STA $074A,X
 RTS""",0x8E5C)[0]
def boot(seed,drive):
    R=random.Random(seed);mem=bytearray(R.randrange(256)for _ in range(0x800))
    for op,ad in a[:-1]:   # una instruccion por frame
        mem[ad]={0x0E:mem[ad]<<1,0x4E:mem[ad]>>1,0xCE:mem[ad]-1,0xEE:mem[ad]+1}[op]&255
    rows=[a[-1]]+b+c
    n=NES(lambda f:rows[f]if f<len(rows)else(drive(n),0))
    n.m[:0x800]=mem;n.m[0x74A]=n.m[0x74B]=0
    for k,v in rj.items():n.m[k]=v
    n.cyc=12000;n.pc=0x8C
    n.until(lambda n:n.pc==lab["start"],len(rows));bad=[hex(k)for k,v in code.items()if n.m[k]!=v]
    assert not bad,bad
    n.until(lambda n:n.pc==lab["w1"],200);return n
def ai(n):
    if n.frame%2 and not hasattr(n,"go"):n.go=1;return 0x10
    h=n.m[0x600+n.m[lab["head"]]];occ=n.m[0x700:0x800];cur=n.m[lab["dir"]]
    D=((1,1),(2,-1),(4,16),(8,-16))
    def flood(p,goal):
        q=collections.deque([(p,0)]);seen={p}
        while q:
            x,d=q.popleft()
            if goal and occ[x]==2:return d
            for _,s in D:
                y=x+s
                if y not in seen and occ[y]!=1:seen.add(y);q.append((y,d+1))
        return None if goal else len(seen)
    best=None
    for k,s in D:
        y=h+s
        if occ[y]==1 or(s+cur)&255==0:continue
        sp=flood(y,False);d=flood(y,True);key=(sp<n.m[lab["head"]]-n.m[lab["tail"]]&255,d is None,d or 0,-sp)
        if best is None or key<best[0]:best=(key,k)
    return best[1]if best else 0
W=sys.argv[1]if len(sys.argv)>1 else'todo'
for s in range(5)if W in('todo','carga')else():
    n=boot(s,lambda n:0);assert n.v[0x2042:0x2047]==bytes([0x1c,0x17,0xa,0x14,0xe])
if W!="juego":print("carga correcta con 5 RAM iniciales aleatorias")
if W=="carga":sys.exit()
n=boot(1,ai);sc=lambda n:n.m[0x18]*100+n.m[0x19]*10+n.m[0x1A]
f0=n.frame;n.until(lambda n:sc(n)>=25 or n.pc==lab["die"],9000)
n.until(lambda n:n.pc==lab["w1"]or n.pc==lab["main"]or n.pc==lab["die"],5)
G={0x24:" ",0xAB:"#",0x47:"o",0x53:"@",0xA5:"*"}
print("puntos",sc(n),"en",n.frame-f0,"frames; murio:",n.pc==lab["die"],"; escrituras fuera de vblank:",len(n.bad),n.bad[:3])
for y in range(2,14):print("".join(G.get(n.v[0x2000+y*64+x*2],"?")for x in range(16)))
occ=[i for i in range(256)if n.m[0x700+i]==2];print("comidas en el mapa:",len(occ))
n.pads=lambda f:(0,0);n.until(lambda n:n.pc==lab["d2"],600);print("choque -> GAME OVER:",n.v[0x204A:0x2053]==bytes([0x10,0xa,0x16,0xe,0x24,0x18,0x1f,0xe,0x1b]))
n.pads=lambda f:(0x10,0);n.until(lambda n:n.pc==lab["restart"],10)
n.pads=lambda f:(0,0);n.until(lambda n:n.pc==lab["w1"],100);print("Start reinicia, puntos:",sc(n))
