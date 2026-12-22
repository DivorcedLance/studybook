from lib import *

def S(n, title, d, src, teo, enun, sol, resp, err=''):
    return article('ej sl', 'sl-pn-%d' % n, head(n, title, d, '<span class="chip src">%s</span>' % src, teo), enun, sol, resp, err)

def mc(opts, ok):
    return '<ol type="a">' + ''.join('<li>%s</li>' % o for o in opts) + '</ol>'

def s1():
    cap0, rl0, ra0 = 840000, 84000, 620000
    un, capz, ap, div = 150000, 120000, 250000, 65000
    est = 0.08 * un; capf = cap0 + capz + ap
    rl, tope, esp, diez = reserva(un, capf, rl0); assert (rl, est) == (15000, 12000)
    tab, fin, tot = ecpn('Cañete S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Reserva estatutaria', 'Resultados acumulados'], [cap0, rl0, 0, ra0],
        [('Utilidad neta', {3: un}), ('Capitalización de utilidades', {0: capz, 3: -capz}), ('Aporte de capital en inmuebles', {0: ap}), ('Reparto de dividendos', {3: -div}),
         ('Reserva legal del periodo', {1: rl, 3: -rl}), ('Reserva estatutaria (8 % de la UN)', {2: est, 3: -est})],
        extra=('Comprobación: inicial + UN + aporte − dividendos', cap0 + rl0 + ra0 + un + ap - div))
    assert fin == [1210000, 99000, 12000, 558000] and tot == 1879000
    enun = ('Cañete S.A.C. muestra los siguientes saldos al 01 de enero del 2025: capital social S/&nbsp;840&nbsp;000; reserva legal S/&nbsp;84&nbsp;000; resultados acumulados S/&nbsp;620&nbsp;000. Información adicional: '
            '<ul><li>La utilidad neta del año 2025 fue de S/&nbsp;150&nbsp;000.</li><li>Se capitalizaron utilidades por S/&nbsp;120&nbsp;000.</li><li>Los accionistas aportaron capital con inmuebles por S/&nbsp;250&nbsp;000.</li>'
            '<li>El 31 de diciembre del 2025 se repartieron dividendos por S/&nbsp;65&nbsp;000.</li><li>La empresa decidió crear una reserva estatutaria del 8&nbsp;% de la utilidad neta del año 2025.</li></ul>Se pide: elaborar el Estado de Cambios en el Patrimonio Neto por el año 2025 (5 puntos).')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Utilidad neta S/ 150 000</span>; <span class="u u-mo">capitalizaron utilidades S/ 120 000</span>; <span class="u u-mo">aportaron capital</span> con <span class="u u-az">inmuebles</span> por S/ 250 000; <span class="u u-mo">dividendos S/ 65 000</span>; <span class="u u-mo">reserva estatutaria del 8 % de la utilidad neta</span>.</div>',
        '      <p>La trampa: el enunciado no habla de reserva legal, pero el solucionario la registra (y le da 1 punto). Con utilidad, siempre se constituye.</p>',
        paso(2, 'Reservas'),
        '      <div class="math">\\[\\text{estatutaria}=8\\%\\times150\\,000=12\\,000\\]</div>',
        '      <div class="math">\\[\\text{capital al cierre}=840\\,000+120\\,000+250\\,000=1\\,210\\,000\\qquad\\text{tope}=242\\,000\\qquad\\text{espacio}=158\\,000\\]</div>',
        '      <div class="math">\\[\\text{legal}=10\\%\\times150\\,000=\\am{15\\,000}\\]</div>',
        paso(3, 'ECPN'), '      ' + tab,
        '      <p>Puntaje del solucionario: encabezado 0.5, saldo inicial 0.5, utilidad neta 0.5, capitalización 1, aporte 0.5, dividendos 0.5, reserva legal 1, reserva estatutaria 0.5.</p>'])
    return S(1, 'Cañete: aporte en inmuebles, capitalización y dos reservas', 2, 'PC2 2026-1 · Preg. 3 (5 ptos)', 't-pn-ecpn t-pn-reservas t-pn-aportes', enun, sol,
             'Saldos finales: capital S/&nbsp;1&nbsp;210&nbsp;000; reserva legal S/&nbsp;99&nbsp;000; reserva estatutaria S/&nbsp;12&nbsp;000; resultados acumulados S/&nbsp;558&nbsp;000; patrimonio S/&nbsp;1&nbsp;879&nbsp;000.')

