"""Piezas HTML para la Unidad 5 de Fundamentos de Contabilidad (las usa build.py y cada módulo de tema).

Regla: ninguna cifra se escribe a mano en el HTML. Se calcula en Python, se comprueba con assert y se formatea con f().
"""
import html as _html

NB = '&nbsp;'


def f(v, dec=None, par=False, sol=False):
    """Cifra con espacio duro de miles. dec=None: sin decimales si es entera, si no 2.
    par=True: negativos entre paréntesis (estados). sol=True: antepone «S/ »."""
    if dec is None:
        dec = 0 if abs(v - round(v)) < 1e-9 else 2
    r = round(v, dec)
    if abs(r) < 10 ** (-dec) / 2:
        r = 0.0
    s = ('{:,.%df}' % dec).format(abs(r)).replace(',', NB)
    if r < 0:
        s = '(' + s + ')' if par else '−' + s
    return ('S/' + NB + s) if sol else s


def fx(v, dec=None):
    """Cifra para MathJax: 12\\,500."""
    return f(v, dec).replace(NB, '\\,').replace('−', '-')


def pct(v, dec=2):
    """v es una fracción (0.125 → «12.50 %»)."""
    return f(v * 100, dec) + NB + '%'


def legend(note='En «Leer el enunciado», cada color une una frase con el elemento que afecta.'):
    return ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
            '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
            '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
            '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">' + note + '</span></div>')


DIF_LEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it"><span class="dif d1" title="Dificultad: básico" aria-label="Dificultad: básico"><i></i><i></i><i></i>Básico</span> un solo procedimiento, directo</span>'
           '<span class="it"><span class="dif d2" title="Dificultad: intermedio" aria-label="Dificultad: intermedio"><i></i><i></i><i></i>Intermedio</span> varios pasos o hay que plantear</span>'
           '<span class="it"><span class="dif d3" title="Dificultad: avanzado" aria-label="Dificultad: avanzado"><i></i><i></i><i></i>Avanzado</span> caso completo o varias ideas juntas</span></p>')

_DIF = {1: 'básico', 2: 'intermedio', 3: 'avanzado'}


def dif(n):
    t = _DIF[n]
    return '<span class="dif d%d" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (n, t, t, t.capitalize())


CHIP = {'ok': '<span class="chip ok">Solucionario correcto</span>',
        'bad': '<span class="chip bad">Error en el solucionario</span>',
        'warnc': '<span class="chip warnc">Sin solucionario</span>'}


def article(kind, id, num, title, d, enun, sol, resp, chip=None, src=None, teo=None, goto=None, goto_label=None, err=None):
    """kind: '' (ejercicio), 'ex', 'ex ex-teo', 'sl'. chip: 'ok'|'bad'|'warnc'|None. src: texto del chip de origen.
    teo: ids de teoría separados por espacio. goto: id destino del botón; goto_label su texto."""
    cls = 'ej' + (' ' + kind if kind else '')
    head = '<span class="num">%s</span><h3>%s</h3>%s' % (num, title, dif(d))
    if chip:
        head += CHIP[chip]
    if src:
        head += '<span class="chip src">%s</span>' % src
    btns = ''
    if teo:
        btns += '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
    if goto:
        btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % (goto, goto_label or 'Ver ejemplos similares →')
    if btns:
        head += '<span class="head-btns">%s</span>' % btns
    out = ['  <article class="%s" id="%s">' % (cls, id),
           '    <div class="ej-head">%s</div>' % head,
           '    <div class="enun">%s</div>' % enun,
           '    <div class="sol">\n%s\n    </div>' % sol,
           '    <div class="resp"><b>Respuesta</b>%s</div>' % resp]
    if err:
        out.append('    <div class="err">%s</div>' % err)
    out.append('  </article>')
    return '\n'.join(out)


def paso(n, t):
    return '      <p class="paso">Paso %s · %s</p>' % (n, t)


def math(tex):
    return '      <div class="math">\\[%s\\]</div>' % tex


def p(t):
    return '      <p>%s</p>' % t


def lect(t):
    return '      <div class="lect">%s</div>' % t


def u(cls, t):
    """Subrayado de color en «Leer el enunciado»: cls = az, na, mo, ve, ma."""
    return '<span class="u u-%s">%s</span>' % (cls, t)


_EL = {'act': ('act', 'Act'), 'act-': ('act', 'Act-'), 'pas': ('pas', 'Pas'), 'pn': ('pn', 'Pn'), 'ing': ('ing', 'Ing'),
       'ing-': ('ing', 'Ing-'), 'gas': ('gas', 'Gas'), 'ccv': ('ccv', 'CCV')}


def el(k):
    c, t = _EL[k]
    return '<span class="el %s">%s</span>' % (c, t)


def asiento(entries):
    """entries: [(n, [(cuenta, el, monto), ...debe], [(cuenta, el, monto), ...haber], glosa)]. Comprueba que cuadre."""
    rows = []
    for n, deb, hab, glosa in entries:
        sd, sh = sum(x[2] for x in deb), sum(x[2] for x in hab)
        assert abs(sd - sh) < 0.005, ('asiento %s no cuadra' % n, sd, sh)
        first = True
        for c, e, m in deb:
            rows.append('<tr><td class="num-a">%s</td><td>%s</td><td>%s</td><td class="d">%s</td><td class="h"></td></tr>' % (n if first else '', c, el(e), f(m)))
            first = False
        for c, e, m in hab:
            rows.append('<tr><td>%s</td><td class="hc">%s</td><td>%s</td><td class="d"></td><td class="h">%s</td></tr>' % (n if first else '', c, el(e), f(m)))
            first = False
        rows.append('<tr class="glosa"><td></td><td colspan="4">%s</td></tr>' % glosa)
    return ('      <div class="ctab-wrap"><table class="ctab asiento sticky">\n'
            '<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody></table></div>\n      <p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>')


