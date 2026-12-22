from lib import *


def sl1():
    vb = 18125 * 25; cred = r2(0.30 * vb); dev = 250 * 25; ppc = r2(0.03 * cred)
    cv, cn, tcv = cv_tabla(121200, 269500, mas=[('Fletes sobre compras', 7000), ('Seguros sobre compras', 3500)], menos=[('Devoluciones sobre compras (150 × 15)', 2250)],
                           inv_f=5640 * 15, caption=('Costo de ventas', 'Fulle S.A.C. · primer semestre de 2025 · en soles'))
    vn = r2(vb - dev - ppc); com = r2(0.02 * vn)
    e = ER('Fulle S.A.C.', 'del 1 de enero al 30 de junio de 2025', vb, dev=dev, ppc=ppc, cv=cv,
           oper=[('Sueldos (5 000 × 6)', -30000), ('Comisión de vendedores (2 % de las ventas netas)', -com), ('Seguro (24 000 ÷ 12 × 4)', -8000), ('Publicidad (54 000 ÷ 18 × 3)', -9000),
                 ('Agua, luz y teléfono', -1200), ('Servicio de limpieza', -1600), ('Servicio de seguridad', -2800), ('Transporte del personal administrativo', -4000),
                 ('Ingreso por alquiler del quinto piso (18 000 ÷ 36 × 6)', 3000), ('Depreciación del edificio (250 000 ÷ 25 × 6/12)', -5000), ('Depreciación de muebles de oficina (20 000 ÷ 10 × 6/12)', -1000)],
           fin=[('Ingresos por intereses', 2000)])
    assert (vb, cred, ppc, cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (453125, 135937.5, 4078.13, 314350, 442796.87, 128446.87, 59990.93, 61990.93, 18287.32, 43703.61), \
        (vb, cred, ppc, cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    rl10 = r2(0.1 * e.un); tope = r2(0.2 * 160000); esp = tope - 28000; rl = min(rl10, esp)
    assert (rl10, tope, rl) == (4370.36, 32000, 4000), (rl10, tope, rl)
    rt = tabla([('r', 'Reserva legal al 31.12.2024', 28000, 'c-pn'), ('r', '10 % de la utilidad neta: 10 % × 43 703.61', rl10), ('r', 'Tope: 20 % × 160 000', tope), ('r', 'Espacio hasta el tope: 32 000 − 28 000', esp),
                ('r', 'Reserva del periodo (la menor)', rl, 'c-pn'), ('tot', 'Reserva legal al 30.06.2025', 28000 + rl, 'c-pn', 'rl')], ('Fulle S.A.C.', 'Reserva legal · en soles'))
    saldos = grid(['Concepto', 'Monto (S/)'], [['Efectivo', '28&nbsp;800'], ['Mercadería', '121&nbsp;200'], ['Terreno', '20&nbsp;000'], ['Edificio', '250&nbsp;000'], ['Depreciación acumulada de edificio', '(30&nbsp;000)'],
                                              ['Muebles de oficina', '20&nbsp;000'], ['Depreciación acumulada de muebles', '(6&nbsp;000)'], ['Capital social', '160&nbsp;000'], ['Reserva legal', '28&nbsp;000'], ['Resultados acumulados', '216&nbsp;000']], sticky=False)
    af = grid(['Activo fijo', 'Fecha de adquisición', 'Precio de compra', 'Vida útil'], [['Terreno', '01/01/2022', 'S/&nbsp;50&nbsp;000', '—'], ['Edificio', '01/01/2022', 'S/&nbsp;250&nbsp;000', '25 años'], ['Muebles de oficina', '01/01/2022', 'S/&nbsp;20&nbsp;000', '10 años']])
    gastos = grid(['Concepto', 'Monto (S/)'], [['Sueldos', '5&nbsp;000 (por mes)'], ['Agua, luz y teléfono', '1&nbsp;200 (por semestre)'], ['Servicio de limpieza', '1&nbsp;600 (por semestre)'], ['Servicio de seguridad', '2&nbsp;800 (por semestre)'], ['Transporte de personal administrativo', '4&nbsp;000 (por semestre)']], sticky=False)
    enun = ('Fulle S.A.C. se dedica a la comercialización de tomatodos de acero inoxidable. Saldos al 31 de diciembre de 2024:' + saldos + 'No hay cuentas pendientes de cobro ni de pago.'
            '<p>Durante el primer semestre del año 2025 la empresa vendió 18&nbsp;125 tomatodos a un precio de S/&nbsp;25 cada uno: 70&nbsp;% al contado y 30&nbsp;% al crédito. De las ventas al crédito, los clientes devolvieron 250 tomatodos por encontrarse defectuosos. El descuento por pronto pago concedido (3&nbsp;%) se calcula sobre el importe de la venta al crédito y fue aprovechado por el cliente.</p>'
            '<p>Las compras brutas del primer semestre de 2025 fueron de S/&nbsp;269&nbsp;500, de los cuales S/&nbsp;69&nbsp;500 corresponden a compras al crédito. Además, se pagaron fletes y seguros relacionados con las compras por S/&nbsp;7&nbsp;000 y S/&nbsp;3&nbsp;500, respectivamente. De las compras al crédito se devolvieron 150 tomatodos a un costo de S/&nbsp;15 cada uno porque presentaban defectos de fabricación.</p>'
            '<p>El inventario físico al 30/06/2025 mostró un stock de 5&nbsp;640 tomatodos a un costo de S/&nbsp;15 cada uno. Las comisiones de los vendedores equivalen al 2&nbsp;% de las ventas netas del período. Los activos fijos de la compañía son los siguientes:</p>' + af +
            '<p>El 01/01/2025 la empresa, mediante un contrato, alquiló el quinto piso de su inmueble por tres años y recibió en efectivo S/&nbsp;18&nbsp;000 por todo el periodo pactado. El 28/02/2025 se contrató un seguro anual contra robo e incendio por el que se desembolsó S/&nbsp;24&nbsp;000. '
            'El 01/04/2025 se contrató y canceló publicidad en periódicos y revistas por S/&nbsp;54&nbsp;000, para el periodo del 01/04/2025 al 30/09/2026. Los saldos de efectivo en las cuentas bancarias generaron intereses por S/&nbsp;2&nbsp;000 durante el primer semestre, depositados por los bancos en cada cuenta. Los gastos pagados en efectivo fueron:</p>' + gastos +
            '<p>Se sabe que la utilidad antes del impuesto a la renta del primer semestre de 2025 fue S/&nbsp;61&nbsp;991. Tasa del impuesto a la renta: 29.5&nbsp;%.</p>'
            '<p>Se pide: (a) Elaborar el estado de resultados por el primer semestre de 2025 (7 puntos). (b) Calcular el saldo final de la reserva legal al 30.06.2025 (2 puntos).</p>')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect">Periodo: <b>primer semestre</b> (6 meses). <span class="u u-ve">18 125 tomatodos a S/ 25</span>; <span class="u u-ve">devolvieron 250</span>; <span class="u u-ve">descuento de 3 % sobre la venta al crédito</span>. <span class="u c-ccv">Compras brutas S/ 269 500</span>, <span class="u c-ccv">fletes 7 000 y seguros 3 500 sobre compras</span>, <span class="u c-ccv">devolución de 150 a S/ 15</span>; <span class="u u-az">inventario inicial 121 200</span> e <span class="u u-az">inventario final 5 640 × 15</span>. <span class="u u-ma">Comisión 2 % de ventas netas</span>; <span class="u u-ve">alquiler cobrado por 3 años</span>; <span class="u u-ma">seguro anual desde el 28/02</span>; <span class="u u-ma">publicidad por 18 meses</span>; <span class="u u-ve">intereses ganados 2 000</span>; <span class="u u-ma">sueldos y servicios</span>; <span class="u u-ma">depreciación</span> del edificio y los muebles.</div>',
        '      <p>El dato «utilidad antes de impuesto = 61&nbsp;991» sirve para comprobar el estado al final.</p>',
        paso(2, 'Ventas netas'),
        '      <div class="math">\\[\\text{VB}=18\\,125\\times25=453\\,125\\qquad\\text{crédito}=30\\%\\times453\\,125=135\\,937.50\\]</div>',
        '      <div class="math">\\[\\text{devoluciones}=250\\times25=6\\,250\\qquad\\text{pronto pago}=3\\%\\times135\\,937.50=4\\,078.13\\]</div>',
        '      <div class="math">\\[\\text{VN}=453\\,125-6\\,250-4\\,078.13=\\ve{442\\,796.87}\\]</div>',
        '      <p>Las devoluciones se valorizan a precio de venta (S/&nbsp;25). El descuento es «sobre el importe de la venta al crédito»: 3&nbsp;% de 135&nbsp;937.50.</p>',
        paso(3, 'Costo de ventas'),
        '      <p>La devolución de compras se valoriza al costo (150 × 15 = 2&nbsp;250). El inventario final: 5&nbsp;640 × 15 = 84&nbsp;600.</p>', tcv,
        paso(4, 'Devengados del semestre'),
        grid(['Concepto', 'Cálculo', 'Monto del semestre'], [
            ['Alquiler cobrado (36 meses)', '18&nbsp;000 ÷ 36 × 6 (ene–jun)', '3&nbsp;000 (ingreso)'],
            ['Seguro anual (desde el 28/02)', '24&nbsp;000 ÷ 12 × 4 (mar–jun)', '8&nbsp;000'],
            ['Publicidad (01/04/2025–30/09/2026 = 18 meses)', '54&nbsp;000 ÷ 18 × 3 (abr–jun)', '9&nbsp;000'],
            ['Sueldos', '5&nbsp;000 × 6', '30&nbsp;000'],
            ['Comisiones', '2&nbsp;% × 442&nbsp;796.87', '8&nbsp;855.94'],
            ['Depreciación del edificio', '250&nbsp;000 ÷ 25 × 6/12', '5&nbsp;000'],
            ['Depreciación de muebles', '20&nbsp;000 ÷ 10 × 6/12', '1&nbsp;000']], sticky=False),
        '      <p>El terreno no se deprecia. Los servicios (agua, limpieza, seguridad, transporte) ya están dados por semestre.</p>',
        paso(5, 'Estado de resultados (pregunta a)'), e.html(),
        '      <p>Comprobación: la utilidad antes de impuesto es 61&nbsp;990.93 ≈ 61&nbsp;991, la que da el enunciado. Impuesto: \\(29.5\\%\\times61\\,990.93=18\\,287.32\\). El solucionario oficial muestra algunas cifras con un céntimo más (442&nbsp;796.88, 61&nbsp;990.94) porque Excel guarda todos los decimales (4&nbsp;078.125); redondeando a dos decimales en cada paso, como pide la PC, salen estas. La utilidad neta es la misma.</p>',
        paso(6, 'Reserva legal (pregunta b)'), rt,
        '      <p>El 10&nbsp;% da 4&nbsp;370.36, pero la reserva ya tenía 28&nbsp;000 y el tope es 32&nbsp;000: solo caben 4&nbsp;000.</p>'])
    resp = '(a) Utilidad neta de ' + so(e.un) + ' (ventas netas ' + so(e.vn) + ', costo de ventas ' + so(cv) + ', utilidad operativa ' + so(e.uo) + '). (b) Reserva legal final de S/&nbsp;32&nbsp;000.'
    err = ('<b>Detalles del material oficial</b> (no cambian la respuesta): el enunciado da el terreno como 20&nbsp;000 en los saldos y 50&nbsp;000 en la tabla de activos fijos; el saldo que cuadra el balance inicial (activo 404&nbsp;000 = patrimonio 404&nbsp;000) es 20&nbsp;000, y como el terreno no se deprecia no afecta el estado de resultados. '
           'El solucionario rotula la reserva final como «al 31.12.2025»; es al 30.06.2025. Y, aunque las instrucciones piden trabajar con números enteros, el solucionario usa decimales.')
    return art('sl-er-1', '1', 'Fulle: estado de resultados de un semestre y reserva legal', 3, dict(enun=enun, sol=sol, resp=resp, err=err), cls='ej sl', src='PC2 2026-1 · Preg. 1',
               teo='t-er-ventas t-er-costo t-er-devengado t-er-reserva')


