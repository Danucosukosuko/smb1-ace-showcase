import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import sys,os,time
from scene_test import emu
P=str(paths.SHOWCASE);n=sum(l.startswith("|") for l in open(P))
tot=int(sys.argv[1]) if len(sys.argv)>1 else n+600;suf=sys.argv[2] if len(sys.argv)>2 else "";t=time.time()
emu(["-playmovie",P,"-lua",str(paths.ROOT/"tools/video/capture.lua")],dict(os.environ,TOT=str(tot),ROWS=str(n),SUF=suf),3000)
print("filas",n,"tardo",round(time.time()-t),"fin",open(f"fin{suf}.txt").read())
