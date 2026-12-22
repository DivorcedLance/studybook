"""Piezas para generar docs/funda-conta/unidad-3.html (Registro de transacciones).

Los asientos se escriben una sola vez como datos; el mayor (cuentas T) y el balance de comprobación
se calculan a partir de ellos, y cada asiento se comprueba (debe = haber) al generarlo.
"""
NB = '&nbsp;'

# Elemento de cada cuenta (criterio de los solucionarios 2026-1). Una sola tabla para toda la unidad.
ELEM = {}
def _e(el, *names):
    for n in names: ELEM[n] = el
_e('act', 'Efectivo', 'Caja', 'Inversiones', 'Valores negociables', 'Inversiones en valores CP',
   'Cuentas por cobrar comerciales', 'Cuentas por cobrar diversas', 'Cuentas por cobrar al personal',
   'Letras por cobrar', 'Entregas a rendir cuenta', 'Anticipo a proveedores', 'Mercadería', 'Mercadería en tránsito',
   'Gastos pagados por adelantado', 'Seguro pagado por adelantado CP', 'Alquiler pagado por adelantado CP',
   'Publicidad pagada por adelantado', 'Publicidad pagada por adelantado CP', 'Publicidad pagada por adelantado LP',
   'Seguro pagado por adelantado', 'Terrenos', 'Inmuebles', 'Maquinaria y equipo', 'Muebles y enseres', 'Vehículos',
   'Equipos de cómputo', 'Activo fijo')
_e('act-', 'Depreciación acumulada', 'Depreciación acumulada maquinaria y equipo', 'Depreciación acumulada muebles y enseres',
   'Estimación de cobranza dudosa')
_e('pas', 'Cuentas por pagar comerciales', 'Otras cuentas por pagar', 'Tributos por pagar', 'Sueldos por pagar',
   'Dividendos por pagar', 'Préstamo por pagar', 'Préstamo por pagar CP', 'Préstamo por pagar LP', 'Intereses por pagar',
   'Anticipo de clientes', 'Alquiler cobrado por adelantado', 'Alquiler cobrado por adelantado CP', 'Alquiler cobrado por adelantado LP')
_e('pn', 'Capital social', 'Reserva legal', 'Resultados acumulados')
_e('ing', 'Ventas', 'Ingreso por donaciones', 'Ganancia por venta de activo fijo', 'Ingreso por recupero de siniestro',
   'Ingreso por alquileres', 'Ingreso por servicios', 'Ganancia por venta de terreno')
_e('ing-', 'Devoluciones y rebajas sobre ventas', 'Rebajas sobre ventas')
_e('gas', 'Gasto por sueldos', 'Viáticos', 'Descuento por pronto pago concedido', 'Fletes sobre ventas', 'Gasto por intereses',
   'Gasto por donaciones', 'Gasto por luz', 'Gasto por servicios', 'Gasto por honorarios', 'Gasto por comisiones de ventas',
   'Pérdida de mercadería', 'Gasto por fumigación')
_e('ccv', 'Compras', 'Fletes sobre compras', 'Fletes y seguros sobre compras', 'Seguros sobre compras',
   'Devoluciones y rebajas sobre compras', 'Descuento por pronto pago obtenido', 'Otros desembolsos sobre compras')

EL_HTML = {'act': ('act', 'Act'), 'act-': ('act', 'Act-'), 'pas': ('pas', 'Pas'), 'pn': ('pn', 'Pn'), 'ing': ('ing', 'Ing'),
           'ing-': ('ing', 'Ing-'), 'gas': ('gas', 'Gas'), 'ccv': ('ccv', 'CCV')}
C_CLASS = {'act': 'c-act', 'act-': 'c-act', 'pas': 'c-pas', 'pn': 'c-pn', 'ing': 'c-ing', 'ing-': 'c-ing', 'gas': 'c-gas', 'ccv': 'c-ccv'}


