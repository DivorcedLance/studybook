"""Piezas HTML para docs/funda-conta/unidad-4.html (Fundamentos de Contabilidad, Unidad 4).

Todas las funciones devuelven str (HTML). Las cifras se pasan como números (int/float) y se formatean solas
(espacio duro de miles, dos decimales solo si hacen falta, paréntesis si es negativo). Cada asiento y cada
hoja de trabajo se COMPRUEBA aquí (assert): si no cuadra, el generador se cae.

Uso típico en un módulo de contenido:

    from lib import *
    a = asiento([
        ('1', [('Gasto por seguros', 'Gas', 2250, 0),
               ('Seguros pagados por adelantado', 'Act', 0, 2250)],
         'Por el devengado del seguro de octubre a diciembre (3 meses × S/ 750).'),
    ])
    html = art('aj3', '3', 'Publicidad, seguros y alquiler', 2, chip='ok', teo='t-aj-dif', goto='ex-aj3',
               enun='<p>...</p>',
               sol=paso(1, 'Leer el enunciado') + lect('... <span class="u u-az">seguro</span> ...') +
                   paso(2, 'El asiento') + a,
               resp='Gasto por seguros S/&nbsp;2&nbsp;250.', err=None)

Elementos válidos: Act, Act-, Pas, Pn, Ing, Ing-, Gas, CCV  (Act- = cuenta correctora de activo: depreciación
acumulada, amortización acumulada, estimación de cobranza dudosa; Ing- = devoluciones y rebajas sobre ventas).
Una cuenta sin elemento (p. ej. «Resultado del ejercicio» en el cierre) se pasa con elemento '' .

art(kind=...): 'ej' (Ejercicios), 'ex' (Ejemplos), 'ex-teo' (ejemplo de la teoría), 'sl' (Solucionarios).
  chip: 'ok' | 'bad' | 'warnc' (ejercicios)  o  texto de origen para 'sl' (p. ej. 'PC4 2026-1 · Preg. 1a').
  teo: id(s) de cajas de teoría separados por espacio (t-aj-..., t-bk-..., t-ci-...).
  goto: id del ejemplo similar (ej) o de la teoría (ex-teo).
  err: HTML del recuadro «En el solucionario: ...» (solo si chip='bad' o hay errata).
"""
import html as _H

ELS = {'Act': 'act', 'Act-': 'act', 'Pas': 'pas', 'Pn': 'pn', 'Ing': 'ing', 'Ing-': 'ing', 'Gas': 'gas', 'CCV': 'ccv'}
DIF = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}
NB = '&nbsp;'


def r2(v):
    return round(v + 0.0, 2)


def fmt(v, paren=True, dash=False):
    """12500 -> '12&nbsp;500'; 1234.5 -> '1&nbsp;234.50'; -3000 -> '(3&nbsp;000)'."""
    if v is None or v == '':
        return ''
    v = r2(v)
    if v == 0 and dash:
        return '—'
    neg = v < 0
    a = abs(v)
    if abs(a - round(a)) < 0.005:
        s = '{:,.0f}'.format(a)
    else:
        s = '{:,.2f}'.format(a)
    s = s.replace(',', NB)
    if neg:
        return '(' + s + ')' if paren else '−' + s
    return s


def S(v):
    """«S/&nbsp;12&nbsp;500» para el texto."""
    return 'S/' + NB + fmt(v, paren=False)


def el(e):
    if not e:
        return ''
    return '<span class="el %s">%s</span>' % (ELS[e], e)


def asiento(entries, caption=None):
    """entries: lista de (num, filas, glosa); filas: (cuenta, elemento, debe, haber). Debe y haber 0/None = vacío.
    Las cuentas con haber > 0 y debe 0 van sangradas (td.hc). Comprueba que cada asiento cuadre."""
    out = ['<div class="ctab-wrap"><table class="ctab asiento sticky">']
    if caption:
        out.append('<caption>%s</caption>' % caption)
    out.append('<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead><tbody>')
    for num, rows, glosa in entries:
        d = sum(r2(r[2] or 0) for r in rows)
        h = sum(r2(r[3] or 0) for r in rows)
        assert abs(d - h) < 0.006, 'Asiento %s no cuadra: %s vs %s (%s)' % (num, d, h, glosa)
        # debe primero, luego haber
        rows = [r for r in rows if (r[2] or 0)] + [r for r in rows if not (r[2] or 0)]
        for i, (cta, e, dv, hv) in enumerate(rows):
            n = '<td class="num-a">%s</td>' % num if i == 0 else '<td></td>'
            cc = '<td class="hc">%s</td>' % cta if not (dv or 0) else '<td>%s</td>' % cta
            out.append('<tr>%s%s<td>%s</td><td class="d">%s</td><td class="h">%s</td></tr>' % (
                n, cc, el(e), fmt(dv) if dv else '', fmt(hv) if hv else ''))
        out.append('<tr class="glosa"><td></td><td colspan="4">%s</td></tr>' % glosa)
    out.append('</tbody></table></div>\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>')
    return '\n'.join(out)


