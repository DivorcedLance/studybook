"""Solucionarios largos de costos de ciclos anteriores (PC5 2024-1 y PC4 2023-2)."""
from lib import *
from costos import estado_costo, er_ind, r2


def sl_pc5_2024_1():
    ii = dict(mp=180000, pp=550000, pt=970000)
    iff = dict(mp=200000, pp=650000, pt=910000)
    compra, uso = 850000, 830000
    cifa = uso * 1.0
    mpi, mod, moi, adm = 180000, 450000, 195000, 120000
    luz, dep_p, dep_o, at, arb = 208500, 97800, 12000, 125000, 5000
    luz_p, at_p, arb_p = r2(luz * .95), r2(at * .9), r2(arb * .92)
    trasl, ventas = 2010000, 4500000
    cred = r2(ventas * .2)
    dpp = r2(cred * .05)
    cifr = mpi + moi + luz_p + dep_p + at_p + arb_p
    assert cifr == 787975 and ii['mp'] + compra - uso == iff['mp'] and ii['pp'] + uso + cifa + mod - trasl == iff['pp']
    cv = ii['pt'] + trasl - iff['pt']
    sobre = cifa - cifr
    assert (cv, sobre, cv - sobre) == (2070000, 42025, 2027975)
    A = asiento([
        ('02/05', [('Inventario de materia prima', 'act', compra)], [('Efectivo y equivalentes de efectivo', 'act', r2(compra * .4)), ('Cuentas por pagar comerciales', 'pas', r2(compra * .6))], 'Compra de MPD: 40 % contado y 60 % crédito.'),
        ('05/05', [('Inventario de productos en proceso', 'act', uso)], [('Inventario de materia prima', 'act', uso)], 'Envío de MPD a producción.'),
        ('05/05 ', [('Inventario de productos en proceso', 'act', cifa)], [('CIF aplicados', 'act-', cifa)], 'CIF aplicados: 100 % de la MPD consumida.'),
        ('10/05', [('Inventario de materia prima indirecta', 'act', mpi)], [('Efectivo y equivalentes de efectivo', 'act', mpi)], 'Compra de MPI al contado.'),
        ('12/05', [('Inventario de productos en proceso', 'act', mod), ('CIF reales', 'act', moi), ('Gasto de personal administrativo', 'gas', adm)], [('Remuneraciones por pagar', 'pas', mod + moi + adm)], 'Planilla de mayo.'),
        ('25/05', [('CIF reales', 'act', luz_p), ('Gasto de energía eléctrica', 'gas', r2(luz - luz_p))], [('Efectivo y equivalentes de efectivo', 'act', luz)], 'Luz pagada: 95 % planta y 5 % oficinas.'),
        ('26/05', [('CIF reales', 'act', dep_p), ('Gasto de depreciación', 'gas', dep_o)], [('Depreciación acumulada', 'act-', dep_p + dep_o)], 'Depreciación del mes.'),
        ('27/05', [('Inventario de productos terminados', 'act', trasl)], [('Inventario de productos en proceso', 'act', trasl)], 'Productos terminados al almacén.'),
        ('28/05', [('Cuentas por cobrar comerciales', 'act', ventas)], [('Ventas', 'ing', ventas)], 'Venta de productos terminados.'),
        ('28/05 ', [('Efectivo y equivalentes de efectivo', 'act', ventas - cred)], [('Cuentas por cobrar comerciales', 'act', ventas - cred)], 'Cobro del 80 % al contado.'),
        ('28/05  ', [('Costo de ventas', 'gas', cv)], [('Inventario de productos terminados', 'act', cv)], 'Costo de lo vendido: II PT + transferido − IF PT.'),
        ('29/05', [('CIF reales', 'act', at_p), ('Gasto de agua y teléfono', 'gas', r2(at - at_p))], [('Otras cuentas por pagar', 'pas', at)], 'Agua y teléfono: 90 % planta y 10 % oficinas, por pagar.'),
        ('30/05', [('CIF reales', 'act', arb_p), ('Gasto de tributos (arbitrios)', 'gas', r2(arb - arb_p))], [('Efectivo y equivalentes de efectivo', 'act', arb)], 'Arbitrios: 92 % planta y 8 % oficinas.'),
        ('31/05', [('CIF reales', 'act', mpi)], [('Inventario de materia prima indirecta', 'act', mpi)], 'Consumo de MPI.'),
        ('31/05 ', [('Cuentas por pagar comerciales', 'pas', r2(compra * .6))], [('Efectivo y equivalentes de efectivo', 'act', r2(compra * .6))], 'Pago de las compras de MPD al crédito.'),
        ('31/05  ', [('Efectivo y equivalentes de efectivo', 'act', cred - dpp), ('Descuento por pronto pago concedido', 'gas', dpp)], [('Cuentas por cobrar comerciales', 'act', cred)], 'Cobro del crédito dentro de los 15 días: 5 % de descuento.'),
        ('31/05   ', [('CIF aplicados', 'act-', cifa)], [('CIF reales', 'act', cifr), ('CIF sobreaplicado', 'act-', sobre)], 'Cierre de los CIF.'),
        ('31/05    ', [('CIF sobreaplicado', 'act-', sobre)], [('Costo de ventas', 'gas', sobre)], 'Ajuste de la sobreaplicación contra el costo de ventas.')])
    cifrows = [('MPI consumida', mpi), ('Mano de obra indirecta', moi), ('Luz (95 %)', luz_p), ('Depreciación de equipos de planta', dep_p), ('Agua y teléfono (90 %)', at_p), ('Arbitrios (92 %)', arb_p)]
    est, r = estado_costo('UP Silver Stone S.A.C.', 'Estado de costo de productos terminados y vendidos · mayo de 2024 · en soles (formato de la plantilla, con CIF reales)',
                          dict(iimp=ii['mp'], compras=compra, ifmp=iff['mp'], mod=mod, cif=cifr, iipp=ii['pp'], ifpp=iff['pp'], iipt=ii['pt'], ifpt=iff['pt']), cif_rows=cifrows,
                          cmp=('Comprobación: costo de ventas del mayor, %s − sobreaplicación %s' % (f(cv), f(sobre)), cv - sobre))
    assert r['cptv'] == cv - sobre
    enun = ('La minera <b>UP Silver Stone S.A.C.</b> usa sistema permanente. Inventarios al 01/05/2024: MPD 180 000, PP 550 000, PT 970 000; al 31/05/2024: MPD 200 000, PP 650 000, PT 910 000. Mayo de 2024:'
            '<br>02/05 compra de MPD por S/ 850 000 (40 % contado, 60 % crédito). 05/05 se envía a producción S/ 830 000 de MPD; el CIF aplicado es el 100 % del material directo consumido. 10/05 compra al contado de MPI por S/ 180 000. '
            '12/05 planilla: MOD 450 000, MOI 195 000, sueldos de oficina 120 000. 25/05 se paga la luz, S/ 208 500 (95 % planta, 5 % oficinas). 26/05 depreciación: equipos de planta 97 800, muebles de oficina 12 000. '
            '27/05 se transfieren productos terminados por S/ 2 010 000. 28/05 ventas por S/ 4 500 000: 80 % contado y el resto al crédito (5/15, n/30). 29/05 agua y teléfono S/ 125 000, se pagan en junio (90 % planta, 10 % oficinas). '
            '30/05 arbitrios S/ 5 000, pagados (92 % planta, 8 % oficinas). 31/05 consumo de MPI S/ 180 000; se cancelan las compras de materiales directos; el cliente cancela el saldo de las ventas al crédito.'
            '<br>Se pide: a) asientos y ajustes (7.5 pts); b) estado de costo de productos terminados y vendidos (2.5 pts). Ajustar el CIF sub o sobreaplicado contra el costo de ventas.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'CIF aplicado = 100 % del material directo consumido') + '; ' + u('ve', 'MPI, MOI, 95 % de luz, depreciación de planta, 90 % de agua y teléfono y 92 % de arbitrios') + ' son CIF reales; '
             + u('ma', 'sueldos de oficina y la parte de oficinas') + ' son gastos; ' + u('ve', 'venta al crédito (5/15, n/30)') + ' cobrada el 31/05, dentro de los 15 días: hay ' + u('ma', 'descuento por pronto pago concedido') + '.'),
        paso(2, 'CIF'),
        math('\\text{CIF aplicados}=%s\\qquad\\text{CIF reales}=180\\,000+195\\,000+198\\,075+97\\,800+112\\,500+4\\,600=%s' % (fx(cifa), fx(cifr))),
        math('%s-%s=%s\\ \\text{(sobreaplicado)}' % (fx(cifa), fx(cifr), fx(sobre))),
        paso(3, 'Asientos'),
        A,
        p('Descuento concedido: 5 %% × %s = %s; según el criterio del curso va a una cuenta de gasto y en el estado de resultados resta de las ventas brutas.' % (f(cred), f(dpp))),
        paso(4, 'Estado de costo'),
        est,
        p('El CPTV que sale con CIF reales (%s) ya es el costo de ventas ajustado: %s − %s.' % (f(r['cptv']), f(cv), f(sobre))),
    ])
    return article('sl', 'sl-co-0', 0, 'Empresa minera: asientos con descuento concedido y estado de costo', 3, enun, sol,
                   'CIF aplicados S/ %s, reales S/ %s, sobreaplicación S/ %s; costo de ventas ajustado S/ %s.' % (f(cifa), f(cifr), f(sobre), f(cv - sobre)),
                   chip='ok', src='PC5 2024-1 · Preg. 1', teo='t-co-asientos t-co-cif t-co-estado',
                   err='<b>En el solucionario:</b> correcto. Solo registra la venta al contado directo en Efectivo (el criterio del curso pasa por cuentas por cobrar) y el mayor de MPD dice «uso en Mayo 24».')


