"""Convierte el Snake en pulsaciones de los dos mandos, una fila por frame (mando1, mando2)."""
from collections import deque
import os
from nes6502 import asm
HERE=os.path.dirname(os.path.abspath(__file__))
def seq(d):
    k=sorted(d);assert k==list(range(k[0],k[-1]+1));return bytes(d[i] for i in k)
# Etapa 1, en $80: cada frame escribe mando1 en la direccion $00xx del mando 2. $8E5C = ReadJoypads del juego.
S1=seq(asm("""s: JSR $8E5C
 LDY $06FD
 LDA $06FC
 STA $0000,Y
w: BIT $2002
 BPL w
 BMI s""",0x80)[0])
# Etapa 2, en $94: igual, pero con pagina. Mando2=$FF: mando1<$80 cambia de pagina, >=$80 arranca el Snake.
S2=seq(asm("""s: LDA #1
 STA $4016
 LDX #8
 LDA #0
 STA $4016
r: LDA $4016
 LSR
 ROL $00
 LDA $4017
 LSR
 ROL $01
 DEX
 BNE r
 LDA $00
 LDY $01
 CPY #$FF
 BNE st
 TAX
 BMI go
 STA $03
 JMP w
st: STA ($02),Y
w: BIT $2002
 BPL w
 JMP s
go: JMP $0300""",0x94)[0])
MASK=0x30
class Pads:
    """El juego borra Select y Start si alguno seguia pulsado desde la lectura anterior."""
    def __init__(s):s.k=[0,0]
    def ok(s,*b):return all(not(x&MASK&k)for x,k in zip(b,s.k))
    def put(s,*b):assert s.ok(*b);s.k=list(b)
def path(v):
    seen={0:[]};q=deque([0])
    while v not in seen:
        x=q.popleft()
        for op,y in((0x0E,x<<1&255),(0x4E,x>>1),(0xCE,x-1&255),(0xEE,x+1&255)):
            if y not in seen:seen[y]=seen[x]+[op];q.append(y)
    return seen[v]
def stage0(ps):
    """ASL/LSR/DEC/INC $00xx, una por frame, desde un valor inicial desconocido (8 ASL lo dejan en 0)."""
    todo={0x80+i:[0x0E]*8+path(b)for i,b in enumerate(S1)};rows=[]
    while any(todo.values()):
        c=[a for a in todo if todo[a]and ps.ok(todo[a][0],a)]
        if c:
            a=max(c,key=lambda a:(len(todo[a]),a));r=(todo[a].pop(0),a)
        else:r=(0x4E,0x00)
        ps.put(*r);rows.append(r)
    r=(0x4C,0x8C);ps.put(*r);rows.append(r);return rows   # JMP $008C
def stage1(ps):
    rows=[]
    for a,v in[(2,0),(3,3)]+[(0x94+i,b)for i,b in enumerate(S2)]+[(0x92,0x01)]:
        if not ps.ok(v,a):ps.put(0,0);rows.append((0,0))
        ps.put(v,a);rows.append((v,a))
    return rows
def stage2(code):
    rows=[]
    for pg in sorted({a>>8 for a in code}):
        rows+=[(pg,0xFF)]*2
        for a in sorted(code):
            if a>>8==pg:assert a&255!=255;rows.append((code[a],a&255))
    return rows+[(0x80,0xFF)]*3+[(0,0)]*60
def build():
    code,lab=asm(open(os.path.join(HERE,"snake.asm")).read(),0x300)
    ps=Pads();a=stage0(ps);b=stage1(ps);c=stage2(code);return a,b,c,code,lab
def fm2(p):return"|0|"+"|".join("".join(n if x>>i&1 else"."for i,n in enumerate("RLDUTSBA"))for x in p)+"||"
