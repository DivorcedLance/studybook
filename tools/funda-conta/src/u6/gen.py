"""Genera docs/funda-conta/unidad-6.html y docs/js/funda-conta/u6-int.js.
Uso (desde la raíz del repo studybook): python -X utf8 tools/funda-conta/src/u6/gen.py"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
import lib
import pc, fin
from cases import CASES, PRIN, PAIRS

DESC = ('Unidad 6 de Fundamentos de Contabilidad (Universidad del Pacífico): principios de contabilidad generalmente aceptados (PCGA) '
        'aplicados a casos y repaso del examen final con los finales 2026-1, 2026-0 y 2025-1 resueltos, seminarios pre final y simulacro.')
TITLE = 'Unidad 6 · Fundamentos de Contabilidad | Studybook'
URL = 'https://divorcedlance.github.io/studybook/funda-conta/unidad-6.html'

HEAD = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Jose Vergara">
<meta name="keywords" content="PCGA, principios contables, devengado, realización, asociación, empresa en marcha, costo histórico, conservadurismo, prudencia, materialidad, uniformidad, revelación suficiente, examen final, costos, CVU, ratios, cierre contable, reserva legal, Fundamentos de Contabilidad, Universidad del Pacífico">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#f6f7fa" id="meta-theme">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_PE">
<meta property="og:site_name" content="Studybook">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="https://divorcedlance.github.io/studybook/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Studybook: teoría, ejercicios resueltos y solucionarios">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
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
    <nav class="crumbs" aria-label="Ruta"><a href="../index.html">Studybook</a><span class="sep" aria-hidden="true">/</span><a href="index.html">Fundamentos de Contabilidad</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">Unidad 6</span></nav>
    <div class="top-btns"><button class="theme-btn search-btn" id="search-btn" type="button" aria-expanded="false" aria-controls="search-box"><span class="sic" aria-hidden="true">⌕</span><span>Buscar</span></button><button class="theme-btn" id="theme-btn" type="button"><span class="ic" aria-hidden="true"></span><span id="theme-txt">Modo oscuro</span></button></div>
  </div>
  <h1>Unidad 6</h1>
  <p class="lead">Principios contables (PCGA) y repaso del examen final. Elige el tema y luego la pestaña de teoría, ejercicios resueltos, ejemplos, solucionarios o práctica interactiva.</p>
</header>
<div class="sb-search" id="search-box" data-root="../" hidden></div>

<!-- sb:units --><!-- /sb:units -->

<div class="topics" role="group" aria-label="Tema">
  <button class="topic" data-topic="pcga" aria-pressed="true"><span class="t-name">Principios contables</span><span class="t-sub">PCGA en casos: qué principio se incumple y cómo cambia la utilidad · {pc.COUNT} ejercicios</span></button>
  <button class="topic" data-topic="final" aria-pressed="false"><span class="t-name">Repaso del examen final</span><span class="t-sub">Finales 2026-1, 2026-0 y 2025-1, seminarios y simulacro · {fin.COUNT} ejercicios</span></button>
</div>

<div class="tabs" role="tablist" aria-label="Contenido">
  <button class="tab" role="tab" id="tab-teoria" data-tab="teoria" aria-selected="true">Teoría</button>
  <button class="tab" role="tab" id="tab-ejercicios" data-tab="ejercicios" aria-selected="false">Ejercicios</button>
  <button class="tab" role="tab" id="tab-ejemplos" data-tab="ejemplos" aria-selected="false">Ejemplos</button>
  <button class="tab" role="tab" id="tab-solucionarios" data-tab="solucionarios" aria-selected="false">Solucionarios</button>
  <button class="tab" role="tab" id="tab-interactivo" data-tab="interactivo" aria-selected="false"><span class="tab-long">Interactivo</span><span class="tab-short">Interact.</span></button>
</div>
'''

TAIL = '''
</div>

<div class="teo-card" id="teo-card" role="dialog" aria-label="Teoría" hidden><div class="teo-top" title="Arrastra para moverla"><span class="teo-grip" aria-hidden="true"></span><span class="label">Teoría que se usa</span><span class="teo-hint">arrástrala</span><button class="teo-close" type="button" aria-label="Cerrar">×</button></div><div class="teo-body"></div><button class="sim-btn teo-go" type="button">Ir a la teoría completa →</button></div>
<script src="../js/search-index.js"></script>
<script src="../js/search.js"></script>
<script src="../js/study.js"></script>
<script src="../js/iw.js"></script>
<script src="../js/funda-conta/u6-int.js"></script>
</body>
</html>
'''


def panels(mod, name, label):
    out = [f'\n<!-- ===================== {label} ===================== -->\n']
    first = mod is pc
    for tab in ['teoria', 'ejercicios', 'ejemplos', 'solucionarios', 'interactivo']:
        hid = '' if (first and tab == 'teoria') else ' hidden'
        out.append(f'\n<div class="panel" id="pn-{name}-{tab}" role="tabpanel"{hid}>\n  {mod.PANELS[tab]}\n</div>\n')
    return ''.join(out)


html = HEAD + panels(pc, 'pcga', 'PRINCIPIOS CONTABLES') + panels(fin, 'final', 'REPASO DEL EXAMEN FINAL') + TAIL
html = lib.fix(html)
# los ids deben ser únicos
ids = re.findall(r'\sid="([^"]+)"', html)
dup = sorted({i for i in ids if ids.count(i) > 1})
if dup:
    print('IDS REPETIDOS:', dup)
bad = [i for i in ids if not re.fullmatch(r'[a-z0-9-]+', i)]
if bad:
    print('IDS NO VÁLIDOS:', bad)
# destinos de data-goto / data-go / data-teo
for attr in ['data-goto', 'data-go']:
    for t in re.findall(attr + r'="([^"]+)"', html):
        if t not in ids:
            print('DESTINO INEXISTENTE', attr, t)
for t in re.findall(r'data-teo="([^"]+)"', html):
    for x in t.split():
        if x not in ids:
            print('TEORÍA INEXISTENTE', x)
open(os.path.join(ROOT, 'docs', 'funda-conta', 'unidad-6.html'), 'w', encoding='utf-8', newline='\n').write(html)

# ---------------- banco del simulacro
SKIP = {'sl-fin-12', 'sl-fin-19'}  # dependen de la pregunta anterior
bank = []
for q in lib.BANK:
    if q['id'] in SKIP:
        continue
    bank.append({k: (lib.fix(v) if isinstance(v, str) else [lib.fix(x) for x in v] if isinstance(v, list) else v) for k, v in q.items()})
from collections import Counter
print('banco:', len(bank), dict(Counter(q['b'] for q in bank)))
js = open(os.path.join(HERE, 'u6-int.tpl.js'), encoding='utf-8').read()
js = js.replace('/*BANK*/[]', json.dumps(bank, ensure_ascii=False)).replace('/*CASES*/[]', json.dumps(CASES, ensure_ascii=False))
js = js.replace('/*PRIN*/{}', json.dumps(PRIN, ensure_ascii=False)).replace('/*PAIRS*/{}', json.dumps(PAIRS, ensure_ascii=False))
os.makedirs(os.path.join(ROOT, 'docs', 'js', 'funda-conta'), exist_ok=True)
open(os.path.join(ROOT, 'docs', 'js', 'funda-conta', 'u6-int.js'), 'w', encoding='utf-8', newline='\n').write(js)
print('ok', len(html), 'bytes;', 'PCGA', pc.COUNT, 'ej;', 'final', fin.COUNT, 'ej; casos', len(CASES))
