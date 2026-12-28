import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import json,sys,subprocess,os,struct,time
from PIL import Image,ImageDraw
import script_engine as lib
PRE=30
def emu(args,env,to):
    """FCEUX de pruebas: mudo, minimizado, sin robar el foco, prioridad baja y copia propia (fceux_t)"""
    si=subprocess.STARTUPINFO();si.dwFlags|=subprocess.STARTF_USESHOWWINDOW;si.wShowWindow=7
    subprocess.run([paths.fceux()]+args+[paths.rom()],env=env,timeout=to,cwd=os.path.dirname(paths.fceux()),stdout=subprocess.DEVNULL,startupinfo=si,creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
def nucleo():return bytes(lib.K[x] for x in sorted(lib.K))
def run(nm,step=12,frm=0,to=50):
    J=json.load(open(f"rows_{nm}.json"));rows=[(0,0)]*PRE+[tuple(r) for r in J["rows"]]+[(0,0)]*4;t0=time.time()
    if not os.path.exists("nucleo.bin") or open("nucleo.bin","rb").read()!=nucleo():open("nucleo.bin","wb").write(nucleo())
    open(f"t_{nm}_rows.txt","w").write("\n".join("%d %d"%tuple(r) for r in rows)+"\n");cks=[f+PRE+1 for f,_,_ in J["checks"]];open(f"t_{nm}_cks.txt","w").write("\n".join(map(str,cks))+"\n")
    env=dict(os.environ,PASO=str(step),DESDE=str(frm+PRE if frm else 0),NOMBRE=nm,BASE=str(lib.BASE))
    emu(["-lua",str(paths.VERIFY/"scene_test.lua")],env,to)
    log=open(f"t_{nm}_log.txt").read();r=open(f"t_{nm}_ram.bin","rb").read();n=len(r);fr=list(r)
    s0=next(i for i in range(5,n) if fr[i]==(fr[i-1]+1)&255 and fr[i-1]==(fr[i-2]+1)&255);lag=[i-PRE for i in range(s0,n) if fr[i]!=(fr[i-1]+1)&255]
    print(f"[{nm}] filas {n} en {time.time()-t0:.0f}s, arranca {s0}, frames perdidos {len(lag)} {lag[:12]}; fuera de vblank {log.count('fuera')} {log[:200] if 'fuera' in log else ''}")
    p=open(f"t_{nm}_ppu.bin","rb").read()
    for i,(f,a,b) in enumerate(J["checks"]):
        q=p[i*2048:i*2048+2048];w=bytes.fromhex(a+b);bad=[k for k in range(2048) if q[k:k+1]!=w[k:k+1]]
        if bad:print("  fondo distinto en",f,len(bad),[(k//1024,k%1024//32,k%32,w[k],q[k] if k<len(q) else None) for k in bad[:6]])
    print("  fondos comprobados",len(J["checks"]))
def _al(nm,step,frm):
    J=json.load(open(f"rows_{nm}.json"));d=open(f"t_{nm}_shots.bin","rb").read();w,h=struct.unpack(">HH",d[2:6]);S=11+w*h*4;n=len(d)//S
    return d,w,h,S,[i-PRE for i in range(len(J["rows"])+PRE+4) if i>=(frm+PRE if frm else 0) and i%step==0][:n]
def sheet(nm,step=12,frm=0,a=0,b=10**9,cols=8,scale=.5,name=None,each=1):
    d,w,h,S,al=_al(nm,step,frm);pick=[(k,f) for k,f in enumerate(al) if a<=f<b][::each];W,Hh=int(w*scale),int(h*scale)
    im=Image.new("RGB",(cols*(W+4),((len(pick)-1)//cols+1)*(Hh+14)),(30,30,30));dr=ImageDraw.Draw(im)
    for i,(k,f) in enumerate(pick):
        p=Image.frombytes("RGBA",(w,h),d[k*S+11:(k+1)*S],"raw","ARGB").convert("RGB");x,y=i%cols*(W+4),i//cols*(Hh+14)
        im.paste(p.resize((W,Hh),Image.LANCZOS),(x,y+12));dr.text((x+2,y),str(f),fill=(255,255,0))
    name=name or f"v_{nm}.png";im.save(name);print(name,im.size,len(pick))
def grid(nm,fs,step=12,frm=0,cols=4,crop=None,size=None,name=None):
    d,w,h,S,al=_al(nm,step,frm);P=[]
    for f in fs:
        k=min(range(len(al)),key=lambda k:abs(al[k]-f));p=Image.frombytes("RGBA",(w,h),d[k*S+11:(k+1)*S],"raw","ARGB").convert("RGB")
        if crop:p=p.crop(crop)
        if size:p=p.resize(size,0)
        ImageDraw.Draw(p).text((3,h-14 if not crop else 2),str(al[k]),fill=(255,255,0));P.append(p)
    W,Hh=P[0].size;o=Image.new("RGB",(cols*(W+3),-(-len(P)//cols)*(Hh+3)),(60,60,60))
    for i,p in enumerate(P):o.paste(p,(i%cols*(W+3),i//cols*(Hh+3)))
    name=name or f"g_{nm}.png";o.save(name);print(name,o.size)
if __name__=="__main__":
    nm=sys.argv[1];step=int(sys.argv[2]) if len(sys.argv)>2 else 12;run(nm,step);J=json.load(open(f"rows_{nm}.json"))
