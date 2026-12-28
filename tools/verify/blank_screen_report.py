"""Lista los tramos con la imagen apagada en una compilacion ya hecha (lee las ordenes, no el emulador)"""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import json,sys
J=json.load(open(f"rows_{sys.argv[1]}.json"));m=J["marks"];ring=[];wt=0;off=[];ini=0;on=False;import script_engine as lib
S=[0]*2048
def fin(f):
    global ini,on
    v=S[0x1C]
    if v and not on:on=True;(f-ini>30) and off.append((ini,f-ini,[n for a,n in m if a<=f][-1] if any(a<=f for a,n in m) else ""))
    if not v and on:on=False;ini=f
cap=508;k=0;rs=J.get("rdir",[])
for f,r in enumerate(J["rows"]):
    run=True
    if wt:wt-=1;run=False
    while run and ring:
        op=ring.pop(0)
        if op==0:continue
        if op&0x80:wt=(op&127)-1;break
        if op==1:ring.pop(0);ring.pop(0);n=ring.pop(0);del ring[:n]
        elif op==2:del ring[:4]
        elif op==3:
            a=ring.pop(0)|ring.pop(0)<<8;n=ring.pop(0)
            for i in range(n):
                v=ring.pop(0)
                if a+i<2048:S[a+i]=v
        elif op==4:
            a=ring.pop(0)|ring.pop(0)<<8
            if k<len(rs) and a==rs[k][0]:ring.clear();cap=rs[k][1];k+=1
        else:del ring[:2*(op&15)];wt=1;break
    fin(f)
    if len(ring)<cap:ring+=r
print("negro total",round(sum(b for _,b,_ in off)/60.1,1),"s");print([(round(a/60.1,1),b,n) for a,b,n in off])
