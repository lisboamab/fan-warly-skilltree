"""Lê os formatos de textura e de modelo da Klei."""
import io,struct
def ler(b):
    o=0
    def u(f):
        nonlocal o; r=struct.unpack_from('<'+f,b,o); o+=struct.calcsize('<'+f); return r if len(r)>1 else r[0]
    def s():
        nonlocal o; n=u('i'); r=b[o:o+n].decode(); o+=n; return r
    mag=b[:4]; o=4; ver=u('I'); ns=u('I'); nf=u('I'); nome=s(); at=[s() for _ in range(u('I'))]; sy=[]
    for _ in range(ns):
        h=u('I'); fr=[u('IIffffII') for _ in range(u('I'))]; sy.append((h,fr))
    nv=u('I'); V=[u('6f') for _ in range(nv)]; H={}
    for _ in range(u('I')): h=u('I'); H[h]=s()
    return dict(mag=mag,ver=ver,nome=nome,at=at,sy=[(H.get(h),h,f) for h,f in sy],V=V,resto=len(b)-o,nf=nf,H=H)
from PIL import Image
def tex(p):
    b=p; sp=struct.unpack_from('<I',b,4)[0]; nm=(sp>>13)&31; w,h,_,n=struct.unpack_from('<HHHI',b,8); o=8+nm*10
    f=(sp>>4)&31; cc={0:b'DXT1',1:b'DXT3',2:b'DXT5'}.get(f)
    if not cc: return Image.frombytes('RGBA',(w,h),b[o:o+n]).transpose(1)
    hd=b'DDS '+struct.pack('<7I',124,0x1007,h,w,n,0,0)+b'\0'*44+struct.pack('<2I4s5I',32,4,cc,0,0,0,0,0)+struct.pack('<5I',0x1000,0,0,0,0)
    return Image.open(io.BytesIO(hd+b[o:o+n])).convert('RGBA').transpose(1)