def s2():
    cap0, rl0, ra0 = 800000, 50000, 360000
    un, ap, div, capz = 100000, 80000, 30000, 10000
    capf = cap0 + ap + capz; rl, tope, esp, diez = reserva(un, capf, rl0); assert (rl, tope) == (10000, 178000)
    tab, fin, tot = ecpn('Retailers Peruanos S.A.C.', 'del 01 de enero al 31 de diciembre de 2026', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Resultado del ejercicio', {2: un}), ('Aporte de socios', {0: ap}), ('Declaración de dividendos', {2: -div}), ('Capitalización de utilidades', {0: capz, 2: -capz}),
         ('Reserva legal', {1: rl, 2: -rl})], extra=('Comprobación: inicial + UN + aporte − dividendos', cap0 + rl0 + ra0 + un + ap - div))
    assert fin == [890000, 60000, 410000] and tot == 1360000
    enun = ('La empresa Retailers Peruanos S.A.C. se dedica a la comercialización de neumáticos para automóviles. Saldos finales al 31.12.25: capital social S/&nbsp;800&nbsp;000; reserva legal S/&nbsp;50&nbsp;000; resultados acumulados S/&nbsp;360&nbsp;000. '
            'Durante el ejercicio 2026: el resultado del ejercicio ascendió a S/&nbsp;100&nbsp;000; se suscitó un aporte de socios de S/&nbsp;80&nbsp;000; se declararon dividendos por S/&nbsp;30&nbsp;000; se capitalizaron utilidades por S/&nbsp;10&nbsp;000. '
            'Se solicita: elaborar el Estado de Cambios en el Patrimonio Neto al 31 de diciembre de 2026, debidamente clasificado (2.25 puntos).')
    sol = '\n'.join([paso(1, 'Reserva legal'),
        '      <div class="math">\\[\\text{capital al cierre}=800\\,000+80\\,000+10\\,000=\\mo{890\\,000}\\qquad\\text{tope}=178\\,000\\]</div>',
        '      <div class="math">\\[\\text{espacio}=178\\,000-50\\,000=128\\,000\\qquad10\\%\\times100\\,000=\\am{10\\,000}\\]</div>',
        '      <p>El solucionario calcula el tope con el capital al cierre (890&nbsp;000), igual que aquí.</p>',
        paso(2, 'ECPN'), '      ' + tab,
        '      <p>Puntaje: encabezado 0.25, saldos iniciales 0.25, resultado 0.25, aporte 0.25, dividendos 0.25, capitalización 0.5 y reserva legal 0.5.</p>'])
    return S(2, 'Retailers Peruanos: el ECPN básico', 1, 'PC2 2026-0 · Preg. 2 (2.25 ptos)', 't-pn-ecpn t-pn-reservas', enun, sol,
             'Saldos finales: capital S/&nbsp;890&nbsp;000; reserva legal S/&nbsp;60&nbsp;000; resultados acumulados S/&nbsp;410&nbsp;000; total S/&nbsp;1&nbsp;360&nbsp;000.')

def s3():
    cap, pn0 = 120000, 173000; ra0 = pn0 - cap
    ventas, cv = 280000, 165000; sue, lat, dep = 12 * 4000, 12 * 700, 60000 / 5
    uai = ventas - cv - sue - lat - dep; ir = r2(0.295 * uai); un = r2(uai - ir)
    assert (uai, ir, un) == (46600, 13747, 32853)
    rl, tope, esp, diez = reserva(un, cap, 0); assert rl == 3285.3
    tab, fin, tot = ecpn('NutriVida S.A.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap, 0, ra0],
        [('Utilidad neta', {2: un}), ('Reserva legal 10 %', {1: rl, 2: -rl})], extra=('Comprobación: inicial + UN', pn0 + un))
    assert tot == 205853
    er = estado('NutriVida S.A.', 'Estado de resultados 2025 (resumen) · en soles', [('row', 'Ventas', ventas, 'c-ing'), ('row', 'Costo de ventas', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ventas - cv),
        ('row', 'Gasto por sueldos (4 000 × 12)', -sue, 'c-gas'), ('row', 'Gasto de luz, agua y teléfono (700 × 12)', -lat, 'c-gas'), ('row', 'Gasto por depreciación (60 000 ÷ 5)', -dep, 'c-gas'),
        ('sub', 'Utilidad antes de impuesto a la renta', uai), ('row', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)])
    enun = ('NutriVida S.A. comercializa barras energéticas e inició operaciones el 01/01/2024. Saldos al 31/12/2024: efectivo S/&nbsp;48&nbsp;000; cuentas por cobrar S/&nbsp;32&nbsp;000; mercadería S/&nbsp;45&nbsp;000; muebles y enseres S/&nbsp;60&nbsp;000; '
            'depreciación acumulada S/&nbsp;(12&nbsp;000); capital social S/&nbsp;120&nbsp;000; resultados acumulados ¿x?; total patrimonio neto S/&nbsp;173&nbsp;000. En 2025: ventas S/&nbsp;280&nbsp;000; costo de ventas S/&nbsp;165&nbsp;000; sueldos S/&nbsp;4&nbsp;000 mensuales; '
            'luz, agua y teléfono S/&nbsp;700 mensuales; depreciación lineal de los muebles en 5 años sin valor de rescate; el impuesto a la renta (29.5&nbsp;%) se paga el año siguiente y se registró la reserva legal del periodo. '
            'Determine los saldos finales de: Resultado del ejercicio (1.5 ptos), Reserva legal (1.5 ptos) y Patrimonio neto (1 pto). <i>(La pregunta también pide efectivo, mercadería, cuentas por cobrar y el flujo de operación; aquí se resuelve la parte de patrimonio.)</i>')
    sol = '\n'.join([paso(1, 'Resultados acumulados iniciales'),
        '      <div class="math">\\[x=173\\,000-120\\,000=53\\,000\\]</div>', '      <p>No hay reserva legal inicial: el patrimonio solo tiene capital y resultados acumulados.</p>',
        paso(2, 'Resultado del ejercicio'), '      ' + er,
        paso(3, 'Reserva legal'), '      <div class="math">\\[10\\%\\times32\\,853=3\\,285.30\\qquad\\text{tope}=20\\%\\times120\\,000=24\\,000\\;\\Rightarrow\\;\\am{3\\,285.30}\\]</div>',
        paso(4, 'ECPN y patrimonio final'), '      ' + tab])
    err = ('<b>En el solucionario:</b> la tabla de movimientos (ecuación contable) deja vacía la fila de la reserva legal y termina con resultados acumulados de S/&nbsp;85&nbsp;853, mientras que su propio ECPN muestra reserva S/&nbsp;3&nbsp;285.30 y resultados acumulados S/&nbsp;82&nbsp;567.70. '
           'Las respuestas que se califican (reserva S/&nbsp;3&nbsp;285.30 y patrimonio S/&nbsp;205&nbsp;853) sí son correctas.')
    return S(3, 'NutriVida: reserva legal y patrimonio final', 2, 'PC2 2026-0 · Preg. 4 (partes de patrimonio)', 't-pn-reservas t-pn-ecpn t-pn-elementos', enun, sol,
             'Resultado del ejercicio S/&nbsp;32&nbsp;853; reserva legal S/&nbsp;3&nbsp;285.30; patrimonio neto S/&nbsp;205&nbsp;853 (resultados acumulados S/&nbsp;82&nbsp;567.70).', err)

