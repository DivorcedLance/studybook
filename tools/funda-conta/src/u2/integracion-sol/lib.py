"""Piezas para escribir los solucionarios de integración (Unidad 2): cifras, estados financieros y artículos.
Todas las sumas de los estados se calculan aquí; gen.py compara con las cifras del solucionario oficial."""

NB = '&nbsp;'

def r(v):
    """redondeo a la unidad (medio hacia arriba, como en el examen)"""
    return int(v + 0.5) if v >= 0 else -int(-v + 0.5)

def fm(v, dec=0):
    if v is None or v == '': return ''
    if dec:
        v = round(v + (1e-9 if v >= 0 else -1e-9), dec)
        s = '{:,.{d}f}'.format(abs(v), d=dec).replace(',', NB)
        return '(' + s + ')' if v < -1e-9 else s
    v = r(v)
    s = '{:,}'.format(abs(v)).replace(',', NB)
    return '(' + s + ')' if v < 0 else s

def so(v):
    return 'S/' + NB + fm(v)

def tx(v):
    """cifra para MathJax: 12\\,500"""
    v = r(v); s = '{:,}'.format(abs(v)).replace(',', '\\,')
    return ('-' if v < 0 else '') + s

DIF = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}
def dif(n):
    c, t, T = DIF[n]
    return '<span class="dif %s" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (c, t, t, T)

LEGEND = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
          '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
          '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
          '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">En «Leer el enunciado», cada color une una frase con el elemento que afecta. '
          'En los estados, cada cifra sale de un cálculo del paso anterior.</span></div>')

DIFLEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it">%s un solo estado o una idea</span>'
          '<span class="it">%s varios cálculos o ajustes</span><span class="it">%s caso completo con varios estados conectados</span></p>') % (dif(1), dif(2), dif(3))

def wrap(table, cols):
    hint = '\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>' if cols > 3 else ''
    return '<div class="ctab-wrap">' + table + '</div>' + hint

def eeff(empresa, sub, rows, check=None, ncol=2, head=None, dec=0):
    """rows: ('g', texto) | ('r', texto, valor, clase, sangría) | ('s', texto, valor) | ('t', texto, valor, k) | ('k', texto, valor, k, clase)
    ncol=3: valor puede ser (parcial, total)."""
    out = []
    ck = ' data-check="%s"' % check if check else ''
    sticky = ' sticky' if ncol > 3 else ''
    out.append('<table class="ctab eeff%s"%s>' % (sticky, ck))
    out.append('<caption>%s<small>%s</small></caption>' % (empresa, sub))
    if head:
        out.append('<thead><tr>' + ''.join('<th%s>%s</th>' % (' class="n"' if i else '', h) for i, h in enumerate(head)) + '</tr></thead>')
    out.append('<tbody>')
    def cells(v):
        if ncol == 2: return '<td class="n">%s</td>' % fm(v, dec)
        a, b = v if isinstance(v, tuple) else (v, None)
        return '<td class="n">%s</td><td class="n">%s</td>' % (fm(a, dec) if a is not None else '', fm(b, dec) if b is not None else '')
    for row in rows:
        k = row[0]
        if k == 'g':
            out.append('<tr class="grp"><td colspan="%d">%s</td></tr>' % (ncol, row[1]))
        elif k == 'r':
            _, t, v = row[:3]; cls = row[3] if len(row) > 3 else ''; ind = row[4] if len(row) > 4 else 'i1'
            c = ' '.join(x for x in (ind, cls) if x)
            out.append('<tr><td class="%s">%s</td>%s</tr>' % (c, t, cells(v)))
        elif k == 's':
            out.append('<tr class="sub"><td>%s</td>%s</tr>' % (row[1], cells(row[2])))
        elif k == 't':
            dk = ' data-k="%s"' % row[3] if len(row) > 3 and row[3] else ''
            out.append('<tr class="tot"%s><td>%s</td>%s</tr>' % (dk, row[1], cells(row[2])))
        elif k == 'k':  # fila de comprobación
            out.append('<tr class="hl" data-k="%s"><td>%s</td>%s</tr>' % (row[3], row[1], cells(row[2])))
    out.append('</tbody></table>')
    return wrap(''.join(out), ncol)

def ecpn(empresa, sub, saldo_ini, movs, pn_esf, fin_label, ini_label, dec=0):
    """saldo_ini=(cap,res,ra); movs=[(texto,cap,res,ra)]. Devuelve (html, saldo_final). Columna total calculada."""
    cap, res, ra = saldo_ini
    out = ['<table class="ctab eeff sticky" data-check="pnf=pnesf">',
           '<caption>%s<small>%s</small></caption>' % (empresa, sub),
           '<thead><tr><th>Concepto</th><th class="n">Capital social</th><th class="n">Reserva legal</th><th class="n">Resultados acumulados</th><th class="n">Total</th></tr></thead><tbody>']
    def row(t, a, b, c, cls=''):
        tot = (a or 0) + (b or 0) + (c or 0)
        f = lambda x: fm(x, dec) if x else '—'
        return '<tr%s><td>%s</td><td class="n c-pn">%s</td><td class="n c-pn">%s</td><td class="n c-pn">%s</td><td class="n">%s</td></tr>' % (cls, t, f(a), f(b), f(c), fm(tot, dec) if abs(tot) > 1e-9 or cls else '—')
    out.append(row(ini_label, cap, res, ra, ' class="sub"'))
    for t, a, b, c in movs:
        out.append(row(t, a, b, c)); cap += a or 0; res += b or 0; ra += c or 0
    tot = cap + res + ra
    out.append(row(fin_label, cap, res, ra, ' class="tot" data-k="pnf"'))
    out.append('<tr class="hl" data-k="pnesf"><td>Patrimonio según el estado de situación financiera</td><td class="n"></td><td class="n"></td><td class="n"></td><td class="n">%s</td></tr>' % fm(pn_esf, dec))
    out.append('</tbody></table>')
    assert abs(tot - pn_esf) < (0.005 if dec else 0.5), (tot, pn_esf)
    return wrap(''.join(out), 5), (cap, res, ra, tot)

