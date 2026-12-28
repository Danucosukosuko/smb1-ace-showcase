import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import os,sys,collections
from scene_test import emu
P=str(paths.SHOWCASE)
R=[l.split("|") for l in open(P) if l.startswith("|")];b=lambda c:sum(1<<i for i,x in enumerate(c[:8]) if x not in ". ")
R=[(b(l[2]),b(l[3])) for l in R]
emu(["-playmovie",P,"-lua",str(paths.ROOT/"tools/console/extract_reads.lua")],dict(os.environ,TOT=str(len(R))),300)
L=[int(x) for x in open("reads.txt")];C=collections.Counter(L)
print("filas",len(R),"lecturas",len(L),"frames con >1 lectura",[k for k in C if C[k]>1][:10],"sin lectura",[i for i in range(len(R)) if i not in C][:60],sum(i not in C for i in range(len(R))))
print("primeras",L[:12],"filas pulsadas sin lectura",[(i,R[i]) for i in range(len(R)) if i not in C and any(R[i])][:20])
# lec cuenta frames ya avanzados: la lectura del frame i corresponde a la fila i-1
open(paths.ROOT/"console/smb1-ace-showcase-controller-reads.bin","wb").write(bytes(v for i in L for v in (R[i-1] if i else (0,0))))
