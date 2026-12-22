"""Piezas para generar los paneles de «patrimonio» (Unidad 2). Todas las cifras se calculan aquí."""
NB = '\u00a0'
LEG = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
       '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
       '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
       '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">%s</span></div>')
NOTE = 'En «Leer el enunciado», cada color une una frase con el elemento que afecta. En el ECPN, cada columna es una cuenta del patrimonio.'
DIFLEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it"><span class="dif d1" title="Dificultad: básico" aria-label="Dificultad: básico"><i></i><i></i><i></i>Básico</span> un solo procedimiento, directo</span>'
          '<span class="it"><span class="dif d2" title="Dificultad: intermedio" aria-label="Dificultad: intermedio"><i></i><i></i><i></i>Intermedio</span> varios pasos o hay que plantear</span>'
          '<span class="it"><span class="dif d3" title="Dificultad: avanzado" aria-label="Dificultad: avanzado"><i></i><i></i><i></i>Avanzado</span> caso con varios estados o con trampas</span></p>')
DIF = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}

def r2(v): return round(v + 0.0, 2)

def f(v, paren=True):
    """cifra: miles con espacio duro, 2 decimales solo si hacen falta, negativo entre paréntesis"""
    v = r2(v)
    neg = v < 0
    a = abs(v)
    if abs(a - round(a)) < 0.005: s = '{:,.0f}'.format(a)
    else: s = '{:,.2f}'.format(a)
    s = s.replace(',', NB)
    if neg: return '(' + s + ')' if paren else '−' + s
    return s

def tx(v):
    """cifra para MathJax: 12\\,500 o 1\\,234.50"""
    v = r2(v); a = abs(v)
    s = '{:,.0f}'.format(a) if abs(a - round(a)) < 0.005 else '{:,.2f}'.format(a)
    return ('-' if v < 0 else '') + s.replace(',', '\\,')

def dif(n):
    c, t, T = DIF[n]
    return '<span class="dif %s" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (c, t, t, T)

def head(num, title, d, chip='', teo='', goto=None, gotxt='Ver ejemplos similares →'):
    btns = ''
    if teo: btns += '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
    if goto: btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % (goto, gotxt)
    return '<div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s<span class="head-btns">%s</span></div>' % (num, title, dif(d), chip, btns)

def article(cls, id_, hd, enun, sol, resp, err=''):
    return ('  <article class="%s" id="%s">\n    %s\n    <div class="enun">%s</div>\n    <div class="sol">\n%s\n    </div>\n    <div class="resp"><b>Respuesta</b>%s</div>%s\n  </article>\n'
            % (cls, id_, hd, enun, sol, resp, ('\n    <div class="err">%s</div>' % err) if err else ''))

def paso(n, t): return '      <p class="paso">Paso %s · %s</p>' % (n, t)

def wrap(table, hint=False):
    return '<div class="ctab-wrap">%s</div>%s' % (table, '\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>' if hint else '')

def ecpn(empresa, periodo, cols, ini, movs, extra=None, ini_label='Saldo inicial', fin_label='Saldo final'):
    """cols: nombres de columnas (sin Total); ini: lista; movs: [(etiqueta, {indice: valor})]; extra: (etiqueta, valor) fila de comprobación.
    Devuelve (html, finales, total_final). La fila final lleva data-k="fin"; la fila de comprobación data-k="chk"."""
    n = len(cols)
    fin = list(ini)
    rows = []
    def row(lbl, vals, cls='', k=''):
        tot = sum(v for v in vals if v is not None)
        tds = ''.join('<td class="n">%s</td>' % ('' if v is None or abs(v) < 0.005 and cls == 'mov' else ('—' if abs(v) < 0.005 else f(v))) for v in vals)
        a = (' class="%s"' % cls if cls and cls != 'mov' else '') + (' data-k="%s"' % k if k else '')
        return '<tr%s><td>%s</td>%s<td class="n">%s</td></tr>' % (a, lbl, tds, f(tot))
    rows.append(row(ini_label, ini, 'sub'))
    for lbl, d in movs:
        vals = [d.get(i) for i in range(n)]
        for i, v in d.items(): fin[i] = r2(fin[i] + v)
        rows.append(row(lbl, vals, 'mov'))
    fin = [r2(x) for x in fin]
    rows.append(row(fin_label, fin, 'tot', 'fin'))
    chk = ''
    if extra:
        rows.append('<tr class="hl" data-k="chk"><td>%s</td>%s<td class="n">%s</td></tr>' % (extra[0], '<td></td>' * n, f(extra[1])))
        chk = ' data-check="fin=chk"'
    th = ''.join('<th class="n">%s</th>' % c for c in cols)
    t = ('<table class="ctab eeff sticky"%s>\n<caption>%s<small>Estado de cambios en el patrimonio neto · %s · en soles</small></caption>\n'
         '<thead><tr><th>Concepto</th>%s<th class="n">Total</th></tr></thead>\n<tbody>\n%s\n</tbody></table>') % (chk, empresa, periodo, th, '\n'.join(rows))
    return wrap(t, True), fin, r2(sum(fin))

