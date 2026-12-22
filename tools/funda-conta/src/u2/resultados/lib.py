"""Piezas para generar los paneles de «resultados» (Unidad 2): formato de cifras, tablas contables y artículos.
Todas las tablas se arman con cifras calculadas aquí, así los subtotales siempre cuadran."""

LEG = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
       '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
       '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
       '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">%s</span></div>')
NOTE = 'En «Leer el enunciado», cada color une una frase con el elemento que afecta.'
DIFLEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it"><span class="dif d1" title="Dificultad: básico" aria-label="Dificultad: básico"><i></i><i></i><i></i>Básico</span> un solo cálculo o una sola clasificación</span>'
          '<span class="it"><span class="dif d2" title="Dificultad: intermedio" aria-label="Dificultad: intermedio"><i></i><i></i><i></i>Intermedio</span> un estado completo con datos directos</span>'
          '<span class="it"><span class="dif d3" title="Dificultad: avanzado" aria-label="Dificultad: avanzado"><i></i><i></i><i></i>Avanzado</span> hay que calcular devengados, prorratear meses o cruzar varios datos</span></p>')
DIF = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}
CHIP = {'ok': '<span class="chip ok">Solucionario correcto</span>', 'bad': '<span class="chip bad">Error en el solucionario</span>',
        'warnc': '<span class="chip warnc">Sin solucionario</span>'}
HINT = '<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>'