def sl_pc4_2023_2():
    ii = dict(mp=220000, pp=330000, pt=450000)
    iff = dict(mp=60000, pp=80000, pt=90000)
    compra, sumi = 500000, 5000
    uso = ii['mp'] + compra - iff['mp']
    cifa = r2(.8 * uso)
    mpi, mod, moi, adm, alq, dep_p, dep_o, lat = 95000, 280000, 120000, 200000, 10000, 60000, 5000, 250000
    lat_p = r2(lat * .9)
    cifr = mpi + moi + alq + dep_p + lat_p
    trasl = ii['pp'] + uso + cifa + mod - iff['pp']
    cv = ii['pt'] + trasl - iff['pt']
    sobre = cifa - cifr
    ventas = 3200000
    assert (uso, cifa, cifr, trasl, cv, sobre) == (660000, 528000, 510000, 1718000, 2078000, 18000)
    A = asiento([
        ('01/10', [('Inventario de materia prima', 'act', compra), ('Suministros diversos', 'act', sumi)], [('Cuentas por pagar comerciales', 'pas', compra + sumi)], 'Compra al crédito de MPD y de suministros de oficina.'),
        ('a', [('Inventario de productos en proceso', 'act', uso)], [('Inventario de materia prima', 'act', uso)], 'Consumo de MPD: 220 000 + 500 000 − 60 000.'),
        ('02/10', [('Inventario de productos en proceso', 'act', cifa)], [('CIF aplicados', 'act-', cifa)], 'CIF aplicados: 80 % de la MPD consumida.'),
        ('04/10', [('Inventario de materia prima indirecta', 'act', mpi)], [('Efectivo y equivalentes de efectivo', 'act', mpi)], 'Compra de MPI al contado.'),
        ('04/10 ', [('CIF reales', 'act', mpi)], [('Inventario de materia prima indirecta', 'act', mpi)], 'Consumo de MPI.'),
        ('05/10', [('Inventario de productos en proceso', 'act', mod), ('CIF reales', 'act', moi), ('Gasto de personal administrativo', 'gas', adm)], [('Remuneraciones por pagar', 'pas', mod + moi + adm)], 'Planilla de octubre.'),
        ('11/10', [('CIF reales', 'act', alq)], [('Efectivo y equivalentes de efectivo', 'act', alq)], 'Alquiler de la chancadora (planta), pagado con cheque.'),
        ('20/10', [('CIF reales', 'act', dep_p), ('Gasto de depreciación', 'gas', dep_o)], [('Depreciación acumulada', 'act-', dep_p + dep_o)], 'Depreciación del mes.'),
        ('29/10', [('CIF reales', 'act', lat_p), ('Gasto de luz, agua y teléfono', 'gas', lat - lat_p)], [('Otras cuentas por pagar', 'pas', lat)], 'L/A/T: 90 % planta y 10 % oficinas, por pagar.'),
        ('b', [('Inventario de productos terminados', 'act', trasl)], [('Inventario de productos en proceso', 'act', trasl)], 'Productos terminados (se despeja con el IF de PP).'),
        ('31/10', [('Cuentas por cobrar comerciales', 'act', ventas)], [('Ventas', 'ing', ventas)], 'Venta de concentrado.'),
        ('31/10 ', [('Efectivo y equivalentes de efectivo', 'act', r2(ventas * .6))], [('Cuentas por cobrar comerciales', 'act', r2(ventas * .6))], 'Cobro del 60 % al contado.'),
        ('c', [('Costo de ventas', 'gas', cv)], [('Inventario de productos terminados', 'act', cv)], 'Costo de lo vendido (se despeja con el IF de PT).'),
        ('d', [('CIF aplicados', 'act-', cifa)], [('CIF reales', 'act', cifr), ('CIF sobreaplicado', 'act-', sobre)], 'Cierre de los CIF.'),
        ('e', [('CIF sobreaplicado', 'act-', sobre)], [('Costo de ventas', 'gas', sobre)], 'Ajuste de la sobreaplicación contra el costo de ventas.')])
    est, r = estado_costo('Golden UP S.A.C.', 'Estado de costo de productos terminados y vendidos · octubre de 2023 · en soles (con CIF aplicados y ajuste)',
                          dict(iimp=ii['mp'], compras=compra, ifmp=iff['mp'], mod=mod, cif=cifa, iipp=ii['pp'], ifpp=iff['pp'], iipt=ii['pt'], ifpt=iff['pt']), ajuste=-sobre,
                          cmp=('Comprobación: costo de ventas con CIF reales (CPT 1 700 000)', 450000 + ii['pp'] + uso + cifr + mod - iff['pp'] - iff['pt']))
    gop = adm + dep_o + (lat - lat_p)
    er, e = er_ind('Golden UP S.A.C.', 'Estado de resultados · octubre de 2023 · en soles', ventas, r['cva'], gop, 0, 0.295, ajuste=-sobre, cv0=r['cptv'])
    assert r['cva'] == 2060000 and e['un'] == 641550
    enun = ('<b>Golden UP S.A.C.</b> transforma mineral en concentrado de plomo (sistema permanente). Inventarios al 01/10: MPD 220 000, PP 330 000, PT 450 000; al 31/10: MPD 60 000, PP 80 000, PT 90 000. Octubre de 2023:'
            '<br>01/10 compra al crédito de S/ 500 000 de MPD y S/ 5 000 de suministros de oficina (15 % de descuento si paga en 15 días, 10 % en 30 días). 02/10 el CIF aplicado es el 80 % del material directo consumido. '
            '04/10 compra al contado de MPI por S/ 95 000, consumida en el mes. 05/10 planilla: MOD 280 000, MOI 120 000, sueldos de oficina 200 000. 11/10 se paga con cheque el arrendamiento de la chancadora, S/ 10 000. '
            '20/10 depreciación: planta 60 000, muebles de oficina 5 000. 29/10 L/A/T S/ 250 000, se pagan en noviembre (90 % planta, 10 % oficinas). 31/10 ventas por S/ 3 200 000: 60 % contado y el resto al crédito (10 % de descuento en 15 días).'
            '<br>Se pide: a) asientos (5.2 pts); b) estado de costo de productos terminados y vendidos (1.4 pts); c) estado de resultados de octubre con IR de 29.5 % (1.4 pts). Ajustar el CIF sub o sobreaplicado contra el costo de ventas.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('No dan el consumo de MPD ni lo transferido: se ' + u('az', 'despejan con los inventarios finales') + '. ' + u('ve', 'CIF aplicado = 80 % de la MPD consumida') + '. Los descuentos por pronto pago todavía no ocurren (no hay pagos ni cobros del crédito en octubre). '
             + u('ve', 'Arrendamiento de la chancadora') + ' es de planta: CIF.'),
        paso(2, 'Despejar con las cuentas de inventario'),
        math('\\text{MPD}=220\\,000+500\\,000-60\\,000=%s\\qquad\\text{CIF aplicados}=0.8\\times%s=%s' % (fx(uso), fx(uso), fx(cifa))),
        math('\\text{a PT}=330\\,000+%s+%s+280\\,000-80\\,000=%s\\qquad\\text{CV}=450\\,000+%s-90\\,000=%s' % (fx(uso), fx(cifa), fx(trasl), fx(trasl), fx(cv))),
        math('\\text{CIF reales}=95\\,000+120\\,000+10\\,000+60\\,000+225\\,000=%s\\ \\Rightarrow\\ \\text{sobreaplicado }%s' % (fx(cifr), fx(sobre))),
        paso(3, 'Asientos'),
        A,
        paso(4, 'Estado de costo'),
        est,
        paso(5, 'Estado de resultados'),
        er,
    ])
    err = ('<b>En el solucionario:</b> las cifras son correctas (costo de ventas ajustado 2 060 000, utilidad neta 641 550), pero el mayor rotula la diferencia como «CIF subaplicado» cuando es <b>sobreaplicado</b> (aplicados 528 000 &gt; reales 510 000), como sí dice su asiento 13. '
           'También registra la venta al contado directo en Efectivo.')
    return article('sl', 'sl-co-0', 0, 'Planta concentradora: despejar consumos, asientos, estado de costo y de resultados', 3, enun, sol,
                   'MPD consumida S/ %s; transferido a PT S/ %s; sobreaplicación S/ %s; costo de ventas ajustado S/ %s; utilidad neta S/ %s.' % (f(uso), f(trasl), f(sobre), f(r['cva']), f(e['un'])),
                   chip='bad', src='PC4 2023-2 · Preg. 1', teo='t-co-asientos t-co-cif t-co-estado t-co-er', err=err)


