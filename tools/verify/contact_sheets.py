"""Laminas de repaso de la pelicula completa (una captura cada 2 s)"""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import json,struct,sys
from PIL import Image,ImageDraw
J=json.load(open(f"rows_{(sys.argv+['full'])[1]}.json"));d=open("f_shots.bin","rb").read();w,h=struct.unpack(">HH",d[2:6]);S=11+w*h*4;n=len(d)//S;m=J["marks"];C=14;print(n,"capturas",w,h)
P=[Image.frombytes("RGBA",(w,h),d[k*S+11:(k+1)*S],"raw","ARGB").convert("RGB").resize((w//2,h//2),Image.LANCZOS) for k in range(n)];T=98
for q in range(-(-n//T)):
    p=P[q*T:q*T+T];im=Image.new("RGB",(C*(w//2+3),-(-len(p)//C)*(h//2+13)),(30,30,30));dr=ImageDraw.Draw(im)
    for i,x in enumerate(p):
        f=(q*T+i)*120;a,b=i%C*(w//2+3),i//C*(h//2+13);im.paste(x,(a,b+11));e=[nm for g,nm in m if g<=f];dr.text((a+1,b),f"{f//3606}:{f%3606/60.1:04.1f} {e[-1] if e else ''}",fill=(255,255,0))
    im.save(f"sheet_{q+1}.png");print(f"sheet_{q+1}.png",im.size)