def sl2():
    vb = 200000 * 150; cred = r2(0.20 * vb); ppc = r2(0.02 * cred); cv = 200000 * 60
    dep = [r2((9000 - 1000) / 60 * 12), r2((67000 - 8000) / 60 * 5), r2((400000 - 60000) / 360 * 3)]
    assert dep == [1600, 4916.67, 2833.33]
    tdep = r2(sum(dep)); pub = r2(70000 / 12 * 5)
    e = ER('INNOVEDU S.A.C.', 'del 01.01.2026 al 31.12.2026', vb, dev=80000, ppc=ppc, cv=cv,
           oper=[('Gasto de personal administrativo (200 000 × 12)', -2400000), ('Gasto por luz, agua y teléfono (2 000 × 12)', -24000), ('Gasto por depreciación', -tdep),
                 ('Gasto de personal de ventas (80 000 × 12)', -960000), ('Gasto de publicidad (70 000 ÷ 12 × 5)', -pub), ('Gasto por incobrables', -30000)],
           fin=[('Gasto por intereses (2 000 × 7)', -14000)])
    assert (ppc, e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (120000, 29800000, 17800000, 14347483.33, 14333483.33, 4228377.58, 10105105.75), (ppc, e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    af = grid(['Activo', 'Costo de adquisición', 'Valor de rescate', 'Vida útil', 'Fecha de adquisición'], [['Muebles y enseres', '9&nbsp;000', '1&nbsp;000', '60 meses', '01/01/2025'], ['Vehículos', '67&nbsp;000', '8&nbsp;000', '60 meses', '01/08/2026'],
                                                                                                   ['Edificaciones', '400&nbsp;000', '60&nbsp;000', '30 años', '01/10/2026'], ['Terrenos', '200&nbsp;000', '—', '—', '01/10/2025']])
    enun = ('La empresa INNOVEDU S.A.C. se dedica a la comercialización de blusas de vestir para damas. Transacciones de 2026:'
            '<ul><li>10/02: vendió 200&nbsp;000 blusas a un valor de venta de S/&nbsp;150 cada una. El costo unitario de cada blusa ascendió a S/&nbsp;60. El 80&nbsp;% fue al contado y el 20&nbsp;% al crédito. El descuento por pronto pago (2&nbsp;%) se calcula sobre el importe de la venta al crédito (cuentas por cobrar comerciales) y fue aprovechado por el cliente.</li>'
            '<li>15/04: unos clientes insatisfechos por fallas de remalle devolvieron blusas por un importe total de S/&nbsp;80&nbsp;000.</li>'
            '<li>01/06: la empresa obtuvo un préstamo de S/&nbsp;800&nbsp;000 a 5 años. Los intereses mensuales ascienden a S/&nbsp;2&nbsp;000.</li>'
            '<li>01/08: contrató por adelantado un servicio de publicidad radial por S/&nbsp;70&nbsp;000, vigente desde ese día por 1 año.</li></ul>'
            'Información adicional: sueldos mensuales del personal administrativo S/&nbsp;200&nbsp;000; sueldos fijos mensuales de la fuerza de ventas S/&nbsp;80&nbsp;000; luz, agua y teléfono de las oficinas administrativas S/&nbsp;2&nbsp;000 al mes; gastos por incobrables S/&nbsp;30&nbsp;000. Activos fijos:' + af +
            'Tasa del impuesto a la renta: 29.5&nbsp;%. Se solicita elaborar el estado de resultados por el ejercicio 2026 (5.25 puntos).')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">200 000 blusas a S/ 150</span> con <span class="u c-ccv">costo unitario S/ 60</span>; <span class="u u-ve">descuento de 2 % sobre la venta al crédito</span>; <span class="u u-ve">devoluciones por S/ 80 000</span>; <span class="u u-na">préstamo</span> con <span class="u u-ma">intereses de S/ 2 000 al mes desde el 01/06</span>; <span class="u u-ma">publicidad por 1 año desde el 01/08</span>; <span class="u u-ma">sueldos administrativos y de ventas</span>, <span class="u u-ma">luz, agua y teléfono</span>, <span class="u u-ma">incobrables</span>; <span class="u u-ma">depreciación</span> de cada activo según su fecha.</div>',
        paso(2, 'Ventas netas y costo de ventas'),
        '      <div class="math">\\[\\text{VB}=200\\,000\\times150=30\\,000\\,000\\qquad\\text{pronto pago}=2\\%\\times(20\\%\\times30\\,000\\,000)=120\\,000\\]</div>',
        '      <div class="math">\\[\\text{VN}=30\\,000\\,000-80\\,000-120\\,000=29\\,800\\,000\\qquad\\text{CV}=200\\,000\\times60=12\\,000\\,000\\]</div>',
        '      <p>Aquí el costo de ventas sale directo: unidades vendidas × costo unitario.</p>',
        paso(3, 'Depreciación (cada activo desde su fecha)'),
        grid(['Activo', 'Cálculo', 'Meses en 2026', 'Gasto 2026'], [['Muebles y enseres', '(9&nbsp;000 − 1&nbsp;000) ÷ 60 = 133.33 al mes', '12', '1&nbsp;600'], ['Vehículos', '(67&nbsp;000 − 8&nbsp;000) ÷ 60 = 983.33 al mes', '5 (ago–dic)', '4&nbsp;916.67'],
                                                                           ['Edificaciones', '(400&nbsp;000 − 60&nbsp;000) ÷ 360 = 944.44 al mes', '3 (oct–dic)', '2&nbsp;833.33'], ['Terrenos', 'no se deprecian', '—', '0'], ['!tot', 'Total', '', '', '9&nbsp;350']]),
        '      <p>Publicidad: 70&nbsp;000 ÷ 12 × 5 (ago–dic) = 29&nbsp;166.67. Intereses: 2&nbsp;000 × 7 (jun–dic) = 14&nbsp;000. El préstamo de 800&nbsp;000 no va en el estado de resultados.</p>',
        paso(4, 'El estado'), e.html()])
    err = ('<b>Observación:</b> el solucionario deja el costo de ventas en 12&nbsp;000&nbsp;000 aunque hubo devoluciones de ventas por 80&nbsp;000 (533.33 blusas a S/&nbsp;150). Si esas blusas volvieran al inventario, el costo bajaría en 32&nbsp;000; '
           'como eran blusas con fallas y el enunciado no dice que se reingresaron, se acepta la cifra del solucionario. El solucionario agrupa los gastos en «de administración» (2&nbsp;433&nbsp;350), «de ventas» (989&nbsp;166.67) y «otros» (incobrables): el total operativo es el mismo.')
    return art('sl-er-2', '2', 'INNOVEDU: depreciación por fechas, publicidad e intereses', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + ' (utilidad operativa ' + so(e.uo) + ').', err=err),
               cls='ej sl', src='PC2 2026-0 · Preg. 1', teo='t-er-ventas t-er-devengado t-er-niveles')


