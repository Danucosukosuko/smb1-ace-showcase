import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import json,subprocess,os,time,struct,sys
from PIL import Image,ImageDraw
A=[a for a in sys.argv[1:] if a[0]!="-"];ROWS=(A+["full"])[0];PEL=str(paths.arg(A[1]) if len(A)>1 else paths.SHOWCASE)
from scene_test import emu
J=json.load(open(f"rows_{ROWS}.json"));n0=json.load(open("final.json"))["ini"];n=len(J["rows"]);tot=sum(1 for l in open(PEL) if l.startswith("|"));t0=time.time()
open("f_cks.txt","w").write("\n".join(str(f+1) for f,_,_ in J["checks"])+"\n")
if "--solo" not in sys.argv:
    if os.path.exists("f_fin.txt"):os.remove("f_fin.txt")
    emu(["-playmovie",PEL,"-lua",str(paths.VERIFY/"verify_movie.lua")],dict(os.environ,INI=str(n0),TOT=str(tot)),400)
print("tardo",round(time.time()-t0),"s;",open("f_fin.txt").read().strip())
r=open("f_ram.bin","rb").read();s0=next(i for i in range(5,len(r)) if r[i]==(r[i-1]+1)&255 and r[i-1]==(r[i-2]+1)&255);lag=[i-30 for i in range(s0,len(r)) if r[i]!=(r[i-1]+1)&255];print("frames",len(r),"arranca",s0-30,"perdidos",len(lag),lag[:15])
p=open("f_ppu.bin","rb").read();ok=0
for i,(f,a,b) in enumerate(J["checks"]):
    q=p[i*2048:i*2048+2048];w=bytes.fromhex(a+b);bad=sum(x!=y for x,y in zip(q,w))+2048-len(q);ok+=bad==0
    if bad:print("  fondo distinto en",f,bad)
print("fondos iguales",ok,"de",len(J["checks"]))