def asiento(lines):
    """lines: [(n, [(cuenta, el, debe)], [(cuenta, el, haber)], glosa)]"""
    EL = {'Act': 'act', 'Act-': 'act', 'Pas': 'pas', 'Pn': 'pn', 'Ing': 'ing', 'Ing-': 'ing', 'Gas': 'gas', 'CCV': 'ccv'}
    out = ['<table class="ctab asiento sticky"><thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead><tbody>']
    for n, ds, hs, gl in lines:
        assert abs(sum(x[2] for x in ds) - sum(x[2] for x in hs)) < 0.5
        first = True
        for c, e, v in ds:
            out.append('<tr><td class="num-a">%s</td><td>%s</td><td><span class="el %s">%s</span></td><td class="d">%s</td><td class="h"></td></tr>' % (n if first else '', c, EL[e], e, fm(v), )); first = False
        for c, e, v in hs:
            out.append('<tr><td></td><td class="hc">%s</td><td><span class="el %s">%s</span></td><td class="d"></td><td class="h">%s</td></tr>' % (c, EL[e], e, fm(v)))
        out.append('<tr class="glosa"><td></td><td colspan="4">%s</td></tr>' % gl)
    out.append('</tbody></table>')
    return wrap(''.join(out), 5)

def simple(head, rows, cls='ctab eeff'):
    """tabla simple: head=[...], rows=[[...]]; números ya formateados"""
    ncol = len(head)
    out = ['<table class="%s%s"><thead><tr>' % (cls, ' sticky' if ncol > 3 else '')]
    out += ['<th%s>%s</th>' % (' class="n"' if i else '', h) for i, h in enumerate(head)]
    out.append('</tr></thead><tbody>')
    for rw in rows:
        trc = ''
        if rw and rw[0] == 'TOT': trc = ' class="tot"'; rw = rw[1:]
        out.append('<tr%s>' % trc + ''.join('<td%s>%s</td>' % (' class="n"' if i else '', c) for i, c in enumerate(rw)) + '</tr>')
    out.append('</tbody></table>')
    return wrap(''.join(out), ncol)

def article(aid, num, title, d, src, teo, enun, sol, resp, err=None, bad=False, goto=None):
    chips = '<span class="chip src">%s</span>' % src
    if bad: chips += '<span class="chip bad">Error en el solucionario</span>'
    btns = '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
    if goto: btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % goto
    h = ['  <article class="ej sl" id="%s">' % aid,
         '    <div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s<span class="head-btns">%s</span></div>' % (num, title, dif(d), chips, btns),
         '    <div class="enun">%s</div>' % enun,
         '    <div class="sol">\n%s\n    </div>' % sol,
         '    <div class="resp"><b>Respuesta</b>%s</div>' % resp.replace('<b>', '<strong>').replace('</b>', '</strong>')]
    if err: h.append('    <div class="err">%s</div>' % err)
    h.append('  </article>')
    return '\n'.join(h)

def paso(n, t):
    return '      <p class="paso">Paso %s · %s</p>' % (n, t)

def m(tex):
    """una ecuación por línea: lo separado por \\qquad va en líneas distintas (se lee mejor en el celular)"""
    parts = [t.strip() for t in tex.split(r'\qquad') if t.strip()]
    return '\n'.join('      <div class="math">\\[%s\\]</div>' % t for t in parts)

import re as _re
def mcfmt(html):
    """en cada <li> de opción múltiple, separa «a) … b) …» en una lista a, b, c…"""
    def one(mt):
        body = mt.group(1)
        if not _re.search(r'(^| )a\) ', body): return mt.group(0)
        bits = _re.split(r'(?:^| )([a-e])\) ', body)
        stem, opts = bits[0].strip(), bits[2::2]
        return '<li>' + (stem + ' ' if stem else '') + '<ol type="a">' + ''.join('<li>%s</li>' % o.strip().rstrip(';').rstrip() for o in opts) + '</ol></li>'
    return _re.sub(r'<li>((?:(?!<li>|</li>).)*)</li>', one, html)

def p(html):
    return '      <p>%s</p>' % html

def ul(items):
    return '      <ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'

def lect(html):
    return '      <div class="lect">%s</div>' % html

def u(cls, t):
    return '<span class="u u-%s">%s</span>' % (cls, t)
