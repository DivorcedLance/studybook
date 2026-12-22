"""Parciales anteriores: 2025-2 (ABC S.A., electrodomésticos), 2025-1 (Cía ABC, artículos deportivos), 2025-0 (opción múltiple) , 2024-2 (Compañía ABC, primer semestre) , 2024-1 (Compañía ABC, cuenta Efectivo) , 2024-0 (opción múltiple) y 2023-2 (Cía ABC, electrodomésticos)."""
from lib import *

def efe_rows(op, inv, fi, ini, lab_ini, lab_fin, ef_esf):
    O, I, F = [sum(v for _, v in g) for g in (op, inv, fi)]
    rows = [('g', 'Actividades de operación')] + [('r', t, v, 'c-ing' if v > 0 else 'c-gas') for t, v in op] + [('s', 'Efectivo neto de actividades de operación', O),
            ('g', 'Actividades de inversión')] + [('r', t, v) for t, v in inv] + [('s', 'Efectivo neto de actividades de inversión', I),
            ('g', 'Actividades de financiamiento')] + [('r', t, v) for t, v in fi] + [('s', 'Efectivo neto de actividades de financiamiento', F),
            ('r', 'Aumento neto del efectivo', O + I + F, '', ''), ('r', lab_ini, ini, 'c-act', ''), ('t', lab_fin, ini + O + I + F, 'eff'),
            ('k', 'Efectivo según el estado de situación financiera', ef_esf, 'efesf')]
    return rows, (O, I, F, ini + O + I + F)

