"""Desenhos do ramo Café com Leite, em 220x210, com o chão em y=204. t = grossura do traço."""
def tr(t): return f'stroke="#1a1210" stroke-width="{t}" stroke-linejoin="round" stroke-linecap="round"'
def bater(t=5): # batedeira de laticínios: barril com manivela
    o, f = tr(t), tr(t * .62)
    return f'''<path d="M62 188l-14 16M158 188l14 16" fill="none" {tr(t*1.7)}/><path d="M104 60V10h12v50z" fill="#c9955c" {f}/><path d="M80 6h60v14H80z" fill="#a8743f" {o}/>
    <path d="M62 70h96l14 122H48z" fill="#b9783f" {o}/><path d="M88 72l-7 118M112 72v118M136 72l7 118" fill="none" stroke="#7d4b25" stroke-width="{t*.6:.1f}"/><path d="M146 74l12 114h12L157 74z" fill="#8a5429"/>
    <path d="M58 92h104l2 16H56zM51 158h118l2 16H49z" fill="#d9b44a" {f}/><ellipse cx="110" cy="70" rx="54" ry="15" fill="#d99a5b" {o}/><ellipse cx="110" cy="68" rx="30" ry="7" fill="#fff6e2" {f}/>
    <path d="M168 130h22v-26" fill="none" {tr(t*2.4)}/><path d="M168 130h22v-26" fill="none" stroke="#b9bdc2" stroke-width="{t*1.1:.1f}"/><circle cx="190" cy="98" r="10" fill="#c9483a" {f}/>
    <path d="M94 118c0-9 32-9 32 0v20c0 9-32 9-32 0z" fill="#fff6e2" {f}/><path d="M110 121c-5 7-7 10-7 13a7 7 0 0 0 14 0c0-3-2-6-7-13z" fill="#8cc4dc" {tr(t*.4)}/>'''
def cafeteira(t=5): # cafeteira de fogão
    o, f = tr(t), tr(t * .62)
    return f'''<path d="M150 62c52-10 54 74 6 78" fill="none" {tr(t*4)}/><path d="M150 62c52-10 54 74 6 78" fill="none" stroke="#3a2a26" stroke-width="{t*2.4:.1f}" stroke-linecap="round"/>
    <path d="M70 60L40 46l10 34 14 10z" fill="#aab4bb" {o}/><path d="M64 54h92l-14 64H78z" fill="#cfd7dc" {o}/><path d="M136 56h18l-13 60h-14z" fill="#8f9aa3"/><path d="M96 56l4 60M122 56l-3 60" stroke="#7d8890" stroke-width="{t*.6:.1f}"/>
    <path d="M74 116h72v14H74z" fill="#d9b44a" {f}/><path d="M78 130h64l22 74H56z" fill="#bcc6cc" {o}/><path d="M130 132h12l20 70h-22z" fill="#7f8a93"/><path d="M98 132l-8 70M122 132l8 70" stroke="#7d8890" stroke-width="{t*.6:.1f}"/>
    <path d="M60 54c10-26 90-26 100 0z" fill="#dfe6ea" {o}/><circle cx="110" cy="28" r="10" fill="#c9483a" {f}/><path d="M74 70l8 36" stroke="#fff" stroke-width="{t*1.1:.1f}" stroke-linecap="round"/>
    <circle cx="88" cy="164" r="7" fill="#c9483a" {tr(t*.4)}/>'''
