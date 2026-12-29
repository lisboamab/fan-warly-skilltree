"""Bouillabaisse da Maman: ícone, modelo no mundo (anim/warly_maman_food.zip) e as cores que voltam.
Uso: gerar_maman.py <mod> <workshop> <tmp> <chromium> <data do jogo>. gerar_arte.py importa tigela() daqui para o ícone."""
import sys, struct, zipfile, os
from PIL import Image

def tigela(t=5, brilho=True): # inspirada na cena de "Taste of Home": tigela verde-água e caldo dourado
    o = f'stroke="#1a1210" stroke-width="{t}" stroke-linejoin="round" stroke-linecap="round"'
    f = f'stroke="#1a1210" stroke-width="{t*.62:.1f}" stroke-linejoin="round" stroke-linecap="round"'
    return f'''<defs><radialGradient id="luz"><stop offset="0" stop-color="#ffe27a" stop-opacity=".95"/><stop offset=".6" stop-color="#ffc64a" stop-opacity=".45"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></radialGradient>
    <linearGradient id="caldo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd257"/><stop offset="1" stop-color="#e8872b"/></linearGradient></defs>
    {'<ellipse cx="110" cy="78" rx="108" ry="76" fill="url(#luz)"/>' if brilho else ''}
    <path d="M110 62C66 34 72 4 94 6c10 1 15 8 16 15 1-7 6-14 16-15 22-2 28 28-16 56z" fill="#ffe9a0" stroke="#e9a63a" stroke-width="{t*.8:.1f}" stroke-linejoin="round"/>
    <path d="M176 92L212 34c5-8 15-2 10 6l-34 60z" fill="#c9ccd0" {f}/>
    <path d="M14 106h192c2 54-34 90-96 90S12 160 14 106z" fill="#3aa58a" {o}/>
    <path d="M150 188c30-10 46-34 50-72l-22 8c-2 28-12 48-36 62z" fill="#26806c"/><path d="M30 126c4 24 14 40 30 50" fill="none" stroke="#8fe0c6" stroke-width="{t*1.3:.1f}" stroke-linecap="round"/>
    <path d="M78 194h64l6 10H72z" fill="#26806c" {f}/>
    <ellipse cx="110" cy="106" rx="97" ry="30" fill="#4fbf9f" {o}/><ellipse cx="110" cy="108" rx="83" ry="22" fill="url(#caldo)" {f}/>
    <path d="M58 108c6-26 40-42 72-24 8-10 18-15 30-15-6 9-7 17-3 27-10-1-18 1-24 6-22 15-54 16-75 6z" fill="#dfe6e2" {o}/><path d="M92 80c8 8 10 20 6 32M108 88l8 6M108 98l9 5M122 92l6 4" fill="none" stroke="#7f918c" stroke-width="{t*.5:.1f}" stroke-linecap="round"/><circle cx="76" cy="100" r="{t*.75:.1f}" fill="#1a1210"/>
    <path d="M134 116c3-15 26-15 30-2-4 11-24 13-30 2z" fill="#d8402f" {f}/><path d="M141 111c4-5 10-6 14-4" fill="none" stroke="#ff9d86" stroke-width="{t*.55:.1f}" stroke-linecap="round"/>
    <path d="M40 112c2-11 17-12 21-2-3 8-16 10-21 2z" fill="#d8402f" {f}/><path d="M100 121c6-10 16-9 22-4-6 8-14 9-22 4z" fill="#6fae46" {f}/>'''

def hash_(s):
    h = 0
    for c in s.lower(): h = (ord(c) + (h << 6) + (h << 16) - h) & 0xFFFFFFFF
    return h

def build(nome, simbolo, x, y, w, h, uv):
    st = lambda s: struct.pack('<i', len(s)) + s.encode()
    x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2; u0, u1, vt, vb = uv
    q = [(x0, y0, u0, vt), (x1, y0, u1, vt), (x0, y1, u0, vb), (x1, y0, u1, vt), (x1, y1, u1, vb), (x0, y1, u0, vb)]
    b = b'BILD' + struct.pack('<III', 6, 1, 1) + st(nome) + struct.pack('<I', 1) + st('atlas-0.tex')
    b += struct.pack('<II', hash_(simbolo), 1) + struct.pack('<IIffffII', 0, 1, x, y, w, h, 0, 6)
    b += struct.pack('<I', 6) + b''.join(struct.pack('<6f', a, c, 0, u, v, 0) for a, c, u, v in q)
    nomes = [simbolo]
    return b + struct.pack('<I', len(nomes)) + b''.join(struct.pack('<I', hash_(n)) + st(n) for n in nomes)

if __name__ == '__main__':
    MOD, WS, TMP, CHROME, DADOS = sys.argv[1:6]
    aqui = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, aqui)
    sys.argv = [aqui + '/gerar_arte.py', MOD, WS, TMP, CHROME]
    import gerar_arte as A
    # modelo no mundo: 256x256, pousado no chão como os outros pratos
    im = A.foto('maman', f'<svg width="1024" height="1024" viewBox="-13 -13 256 256">{A.tremor(80, 3.5, .03)}<g filter="url(#f80)">{tigela(5, False)}</g></svg>', 1024, 1024, 'transparent').resize((256, 256), Image.LANCZOS)
    im.save(WS + '/arte/itens/warly_bouillabaisse_mundo.png')
    os.makedirs(MOD + '/anim', exist_ok=True)
    A.ktex(im, TMP + '/atlas-0', {'x': (0, 0, 256, 256)})
    w = 196; h = 196 # 256 px da textura viram 196 unidades; a base da tigela (px 217) fica em y=37
    y = 37 - (217 / 256 - .5) * h
    with zipfile.ZipFile(MOD + '/anim/warly_maman_food.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(TMP + '/atlas-0.tex', 'atlas-0.tex')
        z.writestr('build.bin', build('warly_maman_food', 'warly_bouillabaisse', 0, y, w, h, (0, 1, 1, 0)))
    # cores: transforma a tabela neutra do jogo, ponto a ponto
    b = open(DADOS + '/images/colour_cubes/identity_colourcube.tex', 'rb').read(); cab, px = b[:18], b[18:18 + 1024 * 32 * 3]
    def cinza(r, g, b_): l = .3 * r + .59 * g + .11 * b_; return [c * .12 + l * .88 * k for c, k in ((r, 1.02), (g, .98), (b_, .92))]
    def quente(r, g, b_): l = .3 * r + .59 * g + .11 * b_; return [(l + (c - l) * 1.22) * k + s for c, k, s in ((r, 1.1, 6), (g, 1.02, 3), (b_, .8, 0))]
    mist = lambda f, g, t: (lambda *c: [x * (1 - t) + z * t for x, z in zip(f(*c), g(*c))])
    igual = lambda *c: list(c)
    for i, f in enumerate((cinza, mist(cinza, quente, .33), mist(cinza, quente, .66), quente, mist(quente, igual, .5)), 1):
        out = bytearray()
        for j in range(0, len(px), 3): out += bytes(max(0, min(255, round(v))) for v in f(*px[j:j + 3]))
        open(f'{MOD}/images/warly_maman_{i}.tex', 'wb').write(cab + out)