def s4():
    cap0, rl0, ra0 = 212500, 9062, 53568
    un, capz = 92919.70, 15500
    capf = cap0 + capz; rl, tope, esp, diez = reserva(un, capf, rl0); assert (rl, tope) == (9291.97, 45600)
    tab, fin, tot = ecpn('Full Tennis S.A.', 'del 1 de enero al 31 de diciembre de 2024', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Resultados del ejercicio', {2: un}), ('Capitalización de utilidades', {0: capz, 2: -capz}), ('Transferencia a reserva legal', {1: rl, 2: -rl})],
        extra=('Comprobación: inicial + UN', cap0 + rl0 + ra0 + un))
    assert fin == [228000, 18353.97, 121695.73]
    enun = ('Full Tennis S.A. comercializa artículos de tenis. Del estado de situación financiera al 31 de diciembre de 2023: capital social S/&nbsp;212&nbsp;500.00; reserva legal S/&nbsp;9&nbsp;062.00; resultados acumulados S/&nbsp;53&nbsp;568.00. '
            'Información de 2024: «En junta general de accionistas se capitalizó utilidades por S/&nbsp;15&nbsp;500»; «Impuesto a la renta 29.5&nbsp;%, reserva legal 10&nbsp;%»; «Se sabe que la utilidad neta del año 2024 es S/&nbsp;92&nbsp;919.70». '
            'Se pide (parte b): presentar el estado de cambios en el patrimonio neto del periodo 2024 (3.50 puntos). Trabajar con dos decimales.')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect">Se <span class="u u-mo">capitalizó utilidades por S/ 15 500</span>; <span class="u u-mo">reserva legal 10 %</span>; <span class="u u-ve">utilidad neta S/ 92 919.70</span>.</div>',
        '      <p>El caso es largo (pide los cuatro estados), pero para el ECPN solo hacen falta tres datos: los saldos iniciales, la capitalización y la utilidad neta, que el enunciado regala. Conviene hacer esta parte primero: son puntos seguros.</p>',
        paso(2, 'Reserva legal'),
        '      <div class="math">\\[10\\%\\times92\\,919.70=9\\,291.97\\qquad\\text{tope}=20\\%\\times(212\\,500+15\\,500)=45\\,600\\]</div>',
        '      <div class="math">\\[9\\,062+9\\,291.97=18\\,353.97\\le45\\,600\\;\\Rightarrow\\;\\am{9\\,291.97}\\]</div>',
        paso(3, 'ECPN'), '      ' + tab,
        '      <p>Puntaje: encabezado 0.75; cada saldo inicial 0.25; utilidad 0.25; capitalización 0.25 + 0.25; reserva 0.25 + 0.25; cada saldo final 0.25.</p>'])
    return S(4, 'Full Tennis: ECPN con la utilidad dada', 1, 'PC2 2025-2 · Preg. 1b (3.5 ptos)', 't-pn-ecpn t-pn-reservas', enun, sol,
             'Saldos finales: capital S/&nbsp;228&nbsp;000.00; reserva legal S/&nbsp;18&nbsp;353.97; resultados acumulados S/&nbsp;121&nbsp;695.73; total S/&nbsp;368&nbsp;049.70.')

