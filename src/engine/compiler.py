"""Situa cada orden en su frame (2 bytes/frame, anillo de 512 o 256), mete las esperas donde nada se mueve y lo verifica con un interprete aparte."""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));import paths
import json,sys,importlib,math
import script_engine as lib
ORDER="""scene_castle scene_boot_sequence scene_desktop_popups scene_clip_assistant scene_game_window scene_update_crash scene_tech_support scene_dating_app scene_video_call scene_sonic_level scene_channel_zapping scene_quiz_news_strike scene_turn_based_battle scene_cooking_contest scene_self_checkout scene_security_check scene_psychologist scene_courtroom scene_elevator scene_job_center scene_gps_navigation scene_logo_lawyers_cartridge scene_rolling_credits scene_post_credits scene_finale""".split()
def grupos(s):
    ts=sorted(s.g);G=[];x=0
    while x<ts[0]:G.append([x,b"","n",False]);x+=90
    for i,t in enumerate(ts):
        k="c" if t in s.colt else "r" if t in s.resets else "n";G.append([t,bytes(s.g[t]),k,t in s.hard]);last=i+1==len(ts)
        n=t+30 if last else ts[i+1];nh=not last and n in s.hard;x=t
        if k=="r":continue
        if k=="c":
            assert n-t>=2,("orden pegada a una columna",t,n)
            if n-t>2:x=t+2;G.append([x,b"","n",nh])
        while n-x>100:x+=90;G.append([x,b"","n",nh])
    return G
def plan(s,verbose=True):
    G=grupos(s)
    while 1:
        r=intento(s,G);F=r[1];pon=[i for i in range(len(G)-1) if G[i][2]=="n" and F[i+1]-F[i]>127]
        if not pon:return r+(G,)
        for i in pon[::-1]:G.insert(i+1,[G[i][0]+(G[i+1][0]-G[i][0])*.5,b"","n",G[i+1][3]])