def sl3():
    cv, cn, tcv = cv_tabla(128000, 75000, inv_f=98201, caption=('Costo de ventas', 'Full Tennis S.A. · 2024 · en soles'))
    e = ER('Full Tennis S.A.', 'del 1 de enero al 31 de diciembre de 2024', 400000, cv=cv,
           oper=[('Gasto de sueldos (8 000 × 12)', -96000), ('Gasto de luz, agua y teléfono (3 000 × 12)', -36000), ('Depreciación de equipos ((125 000 − 10 000) ÷ 10)', -11500),
                 ('Depreciación del camión (120 000 ÷ 8 × 2/12)', -2500), ('Gasto por cobranza dudosa', -15600)],
           fin=[('Gasto por intereses (600 × 3)', -1800)])
    assert (cv, e.ub, e.uo, e.uai, e.ir, e.un) == (104799, 295201, 133601, 131801, 38881.3, 92919.7), (cv, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Full Tennis S.A., comercializadora de artículos de tenis, se constituyó el 1 de diciembre de 2022. Operaciones de 2024 (resumen de lo que afecta el estado de resultados; el caso completo pide también ECPN, EFE y saldos del ESF):'
            '<ol><li>Las ventas de 2024 ascendieron a S/&nbsp;400&nbsp;000: 80&nbsp;% al crédito y el resto al contado.</li><li>Las compras de mercadería de 2024 fueron S/&nbsp;75&nbsp;000 (todas al crédito) y el inventario final, S/&nbsp;98&nbsp;201.</li>'
            '<li>Cobró todas las cuentas por cobrar de 2023, excepto las de un cliente con facturas por S/&nbsp;15&nbsp;600; la gerencia provisionó la incobrabilidad de esas facturas por el total. Al cierre cobró el 90&nbsp;% de sus ventas al crédito de 2024.</li>'
            '<li>Pagó todas sus cuentas por pagar de 2023 y el 70&nbsp;% de las compras al crédito de 2024.</li><li>El impuesto a la renta de 2023, S/&nbsp;11&nbsp;520, se pagó en marzo de 2024.</li>'
            '<li>El 1 de agosto solicitó un crédito bancario que recién se desembolsó el 1 de octubre: S/&nbsp;120&nbsp;000, en cuotas mensuales durante 4 años desde el 31 de octubre; devenga intereses de S/&nbsp;600 mensuales que se pagan semestralmente.</li>'
            '<li>El 01 de noviembre adquirió un camión por S/&nbsp;120&nbsp;000, con vida útil de 8 años; pagó el 70&nbsp;% al contado y el 30&nbsp;% al tercer mes.</li>'
            '<li>Los sueldos mensuales de 2024 fueron S/&nbsp;8&nbsp;000, pagados al tercer día del mes siguiente; en 2024 se pagaron los sueldos pendientes del periodo anterior.</li>'
            '<li>Luz, agua y teléfono: S/&nbsp;3&nbsp;000 cada mes, pagados en la última semana de cada mes.</li><li>Los equipos (S/&nbsp;125&nbsp;000) se adquirieron el 1 de julio de 2022, con vida útil de 10 años y valor de rescate de S/&nbsp;10&nbsp;000.</li>'
            '<li>En junta general de accionistas se capitalizaron utilidades por S/&nbsp;15&nbsp;500.</li><li>Impuesto a la renta 29.5&nbsp;%, reserva legal 10&nbsp;%.</li><li>Se sabe que la utilidad neta del año 2024 es S/&nbsp;92&nbsp;919.70.</li>'
            '<li>Al 31 de diciembre de 2023 la mercadería era S/&nbsp;128&nbsp;000 (dato del estado de situación financiera inicial).</li></ol>Se pide (a): presentar el estado de resultados del periodo 2024 (7.50 puntos).')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas S/ 400 000</span>; <span class="u c-ccv">compras 75 000</span> con <span class="u u-az">inventario inicial 128 000</span> y <span class="u u-az">final 98 201</span>; <span class="u u-ma">provisión de cobranza dudosa 15 600</span>; <span class="u u-ma">intereses de 600 al mes</span> desde el desembolso (1 de octubre); <span class="u u-ma">depreciación</span> del camión (desde noviembre) y de los equipos; <span class="u u-ma">sueldos 8 000</span> y <span class="u u-ma">luz 3 000</span> al mes. No van al estado de resultados: los cobros, los pagos, el impuesto de 2023, el préstamo ni la capitalización.</div>',
        paso(2, 'Costo de ventas'), tcv,
        paso(3, 'Devengados'),
        '      <ul><li>Intereses: el préstamo se pidió el 1 de agosto, pero se recibió el 1 de octubre: los intereses corren desde octubre, 600 × 3 = 1&nbsp;800 (aunque se paguen semestralmente, ya se devengaron).</li>'
        '<li>Camión: 120&nbsp;000 ÷ 8 = 15&nbsp;000 al año × 2/12 (nov–dic) = 2&nbsp;500. Equipos: (125&nbsp;000 − 10&nbsp;000) ÷ 10 = 11&nbsp;500 al año.</li>'
        '<li>Sueldos: 8&nbsp;000 × 12 = 96&nbsp;000, aunque el de diciembre se pague en enero.</li></ul>',
        paso(4, 'El estado'), e.html(),
        '      <p>Comprobación: sale la utilidad neta que da el enunciado, 92&nbsp;919.70.</p>'])
    return art('sl-er-3', '3', 'Full Tennis: estado de resultados del caso integrado', 2, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + ' (utilidad bruta ' + so(e.ub) + ', utilidad operativa ' + so(e.uo) + ').'),
               cls='ej sl', src='PC2 2025-2 · Preg. 1a', teo='t-er-costo t-er-devengado t-er-niveles')


