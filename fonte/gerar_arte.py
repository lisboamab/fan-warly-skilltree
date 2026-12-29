"""Arte original do mod (SVG -> PNG -> TEX). Uso: gerar_arte.py <pasta do mod> <pasta workshop> <temp> <chromium>"""
import sys, io, struct, subprocess, math, random, os
from PIL import Image
MOD, WS, TMP, CHROME = sys.argv[1:5]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_maman import tigela
from arte_cafe import ICONE
K = 4
# ---- peças ----
def panela(x=32, y=40, s=1): # panela de barro com alças
    return f'<g transform="translate({x} {y}) scale({s})"><path class="k" d="M-19-8C-22 6-15 17 0 17S22 6 19-8C12-3-12-3-19-8z"/><path class="w" d="M-13 1C-12 7-8 11-3 12M-15-2l.6 3"/><ellipse class="o" cx="0" cy="-9" rx="19" ry="5"/><path class="o" d="M-20-4c-6-2-7 5-1 6M20-4c6-2 7 5 1 6"/></g>'
def chama(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path class="k" d="M0 12C-9 12-11 4-7-2c1 3 2 3 3 3C-6-5 0-8-1-15 6-11 5-6 6-3c1-1 2-2 2-4 5 8 2 19-8 19z"/><path class="wf" d="M0 10c-4 0-5-4-2-8 0 2 2 2 2 0 3 3 4 8 0 8z"/></g>'
def vapor(x, y, s=1): return f'<path class="m" transform="translate({x} {y}) scale({s})" d="M0 0c-4-4 4-6 0-11M7 1c-4-4 4-6 0-11M-7 1c-4-4 4-6 0-11"/>'
def pote(x, y, s=1, dentro=''): # vidro de tempero
    return f'<g transform="translate({x} {y}) scale({s})"><path class="k" d="M-8-17h16l1 7H-9z"/><path class="w" d="M-4-15v3M0-15v3M4-15v3"/><path class="o" d="M-8-10c-6 4-6 6-6 11v10c0 4 2 5 5 5H9c3 0 5-1 5-5V1c0-5 0-7-6-11"/><path class="t" d="M-11 12l5-6M-11 6l3-3M-7 14l4-5"/>{dentro}</g>'
def raios(cx, cy, a, b, n, de=0, ate=360, c='m'): return ''.join(f'<path class="{c}" d="M{cx+a*math.cos(t):.1f} {cy+a*math.sin(t):.1f}L{cx+b*math.cos(t):.1f} {cy+b*math.sin(t):.1f}"/>' for t in (math.radians(de+(ate-de)*i/(n if ate-de==360 else n-1)) for i in range(n)))
def pontos(p, r=1.5): return ''.join(f'<circle class="kf" cx="{x}" cy="{y}" r="{r}"/>' for x, y in p)
PETALAS = ''.join(f'<g transform="rotate({a} 32 32)"><path class="kf" d="M2 2c10 0 16 5 19 14C12 17 4 12 2 2z"/><path class="w" d="M6 5l10 8M9 4l8 7"/></g>' for a in (0, 90, 180, 270))
def bolsa(n): return '<path class="o" d="M22 20c0-14 20-14 20 0"/><path class="k" d="M11 21c10-5 32-5 42 0l3 28c-12 8-36 8-48 0z"/><path class="wf" d="M19 32h26v16H19z"/><path class="o" d="M19 32h26v16H19zM19 38h26"/><path class="w" d="M14 26l-2 20M50 26l2 20"/>'+n
PRESUNTO = '<path class="k" d="M9 58l-5-4c-2-3 2-6 4-4 0-3 4-5 6-2l9-9 5 5-9 9c3 1 2 6-2 6-1 3-5 3-8-1z"/><path class="o" d="M22 40C14 24 26 6 42 6c14 0 20 12 15 24-5 13-20 21-30 15z"/><path class="m" d="M36 12c-7 3-10 9-9 16M50 14c3 7-2 17-11 22"/><circle class="o" cx="44" cy="20" r="5"/><circle class="kf" cx="44" cy="20" r="2"/>'
LINGUA = '<path class="k" d="M6 24c8-10 18-12 26-6 8-6 18-4 26 6-8 8-16 9-26 9S14 32 6 24z"/><path class="w" d="M12 24c13 3 27 3 40 0"/><path class="o" d="M22 31v14c0 14 20 14 20 0V31"/><path class="m" d="M32 32v16"/><path class="t" d="M26 40v8M38 38v8"/>'
FACA = '<g transform="rotate(-38 32 32)"><path class="k" d="M2 20h34v26H10c-5 0-8-4-8-9z"/><circle class="wf" cx="29" cy="26" r="2.600"/><path class="w" d="M7 41c8 1 16 1 25 0M8 26h13"/><path class="k" d="M37 22h24c3 0 3 8 0 8H37z"/><path class="w" d="M44 26h1M53 26h1"/></g><path class="m" d="M42 50c5 0 10 2 14 5M38 56c4 0 8 1 11 3"/>'
ICONES = {
 'warly_stove_1': vapor(32, 24) + panela(32, 36, .8) + chama(32, 53, .6),
 'warly_stove_2': vapor(32, 18, .8) + panela(32, 28, .8) + chama(18, 51, .75) + chama(46, 51, .75) + chama(32, 49, .95),
 'warly_pouch_1': bolsa('<path class="m" d="M27 26l3 3 3-3 3 3 3-3"/><circle class="kf" cx="32" cy="43" r="2.4"/>'),
 'warly_pouch_2': bolsa('<path class="m" d="M32 40v7M29 42l6 4M35 42l-6 4"/>') + '<path class="m" d="M7 6v10M3 8l8 6M11 8l-8 6M57 6v10M53 8l8 6M61 8l-8 6"/>',
 'warly_packup': '<path class="m" d="M3 30h8M1 38h9M4 46h7"/>' + panela(37, 24, .85) + '<path class="m" d="M20 33L52 15"/><path class="k" d="M30 42l6 4-4 7 6 7h-7l-6-7 2-4-8 2-3-5zM42 41l7 5 8-1-1 6-10 1-8-5z"/>',
 'warly_lunchbox': '<path class="o" d="M23 18v-7h18v7"/><path class="k" d="M7 20h50v12H7z"/><path class="w" d="M12 26h12M40 26h12"/><path class="o" d="M9 33h46v20c0 3-2 4-4 4H13c-2 0-4-1-4-4z"/><path class="k" d="M27 28h10v10H27z"/><path class="t" d="M13 52l7-12M18 53l7-12M44 53l6-11"/>',
 'warly_spice_yield': '<path class="o" d="M12 8l12 4 14-6 14 8-4 10-13 6-10-4-14 2z"/><path class="m" d="M24 12l4 8M38 7l0 10M25 26l2-6"/><path class="kf" d="M30 30c-3 8-14 12-19 25h42c-4-13-14-17-17-25z"/><path class="w" d="M20 50c4-6 8-8 10-13M44 50c-3-6-7-8-8-12"/>' + pontos([(24,34),(42,33),(16,41),(48,40),(33,24)]),
 'warly_spice_time_1': '<path class="k" d="M12 6h40v6H12zM12 52h40v6H12z"/><path class="o" d="M16 12c0 12 12 14 12 20S16 40 16 52M48 12c0 12-12 14-12 20s12 8 12 20"/><path class="kf" d="M22 20h20c-2 5-8 8-9 14h-2c-1-6-7-9-9-14zM20 51c1-7 9-8 12-12 3 4 11 5 12 12z"/>',
 'warly_spice_time_2': '<circle class="o" cx="32" cy="34" r="17"/><path class="k" d="M32 34V20M32 34l9 6"/>' + raios(32, 34, 21, 28, 14) + pontos([(32,22),(20,34),(44,30),(32,46)], 1.4),
 'warly_spice_new': '<path class="k" d="M9 58C2 34 12 12 34 4c-7 11-9 21-8 29C28 44 20 54 9 58z"/><path class="w" d="M13 44c4 1 8 0 11-3M12 34c4 1 8 0 11-3M15 24c3 1 6 1 9-1"/>' + pote(45, 38, .95, '<path class="kf" d="M2-8l-7 9h5l-3 8 8-11H0l3-6z"/>'),
 'warly_spice_hambat': PRESUNTO + pontos([(6,8),(13,5),(11,14),(19,10),(6,20),(14,22)], 1.9),
 'warly_spice_double': '<g transform="rotate(38 18 20)">' + pote(18, 20, .75) + '</g><g transform="rotate(-38 46 20)">' + pote(46, 20, .75) + '</g>' + pontos([(27,38),(37,38),(32,34),(29,45),(36,46),(32,41)], 1.6) + '<path class="k" d="M10 50h44c-3 8-12 10-22 10s-19-2-22-10z"/><path class="w" d="M18 54c6 2 12 3 20 2"/>',
 'warly_palate_1': LINGUA,
 'warly_palate_2': LINGUA + '<path class="kf" d="M52 38l2.6 6.4L61 47l-6.4 2.6L52 56l-2.6-6.4L43 47l6.400-2.6zM11 38l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/>',
 'warly_extra_portion': vapor(32, 17, .9) + '<path class="kf" d="M12 32c3-12 12-14 20-14s17 2 20 14z"/><path class="w" d="M19 28c3-5 7-6 12-6"/><path class="o" d="M4 33h56c-3 9-10 12-28 12S7 42 4 33z"/><path class="k" d="M48 48h6v-6h5v6h5v5h-5v6h-5v-6h-6z"/><path class="t" d="M14 39l6 3M22 40l6 3"/>',
 'warly_favorites': '<path class="k" d="M10 8h36c5 0 8 2 8 6v44H16c-4 0-6-2-6-6z"/><path class="wf" d="M18 12h32v38H18z"/><path class="o" d="M18 12h32v38H18"/><path class="kf" d="M34 41C20 32 24 20 34 26c10-6 14 6 0 15z"/><path class="m" d="M24 45h20"/><path class="w" d="M13 14v34"/>',
 'warly_maman': vapor(32, 16, .9) + panela(32, 38, 1.05) + '<path class="wf" d="M32 52C19 43 24 33 32 39c8-6 13 4 0 13z"/>',
 'warly_butcher_1': FACA,
 'warly_butcher_2': '<path class="k" d="M9 58C2 34 12 12 34 4c-7 11-9 21-8 29C28 44 20 54 9 58z"/><path class="w" d="M13 44c4 1 8 0 11-3M12 34c4 1 8 0 11-3M15 24c3 1 6 1 9-1M21 15l6 1"/><path class="kf" d="M46 6l-9 17h8l-7 16 20-21h-9l7-12z"/><path class="m" d="M40 50c4-4 10-6 17-5M42 57c4-2 8-3 13-2"/>',
 'warly_milking': '<path class="k" d="M23 5h18v8H23z"/><path class="o" d="M25 14c0 8-10 10-10 20v18c0 5 3 7 7 7h20c4 0 7-2 7-7V34c0-10-10-12-10-20"/><path class="kf" d="M17 37c5-4 9 3 15 0s10-3 15 0v15c0 3-2 5-5 5H22c-3 0-5-2-5-5z"/><path class="wf" d="M35 36l-9 11h6l-3 9 10-12h-6l4-8z"/><path class="m" d="M4 26l5 4M3 38h6M60 26l-5 4M61 38h-6"/>',
 'warly_abundance': '<path class="k" d="M8 26h48l-6 32H14z"/><path class="wf" d="M11 26c4-9 38-9 42 0-6 4-9 9-14 5-4 8-9 7-12 0-6 4-11 1-16-5z"/><path class="o" d="M10 24C14 4 50 4 54 24"/><path class="w" d="M17 40h30M19 49h26"/><path class="kf" d="M32 9c-3 5-5 7-5 9a5 5 0 0 0 10 0c0-2-2-4-5-9z"/>',
 'warly_creamery': '<path class="k" d="M20 24h24l5 34H15z"/><path class="w" d="M18 34h28M17 48h30M27 26l-2 31M37 26l2 31"/><path class="k" d="M30 22V7h4v15zM23 4h18v4H23z"/><path class="o" d="M48 42h8v-9"/><circle class="kf" cx="56" cy="30" r="3"/>',
 'warly_butter': '<path class="k" d="M6 46h52l-5 9H11z"/><path class="k" d="M13 43V28l10-7h28v15l-9 7z"/><path class="w" d="M14 29h27v13M41 29l9-7M24 30v12M32 30v12"/><path class="o" d="M46 17L58 5"/><path class="m" d="M10 15l4 4M22 8l1 6M35 8l-2 6"/>',
 'warly_cheese': '<path class="k" d="M5 34L46 12c8 2 12 10 13 22v18H5z"/><path class="w" d="M7 36h50"/><circle class="wf" cx="19" cy="45" r="4"/><circle class="wf" cx="38" cy="43" r="3"/><circle class="wf" cx="49" cy="47" r="2.6"/><circle class="wf" cx="42" cy="26" r="3.4"/>',
 'warly_home': '<path class="k" d="M8 33C10 18 22 9 34 14c6 2 8 7 7 12-3 13-12 21-23 21C11 47 7 41 8 33z"/><path class="k" d="M10 40L3 54l14-8z"/><path class="o" d="M40 17c13-4 21 4 20 14-6-5-12-6-20-5"/><circle class="wf" cx="33" cy="21" r="2.6"/><path class="w" d="M14 34c5-5 13-3 14 4"/><path class="k" d="M44 44c6-4 13 0 13 6s-8 10-13 6-5-9 0-12z"/><path class="w" d="M43 55c3-4 8-3 11-8"/><path class="m" d="M50 36v4"/>',
 'warly_seeds': '<path class="k" d="M8 44c14-7 34-7 48 0-4 11-12 14-24 14S12 55 8 44z"/><path class="w" d="M16 48c10-3 22-3 32 0"/><path class="o" d="M32 42V24"/><path class="k" d="M31 27C18 28 11 20 11 9c12 0 20 6 20 18zM33 23C33 12 40 6 52 6c0 11-7 17-19 17z"/><path class="w" d="M16 14c5 2 9 6 12 10M47 10c-5 2-8 5-11 9"/>',
 'warly_lunar_1': PETALAS + '<path class="kf" d="M38 14a18 18 0 1 0 11 27C35 43 28 27 38 14z"/><path class="w" d="M22 26c-2 7 0 14 6 18M27 21l-2 3"/><path class="m" d="M44 21l2 4 4 1-4 2-2 4-1-4-4-2 4-1z"/>',
 'warly_lunar_2': PETALAS + pote(32, 35, .95, '<path class="kf" d="M0-7l3 6 7 3-7 3-3 7-3-7-7-3 7-3z"/>'),
 'warly_shadow_1': PETALAS + '<path class="k" d="M15 46c0-22 4-30 17-30s17 8 17 30c-3 5-6-1-9 2s-5 4-8 0-6 3-9 0-5 2-8-2z"/><circle class="wf" cx="25" cy="30" r="4.500"/><circle class="wf" cx="39" cy="30" r="4.500"/><circle class="kf" cx="26" cy="31" r="1.700"/><circle class="kf" cx="38" cy="31" r="1.700"/><path class="w" d="M26 40c4-3 8-3 12 0"/>',
 'warly_shadow_2': PETALAS + pote(32, 35, .95, '<path class="kf" d="M-9 11C-11 3-5 4-6-4-1-1-2 2 1 3c1-4 0-6 2-9 5 7 9 11 5 17z"/><path class="w" d="M-2 9c0-3 3-3 3-6"/>'),
}
# ---- itens coloridos ----
def frasco(cor, claro): return f'<path fill="#6b4a2f" class="c" d="M20 8h24l2 11H18z"/><path fill="{cor}" class="c" d="M20 19C10 25 9 30 9 38v14c0 5 3 7 8 7h30c5 0 8-2 8-7V38c0-8-1-13-11-19z"/><path fill="{claro}" d="M15 36c0-6 2-9 6-12l3 2c-4 4-5 8-5 14z"/><path fill="#efe2c2" class="c" d="M20 36h24v14H20z"/>'
def over(cor, claro): return f'<path fill="{cor}" class="c" d="M5 56c2-9 7-9 10-14 3-4 8-3 10 1 3 5 8 5 9 13-8 5-21 5-29 0z"/><path fill="{claro}" d="M13 48c1-3 3-4 5-4l1 2-4 4z"/><path fill="{cor}" class="c2" d="M7 40l4-2 1 4-4 1zM30 38l3 1-1 4-3-2z"/>'
CORES = {'horn': ('#d9a93a', '#ffe9a0'), 'brilliance': ('#6cc6d8', '#dffaff'), 'horror': ('#6e2c43', '#b8566f')}
MARCA = {'horn': '<path fill="#8a5a12" d="M35 36l-9 12h6l-3 9 10-13h-6l4-8z"/>', 'brilliance': '<path fill="#3d9ab0" d="M32 37l2 5 5 1-5 2-2 4-2-4-5-2 5-1z"/>', 'horror': '<path fill="#4d1a2c" d="M27 48c-2-5 3-4 2-9 4 2 3 5 5 5 1-2 1-3 1-5 4 5 4 6 1 9z"/>'}
def mochila(a, b, x): return f'<path fill="none" class="c" d="M22 16c0-14 20-14 20 0"/><path fill="{a}" class="c" d="M10 18c10-6 34-6 44 0l4 32c-13 9-39 9-52 0z"/><path fill="{b}" class="c" d="M17 31h30v18H17z"/><path fill="{a}" class="c" d="M16 28h32v8H16z"/>' + x
ITENS = {
 'warly_bouillabaisse': '<g transform="scale(.28)">' + tigela(9) + '</g>',
 'warly_lunepie': '<path fill="#8b98a8" class="c" d="M4 38h56l-6 14H10z"/><path fill="#cfe3e6" class="c" d="M4 38c1-18 13-25 28-25s27 7 28 25c-9 5-47 5-56 0z"/><path fill="#5fb7c4" class="c2" d="M38 18a11 11 0 1 0 4 15c-8 1-11-8-4-15z"/><path fill="#fff" d="M12 31c1-7 5-11 10-12l1 2c-5 2-7 6-8 11z"/><path fill="none" class="c2" d="M7 39l5 5 6-4 6 5 7-5 7 5 6-5 6 4 6-5"/>',
 'warly_ickerjelly': '<path fill="#b9a98a" class="c" d="M6 48h52l-6 9H12z"/><path fill="#3a2338" class="c" d="M12 49c0-26 5-37 20-37s20 11 20 37c-5 3-7-1-11 1s-6 2-9 0-6 2-9 0-6 2-11-1z"/><path fill="#7b4c70" d="M18 40c0-13 3-20 9-23l2 2c-5 4-6 10-7 21z"/><circle fill="#f3e8d6" class="c2" cx="28" cy="32" r="4.500"/><circle fill="#f3e8d6" class="c2" cx="41" cy="30" r="3.800"/><circle cx="29" cy="33" r="1.700"/><circle cx="40" cy="31" r="1.500"/>',
 'warly_pouch_large': mochila('#a9713f', '#d3a067', '<path fill="#e8c78c" class="c2" d="M28 33h8v7h-8z"/>'),
 'warly_pouch_chilled': mochila('#5f87a3', '#a9cbdb', '<path fill="none" stroke="#fff" stroke-width="2.500" d="M32 37v10M27 39.500l10 5M37 39.500l-10 5"/>'),
 'warly_lunchbox': '<path fill="none" class="c" d="M22 19V9h20v10"/><path fill="#b5452f" class="c" d="M6 20h52v13H6z"/><path fill="#d96a4b" class="c" d="M9 33h46v19c0 4-2 5-5 5H14c-3 0-5-1-5-5z"/><path fill="#e9c15e" class="c" d="M26 27h12v12H26z"/><path fill="#f09a7c" d="M13 37h9v3h-9z"/>',
 'warly_dining_table': '<path fill="#6b472e" class="c" d="M10 38h6v22h-6zM48 38h6v22h-6z"/><path fill="#efe6d3" class="c" d="M4 26h56l1 16-8-4-7 6-7-6-7 6-7-6-7 6-7-6-8 4z"/><path fill="#c9483a" d="M11 27h7v11l-7 3zM25 27h7v16l-7-4zM39 27h7v16l-7-4zM53 27h6v12l-6-2z"/><path fill="#a8b0b3" class="c" d="M19 25c0-17 26-17 26 0z"/><circle fill="#d9dfe0" class="c2" cx="32" cy="10" r="2.500"/><path fill="#e6eced" d="M24 21c1-4 3-6 6-7v2c-2 1-3 3-4 5z"/>',
}
ITENS.update({k: f'<g transform="translate(1 2) scale(.28)">{f(9)}</g>' for k, f in ICONE.items()})
for n, (a, b) in CORES.items():
    ITENS['warly_spice_' + n] = frasco(a, b) + MARCA[n]
    ITENS['warly_spice_' + n + '_over'] = over(a, b)

CSS = '''@font-face{font-family:G;src:url(file:///mnt/c/Windows/Fonts/georgiab.ttf)}*{margin:0}body{background:%s}.o,.k{stroke:#000;stroke-width:3;stroke-linejoin:round;stroke-linecap:round}.o{fill:none}.k,.kf{fill:#000}.m{fill:none;stroke:#000;stroke-width:2.2;stroke-linecap:round}.t{fill:none;stroke:#000;stroke-width:1.4;stroke-linecap:round}.w{fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round}.wf{fill:#fff}.c{stroke:#1a1210;stroke-width:3.6;stroke-linejoin:round}.c2{stroke:#1a1210;stroke-width:2;stroke-linejoin:round}'''
def tremor(i, e, f=.05): return f'<filter id="f{i}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="3" seed="{i}"/><feDisplacementMap in="SourceGraphic" scale="{e}" xChannelSelector="R" yChannelSelector="G"/></filter>'
def foto(nome, html, w, h, fundo):
    a = f'{TMP}/{nome}.html'; open(a, 'w').write(f'<meta charset="utf-8"><style>{CSS % fundo}</style>{html}')
    subprocess.run([CHROME, '--no-sandbox', '--hide-scrollbars', '--default-background-color=00000000', f'--window-size={w},{h}', f'--screenshot={TMP}/{nome}.png', 'file://' + a], check=True, capture_output=True, timeout=60)
    return Image.open(f'{TMP}/{nome}.png').convert('RGBA')
def folha(nome, d, fundo, cols=8):
    P = 64 * K; L = -(-len(d) // cols); s = ''
    for i, (k, v) in enumerate(d.items()):
        s += f'<svg x="{i%cols*P}" y="{i//cols*P}" width="{P}" height="{P}" viewBox="-2 -2 68 68">{tremor(i+1, 2.4)}<g filter="url(#f{i+1})">{v}</g></svg>'
    im = foto(nome, f'<svg width="{cols*P}" height="{L*P}">{s}</svg>', cols * P, L * P, fundo)
    return {k: im.crop((i%cols*P, i//cols*P, i%cols*P+P, i//cols*P+P)) for i, k in enumerate(d)}
def nanquim(im): # branco vira transparente, preto fica tinta
    a = im.convert('L').point(lambda v: 255 - v).resize((64, 64), Image.LANCZOS)
    r = Image.new('RGBA', (64, 64)); r.putalpha(a); return r
def ktex(im, nome, elems):
    im = im.convert("RGBa"); im = Image.frombytes("RGBA", im.size, im.tobytes()) # o jogo espera a cor multiplicada pela transparência
    w, h = im.size; base = im.transpose(Image.FLIP_TOP_BOTTOM); mips = []; i = 0
    while w >> i or h >> i: # até 1x1: o OpenGL ES não desenha textura com níveis faltando
        a, c = max(w >> i, 1), max(h >> i, 1); b = io.BytesIO(); base.resize((max(a, 4), max(c, 4)), Image.LANCZOS).save(b, 'DDS', pixel_format='DXT5'); mips.append((a, c, b.getvalue()[128:])); i += 1
    with open(nome + '.tex', 'wb') as f:
        f.write(b'KTEX' + struct.pack('<I', 0xFFF00000 | (len(mips) << 13) | 0x220))
        for a, c, x in mips: f.write(struct.pack('<HHHI', a, c, a, len(x)))
        for _, _, x in mips: f.write(x)
    q = nome.split('/')[-1]
    es = ''.join(f'<Element name="{n}.tex" u1="{(x+.5)/w}" u2="{(x+a-.5)/w}" v1="{1-(y+c-.5)/h}" v2="{1-(y+.5)/h}" />' for n, (x, y, a, c) in elems.items())
    open(nome + '.xml', 'w').write(f'<Atlas><Texture filename="{q}.tex" /><Elements>{es}</Elements></Atlas>\n')
def atlas(d, nome, W, H):
    im = Image.new('RGBA', (W, H)); e = {}; x = y = 2
    for k, v in d.items():
        if x + 66 > W: x, y = 2, y + 68
        im.paste(v, (x, y)); e[k] = (x, y, 64, 64); x += 68
    ktex(im, f'{MOD}/images/{nome}', e)

if __name__ == '__main__':
    os.makedirs(WS + '/arte', exist_ok=True)
    ic = {k: nanquim(v) for k, v in folha('icones', ICONES, '#fff').items()}
    it = {k: v.resize((64, 64), Image.LANCZOS) for k, v in folha('itens', ITENS, 'transparent').items()}
    for sub, d in (('habilidades', ic), ('itens', it)):
        os.makedirs(f'{WS}/arte/{sub}', exist_ok=True)
        for k, v in d.items(): v.save(f'{WS}/arte/{sub}/{k}.png')
    atlas(ic, 'warly_st_icons', 1024, 256); atlas(it, 'warly_st_items', 1024, 256)
    # fundo: mesmas contas de scripts/warly_st/tree.lua
    Y = [172, 133, 94, 55, 16]; G = 19; C = dict(v=-204, t=-110, m=-16, d=78, a=182)
    px = lambda x: 312 + (x - 5) / .835
    py = lambda y: 192 - (y - 130) / .8333
    L = []
    def linha(*p): L.append('<path d="M' + 'L'.join(f'{px(x):.1f} {py(Y[l-1]):.1f}' for x, l in p) + '"/>')
    c = C['v']; linha((c-G, 1), (c-G, 2), (c, 3)); linha((c+G, 1), (c+G, 2), (c, 3)); linha((c, 3), (c, 5))
    c = C['m']; linha((c-G, 1), (c-G, 3), (c, 5)); linha((c+G, 1), (c+G, 3), (c, 5))
    c = C['t']; linha((c, 1), (c-G, 2), (c-G, 3), (c, 5)); linha((c, 1), (c+G, 2), (c+G, 3), (c, 5))
    c = C['d']; linha((c-G, 1), (c-G, 2), (c, 5)); linha((c+G, 1), (c+G, 3), (c, 5))
    c = C['a']
    for l in (-1, 1): linha((c, 1), (c+l*G, 2), (c+l*G, 5))
    def painel(cx, larg, seed):
        x0, x1 = px(cx) - larg / 2, px(cx) + larg / 2; y0, y1 = 62, 362; n = max(3, round(larg / 26)); w = (x1 - x0) / n
        toldo = ''.join(f'q{-w/2:.1f} 16 {-w:.1f} 0' for _ in range(n))
        vap = ''.join(f'<path d="M{x0+larg*f:.0f} 66c-14-14 12-20 0-36s8-14 4-22" stroke-width="7"/>' for f in (.22, .5, .78))
        return f'<g filter="url(#f{seed})"><path fill="#4c4d4c" stroke="none" d="M{x0} {y0}q{larg/2} -8 {larg} 0V{y1}{toldo}z"/><g fill="none" stroke="#4c4d4c" stroke-linecap="round">{vap}</g></g>'
    pan = ''.join(painel(C[k], lg, i + 41) for i, (k, lg) in enumerate((('v', 102), ('t', 102), ('m', 102), ('d', 102), ('a', 116))))
    f = ''.join(tremor(i, 9, .06) for i in range(41, 51)) + tremor(60, 3, .05)
    camada = lambda n, x: foto(n, f'<svg width="1248" height="768" viewBox="0 0 624 384">{f}{x}</svg>', 1248, 768, 'transparent').resize((624, 384), Image.LANCZOS)
    a, c = camada('fa', pan), camada('fc', f'<g fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round" filter="url(#f60)">{"".join(L)}</g>')
    a.putalpha(a.getchannel('A').point(lambda v: v * 77 // 255))
    bg = Image.alpha_composite(a, c); bg.save(WS + '/arte/fundo.png')
    t = Image.new('RGBA', (1024, 512)); t.paste(bg, (0, 0)); ktex(t, MOD + '/images/warly_st_background', {'warly_background': (0, 0, 624, 384)})
    # ícone e capa: Warly e a Maman, quadro do curta "Taste of Home", da Klei
    q = Image.open(WS + '/arte/taste_of_home.png').convert('RGB'); L = q.size[1]; e = 372
    i = q.crop((e, 0, e + L, L)).resize((512, 512), Image.LANCZOS); i.save(WS + '/icone.png'); i.save(TMP + '/fundo_capa.png')
    p = foto('capa', f'''<svg width="512" height="512"><image href="file://{TMP}/fundo_capa.png" width="512" height="512"/><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#1a0f0a" stop-opacity="0"/><stop offset="1" stop-color="#1a0f0a" stop-opacity=".85"/></linearGradient><path d="M0 0h512v512H0z" fill="url(#s)"/>
    <g font-family="G" text-anchor="middle" fill="#f6e7c8" stroke="#1a1210" stroke-width="13" paint-order="stroke" stroke-linejoin="round"><text x="256" y="432" font-size="54">Bruno’s Warly</text><text x="256" y="486" font-size="54">Skill Tree</text></g></svg>''', 512, 512, '#000').convert('RGB'); p.save(WS + '/preview.jpg', quality=90); p.save(MOD + '/preview.jpg', quality=90)
    ktex(i.convert('RGBA').resize((128, 128), Image.LANCZOS), MOD + '/modicon', {'modicon': (0, 0, 128, 128)})