def r2(x):
    """redondeo a dos decimales «hacia arriba en el 5», como en las calculadoras"""
    from decimal import Decimal, ROUND_HALF_UP
    return float(Decimal(repr(round(x + 0.0, 9))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def f(v, dec=None):
    """cifra contable: miles con espacio duro; negativos entre paréntesis; decimales solo si hacen falta"""
    v = r2(v)
    if dec is None:
        dec = 0 if abs(v - round(v)) < 0.005 else 2
    s = ('{:,.%df}' % dec).format(abs(v)).replace(',', '&nbsp;')
    return '(%s)' % s if v < -0.004 else s


def so(v, dec=None):
    """«S/ 12 500» para el texto (negativo con signo menos)"""
    return ('−' if r2(v) < -0.004 else '') + 'S/&nbsp;' + f(abs(v), dec)


def tx(v, dec=None):
    """cifra para MathJax: 12\\,500"""
    v = r2(v)
    if dec is None:
        dec = 0 if abs(v - round(v)) < 0.005 else 2
    s = ('{:,.%df}' % dec).format(abs(v)).replace(',', '\\,')
    return ('-' if v < -0.004 else '') + s


def dif(n):
    c, a, t = DIF[n]
    return '<span class="dif %s" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (c, a, a, t)


def art(id, num, title, d, body, cls='ej', chip='', teo='', goto=None, src=None):
    """body: enun, sol, resp, err (html). goto=(id, texto)."""
    btns = ''
    if teo:
        btns += '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
    if goto:
        btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % goto
    chips = (('<span class="chip src">%s</span>' % src) if src else '') + (CHIP.get(chip, chip) if chip else '')
    h = ['  <article class="%s" id="%s">' % (cls, id),
         '    <div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s<span class="head-btns">%s</span></div>' % (num, title, dif(d), chips, btns),
         '    <div class="enun">%s</div>' % body['enun'],
         '    <div class="sol">\n%s\n    </div>' % body['sol'],
         '    <div class="resp"><b>Respuesta</b>%s</div>' % body['resp']]
    if body.get('err'):
        h.append('    <div class="err">%s</div>' % body['err'])
    h.append('  </article>')
    return '\n'.join(h)


def paso(n, t):
    return '      <p class="paso">Paso %s · %s</p>' % (n, t)


def tabla(rows, caption=None, cls='eeff', check=None, sticky=False):
    """rows: lista de (tipo, etiqueta, valor[, clase de etiqueta[, data-k]]).
    tipo: 'grp' | 'i' (renglón sangrado) | 'r' (renglón) | 'sub' | 'tot' | 'hl' (resaltado)"""
    out = ['<div class="ctab-wrap"><table class="ctab %s%s"%s>' % (cls, ' sticky' if sticky else '', (' data-check="%s"' % check) if check else '')]
    if caption:
        out.append('<caption>%s<small>%s</small></caption>' % caption)
    out.append('<tbody>')
    for r in rows:
        k = r[0]
        if k == 'grp':
            out.append('<tr class="grp"><td colspan="2">%s</td></tr>' % r[1]); continue
        lab, val = r[1], r[2]
        lc = r[3] if len(r) > 3 and r[3] else ''
        dk = (' data-k="%s"' % r[4]) if len(r) > 4 and r[4] else ''
        trc = {'sub': ' class="sub"', 'tot': ' class="tot"', 'hl': ' class="hl"'}.get(k, '')
        tdc = ('i1 ' + lc).strip() if k == 'i' else lc
        v = '' if val is None else f(val)
        out.append('<tr%s%s><td%s>%s</td><td class="n">%s</td></tr>' % (trc, dk, (' class="%s"' % tdc) if tdc else '', lab, v))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def asiento(lines):
    """lines: lista de asientos; cada asiento = (num, [(cuenta, elemento, debe, haber)], glosa). elemento: act, pas, pn, ing, gas, ccv"""
    EL = {'act': 'Act', 'act-': 'Act-', 'pas': 'Pas', 'pn': 'Pn', 'ing': 'Ing', 'ing-': 'Ing-', 'gas': 'Gas', 'ccv': 'CCV'}
    out = ['<div class="ctab-wrap"><table class="ctab asiento sticky">',
           '<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead>', '<tbody>']
    for num, rows, glosa in lines:
        d = sum(r[2] or 0 for r in rows); h = sum(r[3] or 0 for r in rows)
        assert abs(d - h) < 0.005, (num, d, h)
        for i, (cta, el, de, ha) in enumerate(rows):
            elc = el.rstrip('-')
            out.append('<tr><td%s>%s</td><td%s>%s</td><td><span class="el %s">%s</span></td><td class="d">%s</td><td class="h">%s</td></tr>' % (
                ' class="num-a"' if i == 0 else '', num if i == 0 else '', ' class="hc"' if ha else '', cta, elc, EL[el],
                f(de) if de else '', f(ha) if ha else ''))
        out.append('<tr class="glosa"><td></td><td colspan="4">%s</td></tr>' % glosa)
    out.append('</tbody></table></div>')
    return '\n'.join(out) + '\n' + HINT


def grid(head, rows, sticky=True, cls=''):
    """tabla de cálculo con varias columnas: head = [th...], rows = [[celda...]] (las cifras ya formateadas; las que empiezan con '#' van a la derecha)"""
    th = ''.join('<th%s>%s</th>' % (' class="n"' if i else '', x) for i, x in enumerate(head))
    out = ['<div class="ctab-wrap"><table class="ctab %s%s">' % (cls, ' sticky' if sticky else ''), '<thead><tr>%s</tr></thead>' % th, '<tbody>']
    for r in rows:
        trc = ''
        if r and r[0] == '!tot':
            trc = ' class="tot"'; r = r[1:]
        tds = []
        for i, c in enumerate(r):
            tds.append('<td%s>%s</td>' % (' class="n"' if i else '', c))
        out.append('<tr%s>%s</tr>' % (trc, ''.join(tds)))
    out.append('</tbody></table></div>')
    return '\n'.join(out) + ('\n' + HINT if sticky else '')


class ER:
    """Estado de resultados con el formato del curso (2026): ventas netas, costo de ventas, utilidad bruta,
    partidas operativas, utilidad operativa, partidas financieras, utilidad antes de impuesto, IR, utilidad neta."""

    def __init__(self, emp, per, vb, dev=0, ppc=0, cv=0, oper=(), fin=(), tasa=0.295, ventas=None, ir=None):
        self.emp, self.per, self.tasa = emp, per, tasa
        self.ventas = ventas or [('Ventas brutas', vb)]
        self.vb = sum(v for _, v in self.ventas)
        self.dev, self.ppc, self.cv = dev, ppc, cv
        self.oper, self.fin = list(oper), list(fin)
        self.vn = r2(self.vb - dev - ppc)
        self.ub = r2(self.vn - cv)
        self.to = r2(sum(v for _, v in self.oper))
        self.uo = r2(self.ub + self.to)
        self.tf = r2(sum(v for _, v in self.fin))
        self.uai = r2(self.uo + self.tf)
        self.ir = ir if ir is not None else (r2(self.uai * tasa) if self.uai > 0 else 0)
        self.un = r2(self.uai - self.ir)

    def html(self, hl=('un',)):
        R = []
        for lab, v in self.ventas:
            R.append(('r', lab, v, 'c-ing'))
        if self.dev:
            R.append(('i', '(−) Devoluciones y rebajas sobre ventas', -self.dev, 'c-ing'))
        if self.ppc:
            R.append(('i', '(−) Descuento por pronto pago concedido', -self.ppc, 'c-ing'))
        if self.dev or self.ppc or len(self.ventas) > 1:
            R.append(('sub', 'Ventas netas', self.vn))
        R.append(('r', '(−) Costo de ventas', -self.cv, 'c-ccv'))
        R.append(('sub', 'Utilidad bruta', self.ub))
        R.append(('grp', 'Partidas operativas'))
        for lab, v in self.oper:
            R.append(('i', lab, v, 'c-ing' if v > 0 else 'c-gas'))
        R.append(('hl' if 'uo' in hl else 'sub', 'Utilidad operativa', self.uo))
        if self.fin:
            R.append(('grp', 'Partidas financieras'))
            for lab, v in self.fin:
                R.append(('i', lab, v, 'c-ing' if v > 0 else 'c-gas'))
        R.append(('sub', 'Utilidad antes de impuesto a la renta', self.uai))
        pct = ('%g' % (self.tasa * 100)).replace('.', '.')
        R.append(('r', 'Impuesto a la renta (%s&nbsp;%%)' % pct, -self.ir, 'c-gas'))
        R.append(('tot', 'Utilidad neta' if self.un >= 0 else 'Pérdida neta', self.un, '', 'un'))
        return tabla(R, (self.emp, 'Estado de resultados · %s · en soles' % self.per))


def cv_tabla(ii, compras, mas=(), menos=(), inv_f=0, caption=None, extra_menos=()):
    """Costo de ventas = II + compras netas − IF. compras: compras brutas; mas: [(etiqueta, valor)] fletes, seguros;
    menos: [(etiqueta, valor)] devoluciones, pronto pago obtenido."""
    cn = r2(compras + sum(v for _, v in mas) - sum(v for _, v in menos))
    mdv = r2(ii + cn)
    cv = r2(mdv - inv_f - sum(v for _, v in extra_menos))
    R = [('r', 'Inventario inicial de mercadería', ii, 'c-act'), ('r', '(+) Compras brutas', compras, 'c-ccv')]
    for lab, v in mas:
        R.append(('i', '(+) ' + lab, v, 'c-ccv'))
    for lab, v in menos:
        R.append(('i', '(−) ' + lab, -v, 'c-ccv'))
    R.append(('sub', 'Compras netas', cn))
    R.append(('sub', 'Mercadería disponible para la venta', mdv))
    for lab, v in extra_menos:
        R.append(('r', '(−) ' + lab, -v, 'c-gas'))
    R.append(('r', '(−) Inventario final de mercadería', -inv_f, 'c-act'))
    R.append(('tot', 'Costo de ventas', cv, 'c-ccv', 'cv'))
    return cv, cn, tabla(R, caption)