def f(x, paren=True):
    """12 500 · 1 234.50 · (3 000)."""
    if x is None or x == '': return ''
    neg = x < 0; x = abs(x)
    s = ('{:,.0f}' if abs(x - round(x)) < 0.005 else '{:,.2f}').format(x).replace(',', NB)
    return ('(' + s + ')' if paren else '−' + s) if neg else s


def el(e):
    c, t = EL_HTML[e]
    return '<span class="el %s">%s</span>' % (c, t)


def elem_of(name, override=None):
    if override: return override
    if name not in ELEM: raise KeyError('Cuenta sin elemento: ' + name)
    return ELEM[name]


class A:
    """Un asiento: A('1', 'Por …', debe=[('Efectivo', 100)], haber=[('Ventas', 100)]).
    Cada línea: (cuenta, monto) o (cuenta, monto, elemento) o (cuenta, monto, elemento, nombre_mostrado)."""
    def __init__(self, n, glosa, debe, haber):
        self.n, self.glosa = n, glosa
        self.debe = [self._ln(x) for x in debe]
        self.haber = [self._ln(x) for x in haber]
        d = round(sum(x[1] for x in self.debe), 2); h = round(sum(x[1] for x in self.haber), 2)
        assert abs(d - h) < 0.005, 'Asiento %s no cuadra: %s ≠ %s' % (n, d, h)
        self.total = d

    @staticmethod
    def _ln(x):
        name, amt = x[0], x[1]
        e = x[2] if len(x) > 2 and x[2] else elem_of(name)
        shown = x[3] if len(x) > 3 else name
        return (name, amt, e, shown)


def diario(asientos, hint=True):
    rows = []
    for a in asientos:
        first = True
        for (name, amt, e, shown) in a.debe:
            rows.append('<tr><td class="num-a">%s</td><td>%s</td><td>%s</td><td class="d">%s</td><td class="h"></td></tr>'
                        % (a.n if first else '', shown, el(e), f(amt)))
            first = False
        for (name, amt, e, shown) in a.haber:
            rows.append('<tr><td></td><td class="hc">%s</td><td>%s</td><td class="d"></td><td class="h">%s</td></tr>' % (shown, el(e), f(amt)))
        rows.append('<tr class="glosa"><td></td><td colspan="4">%s</td></tr>' % a.glosa)
    s = ('<div class="ctab-wrap"><table class="ctab asiento sticky">\n<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th>'
         '<th class="n">Debe</th><th class="n">Haber</th></tr></thead>\n<tbody>\n' + '\n'.join(rows) + '\n</tbody></table></div>')
    if hint: s += '\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>'
    return s


def mayor_data(asientos):
    """{cuenta: {'el':..., 'd':[(n,monto)], 'h':[(n,monto)]}} en orden de aparición."""
    M = {}
    for a in asientos:
        for (name, amt, e, shown) in a.debe:
            M.setdefault(name, {'el': e, 'd': [], 'h': []})['d'].append((a.n, amt))
        for (name, amt, e, shown) in a.haber:
            M.setdefault(name, {'el': e, 'd': [], 'h': []})['h'].append((a.n, amt))
    return M


def cuenta_t(name, e, d, h, show_sum=True):
    sd = sum(x[1] for x in d); sh = sum(x[1] for x in h)
    dd = ''.join('<span><small>(%s)</small>%s</span>' % (n, f(v)) for n, v in d)
    hh = ''.join('<span><small>(%s)</small>%s</span>' % (n, f(v)) for n, v in h)
    sums = ''
    if show_sum and (len(d) > 1 or len(h) > 1):
        sums = '<div class="t-saldo t-sum"><span>%s</span><span>%s</span></div>' % (f(sd) if d else '', f(sh) if h else '')
    sal = sd - sh
    saldo = '<div class="t-saldo"><span>%s</span><span>%s</span></div>' % (f(sal) if sal > 0.005 else ('0' if abs(sal) < 0.005 else ''), f(-sal) if sal < -0.005 else '')
    return ('<div class="cta-t"><div class="t-nom %s">%s</div><div class="t-dh"><span>Debe</span><span>Haber</span></div>'
            '<div class="t-cuerpo"><div class="t-d">%s</div><div class="t-h">%s</div></div>%s%s</div>'
            % (C_CLASS[e], name, dd, hh, sums, saldo))


