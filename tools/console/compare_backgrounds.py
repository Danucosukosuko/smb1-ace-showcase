import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import json,struct,sys
L=[int(x) for x in open("reads.txt")];pos={i:k for k,i in enumerate(L)};J=json.load(open("rows_full.json"))
for n in sys.argv[1:]:
    p=open(f"m_{n}.ppu","rb").read();D={struct.unpack("<I",p[i:i+4])[0]:p[i+4:i+2052] for i in range(0,len(p),2052)};ok=0;r=[]
    for f,a,b in J["checks"]:
        w=bytes.fromhex(a+b);m=min((sum(x!=y for x,y in zip(D[pos[f+4088+d]],w)) for d in(2,4) if f+4088+d in pos and pos[f+4088+d] in D),default=None)
        ok+=m==0
        if m!=0:r.append((f,m))
    print(n,"fondos iguales",ok,"de",len(J["checks"]),r)
