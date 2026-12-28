"""Rutas del proyecto. Todo lo que se genera va a build/, que tambien es la carpeta de trabajo."""
import hashlib,os,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
ENGINE=ROOT/"src/engine";VERIFY=ROOT/"tools/verify";BUILD=ROOT/"build"
SHOWCASE=ROOT/"movies/smb1-ace-showcase.fm2"
ENTRY_MOVIE=ROOT/"third_party/ratnes/mario-3416.fm2"
START=pathlib.Path.cwd()
for d in(VERIFY,ROOT/"src/snake",ROOT/"src/scenes",ENGINE):sys.path.insert(0,str(d))
BUILD.mkdir(exist_ok=True);os.chdir(BUILD);os.environ["SMB_BUILD"]=str(BUILD)
def arg(p):
    """Ruta escrita por el usuario, relativa a la carpeta desde la que lanzo la orden"""
    return (START/p).resolve()
def rom():
    p=arg(os.environ.get("SMB_ROM",ROOT/"rom/smb.nes"))
    if not p.exists():sys.exit(f"Falta la ROM: ponla en {p} o indica SMB_ROM")
    if hashlib.md5(p.read_bytes()[16:]).hexdigest()!="8e3630186e35d477231bf8fd50e54cdd":sys.exit("La ROM no es Super Mario Bros. (World)")
    return str(p)
def _exe(var):
    p=os.environ.get(var)
    if not p or not os.path.exists(p):sys.exit(f"Indica en la variable {var} donde esta el ejecutable")
    return p
def fceux():return _exe("FCEUX")
def mesen():return _exe("MESEN")