def sl4():
    e = ER('Organa S.A.C.', 'del 01.01.2024 al 31.12.2024', 310000, cv=75500,
           oper=[('Gasto por alquileres (48 000 ÷ 24 × 5)', -10000), ('Gasto por sueldos (3 500 × 12)', -42000), ('Gasto de luz, agua y teléfono (600 × 12)', -7200),
                 ('Depreciación de muebles y enseres (60 000 ÷ 5 × 4/12)', -4000), ('Gasto por incobrables (5 % × 153 200)', -7660)],
           fin=[('Gasto por intereses (2 000 × 2)', -4000)])
    assert (e.ub, e.uo, e.uai, e.ir, e.un) == (234500, 163640, 159640, 47093.8, 112546.2), (e.ub, e.uo, e.uai, e.ir, e.un)
    cxc = 54000 + 0.8 * 310000 - 0.6 * 0.8 * 310000; assert r2(cxc) == 153200
    rl = min(r2(0.1 * e.un), 0.2 * 154000 - 20000); assert rl == 10800
    saldos = grid(['Partida contable', 'S/'], [['Efectivo', '166&nbsp;625'], ['Cuentas por cobrar comerciales', '54&nbsp;000'], ['Mercadería', '58&nbsp;000'], ['Terrenos', '40&nbsp;000'], ['Tributos por pagar', '13&nbsp;625'],
                                               ['Sueldos por pagar', '39&nbsp;000'], ['Cuentas por pagar comerciales', '50&nbsp;000'], ['Dividendos por pagar', '12&nbsp;000'], ['Capital social', '154&nbsp;000'], ['Reserva legal', '20&nbsp;000'], ['Resultados acumulados', '30&nbsp;000']], sticky=False)
    enun = ('Organa S.A.C. comercializa jugos naturales embotellados; inició operaciones el 01 de junio de 2023. Saldos al 31/12/2023:' + saldos +
            'Registros de 2024: <ol><li>15/02: vende mercadería por S/&nbsp;310&nbsp;000, 80&nbsp;% al crédito y 20&nbsp;% al contado.</li><li>21/02: compra al crédito mercadería por S/&nbsp;40&nbsp;000 y paga al contado fletes y seguros por S/&nbsp;1&nbsp;000.</li>'
            '<li>23/02: el cliente de la venta del 15/02 cancela el 60&nbsp;% de lo que adeudaba.</li><li>25/02: la empresa cancela el 80&nbsp;% de la deuda de la compra del 21/02.</li>'
            '<li>01/08: paga S/&nbsp;48&nbsp;000 por el alquiler de un inmueble por 2 años.</li><li>01/09: adquiere a crédito muebles y enseres por S/&nbsp;60&nbsp;000 (vida útil 5 años).</li>'
            '<li>01/11: recibe un préstamo de S/&nbsp;600&nbsp;000 a 5 años, que se paga los primeros de cada mes junto con intereses de S/&nbsp;2&nbsp;000 mensuales (desde el 01/12/2024). Con ese dinero compra al contado un terreno por S/&nbsp;450&nbsp;000.</li></ol>'
            'Gastos: sueldos S/&nbsp;3&nbsp;500 al mes (todos pagados, incluido el saldo inicial); luz, agua y teléfono S/&nbsp;600 al mes (el recibo de diciembre está sin pagar). Costo de ventas 2024: S/&nbsp;75&nbsp;500. '
            'Estimación de cobranza dudosa: 5&nbsp;% del saldo final de cuentas por cobrar. Impuesto a la renta 29.5&nbsp;% (se pagará el 28/03/2025); calcule la reserva legal. Se pide (2a): el estado de resultados de 2024 (5.36 puntos).')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas 310 000</span>; <span class="u c-ccv">costo de ventas 75 500</span> (dato: no se recalcula); <span class="u u-ma">alquiler</span> de 2 años desde el 01/08; <span class="u u-ma">depreciación de muebles</span> desde el 01/09; <span class="u u-ma">intereses</span> desde que se recibió el préstamo (01/11); <span class="u u-ma">sueldos</span> y <span class="u u-ma">luz</span> de 12 meses; <span class="u u-ma">incobrables 5 %</span> del saldo final de cuentas por cobrar.</div>',
        paso(2, 'Cuentas por cobrar finales (para los incobrables)'),
        '      <div class="math">\\[54\\,000+80\\%\\times310\\,000-60\\%\\times248\\,000=54\\,000+248\\,000-148\\,800=153\\,200\\]</div>',
        '      <div class="math">\\[\\text{incobrables}=5\\%\\times153\\,200=7\\,660\\]</div>',
        paso(3, 'Devengados'),
        '      <p>Alquiler: 48&nbsp;000 ÷ 24 = 2&nbsp;000 × 5 (ago–dic) = 10&nbsp;000. Muebles: 60&nbsp;000 ÷ 5 = 12&nbsp;000 al año × 4/12 = 4&nbsp;000. Intereses: noviembre y diciembre, 2 × 2&nbsp;000 = 4&nbsp;000 (uno se pagó el 01/12 y el otro queda por pagar).</p>',
        paso(4, 'El estado'), e.html(),
        paso(5, 'Reserva legal (la pide el caso)'),
        '      <div class="math">\\[10\\%\\times112\\,546.20=11\\,254.62\\qquad\\text{tope}=20\\%\\times154\\,000=30\\,800\\qquad30\\,800-20\\,000=10\\,800\\]</div>',
        '      <p>Solo caben 10&nbsp;800: la reserva legal queda en el tope, 30&nbsp;800.</p>'])
    return art('sl-er-4', '4', 'Organa: estado de resultados del caso integrado', 2, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '; reserva legal del periodo ' + so(rl) + ' (llega al tope de 30&nbsp;800).'),
               cls='ej sl', src='PC2 2025-1 · Preg. 2a', teo='t-er-devengado t-er-niveles t-er-reserva')


