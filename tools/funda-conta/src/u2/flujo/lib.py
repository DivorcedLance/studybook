"""Piezas comunes para generar los paneles del tema «Flujo de efectivo» (Unidad 2)."""
import os, re

OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
NB = '\u00a0'


def f(v, dec=None):
    """cifra contable: miles con espacio duro, negativos entre paréntesis, decimales solo si hacen falta"""
    if dec is None:
        dec = 0 if abs(v - round(v)) < 1e-9 else 2
    s = '{:,.{d}f}'.format(abs(v), d=dec).replace(',', NB)
    return '(' + s + ')' if v < 0 and abs(v) >= 0.005 else s


def soles(v):
    return 'S/' + NB + f(abs(v))


LEG = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
       '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
       '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
       '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span>'
       '<span class="note">En «Leer el enunciado» de este tema, verde marca el efectivo que <b>entra</b>, magenta el que <b>sale</b>, '
       'azul lo que queda por cobrar, naranja lo que queda por pagar y morado lo que no mueve efectivo. En el EFE, las salidas van entre paréntesis.</span></div>')

DIF = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it"><span class="dif d1" title="Dificultad: básico" aria-label="Dificultad: básico"><i></i><i></i><i></i>Básico</span> un solo procedimiento, directo</span>'
       '<span class="it"><span class="dif d2" title="Dificultad: intermedio" aria-label="Dificultad: intermedio"><i></i><i></i><i></i>Intermedio</span> varios pasos o hay que separar lo devengado de lo pagado</span>'
       '<span class="it"><span class="dif d3" title="Dificultad: avanzado" aria-label="Dificultad: avanzado"><i></i><i></i><i></i>Avanzado</span> caso con muchas operaciones o con trampas</span></p>')

DIFN = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}


def dif(n):
    c, a, t = DIFN[n]
    return '<span class="dif %s" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (c, a, a, t)


CHIP = {'ok': '<span class="chip ok">Solucionario correcto</span>',
        'bad': '<span class="chip bad">Error en el solucionario</span>',
        'warnc': '<span class="chip warnc">Sin solucionario</span>'}


def art(kind, id, num, title, d, chip, teo, enun, sol, resp, goto=None, goto_label=None, err=None):
    btns = '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
    if goto:
        btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % (goto, goto_label)
    h = ['  <article class="%s" id="%s">' % (kind, id),
         '    <div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s<span class="head-btns">%s</span></div>' % (num, title, dif(d), chip, btns),
         '    <div class="enun">%s</div>' % enun.strip(),
         '    <div class="sol">\n%s\n    </div>' % sol.strip(),
         '    <div class="resp"><b>Respuesta</b>%s</div>' % resp.strip()]
    if err:
        h.append('    <div class="err">%s</div>' % err.strip())
    h.append('  </article>')
    return '\n'.join(h)


def paso(n, t):
    return '      <p class="paso">Paso %s · %s</p>' % (n, t)


def efe(empresa, periodo, ini, groups, check=None, check_label='Efectivo según el enunciado', title='Estado de flujos de efectivo', hl=()):
    """groups: [(titulo, [(concepto, valor), ...], etiqueta_subtotal)] ; valores negativos = salidas.
    Devuelve (html, saldo_final, subtotales). Si check no es None, agrega la fila de comprobación y data-check."""
    rows = []
    subs = []
    for gt, items, sl in groups:
        rows.append('<tr class="grp"><td colspan="2">%s</td></tr>' % gt)
        for c, v in items:
            cls = ' class="hl"' if c in hl else ''
            rows.append('<tr%s><td class="i1">%s</td><td class="n">%s</td></tr>' % (cls, c, f(v)))
        s = round(sum(v for c, v in items), 2)
        subs.append(s)
        rows.append('<tr class="sub"><td>%s</td><td class="n">%s</td></tr>' % (sl, f(s)))
    net = round(sum(subs), 2)
    fin = round(ini + net, 2)
    rows.append('<tr class="sub"><td>%s neta de efectivo</td><td class="n">%s</td></tr>' % ('Aumento' if net >= 0 else 'Disminución', f(net)))
    rows.append('<tr><td>Saldo inicial de efectivo</td><td class="n">%s</td></tr>' % f(ini))
    rows.append('<tr class="tot" data-k="sf"><td>Saldo final de efectivo</td><td class="n">%s</td></tr>' % f(fin))
    dc = ''
    if check is not None:
        assert abs(check - fin) < 0.005, (empresa, check, fin)
        rows.append('<tr class="hl" data-k="ck"><td>%s</td><td class="n">%s</td></tr>' % (check_label, f(check)))
        dc = ' data-check="sf=ck"'
    html = ('<div class="ctab-wrap"><table class="ctab eeff"%s>\n<caption>%s<small>%s · %s · en soles</small></caption>\n<tbody>\n%s\n</tbody></table></div>'
            % (dc, empresa, title, periodo, '\n'.join(rows)))
    return html, fin, subs


def table(head, rows, cls='ctab', sticky=False):
    th = ''.join('<th%s>%s</th>' % (' class="n"' if h.startswith('#') else '', h.lstrip('#')) for h in head)
    body = []
    for r in rows:
        tds = []
        for i, c in enumerate(r):
            num = head[i].startswith('#')
            tds.append('<td%s>%s</td>' % (' class="n"' if num else '', f(c) if isinstance(c, (int, float)) else c))
        body.append('<tr>%s</tr>' % ''.join(tds))
    s = '<div class="ctab-wrap"><table class="%s%s">\n<thead><tr>%s</tr></thead>\n<tbody>\n%s\n</tbody></table></div>' % (
        cls, ' sticky' if sticky else '', th, '\n'.join(body))
    if sticky:
        s += '\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>'
    return s


def panel(tab, body):
    return '<div class="panel" id="pn-flujo-%s" role="tabpanel" hidden>\n  %s\n%s\n</div>\n' % (tab, LEG, body)


def write(tab, body):
    p = os.path.join(OUT, 'flujo-%s.html' % tab)
    body = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', NB, body)
    open(p, 'w', encoding='utf-8', newline='\n').write(panel(tab, body))
    print('escrito', p)


def u(c, t):
    return '<span class="u u-%s">%s</span>' % (c, t)


def m(expr):
    return '<div class="math">\\[%s\\]</div>' % expr
