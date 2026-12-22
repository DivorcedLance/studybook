"""Arma docs/funda-conta/unidad-2.html y docs/js/funda-conta/u2-int.js a partir de los fragmentos de esta carpeta.

Fragmentos por tema (en este orden): resultados, patrimonio, flujo, integracion.
  <tema>.html  los cinco paneles del tema (pn-<tema>-teoria … pn-<tema>-interactivo), todos con hidden
  <tema>.js    registros SB.widget del tema (se envuelven en un bloque { … } propio)
Uso: python -X utf8 tools/funda-conta/src/u2/build.py
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))
TOPICS = [
    ('resultados', 'Estado de resultados', 'Ventas netas, costo de ventas, devengado y reserva legal'),
    ('patrimonio', 'Cambios en el patrimonio', 'Capital, reservas, resultados acumulados y dividendos'),
    ('flujo', 'Flujo de efectivo', 'Operación, inversión y financiamiento por el método directo'),
    ('integracion', 'Los cuatro estados de una empresa', 'ESF, ER, ECPN y EFE conectados: el caso del parcial'),
]
DESC = ('Unidad 2 de Fundamentos de Contabilidad (Universidad del Pacífico): estado de resultados, estado de cambios '
        'en el patrimonio neto y estado de flujo de efectivo, y el caso integrado del examen parcial. Teoría, ejercicios '
        'resueltos paso a paso, ejemplos de práctica, solucionarios de PC2 y parciales anteriores y práctica interactiva.')
KW = ('estado de resultados, costo de ventas, compras netas, descuento por pronto pago, devengado, reserva legal, '
      'estado de cambios en el patrimonio neto, dividendos, capitalización de utilidades, estado de flujo de efectivo, '
      'método directo, actividades de operación, inversión y financiamiento, examen parcial, Fundamentos de Contabilidad')
URL = 'https://divorcedlance.github.io/studybook/funda-conta/unidad-2.html'
TITLE = 'Unidad 2 · Fundamentos de Contabilidad | Studybook'

def read(name):
    p = os.path.join(HERE, name)
    return open(p, encoding='utf-8').read().strip() if os.path.exists(p) else ''

TABS = ('teoria', 'ejercicios', 'ejemplos', 'solucionarios', 'interactivo')
def placeholder(tid, name, only=TABS):
    out = []
    for tab in only:
        out.append('<div class="panel" id="pn-%s-%s" role="tabpanel" hidden>\n  <div class="box"><p>Esta parte de «%s» está en preparación.</p></div>\n</div>' % (tid, tab, name))
    return '\n\n'.join(out)

def topic_html(tid, name):
    """<tema>.html con los cinco paneles, o bien un archivo por panel: <tema>-<pestaña>.html"""
    f = read(tid + '.html')
    if f: return f
    return '\n\n'.join(read('%s-%s.html' % (tid, tab)) or placeholder(tid, name, (tab,)) for tab in TABS)

head = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(t)s</title>
<meta name="description" content="%(d)s">
<meta name="author" content="Jose Vergara">
<meta name="keywords" content="%(k)s">
<meta name="robots" content="index, follow">
<link rel="canonical" href="%(u)s">
<meta name="theme-color" content="#f6f7fa" id="meta-theme">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_PE">
<meta property="og:site_name" content="Studybook">
<meta property="og:title" content="%(t)s">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(u)s">
<meta property="og:image" content="https://divorcedlance.github.io/studybook/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Studybook: teoría, ejercicios resueltos y solucionarios">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(t)s">
<meta name="twitter:description" content="%(d)s">
<meta name="twitter:image" content="https://divorcedlance.github.io/studybook/assets/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
<link rel="stylesheet" href="../css/study.css">
<script>
var t='light';try{var g=localStorage.getItem('tema');if(g==='light'||g==='dark')t=g;}catch(e){}document.documentElement.setAttribute('data-theme',t);
</script>
<script src="../js/mathjax.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"></script>
</head>
<body>
<div class="wrap">
<header>
  <div class="top">
    <nav class="crumbs" aria-label="Ruta"><a href="../index.html">Studybook</a><span class="sep" aria-hidden="true">/</span><a href="index.html">Fundamentos de Contabilidad</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">Unidad 2</span></nav>
    <div class="top-btns"><button class="theme-btn search-btn" id="search-btn" type="button" aria-expanded="false" aria-controls="search-box"><span class="sic" aria-hidden="true">⌕</span><span>Buscar</span></button><button class="theme-btn" id="theme-btn" type="button"><span class="ic" aria-hidden="true"></span><span id="theme-txt">Modo oscuro</span></button></div>
  </div>
  <h1>Unidad 2</h1>
  <p class="lead">Estado de resultados, estado de cambios en el patrimonio neto y estado de flujo de efectivo, y el caso integrado con los cuatro estados que se evalúa en la PC2 y en el examen parcial. Elige el tema y luego la pestaña de teoría, ejercicios resueltos, ejemplos, solucionarios o práctica interactiva.</p>
</header>
<div class="sb-search" id="search-box" data-root="../" hidden></div>

<!-- sb:units --><!-- /sb:units -->
''' % dict(t=TITLE, d=DESC, k=KW, u=URL)

tail = '''
</div>

<div class="teo-card" id="teo-card" role="dialog" aria-label="Teoría" hidden><div class="teo-top" title="Arrastra para moverla"><span class="teo-grip" aria-hidden="true"></span><span class="label">Teoría que se usa</span><span class="teo-hint">arrástrala</span><button class="teo-close" type="button" aria-label="Cerrar">×</button></div><div class="teo-body"></div><button class="sim-btn teo-go" type="button">Ir a la teoría completa →</button></div>
<script src="../js/search-index.js"></script>
<script src="../js/search.js"></script>
<script src="../js/study.js"></script>
<script src="../js/iw.js"></script>
<script src="../js/funda-conta/u2-int.js"></script>
</body>
</html>
'''

tabs = '''<div class="tabs" role="tablist" aria-label="Contenido">
  <button class="tab" role="tab" id="tab-teoria" data-tab="teoria" aria-selected="true">Teoría</button>
  <button class="tab" role="tab" id="tab-ejercicios" data-tab="ejercicios" aria-selected="false">Ejercicios</button>
  <button class="tab" role="tab" id="tab-ejemplos" data-tab="ejemplos" aria-selected="false">Ejemplos</button>
  <button class="tab" role="tab" id="tab-solucionarios" data-tab="solucionarios" aria-selected="false">Solucionarios</button>
  <button class="tab" role="tab" id="tab-interactivo" data-tab="interactivo" aria-selected="false"><span class="tab-long">Interactivo</span><span class="tab-short">Interact.</span></button>
</div>
'''

def plural(n, a, b): return '%d %s' % (n, a if n == 1 else b)

# si ya existe la página, conserva la barra de unidades que puso sync.py
out_html = os.path.join(ROOT, 'docs', 'funda-conta', 'unidad-2.html')
if os.path.exists(out_html):
    m = re.search(r'<!-- sb:units -->.*?<!-- /sb:units -->', open(out_html, encoding='utf-8').read(), re.S)
    if m: head = head.replace('<!-- sb:units --><!-- /sb:units -->', m.group(0))

frags = []
for tid, name, sub in TOPICS:
    f = topic_html(tid, name)
    frags.append((tid, name, sub, f))

btns = ['<div class="topics" role="group" aria-label="Tema">']
for i, (tid, name, sub, f) in enumerate(frags):
    m = re.search(r'<div class="panel" id="pn-%s-ejercicios".*?(?=<div class="panel" id="pn-%s-ejemplos")' % (tid, tid), f, re.S)
    n = len(re.findall(r'<article class="ej"[ >]', m.group(0))) if m else 0
    s = sub + (' · ' + plural(n, 'ejercicio', 'ejercicios') if n else '')
    btns.append('  <button class="topic" data-topic="%s" aria-pressed="%s"><span class="t-name">%s</span><span class="t-sub">%s</span></button>' % (tid, 'true' if i == 0 else 'false', name, s))
btns.append('</div>\n')

body = []
for i, (tid, name, sub, f) in enumerate(frags):
    if i == 0:
        f = f.replace('<div class="panel" id="pn-%s-teoria" role="tabpanel" hidden>' % tid, '<div class="panel" id="pn-%s-teoria" role="tabpanel">' % tid, 1)
    body.append('<!-- ===================== %s ===================== -->\n\n%s' % (name.upper(), f))

html = head + '\n' + '\n'.join(btns) + '\n' + tabs + '\n' + '\n\n'.join(body) + '\n' + tail
open(out_html, 'w', encoding='utf-8', newline='\n').write(html)

js = ['/* Elementos interactivos de la Unidad 2 (Fundamentos de Contabilidad): estado de resultados, cambios en el patrimonio,',
      '   flujo de efectivo y los cuatro estados. Lo arma tools/funda-conta/src/u2/build.py a partir de los fragmentos por tema. */',
      '(function(){',
      '  const U=SB.ui, num=U.num, M=U.MINUS, NB="\\u00a0";',
      '  /* cifra contable: miles con espacio duro, sin decimales salvo que se pidan; negativos entre paréntesis */',
      '  const fm=(v,dec)=>{const s=num(Math.abs(v),dec===undefined?0:dec); return v<0&&Math.abs(v)>=0.5?"("+s+")":s};',
      '  const pct=v=>num(v)+NB+"%";',
      '  const so=v=>"S/"+NB+fm(v);']
for tid, name, sub, f in frags:
    j = read(tid + '.js')
    if j:
        js.append('\n  /* ======================= %s ======================= */\n  {\n%s\n  }' % (name.upper(), j))
js.append('})();\n')
open(os.path.join(ROOT, 'docs', 'js', 'funda-conta', 'u2-int.js'), 'w', encoding='utf-8', newline='\n').write('\n'.join(js))
print('ok:', out_html)
