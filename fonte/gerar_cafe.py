"""Modelos e animações do ramo Café com Leite: anim/warly_cafe.zip e anim/warly_toucan_build.zip.
Uso: gerar_cafe.py <mod> <workshop> <tmp> <chromium> <data do DST>"""
import sys, os, struct, zipfile, math, io
from PIL import Image
aqui = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, aqui)
from gerar_maman import hash_
import arte_cafe as D
st = lambda s: struct.pack('<i', len(s)) + s.encode()

def build(nome, simbolos): # simbolos: {nome: [(x, y, w, h, u0, u1, v_cima, v_baixo) ou vértices prontos]}
    V, corpo, nf = [], b'', 0
    for n in sorted(simbolos, key=hash_):
        fr = simbolos[n]; corpo += struct.pack('<II', hash_(n), len(fr)); nf += len(fr)
        for i, (num, dur, x, y, w, h, vs) in enumerate(fr):
            corpo += struct.pack('<IIffffII', num, dur, x, y, w, h, len(V), len(vs)); V += vs
    b = b'BILD' + struct.pack('<III', 6, len(simbolos), nf) + st(nome) + struct.pack('<I', 1) + st('atlas-0.tex') + corpo
    b += struct.pack('<I', len(V)) + b''.join(struct.pack('<6f', *v) for v in V)
    return b + struct.pack('<I', len(simbolos)) + b''.join(struct.pack('<I', hash_(n)) + st(n) for n in simbolos)
def quad(x, y, w, h, u0, u1, vt, vb):
    x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    return [(a, c, 0, u, v, 0) for a, c, u, v in ((x0, y0, u0, vt), (x1, y0, u1, vt), (x0, y1, u0, vb), (x1, y0, u1, vt), (x1, y1, u1, vb), (x0, y1, u0, vb))]
def anim(bancos): # {banco: {anim: [quadro: [(simbolo, a, b, c, d, x, y)]]}}, da frente para trás
    H, corpo, ne, nf, na = {}, b'', 0, 0, 0
    def h(s): H[hash_(s)] = s; return hash_(s)
    for bk, anims in bancos.items():
        for nome, quadros in anims.items():
            na += 1; corpo += st(nome) + struct.pack('<BIfI', 255, h(bk), 30.0, len(quadros))
            for q in quadros:
                nf += 1; corpo += struct.pack('<ffffII', 0, -100, 260, 260, 0, len(q))
                for i, (s, a, b, c, d, x, y) in enumerate(q):
                    ne += 1; corpo += struct.pack('<III7f', h(s), 0, h(s), a, b, c, d, x, y, -5 + i)
    return b'ANIM' + struct.pack('<5I', 4, ne, nf, 0, na) + corpo + struct.pack('<I', len(H)) + b''.join(struct.pack('<I', k) + st(v) for k, v in H.items())
def el(s, ex=1., ey=1., giro=0., x=0., y=0.): # escala e gira em volta do pé
    r = math.radians(giro); c, n = math.cos(r), math.sin(r); return (s, c * ex, n * ex, -n * ey, c * ey, x, y)

