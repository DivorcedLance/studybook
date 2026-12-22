"""Genera docs/funda-conta/unidad-3.html (Unidad 3 · Registro de transacciones).
Uso (desde la raíz del repo): python -X utf8 tools/funda-conta/src/u3/gen.py
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib
import t_asientos, t_mercaderia, t_comprobacion

ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'funda-conta', 'unidad-3.html')

TOPICS = [('asientos', 'Asientos y partida doble', t_asientos), ('mercaderia', 'Compra y venta de mercadería', t_mercaderia),
          ('comprobacion', 'Mayor y balance de comprobación', t_comprobacion)]
TABS = [('teoria', 'Teoría'), ('ejercicios', 'Ejercicios'), ('ejemplos', 'Ejemplos'), ('solucionarios', 'Solucionarios'), ('interactivo', 'Interactivo')]

DESC = ('Unidad 3 de Fundamentos de Contabilidad (Universidad del Pacífico): asientos y partida doble, elemento de cada cuenta, compra y venta de mercadería '
        'con sistema periódico, descuento por pronto pago, libro mayor y balance de comprobación. Teoría, ejercicios resueltos paso a paso, ejemplos y solucionarios de la PC3.')
TITLE = 'Unidad 3 · Fundamentos de Contabilidad | Studybook'
URL = 'https://divorcedlance.github.io/studybook/funda-conta/unidad-3.html'

HEAD = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="author" content="Jose Vergara">
<meta name="keywords" content="asientos contables, partida doble, debe y haber, libro diario, libro mayor, cuentas T, balance de comprobación, sistema periódico, compras, devoluciones sobre compras, descuento por pronto pago, anticipo de clientes, entregas a rendir cuenta, Fundamentos de Contabilidad, PC3">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{u}">
<meta name="theme-color" content="#f6f7fa" id="meta-theme">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_PE">
<meta property="og:site_name" content="Studybook">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="https://divorcedlance.github.io/studybook/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Studybook: teoría, ejercicios resueltos y solucionarios">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="https://divorcedlance.github.io/studybook/assets/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
<link rel="stylesheet" href="../css/study.css">
<script>
var t='light';try{{var g=localStorage.getItem('tema');if(g==='light'||g==='dark')t=g;}}catch(e){{}}document.documentElement.setAttribute('data-theme',t);
</script>
<script src="../js/mathjax.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"></script>
</head>
<body>
<div class="wrap">
<header>
  <div class="top">
    <nav class="crumbs" aria-label="Ruta"><a href="../index.html">Studybook</a><span class="sep" aria-hidden="true">/</span><a href="index.html">Fundamentos de Contabilidad</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">Unidad 3</span></nav>
    <div class="top-btns"><button class="theme-btn search-btn" id="search-btn" type="button" aria-expanded="false" aria-controls="search-box"><span class="sic" aria-hidden="true">⌕</span><span>Buscar</span></button><button class="theme-btn" id="theme-btn" type="button"><span class="ic" aria-hidden="true"></span><span id="theme-txt">Modo oscuro</span></button></div>
  </div>
  <h1>Unidad 3</h1>
  <p class="lead">Registro de transacciones (lo que entra en la PC3): asientos y partida doble, compra y venta de mercadería con el sistema periódico, libro mayor y balance de comprobación. Elige el tema y luego la pestaña de teoría, ejercicios resueltos, ejemplos, solucionarios o práctica interactiva.</p>
</header>
<div class="sb-search" id="search-box" data-root="../" hidden></div>

<!-- sb:units --><!-- /sb:units -->
'''.format(t=TITLE, d=DESC, u=URL)

FOOT = '''<div class="teo-card" id="teo-card" role="dialog" aria-label="Teoría" hidden><div class="teo-top" title="Arrastra para moverla"><span class="teo-grip" aria-hidden="true"></span><span class="label">Teoría que se usa</span><span class="teo-hint">arrástrala</span><button class="teo-close" type="button" aria-label="Cerrar">×</button></div><div class="teo-body"></div><button class="sim-btn teo-go" type="button">Ir a la teoría completa →</button></div>
<script src="../js/search-index.js"></script>
<script src="../js/search.js"></script>
<script src="../js/study.js"></script>
<script src="../js/iw.js"></script>
<script src="../js/funda-conta/u3-int.js"></script>
</body>
</html>
'''


def build():
    out = [HEAD]
    out.append('<div class="topics" role="group" aria-label="Tema">\n')
    for i, (k, name, mod) in enumerate(TOPICS):
        out.append('  <button class="topic" data-topic="%s" aria-pressed="%s"><span class="t-name">%s</span><span class="t-sub">%s</span></button>\n'
                   % (k, 'true' if i == 0 else 'false', name, mod.SUB))
    out.append('</div>\n\n<div class="tabs" role="tablist" aria-label="Contenido">\n')
    for i, (k, name) in enumerate(TABS):
        lab = name if k != 'interactivo' else '<span class="tab-long">Interactivo</span><span class="tab-short">Interact.</span>'
        out.append('  <button class="tab" role="tab" id="tab-%s" data-tab="%s" aria-selected="%s">%s</button>\n' % (k, k, 'true' if i == 0 else 'false', lab))
    out.append('</div>\n')
    for ti, (k, name, mod) in enumerate(TOPICS):
        P = mod.panels()
        out.append('\n<!-- ===================== %s ===================== -->\n' % name.upper())
        for i, (tab, _) in enumerate(TABS):
            hidden = '' if (ti == 0 and i == 0) else ' hidden'
            out.append('\n<div class="panel" id="pn-%s-%s" role="tabpanel"%s>\n%s</div>\n' % (k, tab, hidden, P[tab]))
    out.append('\n' + FOOT)
    html = ''.join(out)
    # comprobaciones
    ids = re.findall(r'\sid="([^"]+)"', html)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    assert not dup, ('ids repetidos', dup)
    bad = [i for i in ids if not re.fullmatch(r'[a-z0-9-]+', i)]
    assert not bad, ('ids con caracteres no válidos', bad)
    idset = set(ids)
    targets = re.findall(r'data-(?:goto|go)="([^"]+)"', html) + [t for g in re.findall(r'data-teo="([^"]+)"', html) for t in g.split()]
    missing = sorted({t for t in targets if t not in idset})
    assert not missing, ('enlaces sin destino', missing)
    for w in re.findall(r'data-iw="([^"]+)"', html):
        assert 'id="iw-%s"' % w in html
    open(OUT, 'w', encoding='utf-8', newline='\n').write(html)
    n = {k: len(re.findall(r'<article class="ej', html)) for k in ['x']}
    print('escrito', OUT, len(html) // 1024, 'KB')
    for k, name, mod in TOPICS:
        P = mod.panels()
        print(' ', k, {tab: len(re.findall(r'<article ', P[tab])) for tab, _ in TABS}, 'iw', len(re.findall(r'data-iw=', P['interactivo'])))


if __name__ == '__main__':
    build()