def intento(s,G):
    size=lambda g:len(g[1])+(1 if g[2]=="n" else 0);segs=[[]];caps=[508]
    for i,g in enumerate(G):
        segs[-1].append(i)
        if g[2]=="r":caps.append(s.resets[g[0]]);segs.append([])
    F=[0]*len(G);push=[];warn=[];delays=[];f=0;prev=None;stream=[]
    for si,seg in enumerate(segs):
        need=sum(size(G[i]) for i in seg);need+=need&1;cap=caps[si];cnt=sent=0
        if si:   # tras un cambio de anillo: el frame del cambio no manda nada y la espera se ejecuta 2 despues
            push.append(0);f+=1
        blocks=[]
        for i in seg:
            if blocks and (G[i][3] or i and G[i-1][2]=="c"):blocks[-1].append(i)
            else:blocks.append([i])
        q=list(blocks)
        while q:
            bl=q.pop(0);st0=1 if prev is None else F[prev]+(2 if G[prev][2] in"cr" else G[bl[0]][0]-G[prev][0])
            st0=int(math.ceil(st0))
            if prev is not None and G[prev][2]=="n":st0=max(st0,F[prev]+1)
            d=0
            while 1:
                # simula el bloque entero con retraso d
                c2,s2,f2=cnt,sent,f;P=[];bad=None;T={}
                for i in bl:T[st0+d+int(round(G[i][0]-G[bl[0]][0]))]=i
                endf=max(T);full=False
                while f2<=endf:
                    if f2==st0+d:full=c2>=cap
                    if f2 in T:
                        z=size(G[T[f2]])
                        if c2<z:bad=(T[f2],z-c2);break
                        c2-=z
                    if G[T[f2]][2]=="r" if f2 in T else False:f2+=1;break
                    if s2<need and c2<cap:P.append(1);s2+=2;c2+=2
                    else:P.append(0)
                    f2+=1
                if bad is None:break
                if full or s2>=need and False:
                    k=bl.index(bad[0]);assert k>0,("grupo mas grande que el anillo",G[bad[0]][0],bad);warn.append((G[bad[0]][0],bad[1]));q.insert(0,bl[k:]);bl=bl[:k];d=0;continue
                assert not(prev is not None and G[prev][2] in"cr"),("falta caudal tras columna",G[bl[0]][0],bad)
                d+=max(1,(bad[1]+1)//2)
            for i in bl:F[i]=st0+d+int(round(G[i][0]-G[bl[0]][0]))
            if d:delays.append((G[bl[0]][0],d))
            push+=P;cnt,sent,f=c2,s2,f2;prev=bl[-1]
            if G[prev][2]=="r":f=F[prev]
        assert len(push)==f,(len(push),f)
        b=bytearray()
        for n,i in enumerate(seg):
            b+=G[i][1]
            if G[i][2]=="n":
                w=F[i+1]-F[i] if i+1<len(G) else 1;assert w>=1,(w,G[i][0],G[i+1][0]);b.append(0x80|min(w,127))
        if len(b)&1:b.append(0)
        assert len(b)==need
        stream.append((b,sent))
    # lo que falte por mandar tras el ultimo grupo
    b,sent=stream[-1]
    while sent<len(b):push.append(1);sent+=2
    stream[-1]=(b,sent);rows=[];k=0;pos=0
    cuts=[F[i] for i in range(len(G)) if G[i][2]=="r"]
    for x,p in enumerate(push):
        if k<len(cuts) and x==cuts[k]:
            assert p==0 and pos==len(stream[k][0]),(x,pos,len(stream[k][0]));k+=1;pos=0;rows.append((0,0));continue
        if p:b=stream[k][0];rows.append((b[pos],b[pos+1]));pos+=2
        else:rows.append((0,0))
    return rows,F,delays,warn
def check(rows,resets):
    """Interprete independiente: mismas reglas que el 6502"""
    ring=[];wt=0;cap=508;log=[];rs=[]
    for f,r in enumerate(rows):
        run=True
        if wt:wt-=1;run=False
        def get():
            assert ring,("anillo vacio a mitad de orden",f);return ring.pop(0)
        while run and ring:
            op=get()
            if op==0:continue
            if op&0x80:wt=(op&0x7F)-1;break
            if op in(1,3):get();get();[get() for _ in range(get() or 256)]
            elif op==2:[get() for _ in range(4)]
            elif op==4:
                a=get()|get()<<8
                if len(rs)<len(resets) and a==resets[len(rs)][0]:ring.clear();cap=resets[len(rs)][1];rs.append(f)
            else:
                assert op&0xC0==0x40,(hex(op),f);[get() for _ in range(2*(op&15))];wt=1;log.append(f);break
            log.append(f)
        if len(ring)<cap:ring+=list(r)
    assert not[b for b in ring if b],"sobran bytes"
    return log
def compila(nombres,out):
    s=lib.S();s.wait(8);s.poke(0x32,lib.DECOB)
    for n in nombres:importlib.import_module(n).escena(s)
    if s.on:s.until(s.twend+1);s.t+=3;s.nocheck or s.check();s.t+=3
    s.t+=5;s.poke(0x25,[0])
    rows,F,delays,warn,G=plan(s);log=check(rows,s.rdir)
    exp=sorted({F[i] for i in range(len(G)) if any(G[i][1])});assert sorted(set(log))==exp,(len(set(log)),len(exp),sorted(set(log)^set(exp))[:10])
    T=[g[0] for g in G]
    def fr(t):
        import bisect
        i=bisect.bisect_right(T,t)-1;return int(F[i]+t-T[i])
    marks=[(fr(t),n) for t,n in s.marks];ck=[(fr(t),a,b) for t,a,b in s.checks]
    json.dump(dict(rows=rows,marks=marks,checks=ck,rdir=s.rdir),open(f"rows_{out}.json","w"))
    print(f"[{out}] frames {len(rows)} = {len(rows)/60.1:.1f} s | bytes {sum(len(g[1])+1 for g in G)} | esperas por caudal {sum(d for _,d in delays)}")
    print("  escenas",[(n,f,round(f/60.1,1)) for f,n in marks]);print("  esperas grandes",[(fr(t),d) for t,d in delays if d>20]);
    if warn:print("  ARRITMIAS",[(fr(t),n) for t,n in warn])
    return s
if __name__=="__main__":
    a=sys.argv[1:] or ["full"];out=a[0];compila(a[1:] or (ORDER if out=="full" else [out]),out)