def eeff(caption, small, rows, check=None, cols=None):
    """Estado financiero o de costos. rows: tuplas (tipo, etiqueta, valor(es), clase_etiqueta, k).
    tipo: 'grp' (título de grupo), 'row', 'sub' (subtotal), 'tot' (total), 'hl' (fila resaltada).
    valor: número, None (vacío) o lista de números (varias columnas). Negativos entre paréntesis.
    cols: encabezados de columnas numéricas (p. ej. ['2025', '2024']); si hay, se añade thead."""
    out = []
    ncol = len(cols) if cols else 1
    if cols:
        out.append('<thead><tr><th></th>' + ''.join('<th class="n">%s</th>' % c for c in cols) + '</tr></thead>')
    out.append('<tbody>')
    for r in rows:
        r = list(r) + [None] * (5 - len(r))
        t, lab, v, lc, k = r
        if t == 'grp':
            out.append('<tr class="grp"><td colspan="%d">%s</td></tr>' % (ncol + 1, lab))
            continue
        vals = v if isinstance(v, (list, tuple)) else [v]
        tds = ''.join('<td class="n">%s</td>' % ('' if x is None else (x if isinstance(x, str) else f(x, par=True))) for x in vals)
        trc = {'row': '', 'sub': ' class="sub"', 'tot': ' class="tot"', 'hl': ' class="hl"'}[t]
        if k:
            trc = (trc[:-1] + '" data-k="%s"' % k) if trc else ' data-k="%s"' % k
        out.append('<tr%s><td%s>%s</td>%s</tr>' % (trc, ' class="%s"' % lc if lc else '', lab, tds))
    out.append('</tbody>')
    ck = ' data-check="%s"' % check if check else ''
    sticky = ' sticky' if ncol >= 3 else ''
    hint = '\n      <p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>' if ncol >= 3 else ''
    return ('      <div class="ctab-wrap"><table class="ctab eeff%s"%s>\n<caption>%s<small>%s</small></caption>\n' % (sticky, ck, caption, small)
            + '\n'.join(out) + '\n</table></div>' + hint)


def tabla(headers, rows, num_cols=(), caption=None):
    """Tabla genérica (class ctab). headers: lista; rows: listas de celdas (str o número). num_cols: índices alineados a la derecha."""
    th = ''.join('<th%s>%s</th>' % (' class="n"' if i in num_cols else '', h) for i, h in enumerate(headers))
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            s = c if isinstance(c, str) else f(c, par=True)
            cells.append('<td%s>%s</td>' % (' class="n"' if i in num_cols else '', s))
        body.append('<tr>' + ''.join(cells) + '</tr>')
    sticky = ' sticky' if len(headers) > 3 else ''
    cap = '<caption>%s</caption>' % caption if caption else ''
    hint = '\n      <p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>' if len(headers) > 3 else ''
    return ('      <div class="ctab-wrap"><table class="ctab%s">%s\n<thead><tr>%s</tr></thead>\n<tbody>\n%s\n</tbody></table></div>%s'
            % (sticky, cap, th, '\n'.join(body), hint))


def teo_box(id, color, title, body, steps=None, plan=None, goto=None):
    """Caja de teoría. color: az, na, mo, ve, ma. steps: lista de <li>. plan: lista de <li> de «Lo que hay que entender»."""
    out = ['  <div class="box" id="%s">' % id, '    <h2 class="t-%s">%s</h2>' % (color, title), body]
    if steps:
        out.append('    <div class="steps-box"><ol>' + ''.join('<li>%s</li>' % s for s in steps) + '</ol></div>')
    if plan:
        out.append('    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>' + ''.join('<li>%s</li>' % s for s in plan) + '</ul></div>')
    if goto:
        out.append('    <button class="sim-btn box-link" type="button" data-goto="%s">Ver ejemplos de esta parte →</button>' % goto)
    out.append('  </div>')
    return '\n'.join(out)


def errtable(rows, title='Errores encontrados en los solucionarios'):
    """rows: [(ejercicio, dice, correcto)]."""
    if not rows:
        return '  <div class="box"><h3>%s</h3><p>No se encontraron errores en los solucionarios de este tema.</p></div>' % title
    tr = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return ('  <div class="box">\n    <h3>%s</h3>\n    <div class="tbl"><table>\n      <thead><tr><th>Ejercicio</th><th>El solucionario dice</th><th>Lo correcto</th></tr></thead>\n      <tbody>%s</tbody>\n    </table></div>\n  </div>' % (title, tr))


def jump(items, label='Ir al ejercicio'):
    """items: [(id, texto, clase)] clase: '', 'bad', 'warnc', 'jump-g'."""
    b = ''.join('<button%s data-go="%s">%s</button>' % (' class="%s"' % c if c else '', i, t) for i, t, c in items)
    return '  <div class="jump" aria-label="%s">%s</div>' % (label, b)


def iw(name, color, title, lead):
    c = ' class="t-%s"' % color if color else ''
    return ('  <section class="iw" data-iw="%s" id="iw-%s">\n    <h2%s>%s</h2>\n    <p class="iw-lead">%s</p>\n    <div class="iw-body"></div>\n  </section>'
            % (name, name, c, title, lead))


def panel(topic, tab, content, hidden=True):
    return '<div class="panel" id="pn-%s-%s" role="tabpanel"%s>\n%s\n</div>\n' % (topic, tab, ' hidden' if hidden else '', content)


def esc(s):
    return _html.escape(s, quote=False)