def co4(kind='', id='co4', num=4, d=None, title='Salchicha de Huacho S.A.: un mes completo con depreciación y seguros'):
    """Ejercicio 4 de costos (semana 13)."""
    D = dict(ii_carne=100000, ii_esp=15000, ii_mpi=10000, iipp=8000, iipt=12000, c_carne=12000, c_mpi=5000, seg=12000, segp=.6, dev=1000,
             u_carne=30000, u_esp=5000, tasa=.5, u_mpi=300, alq=5000, alqp=.9, maq_n=30000, vida=10, c_esp=30000, lat=5000, latp=.8, term=8000,
             vta=100000, ifpt=2000, gg=2000, sec=1500, sup=1000, obr=5, sobr=700, vig=500, lim=400, maq=60000, tmaq=.2, mueb=21000, tmueb=.1)
    if d:
        D.update(d)
    cifa = r2(D['tasa'] * D['u_carne'])
    seg_m = r2(D['seg'] / 12)
    seg_p = r2(seg_m * D['segp'])
    alq_p, lat_p = r2(D['alq'] * D['alqp']), r2(D['lat'] * D['latp'])
    mod = D['obr'] * D['sobr']
    moi = D['sup'] + D['vig'] + D['lim']
    adm = D['gg'] + D['sec']
    pag = D['gg'] + D['sec'] + D['vig']
    dep_v = r2(D['maq'] * D['tmaq'] / 12)
    dep_n = r2(D['maq_n'] / D['vida'] / 12 / 2)
    dep_mu = r2(D['mueb'] * D['tmueb'] / 12)
    cifr = r2(D['u_mpi'] + alq_p + lat_p + moi + dep_v + dep_n + seg_p)
    mpu = D['u_carne'] + D['u_esp']
    pp = D['iipp'] + mpu + cifa + mod - D['term']
    cv = D['iipt'] + D['term'] - D['ifpt']
    pt = D['ifpt']
    dif = r2(cifa - cifr)
    sobre = dif > 0
    tot = pp + pt + cv
    ppr, ptr = r2(abs(dif) * pp / tot), r2(abs(dif) * pt / tot)
    cvr = r2(abs(dif) - ppr - ptr)
    s = -1 if sobre else 1
    nm, ne = ('CIF sobreaplicado', 'act-') if sobre else ('CIF subaplicado', 'act')
    E = [
        ('02/08', [('Inventario de materia prima directa', 'act', D['c_carne']), ('Inventario de materia prima indirecta', 'act', D['c_mpi'])], [('Efectivo y equivalentes de efectivo', 'act', D['c_carne']), ('Cuentas por pagar comerciales', 'pas', D['c_mpi'])], 'Compra de carne al contado y de materiales indirectos al crédito.'),
        ('03/08', [('Seguros pagados por adelantado', 'act', D['seg'])], [('Efectivo y equivalentes de efectivo', 'act', D['seg'])], 'Póliza de seguro por un año.'),
        ('07/08', [('Anticipos a proveedores', 'act', D['dev'])], [('Inventario de materia prima directa', 'act', D['dev'])], 'Devolución de carne: queda como saldo a favor.'),
        ('08/08', [('Inventario de productos en proceso', 'act', mpu)], [('Inventario de materia prima directa', 'act', mpu)], 'Envío a producción de carne y especias.'),
        ('09/08', [('Inventario de productos en proceso', 'act', cifa)], [('CIF aplicados', 'act-', cifa)], 'CIF aplicados: %s %% de la carne utilizada.' % f(D['tasa'] * 100)),
        ('09/08 ', [('CIF reales', 'act', D['u_mpi'])], [('Inventario de materia prima indirecta', 'act', D['u_mpi'])], 'Envío de materiales indirectos a producción.'),
        ('12/08', [('CIF reales', 'act', alq_p), ('Gasto de alquiler', 'gas', r2(D['alq'] - alq_p))], [('Efectivo y equivalentes de efectivo', 'act', D['alq'])], 'Alquiler del mes: %s %% fábrica.' % f(D['alqp'] * 100)),
        ('15/08', [('Maquinaria y equipo', 'act', D['maq_n'])], [('Efectivo y equivalentes de efectivo', 'act', D['maq_n'])], 'Compra de maquinaria al contado.'),
        ('18/08', [('Inventario de materia prima directa', 'act', D['c_esp'])], [('Efectivo y equivalentes de efectivo', 'act', D['c_esp'] / 2), ('Cuentas por pagar comerciales', 'pas', D['c_esp'] / 2)], 'Compra de especias: 50 % al contado.'),
        ('29/08', [('CIF reales', 'act', lat_p), ('Gasto de luz, agua y teléfono', 'gas', r2(D['lat'] - lat_p))], [('Efectivo y equivalentes de efectivo', 'act', D['lat'])], 'Luz, agua y teléfono: %s %% producción.' % f(D['latp'] * 100)),
        ('30/08', [('Inventario de productos terminados', 'act', D['term'])], [('Inventario de productos en proceso', 'act', D['term'])], 'Productos terminados.'),
        ('31/08', [('Cuentas por cobrar comerciales', 'act', D['vta'])], [('Ventas', 'ing', D['vta'])], 'Venta al supermercado.'),
        ('31/08 ', [('Efectivo y equivalentes de efectivo', 'act', r2(D['vta'] * .4))], [('Cuentas por cobrar comerciales', 'act', r2(D['vta'] * .4))], 'Cobro del 40 % al contado.'),
        ('31/08  ', [('Costo de ventas', 'gas', cv)], [('Inventario de productos terminados', 'act', cv)], 'Costo de lo vendido: II PT + terminado − IF PT.'),
        ('31/08   ', [('Inventario de productos en proceso', 'act', mod), ('CIF reales', 'act', moi), ('Gasto de personal administrativo', 'gas', adm)], [('Efectivo y equivalentes de efectivo', 'act', pag), ('Remuneraciones por pagar', 'pas', mod + moi + adm - pag)], 'Sueldos del mes: obreros (MOD), supervisor, vigilante y limpieza (MOI), gerente y secretaria (gasto).'),
        ('31/08    ', [('CIF reales', 'act', r2(dep_v + dep_n)), ('Gasto de depreciación', 'gas', dep_mu)], [('Depreciación acumulada', 'act-', r2(dep_v + dep_n + dep_mu))], 'Depreciación del mes.'),
        ('31/08     ', [('CIF reales', 'act', seg_p), ('Gasto de seguros', 'gas', r2(seg_m - seg_p))], [('Seguros pagados por adelantado', 'act', seg_m)], 'Seguro devengado del mes: %s %% fábrica.' % f(D['segp'] * 100))]
    if sobre:
        E.append(('q1', [('CIF aplicados', 'act-', cifa)], [('CIF reales', 'act', cifr), (nm, ne, dif)], 'Cierre de los CIF.'))
        E.append(('q2', [(nm, ne, dif)], [('Inventario de productos en proceso', 'act', ppr), ('Inventario de productos terminados', 'act', ptr), ('Costo de ventas', 'gas', cvr)], 'Prorrateo de la sobreaplicación.'))
    else:
        E.append(('q1', [('CIF aplicados', 'act-', cifa), (nm, ne, -dif)], [('CIF reales', 'act', cifr)], 'Cierre de los CIF.'))
        E.append(('q2', [('Inventario de productos en proceso', 'act', ppr), ('Inventario de productos terminados', 'act', ptr), ('Costo de ventas', 'gas', cvr)], [(nm, ne, -dif)], 'Prorrateo de la subaplicación.'))
    A = asiento(E)
    ifpp_a, ifpt_a, cva = r2(pp + s * ppr), r2(pt + s * ptr), r2(cv + s * cvr)
    est, r = estado_costo('Salchicha de Huacho S.A.', 'Estado de costo de productos terminados y vendidos · agosto de 2020 · en soles (CIF reales e inventarios finales ajustados)',
                          dict(iimp=D['ii_carne'] + D['ii_esp'], compras=D['c_carne'] + D['c_esp'], dev=D['dev'], ifmp=D['ii_carne'] + D['ii_esp'] + D['c_carne'] + D['c_esp'] - D['dev'] - mpu,
                               mod=mod, cif=cifr, iipp=D['iipp'], ifpp=ifpp_a, iipt=D['iipt'], ifpt=ifpt_a))
    assert abs(r['cptv'] - cva) < 0.02, (r['cptv'], cva)
    enun = ('Salchicha de Huacho S.A. produce salchichas. Saldos al 01/08/2020: MPD carne de cerdo %s, MPD especias %s, materiales indirectos %s, productos en proceso %s, productos terminados %s. Agosto de 2020:<br>'
            '02/08 compra al contado de carne por S/ %s y al crédito de materiales indirectos por S/ %s. 03/08 se contrata un seguro por S/ %s (40 %% oficinas, 60 %% fábrica) con vigencia de un año. '
            '07/08 se devuelve carne por S/ %s, que queda como saldo a favor para la siguiente compra. 08/08 se envía a producción carne por S/ %s y especias por S/ %s. 09/08 el CIF aplicado es el %s %% de la carne utilizada; se envían a producción materiales indirectos por S/ %s. '
            '12/08 se paga el alquiler mensual, S/ %s (10 %% oficinas, 90 %% fábrica). 15/08 se compra al contado una máquina por S/ %s, vida útil %s años. 18/08 compra de especias por S/ %s: 50 %% al contado. '
            '29/08 se paga luz, agua y teléfono, S/ %s (20 %% administración, 80 %% producción). 30/08 se terminan salchichas por S/ %s. 31/08 venta por S/ %s: 40 %% al contado y 60 %% al crédito; el IF de PT es S/ %s. '
            'Sueldos del mes: gerente general %s y secretaria %s (pagados); supervisor de planta %s (por pagar); %s obreros de %s c/u (por pagar); vigilante de la fábrica %s (pagado); limpieza de la fábrica %s (por pagar). '
            'Activos fijos: maquinaria de planta S/ %s (20 %% anual; no incluye la máquina del 15/08) y muebles de oficina S/ %s (10 %% anual). '
            'Registre los asientos de agosto, ajuste los CIF prorrateando la diferencia entre PP, PT y costo de ventas, y elabore el estado de costo.'
            % tuple(f(x) for x in [D['ii_carne'], D['ii_esp'], D['ii_mpi'], D['iipp'], D['iipt'], D['c_carne'], D['c_mpi'], D['seg'], D['dev'], D['u_carne'], D['u_esp'], D['tasa'] * 100, D['u_mpi'],
                                   D['alq'], D['maq_n'], D['vida'], D['c_esp'], D['lat'], D['term'], D['vta'], D['ifpt'], D['gg'], D['sec'], D['sup'], D['obr'], D['sobr'], D['vig'], D['lim'], D['maq'], D['mueb']]))
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'CIF aplicado = ' + f(D['tasa'] * 100) + ' % de la carne') + ' (solo la carne, no las especias). El ' + u('az', 'seguro') + ' se paga por un año: es un activo que se devenga mes a mes. '
             + u('mo', 'Obreros') + ' = MOD; ' + u('ve', 'supervisor, vigilante y limpieza de la fábrica') + ' = MOI; ' + u('ma', 'gerente y secretaria') + ' = gasto. La ' + u('az', 'máquina nueva') + ' se deprecia desde el 15/08 (medio mes).'),
        paso(2, 'Cálculos previos'),
        math('\\text{CIF aplicados}=%s\\times%s=%s\\qquad\\text{seguro del mes}=\\frac{%s}{12}=%s\\ \\text{(fábrica }%s)' % (f(D['tasa']), fx(D['u_carne']), fx(cifa), fx(D['seg']), fx(seg_m), fx(seg_p))),
        math('\\text{Dep. maquinaria}=\\frac{%s\\times%s}{12}=%s\\qquad\\text{máquina nueva}=\\frac{%s}{%s\\times12}\\times\\frac12=%s\\qquad\\text{muebles}=\\frac{%s\\times%s}{12}=%s' % (fx(D['maq']), f(D['tmaq']), fx(dep_v), fx(D['maq_n']), D['vida'], fx(dep_n), fx(D['mueb']), f(D['tmueb']), fx(dep_mu))),
        paso(3, 'Asientos'),
        A,
        paso(4, 'Diferencia y prorrateo'),
        math('\\text{CIF reales}=%s+%s+%s+%s+%s+%s=%s' % (fx(D['u_mpi']), fx(alq_p), fx(lat_p), fx(moi), fx(r2(dep_v + dep_n)), fx(seg_p), fx(cifr))),
        math('%s-%s=%s\\ \\text{(%s)}' % (fx(cifa), fx(cifr), fx(abs(dif)), 'sobreaplicado' if sobre else 'subaplicado')),
        tabla(['Cuenta', 'Saldo', '%', 'Ajuste', 'Saldo ajustado'], [
            ['Productos en proceso', pp, pct(pp / tot), ppr, ifpp_a], ['Productos terminados', pt, pct(pt / tot), ptr, ifpt_a], ['Costo de ventas', cv, pct(cv / tot), cvr, cva], ['Total', tot, '100 %', abs(dif), r2(tot + s * abs(dif))]], num_cols=(1, 2, 3, 4)),
        paso(5, 'Estado de costo'),
        est,
    ])
    resp = 'CIF aplicados S/ %s, reales S/ %s: %s de S/ %s. Costo de ventas ajustado S/ %s; IF de PP ajustado S/ %s.' % (f(cifa), f(cifr), 'sobreaplicación' if sobre else 'subaplicación', f(abs(dif)), f(cva), f(ifpp_a))
    if kind == '':
        err = ('<b>En el solucionario:</b> la depreciación no usa los datos del enunciado: toma la maquinaria antigua como 50 000 (el enunciado dice 60 000: 1 000 al mes), deprecia la máquina nueva al 20 %% anual y por el mes completo (500), '
               'aunque el enunciado da una vida útil de 10 años y se compró el 15/08 (125 por medio mes), y deprecia los muebles sobre 45 000 (375) en lugar de 21 000 (175). Por eso sus CIF reales son 12 633.33 y su sobreaplicación 2 366.67; '
               'con los datos del enunciado son %s y %s. El resto de asientos está bien; la venta al contado va directo a Efectivo.' % (f(cifr), f(abs(dif))))
        return article('', id, num, title, 3, enun, sol, resp, chip='bad', teo='t-co-asientos t-co-cif t-co-estado', goto='ex-co4-1', err=err)
    return article(kind, id, num, title, 3, enun, sol, resp, teo='t-co-asientos t-co-cif t-co-estado', goto='co4', goto_label='Parecido al ejercicio 4 ↑')
