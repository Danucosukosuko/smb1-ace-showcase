import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));import paths
import json,collections
from cpu6502 import CPU
prg=open(paths.rom(),"rb").read()[16:32784]
def level(ptr=None):
    c=CPU(prg);m=c.m;m[0x770]=1
    c.call(0x9C03);c.call(0x8FE4);cols=[]
    for i in range(224):
        c.call(0x93FC);cols.append(tuple(m[0x6A1:0x6AE]))
        m[0x726]=(m[0x726]+1)&15
        if not m[0x726]:m[0x725]+=1
        m[0x6A0]=(m[0x6A0]+1)&31
    return cols
gl=prg[0x88DE-0x8000]|prg[0x88DF-0x8000]<<8;gh=prg[0x88E3-0x8000]|prg[0x88E4-0x8000]<<8
def tiles(mt):  # TL,BL,TR,BR
    k=mt>>6;a=prg[gl+k-0x8000]|prg[gh+k-0x8000]<<8;a+=(mt&63)*4;return prg[a-0x8000:a-0x8000+4]
if __name__=="__main__":
    L=level();json.dump(L,open("mapa.json","w"))
    for r in range(13):print("".join("." if c[r]==0 else "%02X"%c[r] if 0 else chr(33+c[r]%90) for c in L))
    used=collections.Counter(x for c in L for x in c);u=collections.Counter(L)
    print("metatiles",{hex(k):(v,tiles(k).hex()) for k,v in sorted(used.items())});print("columnas distintas",len(u),"tramos",sum(L[i]!=L[i-1] for i in range(1,224)))
