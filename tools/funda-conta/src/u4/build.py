"""Genera docs/funda-conta/unidad-4.html.  Uso: python -X utf8 tools/funda-conta/src/u4/build.py
Junta los módulos de contenido (aj.py, bk.py, ci.py) y, si existen, los de apoyo (sl_old.py, sl_ef.py, ej_extra.py)."""
import os, re, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'funda-conta', 'unidad-4.html')
from lib import dif


def opt(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name == name:
            print('(sin %s)' % name)
            return None
        raise


import aj, bk, ci
EXTRA = {n: opt(n) for n in ('ej_extra', 'sl_old', 'sl_ef')}

LEGEND = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
          '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
          '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
          '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">%s</span></div>')
NOTE = 'En «Leer el enunciado», cada color une una frase con el elemento que afecta.'
DIFLEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it">%s un solo ajuste o cálculo directo</span>'
          '<span class="it">%s varios ajustes o hay que contar meses y saldos</span><span class="it">%s caso completo o con trampas</span></p>') % (dif(1), dif(2), dif(3))

TOPICS = [
    ('ajustes', 'aj', 'Asientos de ajuste', 'Costo de ventas, devengados, depreciación, cobranza dudosa', aj),
    ('constructivo', 'bk', 'Balance constructivo', 'Hoja de trabajo, impuesto a la renta y reserva legal', bk),
    ('cierre', 'ci', 'Cierre contable', 'Cierre de resultados y de balance, reapertura', ci),
]
X = {'ajustes': 'AJ', 'constructivo': 'BK', 'cierre': 'CI'}


def ids(h, pat):
    return re.findall(r'<article class="ej[^"]*" id="(%s)"' % pat, h)


def renum(h):
    """renumera el número visible de los artículos (no ex-teo) en orden."""
    n = [0]

    def f(m):
        if 'ex-teo' in m.group(1):
            return m.group(0)
        n[0] += 1
        return m.group(1) + '<span class="num">%d</span>' % n[0]
    return re.sub(r'(<article class="ej(?! ex)[^"]*" id="[^"]+">\s*<div class="ej-head">)<span class="num">[^<]*</span>', f, h)


def sort_groups(h):
    """ordena los grupos de solucionarios por ciclo (2026-1 primero); dentro del ciclo, PC antes que EF."""
    parts = re.split(r'(?=  <h2 class="ex-group")', h)
    head, groups = parts[0], parts[1:]
    def key(g):
        m = re.search(r'id="grp-[a-z]+-(c|ef)(\d+)"', g)
        return (-int(m.group(2)), 0 if m.group(1) == 'c' else 1) if m else (0, 0)
    return head + ''.join(sorted(groups, key=key))


def jump(h, pat, groups=None, cls_fn=None):
    b = []
    for gid, gt in (groups or []):
        b.append('<button class="jump-g" data-go="%s">%s</button>' % (gid, gt))
    for i, a in enumerate(re.finditer(r'<article class="(ej[^"]*)" id="(%s)">(.*?)</article>' % pat, h, re.S), 1):
        num = re.search(r'<span class="num">([^<]*)</span>', a.group(3)).group(1)
        c = ''
        if 'chip bad' in a.group(3):
            c = ' class="bad"'
        elif 'chip warnc' in a.group(3):
            c = ' class="warnc"'
        b.append('<button%s data-go="%s">%s</button>' % (c, a.group(2), num))
    return '  <div class="jump" aria-label="Ir al ejercicio">%s</div>\n' % ''.join(b)


def err_table(rows):
    if not rows:
        return '<p>No encontramos errores en los solucionarios de este tema.</p>'
    tr = ''.join('<tr><td>%s</td><td data-label="El solucionario dice">%s</td><td data-label="Lo correcto">%s</td></tr>' % (re.sub(r'^Ejercicio\s+', '', r[0]), r[1], r[2]) for r in rows)
    return '<div class="tbl u4-err"><table><thead><tr><th>Ejercicio</th><th>El solucionario dice</th><th>Lo correcto</th></tr></thead><tbody>%s</tbody></table></div>' % tr


def panel(topic, tab, body, hidden=True):
    return '<div class="panel" id="pn-%s-%s" role="tabpanel"%s>\n  %s\n%s</div>\n\n' % (topic, tab, ' hidden' if hidden else '', LEGEND % NOTE, body)


