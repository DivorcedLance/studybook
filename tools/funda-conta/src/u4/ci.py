"""Tema 3 · Cierre contable (abreviatura ci)."""
from lib import *
import bk

L = lambda c, t: '<span class="u u-%s">%s</span>' % (c, t)
RE = 'Resultado del ejercicio'


def net(c):
    return r2((c.get('sd', 0) or 0) - (c.get('sa', 0) or 0) + (c.get('ad', 0) or 0) - (c.get('ah', 0) or 0))


def cierre(cu, d, n0=1, ir_cta='Impuesto a la renta por pagar', div_cta='Dividendos por pagar', res_prev=0, ra_ini=0, rl_cta='Reserva legal',
           ra_cta='Resultados acumulados', solo=None):
    """Asientos de cierre en el orden del curso a partir de la lista de cuentas de la hoja y los datos de ws().
    Devuelve lista de (num, filas, glosa) por bloque: ir, gastos, ingresos, resultado, dividendos, reserva, balance."""
    n = n0
    A = {}
    if d['ir']:
        A['ir'] = (str(n), [('Gasto por impuesto a la renta', 'Gas', d['ir'], 0), (ir_cta, 'Pas', 0, d['ir'])], 'Por el impuesto a la renta del ejercicio.'); n += 1
    gastos = [(c['c'], c['e'], 0, net(c)) for c in cu if c['e'] in ('Gas',) and net(c) > 0]
    if d['ir']:
        gastos.append(('Gasto por impuesto a la renta', 'Gas', 0, d['ir']))
    tg = r2(sum(g[3] for g in gastos))
    A['gastos'] = (str(n), [(RE, '', tg, 0)] + gastos, 'Por el cierre de las cuentas de gasto.'); n += 1
    ing = [(c['c'], c['e'], -net(c), 0) for c in cu if c['e'] == 'Ing' and net(c) < 0]
    ingm = [(c['c'], c['e'], 0, net(c)) for c in cu if c['e'] == 'Ing-' and net(c) > 0]
    ti = r2(sum(i[2] for i in ing) - sum(i[3] for i in ingm))
    A['ingresos'] = (str(n), ing + ingm + [(RE, '', 0, ti)], 'Por el cierre de las cuentas de ingreso.'); n += 1
    un = r2(ti - tg)
    assert abs(un - d['un']) < 0.01, (un, d['un'])
    if un >= 0:
        A['resultado'] = (str(n), [(RE, '', un, 0), (ra_cta, 'Pn', 0, un)], 'Por el traslado de la utilidad neta a resultados acumulados.')
    else:
        A['resultado'] = (str(n), [(ra_cta, 'Pn', -un, 0), (RE, '', 0, -un)], 'Por el traslado de la pérdida neta a resultados acumulados.')
    n += 1
    if d['div']:
        A['dividendos'] = (str(n), [(ra_cta, 'Pn', d['div'], 0), (div_cta, 'Pas', 0, d['div'])], 'Por los dividendos declarados.'); n += 1
    if d['res']:
        A['reserva'] = (str(n), [(ra_cta, 'Pn', d['res'], 0), (rl_cta, 'Pn', 0, d['res'])], 'Por la reserva legal del ejercicio (10 % de la utilidad neta).'); n += 1
    # balance
    deb, hab = [], []
    for c in cu:
        if c['e'] not in ('Act', 'Act-', 'Pas', 'Pn') or c.get('ra'):
            continue
        v = net(c)
        if c['c'] == rl_cta:
            v = r2(v - d['res'])
        if v > 0:
            hab.append((c['c'], c['e'], 0, v))
        elif v < 0:
            deb.append((c['c'], c['e'], -v, 0))
    if d['ir']:
        deb.append((ir_cta, 'Pas', d['ir'], 0))
    if d['div']:
        deb.append((div_cta, 'Pas', d['div'], 0))
    if d['res'] and not any(c['c'] == rl_cta for c in cu):
        deb.append((rl_cta, 'Pn', d['res'], 0))
    raf = d['ra_fin']
    if raf > 0:
        deb.append((ra_cta, 'Pn', raf, 0))
    elif raf < 0:
        hab.append((ra_cta, 'Pn', 0, -raf))
    A['balance'] = (str(n), deb + hab, 'Por el cierre de las cuentas del estado de situación financiera.')
    return A


