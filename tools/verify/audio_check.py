"""Busca notas enganchadas y silencios largos en el registro del APU de una prueba"""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import json,sys
nm=sys.argv[1];f=sys.argv[2] if len(sys.argv)>2 else f"t_{nm}_snd.txt";off=0 if len(sys.argv)>2 else 30
J=json.load(open(f"rows_{nm}.json"));m=J["marks"];esc=lambda x:([n for a,n in m if a<=x] or ["-"])[-1]
R=[list(map(float,l.split())) for l in open(f)];R=[[r[0]-off]+r[1:] for r in R]
for c,n in((1,"pulso1"),(3,"pulso2"),(5,"triang")):
    ini=None
    for i,r in enumerate(R+[[R[-1][0]+4]+[0]*7]):
        k=(round(r[c+1]),) if r[c]>0.02 and r[c+1]<14000 else None
        if ini and (k!=ini[1]):
            if r[0]-ini[0]>100:print(f"  {n}: {int(r[0]-ini[0])} frames fijos a {ini[1][0]} Hz desde {int(ini[0])} ({esc(ini[0])})")
            ini=None
        if k and not ini:ini=(r[0],k)
q=None
for r in R:
    s=r[1]>.02 or r[3]>.02 or (r[5]>.02 and r[6]<14000) or r[7]>.02
    if s:
        if q is not None and r[0]-q>240:print(f"  silencio de {int(r[0]-q)} frames desde {int(q)} ({esc(q)})")
        q=None
    elif q is None:q=r[0]
