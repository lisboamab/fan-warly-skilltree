"""Desenhos do mod em 220x210, com o chão em y=200. O ícone e o item no chão usam o mesmo desenho."""
import tinta as T
from tinta import R, risco, riscos, franja, forma, traco, mancha, elipse, brilho, chao, PRETO
V, V2, V3, VL = '#8a2d31', '#5d1c22', '#35100f', '#a63d3e' # esmalte vermelho do Warly
M, M2, ML = '#9a7350', '#5f4530', '#b98f66' # madeira
F, F2, FL = '#55555a', '#333338', '#85858b' # ferro
def pe(x0, y0, x1, y1, l=9, esc=False): # pé de madeira
    d = f'M{x0-l*.7} {y0}L{x1-l} {y1}L{x1+l} {y1+3}L{x0+l*.7} {y0}z'
    s = ''.join(risco(x0+(x1-x0)*k-l, y0+(y1-y0)*k+3, x0+(x1-x0)*k+l*R.uniform(-.1, .7), y0+(y1-y0)*k-1, 1.7) for k in (.25, .42, .58, .74, .88))
    return forma(d, M2 if esc else M, s + mancha(f'M{x0+l*.2} {y0}L{x1+l*.3} {y1+4}L{x1+l} {y1+4}L{x0+l} {y0}z', '#2c1d14', .55), 6)
def esmalte(x0, x1, y0, y1, meio, b=-14): # pinceladas do esmalte
    return riscos(x0+10, y0, x1-10, meio, 16, (22, 70), (.8, 2.2), b) + riscos(x0, meio, x1, y1, 26, (26, 80), (1.2, 3.2), b)
def boca(cx, cy, rx, ry, cor=V3): return forma(elipse(cx, cy, rx, ry), cor, franja(cx-rx, cx+rx, cy-ry, 20, (ry*.9, ry*2), (1.5, 3)) + mancha(f'M{cx-rx} {cy-ry}h{2*rx}v{ry*.8}h-{2*rx}z', PRETO, .75), 6)
# ---------------- batedeira
def _bat_corpo():
    d = 'M74 66C75 84 45 92 42 122C40 152 62 172 110 173C158 172 180 152 178 122C175 92 145 84 146 66z'
    i = mancha('M36 122C70 137 150 137 184 122V180H36z', V2) + mancha('M150 70C156 90 172 96 170 126C168 150 140 168 110 172L190 180V60z', V3, .55) + esmalte(42, 178, 92, 172, 124) + riscos(80, 70, 140, 88, 8, (16, 40), (.8, 2), -10)
    i += traco('M40 121C70 137 150 137 180 121', 5) + brilho(64, 98, 24, -4) + brilho(70, 138, 22, 5) + franja(48, 172, 176, 16, (6, 18), (2, 4), True)
    alca = lambda s: forma(f'M{110-s*66} 104C{110-s*92} 98 {110-s*96} 128 {110-s*68} 126C{110-s*78} 118 {110-s*78} 110 {110-s*66} 104z', V2, riscos(20, 100, 200, 128, 10, (10, 24)), 6)
    return chao(110, 200, 180) + pe(110, 160, 110, 192, 8, True) + pe(72, 158, 56, 198) + pe(148, 158, 164, 198) + alca(1) + alca(-1) + forma(d, V, i, 8) + forma('M70 62C70 80 150 80 150 62V54C150 72 70 72 70 54z', VL, riscos(72, 60, 148, 78, 9, (14, 40), (.8, 2), -16), 6) + boca(110, 57, 38, 11)
def _bat_nata(): return forma('M78 52C84 44 136 44 142 52C148 58 140 64 134 63C132 74 122 74 121 65C112 68 104 68 98 66C97 84 84 82 85 65C76 64 72 57 78 52z', '#e9e0cb', riscos(80, 56, 140, 68, 8, (10, 26), (.8, 2), -10, 0, '#a99c80'), 5)
def bat_base(): return _bat_corpo()
def bat_tampa():
    return forma('M68 54C70 34 150 34 152 54C152 68 68 68 68 54z', V, riscos(72, 44, 148, 62, 12, (20, 50), (.8, 2.2), -14) + mancha('M66 56C90 68 130 68 156 54V74H66z', V2, .9) + brilho(84, 40, 14, -2), 7) + forma('M90 42C90 33 130 33 130 42C130 49 90 49 90 42z', F, riscos(92, 38, 128, 46, 6, (10, 24), (.8, 1.8)) + mancha('M96 37h12v3H96z', FL), 5)
def bat_vara():
    v = forma('M103 112L105 0H115L117 112z', M, ''.join(risco(100, y, 112, y-2, 1.5) for y in range(4, 112, 8)) + mancha('M111 0h8v114h-8z', '#2c1d14', .5), 5)
    return v + forma('M80 -2C78 -13 142 -13 140 -2C141 8 79 8 80 -2z', M, riscos(82, -8, 138, 4, 8, (14, 36), (.8, 2)) + mancha('M78 0h64v10H78z', '#2c1d14', .45), 6)