def tabla(head, rows, cls='', num_cols=None, caption=None, check=None, sticky=None):
    """Tabla genérica ctab. head: lista de encabezados; rows: listas de celdas (str o número) o
    dict(cells=[...], cls='tot', k='ta'). Números se alinean a la derecha (td.n). check='a=b' añade data-check."""
    ncol = len(head)
    sticky = (ncol > 3) if sticky is None else sticky
    c = 'ctab' + (' ' + cls if cls else '') + (' sticky' if sticky else '')
    out = ['<div class="ctab-wrap"><table class="%s"%s>' % (c, ' data-check="%s"' % check if check else '')]
    if caption:
        out.append('<caption>%s</caption>' % caption)
    out.append('<thead><tr>' + ''.join('<th%s>%s</th>' % (' class="n"' if i > 0 and (num_cols is None or i in num_cols) else '', h) for i, h in enumerate(head)) + '</tr></thead><tbody>')
    for r in rows:
        rc, k = '', ''
        if isinstance(r, dict):
            rc, k, r = r.get('cls', ''), r.get('k', ''), r['cells']
        tds = []
        for i, v in enumerate(r):
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                tds.append('<td class="n">%s</td>' % fmt(v))
            elif i > 0 and (num_cols is None or i in num_cols):
                tds.append('<td class="n">%s</td>' % v)
            else:
                tds.append('<td>%s</td>' % v)
        out.append('<tr%s%s>%s</tr>' % (' class="%s"' % rc if rc else '', ' data-k="%s"' % k if k else '', ''.join(tds)))
    out.append('</tbody></table></div>')
    if sticky:
        out.append('<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>')
    return '\n'.join(out)


def calc(rows, caption=None):
    """Tabla de cálculo de dos columnas (concepto | monto). rows: (texto, valor[, cls]) ; cls 'sub'/'tot'/'hl'."""
    out = ['<div class="ctab-wrap"><table class="ctab calc">']
    if caption:
        out.append('<caption>%s</caption>' % caption)
    out.append('<tbody>')
    for r in rows:
        t, v = r[0], r[1]
        c = r[2] if len(r) > 2 else ''
        vv = fmt(v) if isinstance(v, (int, float)) else v
        out.append('<tr%s><td>%s</td><td class="n">%s</td></tr>' % (' class="%s"' % c if c else '', t, vv))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def eeff(caption, sub, rows, check=None):
    """Estado financiero. rows: (texto, valor, tipo) con tipo: 'grp' (título de grupo, valor None), 'i1' (línea con
    sangría; puede ir con clase de color: 'i1 c-act'), 'sub', 'tot', o (texto, valor, 'tot', 'ta') para data-k."""
    out = ['<div class="ctab-wrap"><table class="ctab eeff"%s>' % (' data-check="%s"' % check if check else ''),
           '<caption>%s<small>%s</small></caption><tbody>' % (caption, sub)]
    for r in rows:
        t, v, tp = r[0], r[1], r[2]
        k = r[3] if len(r) > 3 else ''
        ka = ' data-k="%s"' % k if k else ''
        if tp == 'grp':
            out.append('<tr class="grp"%s><td colspan="2">%s</td></tr>' % (ka, t))
        elif tp in ('sub', 'tot', 'hl'):
            out.append('<tr class="%s"%s><td>%s</td><td class="n">%s</td></tr>' % (tp, ka, t, fmt(v)))
        else:
            out.append('<tr%s><td class="%s">%s</td><td class="n">%s</td></tr>' % (ka, tp, t, fmt(v)))
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def paso(n, t):
    return '<p class="paso">Paso %s · %s</p>' % (n, t)


def lect(h):
    return '<div class="lect">%s</div>' % h


def dif(n):
    c, a, t = DIF[n]
    return '<span class="dif %s" title="Dificultad: %s" aria-label="Dificultad: %s"><i></i><i></i><i></i>%s</span>' % (c, a, a, t)