def solucionarios(extra=()):
    arts = [sl1(), sl2(), sl3(), sl4(), sl5(), sl6(), sl7()] + list(extra)
    n = len(arts)
    jump = ('  <div class="jump" aria-label="Ir al problema"><button class="jump-g" data-go="grp-resultados-g261">Ciclo 2026-1</button><button class="jump-g" data-go="grp-resultados-g260">Ciclo 2026-0</button>'
            '<button class="jump-g" data-go="grp-resultados-g252">Ciclo 2025-2</button><button class="jump-g" data-go="grp-resultados-g251">Ciclo 2025-1</button><button class="jump-g" data-go="grp-resultados-g24">Ciclos 2024</button><button class="jump-g" data-go="grp-resultados-g23">Ciclo 2023-2</button>' +
            ''.join('<button%s data-go="sl-er-%d">%d</button>' % (' class="bad"' if i == 7 else '', i, i) for i in range(1, n + 1)) + '</div>')
    intro = ('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de estado de resultados y reserva legal de las prácticas calificadas 2 de ciclos anteriores, resueltas paso a paso. '
             'La etiqueta dice de qué evaluación y pregunta salió. Desde 2025-1 la PC2 trae un caso integrado; aquí está su parte de estado de resultados (el resto del caso está en «Los cuatro estados de una empresa»).</p>' + DIFLEG + '</div>')
    body = ['  <h2 class="ex-group" id="grp-resultados-g261">Ciclo 2026-1</h2>', arts[0], '  <h2 class="ex-group" id="grp-resultados-g260">Ciclo 2026-0</h2>', arts[1],
            '  <h2 class="ex-group" id="grp-resultados-g252">Ciclo 2025-2</h2>', arts[2], '  <h2 class="ex-group" id="grp-resultados-g251">Ciclo 2025-1</h2>', arts[3], '  <h2 class="ex-group" id="grp-resultados-g24">Ciclos 2024-2 y 2024-1</h2>', arts[4], arts[5], '  <h2 class="ex-group" id="grp-resultados-g23">Ciclo 2023-2</h2>', arts[6]] + arts[7:]
    return ('<div class="panel" id="pn-resultados-solucionarios" role="tabpanel" hidden>\n  ' + LEG % NOTE + '\n' + intro + '\n' + jump + '\n\n' + '\n\n'.join(body) + '\n</div>\n')