def mayor(asientos, only=None):
    M = mayor_data(asientos)
    keys = only or list(M)
    return '<div class="ctas-t">\n' + '\n'.join(cuenta_t(k, M[k]['el'], M[k]['d'], M[k]['h']) for k in keys) + '\n</div>'


def bc_data(asientos, order=None):
    M = mayor_data(asientos)
    keys = order or list(M)
    rows = []
    for k in keys:
        d = sum(x[1] for x in M[k]['d']); h = sum(x[1] for x in M[k]['h'])
        s = round(d - h, 2)
        rows.append((k, M[k]['el'], d, h, s if s > 0 else 0, -s if s < 0 else 0))
    T = [round(sum(r[i] for r in rows), 2) for i in (2, 3, 4, 5)]
    assert abs(T[0] - T[1]) < 0.005 and abs(T[2] - T[3]) < 0.005, ('BC no cuadra', T)
    return rows, T


def bc(asientos, empresa, fecha, order=None, expect=None, elcol=True, ck='', show_zero=True):
    rows, T = bc_data(asientos, order)
    if expect:
        assert abs(T[0] - expect[0]) < 0.005 and abs(T[2] - expect[1]) < 0.005, ('BC distinto del oficial', T, expect)
    z = lambda v: f(v) if v else '—'
    body = []
    for (k, e, d, h, sd, sa) in rows:
        body.append('<tr><td class="%s">%s</td>%s<td class="n">%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>'
                    % (C_CLASS[e], k, ('<td>%s</td>' % el(e)) if elcol else '', z(d), z(h), z(sd), z(sa)))
    ncol = 2 if elcol else 1
    body.append('<tr class="tot"><td colspan="%d">Totales</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>'
                % (ncol, f(T[0]), f(T[1]), f(T[2]), f(T[3])))
    head = ('<thead><tr><th rowspan="2">Cuenta</th>%s<th colspan="2" class="n">Balance de sumas</th><th colspan="2" class="n">Balance de saldos</th></tr>'
            '<tr><th class="n">Debe</th><th class="n">Haber</th><th class="n">Deudor</th><th class="n">Acreedor</th></tr></thead>'
            % ('<th rowspan="2">Elemento</th>' if elcol else ''))
    s = ('<div class="ctab-wrap"><table class="ctab bcomp sticky">\n<caption>%s<small>Balance de comprobación al %s · en soles</small></caption>\n%s\n<tbody>\n%s\n</tbody></table></div>\n'
         '<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>\n' % (empresa, fecha, head, '\n'.join(body)))
    s += cuadre(T, ck)
    return s


def cuadre(T, ck=''):
    p = ck + '-' if ck else ''
    return ('<div class="ctab-wrap"><table class="ctab cuadre" data-check="{p}sd={p}sh,{p}dd={p}da">\n<caption>Comprobación<small>las dos igualdades del balance</small></caption>\n<tbody>\n'
            '<tr data-k="{p}sd"><td>Total de sumas del debe</td><td class="n">{a}</td></tr>\n'
            '<tr data-k="{p}sh"><td>Total de sumas del haber</td><td class="n">{b}</td></tr>\n'
            '<tr data-k="{p}dd"><td>Total de saldos deudores</td><td class="n">{c}</td></tr>\n'
            '<tr data-k="{p}da"><td>Total de saldos acreedores</td><td class="n">{d}</td></tr>\n'
            '</tbody></table></div>').format(p=p, a=f(T[0]), b=f(T[1]), c=f(T[2]), d=f(T[3]))


def saldos_tabla(rows, caption, sub):
    """ESF inicial o lista de saldos: rows = [(cuenta, monto)] con monto negativo para cuentas que restan."""
    body = '\n'.join('<tr><td class="%s">%s</td><td class="n">%s</td></tr>' % (C_CLASS[elem_of(k)], k, f(v)) for k, v in rows)
    return ('<div class="ctab-wrap"><table class="ctab">\n<caption>%s<small>%s</small></caption>\n<tbody>\n%s\n</tbody></table></div>'
            % (caption, sub, body))


