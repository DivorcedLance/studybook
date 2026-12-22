"""Arma docs/funda-conta/unidad-5.html y docs/js/funda-conta/u5-int.js.

Cada tema es un módulo (costos.py, cvu.py, ratios.py) con TOPIC = {id, name, sub} y panels() → {pestaña: html interior}.
El interactivo de cada tema está en <id>.js (un IIFE con SB.widget(...)); aquí se concatenan.
Uso (desde cualquier carpeta): python -X utf8 tools/funda-conta/src/u5/build.py
"""
import importlib, os, re, sys, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, HERE)
import lib  # noqa: E402

ORDER = [('costos', 'Costos de producción', 'Clasificación, estado de costo, CIF aplicados y empresa industrial'),
         ('cvu', 'Costo-volumen-utilidad', 'Margen de contribución, punto de equilibrio, utilidad meta y mezcla'),
         ('ratios', 'Análisis de estados financieros', 'Vertical y horizontal, liquidez, gestión, solvencia, rentabilidad y Dupont')]
TABS = ['teoria', 'ejercicios', 'ejemplos', 'solucionarios', 'interactivo']

DESC = ('Unidad 5 de Fundamentos de Contabilidad (Universidad del Pacífico): costos de producción, estado de costo de productos '
        'terminados y vendidos, CIF aplicados, costo-volumen-utilidad, punto de equilibrio y análisis de estados financieros con ratios. '
        'Teoría, ejercicios resueltos paso a paso, ejemplos y solucionarios de PC5 y exámenes finales.')
KEYW = ('costos de producción, materia prima, mano de obra directa, CIF, costos indirectos de fabricación, estado de costo de productos terminados y vendidos, '
        'CIF aplicados, subaplicación, sobreaplicación, empresa industrial, costo-volumen-utilidad, punto de equilibrio, margen de contribución, margen de seguridad, '
        'ratios financieros, liquidez, rotación, endeudamiento, ROA, ROE, Dupont, análisis vertical, análisis horizontal, Fundamentos de Contabilidad')

HEAD = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Unidad 5 · Fundamentos de Contabilidad | Studybook</title>
<meta name="description" content="{desc}">
<meta name="author" content="Jose Vergara">
<meta name="keywords" content="{keyw}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://divorcedlance.github.io/studybook/funda-conta/unidad-5.html">
<meta name="theme-color" content="#f6f7fa" id="meta-theme">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_PE">
<meta property="og:site_name" content="Studybook">
<meta property="og:title" content="Unidad 5 · Fundamentos de Contabilidad | Studybook">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://divorcedlance.github.io/studybook/funda-conta/unidad-5.html">
<meta property="og:image" content="https://divorcedlance.github.io/studybook/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Studybook: teoría, ejercicios resueltos y solucionarios">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Unidad 5 · Fundamentos de Contabilidad | Studybook">
<meta name="twitter:description" content="{desc}">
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
    <nav class="crumbs" aria-label="Ruta"><a href="../index.html">Studybook</a><span class="sep" aria-hidden="true">/</span><a href="index.html">Fundamentos de Contabilidad</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">Unidad 5</span></nav>
    <div class="top-btns"><button class="theme-btn search-btn" id="search-btn" type="button" aria-expanded="false" aria-controls="search-box"><span class="sic" aria-hidden="true">⌕</span><span>Buscar</span></button><button class="theme-btn" id="theme-btn" type="button"><span class="ic" aria-hidden="true"></span><span id="theme-txt">Modo oscuro</span></button></div>
  </div>
  <h1>Unidad 5</h1>
  <p class="lead">Costos de producción, costo-volumen-utilidad y análisis de estados financieros: lo que entra en la PC5 y buena parte del final. Elige el tema y luego la pestaña de teoría, ejercicios resueltos, ejemplos, solucionarios o interactivo.</p>
</header>
<div class="sb-search" id="search-box" data-root="../" hidden></div>

<!-- sb:units --><!-- /sb:units -->
'''

TAIL = '''
</div>