def sl5():
    cv, cn, tcv = cv_tabla(80000, 55000, mas=[('Transporte y seguros sobre compras', 2300)], inv_f=12000, caption=('Costo de ventas', 'La Cuchareable S.A. · 2023 · en soles'))
    d1 = (140000 - 20000) / 10; d2 = r2((105000 - 15000) / 10 * 5 / 12)
    e = ER('La Cuchareable S.A.', 'del 1 de enero al 31 de diciembre de 2023', 350000, cv=cv,
           oper=[('Gasto de sueldos', -100000), ('Gasto de alquiler (60 000 ÷ 48 × 3)', -3750), ('Luz, agua y teléfono (2 000 × 12)', -24000),
                 ('Depreciación del equipo 1 ((140 000 − 20 000) ÷ 10)', -d1), ('Depreciación del equipo 2 ((105 000 − 15 000) ÷ 10 × 5/12)', -d2)],
           fin=[('Gasto por intereses', -4000)])
    assert (cv, e.ub, e.uo, e.uai, e.ir, e.un) == (125300, 224700, 81200, 77200, 22774, 54426), (cv, e.ub, e.uo, e.uai, e.ir, e.un)
    rl = min(r2(0.1 * e.un), 0.2 * 160000 - 29000); assert rl == 3000
    enun = ('La Cuchareable S.A. comercializa cremas (huancaína, mayonesa, mostaza…) que compra a un proveedor local; inició operaciones en 2020. Al 31/12/2022 tenía, entre otros saldos: mercadería S/&nbsp;80&nbsp;000, equipos S/&nbsp;140&nbsp;000, '
            'depreciación acumulada (1&nbsp;000), préstamos bancarios CP S/&nbsp;30&nbsp;000, capital social S/&nbsp;150&nbsp;000 y reserva legal S/&nbsp;29&nbsp;000. Movimientos de 2023:'
            '<ol><li>05/01: vendió mercadería por S/&nbsp;350&nbsp;000 (15&nbsp;% en efectivo y 85&nbsp;% al crédito).</li><li>12/01: compró mercadería al crédito por S/&nbsp;55&nbsp;000 y pagó S/&nbsp;2&nbsp;300 al contado de transporte y seguros de esa compra.</li>'
            '<li>20/01: el cliente del 05/01 pagó el 70&nbsp;% del saldo pendiente.</li><li>31/03: se pagó el impuesto a la renta del periodo anterior.</li>'
            '<li>10/07: pagó S/&nbsp;60&nbsp;000 por el alquiler de un almacén por 4 años; el alquiler inicia el 1 de octubre de 2023.</li>'
            '<li>01/08: compró un equipo por S/&nbsp;105&nbsp;000 (20&nbsp;% al contado y 80&nbsp;% a crédito), con valor de rescate de S/&nbsp;15&nbsp;000.</li>'
            '<li>25/09: pagó la totalidad del préstamo bancario y de los intereses totales generados, que ascendieron a S/&nbsp;4&nbsp;000.</li></ol>'
            'Además: sueldos anuales S/&nbsp;100&nbsp;000 (queda pendiente el de diciembre, S/&nbsp;17&nbsp;500); servicios mensuales: luz S/&nbsp;700, agua S/&nbsp;800 y teléfono S/&nbsp;500 (no se pagaron noviembre ni diciembre); '
            'los equipos tienen vida útil de 10 años (equipo 1 del 01/12/2022: costo 140&nbsp;000, rescate 20&nbsp;000; equipo 2 del 01/08/2023: costo 105&nbsp;000, rescate 15&nbsp;000); inventario físico final S/&nbsp;12&nbsp;000; '
            'impuesto a la renta 29.5&nbsp;% y reserva legal 10&nbsp;%; la junta capitalizó utilidades por S/&nbsp;10&nbsp;000 y aprobó dividendos por S/&nbsp;50&nbsp;000. Se pide, entre otros, el estado de resultados (5 puntos).')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas 350 000</span>; <span class="u c-ccv">compras 55 000</span> + <span class="u c-ccv">transporte y seguros 2 300</span>; <span class="u u-az">inventario inicial 80 000 y final 12 000</span>; <span class="u u-ma">alquiler</span> que empieza el 1 de octubre (no el 10 de julio, cuando se pagó); <span class="u u-ma">depreciación</span> de dos equipos; <span class="u u-ma">intereses 4 000</span>; <span class="u u-ma">sueldos</span> y <span class="u u-ma">servicios</span> de 12 meses.</div>',
        paso(2, 'Costo de ventas'), tcv,
        paso(3, 'Devengados'),
        '      <p>Alquiler: 60&nbsp;000 ÷ 48 = 1&nbsp;250 × 3 (oct–dic) = 3&nbsp;750: el contrato empieza en octubre aunque se pagó en julio. Servicios: (700 + 800 + 500) × 12 = 24&nbsp;000 (los recibos impagos también son gasto). '
        'Equipo 1: 12&nbsp;000 al año; equipo 2: 9&nbsp;000 al año × 5/12 (ago–dic) = 3&nbsp;750; total 15&nbsp;750.</p>',
        paso(4, 'El estado'), e.html(),
        paso(5, 'Reserva legal'),
        '      <div class="math">\\[10\\%\\times54\\,426=5\\,442.60\\qquad\\text{tope}=20\\%\\times(150\\,000+10\\,000)=32\\,000\\qquad32\\,000-29\\,000=3\\,000\\]</div>',
        '      <p>El tope se calcula con el capital ya aumentado por la capitalización: solo caben 3&nbsp;000.</p>'])
    return art('sl-er-5', '5', 'La Cuchareable: alquiler que empieza después del pago', 2, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '; reserva legal del periodo S/&nbsp;3&nbsp;000.'),
               cls='ej sl', src='PC2 2024-2 · Preg. 2', teo='t-er-costo t-er-devengado t-er-reserva')


