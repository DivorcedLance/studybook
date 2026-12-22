"""Genera docs/funda-conta/unidad-1.html (Fundamentos de Contabilidad · Unidad 1).
Uso (desde la raíz del repo): python -X utf8 tools/funda-conta/src/u1/gen.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import ec, esf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'funda-conta', 'unidad-1.html')

DESC = ('Unidad 1 de Fundamentos de Contabilidad (Universidad del Pacífico): ecuación contable, plantilla de la ecuación por transacciones y estado de situación financiera '
        '(activo y pasivo corriente y no corriente, patrimonio, depreciación, pagos adelantados, impuesto a la renta y reserva legal). Teoría, ejercicios de las prácticas dirigidas resueltos paso a paso, ejemplos y solucionarios de la PC1.')
KEYS = 'ecuación contable, partida doble, activo, pasivo, patrimonio, estado de situación financiera, activo corriente, pasivo corriente, depreciación acumulada, reserva legal, impuesto a la renta, PC1, Fundamentos de Contabilidad'
URL = 'https://divorcedlance.github.io/studybook/funda-conta/unidad-1.html'
TITLE = 'Unidad 1 · Fundamentos de Contabilidad | Studybook'

HEAD = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Jose Vergara">
<meta name="keywords" content="{KEYS}">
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
    <nav class="crumbs" aria-label="Ruta"><a href="../index.html">Studybook</a><span class="sep" aria-hidden="true">/</span><a href="index.html">Fundamentos de Contabilidad</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">Unidad 1</span></nav>
    <div class="top-btns"><button class="theme-btn search-btn" id="search-btn" type="button" aria-expanded="false" aria-controls="search-box"><span class="sic" aria-hidden="true">⌕</span><span>Buscar</span></button><button class="theme-btn" id="theme-btn" type="button"><span class="ic" aria-hidden="true"></span><span id="theme-txt">Modo oscuro</span></button></div>
  </div>
  <h1>Unidad 1</h1>
  <p class="lead">Ecuación contable y estado de situación financiera: lo que entra en la PC1. Elige el tema y luego la pestaña de teoría, ejercicios resueltos, ejemplos, solucionarios o práctica interactiva.</p>
</header>
<div class="sb-search" id="search-box" data-root="../" hidden></div>

<!-- sb:units --><!-- /sb:units -->
'''

TABS = '''<div class="tabs" role="tablist" aria-label="Contenido">
  <button class="tab" role="tab" id="tab-teoria" data-tab="teoria" aria-selected="true">Teoría</button>
  <button class="tab" role="tab" id="tab-ejercicios" data-tab="ejercicios" aria-selected="false">Ejercicios</button>
  <button class="tab" role="tab" id="tab-ejemplos" data-tab="ejemplos" aria-selected="false">Ejemplos</button>
  <button class="tab" role="tab" id="tab-solucionarios" data-tab="solucionarios" aria-selected="false">Solucionarios</button>
  <button class="tab" role="tab" id="tab-interactivo" data-tab="interactivo" aria-selected="false"><span class="tab-long">Interactivo</span><span class="tab-short">Interact.</span></button>
</div>
'''

FOOT = '''</div>

<div class="teo-card" id="teo-card" role="dialog" aria-label="Teoría" hidden><div class="teo-top" title="Arrastra para moverla"><span class="teo-grip" aria-hidden="true"></span><span class="label">Teoría que se usa</span><span class="teo-hint">arrástrala</span><button class="teo-close" type="button" aria-label="Cerrar">×</button></div><div class="teo-body"></div><button class="sim-btn teo-go" type="button">Ir a la teoría completa →</button></div>
<script src="../js/search-index.js"></script>
<script src="../js/search.js"></script>
<script src="../js/study.js"></script>
<script src="../js/iw.js"></script>
<script src="../js/funda-conta/u1-int.js"></script>
</body>
</html>
'''


def jump_bar(items, label='Ir al ejercicio'):
    b = ''.join(f'<button{(" class=" + chr(34) + c + chr(34)) if c else ""} data-go="{i}">{n}</button>' for n, (i, c) in enumerate(items, 1))
    return f'  <div class="jump" aria-label="{label}">{b}</div>\n'


def errores_box(rows):
    body = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    return ('  <div class="box">\n    <h3>Errores y avisos encontrados en el material</h3>\n    <div class="tbl"><table>\n'
            '      <thead><tr><th>Ejercicio</th><th>El material dice</th><th>Lo correcto</th></tr></thead>\n'
            f'      <tbody>{body}</tbody>\n    </table></div>\n  </div>\n')


def topic_panels(mod, topic, intro_ej, intro_sl, groups_sl, iw, ex_groups):
    lg = legend()
    h = f'\n<!-- ===================== {topic.upper()} ===================== -->\n\n'
    hidden = '' if topic == 'ecuacion' else ' hidden'
    h += f'<div class="panel" id="pn-{topic}-teoria" role="tabpanel"{hidden}>\n  {lg}\n  <!-- video:{topic} -->\n{mod.teoria()}</div>\n\n'
    ejs = mod.ejercicios()
    h += f'<div class="panel" id="pn-{topic}-ejercicios" role="tabpanel" hidden>\n  {lg}\n  {DIF_LEG}\n  <div class="box"><p>{intro_ej}</p></div>\n'
    h += errores_box(mod.ERRORES) + jump_bar(mod.JUMP_EJ) + '\n'.join(ejs) + '</div>\n\n'
    exs = mod.ejemplos()
    ex_ids = re.findall(r'<article class="ej ex[^"]*" id="([^"]+)"', ''.join(exs))
    jb = [('Teoría', f'grp-{topic}-teo', 'jump-g')] + [(n, f'ex-{mod.AB}{n}-1', '') for n in range(1, len(mod.JUMP_EJ) + 1)]
    jbh = ''.join(f'<button{" class=" + chr(34) + c + chr(34) if c else ""} data-go="{i}">{n}</button>' for n, i, c in jb)
    h += (f'<div class="panel" id="pn-{topic}-ejemplos" role="tabpanel" hidden>\n  {lg}\n  {DIF_LEG}\n'
          '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay un ejemplo parecido a cada ejercicio (por ejemplo, 2.1 se parece al ejercicio 2), con cifras nuevas que cuadran.</p></div>\n'
          f'  <div class="jump" aria-label="Ir a los ejemplos del ejercicio">{jbh}</div>\n\n  <h2 class="ex-group" id="grp-{topic}-teo">Ejemplos de la teoría</h2>\n' + '\n'.join(exs) + '</div>\n\n')
    sls = mod.solucionarios()
    sl_ids = re.findall(r'<article class="ej sl" id="([^"]+)"', ''.join(sls))
    jg = ''.join(f'<button class="jump-g" data-go="{g}">{t}</button>' for g, t in groups_sl)
    jn = ''.join(f'<button data-go="{i}">{n}</button>' for n, i in enumerate(sl_ids, 1))
    h += (f'<div class="panel" id="pn-{topic}-solucionarios" role="tabpanel" hidden>\n  {lg}\n'
          f'  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>{intro_sl}</p>{DIF_LEG}</div>\n'
          f'  <div class="jump" aria-label="Ir al problema">{jg}{jn}</div>\n\n' + '\n'.join(sls) + '</div>\n\n')
    h += (f'<div class="panel" id="pn-{topic}-interactivo" role="tabpanel" hidden>\n  {lg}\n'
          '  <div class="box"><h3>Para explorar</h3><p>Prueba cuanto quieras: aquí nada se califica. Las prácticas cambian de datos cada vez y explican la respuesta.</p></div>\n')
    for name, color, title, lead in iw:
        h += f'\n  <section class="iw" data-iw="{name}" id="iw-{name}">\n    <h2{(" class=" + chr(34) + color + chr(34)) if color else ""}>{title}</h2>\n    <p class="iw-lead">{lead}</p>\n    <div class="iw-body"></div>\n  </section>\n'
    h += '</div>\n'
    return h, len(ejs)



def split_qquad(page):
    """Fórmulas en una línea con \\qquad: en móvil se muestran una parte por línea (d-only / m-only)."""
    def parts(tex):
        out, depth, cur, i = [], 0, '', 0
        while i < len(tex):
            if tex.startswith('\\qquad', i) and depth == 0:
                out.append(cur.strip()); cur = ''; i += 6; continue
            if tex[i] == '§':
                out.append(cur.strip()); cur = '{}'; i += 1; continue
            ch = tex[i]
            depth += ch == '{'
            depth -= ch == '}'
            cur += ch; i += 1
        out.append(cur.strip())
        return [x for x in out if x]

    def rep(m):
        cls, tex = m.group(1), m.group(2)
        ps = parts(tex)
        if len(ps) < 2:
            return m.group(0)
        tex = tex.replace('§', '')
        mob = '\\begin{gathered}' + '\\\\'.join(ps) + '\\end{gathered}'
        return (f'<div class="math{cls} d-only">\\[{tex}\\]</div>\n'
                f'<div class="math{cls} m-only">\\[{mob}\\]</div>')
    return re.sub(r'<div class="math([^"]*)">\\\[(.*?)\\\]</div>', rep, page, flags=re.S)


def main():
    ec.AB, esf.AB = 'ec', 'esf'
    p1, n1 = topic_panels(ec, 'ecuacion',
        'Los ejercicios de la Práctica Dirigida 1 (2025-2) y del material «para practicar» de la ecuación contable, resueltos paso a paso con la plantilla de la ecuación. En los problemas de texto, el primer paso es leer el enunciado marcando cada dato con un color.',
        'Las preguntas de transacciones de la PC1 (las que se resuelven con la plantilla de la ecuación y terminan en el estado de situación financiera), de la más reciente a la más antigua. La etiqueta dice de qué evaluación y pregunta salió. Las preguntas de saldos, impuesto y «faltan datos» están en el tema Estado de situación financiera.',
        [('grp-ecuacion-g261', 'Ciclo 2026-1'), ('grp-ecuacion-g260', 'Ciclo 2026-0'), ('grp-ecuacion-g252', 'Ciclo 2025-2'), ('grp-ecuacion-g251', 'Ciclo 2025-1'), ('grp-ecuacion-g250', 'Ciclo 2025-0'), ('grp-ecuacion-g242', 'Ciclo 2024-2'), ('grp-ecuacion-g241', 'Ciclo 2024-1'), ('grp-ecuacion-g240', 'Ciclo 2024-0'), ('grp-ecuacion-g232', 'Ciclo 2023-2')],
        [('ec-ecuacion', 't-az', '1. La ecuación que se mueve con cada transacción', 'Elige una transacción y su monto. Mira qué cuentas cambian y cómo el activo sigue siendo igual al pasivo más el patrimonio.'),
         ('ec-quiz', '', '2. Práctica: ¿cómo cambia la ecuación?', 'Sale una transacción distinta cada vez. Elige su efecto en el activo, el pasivo y el patrimonio.'),
         ('ec-elem', '', '3. Práctica: ¿a qué elemento pertenece la cuenta?', 'Activo, pasivo, patrimonio, ingreso o gasto. Incluye las cuentas que más se confunden.')],
        None)
    p2, n2 = topic_panels(esf, 'esf',
        'Los ejercicios de la Práctica Dirigida 2 (2025-2) y del material «para practicar» del estado de situación financiera, resueltos paso a paso. Los casos con transacciones usan la tabla de efectos (qué cuentas cambian en cada operación) y terminan en el ESF.',
        'Las preguntas de la PC1 sobre saldos, impuesto a la renta, reserva legal, reclasificaciones y «faltan datos», de la más reciente a la más antigua. Las preguntas de transacciones están en el tema Ecuación contable.',
        [('grp-esf-g261', 'Ciclo 2026-1'), ('grp-esf-g260', 'Ciclo 2026-0'), ('grp-esf-g252', 'Ciclo 2025-2'), ('grp-esf-g251', 'Ciclo 2025-1')] + esf.EXTRA_GROUPS,
        [('esf-clasif', 't-az', '1. Práctica: ¿corriente o no corriente?', 'Clasifica cada cuenta en activo corriente, activo no corriente, pasivo corriente, pasivo no corriente o patrimonio.'),
         ('esf-dep', 't-na', '2. Depreciación acumulada mes a mes', 'Cambia el costo, el valor de rescate, la vida útil y la fecha de compra. Mira el gasto anual, el mensual, los meses que van y la depreciación acumulada.'),
         ('esf-irrl', 't-mo', '3. Práctica: impuesto a la renta y reserva legal', 'Con datos nuevos cada vez: el impuesto, la reserva legal con su tope de 20 % del capital y los resultados acumulados finales.')],
        None)
    topics = ('<div class="topics" role="group" aria-label="Tema">\n'
              f'  <button class="topic" data-topic="ecuacion" aria-pressed="true"><span class="t-name">Ecuación contable</span><span class="t-sub">Elementos, partida doble, plantilla por transacciones · {n1} ejercicios</span></button>\n'
              f'  <button class="topic" data-topic="esf" aria-pressed="false"><span class="t-name">Estado de situación financiera</span><span class="t-sub">Corriente y no corriente, depreciación, impuesto y reserva legal · {n2} ejercicios</span></button>\n'
              '</div>\n\n')
    page = HEAD + '\n' + topics + TABS + p1 + p2 + FOOT
    # números de los enunciados copiados (85,000) al formato del KIT (85&nbsp;000); no toca <head> ni MathJax (\\,)
    i = page.find('</header>')
    page = page[:i] + re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '&nbsp;', page[i:])
    page = split_qquad(page)
    validate(page)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
    print('escrito', OUT, len(page), 'bytes')


def validate(page):
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f'ids repetidos: {dup}'
    S_ = set(ids)
    for attr in ['data-goto', 'data-go']:
        for v in re.findall(attr + r'="([^"]+)"', page):
            assert v in S_, f'{attr} sin destino: {v}'
    for v in re.findall(r'data-teo="([^"]+)"', page):
        for t in v.split():
            assert t in S_, f'data-teo sin destino: {t}'
    for v in re.findall(r'data-iw="([^"]+)"', page):
        assert 'iw-' + v in S_
    for i in ids:
        assert re.fullmatch(r'[a-z0-9-]+', i), f'id no válido: {i}'
    assert '\\(' not in re.sub(r'\\\(.*?\\\)', '', page, flags=re.S), 'MathJax sin cerrar'


if __name__ == '__main__':
    main()