def bater(): return bat_base() + bat_vara() + _frente(bat_base, 110, 57, 38, 11) + bat_tampa()
# ---------------- cafeteira
def cafe_base():
    d = 'M80 58C76 92 58 112 54 142C54 164 166 164 166 142C162 112 144 92 140 58z'
    i = mancha('M50 118C80 130 140 130 170 118V170H50z', V2) + mancha('M128 56C132 92 150 112 146 160H180V56z', V3, .55) + esmalte(58, 164, 66, 160, 118) + traco('M60 117C84 130 136 130 160 117', 4.5) + brilho(80, 78, 32, -9) + brilho(68, 128, 20, 1) + franja(58, 162, 163, 14, (6, 16), (2, 4), True)
    bico = forma('M70 126C44 122 46 84 22 70L36 58C60 66 60 92 78 98z', V, riscos(26, 66, 76, 122, 14, (12, 30), (1, 2.4), 8, 50) + mancha('M66 130C40 122 44 90 24 74L20 90L50 140z', V2), 7) + forma(elipse(29, 64, 9, 6), V3, '', 5)
    asa = forma('M142 74C190 54 206 122 158 132L156 120C184 112 176 76 144 88z', M, riscos(146, 70, 196, 130, 14, (10, 22), (1, 2.2), 0, 40) + mancha('M176 70C200 90 190 124 158 134V126C182 116 184 90 170 72z', '#2c1d14', .5), 7)
    brasa = forma('M84 190C82 182 94 178 100 182C104 174 118 174 122 182C130 178 140 184 136 191z', '#3a2620', mancha('M94 186h10v5h-10zM112 182h10v6h-10zM126 187h8v4h-8z', '#d9652a') + riscos(86, 182, 134, 192, 6, (8, 20)), 5)
    ferro = forma('M42 146C42 172 178 172 178 146L178 158C176 182 44 182 42 158z', F2, riscos(44, 156, 176, 178, 14, (16, 44), (1, 2.4), -10) + mancha('M58 164h22v4H58z', FL, .7), 6)
    return chao(110, 200, 180) + pe(110, 164, 110, 190, 7, True) + brasa + pe(56, 164, 44, 198, 8) + pe(164, 164, 176, 198, 8) + asa + bico + forma(d, V, i, 8) + ferro + boca(110, 57, 32, 9)
def cafe_tampa(): return forma('M74 58C78 26 142 26 146 58C142 68 78 68 74 58z', V, riscos(78, 40, 142, 62, 14, (18, 46), (.8, 2.2), -16) + mancha('M72 58C90 68 130 68 150 56V74H72z', V2) + mancha('M126 34C140 42 144 56 140 66L152 60V30z', V3, .55) + brilho(92, 38, 16, -4), 7) + forma('M99 32C92 14 128 14 121 32C116 36 104 36 99 32z', F, mancha('M103 20h7v4h-7z', FL) + riscos(98, 22, 122, 34, 5, (8, 16)), 6)
def cafeteira(): return cafe_base() + cafe_tampa()
def _frente(f, cx, cy, rx, ry): # só a parte da frente da boca, para o prato ficar dentro
    return f'<clipPath id="fr{int(cx+cy+rx+ry)}{f.__name__}"><path d="M-20 {cy}H{cx-rx}A{rx} {ry} 0 0 0 {cx+rx} {cy}H240V230H-20z"/></clipPath><g clip-path="url(#fr{int(cx+cy+rx+ry)}{f.__name__})">{f()}</g>'
# ---------------- pé de café
def arbusto(graos=False, seco=False):
    a, b, c = ('#6a5a4a', '#40352b', '#8d7a63') if seco else ('#8f2f3a', '#4d1624', '#c05a4c'); s = chao(110, 200, 190, 26)
    def folha(x, y, w, h, i):
        d = f'M{x} {y-h}C{x-w*.5} {y-h*.8} {x-w*1.1} {y-h*.3} {x-w*.6} {y+4}Q{x} {y+12} {x+w*.6} {y+4}C{x+w*1.1} {y-h*.3} {x+w*.5} {y-h*.8} {x} {y-h}z'
        n = mancha(f'M{x+2} {y-h}C{x+w} {y-h*.6} {x+w} {y} {x+4} {y+12}H{x+w*1.3}V{y-h}z', b) + ''.join(risco(x, y-h*k, x-w*.7, y-h*k-h*.13, 1.8, PRETO, 3) + risco(x, y-h*k, x+w*.7, y-h*k-h*.13, 2.2, PRETO, -3) for k in (.12, .3, .47, .63)) + risco(x-w*.45, y-h*.25, x-w*.1, y-h*.8, 2.6, c, -3) + franja(x-w, x+w, y+10, 9, (12, 32), (2, 4), True)
        return f'<g transform="rotate({i} {x} {y})">' + forma(d, a, n + traco(f'M{x} {y+6}V{y-h*.86}', 2.6), 7) + '</g>'
    if seco: L = ((80, 176, 24, 78, -34), (142, 176, 24, 78, 36), (110, 172, 26, 96, 5), (58, 194, 22, 60, -58), (164, 194, 22, 60, 60), (92, 198, 24, 58, -14), (130, 198, 24, 56, 18))
    else: L = ((110, 134, 26, 106, 0), (78, 150, 27, 96, -20), (144, 150, 27, 96, 20), (52, 176, 25, 82, -38), (168, 176, 25, 82, 38), (112, 172, 31, 100, 2), (78, 188, 27, 78, -14), (146, 188, 27, 78, 14), (112, 200, 28, 66, 0))
    for p in L: s += folha(*p)
    if graos:
        for x, y in ((110, 40), (64, 74), (154, 72), (92, 96), (134, 104), (36, 122), (186, 124), (66, 142), (158, 142), (112, 134)):
            for dx, dy in ((-7, 1), (7, 4), (1, -8)): s += forma(elipse(x+dx, y+dy, 7.5, 7.5), '#c9b27c', mancha(elipse(x+dx+4, y+dy+4, 7, 7), '#7d6a3f') + mancha(elipse(x+dx-2, y+dy-3, 2, 2), '#efe0b4'), 4)
    return s