def sl6():
    cv, cn, tcv = cv_tabla(10000, 35000, inv_f=31000, extra_menos=[('Pérdida de mercadería', 2000), ('Donación recibida (suma)', -3000)],
                           caption=('Costo de ventas', 'ABC S.A. · primer trimestre de 20x6 · en soles'))
    assert cv == 15000, cv
    e = ER('ABC S.A.', 'primer trimestre de 20x6', 50000, cv=cv,
           oper=[('Gasto de sueldos (3 000 × 3)', -9000), ('Gasto de alquiler (12 000 ÷ 12 × 3)', -3000), ('Depreciación de muebles (15 000 × 10 % × 3/12)', -375),
                 ('Depreciación del vehículo (12 000 × 10 % × 2/12)', -200), ('Gasto por incobrables (2 200 − 1 200)', -1000), ('Pérdida de mercadería', -2000),
                 ('Donación de mercadería recibida', 3000), ('Donación en efectivo recibida', 5400)],
           fin=[('Ganancia por venta de acciones (1 200 × (13 − 10))', 3600), ('Gasto por intereses (180 × 3)', -540)])
    assert (e.ub, e.uai, e.ir, e.un) == (35000, 30885, 9111.08, 21773.92), (e.ub, e.uai, e.ir, e.un)
    enun = ('ABC S.A. comercializa bebidas gaseosas desde el 01/01/20x4. Al 31/12/20x5 su estado de situación financiera muestra, entre otros: inversiones en valores CP S/&nbsp;20&nbsp;000 (2&nbsp;000 acciones a S/&nbsp;10), cuentas por cobrar S/&nbsp;12&nbsp;000, '
            'estimación para incobrables (1&nbsp;200), mercaderías S/&nbsp;10&nbsp;000, alquiler pagado por adelantado CP S/&nbsp;8&nbsp;000, muebles y enseres S/&nbsp;15&nbsp;000, capital social S/&nbsp;31&nbsp;000 y reserva legal S/&nbsp;6&nbsp;000. Primer trimestre de 20x6:'
            '<ol><li>01/02: compra un vehículo de reparto por S/&nbsp;12&nbsp;000 (S/&nbsp;5&nbsp;000 al contado, el resto a crédito); se deprecia al 10&nbsp;% anual.</li>'
            '<li>Ventas: al contado S/&nbsp;30&nbsp;000 y al crédito S/&nbsp;20&nbsp;000. Compras: al contado S/&nbsp;10&nbsp;000 y al crédito S/&nbsp;25&nbsp;000.</li>'
            '<li>Se recibió efectivo por: cobro del saldo inicial de cuentas por cobrar S/&nbsp;10&nbsp;000; cobro adelantado de mercadería que se entregará el 15 de abril S/&nbsp;12&nbsp;000; una donación en efectivo S/&nbsp;5&nbsp;400.</li>'
            '<li>Se recibieron donaciones de mercaderías por S/&nbsp;3&nbsp;000 y se identificó una pérdida de mercadería por S/&nbsp;2&nbsp;000. El inventario físico al 31 de marzo: S/&nbsp;31&nbsp;000.</li>'
            '<li>Sueldos de S/&nbsp;3&nbsp;000 mensuales; el de marzo se paga en abril.</li><li>Los muebles se deprecian al 10&nbsp;% anual (adquiridos el 01/01/20x4).</li>'
            '<li>El alquiler pagado por adelantado corresponde a S/&nbsp;12&nbsp;000 por un año desde el 01/09/20x5.</li>'
            '<li>El 01/08/20x5 se recibió un préstamo de S/&nbsp;18&nbsp;000 con intereses de S/&nbsp;180 mensuales que se pagan junto a las cuotas.</li>'
            '<li>El 01/03/20x6 se vendieron al contado 1&nbsp;200 acciones a S/&nbsp;13 cada una.</li><li>La estimación para incobrables debe quedar en 10&nbsp;% del saldo final de cuentas por cobrar.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;%; reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital.</li><li>Se otorgaron dividendos por S/&nbsp;2&nbsp;000, pagados en febrero.</li></ol>Se pide (a): el estado de resultados del primer trimestre de 20x6.')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas 30 000 + 20 000</span>; <span class="u c-ccv">compras 10 000 + 25 000</span>; <span class="u u-ve">donación de mercadería recibida</span> y <span class="u u-ma">pérdida de mercadería</span>; el <span class="u u-na">cobro adelantado de 12 000</span> todavía no es venta (la mercadería se entrega en abril): es un pasivo. <span class="u u-ve">Donación en efectivo</span>, <span class="u u-ve">ganancia en acciones</span>, <span class="u u-ma">intereses</span>, <span class="u u-ma">sueldos</span>, <span class="u u-ma">alquiler</span>, <span class="u u-ma">depreciaciones</span> e <span class="u u-ma">incobrables</span>. Periodo: <b>3 meses</b>.</div>',
        paso(2, 'Costo de ventas con donación y pérdida'),
        '      <p>La mercadería disponible incluye lo comprado; la pérdida y la donación cambian lo que hay en el almacén sin que sea venta. Con la fórmula de la teoría: CV = disponible − inventario final − pérdida + donación recibida.</p>', tcv,
        '      <p>La pérdida (2&nbsp;000) va además como gasto y la donación recibida (3&nbsp;000) como ingreso, cada una en su renglón.</p>',
        paso(3, 'Devengados del trimestre'),
        '      <p>Sueldos 3 meses; alquiler 1&nbsp;000 × 3; muebles 1&nbsp;500 al año × 3/12 = 375; vehículo 1&nbsp;200 al año × 2/12 (feb–mar) = 200; intereses 180 × 3 = 540. '
        'Incobrables: la estimación debe quedar en 10&nbsp;% × 22&nbsp;000 = 2&nbsp;200 y ya había 1&nbsp;200: el gasto es la diferencia, 1&nbsp;000. Acciones: se vendieron a 13 las que costaron 10: ganancia 1&nbsp;200 × 3 = 3&nbsp;600.</p>',
        paso(4, 'El estado'), e.html(),
        '      <p>Reserva legal: 10&nbsp;% × 21&nbsp;773.92 = 2&nbsp;177.39, pero el tope es 20&nbsp;% × 31&nbsp;000 = 6&nbsp;200 y ya había 6&nbsp;000: solo 200.</p>'])
    return art('sl-er-6', '6', 'ABC: un trimestre con donaciones, pérdidas y un cobro adelantado', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + ' (utilidad antes de impuesto ' + so(e.uai) + '); reserva legal del trimestre S/&nbsp;200.'),
               cls='ej sl', src='PC2 2024-1 · Preg. a', teo='t-er-costo t-er-devengado t-er-niveles')


