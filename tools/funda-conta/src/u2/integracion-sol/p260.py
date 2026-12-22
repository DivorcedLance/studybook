"""Examen parcial 2026-0: caso Rommel S.A.C. (3.er trimestre 2026) y Parte II (opción múltiple)."""
from lib import *

def build(start):
    A = []; N = start
    esf0 = eeff('Rommel S.A.C.', 'Estado de situación financiera al 30 de junio de 2026 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 25000, 'c-act'), ('r', 'Inversiones en valores CP (1)', 22000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 75000, 'c-act'),
        ('r', 'Mercaderías', 20000, 'c-act'), ('r', 'Seguro contratado por adelantado CP (2)', 12000, 'c-act'), ('s', 'Total activo corriente', 154000),
        ('g', 'Activo no corriente'), ('r', 'Terreno', 90000, 'c-act'), ('r', 'Edificio (3)', 40000, 'c-act'), ('r', 'Depreciación acumulada Edificio', -5940, 'c-act'),
        ('r', 'Vehículos (4)', 80000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -25200, 'c-act'), ('r', 'Seguro contratado por adelantado LP (2)', 6000, 'c-act'),
        ('s', 'Total activo no corriente', 184860), ('t', 'Total activo', 338860, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Impuesto a la renta por pagar', 12000, 'c-pas'), ('r', 'Sueldos por pagar', 3000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 40000, 'c-pas'),
        ('r', 'Intereses por pagar (5)', 2000, 'c-pas'), ('r', 'Préstamos por pagar CP (5)', 50000, 'c-pas'), ('s', 'Total pasivo corriente', 107000),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamos por pagar LP', 50000, 'c-pas'), ('s', 'Total pasivo no corriente', 50000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 100000, 'c-pn'), ('r', 'Reserva legal (6)', 20000, 'c-pn'), ('r', 'Resultados acumulados (7)', 61860, 'c-pn'),
        ('s', 'Total patrimonio neto', 181860), ('t', 'Total pasivo y patrimonio neto', 338860, 'tpp')], check='ta=tpp')
    assert 25000 + 22000 + 75000 + 20000 + 12000 == 154000 and 90000 + 40000 - 5940 + 80000 - 25200 + 6000 == 184860 and 154000 + 184860 == 338860
    assert 107000 + 50000 + 181860 == 338860
    mov = simple(['Aumentos de efectivo', 'S/', 'Disminuciones de efectivo', 'S/'], [
        ['Venta de activo fijo', '30&nbsp;000', 'Pago de cuota de préstamo', '50&nbsp;000'], ['Cobro de ventas de mercadería', '¿?', 'Pago de compras de mercadería', '¿?'],
        ['Venta de inversiones CP', '12&nbsp;000', 'Pago de sueldos', '20&nbsp;000'], ['', '', 'Pago de intereses', '5&nbsp;000'],
        ['TOT', 'Total aumentos', '182&nbsp;000', 'Total disminuciones', '145&nbsp;000']])
    caso = ('<p>Rommel S.A.C. se constituyó el 01 de enero de 2019 y se dedica a la comercialización de prendas de vestir. Este es su estado de situación financiera al 30 de junio de 2026; '
            'después vienen las transacciones del 3.er trimestre de 2026 (julio a setiembre).</p>' + esf0 +
            '<p><b>Notas:</b></p><ol>'
            '<li>Son 2&nbsp;200 acciones con un costo de S/&nbsp;10.00 c/u.</li>'
            '<li>Seguro contratado por adelantado, con una prima de S/&nbsp;24&nbsp;000 por dos años. La cobertura es desde el 01 de enero de 2026 (suma asegurada S/&nbsp;240&nbsp;000) y entró en vigencia inmediatamente.</li>'
            '<li>El Edificio se adquirió el 01 de enero de 2021, con una tasa de depreciación anual de 3&nbsp;% y un valor residual de S/&nbsp;4&nbsp;000.</li>'
            '<li>Son dos vehículos adquiridos el 01 de enero de 2023, del mismo costo, con valor residual de 10&nbsp;% del costo y vida útil de 10 años.</li>'
            '<li>Préstamo bancario recibido el 30 de abril de 2026 a una tasa de 1&nbsp;% mensual. Se pagará en dos cuotas iguales de S/&nbsp;50&nbsp;000 más los intereses, el 30/09/26 y el 31/12/27.</li>'
            '<li>Saldo de la Reserva legal al 30 de junio de 2026.</li>'
            '<li>Incluye la utilidad del primer semestre de 2026 por S/&nbsp;23&nbsp;000.</li></ol>'
            '<p><b>Operaciones del 3.er trimestre de 2026:</b></p><ol><li>Movimiento de efectivo del trimestre:</li></ol>' + mov +
            '<ol start="2"><li>El 31 de julio de 2026 se vendió uno de los vehículos al contado por S/&nbsp;30&nbsp;000.</li>'
            '<li>Durante el trimestre se perdió mercadería en un siniestro por S/&nbsp;5&nbsp;000.</li>'
            '<li>Saldos finales al 30 de setiembre de 2026: Cuentas por cobrar comerciales S/&nbsp;45&nbsp;000; Mercaderías (inventario físico) 43&nbsp;000; Cuentas por pagar comerciales 30&nbsp;000; Sueldos por pagar 13&nbsp;000. '
            'Las cuentas por cobrar y por pagar comerciales son solo de ventas y compras de mercadería. Las ventas y las compras del trimestre ascienden a S/&nbsp;110&nbsp;000 y S/&nbsp;60&nbsp;000.</li>'
            '<li>Se declararon dividendos en efectivo por S/&nbsp;20&nbsp;000, que se pagarán en marzo de 2027, y se entregaron dividendos en acciones por S/&nbsp;17&nbsp;000.</li>'
            '<li>Se vendieron 1&nbsp;000 acciones (inversiones en valores CP) a S/&nbsp;12.00 cada una.</li>'
            '<li>Tasa del impuesto a la renta: 29.5&nbsp;%; reserva legal: 10&nbsp;%.</li>'
            '<li>La utilidad antes de impuesto a la renta del 1 de julio al 30 de setiembre de 2026 asciende a S/&nbsp;40&nbsp;430.</li></ol>'
            '<p><b>Se pide</b> (redondee a la unidad): i) Estado de situación financiera al 30 de setiembre de 2026, debidamente clasificado. ii) Estado de resultados del trimestre (gastos de operación sin separar administración y ventas). '
            'iii) Estado de cambios en el patrimonio neto del trimestre. iv) Estado de flujos de efectivo del trimestre.</p>')
    # ---- cálculos ----
    cobro = 182000 - 30000 - 12000; pago_c = 145000 - 50000 - 20000 - 5000
    assert 75000 + 110000 - cobro == 45000 and 40000 + 60000 - pago_c == 30000
    V = 110000; II, C, PER, IF = 20000, 60000, 5000, 43000
    CV = II + C - PER - IF; UB = V - CV
    sue = 13000 + 20000 - 3000
    d_ed = (40000 - 4000) * 0.03 * 3 / 12
    dv_m = (40000 - 4000) * 0.10 / 12  # 300 por mes cada vehículo
    d_v1 = dv_m * 1; d_v2 = dv_m * 3
    da_v1 = 25200 / 2 + d_v1; gan_v = 30000 - (40000 - da_v1)
    seg = 24000 / 24 * 3
    ops = [('Gasto de sueldos', -sue, 'c-gas'), ('Depreciación del edificio', -d_ed, 'c-gas'), ('Depreciación del vehículo vendido (julio)', -d_v1, 'c-gas'),
           ('Depreciación del vehículo que se queda', -d_v2, 'c-gas'), ('Utilidad en venta de vehículo', gan_v, 'c-ing'), ('Pérdida de mercadería', -PER, 'c-gas'), ('Gasto de seguros', -seg, 'c-gas')]
    TO = sum(x[1] for x in ops); UO = UB + TO
    gacc = 1000 * (12 - 10); gint = 100000 * 0.01 * 3
    UAI = UO + gacc - gint
    assert r(UAI) == 40430
    IR = r(UAI * 0.295); UN = r(UAI) - IR
    assert (cobro, pago_c, CV, UB, sue, r(d_ed), r(gan_v), r(UO), IR, UN) == (140000, 70000, 32000, 78000, 30000, 270, 2900, 41430, 11927, 28503)
    er = eeff('Rommel S.A.C.', 'Estado de resultados del 1 de julio al 30 de setiembre de 2026 · en soles',
              [('r', 'Ventas', V, 'c-ing'), ('g', 'Costo de ventas'), ('r', 'Inventario inicial de mercaderías', II, 'c-ccv', 'i2'), ('r', 'Compras', C, 'c-ccv', 'i2'),
               ('r', 'Mercadería perdida (no se vendió)', -PER, 'c-ccv', 'i2'), ('r', 'Inventario final de mercaderías', -IF, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'),
               ('s', 'Utilidad bruta', UB), ('g', 'Gastos de operación')] + [('r', t, v, c, 'i2') for t, v, c in ops] +
              [('r', 'Total gastos de operación', TO), ('s', 'Utilidad operativa', UO), ('g', 'Otras partidas'), ('r', 'Utilidad en venta de acciones', gacc, 'c-ing', 'i2'),
               ('r', 'Gasto por intereses', -gint, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)])
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('El periodo es un <b>trimestre</b> (julio a setiembre): todo gasto mensual se multiplica por 3. ' + u('ve', 'Ventas 110&nbsp;000') + ', ' + u('ma', 'compras 60&nbsp;000') + ', '
             + u('ma', 'mercadería perdida 5&nbsp;000') + ', ' + u('ma', 'sueldos: se pagaron 20&nbsp;000 y la deuda subió de 3&nbsp;000 a 13&nbsp;000') + ', ' + u('ve', 'vehículo vendido el 31/07 por 30&nbsp;000') + ', '
             + u('ve', '1&nbsp;000 acciones vendidas a 12 (costaron 10)') + ', ' + u('ma', 'préstamo de 100&nbsp;000 al 1&nbsp;% mensual') + ', IR 29.5&nbsp;%, ' + u('ma', 'UAI = 40&nbsp;430') + '.'),
        paso(2, 'Lo que falta en el movimiento de efectivo'),
        p('Los totales permiten despejar los dos «¿?». Conviene hacerlo primero porque se usan en el EFE y confirman las ventas y compras:'),
        m(r'\text{cobro de ventas}=182\,000-30\,000-12\,000=140\,000\qquad \text{pago de compras}=145\,000-50\,000-20\,000-5\,000=70\,000'),
        m(r'\text{CxC: }75\,000+110\,000-140\,000=45\,000\ \checkmark\qquad \text{CxP: }40\,000+60\,000-70\,000=30\,000\ \checkmark'),
        paso(3, 'Costo de ventas'),
        m(r'\text{CV}=20\,000+60\,000-5\,000-43\,000=32\,000\qquad \text{UB}=110\,000-32\,000=78\,000'),
        paso(4, 'Gastos devengados del trimestre'),
        p('<b>Sueldos</b>: lo devengado es lo pagado más lo que se quedó debiendo de más:'),
        m(r'\ma{\text{sueldos}}=13\,000+20\,000-3\,000=30\,000'),
        p('<b>Edificio</b>: el 3&nbsp;% se aplica sobre costo − valor residual, por 3 meses. Comprobación con el saldo inicial: de enero de 2021 a junio de 2026 son 5.5 años × 1&nbsp;080 = 5&nbsp;940 ✓.'),
        m(r'(40\,000-4\,000)\times3\%\times\tfrac{3}{12}=270'),
        p('<b>Vehículos</b>: cada uno costó 40&nbsp;000 (80&nbsp;000 ÷ 2), con residual de 4&nbsp;000 y 10 años: 3&nbsp;600 al año = 300 al mes. El vendido se deprecia solo julio; el otro, los 3 meses.'),
        m(r'\text{vendido: }300\qquad \text{el otro: }3\times300=900'),
        p('<b>Venta del vehículo</b>: la depreciación acumulada de cada vehículo al 30/06 es 25&nbsp;200 ÷ 2 = 12&nbsp;600; más julio, 12&nbsp;900.'),
        m(r'\text{valor en libros}=40\,000-12\,900=27\,100\qquad \ve{\text{utilidad}}=30\,000-27\,100=2\,900'),
        p('<b>Seguro</b>: 24&nbsp;000 ÷ 24 = 1&nbsp;000 por mes × 3 = 3&nbsp;000. <b>Intereses</b>: 1&nbsp;% × 100&nbsp;000 × 3 meses = 3&nbsp;000 (la cuota de 50&nbsp;000 recién se paga el 30/09). <b>Acciones</b>: 1&nbsp;000 × (12 − 10) = 2&nbsp;000 de utilidad.'),
        paso(5, 'Utilidades e impuesto'),
        m(r'\text{UO}=78\,000-36\,570=41\,430\qquad \text{UAI}=41\,430+2\,000-3\,000=\am{40\,430}\ \checkmark'),
        m(r'\text{IR}=29.5\%\times40\,430=11\,926.85\approx11\,927\qquad \text{UN}=40\,430-11\,927=28\,503'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso Rommel S.A.C. (1): estado de resultados de un trimestre', 3, 'Examen parcial 2026-0 · Parte I, ii',
                     't-er-niveles t-er-devengado t-er-costo t-int-ajustes', caso, sol, 'Utilidad bruta 78&nbsp;000; utilidad operativa 41&nbsp;430; UAI 40&nbsp;430; impuesto 11&nbsp;927; <b>utilidad neta 28&nbsp;503</b>.')); id0 = N; N += 1

    # ---- ECPN ----
    CAP1 = 100000 + 17000
    RL = r(UN * 0.10); tope = 0.2 * CAP1
    assert 20000 + RL <= tope
    RA1 = 61860 + UN - 20000 - 17000 - RL
    PN1 = CAP1 + 20000 + RL + RA1
    tab, fin = ecpn('Rommel S.A.C.', 'Estado de cambios en el patrimonio neto del 1 de julio al 30 de setiembre de 2026 · en soles', (100000, 20000, 61860),
                    [('Utilidad neta del trimestre', None, None, UN), ('Dividendos en efectivo', None, None, -20000), ('Dividendos en acciones', 17000, None, -17000),
                     ('Reserva legal (10 % de la utilidad del trimestre)', None, RL, -RL)], PN1, 'Saldos al 30 de setiembre de 2026', 'Saldos al 1 de julio de 2026')
    assert fin == (117000, 22850, 50513, 190363), fin
    enun = 'Con los datos del caso Rommel S.A.C. (problema anterior), elabore el estado de cambios en el patrimonio neto del 1 de julio al 30 de setiembre de 2026.'
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('mo', 'Saldos al 30/06: capital 100&nbsp;000, reserva legal 20&nbsp;000, resultados acumulados 61&nbsp;860') + '; ' + u('ve', 'utilidad del trimestre 28&nbsp;503') + '; '
             + u('na', 'dividendos en efectivo 20&nbsp;000 (se pagan en 2027)') + '; ' + u('mo', 'dividendos en acciones 17&nbsp;000') + '; ' + u('mo', 'reserva legal 10&nbsp;%') + '.'),
        paso(2, 'Primero los dividendos en acciones, después el tope'),
        p('Los dividendos en acciones convierten 17&nbsp;000 de utilidades en capital. Por eso el tope de la reserva legal se calcula con el capital nuevo:'),
        m(r'\text{tope}=20\%\times117\,000=23\,400'),
        p('<b>Trampa:</b> con el capital antiguo (100&nbsp;000) el tope sería 20&nbsp;000 y parecería que la reserva ya está llena.'),
        paso(3, 'Reserva legal del trimestre'),
        m(r'10\%\times28\,503=2\,850.3\approx2\,850\qquad 20\,000+2\,850=22\,850\le23\,400\ \checkmark'),
        p('El estado es del trimestre, así que la reserva es el 10&nbsp;% de la utilidad del trimestre (la del primer semestre ya estaba en los saldos al 30 de junio).'),
        paso(4, 'Estado de cambios en el patrimonio neto'),
        tab,
        m(r'\text{RA}=61\,860+28\,503-20\,000-17\,000-2\,850=50\,513'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso Rommel S.A.C. (2): cambios en el patrimonio y el tope de la reserva', 2, 'Examen parcial 2026-0 · Parte I, iii',
                     't-pn-ecpn t-pn-dividendos t-er-reserva', enun, sol, 'Capital 117&nbsp;000; reserva legal 22&nbsp;850; resultados acumulados 50&nbsp;513; <b>patrimonio 190&nbsp;363</b>.', goto=('sl-int-%d' % id0, 'Ver el caso completo →'))); N += 1

    # ---- EFE ----
    op = [('Cobro de ventas de mercaderías', cobro), ('Pago de compras de mercaderías', -pago_c), ('Pago de sueldos', -20000)]
    inv = [('Cobro por venta de activo fijo', 30000), ('Cobro por venta de inversiones', 12000)]
    fi = [('Pago de cuota de préstamo', -50000), ('Pago de intereses', -5000)]
    O, I, F = [sum(v for _, v in g) for g in (op, inv, fi)]
    EF = 25000 + O + I + F
    assert (O, I, F, EF) == (50000, 42000, -55000, 62000)
    rows = [('g', 'Actividades de operación')] + [('r', t, v, 'c-ing' if v > 0 else 'c-gas') for t, v in op] + [('s', 'Efectivo neto de actividades de operación', O),
            ('g', 'Actividades de inversión')] + [('r', t, v) for t, v in inv] + [('s', 'Efectivo neto de actividades de inversión', I),
            ('g', 'Actividades de financiamiento')] + [('r', t, v) for t, v in fi] + [('s', 'Efectivo neto de actividades de financiamiento', F),
            ('r', 'Aumento neto del efectivo', O + I + F, '', ''), ('r', 'Efectivo al 1 de julio de 2026', 25000, 'c-act', ''), ('t', 'Efectivo al 30 de setiembre de 2026', EF, 'eff'),
            ('k', 'Efectivo según el estado de situación financiera', EF, 'efesf')]
    efe = eeff('Rommel S.A.C.', 'Estado de flujos de efectivo del 1 de julio al 30 de setiembre de 2026 (método directo) · en soles', rows, check='eff=efesf')
    enun = 'Con los datos del caso Rommel S.A.C., elabore el estado de flujos de efectivo del 1 de julio al 30 de setiembre de 2026.'
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('El enunciado da el ' + u('az', 'movimiento de efectivo del trimestre') + ': solo hay que completar los dos «¿?» (paso 2 del problema del ER) y ordenar cada línea en su actividad.'),
        paso(2, 'Clasificar'),
        ul(['Operación: cobro de ventas (140&nbsp;000), pago de compras (70&nbsp;000) y sueldos (20&nbsp;000).',
            'Inversión: venta del vehículo (30&nbsp;000) y venta de las inversiones en valores (12&nbsp;000, lo cobrado; la utilidad de 2&nbsp;000 no se pone aparte).',
            'Financiamiento: cuota del préstamo (50&nbsp;000) e <b>intereses pagados</b> (5&nbsp;000: los 2&nbsp;000 que se debían al 30/06 y los 3&nbsp;000 del trimestre). Criterio del curso: intereses en financiamiento.']),
        p('No aparecen la depreciación, la pérdida de mercadería ni los dividendos: los en efectivo se pagan recién en 2027 y los en acciones nunca mueven efectivo.'),
        paso(3, 'Estado de flujos de efectivo'),
        efe,
        m(r'25\,000+50\,000+42\,000-55\,000=\am{62\,000}\ \checkmark'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso Rommel S.A.C. (3): estado de flujos de efectivo', 1, 'Examen parcial 2026-0 · Parte I, iv',
                     't-efe-directo t-efe-criterios t-efe-actividades', enun, sol, 'Operación 50&nbsp;000; inversión 42&nbsp;000; financiamiento (55&nbsp;000); <b>efectivo final 62&nbsp;000</b>.', goto=('sl-int-%d' % id0, 'Ver el caso completo →'))); N += 1

    # ---- ESF ----
    inv_cp = (2200 - 1000) * 10
    seg_cp, seg_lp = 12000, 3000   # quedan oct-2026 a dic-2027 = 15 meses
    assert seg_cp + seg_lp == 24000 - 1000 * 9
    act = [('r', 'Efectivo', EF, 'c-act'), ('r', 'Inversiones en valores CP', inv_cp, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 45000, 'c-act'), ('r', 'Mercaderías', 43000, 'c-act'),
           ('r', 'Seguro contratado por adelantado CP', seg_cp, 'c-act')]
    AC = sum(x[2] for x in act)
    anc = [('r', 'Terreno', 90000, 'c-act'), ('r', 'Edificio', 40000, 'c-act'), ('r', 'Depreciación acumulada Edificio', -(5940 + d_ed), 'c-act'), ('r', 'Vehículos', 40000, 'c-act'),
           ('r', 'Depreciación acumulada Vehículos', -(12600 + d_v2), 'c-act'), ('r', 'Seguro contratado por adelantado LP', seg_lp, 'c-act')]
    ANC = sum(x[2] for x in anc); TA = AC + ANC
    pc = [('r', 'Impuesto a la renta por pagar', 12000 + IR, 'c-pas'), ('r', 'Sueldos por pagar', 13000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 30000, 'c-pas'), ('r', 'Dividendos por pagar', 20000, 'c-pas')]
    PC = sum(x[2] for x in pc)
    TPP = PC + 50000 + fin[3]
    assert (AC, r(ANC), r(TA), PC, r(TPP)) == (174000, 153290, 327290, 86927, 327290), (AC, ANC, TA, PC, TPP)
    esf = eeff('Rommel S.A.C.', 'Estado de situación financiera al 30 de setiembre de 2026 · en soles',
               [('g', 'Activo corriente')] + act + [('s', 'Total activo corriente', AC), ('g', 'Activo no corriente')] + anc + [('s', 'Total activo no corriente', ANC), ('t', 'Total activo', TA, 'ta'),
               ('g', 'Pasivo corriente')] + pc + [('s', 'Total pasivo corriente', PC), ('g', 'Pasivo no corriente'), ('r', 'Préstamos por pagar LP (cuota del 31/12/2027)', 50000, 'c-pas'),
               ('s', 'Total pasivo no corriente', 50000), ('s', 'Total pasivo', PC + 50000), ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'),
               ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]), ('t', 'Total pasivo y patrimonio neto', TPP, 'tpp')], check='ta=tpp')
    enun = 'Con los datos del caso Rommel S.A.C., presente el estado de situación financiera al 30 de setiembre de 2026, debidamente clasificado.'
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Ya vienen dados ' + u('az', 'CxC 45&nbsp;000 y Mercaderías 43&nbsp;000') + ' y ' + u('na', 'CxP 30&nbsp;000 y Sueldos por pagar 13&nbsp;000') + '. El ' + u('az', 'efectivo') + ' sale del EFE y el ' + u('mo', 'patrimonio') + ', del ECPN.'),
        paso(2, 'Activos que cambian'),
        ul(['Inversiones en valores: quedan 2&nbsp;200 − 1&nbsp;000 = 1&nbsp;200 acciones × 10 (al costo) = <b>12&nbsp;000</b>.',
            'Seguro: al 30/09 quedan 15 meses (octubre de 2026 a diciembre de 2027) × 1&nbsp;000. Los próximos 12 meses son corrientes (<b>12&nbsp;000</b>) y los 3 restantes, no corrientes (<b>3&nbsp;000</b>).',
            'Edificio: depreciación acumulada 5&nbsp;940 + 270 = <b>6&nbsp;210</b>.',
            'Vehículos: queda uno (40&nbsp;000), con 12&nbsp;600 + 900 = <b>13&nbsp;500</b> de depreciación acumulada. El vendido sale con su costo y su depreciación.']),
        paso(3, 'Pasivos que cambian'),
        ul(['Impuesto a la renta por pagar: 12&nbsp;000 (no se pagó en el trimestre) + 11&nbsp;927 = <b>23&nbsp;927</b>.',
            'Intereses por pagar: 2&nbsp;000 + 3&nbsp;000 − 5&nbsp;000 = 0.',
            'Préstamo: se pagó la cuota del 30/09; la que queda vence el 31/12/2027, a 15 meses: es <b>no corriente</b>.',
            'Dividendos por pagar: <b>20&nbsp;000</b> (se pagan en marzo de 2027).']),
        p('La rúbrica descuenta 0.50 si el activo corriente no va en orden: disponible (efectivo), inversiones, exigible (cuentas por cobrar) y realizable (mercaderías, gastos pagados por adelantado).'),
        paso(4, 'Estado de situación financiera'),
        esf,
        m(r'\az{327\,290}=\na{136\,927}+\mo{190\,363}\ \checkmark'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso Rommel S.A.C. (4): estado de situación financiera', 3, 'Examen parcial 2026-0 · Parte I, i',
                     't-int-cuadre t-int-ajustes t-int-mapa', enun, sol, 'Activo corriente 174&nbsp;000; activo no corriente 153&nbsp;290; <b>total activo 327&nbsp;290</b> = pasivo 136&nbsp;927 + patrimonio 190&nbsp;363.',
                     err='<b>En el solucionario:</b> el préstamo que queda (50&nbsp;000, vence el 31/12/2027) está bien puesto en el pasivo no corriente, pero con el nombre «Préstamo bancario - CP». Es de largo plazo. El impuesto por pagar (23&nbsp;926.85) y el patrimonio (190&nbsp;363.15) quedan con decimales, aunque el examen pide redondear a la unidad.',
                     bad=True, goto=('sl-int-%d' % id0, 'Ver el caso completo →'))); N += 1

    # ---- Parte II ----
    bal = [('Alquileres pagados por adelantado', 90000, 0), ('Capital social', 0, 300000), ('Compras', 881250, 0), ('Cuentas por cobrar comerciales', 175875, 0),
           ('Cuentas por cobrar diversas', 2100, 0), ('Cuentas por pagar comerciales', 0, 56250), ('Depreciación acumulada', 0, 33750), ('Devoluciones sobre compras', 0, 28125),
           ('Efectivo', 68775, 0), ('Equipos de cómputo', 56250, 0), ('Fletes sobre compras', 22500, 0), ('Gastos de luz, agua y teléfono', 42186, 0), ('Gastos de movilidad', 16875, 0),
           ('Gastos de sueldos', 720000, 0), ('Ingresos cobrados por adelantado', 0, 63750), ('Mercadería en tránsito', 51000, 0), ('Mercadería', 171339, 0),
           ('Provisión para cuentas de cobranza dudosa', 0, 24710), ('Reserva legal', 0, 10000), ('Resultados acumulados', 0, 14375), ('Seguros pagados por adelantado', 2810, 0),
           ('Sueldos por pagar', 0, 7500), ('Terrenos', 450000, 0), ('Ventas', 0, 2212500)]
    D = sum(x[1] for x in bal); H = sum(x[2] for x in bal)
    assert D == H == 2750960
    tb = simple(['Cuenta', 'Debe', 'Haber'], [[c, fm(d) if d else '', fm(h) if h else ''] for c, d, h in bal] + [['TOT', 'Totales', fm(D), fm(H)]])
    dep = (56250 * 0.9) / 60
    seg = 2810 / 10
    cv = 171339 + 881250 + 22500 - 28125 - 195000
    assert (r(dep), r(seg), cv, 195000 - 171339) == (844, 281, 851964, 23661)
    enun = ('Parte II del examen parcial 2026-0 (5 puntos, 1 por pregunta). Las preguntas 1 a 3 usan este enunciado: la compañía No Me Dejen Veranear S.A.C. está en el cierre mensual de enero de 2026. '
            'Hoy es 31 de enero y este es su balance de saldos:' + tb +
            '<ol><li>Los equipos de cómputo se compraron el 01 de enero de 2026. Se sugiere un valor de rescate de 10&nbsp;% y una tasa anual de depreciación de 20&nbsp;%. ¿Qué asiento de ajuste corresponde? '
            'a) Cargo Gasto de depreciación S/&nbsp;938; abono Depreciación acumulada S/&nbsp;938. b) Cargo Gasto de depreciación S/&nbsp;844; abono Depreciación acumulada S/&nbsp;844. '
            'c) Cargo Depreciación acumulada S/&nbsp;844; abono Gasto de depreciación S/&nbsp;844. d) Ningún ajuste.</li>'
            '<li>Los seguros pagados por adelantado son un seguro contra incendio por 12 meses, pagado en junio de 2025 y vigente desde el 01 de noviembre de 2025; su devengo en 2025 fue correcto. ¿Qué ajuste corresponde? '
            'a) Cargo Gasto de seguros S/&nbsp;281; abono Seguros pagados por adelantado S/&nbsp;281. b) Lo mismo por S/&nbsp;312. c) Lo mismo por S/&nbsp;562. d) Ningún ajuste.</li>'
            '<li>El 31 de enero el inventario físico de mercadería suma S/&nbsp;195&nbsp;000. ¿Qué ajuste corresponde? '
            'a) Cargo Costo de ventas S/&nbsp;851&nbsp;964, Devoluciones sobre compras S/&nbsp;28&nbsp;125 y Mercadería S/&nbsp;23&nbsp;661; abono Compras S/&nbsp;881&nbsp;250 y Fletes sobre compras S/&nbsp;22&nbsp;500. '
            'b) Igual, pero con «Devoluciones sobre ventas» 28&nbsp;215, Compras 881&nbsp;340 y «Fletes sobre ventas». c) El asiento al revés. d) Ningún ajuste.</li>'
            '<li>El balance de comprobación tiene como finalidad principal: a) determinar la utilidad; b) presentar los estados financieros; c) verificar la igualdad entre débitos y créditos; d) clasificar las cuentas.</li>'
            '<li>El pago de dividendos a los accionistas se presenta en el EFE como actividad de: a) operación; b) inversión; c) financiamiento; d) extraordinaria.</li></ol>')
    enun = mcfmt(enun)
    sol = '\n'.join([
        paso(1, 'Pregunta 1: depreciación de enero'),
        m(r'\text{base}=56\,250-10\%\times56\,250=50\,625\qquad 20\%\ \text{anual}\Rightarrow5\ \text{años}=60\ \text{meses}\qquad \frac{50\,625}{60}=843.75\approx844'),
        p('El gasto va al Debe y la depreciación acumulada (que resta del activo) al Haber. Respuesta: <b>b</b>. La a) (938) se olvida del valor de rescate; la c) invierte el asiento.'),
        paso(2, 'Pregunta 2: seguro de 12 meses'),
        p('La póliza va de noviembre de 2025 a octubre de 2026. Noviembre y diciembre ya se devengaron en 2025, así que el saldo de 2&nbsp;810 corresponde a los 10 meses que faltan:'),
        m(r'\frac{2\,810}{10}=281\ \text{por mes}'),
        p('Respuesta: <b>a</b>. La b) divide 2&nbsp;810 entre 9 (error de meses).'),
        paso(3, 'Pregunta 3: ajuste del inventario (sistema periódico)'),
        m(r'\text{CV}=171\,339+881\,250+22\,500-28\,125-195\,000=851\,964'),
        p('El asiento cierra Compras, Fletes y Devoluciones sobre compras contra el Costo de ventas, y lleva Mercadería del saldo inicial (171&nbsp;339) al conteo físico (195&nbsp;000): sube 23&nbsp;661, por eso va al Debe.'),
        asiento([('3', [('Costo de ventas', 'Gas', 851964), ('Devoluciones sobre compras', 'CCV', 28125), ('Mercadería', 'Act', 23661)],
                  [('Compras', 'CCV', 881250), ('Fletes sobre compras', 'CCV', 22500)], 'Por el costo de ventas de enero y el ajuste del inventario al conteo físico.')]),
        p('Respuesta: <b>a</b>. La b) cambia «compras» por «ventas» en las cuentas y en las cifras: trampa de lectura.'),
        paso(4, 'Preguntas 4 y 5'),
        p('El balance de comprobación sirve para verificar que la suma de débitos es igual a la de créditos (<b>c</b>). El pago de dividendos es una salida hacia los dueños: <b>financiamiento</b> (<b>c</b>).'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Opción múltiple: ajustes de cierre, balance de comprobación y dividendos', 2, 'Examen parcial 2026-0 · Parte II, Preg. 1–5',
                     't-int-ajustes t-er-costo t-efe-criterios', enun, sol, '1 b · 2 a · 3 a · 4 c · 5 c.')); N += 1
    return A, N