def _grao(x, y, r, g, a, b, c): return f'<g transform="translate({x} {y}) rotate({r}) scale({g})">' + forma('M-25 2C-24-22 22-24 26-1C24 22-20 22-25 2z', a, mancha('M-28 6C-10 14 14 14 30-2V28H-28z', b) + riscos(-20, 4, 20, 16, 7, (10, 22), (.8, 2), -10) + risco(-14, -9, 6, -13, 2.6, c, -2), 6) + risco(-22, 3, 23, -2, 4, PRETO, 0) + '</g>'
def graos(): return chao(110, 196, 190) + ''.join(_grao(x, y, r, 1.2, '#6b412a', '#3a2016', '#a9795a') for x, y, r in ((72, 136, -22), (148, 134, 26), (110, 116, 78), (46, 174, 12), (176, 174, -18), (90, 164, 34), (134, 168, -32), (112, 186, 2)))
def sementes():
    f = lambda d, i, a='#66843f': forma(d, a, i, 6)
    s = chao(110, 196, 180) + traco('M108 138C102 104 112 84 116 64', 13) + traco('M108 138C102 104 112 84 116 64', 5.5, '#7b9a4c')
    s += f('M116 68C78 78 48 54 46 14C70 22 84 22 98 34C112 44 118 52 116 68z', mancha('M46 14C80 40 100 52 116 68L60 80L30 40z', '#3f5a2a') + ''.join(risco(66+i*13, 32+i*10, 56+i*15, 46+i*7, 2) for i in range(4)) + risco(50, 18, 114, 66, 2.6)) + f('M116 68C112 34 140 10 184 14C184 34 178 38 172 50C160 66 136 72 116 68z', mancha('M184 14C158 40 134 54 116 68L150 90L200 40z', '#3f5a2a') + ''.join(risco(164-i*12, 30+i*9, 172-i*14, 44+i*7, 2) for i in range(4)) + risco(180, 18, 118, 66, 2.6), '#7b9a4c')
    return s + ''.join(_grao(x, y, r, g, '#a8b06a', '#66703a', '#dde0a6') for x, y, r, g in ((62, 176, -18, 1.25), (160, 178, 20, 1.25), (110, 154, 10, 1.5)))
# ---------------- laticínios e café
def iogurte():
    d = 'M50 66C54 130 58 172 66 190C84 202 138 202 154 190C162 172 166 130 170 66z'
    i = mancha('M54 98C80 90 96 108 116 100C136 92 150 104 168 96V204H50z', '#c8717f') + mancha('M56 128C90 142 124 122 168 134V204H50z', '#a54a60') + riscos(64, 104, 156, 190, 18, (14, 40), (1, 2.4), -10, 0, '#6e2438') + mancha('M146 60C146 130 140 172 128 206H190V60z', '#1d1216', .38) + mancha('M66 82h9l8 88h-9zM82 82h4l7 70h-4z', '#fff', .6) + franja(62, 158, 200, 14, (8, 22), (2, 4), True)
    copo = forma(d, '#a9b3b1', i, 8)
    topo = forma('M42 68C40 50 62 52 66 44C82 34 96 42 108 34C126 32 134 44 150 44C164 46 180 54 178 68C160 82 60 82 42 68z', '#e6ddcf', mancha('M42 68C80 80 140 78 180 62V90H40z', '#a59a90') + riscos(56, 50, 166, 74, 14, (14, 36), (.9, 2.2), -14), 7)
    fr = lambda x, y, a, b: forma(elipse(x, y, 17, 16), a, mancha(elipse(x+8, y+9, 16, 14), b) + mancha(elipse(x-6, y-6, 4, 3), '#f2d8d0') + riscos(x-10, y, x+14, y+12, 4, (8, 16), (.8, 1.8), -20), 5.5)
    colher = forma('M146 52L184 0L194 6L158 58z', F, riscos(150, 4, 190, 54, 7, (14, 30), (.8, 1.8), 0, -54) + risco(154, 46, 184, 6, 2, FL), 5.5)
    return chao(110, 198, 170) + copo + colher + topo + fr(82, 40, '#9e2c37', '#5a141f') + fr(108, 28, '#ab3a3e', '#661a22') + fr(112, 50, '#4b4a7d', '#262546') + forma('M116 16C122-4 142-6 152 2C146 16 132 20 116 16z', '#5b7a3a', risco(118, 14, 148, 2, 2) + riscos(120, 4, 148, 16, 4, (6, 14)), 5)
def doce():
    d = 'M58 72C38 84 38 100 38 120V178C40 200 180 200 182 178V120C182 100 182 84 162 72z'
    i = mancha('M150 70C176 90 164 140 158 204H196V70z', '#4a2210', .75) + riscos(44, 96, 176, 190, 24, (18, 54), (1, 2.6), -8, 0, '#4a2210') + mancha('M54 100h10v70h-10zM68 102h5v56h-5z', '#f0cda0', .55) + franja(44, 178, 198, 18, (8, 24), (2, 4), True)
    pano = forma('M46 44C80 34 140 34 174 44L190 82C176 74 170 92 158 84C146 78 138 96 124 86C112 78 102 98 90 86C76 78 66 94 56 84C48 78 40 88 30 84z', '#c9b896', ''.join(risco(60+x*20, 48, 48+x*25, 88, 2.2, PRETO, R.uniform(-3, 3)) for x in range(6)) + mancha('M150 36L200 90H150z', '#6d5c42', .6) + ''.join(traco(f'M{y} 40L{y-20+(y-110)*.4} 90', 2.4, '#8a3b34') for y in (76, 110, 144)), 7)
    corda = traco('M56 56C84 66 136 66 164 56', 11) + traco('M56 56C84 66 136 66 164 56', 5, '#a08050') + ''.join(risco(62+k*12, 54, 67+k*12, 64, 1.6) for k in range(9))
    rot = forma('M76 118L146 114L150 160L74 162z', '#cdbd9c', riscos(80, 146, 146, 160, 7, (12, 32), (.8, 1.8)) + mancha('M112 152C88 138 96 118 112 128C128 116 138 136 112 152z', '#8a2d31'), 5.5)
    pingo = forma('M118 40C124 26 104 22 112 8C120-2 134 8 128 18C140 26 134 38 130 42z', '#b06a2f', mancha('M124 8C132 20 130 34 122 44H140V4z', '#6a3512') + risco(114, 12, 120, 34, 2, '#eec48c'), 5.5)
    return chao(110, 198, 190) + forma(d, '#8a4d22', i, 8) + pingo + pano + corda + rot