def s5():
    a = asiento([('1', [('Resultados acumulados', 'Pn', 20000, 0), ('Dividendos por pagar', 'Pas', 0, 20000)], 'Por la declaración de dividendos en efectivo, que se pagarán en marzo de 2025.'),
                 ('2', [('Resultados acumulados', 'Pn', 17000, 0), ('Capital social', 'Pn', 0, 17000)], 'Por la entrega de dividendos en acciones.')])
    enun = ('Registre (sistema periódico, indicando el elemento de cada cuenta: act, pas, pn, ing, gas o ccv): «En el mes de diciembre del 2024, la Cía. Alpha Marketing declara dividendos en efectivo por S/&nbsp;20&nbsp;000, que se pagarán en marzo del 2025, y se entregaron dividendos en acciones por S/&nbsp;17&nbsp;000.»')
    sol = '\n'.join([paso(1, 'Separar los dos dividendos'),
        '      <p>Los dividendos en efectivo todavía <b>no se pagan</b>: nace una deuda (pasivo). Los dividendos en acciones se entregan ya, pero no salen del efectivo: pasan de resultados acumulados a capital.</p>',
        paso(2, 'Asientos'), '      ' + a,
        '      <p>Rúbrica: 0.5 puntos por asiento; si las cuentas y cifras están bien pero el elemento está mal o falta, solo se da la mitad. Escribe siempre Pn y Pas.</p>'])
    return S(5, 'Asiento: dividendos en efectivo y en acciones', 1, 'Parcial 2025-2 · Parte práctica 2, caso 3', 't-pn-dividendos', enun, sol,
             'Resultados acumulados (Pn) 20&nbsp;000 a Dividendos por pagar (Pas) 20&nbsp;000; Resultados acumulados (Pn) 17&nbsp;000 a Capital social (Pn) 17&nbsp;000.')

