"""Piezas para generar los estados financieros (HTML del kit) con subtotales calculados en Python."""
NB = '&nbsp;'

def f(v, dec=None):
    """Cifra contable: miles con espacio duro; negativos entre paréntesis; decimales solo si hacen falta."""
    if v is None: return ''
    if dec is None: dec = 0 if abs(v - round(v)) < 0.005 else 2
    s = '{:,.{d}f}'.format(abs(v), d=dec).replace(',', NB)
    return '(' + s + ')' if v < -0.004 else s

def r(v): return round(v + 1e-9) if v >= 0 else -round(-v + 1e-9)

def cap(emp, nombre, sub):
    return '<caption>%s<small>%s · %s</small></caption>' % (emp, nombre, sub)

def table(rows, emp, nombre, sub, check=None, extra_cls=''):
    """rows: ('grp', txt) | ('i', txt, v, cls) | ('sub', txt, v) | ('tot', txt, v, k) | ('hl', txt, v, k) | ('chk', txt, v, k)"""
    out = ['<div class="ctab-wrap"><table class="ctab eeff%s"%s>' % (extra_cls, (' data-check="%s"' % check) if check else ''), cap(emp, nombre, sub), '<tbody>']
    for row in rows:
        t = row[0]
        if t == 'grp': out.append('<tr class="grp"><td colspan="2">%s</td></tr>' % row[1])
        elif t == 'i':
            cls = row[3] if len(row) > 3 and row[3] else ''
            out.append('<tr><td class="i1%s">%s</td><td class="n">%s</td></tr>' % ((' ' + cls) if cls else '', row[1], f(row[2])))
        elif t == 'i2':
            cls = row[3] if len(row) > 3 and row[3] else ''
            out.append('<tr><td class="i2%s">%s</td><td class="n">%s</td></tr>' % ((' ' + cls) if cls else '', row[1], f(row[2])))
        elif t == 'sub':
            k = (' data-k="%s"' % row[3]) if len(row) > 3 and row[3] else ''
            out.append('<tr class="sub"%s><td>%s</td><td class="n">%s</td></tr>' % (k, row[1], f(row[2])))
        elif t == 'tot':
            k = (' data-k="%s"' % row[3]) if len(row) > 3 and row[3] else ''
            out.append('<tr class="tot"%s><td>%s</td><td class="n">%s</td></tr>' % (k, row[1], f(row[2])))
        elif t == 'hl':
            k = (' data-k="%s"' % row[3]) if len(row) > 3 and row[3] else ''
            out.append('<tr class="hl"%s><td>%s</td><td class="n">%s</td></tr>' % (k, row[1], f(row[2])))
    out.append('</tbody></table></div>')
    return '\n'.join(out)

def ecpn(cols, rows, emp, sub, check_total=None):
    """cols: [(nombre, cls)], rows: [(txt, [v|None...], tipo)] tipo '' | 'tot'. Calcula la columna Total y el saldo final.
    Devuelve (html, saldos_finales)."""
    n = len(cols)
    head = '<thead><tr><th>Concepto</th>' + ''.join('<th class="n %s">%s</th>' % (c, nm) for nm, c in cols) + '<th class="n">Total</th></tr></thead>'
    body = []; acc = [0.0] * n
    for txt, vals, *rest in rows:
        vals = [v if v is not None else None for v in vals]
        for i, v in enumerate(vals):
            if v: acc[i] += v
        tot = sum(v for v in vals if v)
        cells = ''.join('<td class="n">%s</td>' % (f(v) if v else '—') for v in vals)
        cls = ' class="grp"' if rest and rest[0] == 'ini' else ''
        body.append('<tr%s><td>%s</td>%s<td class="n">%s</td></tr>' % ('', txt, cells, f(tot)))
    final_tot = sum(acc)
    body.append('<tr class="tot" data-k="pnf"><td>Saldos finales</td>%s<td class="n">%s</td></tr>' % (''.join('<td class="n">%s</td>' % f(a) for a in acc), f(final_tot)))
    if check_total is not None:
        body.append('<tr class="hl" data-k="pnesf"><td>Patrimonio según el ESF</td>%s<td class="n">%s</td></tr>' % ('<td></td>' * n, f(check_total)))
        assert abs(check_total - final_tot) < 0.01, (check_total, final_tot)
    html = ('<div class="ctab-wrap"><table class="ctab eeff sticky"%s>' % (' data-check="pnf=pnesf"' if check_total is not None else '') +
            cap(emp, 'Estado de cambios en el patrimonio neto', sub) + head + '<tbody>' + '\n'.join(body) + '</tbody></table></div>\n'
            '<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>')
    return html, acc