def estado(empresa, sub, lines, check=None):
    """lines: (tipo, etiqueta, valor, clase-color) tipo: grp|row|sub|tot|i1 ; check: 'a=b' con data-k en lines[4]"""
    rows = []
    for ln in lines:
        tipo, lbl, val = ln[0], ln[1], ln[2]
        c = ln[3] if len(ln) > 3 else ''
        k = ln[4] if len(ln) > 4 else ''
        ka = ' data-k="%s"' % k if k else ''
        if tipo == 'grp': rows.append('<tr class="grp"%s><td colspan="2">%s</td></tr>' % (ka, lbl)); continue
        cls = {'row': '', 'sub': ' class="sub"', 'tot': ' class="tot"', 'hl': ' class="hl"'}.get(tipo, '')
        tdc = (' class="i1 %s"' % c).replace(' "', '"') if tipo == 'row' else (' class="%s"' % c if c else '')
        rows.append('<tr%s%s><td%s>%s</td><td class="n">%s</td></tr>' % (cls, ka, tdc, lbl, '' if val is None else f(val)))
    ck = ' data-check="%s"' % check if check else ''
    return wrap('<table class="ctab eeff"%s>\n<caption>%s<small>%s</small></caption>\n<tbody>\n%s\n</tbody></table>' % (ck, empresa, sub, '\n'.join(rows)))

EL = {'Act': 'act', 'Act-': 'act', 'Pas': 'pas', 'Pn': 'pn', 'Ing': 'ing', 'Ing-': 'ing', 'Gas': 'gas', 'CCV': 'ccv'}
def asiento(entries):
    """entries: [(num, [(cuenta, elemento, debe, haber)], glosa)]"""
    rows = []
    for num, lines, glosa in entries:
        first = True
        for cta, el, d, h in lines:
            nm = '<td class="num-a">%s</td>' % num if first else '<td></td>'
            first = False
            c = '<td class="hc">%s</td>' % cta if h else '<td>%s</td>' % cta
            rows.append('<tr>%s%s<td><span class="el %s">%s</span></td><td class="d">%s</td><td class="h">%s</td></tr>' % (nm, c, EL[el], el, f(d) if d else '', f(h) if h else ''))
        rows.append('<tr class="glosa"><td></td><td colspan="4">%s</td></tr>' % glosa)
    t = ('<table class="ctab asiento sticky">\n<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead>\n<tbody>\n%s\n</tbody></table>' % '\n'.join(rows))
    for num, lines, g in entries:
        assert abs(sum(l[2] for l in lines) - sum(l[3] for l in lines)) < 0.005, num
    return wrap(t, True)

def simple(headers, rows, sticky=False, cls='ctab'):
    """tabla simple de cálculo: rows = listas de celdas (str); celdas numéricas como ('n', valor)"""
    th = ''.join('<th%s>%s</th>' % (' class="n"' if i else '', h) for i, h in enumerate(headers))
    out = []
    for r in rows:
        tr_cls = ''
        if r and r[0] == '@tot': tr_cls = ' class="tot"'; r = r[1:]
        if r and r[0] == '@hl': tr_cls = ' class="hl"'; r = r[1:]
        tds = ''.join('<td class="n">%s</td>' % (f(c[1]) if isinstance(c[1], (int, float)) else c[1]) if isinstance(c, tuple) else '<td>%s</td>' % c for c in r)
        out.append('<tr%s>%s</tr>' % (tr_cls, tds))
    t = '<table class="%s%s">\n<thead><tr>%s</tr></thead>\n<tbody>\n%s\n</tbody></table>' % (cls, ' sticky' if sticky else '', th, '\n'.join(out))
    return wrap(t, sticky)

def reserva(un, cap_final, rl_ini, tasa=0.10):
    """reserva legal del curso: 10 % de la utilidad neta, sin pasar el tope de 20 % del capital social al cierre"""
    if un <= 0: return 0.0, r2(0.2 * cap_final), r2(max(0, 0.2 * cap_final - rl_ini)), 0.0
    diez = r2(tasa * un); tope = r2(0.2 * cap_final); esp = r2(max(0, tope - rl_ini))
    return r2(min(diez, esp)), tope, esp, diez
