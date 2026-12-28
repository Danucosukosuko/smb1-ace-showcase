import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import subprocess,os,sys,json,time
R=[l.split("|") for l in open(paths.SHOWCASE) if l.startswith("|")];b=lambda c:sum(1<<i for i,x in enumerate(c[:8]) if x not in ". ")
R=[(b(l[2]),b(l[3])) for l in R];L=[int(x) for x in open("reads.txt")];OFF=int(os.getenv("OFF","-1"))
if 1:
    open("reads.bin","wb").write(bytes(v for i in L for v in (R[i+OFF] if 0<=i+OFF<len(R) else (0,0))))
    pos={i:k for k,i in enumerate(L)};J=json.load(open("rows_full.json"))
    open("reads_checks.txt","w").write("\n".join(str(pos[f+4088+d]) for f,_,_ in J["checks"] for d in(2,4) if f+4088+d in pos))
def corre(nom,mx,frmax,opts,to=600):
    si=subprocess.STARTUPINFO();si.dwFlags|=1;si.wShowWindow=7;t=time.time()
    subprocess.run([paths.mesen(),"--testrunner","--timeout=%d"%to,"--debug.scriptWindow.allowIoOsAccess=true","--nes.autoConfigureInput=false","--nes.port1.type=NesController","--nes.port2.type=NesController","--audio.enableAudio=false"]+opts+[str(paths.ROOT/"tools/console/mesen_replay.lua"),paths.rom()],env=dict(os.environ,NOM=nom,MAX=str(mx),FRMAX=str(frmax)),cwd=os.path.dirname(paths.mesen()),startupinfo=si,creationflags=0x4000,timeout=to+30)
    print(nom,round(time.time()-t),"s\n ",open(f"m_{nom}.txt").read().strip().replace("\n","\n  ") if os.path.exists(f"m_{nom}.txt") else "sin salida",flush=True)
if __name__=="__main__":corre(sys.argv[1],int(sys.argv[2]),int(sys.argv[2])+3000,sys.argv[3:])
