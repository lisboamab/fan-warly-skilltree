"""Bouillabaisse da Maman: modelo no mundo (anim/warly_maman_food.zip) e as cores que voltam.
Uso: gerar_maman.py <mod> <workshop> <tmp> <chromium> <data do jogo>."""
import sys, struct, zipfile, os
from PIL import Image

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
    from arte_cafe import tigela, svg
    from tinta import FILTROS
    # modelo no mundo: 256x256, pousado no chão como os outros pratos
    im = A.foto('maman', f'<svg width="1024" height="1024">{FILTROS(3)}{svg(tigela, 0, 0, 0, 1024)}</svg>', 1024, 1024, 'transparent').resize((256, 256), Image.LANCZOS)
    im.save(WS + '/arte/itens/warly_bouillabaisse_mundo.png')
    os.makedirs(MOD + '/anim', exist_ok=True)
    A.ktex(im, TMP + '/atlas-0', {'x': (0, 0, 256, 256)})
    w = 200; h = 200 # 256 px da textura viram 200 unidades; o chão (px 230) fica em y=36
    y = 36 - (230 / 256 - .5) * h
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
