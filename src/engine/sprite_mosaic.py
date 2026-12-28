"""Aproxima un dibujo superponiendo sprites 8x8 que ya existen en la CHR-ROM (max. 8 por linea)."""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));import paths
import numpy as np,itertools,json
from PIL import Image
chr_=open(paths.rom(),"rb").read()[16+32768:]
def tile(t,b=0):
    o=b*4096+t*16;return np.array([[(chr_[o+y]>>(7-x)&1)|((chr_[o+8+y]>>(7-x)&1)<<1) for x in range(8)] for y in range(8)],np.int8)
V=[];ID=[];seen=set()
for t in range(256):
    T=tile(t)
    for f,A in((0,T),(0x40,T[:,::-1]),(0x80,T[::-1]),(0xC0,T[::-1,::-1])):
        if A.any() and A.tobytes() not in seen:seen.add(A.tobytes());V.append(A);ID.append((t,f))
V=np.array(V);ONE=np.stack([(V==k) for k in(1,2,3)],1).astype(np.float32).reshape(len(V),-1)
C={".":0,"B":1,"S":2,"W":3,"R":4,"K":5}
def solve(art,pals,maxn=26,palno=(0,1),wrong=1.2,out=3.0,thr=2.0,wt={}):
    P=8;PWm={C[k]:v for k,v in wt.items()};h=len(art);w=max(map(len,art));G=np.zeros((h+2*P,w+2*P),int)
    for y,r in enumerate(art):
        for x,c in enumerate(r):G[y+P,x+P]=C[c]
    PW=np.vectorize(lambda v:float(PWm.get(int(v),1)))(G)
    done=np.zeros(G.shape,bool);cur=np.zeros(G.shape,int);line=np.zeros(G.shape[0],int);res=[]
    H,W=G.shape[0]-7,G.shape[1]-7
    while len(res)<maxn:
        best=None
        for pi,pal in enumerate(pals):
            gm=[]
            for c in pal:
                g=np.where(G==0,-out,np.where(G==C[c],float(wt.get(c,1)),-wrong*PW));g[done]=0
                gm.append(np.lib.stride_tricks.sliding_window_view(g,(8,8)).reshape(H*W,64))
            S=np.concatenate(gm,1).astype(np.float32)@ONE.T
            bad=np.array([line[y:y+8].max()>=8 for y in range(H)]);S.reshape(H,W,-1)[bad]=-99
            k=int(S.argmax());v=S.flat[k]
            if best is None or v>best[0]:best=(v,pi,*divmod(k,len(V)))
        v,pi,pos,ti=best
        if v<thr:break
        y,x=divmod(pos,W);A=V[ti];op=(A>0)&~done[y:y+8,x:x+8]
        lut=np.array([0]+[C[c] for c in pals[pi]]);cur[y:y+8,x:x+8][op]=lut[A][op];done[y:y+8,x:x+8]|=A>0;line[y:y+8]+=1
        res.append((y-P,ID[ti][0],ID[ti][1]|palno[pi],x-P))
    err=int((cur!=G).sum());return err,res,cur[P:-P,P:-P]
ART=json.load(open(paths.ENGINE/"sprite_art.json"))
RGB={0:(92,148,252),1:(0,60,220),2:(252,188,150),3:(255,255,255),4:(216,40,0),5:(0,0,0)}
def show(name,rs):
    im=Image.new("RGB",(sum(len(r[2][0])*10*2+30 for r in rs),340),(40,40,40));X=0
    for art,_,cur in rs:
        G=[[C[c] for c in r.ljust(len(cur[0]),".")] for r in art]
        for g in(G,cur):
            for y,r in enumerate(g):
                for x,c in enumerate(r):im.paste(RGB[int(c)],(X+x*10,y*10,X+x*10+10,y*10+10))
            X+=len(cur[0])*10+5
        X+=20
    im.save(name)
if __name__=="__main__":
    best=None
    for third in"BW":
        for a in itertools.permutations("BSW"):
            for b in itertools.permutations("RK"+third):
                rs=[];e=0
                for n in("stand","ball"):
                    q=solve(ART[n],(a,b));e+=q[0];rs.append((ART[n],q[1],q[2]))
                if best is None or e<best[0]:best=(e,"".join(a),"".join(b),rs);print(e,best[1:3],[len(r[1]) for r in rs],flush=True)
    json.dump(dict(p0=best[1],p1=best[2],stand=best[3][0][1],ball=best[3][1][1]),open("sonic.json","w"));show("sonic.png",best[3])
