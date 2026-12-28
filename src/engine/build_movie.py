"""Une: pelicula de Lysenko hasta el ACE + tecleo de cargadores + nucleo v2 + guion largo -> movies/smb1-ace-showcase.fm2"""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));import paths
import json,sys,os
from collections import deque
from assembler import asm
from bootstrap import S1,Pads,fm2
from script_engine import BASE
from scene_test import nucleo
ROWS=(sys.argv+["full"])[1];SAL=paths.arg(sys.argv[2]) if len(sys.argv)>2 else paths.SHOWCASE
N=nucleo();N+=b"\0"*(len(N)&1);END=BASE+len(N)
S2d,_=asm(f"""s: LDX #1
 STX $4016
 DEX
 STX $4016
 LDX #8
r: LDA $4016
 LSR
 ROL $00
 LDA $4017
 LSR
 ROL $01
 DEX
 BNE r
 LDY #0
 LDA $00
 STA ($02),Y
 INY
 LDA $01
 STA ($02),Y
 LDA $02
 CLC
 ADC #2
 STA $02
 BCC c
 INC $03
c: CMP #{END&255}
 LDA $03
 SBC #{END>>8}
 BCC w
 JMP ${BASE:04X}
w: BIT $2002
 BPL w
 BMI s""".replace("s: LDX",".org $94\ns: LDX",1))
S2=bytes(S2d[a] for a in sorted(S2d));assert 0x94+len(S2)<0xF0
def camino(a,b):
    seen={a:[]};q=deque([a])
    while b not in seen:
        x=q.popleft()
        for op,y in((0x0E,x<<1&255),(0x4E,x>>1),(0xCE,x-1&255),(0xEE,x+1&255)):
            if y not in seen:seen[y]=seen[x]+[op];q.append(y)
    return seen[b]
def s0(ps,ini):
    todo={0x80+i:camino(ini[i],b) for i,b in enumerate(S1)};rows=[]
    while any(todo.values()):
        c=[a for a in todo if todo[a] and ps.ok(todo[a][0],a)]
        if c:a=max(c,key=lambda a:(len(todo[a])+(4 if a>=0x90 else 0),a));r=(todo[a].pop(0),a)
        else:r=(0x4E,0x00)
        ps.put(*r);rows.append(r)
    r=(0x4C,0x8C);assert ps.ok(*r);ps.put(*r);return rows+[r]
def s1(ps):
    rows=[]
    for a,v in[(2,BASE&255),(3,BASE>>8)]+[(0x94+i,b) for i,b in enumerate(S2)]+[(0x92,1)]:
        if not ps.ok(v,a):ps.put(0,0);rows.append((0,0))
        ps.put(v,a);rows.append((v,a))
    return rows
mov=open(paths.ENTRY_MOVIE,encoding="ascii").read().splitlines()
cab=[l for l in mov if not l.startswith("|")];fil=[l for l in mov if l.startswith("|")]
btn=lambda c:sum(1<<i for i,x in enumerate(c[:8]) if x not in ". ")
corte=next(i for i,l in enumerate(fil) if (btn(l.split("|")[2]),btn(l.split("|")[3]))==(0x0E,0x8C))
# RAM $0080-$0092 justo antes de la primera instruccion tecleada (medida en FCEUX al reproducir mario-3416.fm2)
ini=bytes.fromhex("0000030000007681f0f0f0f0d0c172bcaebcae")
ps=Pads();A=s0(ps,ini);B=s1(ps);C=[(N[i],N[i+1]) for i in range(0,len(N),2)];D=[(0,0)]*10+[tuple(r) for r in json.load(open(f"rows_{ROWS}.json"))["rows"]]
rows=A+B+C+D
print("corte",corte,"| tecleo",len(A),"+",len(B),"+ nucleo",len(C),"+ demo",len(D),"| total",corte+len(rows),"frames =",round((corte+len(rows))/60.0988,1),"s")
open(SAL,"w",encoding="ascii",newline="\n").write("\n".join(cab+["comment Demo ACE larga: castillo, XP, Clipo, Sonic, zapping, huelga de goombas y final"]+fil[:corte]+[fm2(r) for r in rows])+"\n")
json.dump(dict(ini=corte+len(A)+len(B)+len(C)+10),open("final.json","w"))
