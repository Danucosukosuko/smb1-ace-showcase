"""Compila y prueba cada escena por separado, dos a la vez"""
import sys,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"src"));import paths
import subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
from compiler import ORDER
E=sys.argv[1:] or ORDER;t0=time.time()
def una(e):
    o=""
    for c in([str(paths.ENGINE/"compiler.py"),e],[str(paths.VERIFY/"scene_test.py"),e,"20"]):
        r=subprocess.run([sys.executable]+c,capture_output=True,text=True,creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS);o+=r.stdout+r.stderr[-1500:]
    return "\n".join(l for l in o.splitlines() if not l.startswith("  escenas") and not l.startswith("  esperas"))
with ThreadPoolExecutor(2) as p:
    for r in p.map(una,E):print(r,flush=True)
print("total",round(time.time()-t0),"s")
