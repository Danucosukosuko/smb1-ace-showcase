// Chip de sonido de la NES (2A03) a partir del registro de escrituras: ciclo registro valor
const fs=require("fs");const S=process.argv[2]||"";
const L=fs.readFileSync(`apu${S}.txt`,"latin1").trim().split("\n").map(l=>l.split(" ").map(Number));
const I=fs.readFileSync(`idx${S}.txt`,"latin1").trim().split("\n").map(l=>+l.split(" ")[1]);
const nf=I.length,c0=I[0]-29780.5,c1=I[nf-1];
const LEN=[10,254,20,2,40,4,80,6,160,8,60,10,14,12,26,14,12,16,24,18,48,20,96,22,192,24,72,26,16,28,32,30];
const NP=[4,8,16,32,64,96,128,160,202,254,380,508,762,1016,2034,4068];
const DU=[[0,1,0,0,0,0,0,0],[0,1,1,0,0,0,0,0],[0,1,1,1,1,0,0,0],[1,0,0,1,1,1,1,1]];
const en=()=>({st:0,d:0,div:0,v:0,loop:0,con:0});
const p=[0,1].map(k=>({k,e:en(),du:0,ph:0,t:0,c:0,l:0,on:0,sw:0,swp:0,swn:0,sws:0,swd:0,swr:0}));
const tr={t:0,c:0,ph:0,l:0,on:0,lin:0,ctl:0,rl:0,halt:0},no={e:en(),per:4,c:0,sh:1,m:0,l:0,on:0};
let dac=0,five=0,fc=0;
const vol=e=>e.con?e.v:e.d;
function eclk(e){if(e.st){e.st=0;e.d=15;e.div=e.v}else if(e.div==0){e.div=e.v;if(e.d)e.d--;else if(e.loop)e.d=15}else e.div--}
const tgt=q=>{const d=q.t>>q.sws;return q.swn?q.t-d-(q.k?0:1):q.t+d};
const muda=q=>q.t<8||(!q.swn&&tgt(q)>0x7ff);
function quarter(){p.forEach(q=>eclk(q.e));eclk(no.e);if(tr.rl)tr.lin=tr.ctl;else if(tr.lin)tr.lin--;if(!tr.halt)tr.rl=0}
function half(){for(const q of p){if(q.l&&!q.e.loop)q.l--;if(q.swd==0&&q.sw&&q.sws&&!muda(q)){q.t=Math.max(0,tgt(q))}if(q.swd==0||q.swr){q.swd=q.swp;q.swr=0}else q.swd--}
 if(tr.l&&!tr.halt)tr.l--;if(no.l&&!no.e.loop)no.l--}
function wr(r,v){
 if(r<8){const q=p[r>>2];switch(r&3){case 0:q.du=v>>6;q.e.loop=v>>5&1;q.e.con=v>>4&1;q.e.v=v&15;break;
  case 1:q.sw=v>>7;q.swp=v>>4&7;q.swn=v>>3&1;q.sws=v&7;q.swr=1;break;case 2:q.t=q.t&0x700|v;break;
  case 3:q.t=q.t&255|(v&7)<<8;q.ph=0;q.e.st=1;if(q.on)q.l=LEN[v>>3]}}
 else if(r==8){tr.halt=v>>7;tr.ctl=v&127}else if(r==10)tr.t=tr.t&0x700|v;
 else if(r==11){tr.t=tr.t&255|(v&7)<<8;tr.rl=1;if(tr.on)tr.l=LEN[v>>3]}
 else if(r==12){no.e.loop=v>>5&1;no.e.con=v>>4&1;no.e.v=v&15}else if(r==14){no.m=v>>7;no.per=NP[v&15]}
 else if(r==15){no.e.st=1;if(no.on)no.l=LEN[v>>3]}else if(r==17)dac=v&127;
 else if(r==21){p[0].on=v&1;p[1].on=v>>1&1;tr.on=v>>2&1;no.on=v>>3&1;p.forEach(q=>{if(!q.on)q.l=0});if(!tr.on)tr.l=0;if(!no.on)no.l=0}
 else if(r==23){five=v>>7;fc=0;if(five){quarter();half()}}}
const PT=[...Array(31).keys()].map(n=>n?95.52/(8128/n+100):0),TT=new Float64Array(16*16*128);
for(let t=0;t<16;t++)for(let n=0;n<16;n++)for(let d=0;d<128;d++){const x=t/8227+n/12241+d/22638;TT[(t*16+n)*128+d]=x?159.79/(1/x+100):0}
const TS=[...Array(32).keys()].map(i=>i<16?15-i:i-16);
// paso de 4 ciclos de CPU -> 447 kHz, luego media por muestra y filtro paso bajo
const SR=48000,ns=Math.round(nf/60*SR),cps=(c1-c0)/ns,out=new Float32Array(ns);
let li=0;while(li<L.length&&L[li][0]<=c0){wr(L[li][1],L[li][2]);li++}
let cy=c0,ac=0,an=0,s=0,nx=c0+cps;const ST=4;
while(s<ns){
 while(li<L.length&&L[li][0]<=cy){wr(L[li][1],L[li][2]);li++}
 const a=fc;fc+=ST;const hit=x=>a<x&&fc>=x;
 if(hit(7457))quarter();else if(hit(14913)){quarter();half()}else if(hit(22371))quarter();
 else if(!five&&hit(29829)){quarter();half();fc-=29830}else if(five&&hit(37281)){quarter();half();fc-=37282}
 let o=0;
 for(const q of p){const T=(q.t+1)*2;q.c-=ST;while(q.c<0){q.c+=T;q.ph=q.ph+7&7}if(q.l&&!muda(q)&&DU[q.du][q.ph])o+=vol(q.e)}
 if(tr.l&&tr.lin&&tr.t>1){tr.c-=ST;while(tr.c<0){tr.c+=tr.t+1;tr.ph=tr.ph+1&31}}
 no.c-=ST;while(no.c<0){no.c+=no.per;const f=(no.sh^no.sh>>(no.m?6:1))&1;no.sh=no.sh>>1|f<<14}
 const n=no.l&&!(no.sh&1)?vol(no.e):0;
 ac+=PT[o]+TT[(TS[tr.ph]*16+n)*128+dac];an++;cy+=ST;
 if(cy>=nx){out[s++]=ac/an;ac=an=0;nx+=cps}
}
// filtros de la consola: paso alto 37 Hz y paso bajo 14 kHz
const h=Math.exp(-2*Math.PI*37/SR),lp=1-Math.exp(-2*Math.PI*14000/SR);let x0=out[0],y=0,z=0,pk=0;
for(let i=0;i<ns;i++){const x=out[i];y=h*(y+x-x0);x0=x;z+=lp*(y-z);out[i]=z;if(Math.abs(z)>pk)pk=Math.abs(z)}
const b=Buffer.alloc(44+ns*2);b.write("RIFF",0);b.writeUInt32LE(36+ns*2,4);b.write("WAVEfmt ",8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(SR,24);b.writeUInt32LE(SR*2,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write("data",36);b.writeUInt32LE(ns*2,40);
for(let i=0;i<ns;i++)b.writeInt16LE(Math.round(out[i]/pk*29000),44+i*2);
fs.writeFileSync(`son${S}.wav`,b);console.log("muestras",ns,"s",ns/SR,"pico",pk,"escrituras",li,"de",L.length);
