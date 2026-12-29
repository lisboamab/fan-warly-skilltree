"""Pincel do mod: contorno grosso e irregular, riscos afinados, hachura e brilho em faixas."""
import random, math
PRETO = '#0c0807'
R = random.Random(1); _n = [0]
def semente(s): R.seed(s)
def risco(x0, y0, x1, y1, w=3., cor=PRETO, b=0., op=1): # traço que afina nas pontas; b = barriga
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    c = lambda e: f'{mx + nx * (2 * b + e):.1f} {my + ny * (2 * b + e):.1f}'
    return f'<path d="M{x0:.1f} {y0:.1f}Q{c(w)} {x1:.1f} {y1:.1f}Q{c(-w)} {x0:.1f} {y0:.1f}z" fill="{cor}"' + (f' opacity="{op}"' if op < 1 else '') + '/>'
def riscos(x0, y0, x1, y1, n, comp=(20, 60), w=(1., 3.), b=0., ang=0., cor=PRETO, op=1): # espalha riscos numa área
    s = ''
    for _ in range(n):
        x, y, L = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(*comp) / 2; a = math.radians(ang + R.uniform(-5, 5))
        k = b * L * 2 / 100; dx, dy = L * math.cos(a), L * math.sin(a); s += risco(x - dx, y - dy, x + dx, y + dy, R.uniform(*w), cor, k, op)
    return s
def franja(x0, x1, y, n, alt=(10, 30), w=(2, 4), baixo=False, cor=PRETO, inc=0): # dentes de sombra a partir de uma borda
    s = ''
    for i in range(n):
        x = x0 + (x1 - x0) * (i + R.uniform(.1, .9)) / n; h = R.uniform(*alt) * (-1 if baixo else 1); e = R.uniform(*w)
        s += f'<path d="M{x-e:.1f} {y:.1f}L{x+inc*h/30:.1f} {y+h:.1f}L{x+e:.1f} {y:.1f}z" fill="{cor}"/>'
    return s
def forma(d, cor, dentro='', t=7, linha=PRETO): # corpo + sombras recortadas + contorno de peso variável
    _n[0] += 1; i = f'c{_n[0]}'
    L = 'stroke-linejoin="round" stroke-linecap="round"'
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{cor}"/><g clip-path="url(#{i})">{dentro}</g><path d="{d}" fill="none" stroke="{linha}" stroke-width="{t}" {L}/><path d="{d}" fill="none" stroke="{linha}" stroke-width="{t*.75:.1f}" {L} filter="url(#mao)"/>'
def traco(d, w=4, cor=PRETO): return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def mancha(d, cor, op=1): return f'<path d="{d}" fill="{cor}"' + (f' opacity="{op}"' if op < 1 else '') + '/>'
def elipse(cx, cy, rx, ry): return f'M{cx-rx} {cy}A{rx} {ry} 0 1 1 {cx+rx} {cy}A{rx} {ry} 0 1 1 {cx-rx} {cy}z'
def brilho(x, y, h, inc=0): # duas faixas claras do esmalte
    return f'<g fill="#f3d9d4" opacity=".62"><path d="M{x} {y}h9l{inc} {h}h-9z"/><path d="M{x+13} {y+1}h4l{inc} {h-2}h-4z"/></g>'
def chao(cx, y, larg, n=20): # sombra no chão, em riscos
    s = ''
    for _ in range(n):
        k = R.gauss(0, .32); L = R.uniform(.18, .42) * larg * (1 - min(.8, abs(k) * .7)); x = cx + k * larg / 2; yy = y + R.uniform(-4, 7)
        s += risco(x - L / 2, yy, x + L / 2, yy + R.uniform(-1, 1), R.uniform(1.6, 4.2))
    return s
FILTROS = lambda s: f'<filter id="mao" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="{s}"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>'