def arbusto(t=5, graos=False, seco=False):
    a, b, c = ('#6f6256', '#51463d', '#8a7b6b') if seco else ('#c33a45', '#8f2740', '#e8674a')
    o, f = tr(t), tr(t * .5); s = ''
    def folha(x, y, w, h, i=0): return f'<g transform="rotate({i} {x} {y})"><path d="M{x} {y-h}C{x-w*.9} {y-h*.5} {x-w} {y} {x} {y+8}C{x+w} {y} {x+w*.9} {y-h*.5} {x} {y-h}z" fill="{a}" {o}/><path d="M{x} {y-h*.9}C{x+w*.8} {y-h*.5} {x+w*.85} {y} {x+4} {y+5}z" fill="{b}"/><path d="M{x} {y-h*.8}V{y-6}M{x-w*.4} {y-h*.35}L{x-2} {y-h*.15}M{x-w*.35} {y-h*.1}L{x-2} {y+1}" fill="none" stroke="{c}" stroke-width="{t*.5:.1f}" stroke-linecap="round"/></g>'
    for x, y, w, h, i in ((110, 132, 30, 104, 0), (72, 148, 30, 92, -14), (148, 148, 30, 92, 14), (40, 178, 28, 84, -24), (180, 178, 28, 84, 24), (110, 168, 34, 92, 0), (76, 188, 30, 78, -8), (144, 188, 30, 78, 8), (110, 198, 32, 66, 0)): s += folha(x, y, w, h, i)
    s = f'<path d="M18 200c40 12 144 12 184 0" fill="none" {tr(t*1.4)}/>' + s
    if graos:
        for x, y in ((110, 44), (66, 74), (152, 72), (90, 104), (134, 108), (38, 116), (184, 118), (60, 146), (160, 148), (110, 142)):
            s += f'<ellipse cx="{x-7}" cy="{y}" rx="8" ry="10" transform="rotate(-20 {x-7} {y})" fill="#f7e6c4" {f}/><ellipse cx="{x+7}" cy="{y+3}" rx="8" ry="10" transform="rotate(20 {x+7} {y})" fill="#e9c98f" {f}/>'
    return s
def _grao(x, y, r, c, c2, t, g=1.0): return f'<g transform="translate({x} {y}) rotate({r}) scale({g})"><ellipse rx="24" ry="17" fill="{c}" {tr(t)}/><path d="M-20 2C-8-8 8 10 21-1" fill="none" stroke="{c2}" stroke-width="{t*.9:.1f}" stroke-linecap="round"/><path d="M-13-8c4-4 9-5 14-5" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="{t*.6:.1f}" stroke-linecap="round"/></g>'
def graos(t=5): return ''.join(_grao(x, y, r, '#8a5532', '#3d2213', t, 1.25) for x, y, r in ((74, 128, -20), (146, 126, 24), (110, 118, 80), (52, 172, 10), (170, 174, -16), (92, 168, 30), (130, 172, -30), (110, 192, 0)))
def sementes(t=5):
    o = tr(t); return f'''<path d="M110 128C108 92 112 78 116 62" fill="none" {tr(t*2.6)}/><path d="M110 128C108 92 112 78 116 62" fill="none" stroke="#7fb24a" stroke-width="{t*1.4:.1f}" stroke-linecap="round"/>
    <path d="M116 66C82 70 58 48 56 18c36 0 60 18 60 48z" fill="#8cc152" {o}/><path d="M116 66c0-30 20-50 54-52 2 32-20 54-54 52z" fill="#6ba53c" {o}/>''' + _grao(110, 146, 12, '#cfe08a', '#6f8f35', t, 1.5) + _grao(62, 178, -18, '#bcd277', '#6f8f35', t, 1.25) + _grao(158, 180, 20, '#bcd277', '#6f8f35', t, 1.25)
def iogurte(t=5):
    o, f = tr(t), tr(t * .62)
    return f'''<path d="M46 74h128l-14 122c-20 10-80 10-100 0z" fill="#dcefF2" {o}/><path d="M50 96h120l-11 96c-20 8-78 8-98 0z" fill="#fffaf0"/><path d="M54 132c22 14 34-8 56 4s34 10 55-4l-6 58c-20 8-78 8-98 0z" fill="#e88aa0"/><path d="M46 74h128l-14 122c-20 10-80 10-100 0z" fill="none" {o}/>
    <ellipse cx="110" cy="74" rx="66" ry="17" fill="#fffaf0" {o}/><path d="M150 66L186 12c5-8 16-2 11 7l-30 54z" fill="#c9ccd0" {f}/><circle cx="84" cy="66" r="16" fill="#c9304a" {f}/><circle cx="110" cy="58" r="16" fill="#d8405a" {f}/><circle cx="104" cy="74" r="14" fill="#4b5bb0" {f}/><path d="M118 44c4-14 18-16 26-12-4 10-12 16-26 12z" fill="#6fae46" {f}/><path d="M62 108l6 66" stroke="#fff" stroke-width="{t*1.3:.1f}" stroke-linecap="round"/>'''