def brie():
    folha = forma('M10 176C36 156 60 168 92 158C140 150 186 156 212 178C188 186 180 198 150 196C110 206 60 204 40 194C30 192 22 186 10 176z', '#566b3a', riscos(24, 170, 196, 198, 16, (20, 50), (1, 2.6)) + mancha('M10 184C60 196 150 194 212 180V210H10z', '#2b3a1c', .6), 6)
    lado = forma('M28 106V152C34 188 186 188 192 152V106z', '#cfc4a8', mancha('M150 108V190H200V104z', '#857a60') + franja(30, 192, 184, 24, (10, 30), (2, 4), True) + riscos(34, 126, 186, 170, 16, (16, 44), (.9, 2.2), -12), 8)
    topo = forma(elipse(110, 104, 82, 36), '#e2d9c3', riscos(44, 84, 176, 132, 22, (16, 44), (.8, 2), -8, 0, '#8e8367') + mancha('M150 72C190 90 196 120 150 138L200 140V70z', '#a99e82', .7) + ''.join(mancha(elipse(x, y, 4, 2.4), '#9b8f72') for x, y in ((62, 98), (84, 84), (96, 124), (130, 84), (54, 112))), 7)
    corte = forma('M112 106L96 134V184C126 188 158 182 182 168V128z', '#3a2415', '', 6) + forma('M112 106L98 132V176L114 150z', '#a98436', riscos(98, 120, 114, 172, 7, (10, 22), (.8, 1.8), 0, 70), 5)
    fatia = forma('M112 108L184 130C184 142 182 152 180 160L114 152z', '#d9b75c', mancha('M112 140L184 150V170H112z', '#a98436') + riscos(116, 122, 180, 154, 9, (12, 32), (.8, 2), 0, 14) + ''.join(mancha(elipse(x, y, a, a*.8), '#7a5a20') for x, y, a in ((136, 132, 5), (160, 144, 6), (128, 144, 3))), 6)
    escorre = forma('M116 152C126 150 170 156 178 160C174 172 166 166 162 176C156 186 150 172 142 174C134 188 128 168 118 170z', '#e6cb7c', riscos(120, 156, 174, 176, 6, (10, 24), (.8, 1.8), 0, 6, '#8a6a2a'), 5)
    ramo = traco('M54 78C66 64 78 62 92 40', 5) + ''.join(forma(f'M{x} {y}C{x+a} {y-14} {x+b} {y-16} {x+b*1.3:.0f} {y-6}C{x+b} {y+4} {x+a} {y+4} {x} {y}z', '#5b7a3a', risco(x, y, x+b, y-7, 1.8), 4.5) for x, y, a, b in ((62, 70, -10, -26), (72, 64, 10, 26), (80, 54, -8, -26), (86, 48, 10, 24), (91, 40, -4, -18), (92, 40, 6, 16)))
    return chao(110, 200, 210, 26) + folha + lado + topo + corte + fatia + escorre + ramo
def _panelinha(cor, cor2, cor3, dentro, y=92, rx=80, ry=24, fundo=184):
    d = f'M{110-rx} {y}C{110-rx+2} {fundo-20} {110-rx*.55} {fundo} 110 {fundo}C{110+rx*.55} {fundo} {110+rx-2} {fundo-20} {110+rx} {y}z'
    i = mancha(f'M{110+rx*.45} {y}C{110+rx*.5} {y+50} 120 {fundo} 90 {fundo+6}H{120+rx}V{y}z', cor2) + riscos(110-rx, y+22, 110+rx, fundo, 28, (20, 62), (1, 2.8), -18) + franja(110-rx*.7, 110+rx*.8, fundo+2, 18, (8, 26), (2, 4), True) + brilho(110-rx*.66, y+30, 30, 10)
    return forma(d, cor, i, 8) + forma(elipse(110, y, rx, ry), cor3, '', 7) + forma(elipse(110, y+3, rx-13, ry-8), *dentro)
def fondue():
    pes = pe(76, 168, 62, 198, 7) + pe(144, 168, 158, 198, 7) + forma('M92 196C90 184 102 186 104 176C112 184 116 174 120 184C132 186 128 194 126 198z', '#c85a22', mancha('M102 197C102 190 110 190 112 184C118 190 118 194 116 198z', '#eab04a'), 5)
    cabo = forma('M186 98L218 84L222 96L188 114z', M, riscos(190, 90, 218, 108, 6, (8, 20), (.8, 2), 0, -24), 6)
    q = ('#dcb04c', riscos(50, 88, 170, 106, 16, (16, 50), (.9, 2.2), -10, 0, '#8d6420') + ''.join(forma(elipse(x, y, a, a*.55), '#ecca74', '', 3) for x, y, a in ((78, 96, 9), (134, 98, 7), (146, 90, 5))), 5.5)
    pinga = forma('M46 100C56 108 74 112 90 114C90 132 80 134 78 122C74 118 70 120 70 132C68 152 54 148 56 128C56 116 46 112 46 100z', '#dcb04c', risco(62, 112, 62, 140, 2.4, '#f3dc98') + riscos(54, 108, 86, 130, 5, (6, 14), (.8, 1.8), 0, 80, '#8d6420'), 5.5)
    garfo = traco('M124 70L176 2', 11) + traco('M124 70L176 2', 4, FL) + forma('M166 14L184-8L192-2L174 20z', M, riscos(168, -4, 190, 16, 4, (8, 18), (.8, 2), 0, -50), 5)
    pao = forma('M88 66L118 48L146 62L142 88L112 100L90 90z', '#b98a4c', mancha('M112 74L146 62V92L112 102z', '#76512a') + riscos(92, 70, 142, 94, 9, (8, 20), (.8, 2)) + mancha('M88 66L118 48L146 62L112 74z', '#d3a968') + ''.join(mancha(elipse(x, y, 2.6, 1.8), '#76512a') for x, y in ((108, 62), (122, 58), (124, 66))), 6) + forma('M86 82C96 94 104 86 112 94C124 98 134 82 146 80C146 96 130 104 112 106C96 106 86 98 86 82z', '#dcb04c', riscos(90, 90, 142, 104, 5, (8, 20), (.8, 1.6), 0, 0, '#8d6420'), 5)
    return chao(110, 200, 190) + pes + cabo + _panelinha(V, V2, VL, q, 92, 80, 24, 178) + pinga + garfo + pao