def sl7():
    cv, cn, tcv = cv_tabla(20000, 50000, mas=[('Fletes sobre compras', 5000)], inv_f=40000, caption=('Costo de ventas', 'Compañía ABC · primer semestre de 2025 · en soles'))
    cxc = 40000 + 50000 - 30000 - 7000; est = r2(0.10 * cxc); inc = r2(est - 4000)
    assert (cv, cxc, est, inc) == (35000, 53000, 5300, 1300)
    e = ER('Compañía ABC', 'del 01 de enero al 30 de junio de 2025', 150000, ppc=3000, cv=cv,
           oper=[('Gasto de sueldos (10 000 × 6)', -60000), ('Gasto de seguros (24 000 ÷ 12 × 6)', -12000), ('Gasto de alquileres (12 000 ÷ 12 × 6)', -6000),
                 ('Depreciación de muebles ((60 000 − 10 000) × 10 % × 6/12)', -2500), ('Depreciación del vehículo 1 ((12 000 − 2 000) × 20 % × 6/12)', -1000),
                 ('Depreciación del vehículo 2', -1000), ('Gasto por incobrables (5 300 − 4 000)', -inc)],
           fin=[('Gasto por intereses (150 × 5)', -750)])
    assert (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (147000, 112000, 28200, 27450, 8097.75, 19352.25), (e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    rl = r2(0.1 * e.un); assert rl == 1935.23 and rl < 0.2 * 87000 - 12000
    enun = ('La Compañía ABC comercializa equipos de cómputo y, como ingreso adicional poco frecuente, brinda mantenimiento. Su estado de situación financiera al 31/12/2024 muestra, entre otros: cuentas por cobrar comerciales S/&nbsp;40&nbsp;000, '
            'estimación para incobrables (4&nbsp;000), mercaderías S/&nbsp;20&nbsp;000, alquiler pagado por adelantado S/&nbsp;9&nbsp;000 (pagado el 01/10/2024: S/&nbsp;12&nbsp;000 por un año), seguro pagado por adelantado S/&nbsp;22&nbsp;000 (prima pagada el 01/12/2024: S/&nbsp;24&nbsp;000 por un año), '
            'capital social S/&nbsp;70&nbsp;000 y reserva legal S/&nbsp;12&nbsp;000. Activos fijos: muebles y enseres (costo 60&nbsp;000, residual 10&nbsp;000, 10&nbsp;% anual, del 01/01/2022) y dos vehículos (costo 12&nbsp;000, residual 2&nbsp;000, 20&nbsp;% anual, del 01/01/2023). Primer semestre de 2025:'
            '<ol><li>Ventas del semestre S/&nbsp;150&nbsp;000 (100&nbsp;000 al contado y 50&nbsp;000 al crédito). De las ventas al crédito se cobraron S/&nbsp;30&nbsp;000, otorgando un descuento por pronto pago del 10&nbsp;%, recibiendo solo S/&nbsp;27&nbsp;000. Además, se cobró S/&nbsp;7&nbsp;000 del saldo de cuentas por cobrar al 31/12/2024.</li>'
            '<li>Compras de mercadería S/&nbsp;50&nbsp;000 (10&nbsp;000 al contado y 40&nbsp;000 al crédito, aún no pagadas). Del saldo de cuentas por pagar al 31/12/2024 se canceló S/&nbsp;13&nbsp;000.</li>'
            '<li>Pago de fletes sobre compras: S/&nbsp;5&nbsp;000.</li><li>01/02/2025: préstamo de S/&nbsp;18&nbsp;000 con interés mensual de S/&nbsp;150; se cancelará con los intereses en dos cuotas (31/05/2026 y 30/11/2026).</li>'
            '<li>Sueldos mensuales S/&nbsp;10&nbsp;000, que se pagan el primer día del mes siguiente.</li><li>El saldo final de la estimación de cobranza dudosa debe ser 10&nbsp;% del saldo final de cuentas por cobrar comerciales.</li>'
            '<li>Inventario físico final al 30/06/2025: S/&nbsp;40&nbsp;000.</li><li>Impuesto a la renta 29.5&nbsp;% (por pagar en marzo de 2026) y la reserva legal correspondiente.</li><li>El 30/06/2025 se capitalizan utilidades por S/&nbsp;17&nbsp;000.</li></ol>'
            'Se pide (b): el estado de resultados del 01 de enero al 30 de junio de 2025 (8 puntos).')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas 150 000</span>; <span class="u u-ve">descuento de 10 % a quien pagó 30 000</span> (3 000); <span class="u c-ccv">compras 50 000</span> y <span class="u c-ccv">fletes sobre compras 5 000</span>; <span class="u u-az">inventario inicial 20 000 y final 40 000</span>; <span class="u u-ma">alquiler</span> y <span class="u u-ma">seguro</span> que vienen pagados de 2024; <span class="u u-ma">intereses desde el 01/02</span>; <span class="u u-ma">sueldos</span>; <span class="u u-ma">depreciaciones</span>; <span class="u u-ma">incobrables</span> con la estimación al 10 %.</div>',
        paso(2, 'Ventas netas y costo de ventas'),
        '      <div class="math">\\[\\text{VN}=150\\,000-3\\,000=147\\,000\\]</div><p>El descuento concedido resta de las ventas (criterio actual del curso).</p>', tcv,
        paso(3, 'Incobrables: se ajusta la estimación'),
        '      <div class="math">\\[\\text{CxC finales}=40\\,000+50\\,000-30\\,000-7\\,000=53\\,000\\qquad10\\%\\times53\\,000=5\\,300\\]</div>',
        '      <p>La estimación ya tenía 4&nbsp;000: el gasto del semestre es lo que falta para llegar a 5&nbsp;300, es decir, 1&nbsp;300.</p>',
        paso(4, 'Devengados del semestre'),
        '      <p>Alquiler y seguro: 1&nbsp;000 y 2&nbsp;000 al mes × 6. Muebles: (60&nbsp;000 − 10&nbsp;000) × 10&nbsp;% = 5&nbsp;000 al año × 6/12 = 2&nbsp;500. Cada vehículo: (12&nbsp;000 − 2&nbsp;000) × 20&nbsp;% × 6/12 = 1&nbsp;000. Intereses: 150 × 5 (feb–jun) = 750, aunque se paguen en 2026.</p>',
        paso(5, 'El estado'), e.html(),
        '      <p>Reserva legal: 10&nbsp;% × 19&nbsp;352.25 = 1&nbsp;935.23 (cabe: el tope es 20&nbsp;% × 87&nbsp;000 = 17&nbsp;400 y había 12&nbsp;000).</p>'])
    err = ('<b>En el solucionario:</b> la estimación se calcula con 5&nbsp;% (2&nbsp;650) aunque el enunciado dice 10&nbsp;%, y la baja de 4&nbsp;000 a 2&nbsp;650 aparece como un «gasto» positivo de 1&nbsp;350. Con el 10&nbsp;% la estimación es 5&nbsp;300 y el gasto, 1&nbsp;300. '
           'Además pone el descuento por pronto pago concedido (3&nbsp;000) en partidas financieras; con el criterio actual resta de las ventas. Por eso el solucionario llega a una utilidad antes de impuesto de 30&nbsp;100 y una neta de 21&nbsp;220.50; lo correcto es 27&nbsp;450 y 19&nbsp;352.25.')
    return art('sl-er-7', '7', 'Compañía ABC: un semestre con estimación de incobrables', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + ' (utilidad antes de impuesto ' + so(e.uai) + ').', err=err),
               cls='ej sl', src='PC2 2023-2 · Preg. b', chip='bad', teo='t-er-ventas t-er-devengado t-er-niveles')