CHIPS = {'ok': '<span class="chip ok">Solucionario correcto</span>',
         'bad': '<span class="chip bad">Error en el solucionario</span>',
         'warnc': '<span class="chip warnc">Sin solucionario</span>'}


def art(id, num, title, d, enun, sol, resp, kind='ej', chip=None, teo='', goto='', err=None, extra_chip=''):
    cls = {'ej': 'ej', 'ex': 'ej ex', 'ex-teo': 'ej ex ex-teo', 'sl': 'ej sl'}[kind]
    if kind == 'sl':
        ch = '<span class="chip src">%s</span>' % chip if chip else ''
    else:
        ch = CHIPS.get(chip, '') if chip else ''
    btns = ''
    if teo:
        btns += '<button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>' % teo
    if goto:
        lab = 'Ver la teoría ↑' if kind == 'ex-teo' else 'Ver ejemplos similares →'
        btns += '<button class="sim-btn" type="button" data-goto="%s">%s</button>' % (goto, lab)
    head = '<div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s%s<span class="head-btns">%s</span></div>' % (
        num, title, dif(d), ch, extra_chip, btns)
    s = ['  <article class="%s" id="%s">' % (cls, id), '    ' + head,
         '    <div class="enun">%s</div>' % enun, '    <div class="sol">\n%s\n    </div>' % sol,
         '    <div class="resp"><b>Respuesta</b>%s</div>' % resp]
    if err:
        s.append('    <div class="err"><b>En el solucionario:</b> %s</div>' % err)
    s.append('  </article>')
    return '\n'.join(s) + '\n'


def plan(items, title='Lo que hay que entender'):
    return '<div class="plan-box"><p class="plan-t">%s</p><ul>%s</ul></div>' % (title, ''.join('<li>%s</li>' % i for i in items))


def steps(items):
    return '<div class="steps-box"><ol>%s</ol></div>' % ''.join('<li>%s</li>' % i for i in items)


def nota(h):
    return '<div class="plan-box"><p class="plan-t">Ojo</p><p>%s</p></div>' % h


def group(id, title, note=''):
    return '  <h2 class="ex-group" id="%s">%s</h2>\n%s' % (id, title, '  <p class="grp-note">%s</p>\n' % note if note else '')


# ---------------------------------------------------------------- hoja de trabajo (balance constructivo)
NAT_DEUDORA = {'Act', 'Gas', 'CCV', 'Ing-'}