DIF = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}
def dif(n):
    c, t, T = DIF[n]
    return '<span class="dif %s" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (c, t, t, T)

CHIPS = {'ok': '<span class="chip ok">Solucionario correcto</span>', 'bad': '<span class="chip bad">Error en el solucionario</span>',
         'warnc': '<span class="chip warnc">Sin solucionario</span>'}

LINKS = []   # (id_origen, destino) para comprobar que existen


def art(id, num, title, d, enun, sol, resp, chip=None, teo='', goto=None, cls='ej', err='', warn='', src=None):
    btns = ''
    if teo:
        btns += '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
        for t in teo.split(): LINKS.append((id, t))
    if goto:
        for g, label in (goto if isinstance(goto, list) else [goto]):
            btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % (g, label)
            LINKS.append((id, g))
    ch = CHIPS.get(chip, '') if chip else ''
    if src: ch = '<span class="chip src">%s</span>' % src
    s = ('  <article class="%s" id="%s">\n    <div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s<span class="head-btns">%s</span></div>\n'
         '    <div class="enun">%s</div>\n' % (cls, id, num, title, dif(d), ch, btns, enun))
    if warn: s += '    <div class="warn">%s</div>\n' % warn
    s += '    <div class="sol">\n%s\n    </div>\n' % sol
    if resp: s += '    <div class="resp"><b>Respuesta</b>%s</div>\n' % resp
    if err: s += '    <div class="err">%s</div>\n' % err
    s += '  </article>\n'
    return s


def paso(n, t):
    return '      <p class="paso">Paso %s · %s</p>' % (n, t)


def errores_tabla(rows):
    body = '\n'.join('        <tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return ('  <div class="box">\n    <h3>Errores encontrados en los solucionarios</h3>\n    <div class="tbl"><table>\n'
            '      <thead><tr><th>Ejercicio</th><th>El solucionario dice</th><th>Lo correcto</th></tr></thead>\n      <tbody>\n%s\n      </tbody>\n'
            '    </table></div>\n  </div>\n' % body)


def jump(items, label='Ir al ejercicio'):
    """items = [(id, texto, clase)]"""
    b = ''.join('<button%s data-go="%s">%s</button>' % ((' class="%s"' % c) if c else '', i, t) for i, t, c in items)
    for i, t, c in items: LINKS.append(('jump', i))
    return '  <div class="jump" aria-label="%s">%s</div>\n' % (label, b)


LEGEND = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
          '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
          '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
          '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">%s</span></div>')

DIF_LEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it">%s un asiento o una idea, directo</span>'
           '<span class="it">%s varias operaciones o hay que pensar la cuenta</span><span class="it">%s caso completo: diario, mayor y balance</span></p>'
           % (dif(1), dif(2), dif(3)))


def box_teo(id, cls, title, body, steps, plan, ex_id):
    LINKS.append((id, ex_id))
    return ('  <div class="box" id="%s">\n    <h2 class="%s">%s</h2>\n%s\n    <div class="steps-box"><ol>%s</ol></div>\n'
            '    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>%s</ul></div>\n'
            '    <button class="sim-btn box-link" type="button" data-goto="%s">Ver ejemplos de esta parte →</button>\n  </div>\n'
            % (id, cls, title, body, ''.join('<li>%s</li>' % x for x in steps), ''.join('<li>%s</li>' % x for x in plan), ex_id))


def iw(name, cls, title, lead):
    return ('  <section class="iw" data-iw="%s" id="iw-%s">\n    <h2%s>%s</h2>\n    <p class="iw-lead">%s</p>\n    <div class="iw-body"></div>\n  </section>\n'
            % (name, name, (' class="%s"' % cls) if cls else '', title, lead))


def u(cls, t):
    return '<span class="u u-%s">%s</span>' % (cls, t)
