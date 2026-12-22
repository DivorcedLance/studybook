"""Casos integrados de PC2: NutriVida (PC2 2026-0, Preg. 4), Full Tennis (PC2 2025-2, partes b, c y d) , Organa (PC2 2025-1) , La Cuchareable (PC2 2024-2) , ABC bebidas (PC2 2024-1) y ABC cómputo (PC2 2023-2)."""
from lib import *

def build(start):
    A = []; N = start
    # ================= NutriVida =================
    saldos = simple(['Cuenta', 'Monto (S/)'], [['Efectivo', '48&nbsp;000.00'], ['Cuentas por cobrar comerciales', '32&nbsp;000.00'], ['Mercadería', '45&nbsp;000.00'],
                    ['Muebles y enseres', '60&nbsp;000.00'], ['Depreciación acumulada Muebles y enseres', '(12&nbsp;000.00)'], ['Capital social', '120&nbsp;000.00'],
                    ['Resultados acumulados', '¿x?'], ['Total patrimonio neto', '173&nbsp;000.00']])
    enun = ('NutriVida S.A. comercializa barras energéticas artesanales e inició operaciones el 01 de enero de 2024. Saldos al 31 de diciembre de 2024:' + saldos +
            '<p><b>Transacciones de 2025:</b></p><ol>'
            '<li>Ventas de mercadería por S/&nbsp;280&nbsp;000: 70&nbsp;% al crédito y 30&nbsp;% al contado.</li>'
            '<li>Los clientes cancelaron el 80&nbsp;% del saldo de las cuentas por cobrar comerciales, considerando tanto el saldo inicial como las ventas al crédito.</li>'
            '<li>Compras de mercadería al contado por S/&nbsp;150&nbsp;000, pagadas en su totalidad. El costo de ventas fue de S/&nbsp;165&nbsp;000.</li>'
            '<li>Gastos operativos: (i) sueldos de S/&nbsp;4&nbsp;000 mensuales, pagados cada fin de mes; (ii) luz, agua y teléfono de S/&nbsp;700 mensuales; solo el LAT de diciembre de 2025 no se ha pagado al cierre.</li>'
            '<li>Depreciación anual de los muebles y enseres: vida útil de 5 años, método lineal, sin valor de rescate.</li>'
            '<li>El impuesto a la renta se pagará el siguiente año. Se registró la reserva legal del periodo.</li></ol>'
            '<p><b>Se pide</b> (redondee a dos decimales) los saldos finales al cierre de 2025 de: resultado del ejercicio (1.5 puntos), reserva legal (1.5), flujo de efectivo de actividades de operación (1.5), '
            'efectivo (1.5), mercadería (1.5), cuentas por cobrar comerciales (1) y patrimonio neto (1). Tasa del impuesto a la renta: 29.5&nbsp;%; reserva legal: 10&nbsp;%.</p>')
    RA0 = 173000 - 120000
    V = 280000; Vc = 0.3 * V; Vcr = 0.7 * V
    cob = 0.8 * (32000 + Vcr); CxC = 32000 + Vcr - cob
    MER = 45000 + 150000 - 165000
    sue = 4000 * 12; lat = 700 * 12; lat_p = 700 * 11; dep = 60000 / 5
    UAI = V - 165000 - sue - lat - dep; IR = round(UAI * 0.295 + 1e-9, 2); UN = UAI - IR
    RL = round(UN * 0.10 + 1e-9, 2)
    FO = Vc + cob - 150000 - sue - lat_p
    EF = 48000 + FO
    PN = 173000 + UN
    assert (RA0, cob, CxC, MER, UAI, IR, UN, RL, FO, EF, PN) == (53000, 182400, 45600, 30000, 46600, 13747, 32853, 3285.3, 60700, 108700, 205853)
    er = eeff('NutriVida S.A.', 'Estado de resultados de 2025 · en soles', [('r', 'Ventas', V, 'c-ing'), ('r', 'Costo de ventas', -165000, 'c-ccv'), ('s', 'Utilidad bruta', V - 165000),
              ('g', 'Gastos de operación'), ('r', 'Sueldos (4 000 × 12)', -sue, 'c-gas', 'i2'), ('r', 'Luz, agua y teléfono (700 × 12)', -lat, 'c-gas', 'i2'), ('r', 'Depreciación de muebles y enseres', -dep, 'c-gas', 'i2'),
              ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=2)
    efo = eeff('NutriVida S.A.', 'Actividades de operación de 2025 (método directo) · en soles', [('r', 'Cobro de ventas al contado', Vc, 'c-ing'), ('r', 'Cobro a clientes (80 % de la cuenta por cobrar)', cob, 'c-ing'),
               ('r', 'Pago de compras de mercadería', -150000, 'c-gas'), ('r', 'Pago de sueldos', -sue, 'c-gas'), ('r', 'Pago de luz, agua y teléfono (11 meses)', -lat_p, 'c-gas'),
               ('s', 'Efectivo neto de actividades de operación', FO), ('r', 'Efectivo al 1 de enero de 2025', 48000, 'c-act', ''), ('t', 'Efectivo al 31 de diciembre de 2025', EF)], dec=2)
    tab, fin = ecpn('NutriVida S.A.', 'Estado de cambios en el patrimonio neto de 2025 · en soles', (120000, 0, RA0),
                    [('Utilidad neta', None, None, UN), ('Reserva legal (10 %)', None, RL, -RL)], PN, 'Saldos al 31 de diciembre de 2025', 'Saldos al 1 de enero de 2025', dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas 280&nbsp;000') + ' (' + u('az', '30&nbsp;% al contado') + ', ' + u('az', '70&nbsp;% al crédito') + '); ' + u('az', 'se cobra el 80&nbsp;% de lo que se debía') + '; '
             + u('ma', 'costo de ventas 165&nbsp;000') + '; ' + u('az', 'compras al contado 150&nbsp;000') + '; ' + u('ma', 'sueldos 4&nbsp;000 al mes') + '; ' + u('ma', 'LAT 700 al mes, ') + u('na', 'diciembre sin pagar') + '; '
             + u('ma', 'depreciación en 5 años') + '; ' + u('na', 'impuesto se paga el año siguiente') + '; ' + u('mo', 'reserva legal 10&nbsp;%') + '.'),
        p('No piden estados completos, sino siete saldos. Lo más seguro es armar en borrador el ER, las actividades de operación y el ECPN, y leer de ahí cada saldo.'),
        paso(2, 'Resultados acumulados iniciales (la incógnita x)'),
        m(r'\mo{x}=173\,000-120\,000=53\,000'),
        paso(3, 'Cuentas por cobrar y mercadería'),
        m(r'\text{crédito}=70\%\times280\,000=196\,000\qquad \text{cobros}=80\%\times(32\,000+196\,000)=182\,400'),
        m(r'\az{\text{CxC final}}=32\,000+196\,000-182\,400=45\,600\qquad \az{\text{Mercadería}}=45\,000+150\,000-165\,000=30\,000'),
        paso(4, 'Resultado del ejercicio'),
        p('El LAT se registra por los 12 meses (devengado), aunque diciembre siga sin pagar. Depreciación: 60&nbsp;000 ÷ 5 = 12&nbsp;000.'),
        er,
        paso(5, 'Reserva legal'),
        m(r'10\%\times32\,853=3\,285.30\qquad \text{tope}=20\%\times120\,000=24\,000\ \checkmark'),
        p('Como la empresa empezó en 2024 sin reserva, el saldo final es 3&nbsp;285.30.'),
        paso(6, 'Flujo de operación y efectivo'),
        p('Solo lo cobrado y lo pagado: el impuesto no se pagó y el LAT de diciembre tampoco. La depreciación no es salida de efectivo.'),
        efo,
        paso(7, 'Patrimonio neto'),
        tab,
        p('La reserva legal solo traslada utilidades de una columna a otra: el patrimonio total crece exactamente en la utilidad neta (173&nbsp;000 + 32&nbsp;853 = 205&nbsp;853).'),
    ])
    A.append(article('sl-int-%d' % N, N, 'NutriVida S.A.: siete saldos finales de un mismo caso', 2, 'PC2 2026-0 · Preg. 4',
                     't-int-mapa t-int-orden t-er-reserva t-efe-directo', enun, sol,
                     'Resultado del ejercicio 32&nbsp;853.00; reserva legal 3&nbsp;285.30; flujo de operación 60&nbsp;700.00; efectivo 108&nbsp;700.00; mercadería 30&nbsp;000.00; cuentas por cobrar 45&nbsp;600.00; patrimonio neto 205&nbsp;853.00.',
                     err='<b>En el solucionario:</b> los siete resultados son correctos, pero en la hoja de movimientos la reserva legal queda en 0 y los resultados acumulados en 85&nbsp;853 (no se registró el traslado de 3&nbsp;285.30), mientras que su propio ECPN sí lo registra (resultados acumulados 82&nbsp;567.70). El patrimonio total no cambia.', bad=True)); N += 1

    # ================= Full Tennis (b, c, d) =================
    D2 = 2
    esf0 = eeff('Full Tennis S.A.', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 58880, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 65620, 'c-act'), ('r', 'Mercaderías', 128000, 'c-act'), ('s', 'Total activo corriente', 252500),
        ('g', 'Activo no corriente'), ('r', 'Equipos', 125000, 'c-act'), ('r', 'Depreciación acumulada Equipos', -17250, 'c-act'), ('s', 'Total activo no corriente', 107750), ('t', 'Total activo', 360250, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', 11520, 'c-pas'), ('r', 'Sueldos por pagar', 16000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 57600, 'c-pas'), ('s', 'Total pasivo', 85120),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 212500, 'c-pn'), ('r', 'Reserva legal', 9062, 'c-pn'), ('r', 'Resultados acumulados', 53568, 'c-pn'), ('s', 'Total patrimonio neto', 275130),
        ('t', 'Total pasivo y patrimonio neto', 360250, 'tpp')], check='ta=tpp', dec=D2)
    enun = ('Full Tennis S.A. comercializa artículos de tenis en todo el Perú y se constituyó el 1 de diciembre de 2022. Operaciones de 2024 (trabaje con dos decimales):<ol>'
            '<li>Las ventas de 2024 ascendieron a S/&nbsp;400&nbsp;000: 80&nbsp;% al crédito y el resto al contado.</li>'
            '<li>Las compras de mercadería de 2024 ascendieron a S/&nbsp;75&nbsp;000, todas al crédito; el inventario final fue S/&nbsp;98&nbsp;201.</li>'
            '<li>Se cobraron todas las cuentas por cobrar de 2023, salvo un cliente con facturas por S/&nbsp;15&nbsp;600, que se provisionaron como incobrables por el total. Al cierre de 2024 se cobró el 90&nbsp;% de las ventas al crédito.</li>'
            '<li>Se pagaron todas las cuentas por pagar comerciales de 2023 y el 70&nbsp;% de las compras al crédito de 2024.</li>'
            '<li>El impuesto a la renta de 2023 (S/&nbsp;11&nbsp;520) se pagó en marzo de 2024.</li>'
            '<li>El 1 de agosto de 2024 se solicitó un crédito bancario de S/&nbsp;120&nbsp;000 que se desembolsó el 1 de octubre; se paga en cuotas mensuales durante 4 años desde el 31 de octubre y devenga intereses de S/&nbsp;600 mensuales, que se pagan semestralmente.</li>'
            '<li>El 01 de noviembre se compró un camión de S/&nbsp;120&nbsp;000 (vida útil de 8 años): se pagó el 70&nbsp;% al contado y el 30&nbsp;% se pagará al tercer mes de la compra.</li>'
            '<li>Los sueldos mensuales de 2024 fueron S/&nbsp;8&nbsp;000 y se pagan el tercer día del mes siguiente; en 2024 se pagaron todos los sueldos pendientes de 2023.</li>'
            '<li>Luz, agua y teléfono: S/&nbsp;3&nbsp;000 cada mes, pagados en la última semana de cada mes.</li>'
            '<li>Los equipos se adquirieron el 1 de julio de 2022, con vida útil de 10 años y valor de rescate de S/&nbsp;10&nbsp;000.</li>'
            '<li>La junta general de accionistas capitalizó utilidades por S/&nbsp;15&nbsp;500.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;%; reserva legal 10&nbsp;%.</li>'
            '<li>La utilidad neta de 2024 es S/&nbsp;92&nbsp;919.70.</li></ol>' + esf0 +
            '<p><b>Se solicita:</b> a) estado de resultados de 2024 (7.50 puntos; resuelto en el tema «Estado de resultados»); b) estado de cambios en el patrimonio neto de 2024 (3.50 puntos); '
            'c) estado de flujos de efectivo de 2024 (6.75 puntos); d) al 31 de diciembre de 2024: activo corriente, activo no corriente y pasivo no corriente (0.75 puntos cada uno).</p>')
    UN = 92919.70
    # comprobación de la utilidad neta del enunciado
    UAI = 400000 - (128000 + 75000 - 98201) - 96000 - 36000 - 11500 - 2500 - 15600 - 1800
    IR = round(UAI * 0.295 + 1e-9, 2)
    assert abs(UAI - IR - UN) < 0.005, (UAI, IR)
    RL = round(UN * 0.10 + 1e-9, 2); CAP = 212500 + 15500
    assert 9062 + RL <= 0.2 * CAP
    RA = 53568 + UN - 15500 - RL
    PN = CAP + 9062 + RL + RA
    # EFE
    cob = 80000 + (65620 - 15600) + 0.9 * 320000
    pprov = 57600 + 0.7 * 75000
    psue = 16000 + 8000 * 11
    op = [('Cobro a clientes', cob), ('Pago a proveedores', -pprov), ('Pago de sueldos', -psue), ('Pago de impuestos (renta 2023)', -11520), ('Pago de luz, agua y teléfono', -36000)]
    inv = [('Pago por compra del camión (70 %)', -84000)]
    fi = [('Préstamo bancario recibido', 120000), ('Pago de cuotas del préstamo (3 × 2 500)', -7500)]
    O, I, F = [sum(v for _, v in g) for g in (op, inv, fi)]
    EF = 58880 + O + I + F
    assert (cob, pprov, psue, O, I, F, EF) == (418020, 110100, 104000, 156400, -84000, 112500, 243780)
    # ESF
    AC = EF + (15600 + 0.1 * 320000) - 15600 + 98201
    ANC = 120000 - 2500 + 125000 - (17250 + 11500)
    PC = IR + 8000 + 0.3 * 75000 + 36000 + 1800 + 30000
    PNC = 120000 - 7500 - 30000
    assert (AC, ANC, PNC, round(PC, 2)) == (373981, 213750, 82500, 137181.3)
    assert abs(AC + ANC - (PC + PNC + PN)) < 0.005
    tab, fin = ecpn('Full Tennis S.A.', 'Estado de cambios en el patrimonio neto de 2024 · en soles', (212500, 9062, 53568),
                    [('Utilidad neta del ejercicio', None, None, UN), ('Capitalización de utilidades', 15500, None, -15500), ('Reserva legal (10 % de la utilidad neta)', None, RL, -RL)],
                    PN, 'Saldos al 31 de diciembre de 2024', 'Saldos al 1 de enero de 2024', dec=D2)
    sol_b = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('mo', 'Saldos 2023: capital 212&nbsp;500, reserva 9&nbsp;062, resultados acumulados 53&nbsp;568') + '; ' + u('ve', 'utilidad neta 92&nbsp;919.70') + ' (dato); '
             + u('mo', 'capitalización de utilidades 15&nbsp;500') + '; ' + u('mo', 'reserva legal 10&nbsp;%') + '. No hay dividendos.'),
        paso(2, 'Capitalización y reserva legal'),
        p('Capitalizar utilidades es pasar 15&nbsp;500 de Resultados acumulados a Capital social: el patrimonio total no cambia. El tope de la reserva se mide con el capital nuevo:'),
        m(r'10\%\times92\,919.70=9\,291.97\qquad \text{tope}=20\%\times228\,000=45\,600\qquad 9\,062+9\,291.97=18\,353.97\le45\,600\ \checkmark'),
        paso(3, 'Estado de cambios en el patrimonio neto'),
        tab,
        m(r'\text{RA}=53\,568+92\,919.70-15\,500-9\,291.97=121\,695.73'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Full Tennis S.A. (b): cambios en el patrimonio', 2, 'PC2 2025-2 · Preg. 1 b',
                     't-pn-ecpn t-pn-aportes t-er-reserva', enun, sol_b, 'Capital social 228&nbsp;000.00; reserva legal 18&nbsp;353.97; resultados acumulados 121&nbsp;695.73; <b>patrimonio neto 368&nbsp;049.70</b>.',
                     goto=('sl-er-3', 'Ver el estado de resultados de este caso →'))); id_ft = N; N += 1

    rows = [('g', 'Actividades de operación')] + [('r', t, v, 'c-ing' if v > 0 else 'c-gas') for t, v in op] + [('s', 'Efectivo neto de actividades de operación', O),
            ('g', 'Actividades de inversión')] + [('r', t, v) for t, v in inv] + [('s', 'Efectivo neto de actividades de inversión', I),
            ('g', 'Actividades de financiamiento')] + [('r', t, v) for t, v in fi] + [('s', 'Efectivo neto de actividades de financiamiento', F),
            ('r', 'Aumento neto del efectivo', O + I + F, '', ''), ('r', 'Efectivo al 1 de enero de 2024', 58880, 'c-act', ''), ('t', 'Efectivo al 31 de diciembre de 2024', EF, 'eff'),
            ('k', 'Efectivo según el estado de situación financiera', EF, 'efesf')]
    efe = eeff('Full Tennis S.A.', 'Estado de flujos de efectivo de 2024 (método directo) · en soles', rows, check='eff=efesf', dec=D2)
    sol_c = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('az', 'Ventas al contado 20&nbsp;%') + '; ' + u('az', 'se cobra lo de 2023 menos 15&nbsp;600') + ' y ' + u('az', 'el 90&nbsp;% de las ventas al crédito') + '; '
             + u('na', 'se paga lo de 2023 y el 70&nbsp;% de las compras') + '; ' + u('na', 'sueldos: se pagan al mes siguiente') + '; ' + u('na', 'intereses semestrales') + ' (aún no se pagan); '
             + u('az', 'camión: 70&nbsp;% al contado') + '; ' + u('na', 'préstamo de 120&nbsp;000 en 48 cuotas desde el 31/10') + '.'),
        paso(2, 'Cobros'),
        m(r'\underbrace{80\,000}_{\text{contado}}+\underbrace{65\,620-15\,600}_{\text{CxC 2023}}+\underbrace{90\%\times320\,000}_{\text{crédito 2024}}=80\,000+50\,020+288\,000=418\,020'),
        p('Las facturas de 15&nbsp;600 no se cobraron: se provisionan (gasto) pero no entran como efectivo.'),
        paso(3, 'Pagos de operación'),
        m(r'\text{proveedores}=57\,600+70\%\times75\,000=110\,100\qquad \text{sueldos}=16\,000+11\times8\,000=104\,000'),
        p('El sueldo de diciembre de 2024 se paga en enero de 2025: se pagan los 16&nbsp;000 de 2023 y solo 11 meses de 2024. El LAT se paga cada mes: 12 × 3&nbsp;000 = 36&nbsp;000. El impuesto de 2023 (11&nbsp;520) va en operación (criterio del curso).'),
        paso(4, 'Inversión y financiamiento'),
        m(r'\text{camión}=70\%\times120\,000=84\,000\qquad \text{cuotas}=\frac{120\,000}{48}\times3=7\,500'),
        p('Cuotas de octubre, noviembre y diciembre. Los intereses (1&nbsp;800 devengados) se pagan semestralmente, en marzo de 2025: no hay pago de intereses en 2024.'),
        paso(5, 'Estado de flujos de efectivo'),
        efe,
    ])
    A.append(article('sl-int-%d' % N, N, 'Full Tennis S.A. (c): estado de flujos de efectivo', 2, 'PC2 2025-2 · Preg. 1 c',
                     't-efe-directo t-efe-devengado t-efe-criterios', 'Con los datos del caso Full Tennis S.A. (problema anterior), presente el estado de flujos de efectivo de 2024 por el método directo (6.75 puntos).', sol_c,
                     'Operación 156&nbsp;400.00; inversión (84&nbsp;000.00); financiamiento 112&nbsp;500.00; <b>efectivo final 243&nbsp;780.00</b>.', goto=('sl-int-%d' % id_ft, 'Ver el caso completo →'))); N += 1

    esf = eeff('Full Tennis S.A.', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 47600, 'c-act'), ('r', 'Provisión para cuentas de cobranza dudosa', -15600, 'c-act'),
        ('r', 'Mercaderías', 98201, 'c-act'), ('s', 'Total activo corriente', AC), ('g', 'Activo no corriente'), ('r', 'Vehículos', 120000, 'c-act'), ('r', 'Depreciación acumulada Vehículos', -2500, 'c-act'),
        ('r', 'Equipos', 125000, 'c-act'), ('r', 'Depreciación acumulada Equipos', -28750, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', IR, 'c-pas'), ('r', 'Sueldos por pagar', 8000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 22500, 'c-pas'),
        ('r', 'Cuentas por pagar diversas (saldo del camión)', 36000, 'c-pas'), ('r', 'Intereses por pagar', 1800, 'c-pas'), ('r', 'Préstamo bancario, porción corriente', 30000, 'c-pas'),
        ('s', 'Total pasivo corriente', PC), ('g', 'Pasivo no corriente'), ('r', 'Préstamo bancario, porción no corriente', PNC, 'c-pas'), ('s', 'Total pasivo no corriente', PNC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + PNC + fin[3], 'tpp')], check='ta=tpp', dec=D2)
    sol_d = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Solo piden tres cifras (' + u('az', 'activo corriente') + ', ' + u('az', 'activo no corriente') + ', ' + u('na', 'pasivo no corriente') + '), pero armar el ESF completo es la mejor forma de no equivocarse: si cuadra, las tres cifras están bien.'),
        paso(2, 'Activo corriente'),
        m(r'\text{CxC}=15\,600+10\%\times320\,000=47\,600\qquad \text{AC}=243\,780+47\,600-15\,600+98\,201=373\,981'),
        p('La provisión de 15&nbsp;600 resta a las cuentas por cobrar dentro del activo corriente.'),
        paso(3, 'Activo no corriente'),
        m(r'\text{dep. camión}=\frac{120\,000}{8\times12}\times2=2\,500\qquad \text{dep. equipos}=\frac{125\,000-10\,000}{10}=11\,500'),
        m(r'\text{ANC}=(120\,000-2\,500)+(125\,000-17\,250-11\,500)=117\,500+96\,250=213\,750'),
        paso(4, 'Pasivo: separar corriente y no corriente'),
        m(r'\text{quedan del préstamo}=120\,000-7\,500=112\,500\qquad \text{corriente}=12\times2\,500=30\,000\qquad \na{\text{no corriente}}=82\,500'),
        p('El saldo del camión (36&nbsp;000) se paga en febrero de 2025: es corriente. Los intereses (3 meses × 600 = 1&nbsp;800) y el impuesto de 2024 (38&nbsp;881.30) también son corrientes.'),
        paso(5, 'Estado de situación financiera'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Full Tennis S.A. (d): activo corriente, activo no corriente y pasivo no corriente', 2, 'PC2 2025-2 · Preg. 1 d',
                     't-int-cuadre t-int-ajustes', 'Con los datos del caso Full Tennis S.A., determine al 31 de diciembre de 2024: i) activo corriente; ii) activo no corriente; iii) pasivo no corriente (0.75 puntos cada uno).', sol_d,
                     'i) Activo corriente 373&nbsp;981.00; ii) activo no corriente 213&nbsp;750.00; iii) pasivo no corriente 82&nbsp;500.00. El ESF cuadra en 587&nbsp;731.00.', goto=('sl-int-%d' % id_ft, 'Ver el caso completo →'))); N += 1

    # ======================= PC2 2025-1: Organa S.A.C. =======================
    from pant import efe_rows
    D2 = 2
    esf0 = eeff('Organa S.A.C.', 'Saldos del estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo'), ('r', 'Efectivo', 166625, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 54000, 'c-act'), ('r', 'Mercadería', 58000, 'c-act'), ('r', 'Terrenos', 40000, 'c-act'),
        ('t', 'Total activo', 318625, 'ta'),
        ('g', 'Pasivo'), ('r', 'Tributos por pagar', 13625, 'c-pas'), ('r', 'Sueldos por pagar', 39000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 50000, 'c-pas'), ('r', 'Dividendos por pagar', 12000, 'c-pas'),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 154000, 'c-pn'), ('r', 'Reserva legal', 20000, 'c-pn'), ('r', 'Resultados acumulados', 30000, 'c-pn'),
        ('t', 'Total pasivo y patrimonio neto', 318625, 'tpp')], check='ta=tpp', dec=D2)
    assert 166625 + 54000 + 58000 + 40000 == 318625 == 13625 + 39000 + 50000 + 12000 + 154000 + 20000 + 30000
    caso = ('<p>Organa S.A.C. comercializa jugos naturales embotellados de 250&nbsp;ml en el mercado peruano; inició operaciones el 01 de junio de 2023. Trabaje con dos decimales. '
            'No hay puntaje parcial por ningún resultado ni por procedimiento.</p>' +
            '<p><b>Registros de enero a diciembre de 2024:</b></p><ol><li>Saldos finales al 31/12/2023:</li></ol>' + esf0 +
            '<ol start="2"><li>El 15 de febrero se vende mercadería por S/&nbsp;310&nbsp;000: 80&nbsp;% al crédito y 20&nbsp;% al contado.</li>'
            '<li>El 21 de febrero se adquiere al crédito mercadería por S/&nbsp;40&nbsp;000. Además, se pagan al contado fletes y seguros por S/&nbsp;1&nbsp;000.</li>'
            '<li>El 23 de febrero el cliente de la venta del 15 de febrero cancela el 60&nbsp;% de lo que adeudaba.</li>'
            '<li>El 25 de febrero la empresa cancela el 80&nbsp;% de la deuda de la compra del 21 de febrero.</li>'
            '<li>El 1 de agosto se paga S/&nbsp;48&nbsp;000 por el alquiler de un inmueble, que da derecho a usar el local por 2 años.</li>'
            '<li>El 1 de septiembre se adquieren a crédito muebles y enseres por S/&nbsp;60&nbsp;000.</li>'
            '<li>El 1 de noviembre se recibe un préstamo de S/&nbsp;600&nbsp;000 a 5 años. Se paga todos los primeros de cada mes, junto con intereses de S/&nbsp;2&nbsp;000 mensuales, a partir del 01 de diciembre de 2024. '
            'Con ese dinero la empresa compra al contado un terreno por S/&nbsp;450&nbsp;000.</li></ol>'
            '<p><b>Información adicional:</b></p><ol type="a"><li>Gastos operativos de 2024: sueldos S/&nbsp;3&nbsp;500 mensuales; luz, agua y teléfono S/&nbsp;600 mensuales. Los sueldos se pagaron oportunamente, incluido el saldo inicial; '
            'los recibos de luz, agua y teléfono de diciembre de 2024 no se han pagado.</li><li>El costo de ventas de 2024 es S/&nbsp;75&nbsp;500.</li><li>Muebles y enseres: vida útil de 5 años.</li>'
            '<li>La estimación de cobranza dudosa de 2024 equivale al 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;%, que se pagará el 28 de marzo de 2025. De aplicar, calcule el incremento de la reserva legal (10&nbsp;%, tope 20&nbsp;% del capital).</li></ol>'
            '<p><b>Se solicita:</b> 1) determinar al 31/12/2024 el alquiler pagado por adelantado LP, la depreciación acumulada de muebles y enseres, el préstamo por pagar LP, la estimación de cobranza dudosa y los intereses por pagar CP (5 puntos, 1 cada uno); '
            '2) elaborar el estado de resultados (5.36 puntos), el estado de flujos de efectivo (7.50 puntos) y el estado de cambios en el patrimonio neto (2.14 puntos) de 2024.</p>')
    V = 310000; cont = V * 0.2; cred = V * 0.8; cob = cred * 0.6; CXC = 54000 + cred - cob
    pagcp = 40000 * 0.8; CXP = 50000 + 40000 - pagcp; MER = 58000 + 40000 + 1000 - 75500
    alq = 48000 / 24 * 5; alqCP = 48000 / 24 * 12; alqLP = 48000 - alq - alqCP
    dep = 60000 / 5 / 12 * 4; inc = CXC * 0.05; lat = 600 * 12; sue = 3500 * 12
    cuota = 600000 / 60; prCP = cuota * 12; prLP = 600000 - cuota - prCP; INT = 2000 * 2
    ops = [('Gasto por alquileres (agosto a diciembre)', -alq, 'c-gas'), ('Gasto por sueldos', -sue, 'c-gas'), ('Gasto de luz, agua y teléfono', -lat, 'c-gas'),
           ('Depreciación de muebles y enseres (4 meses)', -dep, 'c-gas'), ('Gasto por incobrables', -inc, 'c-gas')]
    TO = sum(x[1] for x in ops); UB = V - 75500; UO = UB + TO; UAI = UO - INT; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (cob, CXC, CXP, MER, alq, alqCP, alqLP, dep, inc, prCP, prLP, TO, UB, UO, UAI, IR, UN) == (148800, 153200, 58000, 23500, 10000, 24000, 14000, 4000, 7660, 120000, 470000, -70860, 234500, 163640, 159640, 47093.8, 112546.2)
    er = eeff('Organa S.A.C.', 'Estado de resultados del 1 de enero al 31 de diciembre de 2024 · en soles',
              [('r', 'Ventas netas', V, 'c-ing'), ('r', 'Costo de ventas (dato b)', -75500, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Partidas operativas')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total partidas operativas', TO), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'),
               ('r', 'Gasto por intereses (noviembre y diciembre)', -INT, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas 310&nbsp;000') + ' (80&nbsp;% al crédito); el ' + u('ma', 'costo de ventas ya viene dado: 75&nbsp;500') + '; ' + u('az', 'alquiler de 2 años pagado el 01/08') + '; '
             + u('az', 'muebles desde el 01/09') + '; ' + u('na', 'préstamo de 600&nbsp;000 a 60 cuotas desde el 01/12') + ' con ' + u('ma', 'interés de 2&nbsp;000 al mes') + '; '
             + u('ma', 'sueldos y servicios mensuales') + '; ' + u('ma', 'incobrables: 5&nbsp;% de las CxC finales') + '; IR 29.5&nbsp;%.'),
        paso(2, 'Ventas y cuentas por cobrar'),
        m(r'\text{al crédito}=80\%\times310\,000=248\,000\qquad \text{cobro}=60\%\times248\,000=148\,800'),
        m(r'\text{CxC final}=54\,000+248\,000-148\,800=153\,200\qquad \ma{\text{incobrables}}=5\%\times153\,200=7\,660'),
        p('Primero hay que llegar al saldo final de las cuentas por cobrar, porque la estimación se calcula sobre él.'),
        paso(3, 'Alquiler, depreciación, sueldos y servicios'),
        m(r'\text{alquiler mensual}=\tfrac{48\,000}{24}=2\,000\qquad \ma{\text{gasto}}=5\times2\,000=10\,000'),
        m(r'\text{depreciación}=\tfrac{60\,000}{5}\times\tfrac{4}{12}=4\,000\qquad \ma{\text{sueldos}}=12\times3\,500=42\,000\qquad \ma{\text{servicios}}=12\times600=7\,200'),
        p('Los servicios de diciembre no se pagaron, pero igual son gasto de 2024: el gasto es de los 12 meses.'),
        paso(4, 'Intereses: dos meses devengados'),
        p('El préstamo se recibió el 1 de noviembre. Se devengan los intereses de noviembre (pagados el 1 de diciembre) y los de diciembre (se pagan el 1 de enero): 2 × 2&nbsp;000 = 4&nbsp;000.'),
        paso(5, 'Impuesto y utilidad neta'),
        m(r'\text{UB}=310\,000-75\,500=234\,500\qquad \text{UO}=234\,500-70\,860=163\,640\qquad \text{UAI}=163\,640-4\,000=159\,640'),
        m(r'\text{IR}=29.5\%\times159\,640=47\,093.80\qquad \text{UN}=\am{112\,546.20}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Organa S.A.C. (1): estado de resultados', 3, 'PC2 2025-1 · Preg. 2 a',
                     't-er-niveles t-er-devengado t-int-ajustes', caso, sol, 'Utilidad bruta 234&nbsp;500.00; partidas operativas (70&nbsp;860.00); utilidad operativa 163&nbsp;640.00; UAI 159&nbsp;640.00; IR 47&nbsp;093.80; <b>utilidad neta 112&nbsp;546.20</b>.')); id_or = N; N += 1

    RL10 = round(UN * 0.10 + 1e-9, 2); tope = 0.2 * 154000; RL = tope - 20000
    assert RL10 == 11254.62 and 20000 + RL10 > tope and RL == 10800
    PN = 154000 + 30800 + 30000 + UN - RL
    tab, fin = ecpn('Organa S.A.C.', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2024 · en soles', (154000, 20000, 30000),
                    [('Utilidad neta de 2024', None, None, UN), ('Reserva legal (hasta el tope)', None, RL, -RL)],
                    PN, 'Saldos al 31 de diciembre de 2024', 'Saldos al 1 de enero de 2024', dec=D2)
    assert round(fin[2], 2) == 131746.2 and round(fin[3], 2) == 316546.2
    op = [('Cobro de ventas al contado', cont), ('Cobro de cuentas por cobrar', cob), ('Pago de fletes y seguros sobre compras', -1000), ('Pago a proveedores', -pagcp),
          ('Pago de alquileres por adelantado', -48000), ('Pago de sueldos (12 meses + saldo inicial)', -(sue + 39000)), ('Pago de luz, agua y teléfono (11 meses)', -600 * 11)]
    inv = [('Pago por compra de terreno', -450000)]
    fi = [('Préstamo bancario recibido', 600000), ('Pago de la cuota del préstamo (01/12)', -cuota), ('Pago de intereses (01/12)', -2000)]
    EF = 166625 + sum(v for g in (op, inv, fi) for _, v in g)
    rows, (O, I, F, EFf) = efe_rows(op, inv, fi, 166625, 'Efectivo al 1 de enero de 2024', 'Efectivo al 31 de diciembre de 2024', EF)
    assert (O, I, F, EFf) == (42200, -450000, 588000, 346825)
    efe = eeff('Organa S.A.C.', 'Estado de flujos de efectivo del 1 de enero al 31 de diciembre de 2024 (método directo) · en soles', rows, check='eff=efesf', dec=D2)
    AC = EF + CXC - inc + MER + alqCP; ANC = 40000 + 450000 + 60000 - dep + alqLP
    TRI = 13625 + IR; CPD = 60000 + 600
    PC = TRI + CXP + CPD + prCP + 2000 + 12000; PNC = prLP
    assert (AC, ANC, round(PC, 2), PNC) == (539865, 560000, 313318.8, 470000) and abs(AC + ANC - (PC + PNC + fin[3])) < 0.005
    esf = eeff('Organa S.A.C.', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'), ('r', 'Estimación de cobranza dudosa', -inc, 'c-act'),
        ('r', 'Mercadería', MER, 'c-act'), ('r', 'Alquiler pagado por adelantado CP', alqCP, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Terrenos', 490000, 'c-act'), ('r', 'Muebles y enseres', 60000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -dep, 'c-act'),
        ('r', 'Alquiler pagado por adelantado LP', alqLP, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', TRI, 'c-pas'), ('r', 'Cuentas por pagar comerciales', CXP, 'c-pas'), ('r', 'Cuentas por pagar diversas (muebles 60 000 + servicios 600)', CPD, 'c-pas'),
        ('r', 'Préstamo por pagar CP', prCP, 'c-pas'), ('r', 'Intereses por pagar CP', 2000, 'c-pas'), ('r', 'Dividendos por pagar', 12000, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo por pagar LP', prLP, 'c-pas'), ('s', 'Total pasivo no corriente', PNC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + PNC + fin[3], 'tpp')], check='ta=tpp', dec=D2)
    cuadro = simple(['Partida al 31/12/2024 · cálculo', 'S/'], [
        ['Alquiler pagado por adelantado LP · 48&nbsp;000 − 10&nbsp;000 (gasto) − 24&nbsp;000 (próximos 12 meses)', '14&nbsp;000.00'],
        ['Depreciación acumulada muebles y enseres · 60&nbsp;000 ÷ 5 × 4/12', '(4&nbsp;000.00)'],
        ['Préstamo por pagar LP · 600&nbsp;000 − 10&nbsp;000 (cuota pagada) − 12 × 10&nbsp;000 (corriente)', '470&nbsp;000.00'],
        ['Estimación de cobranza dudosa · 5&nbsp;% × 153&nbsp;200', '(7&nbsp;660.00)'],
        ['Intereses por pagar CP · interés de diciembre, se paga el 01/01/2025', '2&nbsp;000.00']])
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 112&nbsp;546.20') + ' (problema anterior); ' + u('mo', 'reserva legal con tope de 20&nbsp;% de 154&nbsp;000') + '; ' + u('na', 'no se declaran dividendos nuevos') + ' y los 12&nbsp;000 por pagar siguen sin pagarse; '
             + u('az', 'cada cobro y pago de los registros') + ' va al EFE; ' + u('na', 'préstamo en 60 cuotas mensuales de 10&nbsp;000') + '.'),
        paso(2, 'Las cinco partidas del cuadro 1'),
        cuadro,
        p('El préstamo se paga en cuotas de 600&nbsp;000 ÷ 60 = 10&nbsp;000. Ya se pagó la del 1 de diciembre; las 12 de 2025 son corrientes (120&nbsp;000) y el resto es no corriente.'),
        paso(3, 'Reserva legal: aquí sí manda el tope'),
        m(r'10\%\times112\,546.20=11\,254.62\qquad \text{tope}=20\%\times154\,000=30\,800'),
        m(r'20\,000+11\,254.62=31\,254.62>30\,800\ \Rightarrow\ \text{reserva}=30\,800-20\,000=\am{10\,800}'),
        tab,
        paso(4, 'Estado de flujos de efectivo'),
        p('Operación: ventas al contado (62&nbsp;000), cobro de clientes (148&nbsp;800), fletes (−1&nbsp;000), proveedores (−32&nbsp;000), alquiler (−48&nbsp;000), sueldos de los 12 meses más el saldo inicial (−81&nbsp;000) '
          'y servicios de 11 meses (−6&nbsp;600). Inversión: el terreno. Financiamiento: el préstamo, la primera cuota y los intereses pagados (en el curso, los intereses pagados van aquí). '
          'Los muebles se compraron al crédito: no son flujo.'),
        efe,
        paso(5, 'Estado de situación financiera (para comprobar)'),
        p('No se pide completo, pero armarlo confirma las cifras del cuadro 1 y del EFE. La mercadería final es 58&nbsp;000 + 40&nbsp;000 + 1&nbsp;000 − 75&nbsp;500 = 23&nbsp;500.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Organa S.A.C. (2): cuadro de partidas, patrimonio y flujo de efectivo', 3, 'PC2 2025-1 · Preg. 1, 2 b y 2 c',
                     't-pn-reservas t-pn-ecpn t-efe-directo t-efe-criterios t-int-cuadre', 'Con los datos de Organa S.A.C. (problema anterior), determine las cinco partidas del cuadro 1 y elabore el estado de flujos de efectivo y el estado de cambios en el patrimonio neto de 2024.', sol,
                     'Cuadro 1: alquiler LP 14&nbsp;000.00; depreciación acumulada (4&nbsp;000.00); préstamo LP 470&nbsp;000.00; estimación (7&nbsp;660.00); intereses por pagar 2&nbsp;000.00. Reserva legal 10&nbsp;800.00 (tope); '
                     'patrimonio 316&nbsp;546.20; EFE: operación 42&nbsp;200.00, inversión (450&nbsp;000.00), financiamiento 588&nbsp;000.00, <b>efectivo final 346&nbsp;825.00</b>.',
                     err='<b>En el solucionario:</b> en el estado de situación financiera están intercambiados los rótulos «Total de pasivo corriente» y «Total de pasivo no corriente» (313&nbsp;318.80 es el corriente y 470&nbsp;000.00 el no corriente), '
                         'y el estado de resultados llama «utilidad financiera» a la utilidad antes de impuestos. Las cifras son correctas.', goto=('sl-int-%d' % id_or, 'Ver el caso completo →'))); N += 1

    # ======================= PC2 2024-0: FruttiTutti SAC (misma plantilla que Organa) =======================
    esf0 = eeff('FruttiTutti SAC', 'Saldos del estado de situación financiera al 31 de diciembre de 2022 · en soles', [
        ('g', 'Activo'), ('r', 'Efectivo', 166625, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 48000, 'c-act'), ('r', 'Mercadería', 54000, 'c-act'), ('r', 'Terrenos', 40000, 'c-act'),
        ('t', 'Total activo', 308625, 'ta'),
        ('g', 'Pasivo'), ('r', 'Tributos por pagar', 10625, 'c-pas'), ('r', 'Sueldos por pagar', 36000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 50000, 'c-pas'), ('r', 'Dividendos por pagar', 12000, 'c-pas'),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 150000, 'c-pn'), ('r', 'Reserva legal', 20000, 'c-pn'), ('r', 'Resultados acumulados', 30000, 'c-pn'),
        ('t', 'Total pasivo y patrimonio neto', 308625, 'tpp')], check='ta=tpp')
    assert 166625 + 48000 + 54000 + 40000 == 308625 == 10625 + 36000 + 50000 + 12000 + 150000 + 20000 + 30000
    caso = ('<p>FruttiTutti SAC comercializa jugos embotellados de 350&nbsp;ml en el mercado peruano; inició operaciones el 01 de junio de 2022. Elabore los cálculos con dos decimales. '
            'Es la misma plantilla que la PC2 2025-1 (Organa), con otras cifras: sirve como segundo intento.</p><ol><li>Saldos finales al 31/12/2022:</li></ol>' + esf0 +
            '<ol start="2"><li>El 15 de febrero se vende mercadería por S/&nbsp;290&nbsp;000: 90&nbsp;% al crédito y 10&nbsp;% al contado.</li>'
            '<li>El 21 de febrero se adquiere al crédito mercadería por S/&nbsp;40&nbsp;000; además se pagan fletes y seguros por S/&nbsp;1&nbsp;500.</li>'
            '<li>El 23 de febrero el cliente de la venta del 15 de febrero cancela el 80&nbsp;% de lo que adeudaba.</li>'
            '<li>El 24 de febrero la empresa cancela el 90&nbsp;% de la deuda de la compra del 21 de febrero.</li>'
            '<li>El 1 de agosto se paga S/&nbsp;48&nbsp;000 por el alquiler de un inmueble por 2 años.</li>'
            '<li>El 1 de septiembre se adquieren a crédito muebles y enseres por S/&nbsp;60&nbsp;000.</li>'
            '<li>El 1 de noviembre se recibe un préstamo de S/&nbsp;600&nbsp;000 a 5 años, que se paga todos los primeros de cada mes junto con intereses de S/&nbsp;2&nbsp;000 mensuales, a partir del 01 de diciembre de 2023. '
            'Con ese dinero se compra al contado un terreno por S/&nbsp;400&nbsp;000.</li></ol>'
            '<p><b>Información adicional:</b></p><ol type="a"><li>Sueldos S/&nbsp;2&nbsp;500 mensuales y luz, agua y teléfono S/&nbsp;500 mensuales. Los sueldos de 2023 se pagaron oportunamente; los recibos de diciembre de luz, agua y teléfono no se han cancelado.</li>'
            '<li>El costo de ventas de 2023 es S/&nbsp;75&nbsp;500.</li><li>Muebles y enseres: vida útil de 5 años.</li><li>La provisión para incobrables de 2023 equivale al 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;%, que se pagará el 28 de marzo de 2024; reserva legal: 10&nbsp;% de la utilidad neta.</li></ol>'
            '<p><b>Se solicita:</b> 1) determinar al 31/12/2023 el alquiler pagado por adelantado CP, la depreciación acumulada de muebles y enseres, el préstamo por pagar LP, la provisión para incobrables y el efectivo (5 puntos); '
            '2) elaborar el estado de resultados, el estado de flujos de efectivo y el estado de cambios en el patrimonio neto de 2023 (15 puntos).</p>')
    V = 290000; cont = V * 0.1; cred = V * 0.9; cob = cred * 0.8; CXC = 48000 + cred - cob; pagcp = 40000 * 0.9; CXP = 50000 + 40000 - pagcp; MER = 54000 + 40000 + 1500 - 75500
    inc = round(CXC * 0.05, 2)
    ops = [('Gasto por alquileres (agosto a diciembre)', -10000, 'c-gas'), ('Gasto por sueldos', -30000, 'c-gas'), ('Gasto de luz, agua y teléfono', -6000, 'c-gas'),
           ('Depreciación de muebles y enseres (4 meses)', -4000, 'c-gas'), ('Gasto por incobrables', -inc, 'c-gas')]
    TO = sum(x[1] for x in ops); UB = V - 75500; UO = UB + TO; UAI = UO - 4000; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (cob, CXC, CXP, MER, inc, TO, UB, UO, UAI, IR, UN) == (208800, 100200, 54000, 20000, 5010, -55010, 214500, 159490, 155490, 45869.55, 109620.45)
    RL10 = round(UN * 0.1 + 1e-9, 2); tope = 0.2 * 150000; RL = tope - 20000
    assert RL10 == 10962.05 and 20000 + RL10 > tope and RL == 10000
    er = eeff('FruttiTutti SAC', 'Estado de resultados del 1 de enero al 31 de diciembre de 2023 · en soles',
              [('r', 'Ventas netas', V, 'c-ing'), ('r', 'Costo de ventas (dato b)', -75500, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Partidas operativas')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total partidas operativas', TO), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'),
               ('r', 'Gasto por intereses (noviembre y diciembre)', -4000, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=2)
    PN = 150000 + 30000 + 30000 + UN - RL
    tab, fin = ecpn('FruttiTutti SAC', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2023 · en soles', (150000, 20000, 30000),
                    [('Utilidad neta de 2023', None, None, UN), ('Reserva legal (hasta el tope)', None, RL, -RL)], PN, 'Saldos al 31 de diciembre de 2023', 'Saldos al 1 de enero de 2023', dec=2)
    assert round(fin[2], 2) == 129620.45 and round(fin[3], 2) == 309620.45
    op = [('Cobro de ventas al contado', cont), ('Cobro de cuentas por cobrar', cob), ('Pago de fletes y seguros sobre compras', -1500), ('Pago a proveedores', -pagcp),
          ('Pago de alquileres por adelantado', -48000), ('Pago de sueldos (12 meses)', -30000), ('Pago de luz, agua y teléfono (11 meses)', -5500)]
    inv = [('Pago por compra de terreno', -400000)]
    fi = [('Préstamo bancario recibido', 600000), ('Pago de la cuota del préstamo (01/12)', -10000), ('Pago de intereses (01/12)', -2000)]
    EF = 166625 + sum(v for g in (op, inv, fi) for _, v in g)
    rows, (O, I, F, EFf) = efe_rows(op, inv, fi, 166625, 'Efectivo al 1 de enero de 2023', 'Efectivo al 31 de diciembre de 2023', EF)
    assert (O, I, F, EFf) == (116800, -400000, 588000, 471425)
    efe = eeff('FruttiTutti SAC', 'Estado de flujos de efectivo del 1 de enero al 31 de diciembre de 2023 (método directo) · en soles', rows, check='eff=efesf', dec=2)
    AC = EF + CXC - inc + MER + 24000; ANC = 440000 + 60000 - 4000 + 14000; PC = 10625 + IR + 36000 + CXP + 60500 + 120000 + 2000 + 12000
    assert (AC, ANC, round(PC, 2)) == (610615, 510000, 340994.55) and abs(AC + ANC - (PC + 470000 + fin[3])) < 0.005
    esf = eeff('FruttiTutti SAC', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'), ('r', 'Provisión para incobrables', -inc, 'c-act'),
        ('r', 'Mercadería', MER, 'c-act'), ('r', 'Alquiler pagado por adelantado CP', 24000, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Terrenos', 440000, 'c-act'), ('r', 'Muebles y enseres', 60000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -4000, 'c-act'),
        ('r', 'Alquiler pagado por adelantado LP', 14000, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', 10625 + IR, 'c-pas'), ('r', 'Sueldos por pagar (saldo de 2022)', 36000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', CXP, 'c-pas'),
        ('r', 'Cuentas por pagar diversas (muebles 60 000 + servicios 500)', 60500, 'c-pas'), ('r', 'Préstamo por pagar CP', 120000, 'c-pas'), ('r', 'Intereses por pagar', 2000, 'c-pas'),
        ('r', 'Dividendos por pagar', 12000, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo por pagar LP', 470000, 'c-pas'), ('s', 'Total pasivo no corriente', 470000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + 470000 + fin[3], 'tpp')], check='ta=tpp', dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Mismos pasos que en Organa; cambian las cifras y dos detalles: aquí ' + u('na', 'los sueldos por pagar iniciales (36&nbsp;000) no se dice que se paguen') + ', y el cuadro pide el ' + u('az', 'alquiler CP') + ' y el ' + u('az', 'efectivo') + '. '
             + u('ve', 'Ventas 290&nbsp;000') + ' (90&nbsp;% al crédito, se cobra el 80&nbsp;%); ' + u('ma', 'costo de ventas dado: 75&nbsp;500') + '; IR 29.5&nbsp;%.'),
        paso(2, 'Estado de resultados'),
        m(r'\text{CxC final}=48\,000+261\,000-208\,800=100\,200\qquad \ma{\text{incobrables}}=5\%\times100\,200=5\,010'),
        m(r'\text{UO}=214\,500-55\,010=159\,490\qquad \text{UAI}=159\,490-4\,000=155\,490\qquad \text{IR}=45\,869.55\qquad \text{UN}=\am{109\,620.45}'),
        er,
        paso(3, 'Reserva legal: el tope aplica aunque el enunciado no lo diga'),
        m(r'10\%\times109\,620.45=10\,962.05\qquad \text{tope}=20\%\times150\,000=30\,000\qquad 30\,000-20\,000=\am{10\,000}'),
        p('El enunciado solo dice «10&nbsp;% de la utilidad neta», pero el tope del 20&nbsp;% del capital es una regla legal: el solucionario la aplica igual.'),
        tab,
        paso(4, 'Estado de flujos de efectivo'),
        p('Operación: 29&nbsp;000 + 208&nbsp;800 − 1&nbsp;500 − 36&nbsp;000 − 48&nbsp;000 − 30&nbsp;000 − 5&nbsp;500 = 116&nbsp;800. Inversión: el terreno (−400&nbsp;000). Financiamiento: préstamo, primera cuota e intereses (588&nbsp;000).'),
        efe,
        paso(5, 'Cuadro 1 y estado de situación financiera'),
        p('Cuadro 1: alquiler pagado por adelantado CP 24&nbsp;000.00; depreciación acumulada (4&nbsp;000.00); préstamo LP 470&nbsp;000.00; provisión para incobrables (5&nbsp;010.00); efectivo 471&nbsp;425.00.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'FruttiTutti SAC: el mismo caso de Organa con otras cifras', 3, 'PC2 2024-0 · Preg. 1 y 2',
                     't-er-niveles t-pn-reservas t-efe-directo t-int-cuadre', caso, sol,
                     'Utilidad neta 109&nbsp;620.45; reserva legal 10&nbsp;000.00 (tope); patrimonio 309&nbsp;620.45; EFE: operación 116&nbsp;800, inversión (400&nbsp;000), financiamiento 588&nbsp;000, <b>efectivo final 471&nbsp;425</b>; total activo 1&nbsp;120&nbsp;615.',
                     err='<b>En el solucionario:</b> igual que en Organa, están intercambiados los rótulos «Total de pasivo corriente» y «Total de pasivo no corriente», y el encabezado del ESF dice «Del 01-01.23 al 31.12.23» en vez de «al 31.12.23». Las cifras son correctas.',
                     goto=('sl-int-%d' % id_or, 'Ver el caso Organa, explicado paso a paso →'))); N += 1

    # ======================= PC2 2024-2: La Cuchareable S.A. =======================
    saldos = simple(['Cuenta del estado de situación financiera al 31/12/2022', 'S/'], [
        ['Capital social', '150&nbsp;000'], ['Cuentas por cobrar comerciales', '45&nbsp;700'], ['Cuentas por pagar comerciales', '36&nbsp;000'], ['Depreciación acumulada de equipos', '(1&nbsp;000)'],
        ['Efectivo', '31&nbsp;800'], ['Equipos', '140&nbsp;000'], ['Mercadería', '80&nbsp;000'], ['Préstamos bancarios CP', '30&nbsp;000'], ['Resultados acumulados', '34&nbsp;300'],
        ['Reserva legal', '29&nbsp;000'], ['Sueldos por pagar', '10&nbsp;000'], ['Tributos por pagar', '7&nbsp;200']])
    assert 45700 - 1000 + 31800 + 140000 + 80000 == 296500 == 150000 + 36000 + 30000 + 34300 + 29000 + 10000 + 7200
    equipos = simple(['Equipo', 'Fecha de adquisición', 'Costo', 'Valor de rescate', 'Dep. acumulada al 31/12/2022'], [
        ['Equipo 1', '01/12/2022', '140&nbsp;000', '20&nbsp;000', '(1&nbsp;000)'], ['Equipo 2', '01/08/2023', '105&nbsp;000', '15&nbsp;000', 'n/a']])
    caso = ('<p>«La Cuchareable S.A.» comercializa cremas de casa (huancaína, mayonesa, mostaza, entre otras) que adquiere de un proveedor local; inició operaciones en 2020. '
            'Los saldos de sus cuentas al 31 de diciembre de 2022 son (en desorden, como en el examen):</p>' + saldos +
            '<p><b>Movimientos de 2023</b> (use dos decimales cuando sea necesario):</p><ol>'
            '<li>5 de enero: vende mercadería por S/&nbsp;350&nbsp;000; el 15&nbsp;% se recibe en efectivo y el 85&nbsp;% a crédito.</li>'
            '<li>12 de enero: compra mercaderías al crédito por S/&nbsp;55&nbsp;000 y paga S/&nbsp;2&nbsp;300 al contado por transporte y seguros de esta compra.</li>'
            '<li>20 de enero: el cliente del 5 de enero paga el 70&nbsp;% del saldo pendiente.</li>'
            '<li>31 de marzo: se paga el impuesto a la renta pendiente del periodo anterior.</li>'
            '<li>10 de julio: se pagan S/&nbsp;60&nbsp;000 por el alquiler de un almacén por 4 años; el alquiler inicia el 1 de octubre de 2023.</li>'
            '<li>01 de agosto: compra un equipo por S/&nbsp;105&nbsp;000 (20&nbsp;% al contado y 80&nbsp;% a crédito), con valor de rescate de S/&nbsp;15&nbsp;000.</li>'
            '<li>25 de septiembre: paga la totalidad del préstamo bancario y los intereses totales generados, que ascendieron a S/&nbsp;4&nbsp;000.</li></ol>'
            '<p><b>Información adicional:</b></p><ol type="a"><li>Los sueldos anuales ascendieron a S/&nbsp;100&nbsp;000; al cierre queda pendiente de pago diciembre de 2023 (S/&nbsp;17&nbsp;500).</li>'
            '<li>Gastos mensuales de servicios: luz S/&nbsp;700, agua S/&nbsp;800, teléfono S/&nbsp;500. Al cierre no se pagaron los recibos de noviembre y diciembre.</li>'
            '<li>Se sabe que el saldo final de efectivo al 31/12/2023 es S/&nbsp;70&nbsp;550.</li>'
            '<li>Los equipos tienen una vida útil de 10 años:</li></ol>' + equipos +
            '<ol type="a" start="5"><li>El inventario físico final de mercaderías asciende a S/&nbsp;12&nbsp;000.</li><li>Impuesto a la renta 29.5&nbsp;% (se pagará el siguiente año); reserva legal 10&nbsp;%.</li>'
            '<li>En junta general de accionistas se capitalizaron utilidades por S/&nbsp;10&nbsp;000 y se aprobó el reparto de dividendos por S/&nbsp;50&nbsp;000 (se pagarán el siguiente año).</li></ol>'
            '<p><b>Se solicita:</b> 1) estado de situación financiera (5 puntos); 2) estado de resultados (5 puntos); 3) estado de cambios en el patrimonio neto (3 puntos); '
            '4) estado de flujos de efectivo (5.5 puntos); 5) activo corriente, activo no corriente y pasivo corriente (0.5 puntos cada uno).</p>')
    V = 350000; cont = V * 0.15; cred = V * 0.85; cob = cred * 0.7; CXC = 45700 + cred - cob
    CV = 80000 + 55000 + 2300 - 12000; UB = V - CV
    alq = 60000 / 48 * 3; alqCP = 60000 / 48 * 12; alqLP = 60000 - alq - alqCP
    d1 = (140000 - 20000) / 10; d2 = (105000 - 15000) / 10 * 5 / 12; DEP = d1 + d2
    lat = 2000 * 12
    ops = [('Gasto de sueldos', -100000, 'c-gas'), ('Gasto de alquileres (octubre a diciembre)', -alq, 'c-gas'), ('Gasto de luz, agua y teléfono', -lat, 'c-gas'),
           ('Depreciación de equipos (12 000 + 3 750)', -DEP, 'c-gas')]
    TO = sum(x[1] for x in ops); UO = UB + TO; INT = 4000; UAI = UO - INT; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (cont, cob, CXC, CV, UB, alq, alqCP, alqLP, d1, d2, TO, UO, UAI, IR, UN) == (52500, 208250, 134950, 125300, 224700, 3750, 15000, 41250, 12000, 3750, -143500, 81200, 77200, 22774, 54426)
    er = eeff('La Cuchareable S.A.', 'Estado de resultados del 1 de enero al 31 de diciembre de 2023 · en soles',
              [('r', 'Ventas', V, 'c-ing'), ('g', 'Costo de ventas'), ('r', 'Inventario inicial', 80000, 'c-ccv', 'i2'), ('r', 'Compras', 55000, 'c-ccv', 'i2'), ('r', 'Fletes y seguros sobre compras', 2300, 'c-ccv', 'i2'),
               ('r', 'Inventario final', -12000, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Gastos operativos')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total gastos operativos', TO), ('s', 'Utilidad operativa', UO), ('g', 'Gastos financieros'),
               ('r', 'Gasto por intereses', -INT, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Los saldos vienen en desorden: primero clasifícalos (' + u('az', 'activo') + ', ' + u('na', 'pasivo') + ', ' + u('mo', 'patrimonio') + '); suman 296&nbsp;500 por cada lado. '
             + u('ve', 'Ventas 350&nbsp;000') + ' (85&nbsp;% al crédito); ' + u('ma', 'compras 55&nbsp;000 + fletes 2&nbsp;300') + '; ' + u('az', 'alquiler de 4 años desde el 01/10') + '; '
             + u('az', 'equipo 2 desde el 01/08') + '; ' + u('ma', 'sueldos 100&nbsp;000 y servicios 2&nbsp;000 al mes') + '; ' + u('ma', 'intereses 4&nbsp;000') + '; IR 29.5&nbsp;%.'),
        paso(2, 'Costo de ventas'),
        m(r'\text{CV}=80\,000+55\,000+2\,300-12\,000=125\,300\qquad \text{UB}=350\,000-125\,300=224\,700'),
        p('Los fletes y seguros de la compra son parte del costo de la mercadería, no un gasto operativo.'),
        paso(3, 'Alquiler y depreciación'),
        m(r'\text{alquiler mensual}=\tfrac{60\,000}{48}=1\,250\qquad \ma{\text{gasto}}=3\times1\,250=3\,750'),
        p('Se pagó en julio, pero el alquiler empieza el 1 de octubre: de julio a septiembre no hay gasto.'),
        m(r'\text{equipo 1}=\tfrac{140\,000-20\,000}{10}=12\,000\qquad \text{equipo 2}=\tfrac{105\,000-15\,000}{10}\times\tfrac{5}{12}=3\,750'),
        paso(4, 'Sueldos y servicios: el gasto es de 12 meses'),
        m(r'\ma{\text{sueldos}}=100\,000\qquad \ma{\text{servicios}}=12\times(700+800+500)=24\,000'),
        paso(5, 'Impuesto y utilidad neta'),
        m(r'\text{UO}=224\,700-143\,500=81\,200\qquad \text{UAI}=81\,200-4\,000=77\,200'),
        m(r'\text{IR}=29.5\%\times77\,200=22\,774\qquad \text{UN}=\am{54\,426}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'La Cuchareable S.A. (1): estado de resultados', 3, 'PC2 2024-2 · Preg. 2',
                     't-er-niveles t-er-costo t-er-devengado', caso, sol, 'Costo de ventas 125&nbsp;300; utilidad bruta 224&nbsp;700; utilidad operativa 81&nbsp;200; UAI 77&nbsp;200; IR 22&nbsp;774; <b>utilidad neta 54&nbsp;426</b>.')); id_cu = N; N += 1

    RL10 = round(UN * 0.10 + 1e-9, 2); CAP1 = 150000 + 10000; tope = 0.2 * CAP1; RL = tope - 29000
    assert RL10 == 5442.6 and 29000 + RL10 > tope and RL == 3000
    PN = CAP1 + tope + 34300 + UN - 10000 - RL - 50000
    tab, fin = ecpn('La Cuchareable S.A.', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2023 · en soles', (150000, 29000, 34300),
                    [('Utilidad neta del ejercicio', None, None, UN), ('Capitalización de utilidades', 10000, None, -10000), ('Reserva legal (hasta el tope)', None, RL, -RL), ('Dividendos declarados', None, None, -50000)],
                    PN, 'Saldos al 31 de diciembre de 2023', 'Saldos al 1 de enero de 2023', dec=D2)
    assert (fin[0], fin[1], round(fin[2], 2), round(fin[3], 2)) == (160000, 32000, 25726, 217726)
    op = [('Cobro de ventas al contado', cont), ('Cobro a clientes', cob), ('Pago de fletes y seguros de compras', -2300), ('Pago del impuesto a la renta de 2022', -7200),
          ('Pago de alquiler por adelantado', -60000), ('Pago de sueldos (saldo inicial + 11 meses)', -(10000 + 100000 - 17500)), ('Pago de servicios (10 meses)', -2000 * 10)]
    inv = [('Pago por compra de equipo (20 %)', -21000)]
    fi = [('Pago del préstamo bancario', -30000), ('Pago de intereses', -4000)]
    EF = 31800 + sum(v for g in (op, inv, fi) for _, v in g)
    rows, (O, I, F, EFf) = efe_rows(op, inv, fi, 31800, 'Efectivo al 1 de enero de 2023', 'Efectivo al 31 de diciembre de 2023', EF)
    assert (O, I, F, EFf) == (78750, -21000, -34000, 55550)
    efe = eeff('La Cuchareable S.A.', 'Estado de flujos de efectivo del 1 de enero al 31 de diciembre de 2023 (método directo) · en soles', rows, check='eff=efesf', dec=D2)
    AC = EF + CXC + 12000 + alqCP; ANC = alqLP + 245000 - (1000 + DEP)
    PCo = IR + 17500 + (36000 + 55000) + (84000 + 4000) + 50000
    assert (AC, ANC, PCo) == (217500, 269500, 269274) and abs(AC + ANC - (PCo + fin[3])) < 0.005
    esf = eeff('La Cuchareable S.A.', 'Estado de situación financiera al 31 de diciembre de 2023 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'), ('r', 'Mercadería', 12000, 'c-act'),
        ('r', 'Alquiler pagado por adelantado CP', alqCP, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Alquiler pagado por adelantado LP', alqLP, 'c-act'), ('r', 'Equipos', 245000, 'c-act'), ('r', 'Depreciación acumulada de equipos', -(1000 + DEP), 'c-act'),
        ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', IR, 'c-pas'), ('r', 'Sueldos por pagar', 17500, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 91000, 'c-pas'),
        ('r', 'Cuentas por pagar diversas (equipo 84 000 + servicios 4 000)', 88000, 'c-pas'), ('r', 'Dividendos por pagar', 50000, 'c-pas'), ('s', 'Total pasivo corriente', PCo),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PCo + fin[3], 'tpp')], check='ta=tpp', dec=D2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 54&nbsp;426') + ' (problema anterior); ' + u('mo', 'capitalización de 10&nbsp;000') + ' y ' + u('na', 'dividendos de 50&nbsp;000 por pagar') + '; '
             + u('mo', 'reserva legal 10&nbsp;%') + ' (el tope de 20&nbsp;% es regla del curso); los cobros y pagos de los 7 movimientos y de los datos a) y b) van al EFE.'),
        paso(2, 'Reserva legal con el capital después de capitalizar'),
        m(r'10\%\times54\,426=5\,442.60\qquad \text{tope}=20\%\times(150\,000+10\,000)=32\,000'),
        m(r'29\,000+5\,442.60>32\,000\ \Rightarrow\ \text{reserva}=32\,000-29\,000=\am{3\,000}'),
        tab,
        paso(3, 'Estado de flujos de efectivo'),
        m(r'\text{cobro a clientes}=70\%\times(85\%\times350\,000)=208\,250\qquad \text{sueldos pagados}=10\,000+(100\,000-17\,500)=92\,500'),
        p('En sueldos se paga la deuda inicial (10&nbsp;000) y 11 meses del año; servicios, 10 meses de 2&nbsp;000. El préstamo y los intereses pagados van en financiamiento; el 20&nbsp;% al contado del equipo va en inversión.'),
        efe,
        p('Con estos movimientos el efectivo final es <b>55&nbsp;550</b>, no 70&nbsp;550 como dice el dato c): ver la nota de abajo.'),
        paso(4, 'Estado de situación financiera y la parte 5'),
        m(r'\text{CxC}=45\,700+297\,500-208\,250=134\,950\qquad \text{alquiler: CP}=12\times1\,250=15\,000,\ \text{LP}=60\,000-3\,750-15\,000=41\,250'),
        p('Todo el pasivo es corriente: el préstamo ya se pagó, y el impuesto, los sueldos, las deudas y los dividendos vencen en 2024.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'La Cuchareable S.A. (2): patrimonio, flujo de efectivo y situación financiera', 3, 'PC2 2024-2 · Preg. 1, 3, 4 y 5',
                     't-pn-reservas t-pn-ecpn t-efe-directo t-int-cuadre', 'Con los datos de La Cuchareable S.A. (problema anterior), presente el estado de cambios en el patrimonio neto, el estado de flujos de efectivo y el estado de situación financiera de 2023, y determine el activo corriente, el activo no corriente y el pasivo corriente.', sol,
                     'Reserva legal 3&nbsp;000 (tope); patrimonio 217&nbsp;726; EFE: operación 78&nbsp;750, inversión (21&nbsp;000), financiamiento (34&nbsp;000), efectivo final 55&nbsp;550. '
                     '<b>5) Activo corriente 217&nbsp;500; activo no corriente 269&nbsp;500; pasivo corriente 269&nbsp;274</b>; total 487&nbsp;000.',
                     err='<b>En el enunciado:</b> el dato c) dice que el efectivo final es S/&nbsp;70&nbsp;550, pero los movimientos dan 55&nbsp;550 (diferencia de 15&nbsp;000). El solucionario oficial también llega a 55&nbsp;550 y no usa el dato c). '
                         'En el examen, confía en tu EFE y en que el ESF cuadre (487&nbsp;000 por cada lado).', goto=('sl-int-%d' % id_cu, 'Ver el caso completo →'))); N += 1

    # ======================= PC2 2024-1: ABC S.A., bebidas gaseosas (trimestre) =======================
    esf0 = eeff('ABC S.A.', 'Estado de situación financiera al 31 de diciembre de 20x5 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 35546, 'c-act'), ('r', 'Inversiones en valores CP (b)', 20000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 12000, 'c-act'),
        ('r', 'Estimación para incobrables', -1200, 'c-act'), ('r', 'Mercaderías', 10000, 'c-act'), ('r', 'Alquiler pagado por adelantado CP', 8000, 'c-act'), ('s', 'Total activo corriente', 84346),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres', 15000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -3000, 'c-act'), ('s', 'Total activo no corriente', 12000),
        ('t', 'Total activo', 96346, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Cuentas por pagar comerciales', 20000, 'c-pas'), ('r', 'Préstamo por pagar CP', 12000, 'c-pas'), ('r', 'Intereses por pagar (a)', 900, 'c-pas'), ('s', 'Total pasivo corriente', 32900),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo por pagar LP', 6000, 'c-pas'), ('s', 'Total pasivo no corriente', 6000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 31000, 'c-pn'), ('r', 'Reserva legal', 6000, 'c-pn'), ('r', 'Resultados acumulados', 20446, 'c-pn'), ('s', 'Total patrimonio neto', 57446),
        ('t', 'Total pasivo y patrimonio neto', 96346, 'tpp')], check='ta=tpp')
    assert 35546 + 20000 + 12000 - 1200 + 10000 + 8000 == 84346 and 32900 + 6000 + 57446 == 96346
    caso = ('<p>ABC S.A. comercializa bebidas gaseosas desde el 01 de enero de 20x4. Al 31 de diciembre de 20x5 presenta este estado de situación financiera '
            '(en el examen el préstamo CP figura como 12&nbsp;900, una errata: con 12&nbsp;000 el pasivo corriente suma los 32&nbsp;900 impresos):</p>' + esf0 +
            '<p>(a) Intereses devengados del préstamo recibido el 01 de agosto de 20x5 (ver ítem 8). (b) 2&nbsp;000 acciones de S/&nbsp;10.00 cada una.</p>'
            '<p><b>Información del primer trimestre de 20x6:</b></p><ol>'
            '<li>El 01 de febrero se compra un vehículo de reparto por S/&nbsp;12&nbsp;000: S/&nbsp;5&nbsp;000 al contado y el resto a crédito. Tasa de depreciación anual: 10&nbsp;%.</li>'
            '<li>Ventas: al contado S/&nbsp;30&nbsp;000 y al crédito S/&nbsp;20&nbsp;000 (pendientes de cobro al 31 de marzo). Compras: al contado S/&nbsp;10&nbsp;000 y al crédito S/&nbsp;25&nbsp;000 (pendientes de pago al 31 de marzo).</li>'
            '<li>Además se recibió efectivo por: a) cobro del saldo inicial de cuentas por cobrar, S/&nbsp;10&nbsp;000; b) cobro por adelantado de una mercadería que se entregará el 15 de abril, S/&nbsp;12&nbsp;000; c) una donación en efectivo, S/&nbsp;5&nbsp;400.</li>'
            '<li>Se recibieron donaciones de mercaderías por S/&nbsp;3&nbsp;000 y se identificó una pérdida de mercadería por S/&nbsp;2&nbsp;000. El inventario físico al 31 de marzo se valorizó en S/&nbsp;31&nbsp;000.</li>'
            '<li>Los sueldos ascienden a S/&nbsp;3&nbsp;000 mensuales. Se pagaron enero y febrero; marzo se paga en la primera semana de abril.</li>'
            '<li>Los muebles y enseres se deprecian al 10&nbsp;% anual y se adquirieron el 01 de enero de 20x4.</li>'
            '<li>El alquiler pagado por adelantado corresponde a S/&nbsp;12&nbsp;000 pagados por un año, a partir del 01 de setiembre de 20x5.</li>'
            '<li>Préstamo del 01 de agosto de 20x5 por S/&nbsp;18&nbsp;000: intereses de S/&nbsp;180 mensuales que se pagan junto a las cuotas; 3 cuotas iguales de S/&nbsp;6&nbsp;000 que vencen el 30/06/x6, el 31/12/x6 y el 30/06/x7.</li>'
            '<li>El 01 de marzo se venden al contado 1&nbsp;200 acciones a S/&nbsp;13.00 cada una.</li>'
            '<li>La estimación para incobrables debe quedar en el 10&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;% (por pagar en marzo de 20x7); reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital social.</li>'
            '<li>Se otorgan dividendos por S/&nbsp;2&nbsp;000, que se pagaron en efectivo en febrero de 20x6.</li></ol>'
            '<p><b>Se pide:</b> a) estado de resultados del primer trimestre de 20x6; b) estado de cambios en el patrimonio neto del primer trimestre de 20x6; c) estado de situación financiera al 31 de marzo de 20x6.</p>')
    CV = 10000 + 35000 + 3000 - 2000 - 31000; UB = 50000 - CV
    sue = 3 * 3000; alq = 3 * 1000; CXC = 12000 - 10000 + 20000; inc = round(0.10 * CXC - 1200, 2)
    dMyE = 15000 * 0.10 * 3 / 12; dVeh = 12000 * 0.10 * 2 / 12; INT = 3 * 180; gacc = 1200 * 13 - 1200 * 10
    ops = [('Gasto de sueldos', -sue, 'c-gas'), ('Gasto de alquileres', -alq, 'c-gas'), ('Gasto por incobrables', -inc, 'c-gas'), ('Donación recibida en efectivo', 5400, 'c-ing'),
           ('Donación recibida de mercaderías', 3000, 'c-ing'), ('Pérdida de mercaderías', -2000, 'c-gas'), ('Depreciación del vehículo (2 meses)', -dVeh, 'c-gas'),
           ('Depreciación de muebles y enseres (3 meses)', -dMyE, 'c-gas')]
    TO = round(sum(x[1] for x in ops), 2); UO = UB + TO; FIN = gacc - INT; UAI = UO + FIN; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (CV, UB, CXC, inc, dMyE, dVeh, gacc, TO, UO, FIN, UAI, IR, UN) == (15000, 35000, 22000, 1000, 375, 200, 3600, -7175, 27825, 3060, 30885, 9111.08, 21773.92)
    er = eeff('ABC S.A.', 'Estado de resultados del 1 de enero al 31 de marzo de 20x6 · en soles',
              [('r', 'Ventas', 50000, 'c-ing'), ('g', 'Costo de ventas'), ('r', 'Inventario inicial de mercaderías', 10000, 'c-ccv', 'i2'), ('r', 'Compras', 35000, 'c-ccv', 'i2'),
               ('r', 'Donación de mercadería recibida', 3000, 'c-ccv', 'i2'), ('r', 'Pérdida de mercaderías', -2000, 'c-ccv', 'i2'), ('r', 'Inventario final de mercaderías', -31000, 'c-ccv', 'i2'),
               ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Partidas operativas')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total partidas operativas', TO), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'),
               ('r', 'Gasto de intereses (3 × 180)', -INT, 'c-gas', 'i2'), ('r', 'Utilidad en venta de inversiones', gacc, 'c-ing', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI),
               ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('El periodo es un <b>trimestre</b> (enero a marzo de 20x6). ' + u('ve', 'Ventas 50&nbsp;000') + '; ' + u('ma', 'compras 35&nbsp;000') + '; ' + u('ve', 'donaciones') + ' en efectivo y en mercadería; '
             + u('ma', 'pérdida de mercadería 2&nbsp;000') + '; ' + u('na', 'cobro adelantado de 12&nbsp;000') + ' (aún no es venta); ' + u('az', 'vehículo desde el 01/02') + '; '
             + u('ve', 'venta de 1&nbsp;200 acciones') + '; ' + u('ma', 'incobrables: 10&nbsp;% de las CxC finales') + '.'),
        paso(2, 'Costo de ventas: la mercadería donada y la perdida mueven el inventario'),
        m(r'\text{CV}=10\,000+35\,000+3\,000-2\,000-31\,000=15\,000\qquad \text{UB}=50\,000-15\,000=35\,000'),
        p('La mercadería donada entra al almacén (y se puede vender); la perdida sale sin venderse. Por eso se suman y restan para hallar lo vendido. Su efecto en la utilidad va aparte, '
          'en las partidas operativas: la donación es un ingreso (+3&nbsp;000) y la pérdida un gasto (−2&nbsp;000). El cobro adelantado de 12&nbsp;000 <b>no</b> es venta: es un pasivo (anticipo de clientes).'),
        paso(3, 'Partidas operativas'),
        m(r'\text{CxC final}=12\,000-10\,000+20\,000=22\,000\qquad \ma{\text{incobrables}}=10\%\times22\,000-1\,200=1\,000'),
        p('La estimación debe <b>quedar</b> en 2&nbsp;200; como ya había 1&nbsp;200, el gasto del trimestre es solo la diferencia.'),
        m(r'\text{sueldos}=3\times3\,000=9\,000\qquad \text{alquiler}=3\times\tfrac{12\,000}{12}=3\,000'),
        m(r'\text{muebles}=15\,000\times10\%\times\tfrac{3}{12}=375\qquad \text{vehículo}=12\,000\times10\%\times\tfrac{2}{12}=200'),
        paso(4, 'Partidas financieras'),
        m(r'\text{intereses}=3\times180=540\qquad \ve{\text{ganancia en acciones}}=1\,200\times(13-10)=3\,600'),
        paso(5, 'Impuesto y utilidad neta'),
        m(r'\text{UAI}=27\,825+3\,060=30\,885\qquad \text{IR}=29.5\%\times30\,885=9\,111.08\qquad \text{UN}=\am{21\,773.92}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'ABC S.A., bebidas gaseosas (1): estado de resultados del trimestre', 3, 'PC2 2024-1 · a',
                     't-er-niveles t-er-costo t-er-devengado', caso, sol, 'Costo de ventas 15&nbsp;000; utilidad bruta 35&nbsp;000; utilidad operativa 27&nbsp;825; UAI 30&nbsp;885; IR 9&nbsp;111.08; <b>utilidad neta 21&nbsp;773.92</b>.',
                     err='<b>En el enunciado:</b> el ESF inicial imprime «Préstamo por pagar CP 12,900», pero con esa cifra el pasivo corriente no suma 32&nbsp;900; el solucionario usa 12&nbsp;000 (las dos cuotas de 6&nbsp;000 de 20x6). '
                         '<b>En el solucionario:</b> el encabezado del estado de resultados dice «Del 01.01.X6 al 31.12.X6»; debe ser al 31.03.X6. Las cifras son correctas.')); id_ab = N; N += 1

    RL10 = round(UN * 0.10 + 1e-9, 2); tope = 0.2 * 31000; RL = tope - 6000
    assert RL10 == 2177.39 and 6000 + RL10 > tope and RL == 200
    PN = 31000 + 6200 + 20446 + UN - RL - 2000
    tab, fin = ecpn('ABC S.A.', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de marzo de 20x6 · en soles', (31000, 6000, 20446),
                    [('Utilidad neta del trimestre', None, None, UN), ('Reserva legal (hasta el tope)', None, RL, -RL), ('Dividendos del periodo', None, None, -2000)],
                    PN, 'Saldos al 31 de marzo de 20x6', 'Saldos al 1 de enero de 20x6', dec=2)
    assert round(fin[2], 2) == 40019.92 and round(fin[3], 2) == 77219.92
    EF = 35546 - 5000 + 30000 - 10000 + 10000 + 12000 + 5400 - 2 * 3000 + 15600 - 2000
    AC = EF + 8000 + CXC - 2200 + 31000 + 5000; ANC = 15000 - 3375 + 12000 - 200
    PC = IR + 3000 + 45000 + 7000 + 12000 + 1440 + 12000; PNC = 6000
    assert (EF, AC, ANC, round(PC, 2)) == (85546, 149346, 23425, 89551.08) and abs(AC + ANC - (PC + PNC + fin[3])) < 0.005
    esf = eeff('ABC S.A.', 'Estado de situación financiera al 31 de marzo de 20x6 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Inversiones en valores CP (800 acciones)', 8000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'),
        ('r', 'Estimación para incobrables', -2200, 'c-act'), ('r', 'Mercaderías', 31000, 'c-act'), ('r', 'Alquiler pagado por adelantado CP', 5000, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres', 15000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -3375, 'c-act'), ('r', 'Vehículos', 12000, 'c-act'),
        ('r', 'Depreciación acumulada Vehículos', -200, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', IR, 'c-pas'), ('r', 'Sueldos por pagar', 3000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 45000, 'c-pas'),
        ('r', 'Cuentas por pagar diversas (vehículo)', 7000, 'c-pas'), ('r', 'Préstamo por pagar CP', 12000, 'c-pas'), ('r', 'Intereses por pagar', 1440, 'c-pas'), ('r', 'Anticipo de clientes', 12000, 'c-pas'),
        ('s', 'Total pasivo corriente', PC),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo por pagar LP', 6000, 'c-pas'), ('s', 'Total pasivo no corriente', PNC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + PNC + fin[3], 'tpp')], check='ta=tpp', dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 21&nbsp;773.92') + ' (problema anterior); ' + u('mo', 'reserva legal con tope de 20&nbsp;% de 31&nbsp;000') + '; ' + u('mo', 'dividendos de 2&nbsp;000 ya pagados') + '; '
             + u('na', 'préstamo con cuotas en junio y diciembre de 20x6 y junio de 20x7') + '; no se pide el EFE, pero el efectivo final sale de sumar los cobros y pagos.'),
        paso(2, 'Reserva legal: casi en el tope'),
        m(r'10\%\times21\,773.92=2\,177.39\qquad \text{tope}=20\%\times31\,000=6\,200\qquad 6\,200-6\,000=\am{200}'),
        tab,
        paso(3, 'Saldos al 31 de marzo'),
        m(r'\text{efectivo}=35\,546-5\,000+30\,000-10\,000+10\,000+12\,000+5\,400-6\,000+15\,600-2\,000=85\,546'),
        m(r'\text{acciones}=20\,000-12\,000=8\,000\qquad \text{intereses por pagar}=900+540=1\,440'),
        p('Al 31 de marzo de 20x6 vencen en los próximos 12 meses las cuotas de junio y diciembre de 20x6 (12&nbsp;000, corriente); la de junio de 20x7 sigue no corriente (6&nbsp;000). '
          'El anticipo de 12&nbsp;000 es un pasivo hasta que se entregue la mercadería, el 15 de abril.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'ABC S.A., bebidas gaseosas (2): patrimonio y situación financiera al 31 de marzo', 2, 'PC2 2024-1 · b y c',
                     't-pn-reservas t-pn-ecpn t-int-cuadre t-int-ajustes', 'Con los datos de ABC S.A. (problema anterior), elabore el estado de cambios en el patrimonio neto del primer trimestre de 20x6 y el estado de situación financiera al 31 de marzo de 20x6.', sol,
                     'Reserva legal 200 (tope); resultados acumulados 40&nbsp;019.92; patrimonio 77&nbsp;219.92; efectivo 85&nbsp;546; <b>total activo 172&nbsp;771</b>.', goto=('sl-int-%d' % id_ab, 'Ver el caso completo →'))); N += 1

    # ======================= PC2 2023-2: Compañía ABC, equipos de cómputo (semestre) =======================
    esf0 = eeff('Compañía ABC', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', 10000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 40000, 'c-act'), ('r', 'Estimación para incobrables', -4000, 'c-act'),
        ('r', 'Mercaderías', 20000, 'c-act'), ('r', 'Alquiler pagado por adelantado (nota a)', 9000, 'c-act'), ('r', 'Seguro pagado por adelantado (nota b)', 22000, 'c-act'), ('s', 'Total activo corriente', 97000),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres (nota c)', 60000, 'c-act'), ('r', 'Depreciación acumulada', -15000, 'c-act'), ('r', 'Vehículos (nota c)', 24000, 'c-act'),
        ('r', 'Depreciación acumulada', -8000, 'c-act'), ('s', 'Total activo no corriente', 61000), ('t', 'Total activo', 158000, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Cuentas por pagar comerciales', 19000, 'c-pas'), ('r', 'Dividendos por pagar', 1000, 'c-pas'), ('s', 'Total pasivo corriente', 20000),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', 70000, 'c-pn'), ('r', 'Reserva legal', 12000, 'c-pn'), ('r', 'Resultados acumulados', 56000, 'c-pn'), ('s', 'Total patrimonio neto', 138000),
        ('t', 'Total pasivo y patrimonio neto', 158000, 'tpp')], check='ta=tpp')
    assert 10000 + 40000 - 4000 + 20000 + 9000 + 22000 == 97000 and 60000 - 15000 + 24000 - 8000 == 61000 and 20000 + 138000 == 158000
    af = simple(['Activo fijo', 'Costo', 'Valor residual', 'Tasa anual', 'Fecha de adquisición', 'Dep. acumulada'], [
        ['Muebles y enseres', '60&nbsp;000', '10&nbsp;000', '10&nbsp;%', '01/01/2022', '15&nbsp;000'], ['Vehículo 1', '12&nbsp;000', '2&nbsp;000', '20&nbsp;%', '01/01/2023', '4&nbsp;000'],
        ['Vehículo 2', '12&nbsp;000', '2&nbsp;000', '20&nbsp;%', '01/01/2023', '4&nbsp;000'], ['TOT', 'Total', '84&nbsp;000', '', '', '', '23&nbsp;000']])
    caso = ('<p>La Compañía ABC comercializa equipos de cómputo y, como ingreso adicional poco frecuente, da mantenimiento a esos equipos. Con su estado de situación financiera al 31 de diciembre de 2024 '
            'y la información adicional, prepare los estados financieros del <b>primer semestre de 2025</b> (redondee a dos decimales).</p>' + esf0 +
            '<p>(Nota a) Alquiler de un inmueble pagado el 01 de octubre de 2024: S/&nbsp;12&nbsp;000 por un año. (Nota b) Prima de seguro pagada el 01 de diciembre de 2024: S/&nbsp;24&nbsp;000 por un año. (Nota c) Detalle del activo fijo:</p>' + af +
            '<ol><li>Las ventas del semestre ascendieron a S/&nbsp;150&nbsp;000 (S/&nbsp;100&nbsp;000 al contado y S/&nbsp;50&nbsp;000 al crédito). De las ventas al crédito se cobraron S/&nbsp;30&nbsp;000 con un descuento por pronto pago del 10&nbsp;%: se recibieron solo S/&nbsp;27&nbsp;000. '
            'Además se cobraron S/&nbsp;7&nbsp;000 del saldo de cuentas por cobrar al 31 de diciembre de 2024.</li>'
            '<li>Las compras del semestre fueron S/&nbsp;50&nbsp;000 (S/&nbsp;10&nbsp;000 al contado y S/&nbsp;40&nbsp;000 al crédito, aún no pagadas al 30 de junio). Del saldo de cuentas por pagar al 31/12/2024 se canceló S/&nbsp;13&nbsp;000.</li>'
            '<li>Se pagaron fletes sobre compras por S/&nbsp;5&nbsp;000.</li>'
            '<li>El 01 de febrero de 2025 se recibe un préstamo de S/&nbsp;18&nbsp;000, con interés mensual de S/&nbsp;150; se cancelará con los intereses en dos cuotas iguales: el 31 de mayo de 2026 y el 30 de noviembre de 2026.</li>'
            '<li>Los sueldos mensuales ascienden a S/&nbsp;10&nbsp;000 y se pagan el primer día del mes siguiente.</li>'
            '<li>Política anual: el saldo final de la estimación para cobranza dudosa equivale al 10&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>'
            '<li>El inventario físico final de mercaderías al 30 de junio de 2025 asciende a S/&nbsp;40&nbsp;000.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;% (por pagar en marzo de 2026) y la reserva legal correspondiente.</li>'
            '<li>El 30 de junio de 2025 se decide capitalizar utilidades por S/&nbsp;17&nbsp;000.</li></ol>'
            '<p><b>Se solicita:</b> a) estado de situación financiera al 30 de junio de 2025 (5.60 puntos); b) estado de resultados del 01 de enero al 30 de junio de 2025 (8 puntos); '
            'c) estado de cambios en el patrimonio neto (2.40 puntos); d) estado de flujos de efectivo (4 puntos), los tres del mismo periodo.</p>')
    VB = 150000; PP = 3000; VN = VB - PP; CV = 20000 + 50000 + 5000 - 40000; UB = VN - CV
    CXC = 40000 + 50000 - 30000 - 7000; EST = CXC * 0.10 * 6 / 12; rev = 4000 - EST
    ops = [('Gasto de sueldos (6 meses)', -60000, 'c-gas'), ('Gasto de seguros (6 × 2 000)', -12000, 'c-gas'), ('Gasto de alquileres (6 × 1 000)', -6000, 'c-gas'),
           ('Depreciación de muebles y enseres', -2500, 'c-gas'), ('Depreciación del vehículo 1', -1000, 'c-gas'), ('Depreciación del vehículo 2', -1000, 'c-gas'),
           ('Recupero de la estimación para incobrables', rev, 'c-ing')]
    TO = sum(x[1] for x in ops); UO = UB + TO; INT = 5 * 150; UAI = UO - INT; IR = round(UAI * 0.295 + 1e-9, 2); UN = round(UAI - IR, 2)
    assert (VN, CV, UB, CXC, EST, rev, TO, UO, UAI, IR, UN) == (147000, 35000, 112000, 53000, 2650, 1350, -81150, 30850, 30100, 8879.5, 21220.5)
    er = eeff('Compañía ABC', 'Estado de resultados del 1 de enero al 30 de junio de 2025 · en soles',
              [('r', 'Ventas brutas', VB, 'c-ing'), ('r', 'Descuento por pronto pago concedido', -PP, 'c-ing'), ('s', 'Ventas netas', VN), ('g', 'Costo de ventas'),
               ('r', 'Inventario inicial de mercaderías', 20000, 'c-ccv', 'i2'), ('r', 'Compras', 50000, 'c-ccv', 'i2'), ('r', 'Fletes sobre compras', 5000, 'c-ccv', 'i2'),
               ('r', 'Inventario final de mercaderías', -40000, 'c-ccv', 'i2'), ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Partidas operativas')] +
              [('r', t, v, c, 'i2') for t, v, c in ops] + [('r', 'Total partidas operativas', TO), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'),
               ('r', 'Gasto de intereses (febrero a junio)', -INT, 'c-gas', 'i2'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (29.5 %)', -IR, 'c-gas'), ('t', 'Utilidad neta', UN)], dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Periodo: <b>un semestre</b>. ' + u('ve', 'Ventas 150&nbsp;000') + ' con ' + u('ve', 'pronto pago concedido de 3&nbsp;000') + '; ' + u('ma', 'compras 50&nbsp;000 + fletes 5&nbsp;000') + '; '
             + u('az', 'alquiler y seguro pagados por adelantado') + ' que se van consumiendo; ' + u('na', 'préstamo del 01/02') + ' con interés de 150 al mes; ' + u('ma', 'sueldos de 10&nbsp;000 al mes') + '; '
             + u('az', 'estimación para incobrables') + ' según una política <b>anual</b>; IR 29.5&nbsp;%.'),
        paso(2, 'Ventas netas y costo de ventas'),
        m(r'\text{pronto pago}=10\%\times30\,000=3\,000\qquad \text{ventas netas}=150\,000-3\,000=147\,000'),
        m(r'\text{CV}=20\,000+50\,000+5\,000-40\,000=35\,000\qquad \text{UB}=147\,000-35\,000=112\,000'),
        p('Con el criterio actual del curso, el pronto pago <b>concedido</b> se resta de las ventas brutas. El solucionario de 2023-2 lo puso en las partidas financieras: la utilidad bruta y la operativa cambian (115&nbsp;000 y 33&nbsp;850), '
          'pero la UAI y la utilidad neta son las mismas.'),
        paso(3, 'Consumo de los adelantados y depreciación'),
        m(r'\text{seguro}=\tfrac{24\,000}{12}\times6=12\,000\qquad \text{alquiler}=\tfrac{12\,000}{12}\times6=6\,000'),
        m(r'\text{muebles}=(60\,000-10\,000)\times10\%\times\tfrac{6}{12}=2\,500\qquad \text{cada vehículo}=(12\,000-2\,000)\times20\%\times\tfrac{6}{12}=1\,000'),
        paso(4, 'La estimación para incobrables baja: hay un recupero'),
        m(r'\text{CxC final}=40\,000+50\,000-30\,000-7\,000=53\,000'),
        m(r'\text{estimación final}=53\,000\times10\%\times\tfrac{6}{12}=2\,650\qquad \ve{\text{recupero}}=4\,000-2\,650=1\,350'),
        p('El solucionario usa 5&nbsp;% (la mitad del 10&nbsp;%): entiende que la política es <b>anual</b> y el periodo es un semestre. La estimación tiene que quedar en 2&nbsp;650; como había 4&nbsp;000, se reduce en 1&nbsp;350, y esa reducción es un ingreso. '
          'Si el enunciado no dijera «anual», la estimación sería 5&nbsp;300 y habría un gasto de 1&nbsp;300.'),
        paso(5, 'Sueldos, intereses, impuesto y utilidad neta'),
        m(r'\ma{\text{sueldos}}=6\times10\,000=60\,000\qquad \text{intereses}=5\times150=750'),
        m(r'\text{UAI}=30\,850-750=30\,100\qquad \text{IR}=29.5\%\times30\,100=8\,879.50\qquad \text{UN}=\am{21\,220.50}'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Compañía ABC, equipos de cómputo (1): estado de resultados del semestre', 3, 'PC2 2023-2 · b',
                     't-er-ventas t-er-niveles t-er-devengado t-int-ajustes', caso, sol, 'Ventas netas 147&nbsp;000; utilidad bruta 112&nbsp;000; utilidad operativa 30&nbsp;850; UAI 30&nbsp;100; IR 8&nbsp;879.50; <b>utilidad neta 21&nbsp;220.50</b>.',
                     err='<b>En el solucionario (criterio antiguo):</b> el descuento por pronto pago concedido (3&nbsp;000) está en las partidas financieras, no restado de las ventas, por lo que muestra una utilidad bruta de 115&nbsp;000 y una operativa de 33&nbsp;850. '
                         'Con el criterio actual del curso van 112&nbsp;000 y 30&nbsp;850; la UAI (30&nbsp;100) no cambia. Además, rotula el recupero de 1&nbsp;350 como «gasto de incobrables» con signo positivo, y el ECPN dice «20X5» en vez de 2025.')); id_cc = N; N += 1

    RL = round(UN * 0.10 + 1e-9, 2); CAP1 = 70000 + 17000
    assert RL == 2122.05 and 12000 + RL <= 0.2 * CAP1
    PN = CAP1 + 12000 + RL + 56000 + UN - RL - 17000
    tab, fin = ecpn('Compañía ABC', 'Estado de cambios en el patrimonio neto del 1 de enero al 30 de junio de 2025 · en soles', (70000, 12000, 56000),
                    [('Utilidad neta del semestre', None, None, UN), ('Reserva legal (10 %)', None, RL, -RL), ('Capitalización de utilidades', 17000, None, -17000)],
                    PN, 'Saldos al 30 de junio de 2025', 'Saldos al 1 de enero de 2025', dec=2)
    assert round(fin[2], 2) == 58098.45 and round(fin[3], 2) == 159220.5
    op = [('Cobro de ventas al contado', 100000), ('Cobro de cuentas por cobrar (con descuento)', 27000), ('Cobro de cuentas por cobrar de 2024', 7000), ('Pago de compras al contado', -10000),
          ('Pago de fletes sobre compras', -5000), ('Pago a proveedores (saldo de 2024)', -13000), ('Pago de sueldos (enero a mayo)', -50000)]
    fi = [('Préstamo bancario recibido', 18000)]
    EF = 10000 + sum(v for g in (op, fi) for _, v in g)
    rows, (O, I, F, EFf) = efe_rows(op, [], fi, 10000, 'Efectivo al 1 de enero de 2025', 'Efectivo al 30 de junio de 2025', EF)
    assert (O, I, F, EFf) == (56000, 0, 18000, 84000)
    rows = [r_ for r_ in rows if not (r_[0] == 's' and 'inversión' in r_[1])]
    rows = [r_ if r_ != ('g', 'Actividades de inversión') else ('r', 'Actividades de inversión (no hubo movimientos)', 0, '', '') for r_ in rows]
    efe = eeff('Compañía ABC', 'Estado de flujos de efectivo del 1 de enero al 30 de junio de 2025 (método directo) · en soles', rows, check='eff=efesf', dec=2)
    AC = EF + CXC - EST + 40000 + 3000 + 10000; ANC = 60000 - 17500 + 24000 - 10000
    PC = IR + 10000 + 46000 + 750 + 9000 + 1000; PNC = 9000
    assert (AC, ANC, round(PC, 2)) == (187350, 56500, 75629.5) and abs(AC + ANC - (PC + PNC + fin[3])) < 0.005
    esf = eeff('Compañía ABC', 'Estado de situación financiera al 30 de junio de 2025 · en soles', [
        ('g', 'Activo corriente'), ('r', 'Efectivo', EF, 'c-act'), ('r', 'Cuentas por cobrar comerciales', CXC, 'c-act'), ('r', 'Estimación para incobrables', -EST, 'c-act'),
        ('r', 'Mercaderías', 40000, 'c-act'), ('r', 'Alquiler pagado por adelantado', 3000, 'c-act'), ('r', 'Seguro pagado por adelantado', 10000, 'c-act'), ('s', 'Total activo corriente', AC),
        ('g', 'Activo no corriente'), ('r', 'Muebles y enseres', 60000, 'c-act'), ('r', 'Depreciación acumulada Muebles y enseres', -17500, 'c-act'), ('r', 'Vehículos', 24000, 'c-act'),
        ('r', 'Depreciación acumulada Vehículos', -10000, 'c-act'), ('s', 'Total activo no corriente', ANC), ('t', 'Total activo', AC + ANC, 'ta'),
        ('g', 'Pasivo corriente'), ('r', 'Tributos por pagar', IR, 'c-pas'), ('r', 'Sueldos por pagar', 10000, 'c-pas'), ('r', 'Cuentas por pagar comerciales', 46000, 'c-pas'),
        ('r', 'Intereses por pagar', 750, 'c-pas'), ('r', 'Préstamo bancario CP (cuota del 31/05/2026)', 9000, 'c-pas'), ('r', 'Dividendos por pagar', 1000, 'c-pas'), ('s', 'Total pasivo corriente', PC),
        ('g', 'Pasivo no corriente'), ('r', 'Préstamo bancario LP (cuota del 30/11/2026)', 9000, 'c-pas'), ('s', 'Total pasivo no corriente', PNC),
        ('g', 'Patrimonio neto'), ('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn'), ('s', 'Total patrimonio neto', fin[3]),
        ('t', 'Total pasivo y patrimonio neto', PC + PNC + fin[3], 'tpp')], check='ta=tpp', dec=2)
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad neta 21&nbsp;220.50') + ' (problema anterior); ' + u('mo', 'capitalización de 17&nbsp;000') + '; ' + u('mo', 'reserva legal 10&nbsp;%') + '; '
             + u('na', 'préstamo en dos cuotas: mayo y noviembre de 2026') + '; ' + u('na', 'sueldos que se pagan el mes siguiente') + '.'),
        paso(2, 'Estado de cambios en el patrimonio neto'),
        m(r'10\%\times21\,220.50=2\,122.05\qquad \text{tope}=20\%\times87\,000=17\,400\qquad 12\,000+2\,122.05\le17\,400\ \checkmark'),
        tab,
        paso(3, 'Estado de flujos de efectivo'),
        p('Operación: lo cobrado (100&nbsp;000 + 27&nbsp;000 + 7&nbsp;000) menos lo pagado en compras, fletes, proveedores y sueldos (de enero a mayo; junio se paga el 1 de julio). '
          'No hubo compras ni ventas de activo fijo. Financiamiento: el préstamo recibido; los intereses aún no se pagan.'),
        efe,
        paso(4, 'Estado de situación financiera'),
        m(r'\text{CxP}=19\,000+40\,000-13\,000=46\,000\qquad \text{dep. acum.: muebles}=15\,000+2\,500,\ \text{vehículos}=8\,000+2\,000'),
        p('Al 30 de junio de 2025, la cuota del 31 de mayo de 2026 vence dentro de 12 meses (corriente) y la del 30 de noviembre de 2026 no (no corriente). Los dividendos por pagar de 2024 siguen pendientes.'),
        esf,
    ])
    A.append(article('sl-int-%d' % N, N, 'Compañía ABC, equipos de cómputo (2): patrimonio, flujo de efectivo y situación financiera', 2, 'PC2 2023-2 · a, c y d',
                     't-pn-ecpn t-efe-directo t-int-cuadre', 'Con los datos de la Compañía ABC (problema anterior), elabore el estado de cambios en el patrimonio neto, el estado de flujos de efectivo y el estado de situación financiera del primer semestre de 2025.', sol,
                     'Reserva legal 14&nbsp;122.05; patrimonio 159&nbsp;220.50; EFE: operación 56&nbsp;000, financiamiento 18&nbsp;000, efectivo final 84&nbsp;000; <b>total activo 243&nbsp;850</b>.', goto=('sl-int-%d' % id_cc, 'Ver el caso completo →'))); N += 1
    return A, N