def s6():
    cap0, rl0, ra0 = 154000, 20000, 30000
    un = 112546.20; rl, tope, esp, diez = reserva(un, cap0, rl0); assert (rl, diez) == (10800, 11254.62)
    er = estado('Organa S.A.C.', 'Estado de resultados 2024 (resumen) · en soles', [('row', 'Ventas brutas', 310000, 'c-ing'), ('row', 'Costo de ventas', -75500, 'c-ccv'), ('sub', 'Utilidad bruta', 234500),
        ('row', 'Gasto por alquileres (48 000 ÷ 24 × 5)', -10000, 'c-gas'), ('row', 'Gasto por sueldos (3 500 × 12)', -42000, 'c-gas'), ('row', 'Gasto de luz, agua y teléfono (600 × 12)', -7200, 'c-gas'),
        ('row', 'Depreciación de muebles (60 000 ÷ 5 ÷ 12 × 4)', -4000, 'c-gas'), ('row', 'Gasto por incobrables (5 % de 153 200)', -7660, 'c-gas'), ('sub', 'Utilidad operativa', 163640),
        ('row', 'Gasto por intereses (2 000 × 2)', -4000, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', 159640), ('row', 'Impuesto a la renta (29.5 %)', -47093.80, 'c-gas'), ('tot', 'Utilidad neta', un)])
    assert abs(310000 - 75500 - 10000 - 42000 - 7200 - 4000 - 7660 - 4000 - 47093.80 - un) < 0.005
    tab, fin, tot = ecpn('Organa S.A.C.', 'del 01 de enero al 31 de diciembre de 2024', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Utilidad neta 2024', {2: un}), ('Reserva legal (hasta el tope)', {1: rl, 2: -rl})], extra=('Comprobación: inicial + UN', cap0 + rl0 + ra0 + un))
    assert fin == [154000, 30800, 131746.2]
    enun = ('Organa S.A.C. comercializa jugos naturales. Saldos al 31/12/2023 (patrimonio): capital social S/&nbsp;154&nbsp;000; reserva legal S/&nbsp;20&nbsp;000; resultados acumulados S/&nbsp;30&nbsp;000 (además, dividendos por pagar S/&nbsp;12&nbsp;000). '
            'El caso da las operaciones de 2024 (ventas, compras, alquiler adelantado, muebles al crédito, préstamo con intereses, sueldos, depreciación, cobranza dudosa) y dice: «La tasa del impuesto a la renta es de 29.5&nbsp;%… De aplicar, no olvide calcular el incremento de la reserva legal.» '
            'Se pide, entre otros: c) el estado de cambios en el patrimonio neto por el año 2024 (2.14 puntos).')
    sol = '\n'.join([paso(1, 'La utilidad neta (del estado de resultados de la parte a)'), '      ' + er,
        paso(2, 'Reserva legal: aquí manda el tope'),
        '      <div class="math">\\[10\\%\\times112\\,546.20=11\\,254.62\\qquad\\text{tope}=20\\%\\times154\\,000=30\\,800\\qquad\\text{espacio}=30\\,800-20\\,000=10\\,800\\]</div>',
        '      <div class="math">\\[\\min(11\\,254.62;\\;10\\,800)=\\am{10\\,800}\\]</div>',
        '      <p>«De aplicar» era la pista: no se puede reservar el 10&nbsp;% completo porque la reserva llegaría a 31&nbsp;254.62, más que la quinta parte del capital.</p>',
        paso(3, 'ECPN'), '      ' + tab,
        '      <p>Los S/&nbsp;12&nbsp;000 de dividendos por pagar son del año anterior: no aparecen en el ECPN de 2024 (ya se restaron cuando se declararon).</p>'])
    return S(6, 'Organa: la reserva legal topada', 2, 'PC2 2025-1 · Preg. 2c (2.14 ptos)', 't-pn-reservas t-pn-ecpn t-pn-dividendos', enun, sol,
             'Reserva legal del año S/&nbsp;10&nbsp;800 (no 11&nbsp;254.62). Saldos finales: capital S/&nbsp;154&nbsp;000; reserva legal S/&nbsp;30&nbsp;800; resultados acumulados S/&nbsp;131&nbsp;746.20; total S/&nbsp;316&nbsp;546.20.')

def s7():
    enun = 'Registro contable que implica una disminución patrimonial:' + mc(['Constitución de reserva legal.', 'Capitalización de utilidades.', 'Declaración de dividendos.', 'Pago de dividendos.'], 2)
    sol = '\n'.join([paso(1, 'Revisar cada alternativa'),
        '      ' + simple(['Registro', 'Asiento', '¿Cambia el total del PN?'], [['a) Reserva legal', 'Resultados acumulados (Pn) a Reserva legal (Pn)', 'No: traspaso'], ['b) Capitalización', 'Resultados acumulados (Pn) a Capital social (Pn)', 'No: traspaso'],
                ['c) Declaración de dividendos', 'Resultados acumulados (Pn) a Dividendos por pagar (Pas)', '<b>Sí: disminuye</b>'], ['d) Pago de dividendos', 'Dividendos por pagar (Pas) a Efectivo (Act)', 'No: baja un activo y un pasivo']], sticky=True),
        '      <p>La alternativa d) es la trampa: el pago saca dinero, pero el patrimonio ya bajó cuando se declararon.</p>'])
    return S(7, '¿Qué disminuye el patrimonio?', 1, 'Parcial 2025-0 · Preg. 6 (1 pto)', 't-pn-dividendos t-pn-elementos', enun, sol, 'c) Declaración de dividendos.')

def s8():
    ecp = simple(['Concepto', 'Capital social', 'Reserva legal', 'Otras reservas', 'Resultados acumulados'],
                 [['Saldo al 1.° de enero de 2023', ('n', 160000), ('n', 30400), ('n', 1600), ('n', 24500)], ['Resultados del ejercicio', '', '', '', ('n', 32000)], ['Aportes de capital', ('n', 10000), '', '', ''],
                  ['Transferencia a reserva legal', '', ('n', 3200), '', ('n', -3200)], ['Declaración de dividendos', '', '', '', ('n', -20000)], ['@tot', 'Saldo al 31 de diciembre de 2023', ('n', 170000), ('n', 33600), ('n', 1600), ('n', 33300)]], sticky=True)
    assert 24500 + 32000 - 3200 - 20000 == 33300
    enun = ('Se presenta el estado de cambios en el patrimonio neto de «La 27 y la 28 S.A.C.» del periodo 2023:' + ecp + 'La siguiente afirmación es correcta en todos los casos:'
            + mc(['El impuesto a la renta del periodo 2023 asciende a S/&nbsp;9&nbsp;490.', 'El importe máximo a transferir a reserva legal en el periodo 2023 asciende a S/&nbsp;3&nbsp;600.',
                  'El estado de flujos de efectivo del periodo 2023 incluye aportes de accionistas en mercadería valorizado en S/&nbsp;10&nbsp;000.', 'El estado de flujos de efectivo del periodo 2023 incluye pago de dividendos por S/&nbsp;20&nbsp;000.'], 1))
    uai = 32000 / 0.705
    sol = '\n'.join([paso(1, 'b) El máximo de la reserva legal'),
        '      <div class="math">\\[\\text{tope}=20\\%\\times\\mo{170\\,000}=34\\,000\\qquad\\text{máximo a transferir}=34\\,000-30\\,400=\\am{3\\,600}\\]</div>',
        '      <p>Se usa el capital al cierre (con el aporte). Este año se transfirió 3&nbsp;200 (el 10&nbsp;% de 32&nbsp;000), que cabe dentro del máximo.</p>',
        paso(2, 'Por qué las otras no'),
        '      <ul><li>a) El ECPN no informa la tasa del impuesto, así que no se puede afirmar «en todos los casos». Con 29.5&nbsp;%, la utilidad antes de impuestos sería \\(32\\,000\\div0.705=' + tx(uai) + '\\) y el impuesto ' + f(uai - 32000) + '; ni siquiera el error de aplicar 29.5&nbsp;% a la utilidad neta (9&nbsp;440) da 9&nbsp;490.</li>' +
        '<li>c) El ECPN no dice si el aporte fue en mercadería o en efectivo. Y si fuera en mercadería, <b>no</b> aparecería en el EFE.</li>'
        '<li>d) Los dividendos fueron <b>declarados</b>; no sabemos si se pagaron. Pueden seguir como dividendos por pagar.</li></ul>'])
    return S(8, 'Leer un ECPN: máximo de la reserva legal', 2, 'Parcial 2025-0 · Preg. 8 (1.5 ptos)', 't-pn-reservas t-pn-dividendos t-pn-aportes', enun, sol, 'b) El importe máximo a transferir a reserva legal es S/&nbsp;3&nbsp;600.')

def s9():
    rl, tope, esp, diez = reserva(50000, 220000, 39500); assert rl == 4500
    enun = ('Alborada S.A.: al 01 de enero de 2024, capital social S/&nbsp;200&nbsp;000 y reserva legal S/&nbsp;39&nbsp;500. La utilidad neta de 2024 fue S/&nbsp;50&nbsp;000 y hubo un aporte de accionista en efectivo de S/&nbsp;20&nbsp;000 a mitad de 2024. La tasa de la reserva legal es 10&nbsp;%. Al 31/12/2024, marque la respuesta correcta:'
            + mc(['Se carga a Resultados Acumulados y abona a la Reserva Legal S/&nbsp;500.', 'Se abona a Resultados Acumulados y carga a Reserva Legal S/&nbsp;4&nbsp;500.', 'Se carga a Resultados Acumulados y abona a Reserva Legal S/&nbsp;4&nbsp;500.', 'Se carga a Resultado del Ejercicio y abona a Reserva Legal S/&nbsp;4&nbsp;500.'], 2))
    sol = '\n'.join([paso(1, 'Tope con el capital al cierre'),
        '      <div class="math">\\[\\text{capital al cierre}=200\\,000+20\\,000=220\\,000\\qquad\\text{tope}=44\\,000\\qquad\\text{espacio}=44\\,000-39\\,500=4\\,500\\]</div>',
        '      <div class="math">\\[10\\%\\times50\\,000=5\\,000>4\\,500\\;\\Rightarrow\\;\\am{4\\,500}\\]</div>',
        paso(2, 'El asiento'),
        '      <p>La reserva sale de resultados acumulados: se <b>carga</b> (debe) Resultados acumulados y se <b>abona</b> (haber) Reserva legal. La alternativa a) es la trampa de quien usa el capital inicial (20&nbsp;% de 200&nbsp;000 = 40&nbsp;000 → solo 500); b) tiene el asiento al revés; d) usa una cuenta que no corresponde.</p>'])
    return S(9, 'Alborada: el aporte sube el tope', 1, 'Parcial 2025-0 · Preg. 9 (1 pto)', 't-pn-reservas', enun, sol, 'c) Se carga a Resultados Acumulados y se abona a Reserva Legal S/&nbsp;4&nbsp;500.')

def s10():
    cap0, rl0, ra0 = 150000, 29000, 34300
    un, capz, div = 54426, 10000, 50000
    rl, tope, esp, diez = reserva(un, cap0 + capz, rl0); assert (rl, tope) == (3000, 32000)
    tab, fin, tot = ecpn('La Cuchareable S.A.', 'periodo 2024', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Resultado del ejercicio', {2: un}), ('Capitalización de utilidades', {0: capz, 2: -capz}), ('Transferencia a reserva legal', {1: rl, 2: -rl}), ('Reparto de dividendos', {2: -div})],
        extra=('Comprobación: inicial + UN − dividendos', cap0 + rl0 + ra0 + un - div))
    assert fin == [160000, 32000, 25726]
    enun = ('La Cuchareable S.A. comercializa cremas. Patrimonio inicial: capital social S/&nbsp;150&nbsp;000, reserva legal S/&nbsp;29&nbsp;000, resultados acumulados S/&nbsp;34&nbsp;300. Datos: «Impuesto a la renta 29.5&nbsp;% (se pagará el siguiente año), reserva legal 10&nbsp;%»; '
            '«En junta general de accionistas se capitalizaron utilidades por S/&nbsp;10&nbsp;000 y se aprobó el reparto de dividendos por S/&nbsp;50&nbsp;000 (se pagará el siguiente año).» La utilidad neta que sale del estado de resultados (pregunta 2) es S/&nbsp;54&nbsp;426. '
            'Se pide: 3) presentar el estado de cambios en el patrimonio neto (3 puntos).')
    sol = '\n'.join([paso(1, 'Reserva legal con tope'),
        '      <div class="math">\\[10\\%\\times54\\,426=5\\,442.60\\qquad\\text{tope}=20\\%\\times(150\\,000+10\\,000)=32\\,000\\qquad\\text{espacio}=32\\,000-29\\,000=3\\,000\\]</div>',
        '      <div class="math">\\[\\min(5\\,442.60;\\;3\\,000)=\\am{3\\,000}\\]</div>',
        '      <p>El enunciado solo dice «reserva legal 10&nbsp;%», sin tope; igual se aplica (es la ley). El solucionario calcula el tope con el capital después de capitalizar.</p>',
        paso(2, 'ECPN'), '      ' + tab])
    return S(10, 'La Cuchareable: tope que limita la reserva', 2, 'PC2 2024-2 · Preg. 3 (3 ptos)', 't-pn-reservas t-pn-ecpn', enun, sol,
             'Reserva legal del año S/&nbsp;3&nbsp;000. Saldos finales: capital S/&nbsp;160&nbsp;000; reserva legal S/&nbsp;32&nbsp;000; resultados acumulados S/&nbsp;25&nbsp;726; total S/&nbsp;217&nbsp;726.')

def s11():
    cap0, rl0, ra0, ap, capz, div, un = 150000, 25000, 250000, 20000, 50000, 30000, 180000
    capf = cap0 + ap + capz; rl, tope, esp, diez = reserva(un, capf, rl0); assert (rl, rl0 + rl) == (18000, 43000)
    ra = ra0 + un - div - capz - rl; pn = capf + rl0 + rl + ra; assert pn == 595000
    enun = ('Tochi S.A.C. presenta la información del año 2023: aporte en mercadería en diciembre 2023 de los accionistas S/&nbsp;20&nbsp;000; reserva legal S/&nbsp;25&nbsp;000 (31.12.22); resultados acumulados S/&nbsp;250&nbsp;000 (31.12.22); declaración de dividendos por S/&nbsp;30&nbsp;000 en diciembre 2023; '
            'capitalización de utilidades S/&nbsp;50&nbsp;000 en diciembre 2023; utilidad neta del ejercicio 2023 S/&nbsp;180&nbsp;000; capital social S/&nbsp;150&nbsp;000 (31.12.22). Marque la respuesta correcta:'
            + mc(['El incremento de la reserva legal en el periodo es de S/&nbsp;15&nbsp;000.', 'La reserva legal al 31/12/23 es de S/&nbsp;43&nbsp;000.', 'Al 31 de diciembre de 2023, el patrimonio neto de la empresa es de S/&nbsp;335&nbsp;000.', 'El capital social al 31/12/23 es S/&nbsp;200&nbsp;000.'], 1))
    sol = '\n'.join([paso(1, 'Capital al cierre'), '      <div class="math">\\[150\\,000+20\\,000+50\\,000=\\mo{220\\,000}\\]</div>', '      <p>El aporte en mercadería también es capital. Así se descarta d) (200&nbsp;000 olvida el aporte).</p>',
        paso(2, 'Reserva legal'), '      <div class="math">\\[10\\%\\times180\\,000=18\\,000\\qquad\\text{tope}=44\\,000\\qquad\\text{espacio}=19\\,000\\;\\Rightarrow\\;18\\,000\\]</div>',
        '      <div class="math">\\[\\text{reserva final}=25\\,000+18\\,000=\\am{43\\,000}\\]</div>', '      <p>a) dice 15&nbsp;000: no es el 10&nbsp;% de la utilidad neta.</p>',
        paso(3, 'Patrimonio final (para descartar c)'),
        '      <div class="math">\\[\\text{RA}=250\\,000+180\\,000-30\\,000-50\\,000-18\\,000=332\\,000\\qquad\\text{PN}=220\\,000+43\\,000+332\\,000=595\\,000\\]</div>'])
    return S(11, 'Tochi: reserva, capital y patrimonio final', 2, 'Parcial 2024-0 · Preg. 1 (1.5 ptos)', 't-pn-reservas t-pn-aportes t-pn-ecpn', enun, sol, 'b) La reserva legal al 31/12/23 es S/&nbsp;43&nbsp;000 (patrimonio final S/&nbsp;595&nbsp;000).')

def s12():
    enun = ('Comdty S.A.: utilidad neta 2023 de S/&nbsp;600&nbsp;000. Al 31 de diciembre de 2022: resultados acumulados con saldo negativo de S/&nbsp;150&nbsp;000; capital social S/&nbsp;300&nbsp;000. La empresa decidió repartir S/&nbsp;80&nbsp;000 como dividendos (40&nbsp;% se repartió en efectivo y lo restante quedó pendiente de pago). Marque la afirmación correcta para el periodo 2023:'
            + mc(['El capital social disminuyó en S/&nbsp;48&nbsp;000.', 'No se puede repartir dividendos porque hay un resultado acumulado negativo y una proporción no entrega efectivo.', 'El saldo de dividendos por pagar fue S/&nbsp;32&nbsp;000.', 'Todas las respuestas son incorrectas.'], 3))
    sol = '\n'.join([paso(1, 'Separar pagado y pendiente'),
        '      <div class="math">\\[\\text{pagado}=40\\%\\times80\\,000=32\\,000\\qquad\\text{por pagar}=80\\,000-32\\,000=\\na{48\\,000}\\]</div>',
        paso(2, 'Revisar cada alternativa'),
        '      <ul><li>a) Los dividendos salen de resultados acumulados, no del capital: el capital no cambia.</li><li>b) Con la utilidad del año, resultados acumulados pasa a \\(-150\\,000+600\\,000=450\\,000\\): sí hay utilidades para repartir. Y que una parte quede pendiente no lo impide.</li><li>c) 32&nbsp;000 es lo pagado; lo que queda <b>por pagar</b> es 48&nbsp;000.</li></ul>',
        '      <p>Todas son incorrectas: la respuesta es d).</p>'])
    return S(12, 'Comdty: dividendos con pérdidas anteriores', 2, 'Parcial 2024-0 · Preg. 15 (1.5 ptos)', 't-pn-dividendos t-pn-elementos', enun, sol, 'd) Todas las respuestas son incorrectas (dividendos por pagar: S/&nbsp;48&nbsp;000).')

def s13():
    enun = ('El 7 de marzo la empresa S&amp;M Asociados S.A.C. reparte dividendos por S/.&nbsp;25&nbsp;000. Se decidió que el 65&nbsp;% sería en efectivo y la diferencia quedaría pendiente de pago. Marque la opción <b>incorrecta</b>:'
            + mc(['El reparto de dividendos genera un movimiento en el Estado de Cambios en el Patrimonio Neto, el cual disminuye el saldo final de los resultados acumulados.', 'En el libro mayor de la cuenta Dividendos por Pagar, los S/&nbsp;25&nbsp;000 se cargan.',
                  'El registro en el libro diario de esta transacción es: Cargo: Resultados Acumulados S/&nbsp;25&nbsp;000, y Abono: Efectivo S/&nbsp;16&nbsp;250, Dividendos por pagar S/&nbsp;8&nbsp;750.', 'La diferencia que queda pendiente de pago genera un incremento del pasivo.'], 1))
    a = asiento([('1', [('Resultados acumulados', 'Pn', 25000, 0), ('Efectivo y equivalentes de efectivo', 'Act', 0, 16250), ('Dividendos por pagar', 'Pas', 0, 8750)], 'Por el reparto de dividendos: 65 % pagado en efectivo y 35 % pendiente.')])
    sol = '\n'.join([paso(1, 'El asiento'), '      <div class="math">\\[65\\%\\times25\\,000=16\\,250\\qquad25\\,000-16\\,250=8\\,750\\]</div>', '      ' + a,
        paso(2, 'Buscar la incorrecta'),
        '      <p>Dividendos por pagar es un pasivo: <b>aumenta por el haber</b>. Queda con un abono de S/&nbsp;8&nbsp;750 (lo pendiente), no con un cargo de S/&nbsp;25&nbsp;000. Por eso b) es la incorrecta. a), c) y d) son ciertas.</p>'])
    return S(13, 'S&amp;M: parte en efectivo, parte pendiente', 1, 'Parcial 2023-2 · Preg. 4 (1 pto)', 't-pn-dividendos', enun, sol, 'b) es la incorrecta: dividendos por pagar se abona (S/&nbsp;8&nbsp;750), no se carga S/&nbsp;25&nbsp;000.')

GROUPS = [('g261', 'Ciclo 2026-1', [s1]), ('g260', 'Ciclo 2026-0', [s2, s3]), ('g252', 'Ciclo 2025-2', [s4, s5]), ('g251', 'Ciclo 2025-1', [s6]),
          ('g250', 'Ciclo 2025-0', [s7, s8, s9]), ('g242', 'Ciclo 2024-2', [s10]), ('g240', 'Ciclo 2024-0', [s11, s12]), ('g232', 'Ciclo 2023-2', [s13])]

def panel():
    jump = ''.join('<button class="jump-g" data-go="grp-patrimonio-%s">%s</button>' % (g, t) for g, t, _ in GROUPS) + ''.join('<button data-go="sl-pn-%d">%d</button>' % (i, i) for i in range(1, 14))
    B = ['<div class="panel" id="pn-patrimonio-solucionarios" role="tabpanel" hidden>', '  ' + (LEG % NOTE),
         '  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de patrimonio (ECPN, reserva legal, dividendos y aportes) de las PC2 y de los exámenes parciales de ciclos anteriores, resueltas paso a paso. La etiqueta dice de qué evaluación y pregunta salió. Los casos integrados completos de los parciales 2026-1 y 2026-0 están en «Los cuatro estados de una empresa».</p>' + DIFLEG + '</div>',
         '  <div class="jump" aria-label="Ir al problema">%s</div>' % jump, '']
    for g, t, fs in GROUPS:
        B.append('  <h2 class="ex-group" id="grp-patrimonio-%s">%s</h2>' % (g, t))
        for fn in fs: B.append(fn())
    B.append('</div>')
    return '\n'.join(B) + '\n'