def build():
    parts = []
    counts = {}
    for ti, (topic, abr, name, sub, mod) in enumerate(TOPICS):
        P = mod.panels()
        xs = X[topic]
        ex = EXTRA['ej_extra']
        ej = P['ejercicios'] + (getattr(ex, xs + '_EJ', '') if ex else '')
        exs = P['ejemplos'] + (getattr(ex, xs + '_EX', '') if ex else '')
        errs = list(P.get('errores', [])) + (list(getattr(ex, 'ERR_' + xs, [])) if ex else [])
        sl = P['solucionarios']
        for m in ('sl_old', 'sl_ef'):
            if EXTRA[m]:
                sl += getattr(EXTRA[m], xs, '')
        sl = sort_groups(sl)
        ej = renum(ej)
        sl = renum(sl)
        n_ej = len(ids(ej, abr + r'\d+'))
        counts[topic] = n_ej
        # Teoría
        parts.append('<!-- ===================== %s ===================== -->\n\n' % name.upper())
        parts.append(panel(topic, 'teoria', '  <!-- video:%s -->\n%s' % (topic, P['teoria']), hidden=ti > 0))
        # Ejercicios
        intro = '  %s\n  <div class="box"><p>%s</p></div>\n  <div class="box">\n    <h3>Errores encontrados</h3>\n    %s\n  </div>\n' % (
            DIFLEG, P['intro_ej'], err_table(errs))
        parts.append(panel(topic, 'ejercicios', intro + jump(ej, abr + r'\d+') + ej))
        # Ejemplos
        grp_teo = 'grp-%s-teo' % topic
        jb = ['<button data-go="%s">Teoría</button>' % grp_teo]
        for e in ids(ej, abr + r'\d+'):
            first = re.search(r'id="(ex-%s-\d+)"' % e, exs)
            if first:
                num = re.search(r'<article class="ej[^"]*" id="%s">\s*<div class="ej-head"><span class="num">([^<]*)' % e, ej).group(1)
                jb.append('<button data-go="%s">%s</button>' % (first.group(1), num))
        exintro = ('  %s\n  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay uno o dos ejemplos '
                   'parecidos a cada ejercicio (por ejemplo, 3.1 y 3.2 se parecen al ejercicio 3), con cifras nuevas que cuadran.</p></div>\n'
                   '  <div class="jump" aria-label="Ir a los ejemplos del ejercicio">%s</div>\n') % (DIFLEG, ''.join(jb))
        # numera ejemplos «N.k» según el ejercicio
        def exnum(m):
            e, k = m.group(2), m.group(3)
            mm = re.search(r'<article class="ej[^"]*" id="%s">\s*<div class="ej-head"><span class="num">([^<]*)' % e, ej)
            n = mm.group(1) if mm else e
            return m.group(1) + '<span class="num">%s.%s</span>' % (n, k)
        exs = re.sub(r'(<article class="ej ex" id="ex-((?:%s)\d+)-(\d+)">\s*<div class="ej-head">)<span class="num">[^<]*</span>' % abr, exnum, exs)
        parts.append(panel(topic, 'ejemplos', exintro + exs))
        # Solucionarios
        groups = re.findall(r'<h2 class="ex-group" id="([^"]+)">([^<]+)</h2>', sl)
        slintro = ('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de este tema que salieron en prácticas '
                   'calificadas (PC) y exámenes finales (EF) de ciclos anteriores, resueltas paso a paso. La etiqueta de cada una dice de qué '
                   'evaluación y pregunta salió. Si el solucionario oficial tenía un error, lo señalamos.</p>%s</div>\n') % DIFLEG
        parts.append(panel(topic, 'solucionarios', slintro + jump(sl, r'sl-%s-\d+' % abr, groups) + sl))
        parts.append(panel(topic, 'interactivo', P['interactivo']))

    tpl = open(os.path.join(HERE, 'page.html'), encoding='utf-8').read()
    btns = []
    for ti, (topic, abr, name, sub, mod) in enumerate(TOPICS):
        btns.append('  <button class="topic" data-topic="%s" aria-pressed="%s"><span class="t-name">%s</span><span class="t-sub">%s · %d ejercicios</span></button>' % (
            topic, 'true' if ti == 0 else 'false', name, sub, counts[topic]))
    html = tpl.replace('{{TOPICS}}', '\n'.join(btns)).replace('{{PANELS}}', ''.join(parts))
    # ids únicos
    allids = re.findall(r'\sid="([^"]+)"', html)
    dup = {i for i in allids if allids.count(i) > 1}
    assert not dup, 'ids repetidos: %s' % sorted(dup)
    bad = [i for i in allids if not re.fullmatch(r'[a-z0-9-]+', i)]
    assert not bad, 'ids inválidos: %s' % bad
    # data-teo y data-goto apuntan a algo
    idset = set(allids)
    for t in sorted(set(re.findall(r'data-goto="([^"]+)"', html)) - idset):
        html = re.sub(r'<button class="sim-btn" type="button" data-goto="%s">[^<]*</button>' % re.escape(t), '', html)
        print('quitado botón a', t)
    for attr in ('data-teo', 'data-goto', 'data-go'):
        for v in re.findall(attr + r'="([^"]+)"', html):
            for t in v.split():
                assert t in idset, 'enlace roto: %s="%s"' % (attr, t)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(html)
    print('escrito', OUT, len(html), 'bytes;', counts)


if __name__ == '__main__':
    build()