def doce(t=5):
    o, f = tr(t), tr(t * .62)
    return f'''<path d="M56 74c-22 14-20 108-4 122 24 10 92 10 116 0 16-14 18-108-4-122z" fill="#b8652a" {o}/><path d="M146 78c18 16 18 98 6 114 8 0 12-1 16-4 12-20 12-96-6-110z" fill="#8a4417"/><path d="M52 50h116v26H52z" fill="#e6d3a8" {o}/><path d="M50 74c10 26 18 30 24 10 8 34 20 30 24 4 10 20 20 18 26-4 10 30 22 20 24-4 8 12 16 6 22-6z" fill="#e39a4a" {f}/>
    <path d="M62 50c10-34 86-34 96 0z" fill="#d98a3c" {o}/><path d="M112 40L150 4c8-6 16 2 9 10l-34 34z" fill="#c9ccd0" {f}/><path d="M78 118h64v44H78z" fill="#fff3d8" {f}/><path d="M110 154c-22-16-14-32 0-22 14-10 22 6 0 22z" fill="#c9483a"/><path d="M64 98l-2 64" stroke="#f3bf83" stroke-width="{t*1.3:.1f}" stroke-linecap="round"/>'''
def brie(t=5):
    o, f = tr(t), tr(t * .62)
    return f'''<ellipse cx="110" cy="180" rx="100" ry="22" fill="#a8743f" {o}/><path d="M22 112v44c0 40 176 40 176 0v-44z" fill="#efe6d0" {o}/><path d="M150 180c30-6 48-14 48-26v-40l-48 14z" fill="#d3c6a6"/><ellipse cx="110" cy="112" rx="88" ry="38" fill="#fffaf0" {o}/>
    <path d="M110 112L98 150v40c30 2 62-2 82-14v-36z" fill="#a8743f" {f}/><path d="M110 112l-14 38v38l14-28z" fill="#f6d879" {f}/><path d="M110 112l74 26-2 34-72-14z" fill="#ffe9a0" {f}/><circle cx="140" cy="140" r="5" fill="#e6bf55"/><circle cx="164" cy="150" r="6" fill="#e6bf55"/>
    <path d="M52 98c10-8 22-12 34-13M126 86c10 1 18 3 26 7" fill="none" stroke="#cfc3a6" stroke-width="{t:.1f}" stroke-linecap="round"/><path d="M70 72c-18-18-6-40 14-38 4-18 30-12 26 6 14 2 14 24-2 24z" fill="#6fae46" {f}/>'''
def fondue(t=5):
    o, f = tr(t), tr(t * .62)
    return f'''<path d="M84 196l8-22h36l8 22z" fill="#3a2a26" {f}/><path d="M110 186c-14 0-15-12-8-20 1 5 3 5 4 5 0-8 4-10 4-16 10 8 16 31 0 31z" fill="#ffb52e" {tr(t*.5)}/><path d="M24 92h172c0 60-30 82-86 82S24 152 24 92z" fill="#c9483a" {o}/><path d="M160 156c20-12 34-32 36-62h-22c0 26-8 46-24 60z" fill="#8f2a24"/><path d="M196 104h22" {tr(t*3)}/><path d="M196 104h22" stroke="#3a2a26" stroke-width="{t*1.6:.1f}" stroke-linecap="round"/>
    <ellipse cx="110" cy="92" rx="86" ry="26" fill="#e06a4f" {o}/><ellipse cx="110" cy="93" rx="72" ry="19" fill="#ffd257" {f}/><path d="M44 100c0 30 14 30 14 8 6 24 18 18 16 4" fill="#ffd257" {f}/><path d="M112 78L170 6" {tr(t*2.2)}/><path d="M112 78L170 6" stroke="#c9ccd0" stroke-width="{t:.1f}" stroke-linecap="round"/><path d="M88 60l32-12 14 26-34 16z" fill="#d99a4e" {o}/><path d="M96 82c8 8 24 6 36-8l2 12c-10 14-30 16-36 6z" fill="#ffe28a" {f}/><path d="M44 118c2 14 8 26 18 34" fill="none" stroke="#f09a7c" stroke-width="{t*1.2:.1f}" stroke-linecap="round"/>'''