def _vapor(): return ''.join(f'<g opacity="{o}">' + traco(d, 6, '#d8cfc0') + '</g>' for d, o in (('M78 50C62 36 90 28 78 10', .75), ('M108 46C92 28 122 20 106-4', .85), ('M138 50C124 36 150 30 140 12', .7)))
def _xicara(cor, cor2, cor3, liq, topo):
    pires = forma(elipse(108, 184, 92, 17), '#c4b79c', mancha('M16 186C60 206 160 206 200 184V210H16z', '#75694f') + riscos(30, 180, 190, 198, 14, (20, 56), (.9, 2.2), -8), 7)
    asa = forma('M160 104C206 88 216 152 150 156L152 142C188 138 184 108 160 118z', cor, riscos(160, 100, 204, 152, 9, (8, 20), (1, 2.2), 0, 60) + mancha('M186 104C200 126 188 150 150 160V148C184 144 188 120 178 104z', cor2), 7)
    corpo = f'<g transform="translate(-8 0)">' + _panelinha(cor, cor2, cor3, (liq, topo, 5.5), 90, 66, 20, 184) + '</g>'
    return chao(108, 198, 200) + pires + asa + corpo + _vapor()
def cafe(): return _xicara(V, V2, VL, '#2b1710', risco(66, 92, 116, 86, 3, '#7a4a2e', -3) + riscos(70, 92, 156, 106, 6, (14, 34), (.8, 2)))
def cafeleite(): return _xicara('#4c6470', '#28373f', '#6f8b96', '#a8744a', forma('M112 105C82 95 92 82 111 90C130 80 142 95 112 105z', '#e3d3b4', '', 3) + riscos(64, 86, 160, 104, 9, (12, 30), (.8, 1.8), -8, 0, '#5f3a20'))
# ---------------- temperos: monte sobre o papel, como os do jogo
def _monte(a, b, c, extra, pedra=False):
    papel = forma('M14 160C22 150 28 146 34 150L60 140H164L186 146C194 142 200 148 208 158C204 172 196 176 192 186C150 202 70 204 34 190C30 178 22 172 14 160z', '#7f7f6c', mancha('M14 172C60 200 160 200 208 170V210H14z', '#4a4a3e', .8) + riscos(24, 160, 198, 196, 14, (16, 40), (.9, 2.2), -8), 7)
    d = 'M36 176C34 166 46 162 46 152C54 150 52 138 64 136C62 124 74 122 76 112C80 100 90 104 90 92C94 80 102 86 104 74C110 64 120 68 122 80C134 80 130 94 138 98C148 100 144 114 152 118C162 122 156 134 168 138C176 142 170 154 180 158C188 164 186 172 182 176C150 192 70 192 36 176z'
    i = mancha('M112 60L118 82L128 88L126 104L140 112L134 128L146 138L136 152L142 164L126 172L118 192H200V60z', b) + mancha('M96 92L88 118L78 128L74 144L62 158L84 150L90 134L102 122z', c, .45) + riscos(56, 100, 170, 184, 26, (6, 18), (1, 2.6), -20, 20)
    for _ in range(46):
        y = R.uniform(84, 182); l = (y - 58) * .56; x = 112 + R.uniform(-l, l); r = R.uniform(1.6, 3.6)
        i += (f'<path d="M{x-r*2:.0f} {y:.0f}l{r*1.6:.1f}-{r*2:.1f} {r*2.4:.1f} {r:.1f}-{r:.1f} {r*2:.1f}z" fill="{c if x < 116 else a}" stroke="{PRETO}" stroke-width="1.6"/>' if pedra else mancha(elipse(round(x), round(y), r, r * .8), c if R.random() < .55 else PRETO))
    solto = ''.join(forma(elipse(x, y, 5, 4), a, '', 4) for x, y in ((36, 176), (188, 176), (52, 184), (170, 186)))
    return chao(110, 196, 214, 26) + papel + forma(d, a, i, 7) + solto + extra