if __name__ == '__main__':
    MOD, WS, TMP, CHROME, DADOS = sys.argv[1:6]; sys.argv = sys.argv[:5]
    import gerar_arte as A
    from tinta import FILTROS
    P = 256; cols = 8; n = len(D.MUNDO) + len(D.CHAPEUS) + 1; alt = 1024; mundo = {**D.MUNDO, **{k[6:]: v for k, v in D.CHAPEUS.items()}, 'fx': D.efeitos}; ordem = {'creamery_front': 'creamery', 'brewer_front': 'brewer'}
    nomes = list(mundo); assert n <= 32
    # um quarto de cada vez, em 3x, para o traço ficar limpo
    im = Image.new('RGBA', (cols * P, alt))
    for l in range(4):
        s = ''.join(D.svg(mundo[k], nomes.index(ordem.get(k, k)), i % cols * P * 3, 0, P * 3) for i, k in enumerate(nomes) if i // cols == l)
        im.paste(A.foto(f'cafe{l}', f'<svg width="{cols*P*3}" height="{P*3}">{FILTROS(3)}{s}</svg>', cols * P * 3, P * 3, 'transparent').resize((cols * P, P), Image.LANCZOS), (0, l * P))
    im.save(WS + '/arte/cafe.png'); A.ktex(im, TMP + '/atlas-0', {'x': (0, 0, cols * P, alt)})
    # 256 px do desenho = L unidades do jogo; o chão (230 px na célula) fica em y = base
    TAM = {'beans': (130, 24), 'seeds': (130, 24), 'bush_empty': (300, 14), 'bush_full': (300, 14), 'bush_dead': (300, 14), 'lunchbox': (190, 20), 'lunchbox_open': (190, 20), 'pouch_large': (210, 20), 'pouch_chilled': (210, 20)}
    tam = lambda k: (290, 10) if k.startswith('creamery') else (270, 10) if k.startswith('brewer') else (246, 46) if k.startswith('spice_') else (150, 14) if k.startswith('garnish_') else TAM.get(k, (200, 36))
    sim = {}
    for i, k in enumerate(nomes):
        L, base = tam(k); x, y = i % cols * P, i // cols * P; mx, my = 1 / (cols * P), 1 / alt; cy = base - (230 / P - .5) * L
        q = (1, 0, cy, L, L, quad(0, cy, L, L, (x + 1) * mx, (x + P - 1) * mx, 1 - (y + 1) * my, 1 - (y + P - 1) * my))
        if k.startswith('garnish_'): sim['spice_' + k[8:]].append((1,) + q) # o jogo usa o quadro 1 do tempero como enfeite do prato
        else: sim[k] = [(0,) + q]
    fx = sim.pop('fx'); ix, iy = nomes.index('fx') % cols * P, nomes.index('fx') // cols * P
    for n, dx, dy, base in (('fx_vapor', 0, 0, 0), ('fx_chama_a', 128, 0, 34), ('fx_chama_b', 0, 128, 34), ('fx_gota', 128, 128, 0)): # chamas crescem a partir do pé
        sim[n] = [(0, 1, 0, -base, 128, 128, quad(0, -base, 128, 128, (ix+dx+1)*mx, (ix+dx+127)*mx, 1-(iy+dy+1)*my, 1-(iy+dy+127)*my))]
    pi = math.pi; seno = lambda t: math.sin(t * 2 * pi)
    def maquina(s, L, bocay, vara):
        u = L / 256; topo = 10 + (bocay - 200) * u - 14 # base do prato um pouco abaixo da boca
        X = lambda x: (x - 110) * u
        Y = lambda y: 10 + (y - 200) * u
        def cena(ex=1., ey=1., giro=0., tampa=0., tgiro=0., sobe=0., vgiro=0., nata=0., prato=0., frente=(), atras=()):
            b = el(s, ex, ey, giro)
            def por(n, dy=0., g=0.): e = el(n, ex, ey, giro + g); return (n, *e[1:5], b[3] * dy, b[4] * dy)
            def solto(n, x, y, kx, ky=None, g=0.): # peça pequena presa ao corpo
                e = el(n, kx, kx if ky is None else ky, g); return (n, *e[1:5], b[1] * x + b[3] * y, b[2] * x + b[4] * y)
            q = [solto(*f) for f in frente]
            if prato: q += [por(s + '_front'), ('swap_cooked', .7 * ex * prato, 0, 0, .7 * ey * prato, b[3] * topo, b[4] * topo)]
            else:
                q.append(por(s + '_lid', tampa, tgiro))
                if nata: e = el('', ex, ey * nata, giro); q.append((s + '_milk', *e[1:5], b[3] * Y(52) * (1 - nata), b[4] * Y(52) * (1 - nata)))
                if vara: q += [por(s + '_front'), por(s + '_dasher', sobe, vgiro)]
            return q + [b] + [solto(*f) for f in atras]
        def vapor(t, x, y, k=1., alto=90, vento=14): # nasce fino, cresce, sobe e some
            t %= 1; z = k * math.sin(min(1, t * 1.25) * pi) ** .7 if t < .8 else 0
            return [('fx_vapor', x + vento * t * 2 + 6 * seno(t * 1.5), y - alto * t, max(.01, z * (.42 + .22 * t)) * (-1 if vento < 0 else 1), max(.01, z * (.5 + .4 * t)), 14 * seno(t))] if z > .02 else []
        def fogo(i, k): # duas chamas trocando de forma
            r = []
            for x, f in ((-24, 0), (22, 3)): r.append(('fx_chama_' + 'ab'[((i + f) // 5) % 2], x, Y(196), .42 * k * (1 + .10 * seno((i + f) / 12)), .52 * k * (1 + .22 * seno((i + f * 2) / 8)), 5 * seno((i + f) / 16)))
            return r
        def labareda(i): # preparo: fogo lambendo o ferro
            r = []
            for x, f, k in ((-40, 0, .40), (34, 4, .44), (-6, 8, .36)): r.append(('fx_chama_' + 'ab'[((i + f) // 4) % 2], x, Y(200), k * (1 + .10 * seno((i + f) / 12)), k * 1.35 * (1 + .20 * seno((i + f * 2) / 8)), 6 * seno((i + f) / 16)))
            return r
        def gotas(t, forca=1.): # leite espirrando da boca
            r = []
            if 0 < t < 1:
                for vx, vy, k in ((-78, 118, .30), (-46, 160, .24), (-18, 186, .18), (30, 176, .22), (58, 138, .28), (88, 104, .20)):
                    x, y = vx * t * forca, Y(56) - vy * 1.6 * t * forca + 300 * t * t * forca
                    r.append(('fx_gota', x, y, k * min(1, (1 - t) * 3), None, math.degrees(math.atan2(-vx, vy * 1.6 - 600 * t)) if t < .45 else (18 if vx > 0 else -18)))
            return r
        amola = lambda i, a=.10: (1 + a * seno(i / 10) * (1 - i / 11), 1 - a * 1.2 * seno(i / 10) * (1 - i / 11))
        def bate(i, **k): return cena(*amola(i), tampa=0 if k else -16 * math.sin(min(1, i / 6) * pi), **k)
        if vara:
            def parada(i): # 96 quadros: o bastão respira e uma gota escorre do pescoço
                t = max(0, (i - 30) / 46); g = [('fx_gota', X(146), Y(66) + 74 * t * t, .17 * min(1, t * 6) * min(1, (1 - t) * 6))] if 0 < t < 1 else []
                return cena(1 + .006 * seno(i / 48), 1 - .008 * seno(i / 48), sobe=-5 - 5 * seno(i / 48), vgiro=1.2 * seno(i / 96), frente=g)
            def forca(i): # 20 quadros por batida: sobe devagar, desce de uma vez
                q = i % 20; alto = -52 * (math.sin(q / 13 * pi / 2) if q <= 13 else max(0, 1 - ((q - 13) / 3) ** 2) if q < 16 else 0) + (6 if q in (16, 17) else 0)
                imp = math.sin((q - 16) / 4 * pi) if q >= 16 else 0; sobra = max(0, 1 - q / 5) * seno(q / 5) if q < 5 else 0
                puxa = .035 * math.sin(min(1, q / 13) * pi) if q < 14 else 0; l = 1 if i < 20 else -1
                t = (q - 16) / 17 if q >= 16 else (q + 4) / 17
                return cena(1 - puxa + .10 * imp - .03 * sobra, 1 + puxa - .12 * imp + .04 * sobra, l * (1.8 * math.sin(min(1, q / 13) * pi) if q < 14 else 0), tampa=-9 * max(0, sobra) - (5 if q == 18 else 0), tgiro=l * 5 * sobra, sobe=alto, vgiro=l * 1.5 * math.sin(min(1, q / 16) * pi), nata=.85 + .35 * imp + .12 * sobra, frente=gotas(t))
            loop = [forca(i) for i in range(40)]; idle = [parada(i) for i in range(96)]
            cheio = [cena(prato=1 + .012 * seno(i / 60)) for i in range(60)]
            fim = lambda i: gotas((i + 1) / 16, 1.15)
        else:
            def parada(i): return cena(frente=vapor(i / 96, X(27), Y(56), .55, 70) + vapor(i / 96 + .5, X(27), Y(56), .42, 60), atras=fogo(i, .5))
            def forca(i): # 48 quadros: ferve, treme e a tampa salta
                q = i % 24; salto = math.sin(q / 7 * pi) if q < 7 else .45 * math.sin((q - 7) / 5 * pi) if q < 12 else .25 * abs(seno(q / 6)); l = 1 if i < 24 else -1
                v = []
                for k in range(4): v += vapor(i / 24 + k / 4, X(27), Y(56), 1.45, 120, -18)
                for d in (-1, 1): v += vapor((q - 1) / 24 if q else 0, d * 34, Y(54), .7, 60, d * 26)
                inch = .03 * seno(i / 12)
                return cena(1 + inch + (.03 if q < 2 else 0), 1 - inch * 1.2 - (.05 if q < 2 else 0), 1.3 * seno(i / 6), tampa=-24 * salto, tgiro=l * 11 * salto * math.cos(q / 7 * pi), frente=labareda(i) + v, atras=fogo(i, 1.))
            loop = [forca(i) for i in range(48)]; idle = [parada(i) for i in range(96)]
            cheio = [cena(prato=1, frente=vapor(i / 96, X(27), Y(56), .6, 70) + vapor(i / 96 + .5, X(27), Y(56), .45, 60), atras=fogo(i, .5)) for i in range(96)]
            fim = lambda i: sum((vapor((i + 2) / 20 - a, d, Y(60), 1.1, 110, d * .5) for a, d in ((0, -34), (.08, 0), (0, 36)) if (i + 2) / 20 > a), []) if i < 18 else []
        entra = [cena(.3 + .7 * min(1, i / 7) + .12 * math.sin(min(1, i / 12) * pi), .2 + .8 * min(1, i / 9) + .16 * math.sin(max(0, i - 4) / 10 * pi)) for i in range(15)] + [idle[0]]
        pronto = [cena(*amola(min(i, 10), .13), prato=.25 + .75 * min(1, i / 5) + .18 * math.sin(min(1, i / 9) * pi), frente=fim(i)) for i in range(18)]
        some = [[e[:1] + tuple(v * 1 for v in e[1:]) for e in cena(1 + .3 * i / 14, max(.05, 1 - i / 14))] for i in range(15)]
        return {'idle_empty': idle, 'cooking_pre_loop': loop[:20], 'cooking_loop': loop, 'cooking_pst': pronto, 'idle_full': cheio, 'hit_empty': [bate(i) for i in range(11)], 'hit_cooking': [bate(i) for i in range(11)], 'hit_full': [bate(i, prato=1) for i in range(11)],
                'place': entra, 'idle_ground': [cena(.72, .72)], 'collapse': [cena(1 - .28 * i / 9, 1 - .28 * i / 9 - .15 * math.sin(i / 9 * pi)) for i in range(10)], 'burnt_collapse': some}
    def vento(s): return [[(s, 1, 0, -.028 * math.sin(i / 60 * math.pi * 2), 1 + .012 * math.sin(i / 60 * math.pi * 2), 0, 0)] for i in range(60)]
    def mexe(s, a=.09): return [[el(s, 1 + a * math.sin(i / 12 * math.pi * 3) * (1 - i / 12), 1 - a * math.sin(i / 12 * math.pi * 3) * (1 - i / 12))] for i in range(13)]
    bancos = {'warly_creamery': maquina('creamery', 290, 64, True), 'warly_brewer': maquina('brewer', 270, 62, False),
        'warly_coffeebush': {'idle_full': vento('bush_full'), 'idle_empty': vento('bush_empty'), 'picked': mexe('bush_empty'), 'grow': mexe('bush_full', .14), 'shake': mexe('bush_full'),
            'place': [[el('bush_empty', .2 + .8 * i / 11, .1 + .9 * i / 11 + .12 * math.sin(i / 11 * math.pi))] for i in range(12)], 'dead': [[el('bush_dead')]], 'die': mexe('bush_dead')},
        'warly_lunchbox': {'closed': mexe('lunchbox', .05), 'open': mexe('lunchbox_open', .05)}, 'warly_pouch_large': {'anim': [[el('pouch_large')]]}, 'warly_pouch_chilled': {'anim': [[el('pouch_chilled')]]},
        'warly_coffee_beans': {'idle': [[el('beans')]]}, 'warly_coffee_seeds': {'idle': [[el('seeds')]]}}
    with zipfile.ZipFile(MOD + '/anim/warly_cafe.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(TMP + '/atlas-0.tex', 'atlas-0.tex'); z.writestr('build.bin', build('warly_cafe', sim)); z.writestr('anim.bin', anim(bancos))
    # tucano: corpo do corvo do DST, com bico desenhado para este mod
    sys.path.insert(0, aqui); from ler_klei import ler, tex
    zc = zipfile.ZipFile(DADOS + '/anim/crow_build.zip'); b = ler(zc.read('build.bin')); at = tex(zc.read('atlas-0.tex'))
    at = Image.frombytes('RGBa', at.size, at.tobytes()).convert('RGBA') # volta para cor normal; ktex multiplica de novo
    o = 'stroke="#120c0a" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    def bico(ab): return f'<path d="M8 44C16 8 80 0 118 44c-26-10-54-8-78 2z" fill="#ffc83a" {o}/><path d="M30 24c20-10 44-8 60 4" fill="none" stroke="#fff0b0" stroke-width="5" stroke-linecap="round"/><path d="M104 30c8 5 12 10 14 15-8-4-14-5-20-6z" fill="#120c0a"/><path transform="rotate({ab} 12 46)" d="M10 46c30 6 66-6 104 2-30 16-80 20-104-2z" fill="#e8742b" {o}/>'
    fr = [(0, 0), (1, 8), (2, 3)]
    bc = A.foto('bico', '<svg width="768" height="160" viewBox="0 0 384 80">' + ''.join(f'<g transform="translate({i*128} 6)">{bico(a)}</g>' for i, a in fr) + '</svg>', 768, 160, 'transparent').resize((384, 80), Image.LANCZOS)
    tela = Image.new('RGBA', (512, 1024)); tela.paste(at, (0, 0)); tela.paste(bc, (4, 540)); A.ktex(tela, TMP + '/atlas-0', {'x': (0, 0, 512, 1024)}); tela.save(WS + '/arte/tucano.png')
    sim = {}
    for n, h, fs in b['sy']:
        nv = []
        for num, dur, x, y, w, hh, a, q in fs: nv.append((num, dur, x, y, w, hh, [(vx, vy, vz, u, .5 + v / 2, c) for vx, vy, vz, u, v, c in b['V'][a:a + q]]))
        if n == 'crow_beak': # maior que o do corvo, preso na mesma base
            nv2 = []
            for i, (num, dur, x, y, w, hh, _) in enumerate(nv):
                L, T = 62, 39; esq = x - w / 2 - 3; cx, cy = esq + L / 2, y + 2; k = i % 3
                nv2.append((num, dur, cx, cy, L, T, quad(cx, cy, L, T, (4 + k * 128) / 512, (4 + k * 128 + 124) / 512, 1 - 540 / 1024, 1 - 618 / 1024)))
            nv = nv2
        sim[n] = nv
    print('bico do corvo:', [(round(f[2]), round(f[3]), round(f[4]), round(f[5])) for n, h, fs in b['sy'] if n == 'crow_beak' for f in fs])
    with zipfile.ZipFile(MOD + '/anim/warly_toucan_build.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(TMP + '/atlas-0.tex', 'atlas-0.tex'); z.writestr('build.bin', build('warly_toucan_build', sim))