def reap(A):
    num, rows, g = A['balance']
    return ('1', [(c, e, h, dd) for c, e, dd, h in rows], 'Por la reapertura de las cuentas al 1 de enero del año siguiente (el cierre al revés).')


TEORIA = '''
  <div class="box" id="t-ci-que">
    <h2 class="t-mo">1. ¿Qué son los asientos de cierre?</h2>
    <p>Son los asientos con los que <b>se cierran las cuentas del mayor al final del período contable</b>. Hay dos clases de cuentas:</p>
    <ul>
      <li><b>Cuentas de resultados</b> (ingresos y gastos): miden lo que pasó <b>en el año</b>. Al cierre se dejan en cero y su neto (la utilidad o la pérdida) pasa al patrimonio. El próximo año empiezan de nuevo en cero.</li>
      <li><b>Cuentas de balance</b> (activos, pasivos y patrimonio): son lo que la empresa tiene y debe. Se cierran para terminar el libro del año y se <b>reabren</b> el 1 de enero con los mismos saldos.</li>
    </ul>
    <p>La cuenta puente es <b>Resultado del ejercicio</b>: recibe los ingresos y los gastos, y su saldo (la utilidad neta) pasa a <b>Resultados acumulados</b>.</p>
    ''' + plan([
        'Para cerrar una cuenta se registra su saldo <b>al lado contrario</b>: una cuenta de saldo deudor (gastos, activos) se cierra con un abono; una de saldo acreedor (ingresos, pasivos, patrimonio), con un cargo.',
        'Los saldos que se cierran son los <b>saldos ajustados</b> (los de la hoja de trabajo), no los del balance de comprobación.',
        'En la PC4 2026-1 los asientos de cierre valían 4.5 de 7.5 puntos de la pregunta del balance constructivo.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-ci-que">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-ci-orden">
    <h2 class="t-na">2. El orden del curso</h2>
    ''' + steps([
        '<b>Impuesto a la renta</b>: Gasto por impuesto a la renta (Gas) / Impuesto a la renta por pagar (Pas).',
        '<b>Cierre de gastos</b> (incluido el impuesto a la renta): Resultado del ejercicio al debe; cada gasto al haber.',
        '<b>Cierre de ingresos</b>: cada ingreso al debe; las cuentas Ing- (devoluciones sobre ventas) al haber; Resultado del ejercicio al haber.',
        '<b>Resultado del ejercicio</b> a Resultados acumulados: si hay utilidad, Resultado del ejercicio / Resultados acumulados.',
        '<b>Dividendos</b>: Resultados acumulados (Pn) / Dividendos por pagar (Pas).',
        '<b>Reserva legal</b>: Resultados acumulados (Pn) / Reserva legal (Pn).',
        '<b>Cierre de las cuentas de balance</b>: al debe las de saldo acreedor (pasivos, patrimonio, Act-), al haber las de saldo deudor (activos).']) + plan([
        'Si el enunciado pide <b>otro orden</b> (la PC4 2026-0 pedía: IR, resultado, reserva, ingresos, gastos, balance), sigue el del enunciado: los asientos son los mismos, solo cambia su número.',
        'Las cuentas CCV (Compras, Fletes, Devoluciones sobre compras) ya quedaron en cero con el ajuste de costo de ventas: no se cierran otra vez.',
        'Cada asiento de cierre lleva el elemento de cada cuenta, igual que los ajustes. «Resultado del ejercicio» es una cuenta puente: el solucionario 2026-1 la deja sin elemento.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-ci-que">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-ci-res">
    <h2 class="t-ve">3. Ingresos y gastos contra el resultado del ejercicio</h2>
    ''' + tabla(['Asiento', 'Debe', 'Haber'], [
        ['Cierre de gastos', RE, 'Cada gasto (costo de ventas, sueldos, depreciación, IR…) ' + el('Gas')],
        ['Cierre de ingresos', 'Cada ingreso (ventas, alquileres, recupero…) ' + el('Ing'), 'Devoluciones y rebajas sobre ventas ' + el('Ing-') + ' y ' + RE],
        ['Utilidad a resultados acumulados', RE, 'Resultados acumulados ' + el('Pn')],
        ['Pérdida a resultados acumulados', 'Resultados acumulados ' + el('Pn'), RE],
    ], num_cols=[], sticky=False) + plan([
        'Comprobación: después de los tres asientos, Resultado del ejercicio queda en <b>cero</b>, y lo que pasó a resultados acumulados es la utilidad neta del estado de resultados.',
        'Error típico: cerrar las devoluciones sobre ventas al debe. Tienen saldo <b>deudor</b> (restan a las ventas): se cierran al haber.',
        'El impuesto a la renta se cierra junto con los demás gastos (por eso se registra primero).']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-ci-res">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-ci-dist">
    <h2 class="t-mo">4. Dividendos y reserva legal en el cierre</h2>
    <p>Salen de resultados acumulados, que ya recibió la utilidad del año:</p>
    ''' + tabla(['Asiento', 'Debe', 'Haber'], [
        ['Dividendos declarados por pagar', 'Resultados acumulados ' + el('Pn'), 'Dividendos por pagar ' + el('Pas')],
        ['Reserva legal (10 % de la utilidad neta, tope 20 % del capital)', 'Resultados acumulados ' + el('Pn'), 'Reserva legal ' + el('Pn')],
    ], num_cols=[], sticky=False) + plan([
        'La reserva legal es <b>patrimonio</b>, no pasivo (el solucionario 2026-1 la etiqueta «Pas» en el cierre: es una errata).',
        'Dividendos «por pagar en el año siguiente»: pasivo. Si se pagaron en el año, ya no hay pasivo: Resultados acumulados / Efectivo.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-ci-res">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-ci-bal">
    <h2 class="t-az">5. Cierre de las cuentas de balance y reapertura</h2>
    <p>Último asiento del año: se «saldan» todas las cuentas del ESF. Las de saldo acreedor (pasivos, patrimonio y correctoras Act-) van al <b>debe</b>; las de saldo deudor (activos) van al <b>haber</b>. El total es el de la columna del ESF de la hoja de trabajo.</p>
    <p>El 1 de enero del año siguiente se hace el <b>asiento de reapertura</b>: el mismo asiento al revés (activos al debe; pasivos, patrimonio y Act- al haber). Así el año nuevo empieza con los saldos con que terminó el anterior.</p>
    ''' + plan([
        'Las cuentas que nacieron en el cierre también se cierran: impuesto a la renta por pagar, dividendos por pagar, la reserva legal (la anterior más la del año) y resultados acumulados con su saldo <b>final</b>.',
        'Las Act- (depreciación acumulada, estimación) van al debe aunque «sean de activo»: su saldo es acreedor.',
        'Comprobación: la suma del asiento es igual al total del ESF de la hoja (columna debe = columna haber).']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-ci-bal">Ver ejemplos de esta parte →</button>
  </div>
'''


def blocks(A, keys=None):
    keys = keys or ['ir', 'gastos', 'ingresos', 'resultado', 'dividendos', 'reserva', 'balance']
    return [A[k] for k in keys if k in A]


def ej():
    h, d = bk.ws('Compañía ABC S.A.', '', bk.ABC, sumas=True, ir=0.295, reserva=dict(cap=1800000), dividendos=48480, check_id='tmp')
    A = cierre(bk.ABC, d)
    sol = (paso(1, 'Leer el enunciado') + lect('Hoja de trabajo de ABC: ' + L('ve', 'ventas 2,800,000') + ', ' + L('ma', 'gastos 2,194,000') + ', ' + L('ma', 'IR 29.5 % = 178,770') + ', ' + L('na', 'dividendos 48,480') + ', ' + L('mo', 'reserva legal 42,723') + '.') +
           paso(2, 'Impuesto a la renta') + asiento(blocks(A, ['ir'])) +
           paso(3, 'Cierre de gastos') + '<p>Todos los gastos con su saldo ajustado, incluido el IR. Los descuentos por pronto pago concedidos son gasto (criterio del curso).</p>' + asiento(blocks(A, ['gastos'])) +
           paso(4, 'Cierre de ingresos') + '<p>Las devoluciones sobre ventas (Ing-) tienen saldo deudor: van al haber.</p>' + asiento(blocks(A, ['ingresos'])) +
           paso(5, 'Resultado, dividendos y reserva') + '<p>Resultado del ejercicio recibió 2&nbsp;550&nbsp;000 (ingresos netos) y entregó 2&nbsp;122&nbsp;770 (gastos con IR): saldo 427&nbsp;230, la utilidad neta.</p>' + asiento(blocks(A, ['resultado', 'dividendos', 'reserva'])) +
           paso(6, 'Cierre de las cuentas de balance') + '<p>Resultados acumulados cierra con su saldo final: 427&nbsp;230 − 48&nbsp;480 − 42&nbsp;723 = 336&nbsp;027.</p>' + asiento(blocks(A, ['balance'])))
    o = art('ci1', '1', 'Compañía ABC: asientos de cierre', 2,
            '<p>Con el balance constructivo de la Compañía ABC (ejercicio 2 de «Balance constructivo»: IR 29.5 %, dividendos por pagar S/&nbsp;48&nbsp;480 y reserva legal), registre los asientos de cierre del año 2024 en el orden del curso.</p>',
            sol, 'Resultado del ejercicio: utilidad de S/&nbsp;427&nbsp;230; cierre de balance por S/&nbsp;%s.' % fmt(sum(r[2] for r in A['balance'][1])), chip='warnc', teo='t-ci-orden t-ci-res t-ci-bal', goto='ex-ci1-1')
    R = reap(A)
    o += art('ci2', '2', 'Compañía ABC: asiento de reapertura', 1,
             '<p>Registre el asiento de reapertura de la Compañía ABC al 1 de enero de 2025.</p>',
             paso(1, 'El cierre al revés') + '<p>Los activos vuelven al debe; los pasivos, el patrimonio y las cuentas Act- vuelven al haber. Ingresos y gastos <b>no</b> se reabren: empiezan el año en cero.</p>' + asiento([R]),
             'El asiento de cierre de balance al revés, por S/&nbsp;%s.' % fmt(sum(r[2] for r in R[1])), chip='warnc', teo='t-ci-bal', goto='ex-ci2-1')
    return o


def ex_teo():
    o = group('grp-cierre-teo', 'Ejemplos de la teoría')
    h, d = bk.mini()
    cu = [bk.C('Efectivo', 'Act', 20000), bk.C('Mercadería', 'Act', 8000, ad=2000), bk.C('Seguro pagado por adelantado', 'Act', 6000, ah=4000),
          bk.C('Capital social', 'Pn', sa=25000), bk.C('Ventas', 'Ing', sa=30000), bk.C('Compras', 'CCV', 18000, ah=18000), bk.C('Gasto por sueldos', 'Gas', 3000),
          bk.C('Costo de ventas', 'Gas', ad=16000, nueva=True), bk.C('Gasto por seguros', 'Gas', ad=4000, nueva=True)]
    A = cierre(cu, d)
    o += art('ex-t-ci-que', 'T1', 'Cierre completo de una empresa pequeña', 1,
             '<p>Con la hoja de trabajo del ejemplo T1 de «Balance constructivo» (ventas 30&nbsp;000; costo de ventas 16&nbsp;000; sueldos 3&nbsp;000; seguros 4&nbsp;000; IR 29.5 %; reserva legal), registre los asientos de cierre.</p>',
             asiento(blocks(A)) + '<p>Comprobación: Resultado del ejercicio recibe 30&nbsp;000 y entrega 25&nbsp;065 (23&nbsp;000 + 2&nbsp;065 de IR) + 4&nbsp;935 a resultados acumulados: queda en cero.</p>',
             'Utilidad neta 4&nbsp;935; reserva 493.50; resultados acumulados finales 4&nbsp;441.50.', kind='ex-teo', teo='t-ci-orden t-ci-res t-ci-bal', goto='t-ci-que')
    cu2 = [bk.C('Efectivo', 'Act', 9000), bk.C('Equipos', 'Act', 12000), bk.C('Depreciación acumulada', 'Act-', sa=2400, ah=1200), bk.C('Cuentas por pagar', 'Pas', sa=4000),
           bk.C('Capital social', 'Pn', sa=15000), bk.C('Resultados acumulados', 'Pn', sa=3000, ra=True), bk.C('Ventas', 'Ing', sa=20000),
           bk.C('Devoluciones sobre ventas', 'Ing-', 1000), bk.C('Costo de ventas', 'Gas', 14000), bk.C('Gasto por sueldos', 'Gas', 8400),
           bk.C('Gasto por depreciación', 'Gas', ad=1200, nueva=True)]
    h2, d2 = ws('Ejemplo T2', 'Hoja de trabajo al 31 de diciembre · en soles', cu2, ir=0.295, reserva=dict(cap=15000), check_id='cit2')
    A2 = cierre(cu2, d2)
    o += art('ex-t-ci-res', 'T2', 'Cierre con pérdida', 2,
             '<p>Saldos ajustados: Ventas 20&nbsp;000; Devoluciones sobre ventas 1&nbsp;000; Costo de ventas 14&nbsp;000; Sueldos 8&nbsp;400; Depreciación 1&nbsp;200; Resultados acumulados 3&nbsp;000 (acreedor). Registre el cierre de resultados.</p>',
             h2 + calc([('Ingresos netos: 20&nbsp;000 − 1&nbsp;000', 19000), ('Gastos: 14&nbsp;000 + 8&nbsp;400 + 1&nbsp;200', -23600), ('Pérdida', -4600, 'tot')]) +
             '<p>Con pérdida no hay IR ni reserva. Resultado del ejercicio queda con saldo <b>deudor</b> y se cierra con un abono contra resultados acumulados, que baja de 3&nbsp;000 a −1&nbsp;600 (pérdidas acumuladas).</p>' +
             asiento(blocks(A2, ['gastos', 'ingresos', 'resultado', 'balance'])),
             'Pérdida de S/&nbsp;4&nbsp;600; resultados acumulados terminan con saldo deudor de S/&nbsp;1&nbsp;600.', kind='ex-teo', teo='t-ci-res', goto='t-ci-res')
    R = reap(A)
    o += art('ex-t-ci-bal', 'T3', 'Reapertura', 1,
             '<p>Registre la reapertura al 1 de enero de la empresa del ejemplo T1.</p>', asiento([R]) + '<p>Es el último asiento del ejemplo T1, con debe y haber intercambiados.</p>',
             'Activos al debe; pasivos y patrimonio al haber.', kind='ex-teo', teo='t-ci-bal', goto='t-ci-bal')
    return o


def ex_sim():
    o = group('grp-cierre-sim', 'Ejemplos parecidos a los ejercicios')
    cu = [bk.C('Efectivo', 'Act', 64000), bk.C('Cuentas por cobrar', 'Act', 36000), bk.C('Mercadería', 'Act', 20000, ad=4000), bk.C('Vehículos', 'Act', 80000),
          bk.C('Depreciación acumulada', 'Act-', sa=16000, ah=8000), bk.C('Cuentas por pagar', 'Pas', sa=22000, ah=1500), bk.C('Capital social', 'Pn', sa=100000),
          bk.C('Reserva legal', 'Pn', sa=8000), bk.C('Resultados acumulados', 'Pn', sa=14000, ra=True), bk.C('Ventas', 'Ing', sa=210000), bk.C('Compras', 'CCV', 120000, ah=120000),
          bk.C('Gasto por sueldos', 'Gas', 38000), bk.C('Gasto por alquiler', 'Gas', 12000, ad=1500),
          bk.C('Costo de ventas', 'Gas', ad=116000, nueva=True), bk.C('Gasto por depreciación', 'Gas', ad=8000, nueva=True)]
    h, d = ws('x', '', cu, ir=0.295, reserva=dict(cap=100000, previa=8000), dividendos=lambda u: round(u * 0.2, 2), check_id='tmp2')
    A = cierre(cu, d)
    o += art('ex-ci1-1', '1.1', 'Cierre con dividendos y reserva que ya existía', 2,
             '<p>Con la hoja del ejemplo 2.1 de «Balance constructivo» (ventas 210&nbsp;000; costo de ventas 116&nbsp;000; sueldos 38&nbsp;000; alquiler 13&nbsp;500; depreciación 8&nbsp;000; IR 29.5 %; dividendos del 20 % de la utilidad neta; reserva legal previa 8&nbsp;000), registre los asientos de cierre.</p>',
             asiento(blocks(A)) + '<p>La reserva legal se cierra con su saldo total: 8&nbsp;000 + %s = %s.</p>' % (fmt(d['res']), fmt(8000 + d['res'])),
             'Utilidad neta %s; dividendos %s; reserva %s; resultados acumulados %s.' % (S(d['un']), S(d['div']), S(d['res']), S(d['ra_fin'])), kind='ex', teo='t-ci-orden t-ci-dist')
    o += art('ex-ci2-1', '2.1', 'Reapertura con pérdidas acumuladas', 1,
             '<p>Saldos al cierre: Efectivo 9&nbsp;000; Equipos 12&nbsp;000; Depreciación acumulada 3&nbsp;600; Cuentas por pagar 4&nbsp;000; Capital social 15&nbsp;000; Resultados acumulados −1&nbsp;600 (deudor). Registre la reapertura.</p>',
             '<p>Resultados acumulados con saldo deudor se reabre <b>al debe</b>, junto con los activos.</p>' +
             asiento([('1', [('Efectivo', 'Act', 9000, 0), ('Equipos', 'Act', 12000, 0), ('Resultados acumulados', 'Pn', 1600, 0), ('Depreciación acumulada', 'Act-', 0, 3600), ('Cuentas por pagar', 'Pas', 0, 4000), ('Capital social', 'Pn', 0, 15000)], 'Por la reapertura al 1 de enero.')]),
             'Debe 22&nbsp;600 = haber 22&nbsp;600.', kind='ex', teo='t-ci-bal')
    return o


MARIVI = [bk.C('Efectivo', 'Act', 1000000), bk.C('Inversiones en valores de corto plazo', 'Act', 20000), bk.C('Cuentas por cobrar comerciales', 'Act', 3000000),
          bk.C('Estimación de cuentas de cobranza dudosa', 'Act-', sa=2000), bk.C('Mercaderías', 'Act', 25000), bk.C('Inmuebles', 'Act', 1106200),
          bk.C('Depreciación acumulada de inmuebles', 'Act-', sa=1500), bk.C('Maquinaria y equipos', 'Act', 48000), bk.C('Depreciación acumulada de maquinaria y equipos', 'Act-', sa=12200),
          bk.C('Cuentas por pagar comerciales', 'Pas', sa=126000), bk.C('Capital social', 'Pn', sa=2000000), bk.C('Resultados acumulados', 'Pn', sa=500000, ra=True),
          bk.C('Reserva legal', 'Pn', sa=5000), bk.C('Ventas', 'Ing', sa=3600000), bk.C('Gastos de sueldos', 'Gas', 55000), bk.C('Gasto por alquileres', 'Gas', 25000),
          bk.C('Cobranza dudosa', 'Gas', 1000), bk.C('Sueldos por pagar', 'Pas', sa=5000), bk.C('Gasto por depreciación de inmuebles', 'Gas', 1500),
          bk.C('Gasto por depreciación de maquinaria y equipo', 'Gas', 10000), bk.C('Costo de ventas', 'Gas', 960000)]


def sl():
    o = group('grp-cierre-c261', 'Ciclo 2026-1', 'PC4 2026-1, pregunta 3b (4.5 puntos): asientos de cierre de La Bica.')
    h, d = ws('La Bica', '', bk.BICA, sumas=True, ir=0.30, reserva=dict(cap=105000), dividendos=lambda u: round(u * 0.10, 2), check_id='tmp3')
    A = cierre(bk.BICA, d, ir_cta='Tributos por pagar')
    sol = (paso(1, 'Leer el enunciado') + lect('Del balance constructivo terminado (Solucionarios de «Balance constructivo»): ' + L('ma', 'IR 15,630') + ', ' + L('ve', 'utilidad neta 36,470') + ', ' + L('na', 'dividendos 3,647') + ', ' + L('mo', 'reserva legal 3,647') + ', resultados acumulados finales 29,176.') +
           paso(2, 'Impuesto a la renta (0.5 puntos)') + asiento(blocks(A, ['ir'])) +
           paso(3, 'Cierre de gastos (0.5 puntos)') + asiento(blocks(A, ['gastos'])) +
           paso(4, 'Cierre de ingresos (0.5 puntos)') + asiento(blocks(A, ['ingresos'])) +
           paso(5, 'Resultado, dividendos y reserva (0.75 cada uno)') + asiento(blocks(A, ['resultado', 'dividendos', 'reserva'])) +
           paso(6, 'Cierre de balance (0.75 puntos)') + asiento(blocks(A, ['balance'])) +
           '<p>El asiento suma 209&nbsp;775, igual que la columna del ESF de la hoja.</p>')
    o += art('sl-ci-1', '1', 'La Bica: asientos de cierre', 2,
             '<p>La empresa La Bica S.A. (fabricación de textos escolares). Tasa de impuesto a la renta 30 %; aplicar la reserva legal; dividendos en efectivo por pagar en 2026: 10 % de la utilidad del ejercicio. Se pide: realizar los asientos de cierre del año 2025 (el balance constructivo está en «Balance constructivo» › Solucionarios).</p>',
             sol, 'Utilidad neta S/&nbsp;36&nbsp;470; cierre de balance por S/&nbsp;209&nbsp;775.', kind='sl', chip='PC4 2026-1 · Preg. 3b', teo='t-ci-orden t-ci-res t-ci-dist t-ci-bal',
             extra_chip='<span class="chip bad">Error en el solucionario</span>',
             err='en el cierre de balance, «Reserva legal» y «Resultado acumulado» aparecen como «Pas»: son <b>Pn</b>.')
    o += group('grp-cierre-c260', 'Ciclo 2026-0 (verano)', 'PC4 2026-0, pregunta 2 (10 puntos): seis asientos a partir del balance constructivo de Marivi S.A.C., en un orden distinto al habitual.')
    h2, d2 = ws('Marivi S.A.C.', 'Balance constructivo al 31 de diciembre de 2025 (desde saldos ajustados) · en soles', MARIVI, ir=0.295, reserva=dict(cap=2000000, previa=5000), check_id='slci2')
    assert abs(d2['ir'] - 751512.5) < 0.01 and abs(d2['ra_fin'] - 2116388.75) < 0.01 and abs(d2['fin']['esd'] - 5199200) < 0.01, d2
    A2 = cierre(MARIVI, d2, ir_cta='Tributos por pagar')
    keys = ['ir', 'resultado', 'reserva', 'ingresos', 'gastos', 'balance']
    renum = []
    for i, k in enumerate(keys, 1):
        n, rows, g = A2[k]
        renum.append((str(i), rows, g))
    sol2 = (paso(1, 'Leer el enunciado') + lect('Se pide, en este orden: 1. ' + L('ma', 'impuesto a la renta') + '; 2. ' + L('mo', 'resultado del ejercicio') + '; 3. ' + L('mo', 'aumento de la reserva legal') + '; 4. cierre de ' + L('ve', 'ingresos') + '; 5. cierre de ' + L('ma', 'gastos') + '; 6. cuentas del ESF.') +
            paso(2, 'Los números de la hoja') + h2 +
            calc([('Utilidad antes de impuestos: 3&nbsp;600&nbsp;000 − 1&nbsp;052&nbsp;500', 2547500), ('IR: 29.5 % × 2&nbsp;547&nbsp;500', 751512.5), ('Utilidad neta', 1795987.5, 'sub'), ('Reserva legal: 10 % (tope 400&nbsp;000; hay 5&nbsp;000)', 179598.75), ('Resultados acumulados: 500&nbsp;000 + 1&nbsp;795&nbsp;987.50 − 179&nbsp;598.75', 2116388.75, 'tot')]) +
            paso(3, 'Los seis asientos, en el orden pedido') + '<p>El asiento 2 traslada la utilidad <b>antes</b> de cerrar ingresos y gastos (así lo pide el enunciado). Al final, Resultado del ejercicio igual queda en cero.</p>' + asiento(renum))
    o += art('sl-ci-2', '2', 'Marivi: seis asientos de cierre', 2,
             '<p>A partir del balance constructivo de la empresa Marivi S.A.C. (saldos ajustados de la tabla de abajo; IR 29.5 %), elaborar los siguientes asientos: 1. Registro del impuesto a la renta. 2. Registro del resultado del ejercicio. 3. Registro del aumento de la reserva legal. 4. Registro del cierre de las cuentas de ingreso. 5. Registro del cierre de las cuentas de gasto. 6. Registro de las cuentas del estado de situación financiera.</p>',
             sol2, 'IR S/&nbsp;751&nbsp;512.50; utilidad neta S/&nbsp;1&nbsp;795&nbsp;987.50; reserva S/&nbsp;179&nbsp;598.75; cierre de balance por S/&nbsp;5&nbsp;199&nbsp;200.',
             kind='sl', chip='PC4 2026-0 · Preg. 2', teo='t-ci-orden t-ci-bal')
    return o


INTER = '''  <div class="box"><h3>Para explorar</h3><p>Mira cómo el resultado del ejercicio recibe los ingresos y los gastos y queda en cero. Puedes probar cuanto quieras; aquí nada se califica.</p></div>

  <section class="iw" data-iw="ci-puente" id="iw-ci-puente">
    <h2 class="t-ve">1. La cuenta puente: resultado del ejercicio</h2>
    <p class="iw-lead">Cambia los ingresos, los gastos y la tasa de IR. La cuenta T de Resultado del ejercicio se llena con los cierres y su saldo pasa a resultados acumulados.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="ci-orden" id="iw-ci-orden">
    <h2 class="t-na">2. El orden del cierre</h2>
    <p class="iw-lead">Toca los asientos en el orden del curso. Si te equivocas, verás por qué ese paso va en otro lugar.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="ci-quiz" id="iw-ci-quiz">
    <h2>3. Práctica: ¿al debe o al haber en el cierre?</h2>
    <p class="iw-lead">Sale una cuenta con su saldo. Decide si en su asiento de cierre va al debe o al haber, y contra qué.</p>
    <div class="iw-body"></div>
  </section>
'''


def panels():
    return dict(teoria=TEORIA, ejercicios=ej(), ejemplos=ex_teo() + ex_sim(), solucionarios=sl(), interactivo=INTER,
                intro_ej='Asientos de cierre y reapertura a partir de las hojas de trabajo de los ejercicios de «Balance constructivo». Primero haz el balance constructivo; el cierre usa sus saldos ajustados.',
                errores=[])
