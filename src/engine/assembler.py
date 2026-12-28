import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]));import paths
import re
import nes6502 as N
from cpu6502 import ENC,LEN
N.OPS.clear();N.OPS.update(ENC);N.LEN.update(LEN)
def asm(src,consts={}):
    src=re.sub(r"(?m)^(\w+):(\S)",r"\1: \2",src)
    lab=re.findall(r"(?m)^(\w+)(?::|=)",src);dup={x for x in lab if lab.count(x)>1}
    if dup:raise ValueError(f"etiquetas repetidas {dup}")
    return N.asm("\n".join(f"{k}={v}" for k,v in consts.items())+"\n"+src,0)
def runs(c):
    r=[]
    for a in sorted(c):
        if r and r[-1][1]==a-1:r[-1][1]=a
        else:r.append([a,a])
    return r