def build(start):
    A = []; N = start
    # ======================= 2025-2 =======================
    esf0 = eeff('ABC S.A.', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 63050, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 60000, 'c-act'), ('r', 'Estimación para incobrables', -2000, 'c-act'),
        ('r', 'Existencias', 24000, 'c-act'), ('r', 'Seguro contratado por adelantado (1)', 43200, 'c-act'), ('s', 'Total activo corriente', 188250),
        ('g', 'Activo no corriente'), ('r', 'Inmuebles (2)', 285900, 'c-act'), ('r', 'Equipos de cómputo', 19000, 'c-act'), ('r', 'Depreciación acumulada Equipo de cómputo', -9000, 'c-act'),
        ('r', 'Intangibles (3)', 10000, 'c-act'), ('r', 'Amortización acumulada Intangibles', -1250, 'c-act'), ('r', 'Seguro contratado por adelantado (1)', 39600, 'c-act'),
        ('s', 'Total activo no corriente', 344250), ('t', 'Total activo', 532500, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', 54000, 'c-pas'), ('r', 'Alquiler cobrado por adelantado (4)', 22000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 24750, 'c-pas'),
        ('r', 'Préstamo bancario, CP', 144000, 'c-pas'), ('r', 'Dividendos por pagar (5)', 18000, 'c-pas'), ('s', 'Total pasivo corriente', 262750),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo bancario, LP', 24000, 'c-pas'), ('s', 'Total pasivo no corriente', 24000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 140000, 'c-pn'), ('r', 'Reserva legal', 26000, 'c-pn'), ('r', 'Resultados acumulados', 79750, 'c-pn'), ('s', 'Total patrimonio neto', 245750),
        ('t', 'Total pasivo y patrimonio neto', 532500, 'tpp')], check='ta=tpp')
    assert 63050 + 60000 - 2000 + 24000 + 43200 == 188250 and 285900 + 19000 - 9000 + 10000 - 1250 + 39600 == 344250 and 262750 + 24000 + 245750 == 532500
    caso = ('<p>La compañía ABC S.A. comercializa electrodomésticos. Su estado de situación financiera al 31 de diciembre de 2023 es (redondee a la unidad):</p>' + esf0 +
            '<p><b>Notas:</b></p><ol><li>El 30 de noviembre de 2023 la empresa renovó el seguro de sus activos pagando por adelantado S/&nbsp;86&nbsp;400 por 2 años.</li>'
            '<li>Detalle de Inmuebles: Terreno S/&nbsp;103&nbsp;900; Edificio 200&nbsp;000; Depreciación acumulada Edificio (18&nbsp;000), con tasa de depreciación de 3&nbsp;% anual.</li>'
            '<li>En 2023 se compró al contado la licencia de uso de un software comercial por 8 años, con un costo de S/&nbsp;10&nbsp;000.</li>'
            '<li>El 01 de diciembre de 2023 se cobraron por adelantado alquileres de activos fijos por S/&nbsp;24&nbsp;000 por dos años.</li>'
            '<li>Dividendos declarados en noviembre de 2023.</li></ol>'
            '<p><b>Información de 2024:</b></p><ul>'
            '<li>Los sueldos de 2024 ascendieron a S/&nbsp;50&nbsp;000; al 31 de diciembre quedó pendiente de pago el 10&nbsp;%.</li>'
            '<li>Las ventas brutas fueron S/&nbsp;385&nbsp;000. Las devoluciones sobre ventas al crédito representaron el 5&nbsp;% de las ventas brutas. Al cierre solo está pendiente de cobro el 10&nbsp;% de las ventas netas.</li>'
            '<li>Las compras de mercadería fueron S/&nbsp;185&nbsp;596. Al cierre, las cuentas por pagar comerciales a los proveedores de mercadería eran el 8&nbsp;% de las compras del año. Las existencias finales fueron S/&nbsp;38&nbsp;500. '
            'Además, se recibió mercadería en donación por S/&nbsp;2&nbsp;000 y se perdió mercadería en un siniestro por S/&nbsp;5&nbsp;000.</li>'
            '<li>El 31 de octubre de 2024 se vendió el inmueble (terreno y edificio) por S/&nbsp;290&nbsp;000 al contado. Se había comprado el 01 de enero de 2021.</li>'
            '<li>El gasto de luz, agua y teléfono de 2024 fue S/&nbsp;6&nbsp;720; al cierre quedaron recibos pendientes de pago por S/&nbsp;1&nbsp;050.</li>'
            '<li>En 2024 se pagaron S/&nbsp;144&nbsp;000 del préstamo bancario, y los intereses devengados y pagados en el año fueron S/&nbsp;9&nbsp;600.</li>'
            '<li>Los equipos de cómputo cuestan S/&nbsp;19&nbsp;000, con valor residual de S/&nbsp;1&nbsp;000 y vida útil de 4 años.</li>'
            '<li>Se pagó el 100&nbsp;% del saldo inicial de Tributos por pagar.</li>'
            '<li>La estimación de cobranza dudosa final debe ser el 12&nbsp;% del saldo final de cuentas por cobrar comerciales.</li>'
            '<li>Se declararon dividendos en acciones por S/&nbsp;16&nbsp;000 y en efectivo por S/&nbsp;20&nbsp;000. El saldo final de Dividendos por pagar es S/&nbsp;2&nbsp;000.</li>'
            '<li>Impuesto a la renta 30&nbsp;%; reserva legal 10&nbsp;% de la utilidad neta.</li></ul>'
            '<p><b>Se pide:</b> 1) Estado de resultados de 2024 (5.00 puntos); 2) Estado de cambios en el patrimonio (2.50); 3) Estado de situación financiera al 31/12/2024 (5.00); 4) Estado de flujos de efectivo (2.50).</p>')
    VB = 385000; DEV = 0.05 * VB; VN = VB - DEV
    II, C, PER, DON, IF = 24000, 185596, 5000, 2000, 38500
    CV = II + C - PER + DON - IF; UB = VN - CV
    CxC = 0.10 * VN; EST = 0.12 * CxC; g_inc = EST - 2000
    d_ed = 200000 * 0.03 * 10 / 12; da_ed = 18000 + d_ed; vl = 103900 + 200000 - da_ed; gan = 290000 - vl
    ops = [('Gasto de sueldos', -50000, 'c-gas'), ('Gasto de seguros (12 × 3 600)', -43200, 'c-gas'), ('Gasto de incobrables', -g_inc, 'c-gas'),
           ('Depreciación del edificio (10 meses)', -d_ed, 'c-gas'), ('Gasto de luz, agua y teléfono', -6720, 'c-gas'), ('Ingreso por alquileres', 12000, 'c-ing'),
           ('Depreciación de equipos de cómputo', -(19000 - 1000) / 4, 'c-gas'), ('Ganancia en venta del inmueble', gan, 'c-ing'), ('Pérdida de mercaderías por siniestro', -PER, 'c-gas'),
           ('Donación recibida en mercaderías', DON, 'c-ing'), ('Amortización del intangible', -10000 / 8, 'c-gas')]
    TO = sum(x[1] for x in ops); UO = UB + TO; UAI = UO - 9600
    IR = r(UAI * 0.30); UN = UAI - IR
    assert (VN, CV, UB, CxC, EST, g_inc, d_ed, gan, TO, UO, UAI, IR, UN) == (365750, 168096, 197654, 36575, 4389, 2389, 5000, 9100, -94959, 102695, 93095, 27929, 65166), (TO, IR)
    er = eeff('ABC S.A.', 'Estado de resultados del 1 de enero al 31 de diciembre de 2024 · en soles',
              [('r', 'Ventas brutas', VB, 'c-ing'), ('r', 'Devoluciones y rebajas sobre ventas', -DEV, 'c-ing'), ('s', 'Ventas netas', VN), ('g', 'Costo de ventas'),
               ('r', 'Inventario inicial', II, 'c-ccv', 'i2'), ('r', 'Compras', C, 'c-ccv', 'i2'), ('r', 'Mercadería perdida en el siniestro', -PER, 'c-ccv', 'i2'),
               ('r', 'Mercadería recibida en donación', DON, 'c-ccv', 'i2'), ('r', 'Inventario final', -IF, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB),
               ('g', 'Gastos e ingresos de operación')] + [('r', t, v, c, 'i2') for t, v, c in ops] +
              [('r', 'Total gastos e ingresos de operación', TO), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'), ('r', 'Gasto por intereses', -9600, 'c-gas'),
               ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (30 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)])
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas brutas 385&nbsp;000') + ' con ' + u('ve', 'devoluciones del 5&nbsp;%') + '; ' + u('az', 'queda por cobrar el 10&nbsp;% de las ventas netas') + '; '
             + u('ma', 'compras 185&nbsp;596') + '; ' + u('na', 'CxP final = 8&nbsp;% de las compras') + '; ' + u('ve', 'donación de mercadería 2&nbsp;000') + ' y ' + u('ma', 'siniestro 5&nbsp;000') + '; '
             + u('ve', 'venta del inmueble el 31/10 por 290&nbsp;000') + '; ' + u('az', 'seguro de 86&nbsp;400 por 2 años') + '; ' + u('na', 'alquiler cobrado por adelantado') + '; '
             + u('az', 'estimación final = 12&nbsp;% de la CxC') + '; ' + u('mo', 'dividendos en acciones 16&nbsp;000 y en efectivo 20&nbsp;000') + '; IR 30&nbsp;%.'),
        paso(2, 'Ventas netas y costo de ventas'),
        m(r'\ve{\text{VN}}=385\,000-5\%\times385\,000=365\,750'),
        m(r'\text{CV}=24\,000+185\,596-5\,000+2\,000-38\,500=168\,096\qquad \text{UB}=197\,654'),
        p('La mercadería perdida se saca del costo y va como pérdida; la recibida en donación entra al costo (está en el almacén) y se reconoce como ingreso. Así el costo de ventas solo refleja lo vendido.'),
        paso(3, 'Gastos e ingresos devengados'),
        ul(['Seguro: 86&nbsp;400 ÷ 24 = 3&nbsp;600 por mes; en 2024, 12 meses = <b>43&nbsp;200</b>.',
            'Incobrables: la estimación final es 12&nbsp;% × 36&nbsp;575 = 4&nbsp;389; antes había 2&nbsp;000 → gasto <b>2&nbsp;389</b>.',
            'Edificio: 3&nbsp;% × 200&nbsp;000 = 6&nbsp;000 al año, pero solo hasta la venta (10 meses) → <b>5&nbsp;000</b>. El terreno no se deprecia.',
            'Equipos: (19&nbsp;000 − 1&nbsp;000) ÷ 4 = <b>4&nbsp;500</b>. Software: 10&nbsp;000 ÷ 8 = <b>1&nbsp;250</b>.',
            'Alquiler: 24&nbsp;000 ÷ 24 = 1&nbsp;000 por mes → <b>12&nbsp;000</b> en 2024 (es lo que usa el solucionario).']),
        paso(4, 'Ganancia en la venta del inmueble'),
        m(r'\text{valor en libros}=103\,900+200\,000-(18\,000+5\,000)=280\,900\qquad \ve{\text{ganancia}}=290\,000-280\,900=9\,100'),
        paso(5, 'Utilidades'),
        m(r'\text{UO}=197\,654-94\,959=102\,695\qquad \text{UAI}=102\,695-9\,600=93\,095'),
        m(r'\text{IR}=30\%\times93\,095=27\,928.5\approx27\,929\qquad \text{UN}=93\,095-27\,929=65\,166'),
        er,
        p('<b>Ojo con el enunciado:</b> según la nota (4), al 31/12/2023 quedaban 23 de los 24 meses del alquiler (23&nbsp;000), pero el estado inicial muestra 22&nbsp;000. Se sigue al solucionario: ingreso de 12&nbsp;000 en 2024 y saldo final de 10&nbsp;000.'),
    ])
    A.append(article('sl-int-%d' % N, N, 'ABC S.A., electrodomésticos (1): estado de resultados', 3, 'Examen parcial 2025-2 · Parte práctica 1, Preg. 1',
                     't-er-niveles t-er-ventas t-er-costo t-er-devengado', caso, sol, 'Ventas netas 365&nbsp;750; utilidad bruta 197&nbsp;654; utilidad operativa 102&nbsp;695; UAI 93&nbsp;095; <b>utilidad neta 65&nbsp;166</b>.')); id0 = N; N += 1

    # ECPN con tope
    CAP1 = 140000 + 16000; tope = 0.2 * CAP1
    RL = min(r(UN * 0.10), tope - 26000)
    assert (r(UN * 0.10), tope, RL) == (6517, 31200, 5200)
    # pasivos para el patrimonio del ESF
    CxP = r(0.08 * C)
    pprov = 24750 + C - CxP
    psue = 50000 * 0.9; plat = 6720 - 1050; pdiv = 18000 + 20000 - 2000
    op = [('Cobro a clientes', 60000 + VN - CxC), ('Pago a proveedores', -pprov), ('Pago de remuneraciones', -psue), ('Pago de tributos', -54000), ('Pago de luz, agua y teléfono', -plat)]
    inv = [('Cobro por venta del inmueble', 290000)]
    fi = [('Pago del préstamo bancario', -144000), ('Pago de intereses', -9600), ('Pago de dividendos', -pdiv)]
    EF = 63050 + sum(v for g in (op, inv, fi) for _, v in g)
    AC = EF + CxC - EST + 38500 + 3600 * 11
    ANC = 19000 - (9000 + 4500) + 10000 - (1250 + 1250)
    PC = CxP + 1050 + IR + 2000 + 5000 + 24000 + 10000
    RA1 = 79750 + UN - RL - 16000 - 20000
    PN = CAP1 + 26000 + RL + RA1
    assert (CxP, pprov, EF, AC, ANC, PC, PN) == (14848, 195498, 252457, 362743, 13000, 84827, 290916), (EF, AC, PC, PN)
    assert AC + ANC == PC + PN
    tab, fin = ecpn('ABC S.A.', 'Estado de cambios en el patrimonio del 1 de enero al 31 de diciembre de 2024 · en soles', (140000, 26000, 79750),
                    [('Utilidad neta del ejercicio', None, None, UN), ('Dividendos en acciones', 16000, None, -16000), ('Dividendos en efectivo', None, None, -20000),
                     ('Reserva legal (con tope)', None, RL, -RL)], PN, 'Saldos al 31 de diciembre de 2024', 'Saldos al 1 de enero de 2024')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('mo', 'Saldos iniciales: capital 140&nbsp;000, reserva 26&nbsp;000, resultados acumulados 79&nbsp;750') + '; ' + u('ve', 'utilidad neta 65&nbsp;166') + '; '
             + u('mo', 'dividendos en acciones 16&nbsp;000') + '; ' + u('na', 'dividendos en efectivo 20&nbsp;000') + '; ' + u('mo', 'reserva legal 10&nbsp;%') + '.'),
        paso(2, 'La reserva legal choca con el tope'),
        m(r'10\%\times65\,166=6\,517\qquad \text{tope}=20\%\times156\,000=31\,200'),
        m(r'26\,000+6\,517=32\,517>31\,200\ \Rightarrow\ \text{solo se registra }31\,200-26\,000=\am{5\,200}'),
        p('Esta es la trampa del caso: el 10&nbsp;% haría pasar la reserva por encima de la quinta parte del capital, así que solo se completa hasta el tope. El capital del tope ya incluye los dividendos en acciones (140&nbsp;000 + 16&nbsp;000).'),
        paso(3, 'Estado de cambios en el patrimonio'),
        tab,
        m(r'\text{RA}=79\,750+65\,166-16\,000-20\,000-5\,200=103\,716'),
    ])
    A.append(article('sl-int-%d' % N, N, 'ABC S.A., electrodomésticos (2): patrimonio con la reserva legal en el tope', 2, 'Examen parcial 2025-2 · Parte práctica 1, Preg. 2',
                     't-pn-ecpn t-er-reserva t-pn-dividendos', 'Con los datos del caso ABC S.A. (problema anterior), elabore el estado de cambios en el patrimonio de 2024 (2.50 puntos).', sol,
                     'Capital 156&nbsp;000; reserva legal 31&nbsp;200 (llega al tope); resultados acumulados 103&nbsp;716; <b>patrimonio 290&nbsp;916</b>.', goto=('sl-int-%d' % id0, 'Ver el caso completo →'))); N += 1

    rows, (O, I, F, EFc) = efe_rows(op, inv, fi, 63050, 'Efectivo al 1 de enero de 2024', 'Efectivo al 31 de diciembre de 2024', EF)
    assert (O, I, F) == (89007, 290000, -189600)
    efe = eeff('ABC S.A.', 'Estado de flujos de efectivo de 2024 (método directo) · en soles', rows, check='eff=efesf')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Hay que reconstruir cada flujo con la fórmula ' + u('az', 'saldo inicial + aumentos − saldo final') + ': cobros (CxC), pagos a proveedores (CxP), remuneraciones, LAT y dividendos (Dividendos por pagar).'),
        paso(2, 'Cobros y pagos de operación'),
        m(r'\text{cobros}=60\,000+365\,750-36\,575=389\,175'),
        m(r'\text{CxP final}=8\%\times185\,596=14\,847.68\approx14\,848\qquad \text{pagos}=24\,750+185\,596-14\,848=195\,498'),
        m(r'\text{remuneraciones}=90\%\times50\,000=45\,000\qquad \text{LAT}=6\,720-1\,050=5\,670\qquad \text{tributos}=54\,000'),
        paso(3, 'Inversión y financiamiento'),
        m(r'\text{dividendos pagados}=18\,000+20\,000-2\,000=36\,000'),
        p('Inversión: la venta del inmueble (290&nbsp;000, todo lo cobrado; la ganancia no se pone aparte). Financiamiento: préstamo (144&nbsp;000), intereses (9&nbsp;600) y dividendos (36&nbsp;000). Los dividendos en acciones no mueven efectivo.'),
        paso(4, 'Estado de flujos de efectivo'),
        efe,
    ])
    A.append(article('sl-int-%d' % N, N, 'ABC S.A., electrodomésticos (3): estado de flujos de efectivo', 2, 'Examen parcial 2025-2 · Parte práctica 1, Preg. 4',
                     't-efe-directo t-efe-devengado t-efe-criterios', 'Con los datos del caso ABC S.A., elabore el estado de flujos de efectivo de 2024 (2.50 puntos).', sol,
                     'Operación 89&nbsp;007; inversión 290&nbsp;000; financiamiento (189&nbsp;600); <b>efectivo final 252&nbsp;457</b>.', goto=('sl-int-%d' % id0, 'Ver el caso completo →'))); N += 1

    esf = eeff('ABC S.A.', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CxC, 'c-act'), ('r', 'Estimación para incobrables', -EST, 'c-act'),
        ('r', 'Existencias', 38500, 'c-act'), ('r', 'Seguro contratado por adelantado', 39600, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Equipos de cómputo', 19000, 'c-act'), ('r', 'Depreciación acumulada Equipo de cómputo', -13500, 'c-act'),
        ('r', 'Intangibles', 10000, 'c-act'), ('r', 'Amortización acumulada Intangibles', -2500, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Cuentas por pagar comerciales', CxP, 'c-pas'), ('r', 'Otras cuentas por pagar (LAT)', 1050, 'c-pas'), ('r', 'Tributos por pagar', IR, 'c-pas'),
        ('r', 'Dividendos por pagar', 2000, 'c-pas'), ('r', 'Remuneraciones por pagar', 5000, 'c-pas'), ('r', 'Préstamo bancario (vence en 2025)', 24000, 'c-pas'),
        ('r', 'Alquiler cobrado por adelantado', 10000, 'c-pas'), ('s', 'Total pasivo corriente', PC), ('s', 'Total pasivo', PC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + fin[3], 'tpp')], check='ta=tpp')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Dados: ' + u('az', 'existencias 38&nbsp;500') + ', ' + u('az', 'CxC = 10&nbsp;% de las ventas netas') + ', ' + u('az', 'estimación = 12&nbsp;% de la CxC') + ', ' + u('na', 'CxP = 8&nbsp;% de las compras') + ', '
             + u('na', 'dividendos por pagar 2&nbsp;000') + '. El resto sale del ER, del ECPN y del EFE.'),
        paso(2, 'Activos'),
        ul(['Seguro: quedan 11 meses (enero a noviembre de 2025) × 3&nbsp;600 = 39&nbsp;600, todo corriente. El saldo que en 2023 era no corriente ahora vence dentro de 12 meses.',
            'El inmueble ya no está: se vendió (sale el terreno, el edificio y toda su depreciación).',
            'Equipos: depreciación acumulada 9&nbsp;000 + 4&nbsp;500 = 13&nbsp;500. Intangible: amortización 1&nbsp;250 + 1&nbsp;250 = 2&nbsp;500.']),
        paso(3, 'Pasivos'),
        ul(['Remuneraciones por pagar: 10&nbsp;% × 50&nbsp;000 = 5&nbsp;000. LAT por pagar: 1&nbsp;050. Tributos por pagar: el impuesto de 2024 (27&nbsp;929).',
            'Préstamo: 144&nbsp;000 + 24&nbsp;000 − 144&nbsp;000 = 24&nbsp;000; en 2023 era de largo plazo, ahora vence en 2025: corriente.',
            'Alquiler cobrado por adelantado: 22&nbsp;000 − 12&nbsp;000 = 10&nbsp;000.']),
        paso(4, 'Estado de situación financiera'),
        esf,
        m(r'\az{375\,743}=\na{84\,827}+\mo{290\,916}\ \checkmark'),
    ])
    A.append(article('sl-int-%d' % N, N, 'ABC S.A., electrodomésticos (4): estado de situación financiera', 3, 'Examen parcial 2025-2 · Parte práctica 1, Preg. 3',
                     't-int-cuadre t-int-ajustes', 'Con los datos del caso ABC S.A., elabore el estado de situación financiera al 31 de diciembre de 2024 (5.00 puntos).', sol,
                     'Activo corriente 362&nbsp;743; activo no corriente 13&nbsp;000; <b>total 375&nbsp;743</b> = pasivo 84&nbsp;827 + patrimonio 290&nbsp;916.',
                     err='<b>En el solucionario:</b> las cuentas son correctas, pero deja decimales aunque el examen pide redondear a la unidad (cuentas por pagar 14&nbsp;847.68, impuesto 27&nbsp;928.50, efectivo 252&nbsp;456.68, total 375&nbsp;742.68). '
                         'En el enunciado, el alquiler cobrado por adelantado inicial (22&nbsp;000) no coincide con la nota (4), que da 23&nbsp;000; con 23&nbsp;000 el estado inicial no cuadraría.', bad=True,
                     goto=('sl-int-%d' % id0, 'Ver el caso completo →'))); N += 1

    # ======================= 2025-1 =======================
    D2 = 2
    esf0 = eeff('Cía ABC', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 11700, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 3000, 'c-act'), ('r', 'Inventarios', 5000, 'c-act'),
        ('r', 'Seguros contratados por adelantado CP', 2400, 'c-act'), ('s', 'Total activo corriente', 22100), ('g', 'Activo no corriente'),
        ('r', 'Equipos varios', 15000, 'c-act'), ('r', 'Depreciación acumulada Equipos', -4800, 'c-act'), ('r', 'Vehículos', 40000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -10000, 'c-act'),
        ('s', 'Total activo no corriente', 40200), ('t', 'Total activo', 62300, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Impuesto a la renta por pagar', 4700, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 3400, 'c-pas'), ('r', 'Sueldos por pagar', 4200, 'c-pas'),
        ('r', 'Alquiler cobrado por adelantado', 1800, 'c-pas'), ('s', 'Total pasivo corriente', 14100),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 30000, 'c-pn'), ('r', 'Reserva legal', 200, 'c-pn'), ('r', 'Resultados acumulados', 18000, 'c-pn'), ('s', 'Total patrimonio neto', 48200),
        ('t', 'Total pasivo y patrimonio neto', 62300, 'tpp')], check='ta=tpp')
    fin24 = simple(['Saldos al 31/12/2024', 'S/'], [['Cuentas por cobrar comerciales', '8&nbsp;000'], ['Inventarios', '1&nbsp;400'], ['Seguros contratados por adelantado CP', '4&nbsp;750'],
                   ['Cuentas por pagar comerciales', '8&nbsp;800'], ['Sueldos por pagar', '7&nbsp;000'], ['Alquiler cobrado por adelantado', '2&nbsp;950']])
    opdado = simple(['Actividades de operación de 2024 (dadas)', 'S/'], [['Cobro de clientes (de cuentas por cobrar comerciales)', '58&nbsp;000'], ['Pago a proveedores (de cuentas por pagar comerciales)', '(2&nbsp;400)'],
                    ['Pago de sueldos', '(1&nbsp;000)'], ['Pago de seguros', '(3&nbsp;700)'], ['Cobro de alquileres', '2&nbsp;300'], ['TOT', 'Total', '53&nbsp;200']])
    caso = ('<p>La Cía ABC comercializa artículos deportivos. Se dan su estado de situación financiera al 31 de diciembre de 2023, algunos saldos al 31 de diciembre de 2024 y algunas actividades de operación de 2024 '
            '(redondee a dos decimales).</p>' + esf0 + fin24 + opdado +
            '<p><b>Información adicional de 2024:</b></p><ol><li>Los socios aportan en efectivo S/&nbsp;20&nbsp;000.</li><li>Se perdió mercadería en un robo por S/&nbsp;500.</li>'
            '<li>Los vehículos se deprecian a una tasa anual de 25&nbsp;%, sin valor residual.</li>'
            '<li>Los equipos varios tienen valor residual de S/&nbsp;3&nbsp;000 y tasa anual de depreciación de 20&nbsp;%. El 01 de julio de 2024 se vendieron todos los equipos al contado por S/&nbsp;5&nbsp;000.</li>'
            '<li>El 01 de febrero de 2024 se compraron al contado equipos de cómputo de S/&nbsp;14&nbsp;000, valor residual S/&nbsp;2&nbsp;000 y tasa de depreciación anual de 10&nbsp;%.</li>'
            '<li>El 01 de agosto de 2024 se recibió un préstamo bancario de S/&nbsp;50&nbsp;000 al 2&nbsp;% mensual sobre el monto del préstamo. El 30 de enero de 2026 se cancelarán el préstamo y sus intereses.</li>'
            '<li>Las compras y ventas de mercadería del periodo al crédito fueron S/&nbsp;7&nbsp;800 y S/&nbsp;63&nbsp;000.</li>'
            '<li>Reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital social; impuesto a la renta 29.5&nbsp;%.</li>'
            '<li>Se declararon dividendos por S/&nbsp;3&nbsp;200, que se pagarán en marzo de 2025.</li></ol>'
            '<p><b>Se solicita</b> completar: a) estado de situación financiera al 31/12/2024; b) estado de resultados de 2024 (sin separar gastos de administración y de ventas); c) estado de cambios en el patrimonio neto de 2024; d) estado de flujos de efectivo de 2024. Parte I: 12 puntos.</p>')
    V = 8000 - 3000 + 58000; C = 8800 - 3400 + 2400
    assert (V, C) == (63000, 7800)
    CV = 5000 + C - 500 - 1400; UB = V - CV
    d_eq = round((15000 - 3000) * 0.2 * 6 / 12, 2); vl = 15000 - 4800 - d_eq; perd = vl - 5000
    d_cp = round((14000 - 2000) * 0.10 * 11 / 12, 2)
    alq = 1800 + 2300 - 2950; seg = 2400 + 3700 - 4750; sue = 7000 - 4200 + 1000
    ops = [('Pérdida de mercaderías por robo', -500, 'c-gas'), ('Depreciación de vehículos', -10000, 'c-gas'), ('Depreciación de equipos varios (6 meses)', -d_eq, 'c-gas'),
           ('Depreciación de equipos de cómputo (11 meses)', -d_cp, 'c-gas'), ('Ingreso por alquileres', alq, 'c-ing'), ('Gasto de seguros', -seg, 'c-gas'),
           ('Pérdida en venta de activo fijo', -perd, 'c-gas'), ('Gasto de sueldos', -sue, 'c-gas')]
    TO = round(sum(x[1] for x in ops), 2); UO = UB + TO
    INT = round(50000 * 0.02 * 5, 2); UAI = round(UO - INT, 2); IR = round(UAI * 0.295 + 1e-9, 2); UN = UAI - IR
    assert (CV, UB, d_eq, perd, d_cp, alq, seg, sue, TO, UO, UAI, IR, round(UN, 2)) == (10900, 52100, 1200, 4000, 1100, 1150, 1350, 3800, -20800, 31300, 26300, 7758.5, 18541.5)
    er = eeff('Cía ABC', 'Estado de resultados del 1 de enero al 31 de diciembre de 2024 · en soles',
              [('r', 'Ventas', V, 'c-ing'), ('g', 'Costo de ventas'), ('r', 'Inventario inicial', 5000, 'c-ccv', 'i2'), ('r', 'Compras', C, 'c-ccv', 'i2'), ('r', 'Mercadería robada (no se vendió)', -500, 'c-ccv', 'i2'),
               ('r', 'Inventario final', -1400, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Gastos e ingresos de operación')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total gastos e ingresos de operación', TO), ('s', 'Utilidad operativa', UO), ('g', 'Otras partidas'),
               ('r', 'Gasto por intereses (5 meses)', -INT, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Es un caso «al revés»: te dan los ' + u('az', 'saldos finales') + ' y los ' + u('az', 'cobros y pagos') + ', y tú deduces lo devengado. ' + u('ma', 'Robo 500') + '; '
             + u('ve', 'venta de equipos el 01/07 por 5&nbsp;000') + '; ' + u('az', 'equipos de cómputo desde el 01/02') + '; ' + u('na', 'préstamo de 50&nbsp;000 desde el 01/08 al 2&nbsp;% mensual') + '; IR 29.5&nbsp;%.'),
        paso(2, 'Ventas y compras con las cuentas por cobrar y por pagar'),
        m(r'\text{saldo final}=\text{inicial}+\text{aumentos}-\text{cobros}\ \Rightarrow\ \ve{\text{ventas}}=8\,000-3\,000+58\,000=63\,000\qquad \text{compras}=8\,800-3\,400+2\,400=7\,800'),
        p('Coinciden con el dato 7 del enunciado: buena señal.'),
        m(r'\text{CV}=5\,000+7\,800-500-1\,400=10\,900\qquad \text{UB}=63\,000-10\,900=52\,100'),
        paso(3, 'Lo devengado a partir de los saldos'),
        m(r'\ma{\text{sueldos}}=7\,000-4\,200+1\,000=3\,800\qquad \ma{\text{seguros}}=2\,400+3\,700-4\,750=1\,350\qquad \ve{\text{alquileres}}=1\,800+2\,300-2\,950=1\,150'),
        p('Gasto: la deuda final menos la inicial más lo pagado. Seguros: lo que había más lo pagado menos lo que queda. Alquiler ganado: lo que se debía de servicio más lo cobrado menos lo que aún se debe.'),
        paso(4, 'Depreciación y venta de equipos'),
        m(r'\text{vehículos}=25\%\times40\,000=10\,000\qquad \text{equipos}=(15\,000-3\,000)\times20\%\times\tfrac{6}{12}=1\,200\qquad \text{cómputo}=(14\,000-2\,000)\times10\%\times\tfrac{11}{12}=1\,100'),
        m(r'\text{valor en libros}=15\,000-(4\,800+1\,200)=9\,000\qquad \ma{\text{pérdida}}=5\,000-9\,000=-4\,000'),
        paso(5, 'Intereses, impuesto y utilidad neta'),
        m(r'\text{intereses}=2\%\times50\,000\times5=5\,000\qquad \text{UAI}=31\,300-5\,000=26\,300'),
        m(r'\text{IR}=29.5\%\times26\,300=7\,758.50\qquad \text{UN}=18\,541.50'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Cía ABC, artículos deportivos (1): estado de resultados a partir de saldos', 3, 'Examen parcial 2025-1 · Parte I, b',
                     't-er-niveles t-er-devengado t-efe-devengado', caso, sol, 'Ventas 63&nbsp;000; utilidad bruta 52&nbsp;100; utilidad operativa 31&nbsp;300; UAI 26&nbsp;300; <b>utilidad neta 18&nbsp;541.50</b>.',
                     err='<b>En la plantilla del examen:</b> el formato del estado de resultados trae impresa una tasa de 30.0&nbsp;%, pero el dato 8 dice 29.5&nbsp;%. El solucionario usa 29.5&nbsp;% (correcto). En el ECPN la plantilla dice «Saldo inicial al 31 de diciembre 2024» en lugar de saldo final.', bad=True)); id1 = N; N += 1

    RL = round(UN * 0.10 + 1e-9, 2); CAP1 = 50000
    assert 200 + RL <= 0.2 * CAP1
    RA1 = 18000 - 3200 + UN - RL; PN = CAP1 + 200 + RL + RA1
    op = [('Cobro de clientes', 58000), ('Pago a proveedores', -2400), ('Pago de sueldos', -1000), ('Pago de seguros', -3700), ('Cobro de alquileres por adelantado', 2300)]
    inv = [('Cobro por venta de equipos', 5000), ('Pago por compra de equipos de cómputo', -14000)]
    fi = [('Aporte de capital en efectivo', 20000), ('Préstamo bancario recibido', 50000)]
    EF = 11700 + sum(v for g in (op, inv, fi) for _, v in g)
    AC = EF + 8000 + 1400 + 4750; ANC = 40000 - 20000 + 14000 - d_cp
    PC = 4700 + IR + 8800 + 7000 + 2950 + 3200; PNC = 50000 + INT
    assert (round(RL, 2), round(PN, 2), EF, AC, ANC, round(PC, 2), PNC) == (1854.15, 83541.5, 125900, 140050, 32900, 34408.5, 55000)
    assert abs(AC + ANC - (PC + PNC + PN)) < 0.005
    tab, fin = ecpn('Cía ABC', 'Estado de cambios en el patrimonio neto de 2024 · en soles', (30000, 200, 18000),
                    [('Aporte de capital', 20000, None, None), ('Dividendos declarados', None, None, -3200), ('Utilidad neta del ejercicio', None, None, UN), ('Reserva legal (10 %)', None, RL, -RL)],
                    PN, 'Saldos al 31 de diciembre de 2024', 'Saldos al 1 de enero de 2024', dec=D2)
    rows, (O, I, F, _) = efe_rows(op, inv, fi, 11700, 'Efectivo al 1 de enero de 2024', 'Efectivo al 31 de diciembre de 2024', EF)
    efe = eeff('Cía ABC', 'Estado de flujos de efectivo de 2024 (método directo) · en soles', rows, check='eff=efesf', dec=D2)
    esf = eeff('Cía ABC', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 8000, 'c-act'), ('r', 'Inventarios', 1400, 'c-act'),
        ('r', 'Seguros contratados por adelantado CP', 4750, 'c-act'), ('s', 'Total activo corriente', AC), ('g', 'Activo no corriente'),
        ('r', 'Vehículos', 40000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -20000, 'c-act'), ('r', 'Equipos de cómputo', 14000, 'c-act'), ('r', 'Depreciación acumulada Equipos de cómputo', -d_cp, 'c-act'),
        ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Impuesto a la renta por pagar', 4700 + IR, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 8800, 'c-pas'), ('r', 'Sueldos por pagar', 7000, 'c-pas'),
        ('r', 'Alquiler cobrado por adelantado', 2950, 'c-pas'), ('r', 'Dividendos por pagar', 3200, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo bancario LP (vence el 30/01/2026)', 50000, 'c-pas'), ('r', 'Intereses por pagar LP', INT, 'c-pas'), ('s', 'Total pasivo no corriente', PNC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + PNC + fin[3], 'tpp')], check='ta=tpp', dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('mo', 'Aporte de 20&nbsp;000 en efectivo') + '; ' + u('na', 'dividendos de 3&nbsp;200 por pagar en 2025') + '; ' + u('ve', 'utilidad neta 18&nbsp;541.50') + ' (problema anterior); '
             + u('az', 'venta y compra de equipos') + '; ' + u('na', 'préstamo e intereses que se pagan en 2026') + '.'),
        paso(2, 'Estado de cambios en el patrimonio neto'),
        m(r'10\%\times18\,541.50=1\,854.15\qquad \text{tope}=20\%\times50\,000=10\,000\ \checkmark'),
        tab,
        paso(3, 'Estado de flujos de efectivo'),
        p('Operación ya viene dada (53&nbsp;200). Inversión: venta de equipos (+5&nbsp;000) y compra de cómputo (−14&nbsp;000). Financiamiento: aporte (+20&nbsp;000) y préstamo (+50&nbsp;000). '
          'Ni los intereses ni el impuesto ni los dividendos se pagaron en 2024.'),
        efe,
        paso(4, 'Estado de situación financiera'),
        p('El préstamo y sus intereses se pagan el 30/01/2026, a más de 12 meses del cierre: van en el pasivo <b>no corriente</b>. El impuesto por pagar acumula el de 2023 (no se pagó) y el de 2024: 4&nbsp;700 + 7&nbsp;758.50.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Cía ABC, artículos deportivos (2): patrimonio, flujo de efectivo y situación financiera', 2, 'Examen parcial 2025-1 · Parte I, a, c y d',
                     't-pn-ecpn t-efe-directo t-int-cuadre', 'Con los datos de la Cía ABC (problema anterior), complete el estado de cambios en el patrimonio neto, el estado de flujos de efectivo y el estado de situación financiera de 2024.', sol,
                     'Patrimonio 83&nbsp;541.50 (capital 50&nbsp;000, reserva 2&nbsp;054.15, resultados acumulados 31&nbsp;487.35); efectivo final 125&nbsp;900; <b>total activo 172&nbsp;950</b>.', goto=('sl-int-%d' % id1, 'Ver el caso completo →'))); N += 1

    # ======================= 2025-0 (opción múltiple) =======================
    ec = ('<div class="ctab-wrap"><table class="ctab eeff sticky"><caption>LA 27 Y LA 28 S.A.C.<small>Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2023 · en soles</small></caption>'
          '<thead><tr><th>Concepto</th><th class="n">Capital social</th><th class="n">Reserva legal</th><th class="n">Otras reservas</th><th class="n">Resultados acumulados</th></tr></thead><tbody>'
          '<tr class="sub"><td>Saldo al 1 de enero de 2023</td><td class="n">160&nbsp;000</td><td class="n">30&nbsp;400</td><td class="n">1&nbsp;600</td><td class="n">24&nbsp;500</td></tr>'
          '<tr><td>Resultados del ejercicio</td><td class="n"></td><td class="n"></td><td class="n"></td><td class="n">32&nbsp;000</td></tr>'
          '<tr><td>Aportes de capital</td><td class="n">10&nbsp;000</td><td class="n"></td><td class="n"></td><td class="n"></td></tr>'
          '<tr><td>Transferencia a reserva legal</td><td class="n"></td><td class="n">3&nbsp;200</td><td class="n"></td><td class="n">(3&nbsp;200)</td></tr>'
          '<tr><td>Declaración de dividendos</td><td class="n"></td><td class="n"></td><td class="n"></td><td class="n">(20&nbsp;000)</td></tr>'
          '<tr class="tot"><td>Saldo al 31 de diciembre de 2023</td><td class="n">170&nbsp;000</td><td class="n">33&nbsp;600</td><td class="n">1&nbsp;600</td><td class="n">33&nbsp;300</td></tr>'
          '</tbody></table></div>\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>')
    assert 24500 + 32000 - 3200 - 20000 == 33300 and 0.2 * 170000 - 30400 == 3600
    enun = ('Preguntas del examen parcial 2025-0 (16 preguntas objetivas, sin puntos en contra) que tratan los temas de esta unidad.<ol>'
            '<li><b>Preg. 1 (1 punto).</b> De XYZ S.A. se sabe: capital social al 31/12/24 S/&nbsp;500; resultados acumulados al 01/01/24 S/&nbsp;400; ingresos totales de 2024 S/&nbsp;3&nbsp;600; gastos totales de 2024 (incluyen el impuesto a la renta) S/&nbsp;3&nbsp;200. Determine el patrimonio neto total al 31/12/24. a) S/&nbsp;1&nbsp;300 b) S/&nbsp;1&nbsp;200 c) S/&nbsp;900 d) S/&nbsp;1&nbsp;100</li>'
            '<li><b>Preg. 2 (1 punto).</b> El 1 de enero de 2024 se compró al contado un seguro por S/&nbsp;1&nbsp;200 por un año. Se debe: a) registrar S/&nbsp;1&nbsp;200 como gasto en enero porque ya se pagó; b) registrar el seguro devengado por S/&nbsp;100 cada mes hasta que se cumpla el año; c) registrar S/&nbsp;1&nbsp;200 como gasto al 30 de junio; d) no registrar nada hasta el 31 de diciembre.</li>'
            '<li><b>Preg. 5 (1 punto).</b> Estado financiero que no se elabora sobre la base del devengado: a) situación financiera; b) cambios en el patrimonio neto; c) flujos de efectivo; d) resultados.</li>'
            '<li><b>Preg. 6 (1 punto).</b> Registro contable que implica una disminución patrimonial: a) constitución de reserva legal; b) capitalización de utilidades; c) declaración de dividendos; d) pago de dividendos.</li>'
            '<li><b>Preg. 7 (1.5 puntos).</b> Operaciones de 2025 de una comercializadora de cinturones: el 01/01 negocia un préstamo de S/&nbsp;180&nbsp;000, desembolsado el 1 de febrero, que se paga en 5 cuotas semestrales desde el 1 de junio y devenga intereses de S/&nbsp;200 mensuales que se pagan desde el 1 de octubre; '
            'el 05/01 contrata y paga un seguro de S/&nbsp;12&nbsp;000, vigente desde el 1 de febrero por 6 meses; el 05/01 paga S/&nbsp;3&nbsp;000 por alquilar un local para un evento que se realizó en marzo. Marque la afirmación <b>incorrecta</b>: '
            'a) El ER de marzo incluye gastos de alquiler por S/&nbsp;1&nbsp;000 y de seguros por S/&nbsp;2&nbsp;000. b) El EFE de enero incluye pagos de alquileres por S/&nbsp;3&nbsp;000 y de seguros por S/&nbsp;12&nbsp;000. '
            'c) El ESF al 31 de marzo muestra obligaciones financieras de corto plazo por S/&nbsp;72&nbsp;000 y de largo plazo por S/&nbsp;108&nbsp;000. d) El ESF al 31 de mayo muestra intereses por pagar por S/&nbsp;800 y seguros pagados por adelantado por S/&nbsp;4&nbsp;000.</li>'
            '<li><b>Preg. 8 (1.5 puntos).</b> Con el estado de cambios en el patrimonio neto de abajo, la afirmación correcta en todos los casos es: a) el impuesto a la renta de 2023 asciende a S/&nbsp;9&nbsp;490; b) el importe máximo a transferir a reserva legal en 2023 asciende a S/&nbsp;3&nbsp;600; '
            'c) el EFE de 2023 incluye aportes de accionistas en mercadería por S/&nbsp;10&nbsp;000; d) el EFE de 2023 incluye pago de dividendos por S/&nbsp;20&nbsp;000.</li>'
            '<li><b>Preg. 9 (1 punto).</b> Al 01/01/2024, Capital social y Reserva legal de ALBORADA S.A. ascendían a S/&nbsp;200&nbsp;000 y S/&nbsp;39&nbsp;500. La utilidad neta de 2024 fue S/&nbsp;50&nbsp;000 y a mitad de año hubo un aporte en efectivo de S/&nbsp;20&nbsp;000. Reserva legal: 10&nbsp;%. Al 31/12/2024: '
            'a) se carga a Resultados acumulados y se abona a Reserva legal S/&nbsp;500; b) se abona a Resultados acumulados y se carga a Reserva legal S/&nbsp;4&nbsp;500; c) se carga a Resultados acumulados y se abona a Reserva legal S/&nbsp;4&nbsp;500; d) se carga a Resultado del ejercicio y se abona a Reserva legal S/&nbsp;4&nbsp;500.</li></ol>' + ec)
    enun = mcfmt(enun)
    sol = '\n'.join([
        paso(1, 'Preg. 1: el patrimonio sin hacer el balance'),
        m(r'\text{utilidad neta}=3\,600-3\,200=400\qquad \mo{\text{PN}}=500+400+400=1\,300'),
        p('Los gastos totales ya incluyen el impuesto, así que 400 es la utilidad neta. Respuesta: <b>a</b>.'),
        paso(2, 'Preg. 2 y 5: devengado'),
        p('El seguro se usa mes a mes: 1&nbsp;200 ÷ 12 = 100 de gasto por mes (<b>b</b>). El único estado que no se hace con el devengado, sino con lo cobrado y pagado, es el de <b>flujos de efectivo</b> (<b>c</b>).'),
        paso(3, 'Preg. 6: qué baja el patrimonio'),
        p('La reserva legal y la capitalización solo trasladan cifras dentro del patrimonio. La <b>declaración</b> de dividendos sí lo disminuye (nace un pasivo, Dividendos por pagar). El <b>pago</b> después solo baja efectivo y ese pasivo. Respuesta: <b>c</b>.'),
        paso(4, 'Preg. 7: buscar la afirmación falsa'),
        ul(['a) El evento fue en marzo: todo el alquiler (3&nbsp;000) es gasto de marzo, no 1&nbsp;000. Seguro: 12&nbsp;000 ÷ 6 = 2&nbsp;000 por mes. <b>Falsa</b>.',
            'b) En enero se pagaron los 3&nbsp;000 y los 12&nbsp;000: verdadera.',
            'c) Cuotas de 180&nbsp;000 ÷ 5 = 36&nbsp;000; en los 12 meses siguientes al 31/03 vencen dos (junio y diciembre) = 72&nbsp;000 corrientes y 108&nbsp;000 no corrientes: verdadera.',
            'd) Intereses de febrero a mayo: 4 × 200 = 800; seguro: quedan junio y julio = 4&nbsp;000: verdadera.']),
        p('Respuesta: <b>a</b>.'),
        paso(5, 'Preg. 8: leer un ECPN'),
        m(r'\text{tope}=20\%\times170\,000=34\,000\qquad \text{máximo a transferir}=34\,000-30\,400=3\,600'),
        p('b) es correcta siempre. a) No se puede saber la tasa del impuesto (con 29.5&nbsp;% sería 13&nbsp;390). c) Un aporte en mercadería no es flujo de efectivo (y el ECPN no dice que fue en mercadería). d) Declarar no es pagar: los dividendos pueden seguir por pagar. Respuesta: <b>b</b>.'),
        paso(6, 'Preg. 9: reserva legal con tope'),
        m(r'10\%\times50\,000=5\,000\qquad \text{tope}=20\%\times220\,000=44\,000\qquad 44\,000-39\,500=\am{4\,500}'),
        p('Solo cabe 4&nbsp;500. El asiento carga (Debe) Resultados acumulados y abona (Haber) Reserva legal. Respuesta: <b>c</b>. La a) mide el tope con el capital inicial (20&nbsp;% × 200&nbsp;000 = 40&nbsp;000; 40&nbsp;000 − 39&nbsp;500 = 500) y olvida el aporte; la b) invierte el asiento; la d) usa la cuenta «Resultado del ejercicio».'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Opción múltiple: patrimonio, devengado, flujo de efectivo y tope de la reserva', 2, 'Examen parcial 2025-0 · Preg. 1, 2, 5–9',
                     't-pn-dividendos t-er-reserva t-er-devengado t-efe-devengado', enun, sol, '1 a · 2 b · 5 c · 6 c · 7 a · 8 b · 9 c.')); N += 1

    # ======================= 2024-2 (Parte I, Cía ABC, primer semestre) =======================
    D2 = 2
    esf0 = eeff('Compañía ABC', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 156700, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 40000, 'c-act'), ('r', 'Mercadería', 20000, 'c-act'), ('s', 'Total activo corriente', 216700),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres (nota A)', 50000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -22500, 'c-act'),
        ('r', 'Vehículo (nota A)', 10000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -1200, 'c-act'), ('s', 'Total activo no corriente', 36300), ('t', 'Total activo', 253000, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Cuentas por pagar comerciales', 20000, 'c-pas'), ('s', 'Total pasivo corriente', 20000),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo por pagar largo plazo (nota B)', 100000, 'c-pas'), ('r', 'Interés por pagar largo plazo (nota B)', 2000, 'c-pas'), ('s', 'Total pasivo no corriente', 102000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 80000, 'c-pn'), ('r', 'Reserva legal', 15000, 'c-pn'), ('r', 'Resultado acumulado', 36000, 'c-pn'), ('s', 'Total patrimonio neto', 131000),
        ('t', 'Total pasivo y patrimonio', 253000, 'tpp')], check='ta=tpp', dec=D2)
    assert 156700 + 40000 + 20000 == 216700 and 50000 - 22500 + 10000 - 1200 == 36300 and 20000 + 102000 + 131000 == 253000
    notaA = simple(['Activo fijo', 'Costo', 'Tasa de depreciación anual', 'Fecha de adquisición', 'Depreciación acumulada al 31/12/2023'],
                   [['Muebles y enseres', '50&nbsp;000.00', '15&nbsp;%', '01/01/2021', '22&nbsp;500.00'], ['Vehículo 1', '10&nbsp;000.00', '6&nbsp;%', '01/01/2022', '1&nbsp;200.00'],
                    ['TOT', 'Total', '60&nbsp;000.00', '', '', '23&nbsp;700.00']])
    movs = simple(['Movimiento de efectivo del primer semestre de 2024', 'S/'], [
        ['a) 01/05/2024 · Se vende el vehículo 1', '24&nbsp;000.00'], ['b) 15/06/2024 · Se cobra a un cliente (del saldo al 31 de diciembre de 2023)', '1&nbsp;000.00'],
        ['c) 30/06/2024 · Se cobran ventas del periodo (ver ítem 2)', '100&nbsp;000.00'], ['TOT', 'Total de aumento de efectivo', '125&nbsp;000.00'],
        ['d) 01/02/2024 · Se compra un terreno', '(80&nbsp;000.00)'], ['e) 15/04/2024 · Se paga a proveedores (del saldo al 31 de diciembre de 2023)', '(13&nbsp;000.00)'],
        ['f) 30/06/2024 · Sueldos del personal, pago por 5 meses (los sueldos ascienden a S/&nbsp;10&nbsp;000 mensuales; quedó pendiente el mes de junio)', '(50&nbsp;000.00)'],
        ['g) 30/06/2024 · Se pagan compras del periodo (ver ítem 3)', '(10&nbsp;000.00)'], ['TOT', 'Total de disminución de efectivo', '(153&nbsp;000.00)']])
    caso = ('<p>La Compañía ABC comercializa diversos productos deportivos. Con su estado de situación financiera al 31 de diciembre de 2023 y la información adicional, prepare los estados financieros del '
            '<b>primer semestre de 2024</b> (redondee a dos decimales).</p>' + esf0 +
            '<p><b>(nota A) Detalle del activo fijo:</b></p>' + notaA +
            '<p><b>(nota B)</b> Corresponde a un préstamo bancario recibido el 01 de diciembre de 2023 por S/&nbsp;100&nbsp;000, con un interés mensual de S/&nbsp;2&nbsp;000. '
            'El préstamo se cancelará el 31 de julio de 2025, con sus respectivos intereses.</p>'
            '<p><b>Registros del primer semestre de 2024:</b></p><p><b>Ítem 1)</b> Movimiento de efectivo del semestre:</p>' + movs +
            '<ol start="2"><li>Las ventas del semestre ascendieron a S/&nbsp;150&nbsp;000: S/&nbsp;100&nbsp;000 al contado y S/&nbsp;50&nbsp;000 al crédito. Las ventas al crédito aún no se cobran al 30 de junio de 2024.</li>'
            '<li>Las compras del semestre ascendieron a S/&nbsp;50&nbsp;000: S/&nbsp;10&nbsp;000 al contado y S/&nbsp;40&nbsp;000 al crédito. Las compras al crédito aún no se pagan al 30 de junio de 2024.</li>'
            '<li>El monto asignado para los incobrables del primer semestre asciende a S/&nbsp;5&nbsp;000.</li>'
            '<li>El inventario físico final de mercaderías al 30 de junio de 2024 asciende a S/&nbsp;40&nbsp;000.</li>'
            '<li>Impuesto a la renta del 29.5&nbsp;%, por pagar en marzo de 2025.</li>'
            '<li>El 30 de junio se declaran dividendos por S/&nbsp;8&nbsp;000, a pagarse el próximo semestre; se capitalizan utilidades por S/&nbsp;17&nbsp;000, y la reserva legal del periodo es 10&nbsp;%.</li></ol>'
            '<p><b>Se solicita</b> (Parte I, 12 puntos): a) estado de situación financiera al 30 de junio de 2024, clasificado en corriente y no corriente (5 puntos); '
            'b) estado de resultados del semestre, sin separar los gastos de operación en administración, ventas y otros (2.75 puntos); c) estado de cambios en el patrimonio neto (2 puntos); d) estado de flujos de efectivo (2.25 puntos).</p>')
    EF = 156700 + 125000 - 153000
    CV = 20000 + 50000 - 40000; UB = 150000 - CV
    dME = 50000 * 0.15 * 6 / 12; dV = 10000 * 0.06 / 12 * 4; vlV = 10000 - (1200 + dV); gan = 24000 - vlV
    ops = [('Depreciación de muebles y enseres (6 meses)', -dME, 'c-gas'), ('Depreciación del vehículo 1 (enero a abril)', -dV, 'c-gas'),
           ('Ganancia en venta del vehículo 1', gan, 'c-ing'), ('Gasto de sueldos (6 meses)', -60000, 'c-gas'), ('Gasto por incobrables', -5000, 'c-gas')]
    TO = sum(x[1] for x in ops); UO = UB + TO; INT = 2000 * 6; UAI = UO - INT; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (EF, CV, UB, dME, dV, vlV, gan, TO, UO, UAI, IR, UN) == (128700, 30000, 120000, 3750, 200, 8600, 15400, -53550, 66450, 54450, 16062.75, 38387.25)
    er = eeff('Compañía ABC', 'Estado de resultados del 1 de enero al 30 de junio de 2024 · en soles',
              [('r', 'Ventas', 150000, 'c-ing'), ('g', 'Costo de ventas'), ('r', 'Inventario inicial', 20000, 'c-ccv', 'i2'), ('r', 'Compras', 50000, 'c-ccv', 'i2'),
               ('r', 'Inventario final', -40000, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Gastos e ingresos de operación')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total gastos e ingresos de operación', TO), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'),
               ('r', 'Gasto por intereses (6 × 2 000)', -INT, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('El periodo es un <b>semestre</b> (6 meses): toda depreciación, sueldo o interés se cuenta por 6 meses. ' + u('ve', 'Ventas 150&nbsp;000') + ' (50&nbsp;000 sin cobrar); '
             + u('ma', 'compras 50&nbsp;000') + ' (40&nbsp;000 sin pagar); ' + u('ma', 'sueldos de 10&nbsp;000 al mes') + ' con junio pendiente; ' + u('az', 'vehículo vendido el 01/05') + '; '
             + u('na', 'interés de 2&nbsp;000 al mes') + ' que se paga recién en 2025; ' + u('ma', 'incobrables 5&nbsp;000') + '; IR 29.5&nbsp;%.'),
        paso(2, 'Costo de ventas por sistema periódico'),
        m(r'\text{CV}=\underbrace{20\,000}_{\text{II}}+\underbrace{50\,000}_{\text{compras}}-\underbrace{40\,000}_{\text{IF}}=30\,000\qquad \text{UB}=150\,000-30\,000=120\,000'),
        p('Las compras van completas (al contado y al crédito): el devengado no mira si ya se pagó.'),
        paso(3, 'Depreciación del semestre y venta del vehículo'),
        m(r'\text{muebles}=50\,000\times15\%\times\tfrac{6}{12}=3\,750\qquad \text{vehículo}=10\,000\times6\%\times\tfrac{4}{12}=200'),
        p('El vehículo se vendió el 1 de mayo: solo se deprecia enero, febrero, marzo y abril. Después, se da de baja con toda su depreciación acumulada.'),
        m(r'\text{valor en libros}=10\,000-(1\,200+200)=8\,600\qquad \ve{\text{ganancia}}=24\,000-8\,600=15\,400'),
        paso(4, 'Sueldos, incobrables e intereses'),
        m(r'\ma{\text{sueldos}}=6\times10\,000=60\,000\qquad \ma{\text{incobrables}}=5\,000\qquad \text{intereses}=6\times2\,000=12\,000'),
        p('Se pagaron 50&nbsp;000 de sueldos, pero el gasto es de 6 meses: junio queda como sueldos por pagar. Los intereses tampoco se pagaron: se devengan y se acumulan.'),
        paso(5, 'Impuesto y utilidad neta'),
        m(r'\text{UO}=120\,000-53\,550=66\,450\qquad \text{UAI}=66\,450-12\,000=54\,450'),
        m(r'\text{IR}=29.5\%\times54\,450=16\,062.75\qquad \text{UN}=54\,450-16\,062.75=\am{38\,387.25}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Compañía ABC, primer semestre (1): estado de resultados', 3, 'Examen parcial 2024-2 · Parte I, b',
                     't-er-niveles t-er-costo t-er-devengado', caso, sol, 'Costo de ventas 30&nbsp;000; utilidad bruta 120&nbsp;000; utilidad operativa 66&nbsp;450; UAI 54&nbsp;450; IR 16&nbsp;062.75; <b>utilidad neta 38&nbsp;387.25</b>.',
                     err='<b>En el solucionario:</b> los encabezados del estado de resultados, del ECPN y del EFE dicen «Del 01 de junio al 30 de junio de 2024», y la hoja dice «al 31.06.2024». El periodo es del 1 de enero al 30 de junio de 2024. '
                         'Las cifras son correctas. El archivo trae además una hoja sobrante («Prueba Práctica No 1») con otro caso y otras cifras: no la uses para comparar.')); id2 = N; N += 1

    RL = round(UN * 0.10 + 1e-9, 2); CAP1 = 80000 + 17000
    assert RL == 3838.73 and 15000 + RL <= 0.2 * CAP1 and 0.2 * CAP1 == 19400
    tab, fin = ecpn('Compañía ABC', 'Estado de cambios en el patrimonio neto del 1 de enero al 30 de junio de 2024 · en soles', (80000, 15000, 36000),
                    [('Utilidad neta del semestre', None, None, UN), ('Dividendos declarados', None, None, -8000), ('Capitalización de utilidades', 17000, None, -17000),
                     ('Reserva legal (10 %)', None, RL, -RL)],
                    161387.25, 'Saldos al 30 de junio de 2024', 'Saldos al 1 de enero de 2024', dec=D2)
    assert (fin[0], round(fin[1], 2), round(fin[2], 2)) == (97000, 18838.73, 45548.52)
    op = [('Cobro a clientes (saldo de 2023)', 1000), ('Cobro de ventas del periodo', 100000), ('Pago a proveedores (saldo de 2023)', -13000), ('Pago de sueldos', -50000), ('Pago de compras del periodo', -10000)]
    inv = [('Cobro por venta del vehículo 1', 24000), ('Pago por compra de terreno', -80000)]
    rows, (O, I, F, EFf) = efe_rows(op, inv, [], 156700, 'Efectivo al 1 de enero de 2024', 'Efectivo al 30 de junio de 2024', EF)
    assert (O, I, F, EFf) == (28000, -56000, 0, 128700)
    rows = [r for r in rows if not (r[0] == 's' and 'financiamiento' in r[1])]
    rows = [r if r != ('g', 'Actividades de financiamiento') else ('r', 'Actividades de financiamiento (no hubo movimientos)', 0, '', '') for r in rows]
    efe = eeff('Compañía ABC', 'Estado de flujos de efectivo del 1 de enero al 30 de junio de 2024 (método directo) · en soles', rows, check='eff=efesf', dec=D2)
    AC = EF + 89000 - 5000 + 40000; ANC = 80000 + 50000 - 26250
    PC = IR + 47000 + 10000 + 8000; PNC = 100000 + 14000
    assert (AC, ANC, PC, PNC) == (252700, 103750, 81062.75, 114000) and abs(AC + ANC - (PC + PNC + fin[3])) < 0.005
    esf = eeff('Compañía ABC', 'Estado de situación financiera al 30 de junio de 2024 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 89000, 'c-act'), ('r', 'Estimación para incobrables', -5000, 'c-act'),
        ('r', 'Mercadería', 40000, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Terreno', 80000, 'c-act'), ('r', 'Muebles y enseres', 50000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -26250, 'c-act'),
        ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Impuesto a la renta por pagar', IR, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 47000, 'c-pas'), ('r', 'Sueldos por pagar', 10000, 'c-pas'),
        ('r', 'Dividendos por pagar', 8000, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo por pagar largo plazo (vence el 31/07/2025)', 100000, 'c-pas'), ('r', 'Intereses por pagar largo plazo', 14000, 'c-pas'), ('s', 'Total pasivo no corriente', PNC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + PNC + fin[3], 'tpp')], check='ta=tpp', dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 38&nbsp;387.25') + ' (problema anterior); ' + u('na', 'dividendos de 8&nbsp;000 por pagar') + '; ' + u('mo', 'capitalización de 17&nbsp;000') + '; '
             + u('mo', 'reserva legal 10&nbsp;%') + '; ' + u('az', 'tabla de movimientos de efectivo') + ' para el EFE; ' + u('na', 'préstamo e intereses que vencen el 31/07/2025') + '.'),
        paso(2, 'Reserva legal con el tope del capital nuevo'),
        m(r'10\%\times38\,387.25=3\,838.73\qquad \text{tope}=20\%\times(80\,000+17\,000)=19\,400'),
        m(r'15\,000+3\,838.73=18\,838.73\le19\,400\ \checkmark'),
        p('El tope se mide con el capital <b>después</b> de capitalizar (97&nbsp;000). Con el capital inicial (80&nbsp;000) el tope sería 16&nbsp;000 y solo cabrían 1&nbsp;000: ese es el error típico.'),
        tab,
        paso(3, 'Estado de flujos de efectivo'),
        p('Se clasifica cada fila de la tabla de movimientos. Operación: cobros a clientes y pagos a proveedores y de sueldos. Inversión: la venta del vehículo y la compra del terreno. '
          'Financiamiento: nada, porque ni los intereses ni los dividendos se pagaron en el semestre. La depreciación, los incobrables y la capitalización no mueven efectivo.'),
        efe,
        paso(4, 'Estado de situación financiera'),
        m(r'\text{CxC}=40\,000-1\,000+50\,000=89\,000\qquad \text{CxP}=20\,000-13\,000+40\,000=47\,000'),
        m(r'\text{intereses por pagar}=2\,000+12\,000=14\,000\qquad \text{dep. acum. muebles}=22\,500+3\,750=26\,250'),
        p('El vehículo ya no está: se vendió. El préstamo y sus intereses vencen el 31/07/2025, a 13 meses del cierre: siguen en el pasivo <b>no corriente</b>. El impuesto se paga en marzo de 2025: es corriente. '
          'Respeta el orden del activo corriente (efectivo, cuentas por cobrar, mercadería): la rúbrica descuenta 0.50 si no.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Compañía ABC, primer semestre (2): patrimonio, flujo de efectivo y situación financiera', 2, 'Examen parcial 2024-2 · Parte I, a, c y d',
                     't-pn-reservas t-pn-ecpn t-efe-directo t-int-cuadre', 'Con los datos de la Compañía ABC (problema anterior), prepare el estado de cambios en el patrimonio neto, el estado de flujos de efectivo y el estado de situación financiera del primer semestre de 2024.', sol,
                     'Reserva legal 18&nbsp;838.73; patrimonio 161&nbsp;387.25; efectivo final 128&nbsp;700 (operación 28&nbsp;000, inversión −56&nbsp;000); <b>total activo 356&nbsp;450</b>.', goto=('sl-int-%d' % id2, 'Ver el caso completo →'))); N += 1

    # ======================= 2024-2 Parte II, Preg. 7 y 8 =======================
    UAI7 = 490009 - 390009; UN7 = UAI7 - r(UAI7 * 0.295); RL7 = r(UN7 * 0.10); CAP7 = 1900000 + 100000; RA7 = 99900 + UN7 - 100000 - RL7
    assert (UAI7, UN7, RL7, 0.2 * CAP7, RA7) == (100000, 70500, 7050, 400000, 63350) and 199000 + RL7 <= 0.2 * CAP7
    enun = ('Parte II del examen parcial 2024-2, preguntas 7 y 8 (el enunciado dice 1.5 puntos cada una, pero las instrucciones y la hoja de puntaje dan 1 punto por pregunta). AV &amp; ALT SAC se dedica a la promoción de la ciencia y la cultura. Datos de 2023: utilidad operativa 490&nbsp;009; gastos financieros 390&nbsp;009; '
            'impuesto a la renta 29.5&nbsp;%; capitalización de utilidades en 2023, 100&nbsp;000. Saldos al 31/12/2022: capital social 1&nbsp;900&nbsp;000; reserva legal 199&nbsp;000; resultados acumulados 99&nbsp;900.<ol>'
            '<li><b>Preg. 7.</b> Determine el incremento (apropiación) de la reserva legal del ejercicio 2023: a) 14&nbsp;100 b) 10&nbsp;000 c) 9&nbsp;990 d) 7&nbsp;050</li>'
            '<li><b>Preg. 8.</b> Determine el saldo final al 31/12/23 de resultados acumulados: a) 170&nbsp;400 b) 63&nbsp;350 c) 279&nbsp;900 d) 79&nbsp;900</li></ol>')
    enun = mcfmt(enun)
    sol = '\n'.join([
        paso(1, 'De la utilidad operativa a la utilidad neta'),
        m(r'\text{UAI}=490\,009-390\,009=100\,000\qquad \text{IR}=29.5\%\times100\,000=29\,500\qquad \text{UN}=70\,500'),
        paso(2, 'Preg. 7: reserva legal'),
        m(r'10\%\times70\,500=7\,050\qquad \text{tope}=20\%\times(1\,900\,000+100\,000)=400\,000\qquad 199\,000+7\,050\le400\,000\ \checkmark'),
        p('Respuesta: <b>d</b>. La b) aplica el 10&nbsp;% a la UAI (100&nbsp;000) en vez de a la utilidad neta, y la c) a los resultados acumulados iniciales (99&nbsp;900).'),
        paso(3, 'Preg. 8: resultados acumulados'),
        m(r'99\,900+70\,500-100\,000-7\,050=\am{63\,350}'),
        p('La capitalización saca 100&nbsp;000 de resultados acumulados (pasan a capital), y la reserva saca 7&nbsp;050. Respuesta: <b>b</b>.'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Opción múltiple: de la utilidad operativa a la reserva legal y los resultados acumulados', 1, 'Examen parcial 2024-2 · Parte II, Preg. 7 y 8',
                     't-pn-reservas t-pn-ecpn t-er-niveles', enun, sol, '7 d (7&nbsp;050) · 8 b (63&nbsp;350).')); N += 1
    # ======================= 2024-1 (Parte I, Compañía ABC) =======================
    esf0 = eeff('Compañía ABC', 'Estado de situación financiera al 31 de diciembre de 2022 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 100000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 30000, 'c-act'), ('r', 'Estimación para incobrables', -1500, 'c-act'),
        ('r', 'Existencias', 55000, 'c-act'), ('s', 'Total activo corriente', 183500),
        ('g', 'Activo no corriente'), ('r', 'Terreno', 50000, 'c-act'), ('r', 'Edificio', 60000, 'c-act'), ('r', 'Depreciación acumulada Edificio', -5400, 'c-act'),
        ('r', 'Vehículos', 30000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -9000, 'c-act'), ('s', 'Total activo no corriente', 125600), ('t', 'Total activo', 309100, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Cuentas por pagar comerciales', 40000, 'c-pas'), ('r', 'Sueldos por pagar', 25000, 'c-pas'), ('s', 'Total pasivo corriente', 65000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 183000, 'c-pn'), ('r', 'Reserva legal', 5600, 'c-pn'), ('r', 'Resultados acumulados', 55500, 'c-pn'), ('s', 'Total patrimonio neto', 244100),
        ('t', 'Total pasivo y patrimonio neto', 309100, 'tpp')], check='ta=tpp')
    assert 100000 + 30000 - 1500 + 55000 == 183500 and 50000 + 60000 - 5400 + 30000 - 9000 == 125600 and 65000 + 244100 == 309100
    cta = simple(['Cuenta Efectivo de 2023', 'Debe', 'Haber'], [
        ['Saldo inicial al 01/01/2023', '100&nbsp;000', ''], ['(a) Ventas al contado', '80&nbsp;000', ''], ['(e) Venta de vehículo', '8&nbsp;000', ''], ['(i) Aporte de socios', '120&nbsp;000', ''],
        ['(b) Pago por compras', '', '30&nbsp;000'], ['(h) Pago por dividendos', '', '2&nbsp;000'], ['Pago por sueldos', '', '15&nbsp;000'],
        ['TOT', 'Sumas', '308&nbsp;000', '47&nbsp;000'], ['TOT', 'Saldo final al 31/12/2023', '261&nbsp;000', '']])
    caso = ('<p>Se tiene la siguiente información de la compañía ABC (redondee a dos decimales).</p><p><b>1) Estado de situación financiera al 31 de diciembre de 2022:</b></p>' + esf0 +
            '<p>El ESF impreso en el examen lista además un «seguro pagado por adelantado CP 5,000» que no entra en sus totales (el activo corriente impreso es 183&nbsp;500). El solucionario no lo usa.</p>'
            '<p><b>2) Algunos saldos finales al 31 de diciembre de 2023:</b> mercaderías (inventario físico) S/&nbsp;18&nbsp;900; sueldos por pagar S/&nbsp;70&nbsp;000.</p>'
            '<p><b>3) Movimiento de la cuenta Efectivo en 2023:</b></p>' + cta +
            '<p><b>4) Operaciones de 2023:</b></p><ol type="a"><li>Ventas por S/&nbsp;200&nbsp;000: 40&nbsp;% al contado y 60&nbsp;% al crédito.</li>'
            '<li>Compras por S/&nbsp;50&nbsp;000 y fletes sobre compras por S/&nbsp;5&nbsp;000. Se pagó S/&nbsp;30&nbsp;000 y el resto fue al crédito.</li>'
            '<li>Se devolvió al proveedor mercadería comprada al crédito por S/&nbsp;1&nbsp;000.</li><li>Hubo mercadería siniestrada valorizada en S/&nbsp;1&nbsp;600.</li>'
            '<li>La cuenta Vehículos (S/&nbsp;30&nbsp;000) corresponde a 2 vehículos adquiridos a S/&nbsp;15&nbsp;000 cada uno el 01 de enero de 2020. El 31 de agosto de 2023 se vendió uno al contado por S/&nbsp;8&nbsp;000.</li>'
            '<li>La tasa de depreciación del edificio es 3&nbsp;% anual.</li><li>Política de incobrables: saldo final de la estimación = 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>'
            '<li>El 01 de diciembre de 2023 se otorgan dividendos en acciones por S/&nbsp;5&nbsp;000 y se pagan dividendos en efectivo por S/&nbsp;2&nbsp;000.</li>'
            '<li>El 01 de diciembre los accionistas aportan S/&nbsp;120&nbsp;000 en efectivo.</li><li>Impuesto a la renta 29.5&nbsp;% (se cancelará el 31 de marzo de 2024); reserva legal 10&nbsp;%.</li></ol>'
            '<p><b>Se pide</b> (Parte I, 12 puntos): 1) estado de situación financiera al 31/12/2023, clasificado; 2) estado de resultados de 2023, sin separar los gastos de operación; 3) estado de cambios en el patrimonio neto de 2023; 4) estado de flujos de efectivo de 2023.</p>')
    CXC = 30000 + 120000; EST = 0.05 * CXC; inc = EST - 1500
    CV = 55000 + 50000 + 5000 - 1000 - 1600 - 18900; UB = 200000 - CV
    d1 = 1500; d2 = 1500 * 8 / 12; acum2 = 4500 + d2; perd = (15000 - acum2) - 8000
    sue = 70000 - 25000 + 15000; dE = 60000 * 0.03
    ops = [('Gasto por incobrables (7 500 − 1 500)', -inc, 'c-gas'), ('Gasto de sueldos', -sue, 'c-gas'), ('Pérdida por venta de vehículo', -perd, 'c-gas'), ('Pérdida por siniestro de mercadería', -1600, 'c-gas'),
           ('Depreciación del edificio', -dE, 'c-gas'), ('Depreciación del vehículo 1 (12 meses)', -d1, 'c-gas'), ('Depreciación del vehículo 2 (8 meses)', -d2, 'c-gas')]
    TO = sum(x[1] for x in ops); UO = UB + TO; UAI = UO; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (CXC, EST, inc, CV, UB, d2, acum2, perd, sue, dE, TO, UO, IR, UN) == (150000, 7500, 6000, 88500, 111500, 1000, 5500, 1500, 60000, 1800, -73400, 38100, 11239.5, 26860.5)
    er = eeff('Compañía ABC', 'Estado de resultados del 1 de enero al 31 de diciembre de 2023 · en soles',
              [('r', 'Ventas', 200000, 'c-ing'), ('g', 'Costo de ventas'), ('r', 'Inventario inicial de mercaderías', 55000, 'c-ccv', 'i2'), ('r', 'Compras', 50000, 'c-ccv', 'i2'),
               ('r', 'Fletes sobre compras', 5000, 'c-ccv', 'i2'), ('r', 'Devoluciones sobre compras', -1000, 'c-ccv', 'i2'), ('r', 'Mercadería siniestrada (no se vendió)', -1600, 'c-ccv', 'i2'),
               ('r', 'Inventario final de mercaderías', -18900, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Gastos e ingresos de operación')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total gastos de operación', TO), ('s', 'Utilidad operativa', UO), ('s', 'Utilidad antes de impuesto a la renta', UAI),
               ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Te dan la ' + u('az', 'cuenta T del efectivo') + ' (cobros y pagos) y algunos ' + u('az', 'saldos finales') + '. ' + u('ve', 'Ventas 200&nbsp;000') + ' (60&nbsp;% al crédito, sin cobros de CxC en el año); '
             + u('ma', 'compras 50&nbsp;000 + fletes 5&nbsp;000') + ', ' + u('ma', 'devolución 1&nbsp;000') + ' y ' + u('ma', 'siniestro 1&nbsp;600') + '; ' + u('az', 'vehículo vendido el 31/08') + '; '
             + u('mo', 'dividendos en acciones y en efectivo') + '; ' + u('mo', 'aporte de 120&nbsp;000') + '; IR 29.5&nbsp;%.'),
        paso(2, 'Costo de ventas'),
        m(r'\text{CV}=55\,000+50\,000+5\,000-1\,000-1\,600-18\,900=88\,500\qquad \text{UB}=200\,000-88\,500=111\,500'),
        p('La mercadería siniestrada se resta del costo (no se vendió) y su pérdida va aparte, como gasto de operación.'),
        paso(3, 'Incobrables y sueldos a partir de los saldos'),
        m(r'\text{CxC final}=30\,000+120\,000=150\,000\qquad \text{estimación}=5\%\times150\,000=7\,500\qquad \ma{\text{gasto}}=7\,500-1\,500=6\,000'),
        m(r'\ma{\text{sueldos}}=\underbrace{70\,000}_{\text{final}}-\underbrace{25\,000}_{\text{inicial}}+\underbrace{15\,000}_{\text{pagado}}=60\,000'),
        paso(4, 'Depreciación y venta del vehículo 2'),
        p('Cada vehículo se deprecia 9&nbsp;000 ÷ 2 ÷ 3 años = 1&nbsp;500 al año (10&nbsp;%). El vehículo 2 se deprecia hasta el 31 de agosto: 8 meses.'),
        m(r'\text{vehículo 2}=1\,500\times\tfrac{8}{12}=1\,000\qquad \text{valor en libros}=15\,000-(4\,500+1\,000)=9\,500'),
        m(r'\ma{\text{pérdida}}=9\,500-8\,000=1\,500\qquad \text{edificio}=3\%\times60\,000=1\,800'),
        paso(5, 'Impuesto y utilidad neta'),
        m(r'\text{UO}=\text{UAI}=111\,500-73\,400=38\,100\qquad \text{IR}=29.5\%\times38\,100=11\,239.50\qquad \text{UN}=\am{26\,860.50}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Compañía ABC, a partir de la cuenta Efectivo (1): estado de resultados', 3, 'Examen parcial 2024-1 · Parte I, 2',
                     't-er-niveles t-er-costo t-er-devengado', caso, sol, 'Costo de ventas 88&nbsp;500; utilidad bruta 111&nbsp;500; utilidad operativa y UAI 38&nbsp;100; IR 11&nbsp;239.50; <b>utilidad neta 26&nbsp;860.50</b>.',
                     err='<b>En el enunciado:</b> el ESF inicial incluye un seguro pagado por adelantado CP de 5&nbsp;000 que no está sumado en el activo corriente (183&nbsp;500); el solucionario lo ignora. '
                         '<b>En el solucionario:</b> el bloque del ESF tiene el título «Estado de flujo de efectivo – Del 01/01/2023 al 31/12/2023»; la glosa de sueldos dice «15,000 + 20,000» aunque el gasto es 60&nbsp;000; '
                         'y el archivo trae una hoja sobrante («Solucionario») con otro caso (utilidad neta 42&nbsp;159): no la uses para comparar.')); id3 = N; N += 1

    RL = round(UN * 0.10 + 1e-9, 2); CAP1 = 183000 + 120000 + 5000
    assert RL == 2686.05 and 5600 + RL <= 0.2 * CAP1
    PN = CAP1 + 5600 + RL + 55500 + UN - 5000 - 2000 - RL
    tab, fin = ecpn('Compañía ABC', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2023 · en soles', (183000, 5600, 55500),
                    [('Utilidad neta del ejercicio', None, None, UN), ('Aporte de capital en efectivo', 120000, None, None), ('Dividendos en acciones', 5000, None, -5000),
                     ('Dividendos en efectivo', None, None, -2000), ('Reserva legal (10 %)', None, RL, -RL)],
                    PN, 'Saldos al 31 de diciembre de 2023', 'Saldos al 1 de enero de 2023', dec=2)
    assert round(fin[2], 2) == 72674.45 and round(fin[3], 2) == 388960.5
    op = [('Cobro de ventas al contado', 80000), ('Pago de compras', -30000), ('Pago de sueldos', -15000)]
    inv = [('Cobro por venta de vehículo', 8000)]
    fi = [('Pago de dividendos', -2000), ('Aporte de socios', 120000)]
    rows, (O, I, F, EF) = efe_rows(op, inv, fi, 100000, 'Efectivo al 1 de enero de 2023', 'Efectivo al 31 de diciembre de 2023', 261000)
    assert (O, I, F, EF) == (35000, 8000, 118000, 261000)
    efe = eeff('Compañía ABC', 'Estado de flujos de efectivo del 1 de enero al 31 de diciembre de 2023 (método directo) · en soles', rows, check='eff=efesf', dec=2)
    AC = EF + CXC - EST + 18900; ANC = 50000 + 60000 - 7200 + 15000 - 6000; CXP = 40000 + 25000 - 1000; PC = IR + CXP + 70000
    assert (AC, ANC, CXP, PC) == (422400, 111800, 64000, 145239.5) and abs(AC + ANC - (PC + fin[3])) < 0.005
    esf = eeff('Compañía ABC', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'), ('r', 'Estimación para incobrables', -EST, 'c-act'),
        ('r', 'Existencias', 18900, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Terreno', 50000, 'c-act'), ('r', 'Edificio', 60000, 'c-act'), ('r', 'Depreciación acumulada Edificio', -7200, 'c-act'),
        ('r', 'Vehículos (queda 1)', 15000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -6000, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', IR, 'c-pas'), ('r', 'Cuentas por pagar comerciales', CXP, 'c-pas'), ('r', 'Sueldos por pagar', 70000, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + fin[3], 'tpp')], check='ta=tpp', dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 26&nbsp;860.50') + ' (problema anterior); ' + u('mo', 'aporte de 120&nbsp;000') + '; ' + u('mo', 'dividendos en acciones 5&nbsp;000') + ' (suben el capital); '
             + u('mo', 'dividendos en efectivo 2&nbsp;000') + ' (ya pagados); la ' + u('az', 'cuenta T del efectivo') + ' es casi el EFE.'),
        paso(2, 'Estado de cambios en el patrimonio neto'),
        m(r'\text{capital}=183\,000+120\,000+5\,000=308\,000\qquad \text{tope}=20\%\times308\,000=61\,600'),
        m(r'10\%\times26\,860.50=2\,686.05\qquad 5\,600+2\,686.05\le61\,600\ \checkmark'),
        p('Los dividendos en acciones no sacan dinero: pasan resultados acumulados a capital. Los dividendos en efectivo sí bajan el patrimonio.'),
        tab,
        paso(3, 'Estado de flujos de efectivo'),
        p('Cada línea de la cuenta T se clasifica: ventas, compras y sueldos en operación; la venta del vehículo en inversión; los dividendos pagados y el aporte en financiamiento.'),
        efe,
        paso(4, 'Estado de situación financiera'),
        m(r'\text{CxP}=40\,000+25\,000-1\,000=64\,000\qquad \text{dep. acum. vehículos}=9\,000+1\,500+1\,000-5\,500=6\,000'),
        p('Al vender el vehículo 2 sale su costo (15&nbsp;000) y toda su depreciación acumulada (5&nbsp;500). El impuesto se paga el 31/03/2024: es corriente.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Compañía ABC, a partir de la cuenta Efectivo (2): patrimonio, flujo de efectivo y situación financiera', 2, 'Examen parcial 2024-1 · Parte I, 1, 3 y 4',
                     't-pn-dividendos t-pn-ecpn t-efe-directo t-int-cuadre', 'Con los datos de la compañía ABC (problema anterior), elabore el estado de cambios en el patrimonio neto, el estado de flujos de efectivo y el estado de situación financiera de 2023.', sol,
                     'Capital 308&nbsp;000; reserva legal 8&nbsp;286.05; resultados acumulados 72&nbsp;674.45; patrimonio 388&nbsp;960.50; EFE: operación 35&nbsp;000, inversión 8&nbsp;000, financiamiento 118&nbsp;000; <b>total activo 534&nbsp;200</b>.',
                     goto=('sl-int-%d' % id3, 'Ver el caso completo →'))); N += 1

    # ======================= 2024-0 (opción múltiple) =======================
    # P1: reserva con tope; P2: costo de ventas; P6: estimación por diferencia; P7: EFE; P8: CV y UN; P10: devengo de intereses; P14: UN; P15: dividendos
    CAP = 150000 + 20000 + 50000; RLf = min(25000 + 0.1 * 180000, 0.2 * CAP); RAf = 250000 + 180000 - (RLf - 25000) - 30000 - 50000
    assert (CAP, RLf, RAf, CAP + RLf + RAf) == (220000, 43000, 332000, 595000)
    CV2 = 95000 + 60000 + 7000 - 5000 + 12000 - 8000 - 4000 - 80000; UB2 = 190000 - 8000 - CV2
    assert (CV2, UB2) == (77000, 105000)
    act6 = 1200 + 3100 + 17200 - 6200 + 10500 + 35010 + 6000; pp6 = 6800 + 3600 + 25000 + 5500 + 18000 + 3600 + 718
    assert (pp6, act6 - pp6) == (63218, 3592)
    O7 = 10000 - 4600 - 650; T7 = O7 + 20200 + 18500 - 1000
    assert (O7, T7) == (4750, 42450)
    CV8 = 58000 + 22000 + 2000 - 3600 - 1000 - 50000; UAI8 = 50000 - 3300 - CV8 - 3200 - 5500 - 1000 - 3600; UN8 = UAI8 - r(UAI8 * 0.295)
    assert (CV8, UAI8, UN8) == (27400, 6000, 4230)
    UAI14 = 69000 - 5000 - 24000 - 8000 + 2000; UN14 = UAI14 - r(UAI14 * 0.295)
    assert (UAI14, UN14) == (34000, 23970)
    datos2 = (' Datos: Inventario al 01/01/2021: S/&nbsp;89&nbsp;000; inventario al 31/12/2021: S/&nbsp;95&nbsp;000; inventario físico al 31/12/2022: S/&nbsp;80&nbsp;000; '
              'Compras S/&nbsp;60&nbsp;000; fletes y seguros sobre compras S/&nbsp;7&nbsp;000; devoluciones y rebajas sobre compras S/&nbsp;5&nbsp;000; '
              'Donaciones recibidas de mercadería S/&nbsp;12&nbsp;000; donaciones entregadas de mercadería S/&nbsp;4&nbsp;000; pérdida de mercadería S/&nbsp;8&nbsp;000; '
              'Ventas S/&nbsp;190&nbsp;000; devoluciones y rebajas sobre ventas S/&nbsp;8&nbsp;000; '
              'Donaciones entregadas en efectivo S/&nbsp;25&nbsp;000; pérdida de maquinaria y equipo S/&nbsp;5&nbsp;000; ingreso por intereses S/&nbsp;5&nbsp;000. ')
    enun = ('Preguntas del examen parcial 2024-0 (15 preguntas objetivas, sin puntos en contra; redondee al entero más próximo) que tratan los temas de esta unidad.<ol>'
            '<li><b>Preg. 1 (1.5 puntos).</b> TOCHI SAC, año 2023: capital social S/&nbsp;150&nbsp;000, reserva legal S/&nbsp;25&nbsp;000 y resultados acumulados S/&nbsp;250&nbsp;000 al 31/12/22; aporte de los accionistas en mercadería en diciembre, S/&nbsp;20&nbsp;000; '
            'declaración de dividendos en diciembre, S/&nbsp;30&nbsp;000; capitalización de utilidades en diciembre, S/&nbsp;50&nbsp;000; utilidad neta de 2023, S/&nbsp;180&nbsp;000. Marque la correcta: '
            'a) El incremento de la reserva legal del periodo es S/&nbsp;15&nbsp;000. b) La reserva legal al 31/12/23 es S/&nbsp;43&nbsp;000. c) Al 31/12/23 el patrimonio neto es S/&nbsp;335&nbsp;000. d) El capital social al 31/12/23 es S/&nbsp;200&nbsp;000.</li>'
            '<li><b>Preg. 2 (1.5 puntos).</b> MAFE SAC presenta esta información al 31/12/22:' + datos2 + 'Marque la respuesta <b>incorrecta</b>: a) El costo de ventas de 2022 es S/&nbsp;77&nbsp;000. b) El costo de ventas de 2022 es S/&nbsp;80&nbsp;000. '
            'c) La utilidad bruta de 2022 es S/&nbsp;105&nbsp;000. d) Las devoluciones y rebajas sobre ventas son ingresos negativos que disminuyen la utilidad bruta.</li>'
            '<li><b>Preg. 6 (1.5 puntos).</b> Listado completo de las cuentas del ESF de MINECRAFT S.A. al 31/12/2023: alquiler pagado por adelantado de largo plazo 1&nbsp;200; anticipo a proveedores 3&nbsp;100; anticipo de clientes 6&nbsp;800; capital social 18&nbsp;000; '
            'cuentas por cobrar comerciales 17&nbsp;200; cuentas por pagar comerciales 3&nbsp;600; depreciación acumulada de inmuebles, maquinaria y equipo 6&nbsp;200; deuda de largo plazo 25&nbsp;000; efectivo 10&nbsp;500; estimación para cuentas de cobranza dudosa ¿?; '
            'inmuebles, maquinaria y equipo 35&nbsp;010; inversiones de largo plazo 6&nbsp;000; reserva legal 3&nbsp;600; resultados acumulados 718; tributos por pagar 5&nbsp;500. Calcule la estimación y el total de pasivo y patrimonio: '
            'a) S/&nbsp;10&nbsp;992 y S/&nbsp;59&nbsp;518 b) S/&nbsp;15&nbsp;992 y S/&nbsp;79&nbsp;210 c) S/&nbsp;3&nbsp;592 y S/&nbsp;63&nbsp;218 d) No se puede determinar.</li>'
            '<li><b>Preg. 7 (1.5 puntos).</b> CHOCO SNACKS S.A., actividades de 2023: cobro a clientes 10&nbsp;000; cobro por venta de maquinaria 20&nbsp;200; compra de mercadería 3&nbsp;400; gasto de intereses 2&nbsp;200; pago a proveedores 4&nbsp;600; '
            'pago de dividendos 1&nbsp;000; pago de impuestos 650; préstamos recibidos 18&nbsp;500. Determine el flujo de operación y el flujo de efectivo del periodo: '
            'a) S/&nbsp;8&nbsp;150 y S/&nbsp;45&nbsp;850 b) S/&nbsp;1&nbsp;350 y S/&nbsp;39&nbsp;050 c) S/&nbsp;8&nbsp;150 y S/&nbsp;40&nbsp;250 d) S/&nbsp;4&nbsp;750 y S/&nbsp;42&nbsp;450</li>'
            '<li><b>Preg. 8 (1.5 puntos).</b> SUMMER VIBES S.A. al 31/12/2023: compras brutas 22&nbsp;000; fletes sobre compras 2&nbsp;000; gastos de alquiler 3&nbsp;200; gastos de sueldos 5&nbsp;500; gastos financieros 3&nbsp;600; inventario final 50&nbsp;000; '
            'inventario inicial 58&nbsp;000; pérdida por robo de mercadería 1&nbsp;000; rebajas sobre compras 3&nbsp;600; rebajas sobre ventas 3&nbsp;300; ventas 50&nbsp;000; IR 29.5&nbsp;%. Calcule el costo de ventas y la utilidad neta: '
            'a) S/&nbsp;28&nbsp;400 y S/&nbsp;6&nbsp;000 b) S/&nbsp;27&nbsp;700 y S/&nbsp;4&nbsp;019 c) S/&nbsp;27&nbsp;400 y S/&nbsp;4&nbsp;230 d) Ninguna de las anteriores.</li>'
            '<li><b>Preg. 10 (1 punto).</b> El 1 de agosto de 2023 CURRY S.A. solicitó un préstamo de S/&nbsp;400&nbsp;000, desembolsado el 1 de diciembre, que genera S/&nbsp;1&nbsp;300 de intereses mensuales. La primera cuota es el 31 de enero de 2024 y los intereses se pagan con las cuotas. Marque la correcta: '
            'a) Al 31/12/2023 no hay intereses por pagar, pues la primera cuota se paga en 2024. b) En diciembre de 2023 se carga Gasto de intereses S/&nbsp;1&nbsp;300 y se abona Intereses por pagar S/&nbsp;1&nbsp;300. '
            'c) Durante 2023 se generó un gasto por intereses de S/&nbsp;6&nbsp;500. d) No se puede determinar el gasto de intereses sin conocer el valor y la periodicidad de las cuotas.</li>'
            '<li><b>Preg. 14 (1.5 puntos).</b> INDEX S.A., primer trimestre de 2023: ventas brutas S/&nbsp;69&nbsp;000; devoluciones sobre ventas S/&nbsp;5&nbsp;000; costo de ventas S/&nbsp;24&nbsp;000; estimación por cobranza dudosa S/&nbsp;12&nbsp;000; gastos por incobrables S/&nbsp;8&nbsp;000; '
            'descuento por pronto pago recibido S/&nbsp;2&nbsp;000; IR 29.5&nbsp;%; reserva legal 10&nbsp;%. Marque la correcta: a) La utilidad neta del trimestre es S/&nbsp;21&nbsp;150. b) Ninguna es correcta. c) La utilidad neta del trimestre es S/&nbsp;23&nbsp;970. d) No se registra reserva legal porque no hay utilidad.</li>'
            '<li><b>Preg. 15 (1.5 puntos).</b> COMDTY S.A.: utilidad neta de 2023, S/&nbsp;600&nbsp;000; al 31/12/2022, resultados acumulados con saldo negativo de S/&nbsp;150&nbsp;000 y capital social de S/&nbsp;300&nbsp;000. Decide repartir S/&nbsp;80&nbsp;000 de dividendos (40&nbsp;% en efectivo y el resto queda pendiente de pago). '
            'Marque la correcta para 2023: a) El capital social disminuyó en S/&nbsp;48&nbsp;000. b) No se pueden repartir dividendos porque hay un resultado acumulado negativo y una parte no entrega efectivo. c) El saldo de dividendos por pagar fue S/&nbsp;32&nbsp;000. d) Todas las respuestas son incorrectas.</li></ol>')
    enun = mcfmt(enun)
    sol = '\n'.join([
        paso(1, 'Preg. 1: reserva legal y patrimonio'),
        m(r'\text{capital}=150\,000+20\,000+50\,000=220\,000\qquad \text{tope}=20\%\times220\,000=44\,000'),
        m(r'25\,000+10\%\times180\,000=43\,000\le44\,000\ \checkmark'),
        p('La reserva queda en 43&nbsp;000 (respuesta <b>b</b>); el incremento es 18&nbsp;000, no 15&nbsp;000. El patrimonio es 220&nbsp;000 + 43&nbsp;000 + 332&nbsp;000 = 595&nbsp;000, porque los resultados acumulados quedan en 250&nbsp;000 + 180&nbsp;000 − 18&nbsp;000 − 30&nbsp;000 − 50&nbsp;000 = 332&nbsp;000.'),
        paso(2, 'Preg. 2: costo de ventas con donaciones y pérdidas'),
        m(r'\text{CV}=95\,000+60\,000+7\,000-5\,000+12\,000-8\,000-4\,000-80\,000=77\,000'),
        p('El inventario inicial de 2022 es el del 31/12/2021 (95&nbsp;000); el del 01/01/2021 es un distractor. La mercadería donada que entra se suma; la perdida y la donada que sale se restan. '
          'UB = (190&nbsp;000 − 8&nbsp;000) − 77&nbsp;000 = 105&nbsp;000. Lo incorrecto es la <b>b</b>. Las donaciones en efectivo, la pérdida de maquinaria y los intereses no tocan la utilidad bruta.'),
        paso(3, 'Preg. 6: la estimación sale por diferencia'),
        m(r'\text{pasivo}+\text{PN}=40\,900+22\,318=63\,218\qquad \text{activo sin estimación}=66\,810\qquad \text{estimación}=66\,810-63\,218=3\,592'),
        p('Respuesta: <b>c</b>. El anticipo a proveedores es activo y el anticipo de clientes es pasivo.'),
        paso(4, 'Preg. 7: qué es flujo y qué no'),
        m(r'\text{operación}=10\,000-4\,600-650=4\,750\qquad \text{periodo}=4\,750+20\,200+18\,500-1\,000=42\,450'),
        p('«Compra de mercadería» y «gasto de intereses» no dicen que se haya pagado: no son flujos (el pago a proveedores sí). Respuesta: <b>d</b>.'),
        paso(5, 'Preg. 8: costo de ventas y utilidad neta'),
        m(r'\text{CV}=58\,000+22\,000+2\,000-3\,600-1\,000-50\,000=27\,400'),
        m(r'\text{UAI}=(50\,000-3\,300)-27\,400-3\,200-5\,500-1\,000-3\,600=6\,000\qquad \text{UN}=6\,000-1\,770=4\,230'),
        p('Respuesta: <b>c</b>.'),
        paso(6, 'Preg. 10: el interés se devenga aunque no se pague'),
        p('El préstamo se desembolsó el 1 de diciembre: en diciembre se devenga un mes de interés (1&nbsp;300), con cargo a Gasto de intereses y abono a Intereses por pagar. Respuesta: <b>b</b>. La c) cuenta desde agosto, pero el interés corre desde que se recibe el dinero.'),
        paso(7, 'Preg. 14: la estimación es un saldo, no un gasto'),
        m(r'\text{UAI}=69\,000-5\,000-24\,000-8\,000+2\,000=34\,000\qquad \text{UN}=34\,000-10\,030=23\,970'),
        p('Respuesta: <b>c</b>. Los 12&nbsp;000 de estimación son el saldo de la cuenta del activo; el gasto del periodo es 8&nbsp;000. El pronto pago recibido (2&nbsp;000) aumenta la utilidad: con el criterio actual reduce las compras, y por tanto el costo de ventas.'),
        paso(8, 'Preg. 15: dividendos'),
        p('Dividendos en efectivo: 40&nbsp;% × 80&nbsp;000 = 32&nbsp;000 pagados; quedan por pagar 48&nbsp;000. El capital no cambia, y sí se pueden repartir: los resultados acumulados quedan en −150&nbsp;000 + 600&nbsp;000 = 450&nbsp;000. Todas son incorrectas: <b>d</b>.'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Opción múltiple: reserva, costo de ventas, estimación por diferencia, flujos y dividendos', 2, 'Examen parcial 2024-0 · Preg. 1, 2, 6, 7, 8, 10, 14 y 15',
                     't-pn-reservas t-er-costo t-int-cuadre t-efe-devengado t-pn-dividendos', enun, sol, '1 b · 2 b · 6 c · 7 d · 8 c · 10 b · 14 c · 15 d.')); N += 1

    # ======================= 2023-2 (Parte I, Cía ABC, electrodomésticos) =======================
    esf0 = eeff('Cía ABC', 'Estado de situación financiera al 31 de diciembre de 2021 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 22500, 'c-act'), ('r', 'Inversiones en valores, corto plazo', 5000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 12000, 'c-act'),
        ('r', 'Entregas a rendir cuenta', 2000, 'c-act'), ('r', 'Mercaderías', 30000, 'c-act'), ('s', 'Total activo corriente', 71500),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres', 10000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -4000, 'c-act'), ('r', 'Intangible', 15000, 'c-act'),
        ('r', 'Amortización acumulada Intangible', -3000, 'c-act'), ('s', 'Total activo no corriente', 18000), ('t', 'Total activo', 89500, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', 1800, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 15450, 'c-pas'), ('s', 'Total pasivo corriente', 17250),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 30000, 'c-pn'), ('r', 'Reserva legal', 5000, 'c-pn'), ('r', 'Resultados acumulados', 37250, 'c-pn'), ('s', 'Total patrimonio neto', 72250),
        ('t', 'Total pasivo y patrimonio neto', 89500, 'tpp')], check='ta=tpp')
    assert 22500 + 5000 + 12000 + 2000 + 30000 == 71500 and 10000 - 4000 + 15000 - 3000 == 18000 and 17250 + 72250 == 89500
    caso = ('<p>La Cía ABC comercializa artefactos electrodomésticos (redondee al entero más próximo). Su estado de situación financiera al 31 de diciembre de 2021 es:</p>' + esf0 +
            '<p><b>Operaciones de 2022:</b></p><ol><li>Ventas por S/&nbsp;300&nbsp;000 (80&nbsp;% al contado y 20&nbsp;% al crédito).</li>'
            '<li>Se cobraron S/&nbsp;7&nbsp;200 de cuentas por cobrar comerciales con descuentos por pronto pago de S/&nbsp;500: se recibieron solo S/&nbsp;6&nbsp;700.</li>'
            '<li>Compras por S/&nbsp;150&nbsp;000 (70&nbsp;% al contado y 30&nbsp;% al crédito). De las compras al contado se devolvieron S/&nbsp;7&nbsp;500; como no se devolvió efectivo, se generó un anticipo a favor de Cía ABC.</li>'
            '<li>En octubre se inundó el almacén y se perdieron mercaderías por S/&nbsp;4&nbsp;000; se recibió una donación de mercaderías por S/&nbsp;4&nbsp;700. El inventario físico final al 31/12/2022 fue S/&nbsp;5&nbsp;000.</li>'
            '<li>En diciembre se recibieron S/&nbsp;5&nbsp;000 de un cliente por un lote de mercaderías que se entregará a mediados de enero.</li>'
            '<li>El 5&nbsp;% del saldo final de cuentas por cobrar comerciales se considera cobranza dudosa del periodo.</li>'
            '<li>Otros gastos: sueldos S/&nbsp;17&nbsp;000; luz, agua y teléfono S/&nbsp;3&nbsp;000; publicidad S/&nbsp;8&nbsp;000. Solo quedan pendientes S/&nbsp;2&nbsp;000 de sueldos de diciembre.</li></ol>'
            '<p><b>Información adicional:</b> los intangibles se amortizan en 10 años; los muebles y enseres no tienen valor de rescate y se deprecian al 20&nbsp;% anual; IR 29.5&nbsp;%, que se paga en marzo del año siguiente; '
            'los socios aportan S/&nbsp;30&nbsp;000 en efectivo; reserva legal 10&nbsp;%. Saldos finales al 31/12/2022: efectivo S/&nbsp;173&nbsp;200; cuentas por cobrar comerciales S/&nbsp;64&nbsp;800; cuentas por pagar comerciales S/&nbsp;60&nbsp;450.</p>'
            '<p><b>Se pide</b> (Parte I, 12 puntos): 1) estado de resultados de 2022; 2) estado de cambios en el patrimonio de 2022; 3) estado de situación financiera al 31/12/2022.</p>')
    CXC = 12000 + 60000 - 7200; CXP = 15450 + 45000; EF = 22500 + 240000 + 6700 - 105000 + 5000 - 26000 + 30000
    assert (CXC, CXP, EF) == (64800, 60450, 173200)
    VN = 300000 - 500; CV = 30000 + 150000 - 7500 + 4700 - 4000 - 5000; UB = VN - CV; EST = 0.05 * CXC
    ops = [('Pérdida de mercaderías (inundación)', -4000, 'c-gas'), ('Donación recibida de mercaderías', 4700, 'c-ing'), ('Amortización del intangible', -1500, 'c-gas'),
           ('Sueldos', -17000, 'c-gas'), ('Luz, agua y teléfono', -3000, 'c-gas'), ('Publicidad', -8000, 'c-gas'), ('Depreciación de muebles y enseres', -2000, 'c-gas'), ('Gasto por incobrables (5 % × 64 800)', -EST, 'c-gas')]
    TO = sum(x[1] for x in ops); UO = UB + TO; UAI = UO; IR = r(UAI * 0.295); UN = UAI - IR
    assert (VN, CV, UB, EST, TO, UO, IR, UN) == (299500, 168200, 131300, 3240, -34040, 97260, 28692, 68568)
    er = eeff('Cía ABC', 'Estado de resultados del 1 de enero al 31 de diciembre de 2022 · en soles',
              [('r', 'Ventas brutas', 300000, 'c-ing'), ('r', 'Descuento por pronto pago concedido', -500, 'c-ing'), ('s', 'Ventas netas', VN), ('g', 'Costo de ventas'),
               ('r', 'Inventario inicial', 30000, 'c-ccv', 'i2'), ('r', 'Compras', 150000, 'c-ccv', 'i2'), ('r', 'Devoluciones sobre compras', -7500, 'c-ccv', 'i2'), ('r', 'Donación recibida de mercaderías', 4700, 'c-ccv', 'i2'),
               ('r', 'Pérdida de mercaderías', -4000, 'c-ccv', 'i2'), ('r', 'Inventario final', -5000, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Partidas operativas')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total partidas operativas', TO), ('s', 'Utilidad operativa', UO), ('s', 'Utilidad antes de impuesto a la renta', UAI),
               ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)])
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas 300&nbsp;000') + ' con ' + u('ve', 'pronto pago concedido de 500') + '; ' + u('ma', 'compras 150&nbsp;000') + ' con ' + u('az', 'devolución de 7&nbsp;500 que se vuelve anticipo a proveedores') + '; '
             + u('ma', 'inundación 4&nbsp;000') + ' y ' + u('ve', 'donación 4&nbsp;700') + '; ' + u('na', 'anticipo de clientes 5&nbsp;000') + ' (no es venta); ' + u('ma', 'gastos 28&nbsp;000') + ' con 2&nbsp;000 pendientes; '
             + 'los ' + u('az', 'saldos finales') + ' de efectivo, CxC y CxP vienen dados.'),
        paso(2, 'Ventas netas y costo de ventas'),
        m(r'\text{ventas netas}=300\,000-500=299\,500'),
        m(r'\text{CV}=30\,000+150\,000-7\,500+4\,700-4\,000-5\,000=168\,200\qquad \text{UB}=299\,500-168\,200=131\,300'),
        p('La devolución reduce las compras aunque no se recupere dinero: lo que nace es un anticipo a proveedores (activo).'),
        paso(3, 'Partidas operativas'),
        m(r'\text{amortización}=\tfrac{15\,000}{10}=1\,500\qquad \text{depreciación}=20\%\times10\,000=2\,000\qquad \ma{\text{incobrables}}=5\%\times64\,800=3\,240'),
        p('La pérdida y la donación de mercaderías se ven dos veces, como en todo el curso: en el costo de ventas, porque mueven el inventario, y aquí, por su efecto en la utilidad.'),
        paso(4, 'Impuesto y utilidad neta'),
        m(r'\text{UO}=\text{UAI}=131\,300-34\,040=97\,260\qquad \text{IR}=29.5\%\times97\,260=28\,691.70\approx28\,692\qquad \text{UN}=\am{68\,568}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Cía ABC, electrodomésticos 2022 (1): estado de resultados', 3, 'Examen parcial 2023-2 · Parte I, 1',
                     't-er-ventas t-er-costo t-er-niveles', caso, sol, 'Ventas netas 299&nbsp;500; costo de ventas 168&nbsp;200; utilidad bruta 131&nbsp;300; utilidad operativa y UAI 97&nbsp;260; IR 28&nbsp;692; <b>utilidad neta 68&nbsp;568</b>.',
                     err='<b>En el solucionario (criterio antiguo):</b> el descuento por pronto pago concedido (500) está en las partidas financieras, con ventas netas de 300&nbsp;000. Así muestra una utilidad bruta de 131&nbsp;800 y una operativa de 97&nbsp;760; '
                         'con el criterio actual son 131&nbsp;300 y 97&nbsp;260. La UAI (97&nbsp;260) y la utilidad neta no cambian.')); id4 = N; N += 1

    RL = r(UN * 0.10); CAP1 = 60000
    assert RL == 6857 and 5000 + RL <= 0.2 * CAP1
    PN = CAP1 + 5000 + RL + 37250 + UN - RL
    tab, fin = ecpn('Cía ABC', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2022 · en soles', (30000, 5000, 37250),
                    [('Aporte de los socios en efectivo', 30000, None, None), ('Utilidad neta del ejercicio', None, None, UN), ('Reserva legal (10 %)', None, RL, -RL)],
                    PN, 'Saldos al 31 de diciembre de 2022', 'Saldos al 1 de enero de 2022')
    assert fin == (60000, 11857, 98961, 170818)
    AC = EF + 5000 + CXC - EST + 7500 + 2000 + 5000; ANC = 10000 - 6000 + 15000 - 4500; PC = 1800 + IR + 2000 + CXP + 5000
    assert (AC, ANC, PC) == (254260, 14500, 97942) and AC + ANC == PC + fin[3]
    esf = eeff('Cía ABC', 'Estado de situación financiera al 31 de diciembre de 2022 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Inversiones en valores, corto plazo', 5000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'),
        ('r', 'Estimación para cobranza dudosa', -EST, 'c-act'), ('r', 'Anticipo a proveedores', 7500, 'c-act'), ('r', 'Entregas a rendir cuenta', 2000, 'c-act'), ('r', 'Mercaderías', 5000, 'c-act'),
        ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres', 10000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -6000, 'c-act'), ('r', 'Activo intangible', 15000, 'c-act'),
        ('r', 'Amortización acumulada', -4500, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar (1 800 + 28 692)', 1800 + IR, 'c-pas'), ('r', 'Remuneraciones por pagar', 2000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', CXP, 'c-pas'),
        ('r', 'Anticipo de clientes', 5000, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + fin[3], 'tpp')], check='ta=tpp')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 68&nbsp;568') + ' (problema anterior); ' + u('mo', 'aporte de 30&nbsp;000 en efectivo') + '; ' + u('mo', 'reserva legal 10&nbsp;%') + '; los saldos finales de ' + u('az', 'efectivo, CxC y CxP') + ' ya vienen dados.'),
        paso(2, 'Estado de cambios en el patrimonio neto'),
        m(r'10\%\times68\,568=6\,856.80\approx6\,857\qquad \text{tope}=20\%\times60\,000=12\,000\qquad 5\,000+6\,857=11\,857\le12\,000\ \checkmark'),
        tab,
        paso(3, 'Estado de situación financiera'),
        m(r'\text{efectivo}=22\,500+240\,000+6\,700-105\,000+5\,000-26\,000+30\,000=173\,200\ \checkmark'),
        p('Conviene comprobar el efectivo dado: cuadra sin ningún pago del impuesto de 2021, así que los 1&nbsp;800 iniciales siguen por pagar y se suman al impuesto de 2022. '
          'Aparecen dos anticipos, uno a cada lado: el anticipo a proveedores (7&nbsp;500) es activo y el anticipo de clientes (5&nbsp;000) es pasivo.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Cía ABC, electrodomésticos 2022 (2): patrimonio y situación financiera', 2, 'Examen parcial 2023-2 · Parte I, 2 y 3',
                     't-pn-ecpn t-pn-aportes t-int-cuadre', 'Con los datos de la Cía ABC (problema anterior), elabore el estado de cambios en el patrimonio de 2022 y el estado de situación financiera al 31 de diciembre de 2022.', sol,
                     'Capital 60&nbsp;000; reserva legal 11&nbsp;857; resultados acumulados 98&nbsp;961; patrimonio 170&nbsp;818; activo corriente 254&nbsp;260; <b>total activo 268&nbsp;760</b>.', goto=('sl-int-%d' % id4, 'Ver el caso completo →'))); N += 1

    # ======================= 2023-2 Parte II (opción múltiple) =======================
    F1 = 113500 + 21500 + 13500; IF1 = (13500 - 18500) + (21500 - 8500); V1 = (113500 - 48500 - 20500) + IF1
    assert (F1, IF1, V1) == (148500, 8000, 52500)
    UB3 = 115500 - 50500; UO3 = UB3 - 22500 - 23500 + 20500 - 10500; UAI3 = UO3 + 15500 - 30500
    assert (UB3, UO3, UAI3, r(UAI3 * 0.295)) == (65000, 29000, 14000, 4130)
    CV8 = 10000 + 20000 + 5000 + 3200 - 2800 - 7900
    assert CV8 == 27500
    enun = ('Preguntas de la Parte II (opción múltiple, 1 punto cada una) del examen parcial 2023-2 que tratan los temas de esta unidad.<ol>'
            '<li><b>Preg. 1.</b> Movimientos: cobro de clientes 113&nbsp;500; pago a proveedores 48&nbsp;500; pago de impuestos 20&nbsp;500; cobro por aumento de capital 21&nbsp;500; pago de intangibles 18&nbsp;500; aportes en mercadería 28&nbsp;500; '
            'pago por préstamo 8&nbsp;500; cobro por venta de vehículo 13&nbsp;500. Marque la correcta: a) El efectivo neto de inversión y financiamiento es S/&nbsp;26&nbsp;500. b) La variación neta de efectivo es S/&nbsp;81&nbsp;000. '
            'c) El total de las fuentes de efectivo es S/&nbsp;148&nbsp;500. d) El efectivo neto de inversión y financiamiento es S/&nbsp;16&nbsp;500.</li>'
            '<li><b>Preg. 3.</b> Saldos: ventas 115&nbsp;500; costo de ventas 50&nbsp;500; gasto administrativo 22&nbsp;500; gasto de ventas 23&nbsp;500; otros ingresos 20&nbsp;500; gastos financieros 30&nbsp;500; otros gastos 10&nbsp;500; ingresos financieros 15&nbsp;500. '
            'Marque la correcta: a) La utilidad operativa es 30&nbsp;000. b) La utilidad bruta es 36&nbsp;000. c) La utilidad operativa es 29&nbsp;000. d) El impuesto a la renta es 9&nbsp;807.</li>'
            '<li><b>Preg. 4.</b> El 7 de marzo S&amp;M ASOCIADOS SAC reparte dividendos por S/&nbsp;25&nbsp;000: el 65&nbsp;% en efectivo y la diferencia queda pendiente de pago. Marque la <b>incorrecta</b>: '
            'a) El reparto genera un movimiento en el ECPN que disminuye el saldo final de los resultados acumulados. b) En el libro mayor de la cuenta Dividendos por pagar, los S/&nbsp;25&nbsp;000 se cargan. '
            'c) El asiento es: cargo Resultados acumulados S/&nbsp;25&nbsp;000; abono Efectivo S/&nbsp;16&nbsp;250 y Dividendos por pagar S/&nbsp;8&nbsp;750. d) La parte pendiente de pago incrementa el pasivo.</li>'
            '<li><b>Preg. 8.</b> Determine el costo de ventas: inventario inicial 10&nbsp;000; compras 20&nbsp;000; fletes sobre compras 5&nbsp;000; fletes sobre ventas 4&nbsp;700; donaciones recibidas de mercaderías 3&nbsp;200; '
            'donaciones entregadas de mercaderías 2&nbsp;800; inventario final 7&nbsp;900. a) 22&nbsp;800 b) 26&nbsp;700 c) 27&nbsp;500 d) 22&nbsp;000</li></ol>')
    enun = mcfmt(enun)
    sol = '\n'.join([
        paso(1, 'Preg. 1: fuentes y usos de efectivo'),
        m(r'\text{fuentes}=113\,500+21\,500+13\,500=148\,500'),
        m(r'\text{inversión}=13\,500-18\,500=-5\,000\qquad \text{financiamiento}=21\,500-8\,500=13\,000\qquad \text{variación}=44\,500-5\,000+13\,000=52\,500'),
        p('El aporte en mercadería no es efectivo: no entra al EFE. Respuesta: <b>c</b>.'),
        paso(2, 'Preg. 3: niveles del estado de resultados'),
        m(r'\text{UB}=115\,500-50\,500=65\,000\qquad \text{UO}=65\,000-22\,500-23\,500+20\,500-10\,500=29\,000'),
        p('Los otros ingresos y otros gastos van en la parte operativa; los financieros, después. UAI = 29&nbsp;000 + 15&nbsp;500 − 30&nbsp;500 = 14&nbsp;000 e IR = 4&nbsp;130 (no 9&nbsp;807). Respuesta: <b>c</b>.'),
        paso(3, 'Preg. 4: dividendos en parte pagados'),
        m(r'\text{efectivo}=65\%\times25\,000=16\,250\qquad \text{por pagar}=25\,000-16\,250=8\,750'),
        p('Dividendos por pagar es un pasivo: aumenta en el <b>Haber</b> (se abona) y solo por los 8&nbsp;750 pendientes. La b) es la incorrecta.'),
        paso(4, 'Preg. 8: costo de ventas'),
        m(r'\text{CV}=10\,000+20\,000+5\,000+3\,200-2\,800-7\,900=27\,500'),
        p('Los fletes sobre <b>ventas</b> son gasto de ventas, no costo de la mercadería. Respuesta: <b>c</b>.'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Opción múltiple: fuentes de efectivo, niveles del ER, dividendos y costo de ventas', 1, 'Examen parcial 2023-2 · Parte II, Preg. 1, 3, 4 y 8',
                     't-efe-actividades t-er-niveles t-pn-dividendos t-er-costo', enun, sol, '1 c · 3 c · 4 b · 8 c.')); N += 1

    return A, N