def _xicara(t, liquido, topo, cor='#3aa58a', esc='#26806c'):
    o, f = tr(t), tr(t * .62)
    return f'''<ellipse cx="104" cy="188" rx="88" ry="16" fill="#efe6d3" {o}/><path d="M164 106c48-8 44 56-10 50" fill="none" {tr(t*3.6)}/><path d="M164 106c48-8 44 56-10 50" fill="none" stroke="{cor}" stroke-width="{t*1.9:.1f}" stroke-linecap="round"/>
    <path d="M34 90h140c0 60-20 96-70 96S34 150 34 90z" fill="{cor}" {o}/><path d="M138 172c22-14 34-40 35-78l-20 6c0 30-8 52-26 72z" fill="{esc}"/><ellipse cx="104" cy="90" rx="70" ry="21" fill="#8fe0c6" {o}/><ellipse cx="104" cy="92" rx="58" ry="15" fill="{liquido}" {f}/>{topo}<path d="M52 118c2 18 10 32 20 42" fill="none" stroke="#c6f3e4" stroke-width="{t*1.2:.1f}" stroke-linecap="round"/>'''
def _fumaca(t): return f'<g fill="none" stroke="#fff6e2" stroke-width="{t*1.5:.1f}" stroke-linecap="round"><path d="M80 58c-16-16 14-24 0-44M112 62c-18-18 16-28 0-52M142 58c-14-14 12-22 0-38"/></g>'
def cafe(t=5): return _fumaca(t) + _xicara(t, '#4a2715', f'<path d="M70 90c10-6 26-8 38-7" fill="none" stroke="#8a5532" stroke-width="{t:.1f}" stroke-linecap="round"/>')
def cafeleite(t=5): return _fumaca(t) + _xicara(t, '#c98d56', '<path d="M104 104c-30-12-18-24 0-15 18-9 30 3 0 15z" fill="#fff6e2"/>', '#c9603a', '#8f3a20')
def tucano(t=5):
    o, f = tr(t), tr(t * .62)
    return f'''<path d="M96 180v22M124 180v22" {tr(t*1.4)}/><path d="M56 140L16 196l58-24z" fill="#2a2430" {o}/><path d="M52 120C52 70 84 30 124 34c36 4 44 40 32 70-10 40-34 80-70 80-22 0-34-30-34-64z" fill="#2a2430" {o}/><path d="M112 78c26-12 46 0 42 22-4 20-28 30-40 18-10-10-12-32-2-40z" fill="#fff3d8" {f}/><path d="M60 118c20-14 46-2 48 22-10 24-34 34-48 26-8-14-8-34 0-48z" fill="#4a3f55" {f}/>
    <path d="M140 50c50-20 80 14 72 56-8-18-30-24-66-20z" fill="#ffc83a" {o}/><path d="M146 86c36-6 58 0 66 20-24-6-46-4-62-4z" fill="#e8742b" {f}/><path d="M208 84c5 8 6 16 4 22-4-8-8-12-14-15z" fill="#1a1210"/><circle cx="130" cy="58" r="12" fill="#5fc0e0" {f}/><circle cx="131" cy="58" r="4.500" fill="#1a1210"/>'''
PRATOS = {'warly_yogurt': iogurte, 'warly_dulce': doce, 'warly_brie': brie, 'warly_fondue': fondue, 'warly_coffee': cafe, 'warly_cafeaulait': cafeleite}
MUNDO = {'creamery': bater, 'brewer': cafeteira, 'bush_empty': arbusto, 'bush_full': lambda t=5: arbusto(t, True), 'bush_dead': lambda t=5: arbusto(t, False, True), 'beans': graos, 'seeds': sementes, **PRATOS}
ICONE = {'warly_creamery_item': bater, 'warly_brewer_item': cafeteira, 'warly_coffee_beans': graos, 'warly_coffee_seeds': sementes, 'warly_toucan': tucano, **PRATOS}