def ws(caption, sub, cuentas, ajustes=None, sumas=False, ir=None, reserva=None, dividendos=None, ra_ini=None,
       cierre=True, check_id='ws', solo_ajustados=False):
    """Hoja de trabajo (balance constructivo) con las columnas del curso.

    cuentas: lista de dict(c='Efectivo', e='Act', sd=saldo deudor, sa=saldo acreedor, d=suma debe, h=suma haber,
             ad=ajuste debe, ah=ajuste haber, nueva=True si la cuenta nace en los ajustes).
      Para cada cuenta: saldo ajustado = (sd - sa) + (ad - ah). Va al ER si e in (Ing, Ing-, Gas, CCV);
      a la columna Resultados acumulados si ra=True (saldo inicial de resultados acumulados, dividendos
      declarados en el año); al ESF en los demás casos (Act, Act-, Pas, Pn).
    ir: tasa de IR (0.295 / 0.30) o None; reserva: True para reserva legal 10 % (tope 20 % del capital: pasar
        dict(cap=capital, previa=reserva ya constituida)); dividendos: monto o función de la utilidad neta.
    Devuelve (html, datos) con datos = dict(uai, ir, un, reserva, div, ra_fin, totales...).

    Las filas de IR, resultado del ejercicio, reserva y dividendos se agregan debajo, como en el curso.
    """
    rows = []
    T = dict(sd=0, sa=0, d=0, h=0, ad=0, ah=0, jd=0, ja=0, erd=0, erh=0, rad=0, rah=0, esd=0, esh=0)
    for c in cuentas:
        sd, sa = c.get('sd', 0) or 0, c.get('sa', 0) or 0
        ad, ah = c.get('ad', 0) or 0, c.get('ah', 0) or 0
        net = r2(sd - sa + ad - ah)
        jd, ja = (net, 0) if net > 0 else (0, -net)
        e = c['e']
        dest = 'er' if e in ('Ing', 'Ing-', 'Gas', 'CCV') else ('ra' if c.get('ra') else 'esf')
        rows.append(dict(c=c['c'], e=e, d=c.get('d', 0) or 0, h=c.get('h', 0) or 0, sd=sd, sa=sa, ad=ad, ah=ah,
                         jd=jd, ja=ja, dest=dest, nueva=c.get('nueva', False)))
        for k, v in (('sd', sd), ('sa', sa), ('d', c.get('d', 0) or 0), ('h', c.get('h', 0) or 0), ('ad', ad), ('ah', ah), ('jd', jd), ('ja', ja)):
            T[k] = r2(T[k] + v)
        if dest == 'er':
            T['erd'] = r2(T['erd'] + jd); T['erh'] = r2(T['erh'] + ja)
        elif dest == 'ra':
            T['rad'] = r2(T['rad'] + jd); T['rah'] = r2(T['rah'] + ja)
        else:
            T['esd'] = r2(T['esd'] + jd); T['esh'] = r2(T['esh'] + ja)
    assert abs(T['sd'] - T['sa']) < 0.006, 'saldos no cuadran %s %s' % (T['sd'], T['sa'])
    assert abs(T['ad'] - T['ah']) < 0.006, 'ajustes no cuadran %s %s' % (T['ad'], T['ah'])
    assert abs(T['jd'] - T['ja']) < 0.006, 'ajustados no cuadran'
    if sumas:
        assert abs(T['d'] - T['h']) < 0.006, 'sumas no cuadran'
    uai = r2(T['erh'] - T['erd'])
    irv = r2(max(uai, 0) * ir) if ir else 0
    un = r2(uai - irv)
    divv = 0
    if dividendos:
        divv = r2(dividendos(un) if callable(dividendos) else dividendos)
    resv = 0
    if reserva and un > 0:
        resv = r2(un * 0.10)
        if isinstance(reserva, dict):
            tope = r2(reserva['cap'] * 0.20 - reserva.get('previa', 0))
            resv = r2(max(0, min(resv, tope)))
    data = dict(T=T, uai=uai, ir=irv, un=un, div=divv, res=resv)
    cols = (['d', 'h'] if sumas else []) + ['sd', 'sa', 'ad', 'ah', 'jd', 'ja'] + ([] if solo_ajustados else ['erd', 'erh', 'rad', 'rah', 'esd', 'esh'])
    if solo_ajustados:
        ir = None

    def cells(vals, cls=''):
        return ''.join('<td class="n%s">%s</td>' % (cls, fmt(vals.get(k, 0)) if vals.get(k, 0) else '') for k in cols)

    hd1 = '<tr><th rowspan="2">Cuentas</th>' + ('<th colspan="2" class="n">Balance de sumas</th>' if sumas else '') + \
          '<th colspan="2" class="n">Balance de saldos</th><th colspan="2" class="n">Ajustes</th><th colspan="2" class="n">Saldos ajustados</th>' + \
          ('' if solo_ajustados else '<th colspan="2" class="n">Estado de resultados</th><th colspan="2" class="n">Resultados acumulados</th><th colspan="2" class="n">Estado de situación financiera</th>') + '</tr>'
    sub2 = (['Debe', 'Haber'] if sumas else []) + ['Saldo deudor', 'Saldo acreedor', 'Debe', 'Haber', 'Saldo deudor', 'Saldo acreedor'] + ([] if solo_ajustados else ['Debe', 'Haber', 'Debe', 'Haber', 'Debe', 'Haber'])
    hd2 = '<tr>' + ''.join('<th class="n">%s</th>' % s for s in sub2) + '</tr>'
    out = ['<div class="ctab-wrap ws-wrap"><table class="ctab ws sticky">',
           '<caption>%s<small>%s</small></caption>' % (caption, sub), '<thead>' + hd1 + hd2 + '</thead><tbody>']
    first_new = True
    for r in rows:
        v = dict(d=r['d'], h=r['h'], sd=r['sd'], sa=r['sa'], ad=r['ad'], ah=r['ah'], jd=r['jd'], ja=r['ja'])
        if r['dest'] == 'er':
            v.update(erd=r['jd'], erh=r['ja'])
        elif r['dest'] == 'ra':
            v.update(rad=r['jd'], rah=r['ja'])
        else:
            v.update(esd=r['jd'], esh=r['ja'])
        e = r['e'] if r['e'] in ELS else ''
        if r['nueva'] and first_new:
            out.append('<tr class="grp"><td colspan="%d">Cuentas que nacen en los ajustes</td></tr>' % (len(cols) + 1))
            first_new = False
        out.append('<tr><td>%s %s</td>%s</tr>' % (r['c'], el(e), cells(v)))
    tot = dict(T)
    out.append('<tr class="sub"><td>Sumas</td>%s</tr>' % cells(tot))
    # resultado
    erd, erh, rad, rah, esd, esh = T['erd'], T['erh'], T['rad'], T['rah'], T['esd'], T['esh']
    if ir is not None:
        if uai > 0 and ir:
            out.append('<tr class="hl"><td>Impuesto a la renta (%s %% de %s) %s</td>%s</tr>' % (fmt(ir * 100), fmt(uai), el('Gas'), cells(dict(erd=irv))))
            out.append('<tr class="hl"><td>Impuesto a la renta por pagar %s</td>%s</tr>' % (el('Pas'), cells(dict(esh=irv))))
            erd = r2(erd + irv); esh = r2(esh + irv)
        if un >= 0:
            out.append('<tr class="hl"><td>Resultado del ejercicio (utilidad neta)</td>%s</tr>' % cells(dict(erd=un, rah=un)))
            erd = r2(erd + un); rah = r2(rah + un)
        else:
            out.append('<tr class="hl"><td>Resultado del ejercicio (pérdida neta)</td>%s</tr>' % cells(dict(erh=-un, rad=-un)))
            erh = r2(erh - un); rad = r2(rad - un)
        if divv:
            out.append('<tr class="hl"><td>Dividendos por pagar %s</td>%s</tr>' % (el('Pas'), cells(dict(rad=divv, esh=divv))))
            rad = r2(rad + divv); esh = r2(esh + divv)
        if resv:
            out.append('<tr class="hl"><td>Reserva legal del ejercicio %s</td>%s</tr>' % (el('Pn'), cells(dict(rad=resv, esh=resv))))
            rad = r2(rad + resv); esh = r2(esh + resv)
        ra_fin = r2(rah - rad)
        if ra_fin >= 0:
            out.append('<tr class="hl"><td>Saldo final de resultados acumulados %s</td>%s</tr>' % (el('Pn'), cells(dict(rad=ra_fin, esh=ra_fin))))
            rad = r2(rad + ra_fin); esh = r2(esh + ra_fin)
        else:
            out.append('<tr class="hl"><td>Saldo final de resultados acumulados (pérdida) %s</td>%s</tr>' % (el('Pn'), cells(dict(rah=-ra_fin, esd=-ra_fin))))
            rah = r2(rah - ra_fin); esd = r2(esd - ra_fin)
        data['ra_fin'] = ra_fin
        fin = dict(erd=erd, erh=erh, rad=rad, rah=rah, esd=esd, esh=esh)
        out.append('<tr class="tot"><td>Totales</td>%s</tr>' % cells(fin))
        for a, b in (('erd', 'erh'), ('rad', 'rah'), ('esd', 'esh')):
            assert abs(fin[a] - fin[b]) < 0.006, 'hoja %s: %s %s %s' % (caption, a, fin[a], fin[b])
        data['fin'] = fin
    out.append('</tbody></table></div>\n<p class="ctab-hint ws-hint">Desliza la tabla para ver todas las columnas.</p>')
    # comprobación para check.py
    pares = [('Balance de saldos', T['sd'], T['sa']), ('Ajustes', T['ad'], T['ah']), ('Saldos ajustados', T['jd'], T['ja'])]
    if sumas:
        pares.insert(0, ('Balance de sumas', T['d'], T['h']))
    if ir is not None:
        pares += [('Estado de resultados', fin['erd'], fin['erh']), ('Resultados acumulados', fin['rad'], fin['rah']), ('Estado de situación financiera', fin['esd'], fin['esh'])]
    ck = ','.join('%s%dd=%s%dh' % (check_id, i, check_id, i) for i in range(len(pares)))
    trs = ''.join('<tr data-k="%s%dd"><td>%s · suma del debe</td><td class="n">%s</td></tr><tr data-k="%s%dh"><td>%s · suma del haber</td><td class="n">%s</td></tr>' % (
        check_id, i, p[0], fmt(p[1]), check_id, i, p[0], fmt(p[2])) for i, p in enumerate(pares))
    out.append('<details class="ws-ck"><summary>Comprobación: cada par de columnas suma lo mismo</summary><div class="ctab-wrap"><table class="ctab" data-check="%s"><tbody>%s</tbody></table></div></details>' % (ck, trs))
    return '\n'.join(out), data


def esc(s):
    return _H.escape(s, quote=False)