def _chifre(x, y, g, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({g})">' + forma('M-30 14C-16 20 2 14 8-2C14-14 18-24 34-30C18-36-2-28-8-14C-14-4-22 4-30 14z', '#8d7a3a', mancha('M-30 14C-10 14 4 4 12-10L34-30L20 20z', '#4e4119') + ''.join(risco(-22+k*10, 8-k*8, -14+k*11, 14-k*8, 2.2) for k in range(5)), 6) + '</g>'
def _cristal(x, y, g, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({g})">' + forma('M-14 18L-20-4L-4-30L14-14L16 14L0 24z', '#5aa8b0', mancha('M-4-30L2 0L0 24L20 20V-20z', '#2f6f80') + mancha('M-20-4L-4-30L-2-2z', '#bfe8e6') + traco('M-20-4L2 0L14-14M2 0L0 24', 2.4), 6) + '</g>'
def _horror(x, y, g, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({g})">' + forma('M-24 18C-34-4-14-22 4-28C0-20 8-20 24-26C16-16 22-12 26-4C16-6 20 6 26 12C10 6-2 28-24 18z', '#1d1517', risco(-10, -4, 2, -8, 4, '#b8303a', 0) + traco('M-14 8L-8 3L-3 9L3 3L9 8', 3, '#b8303a'), 5) + '</g>'
TEMP = {'horn': (('#b98f3a', '#7a5a1e', '#e2c46c'), _chifre, True), 'brilliance': (('#6fb7bd', '#3c7f8e', '#d3f1ee'), _cristal, True), 'horror': (('#63252f', '#331218', '#a23a45'), _horror, False)}
def monte(n): (c, x, p) = TEMP[n]; return lambda: _monte(*c, x(74, 176, .95, -8) + x(150, 180, .72, 24), p)
def guarnicao(n): # montinho ao lado do prato temperado
    (a, b, c), x, p = TEMP[n]
    def f():
        i = mancha('M106 116L112 138L122 144L116 162L128 170L112 182L110 208H190V110z', b) + ''.join(mancha(elipse(R.randint(48, 144), R.randint(136, 196), 4, 3), c if R.random() < .6 else PRETO) for _ in range(30)) + riscos(46, 160, 150, 196, 9, (10, 26), (1.2, 3))
        return chao(106, 196, 190, 14) + forma('M26 196C34 172 56 172 64 148C78 146 82 124 100 118C116 130 122 148 134 152C142 172 160 176 164 194C130 206 60 206 26 196z', a, i, 8) + forma(elipse(16, 192, 8, 6), a, '', 5) + x(172, 164, 1.15, -10)
    return f
# ---------------- pratos de afinidade
def lunepie():
    prato = forma(elipse(110, 180, 98, 20), '#8d9399', mancha('M12 182C60 206 160 206 208 180V212H12z', '#4c5157') + riscos(22, 176, 198, 198, 14, (18, 50), (.9, 2.2), -8), 7)
    corpo = forma('M24 146C22 88 60 56 110 54C160 56 198 88 196 146C180 172 40 172 24 146z', '#a9b8bd', mancha('M136 54C184 74 190 130 150 176H210V54z', '#5f7480') + riscos(34, 90, 188, 160, 28, (18, 58), (.9, 2.6), -26) + mancha('M50 118C50 92 64 78 80 72L86 80C70 88 62 100 62 120z', '#e8f2f0', .7), 8)
    borda = forma('M14 148C20 134 32 138 40 148C48 138 60 142 66 152C76 142 90 146 96 156C104 146 118 146 124 156C132 146 146 144 154 152C160 142 174 138 180 148C188 138 202 136 206 148C208 162 196 168 184 166C140 182 80 182 36 166C24 168 12 162 14 148z', '#c3a878', mancha('M14 160C60 184 160 184 208 156V190H14z', '#7a6240') + ''.join(risco(30+k*18, 150, 34+k*18, 170, 2.2) for k in range(10)), 7)
    lua = forma('M128 66C92 66 80 112 108 128C130 138 148 126 152 114C126 118 110 92 128 66z', '#dfeeea', mancha('M96 116C112 134 140 130 154 112V140H90z', '#7db0b4') + riscos(96, 90, 140, 128, 6, (8, 20), (.8, 1.8), 0, 60), 6)
    return chao(110, 200, 200) + prato + corpo + borda + lua
def ickerjelly():
    prato = forma(elipse(110, 182, 92, 18), '#8a7a5e', mancha('M18 184C60 206 160 206 202 182V212H18z', '#4d4230') + riscos(28, 178, 192, 198, 14, (18, 50), (.9, 2.2), -8), 7)
    d = 'M40 178C34 120 48 52 108 40C170 48 188 118 180 178C172 188 162 174 152 182C142 192 134 178 122 184C110 192 102 180 92 186C80 192 72 178 62 184C52 190 44 188 40 178z'
    i = mancha('M130 40C176 70 172 140 140 192H200V40z', '#0f0a11') + riscos(50, 70, 172, 178, 30, (18, 56), (1, 3), -28, 0, '#0a0609') + mancha('M62 124C60 92 72 70 90 62L98 70C82 80 74 98 76 126z', '#76566f', .9) + mancha(elipse(70, 142, 5, 8), '#76566f') + franja(46, 176, 188, 18, (10, 34), (2, 5), True)
    olho = lambda x, y, r: forma(elipse(x, y, r, r*.92), '#d9cdb4', mancha(elipse(x+3, y+2, r*.42, r*.42), PRETO) + riscos(x-r, y+r*.3, x+r, y+r, 4, (6, 14), (.8, 1.8), -20, 0, '#75694f'), 5)
    return chao(110, 200, 190) + prato + forma(d, '#2f2030', i, 8) + olho(94, 104, 16) + olho(138, 96, 12) + olho(122, 136, 9)
# ---------------- equipamentos
def chapeu(a, b, c, gelo=False): # a bolsa do Warly é o próprio chapéu de chef
    aba = forma('M60 100C28 104 12 134 24 152C18 178 44 196 62 184C78 200 100 198 110 188C124 200 148 200 160 184C182 196 206 176 196 152C210 132 192 104 160 100z', a, mancha('M150 98C200 110 190 160 150 200H220V98z', b, .85) + ''.join(risco(66+k*11, 104, 50+k*15, 150+R.uniform(0, 34), 4.2, PRETO, (k-4)*1.2) for k in range(9)) + franja(24, 196, 196, 20, (10, 28), (2, 5), True) + mancha('M34 150C32 130 44 116 56 112L58 120C48 126 42 138 42 152z', c), 8)
    faixa = forma('M62 28L66 106C90 114 130 114 156 106L160 28z', a, mancha('M136 26L132 114H170V26z', b, .85) + riscos(68, 42, 156, 106, 20, (18, 56), (.9, 2.4), -8) + mancha('M74 48h10l2 46h-8z', c), 8)
    x = boca(111, 28, 49, 12, '#2b2524')
    if gelo: x += forma('M58 104C70 100 86 108 110 108C134 108 152 102 164 104L158 126L150 112L140 138L130 114L118 146L108 116L96 134L88 114L78 142L70 112L62 122z', '#cfe6ea', mancha('M120 100H170V150H120z', '#7fa9b8', .8) + riscos(62, 104, 160, 126, 7, (10, 24), (.8, 1.8)), 5) + ''.join(traco(f'M{cx-9} {cy}h18M{cx-5} {cy-8}l10 16M{cx+5} {cy-8}l-10 16', 3, '#e4f3f5') for cx, cy in ((92, 72), (128, 80)))
    else: x += traco('M64 88C90 98 132 98 158 88', 12) + traco('M64 88C90 98 132 98 158 88', 6, V) + forma('M100 82h20v20h-20z', '#b98f3a', mancha('M106 88h8v8h-8z', PRETO), 5)
    return chao(110, 198, 200) + aba + faixa + x
def marmita(aberta=False):
    corpo = forma('M26 104L34 182C38 194 182 194 186 182L194 104z', V, mancha('M146 104L136 196H200V104z', V3, .55) + riscos(32, 116, 188, 186, 34, (22, 66), (.9, 2.8), -5) + brilho(48, 122, 42, 3) + franja(36, 184, 194, 20, (8, 26), (2, 4), True), 8)
    if aberta: tampa = forma('M30 96L46 22H174L190 96z', V2, riscos(44, 30, 178, 92, 24, (24, 66), (1, 3)) + mancha('M54 34H166L176 88H44z', V3, .7), 7); dentro = forma('M20 104C60 90 160 90 200 104C160 118 60 118 20 104z', '#1a0d0b', '', 6) + forma('M58 100C62 82 92 82 96 100z', '#b98a4c', riscos(60, 88, 94, 98, 4, (8, 18)), 5) + forma('M112 100C112 78 154 78 158 100z', '#5b7a3a', riscos(114, 86, 156, 98, 5, (8, 18)), 5); return chao(110, 198, 200) + tampa + corpo + dentro
    alca = traco('M76 66C76 22 144 22 144 66', 17) + traco('M76 66C76 22 144 22 144 66', 7, M) + ''.join(risco(a, b, a+7, b+5, 2) for a, b in ((78, 46), (88, 34), (104, 30), (120, 31), (134, 42)))
    tampa = forma('M18 108L28 70C60 56 160 56 192 70L202 108C160 122 60 122 18 108z', V, mancha('M18 98C60 112 160 112 204 96V124H18z', V2) + riscos(30, 70, 190, 110, 22, (24, 66), (.9, 2.6), -12) + brilho(48, 72, 24, -5), 8)
    trava = forma('M94 98H128V132C122 140 100 140 94 132z', '#a8823a', mancha('M114 98h16v44h-16z', '#6a4d1c') + mancha(elipse(111, 118, 5, 6), PRETO) + riscos(96, 102, 126, 134, 5, (8, 18)), 6)
    return chao(110, 198, 200) + alca + corpo + tampa + trava
def tigela(): # Bouillabaisse da Maman
    q = ('#b5642a', riscos(50, 82, 172, 102, 14, (14, 40), (.9, 2.2), -10, 0, '#5f2c10') + ''.join(mancha(elipse(x, y, 5, 3), '#dc9a48') for x, y in ((66, 92), (90, 100), (150, 98), (128, 104))), 5.5)
    peixe = forma('M72 82C78 58 112 48 134 62C140 52 152 46 160 48C156 58 158 68 162 76C152 76 144 74 138 72C130 92 88 98 72 82z', '#8b9a9c', mancha('M72 84C100 86 126 80 140 70L160 80L130 104H72z', '#4a585c') + ''.join(risco(94+k*10, 62, 90+k*10, 82, 2, PRETO, 3) for k in range(4)) + forma(elipse(86, 74, 5, 5), '#e6dcc6', mancha(elipse(86, 74, 2, 2), PRETO), 3), 6)
    cam = forma('M44 88C40 66 62 58 72 70C62 70 58 78 62 88z', '#c4694c', ''.join(risco(44+k*6, 66+k, 54+k*4, 78, 1.8) for k in range(4)), 5)
    tom = forma('M140 92C142 74 172 72 176 90C168 100 148 102 140 92z', '#9e2c37', mancha('M160 76L180 100H150z', '#5a141f') + risco(148, 82, 158, 79, 2.4, '#e0a090'), 5)
    folha = ''.join(forma(f'M{x} {y}C{x-4} {y-16} {x+12} {y-22} {x+20} {y-18}C{x+18} {y-6} {x+10} {y} {x} {y}z', '#5b7a3a', risco(x, y, x+17, y-15, 1.8), 4.5) for x, y in ((112, 98), (124, 100)))
    alca = lambda s: forma(f'M{110+s*76} 98C{110+s*104} 88 {110+s*104} 126 {110+s*70} 126L{110+s*72} 114C{110+s*88} 114 {110+s*88} 104 {110+s*76} 108z', '#2f6a68', riscos(10, 94, 210, 126, 10, (8, 20)), 6)
    cor = forma('M112 164C88 148 96 130 112 140C128 128 138 146 112 164z', '#c9b896', riscos(98, 140, 128, 160, 4, (8, 18), (.8, 1.6)), 4.5)
    return chao(110, 192, 190) + alca(1) + alca(-1) + _panelinha('#2f6a68', '#17393b', '#4b8a84', q, 92, 82, 25, 190) + peixe + cam + tom + folha + cor
def mesa():
    return chao(110, 200, 210) + pe(42, 130, 34, 196, 9) + pe(178, 130, 186, 196, 9) + forma('M20 92C60 78 160 78 200 92L212 146C196 134 186 158 172 148C156 138 146 160 130 150C116 140 104 160 90 150C74 140 64 158 48 148C34 140 24 156 8 146z', V, ''.join(traco(f'M{110+k*20} 78L{110+k*26} 160', 2.4, VL) for k in range(-4, 5)) + riscos(20, 100, 200, 156, 22, (20, 50), (1, 2.6), -8) + franja(20, 200, 92, 16, (20, 50), (1.5, 3)), 8) + f'<g transform="translate(55 -14) scale(.5)">{marmitinha()}</g>'
def marmitinha(): return forma('M20 190C20 90 60 60 110 58C160 60 200 90 200 190C150 206 70 206 20 190z', FL, mancha('M140 58C190 90 180 160 150 206H210V58z', F2) + riscos(30, 90, 190, 190, 22, (24, 70), (1.4, 3.6), -24), 11) + forma(elipse(110, 46, 16, 14), F, '', 9)
def tucano():
    corpo = forma('M56 128C50 72 84 30 126 34C160 40 168 78 156 108C146 150 116 182 84 182C62 180 56 156 56 128z', '#241e24', riscos(58, 60, 156, 178, 34, (14, 40), (1.2, 3), 0, 62, '#0a0708') + riscos(64, 70, 120, 170, 9, (12, 30), (1, 2), 0, 62, '#5c5160'), 8)
    asa = forma('M58 118C80 98 112 110 112 134C100 162 66 182 34 194C40 176 44 150 58 118z', '#332a35', ''.join(risco(60+k*10, 120+k*3, 42+k*13, 184-k*9, 3) for k in range(5)) + riscos(56, 116, 104, 160, 6, (10, 24), (1, 2), 0, 110, '#6a5d70'), 7)
    peito = forma('M112 78C134 64 158 78 156 100C148 124 122 128 112 114C104 100 104 86 112 78z', '#dcd0b6', ''.join(risco(114+k*7, 78+k*2, 112+k*6, 100+k*4, 2) for k in range(5)) + mancha('M112 112C130 122 148 116 158 98V130H112z', '#8f8468', .8), 6)
    bico = forma('M140 90C166 88 188 90 206 106C198 116 160 112 142 104z', '#b5541f', riscos(146, 94, 200, 110, 7, (12, 30), (1, 2)), 6) + forma('M136 52C176 26 216 56 212 104C200 86 172 84 140 92z', '#d9a12c', mancha('M140 92C170 78 200 80 214 106L210 74C184 66 160 72 138 82z', '#96621a') + riscos(146, 54, 204, 92, 12, (14, 34), (.9, 2.2), -16, 14) + mancha('M150 54C168 44 184 46 194 56L188 60C176 54 166 54 154 60z', '#f6dc96') + mancha('M200 76C214 86 214 100 212 106C206 96 200 92 192 90z', PRETO), 7)
    return chao(100, 200, 170) + traco('M92 176V200M84 202l8-4 10 4M122 170V200M114 202l8-4 10 4', 6) + asa.replace('zz', 'z') + corpo + asa + peito + bico + forma(elipse(130, 60, 12, 11), '#d8cdb0', mancha(elipse(132, 60, 4.500, 4.500), PRETO), 5)
PRATOS = {'warly_yogurt': iogurte, 'warly_dulce': doce, 'warly_brie': brie, 'warly_fondue': fondue, 'warly_coffee': cafe, 'warly_cafeaulait': cafeleite, 'warly_lunepie': lunepie, 'warly_ickerjelly': ickerjelly}
MUNDO = {'creamery': bat_base, 'creamery_front': lambda: _frente(bat_base, 110, 57, 38, 11), 'creamery_lid': bat_tampa, 'creamery_dasher': bat_vara, 'creamery_milk': _bat_nata,
    'brewer': cafe_base, 'brewer_front': lambda: _frente(cafe_base, 110, 57, 32, 9), 'brewer_lid': cafe_tampa,
    'bush_empty': arbusto, 'bush_full': lambda: arbusto(True), 'bush_dead': lambda: arbusto(False, True), 'beans': graos, 'seeds': sementes, 'lunchbox': marmita, 'lunchbox_open': lambda: marmita(True),
    **{'spice_' + n: monte(n) for n in TEMP}, **{'garnish_' + n: guarnicao(n) for n in TEMP}, **PRATOS}
def efeitos(): # quatro peças pequenas numa célula: vapor, duas chamas e a gota de leite
    vapor = mancha('M58 118C34 104 40 86 56 74C72 62 70 50 54 40C44 32 48 16 66 8C62 20 66 26 78 34C98 48 94 68 78 80C64 90 60 100 72 112C70 118 64 120 58 118z', '#e6dfd2', .5) + mancha('M62 108C48 98 52 88 64 78C80 66 80 52 64 40C58 34 56 26 60 18C64 30 74 32 82 42C92 56 84 68 72 78C60 88 56 98 62 108z', '#fffaf0', .55) + risco(84, 96, 92, 70, 3, '#e6dfd2', 5, .5) + risco(38, 62, 44, 40, 3, '#e6dfd2', -4, .5)
    def fogo(d, i): return forma(d, '#c4521f', mancha(i, '#e8a63c') + riscos(40, 40, 90, 92, 6, (10, 24), (1, 2), 0, 80, '#7a2a10'), 5.5)
    a = fogo('M36 92C26 70 44 62 44 38C58 44 60 54 62 60C68 48 66 34 74 22C78 44 98 60 92 92C80 102 48 102 36 92z', 'M50 94C44 78 58 74 62 64C68 76 82 78 78 94z')
    b = fogo('M36 92C30 74 40 66 36 48C50 52 54 62 56 68C58 54 52 40 60 26C70 40 72 52 76 60C82 54 84 46 88 40C94 60 98 74 92 92C80 102 48 102 36 92z', 'M50 94C48 82 56 80 58 70C68 78 82 80 78 94z')
    gota = forma('M64 24C76 46 88 58 86 74C82 94 46 94 42 74C40 58 52 46 64 24z', '#e9e0cb', mancha('M70 24C84 50 82 76 60 90H92V24z', '#b3a88f'), 6)
    return ''.join(f'<g transform="translate({x-18} {y-30})">{f}</g>' for f, x, y in ((vapor, 0, 0), (a, 128, 0), (b, 0, 128), (gota, 128, 128)))
CHAPEUS = {'warly_pouch_large': lambda: chapeu('#b58a5c', '#6e4d2f', '#e0bd90'), 'warly_pouch_chilled': lambda: chapeu('#7f9fae', '#456371', '#cfe3ea', True)}
ICONE = {'warly_bouillabaisse': tigela, 'warly_creamery_item': bater, 'warly_brewer_item': cafeteira, 'warly_coffee_beans': graos, 'warly_coffee_seeds': sementes, 'warly_toucan': tucano, 'warly_lunchbox': marmita, 'warly_dining_table': mesa, **CHAPEUS,
    **{'warly_spice_' + n: monte(n) for n in TEMP}, **{'warly_spice_' + n + '_over': guarnicao(n) for n in TEMP}, **PRATOS}
def svg(f, i, x, y, P): # uma célula
    T.semente(i + 7); return f'<svg x="{x}" y="{y}" width="{P}" height="{P}" viewBox="-18 -30 256 256">{f()}</svg>'