<div class="teo-card" id="teo-card" role="dialog" aria-label="Teoría" hidden><div class="teo-top" title="Arrastra para moverla"><span class="teo-grip" aria-hidden="true"></span><span class="label">Teoría que se usa</span><span class="teo-hint">arrástrala</span><button class="teo-close" type="button" aria-label="Cerrar">×</button></div><div class="teo-body"></div><button class="sim-btn teo-go" type="button">Ir a la teoría completa →</button></div>
<script src="../js/search-index.js"></script>
<script src="../js/search.js"></script>
<script src="../js/study.js"></script>
<script src="../js/iw.js"></script>
<script src="../js/funda-conta/u5-int.js"></script>
</body>
</html>
'''

TABBAR = '''<div class="tabs" role="tablist" aria-label="Contenido">
  <button class="tab" role="tab" id="tab-teoria" data-tab="teoria" aria-selected="true">Teoría</button>
  <button class="tab" role="tab" id="tab-ejercicios" data-tab="ejercicios" aria-selected="false">Ejercicios</button>
  <button class="tab" role="tab" id="tab-ejemplos" data-tab="ejemplos" aria-selected="false">Ejemplos</button>
  <button class="tab" role="tab" id="tab-solucionarios" data-tab="solucionarios" aria-selected="false">Solucionarios</button>
  <button class="tab" role="tab" id="tab-interactivo" data-tab="interactivo" aria-selected="false"><span class="tab-long">Interactivo</span><span class="tab-short">Interact.</span></button>
</div>
'''


def placeholder(tid, tab):
    return lib.legend() + '\n  <div class="box"><p>Esta sección se está preparando.</p></div>'


def main():
    topics, js = [], []
    for tid, name, sub in ORDER:
        try:
            mod = importlib.import_module(tid)
            pans = mod.panels()
            sub = getattr(mod, 'SUB', sub)
        except ModuleNotFoundError as e:
            if e.name != tid:
                raise
            pans = {}
        except Exception:
            traceback.print_exc()
            print('!! el tema %s falló; se deja un marcador' % tid)
            pans = {}
        for t in TABS:
            pans.setdefault(t, placeholder(tid, t))
        if '<!-- video:%s -->' % tid not in pans['teoria']:
            pans['teoria'] = pans['teoria'].replace('</div>', '</div>\n  <!-- video:%s -->' % tid, 1)
        nej = len(re.findall(r'<article class="ej"[ >]', pans['ejercicios']))
        topics.append((tid, name, sub, nej, pans))
        jf = os.path.join(HERE, tid + '.js')
        if os.path.exists(jf):
            js.append(open(jf, encoding='utf-8').read().strip())
    out = [HEAD.format(desc=DESC, keyw=KEYW)]
    out.append('<div class="topics" role="group" aria-label="Tema">')
    for i, (tid, name, sub, nej, _) in enumerate(topics):
        cnt = (' · %d ejercicio%s' % (nej, '' if nej == 1 else 's')) if nej else ''
        out.append('  <button class="topic" data-topic="%s" aria-pressed="%s"><span class="t-name">%s</span><span class="t-sub">%s%s</span></button>'
                   % (tid, 'true' if i == 0 else 'false', name, sub, cnt))
    out.append('</div>\n')
    out.append(TABBAR)
    for i, (tid, name, sub, nej, pans) in enumerate(topics):
        out.append('<!-- ===================== %s ===================== -->\n' % name.upper())
        for t in TABS:
            out.append(lib.panel(tid, t, pans[t], hidden=not (i == 0 and t == 'teoria')))
    page = '\n'.join(out) + TAIL
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = sorted({x for x in ids if ids.count(x) > 1})
    if dup:
        print('!! ids repetidos:', dup)
    for x in ids:
        if not re.fullmatch(r'[a-z0-9-]+', x):
            print('!! id con caracteres no permitidos:', x)
    gos = set(re.findall(r'data-go(?:to)?="([^"]+)"', page))
    teos = set(w for g in re.findall(r'data-teo="([^"]+)"', page) for w in g.split())
    idset = set(ids)
    for g in sorted((gos | teos) - idset):
        print('!! enlace a un id que no existe:', g)
    dst = os.path.join(ROOT, 'docs', 'funda-conta', 'unidad-5.html')
    with open(dst, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(page)
    jdst = os.path.join(ROOT, 'docs', 'js', 'funda-conta', 'u5-int.js')
    os.makedirs(os.path.dirname(jdst), exist_ok=True)
    with open(jdst, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('/* Elementos interactivos de la Unidad 5 (Fundamentos de Contabilidad): costos, costo-volumen-utilidad y ratios.\n'
                 '   Se genera con tools/funda-conta/src/u5/build.py a partir de costos.js, cvu.js y ratios.js. */\n' + '\n\n'.join(js) + '\n')
    print('ok: %s (%d KB), %d temas, ejercicios %s' % (dst, len(page) // 1024, len(topics), [t[3] for t in topics]))


if __name__ == '__main__':
    main()
