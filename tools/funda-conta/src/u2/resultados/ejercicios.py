from lib import *


def er1():
    e = ER('El Coloquio S.A.C.', 'periodo 2024', 865000, dev=10000, ppc=250, cv=350000,
           oper=[('Gasto de sueldos', -36000), ('Gastos de luz, agua y teléfono', -14400), ('Gasto de alquiler', -150000),
                 ('Gasto por depreciación de vehículos', -6000), ('Gasto por depreciación de muebles y enseres', -1600),
                 ('Gasto por depreciación de inmuebles', -20000), ('Gasto por incobrables', -10150), ('Gasto por donación de efectivo', -5400),
                 ('Utilidad en venta de activo fijo', 20000)],
           fin=[('Ingreso por intereses', 3500), ('Ingreso por diferencia en cambio', 13500), ('Gasto por intereses de préstamo', -5000)])
    assert (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (854750, 504750, 281200, 293200, 86494, 206706), (e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    saldos = grid(['Cuenta', 'S/'], [['Gastos de sueldos', '36&nbsp;000'], ['Costo de ventas', '350&nbsp;000'], ['Gastos de luz, agua, teléfono', '14&nbsp;400'],
                                     ['Ingreso por intereses', '3&nbsp;500'], ['Gastos de depreciación de vehículos', '6&nbsp;000'], ['Gasto por incobrables', '10&nbsp;150'],
                                     ['Utilidad en venta de activo fijo', '20&nbsp;000'], ['Gastos de alquiler', '150&nbsp;000'], ['Devoluciones y rebajas sobre ventas', '10&nbsp;000'],
                                     ['Gasto por intereses de préstamo', '5&nbsp;000'], ['Gasto por depreciación de muebles y enseres', '1&nbsp;600'], ['Ingreso por diferencia en cambio', '13&nbsp;500'],
                                     ['Gasto por depreciación de inmuebles', '20&nbsp;000'], ['Gasto por donación de efectivo', '5&nbsp;400'], ['Ventas brutas', '865&nbsp;000'],
                                     ['Descuento por pronto pago otorgado', '250']], sticky=False)
    enun = 'Elabore el estado de resultados de la empresa El Coloquio S.A.C. para el periodo 2024 considerando la siguiente información, expresada en soles (tasa del impuesto a la renta: 29.5&nbsp;%):' + saldos
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        '      <div class="lect">Todas las cuentas ya son de resultados. Hay que separarlas: <span class="u u-ve">ventas brutas</span> y lo que les resta (<span class="u u-ve">devoluciones</span> y <span class="u u-ve">descuento por pronto pago otorgado</span>); el <span class="u c-ccv">costo de ventas</span>; los <span class="u u-ma">gastos operativos</span> (sueldos, luz, alquiler, depreciaciones, incobrables, donación) y la <span class="u u-ve">utilidad en venta de activo fijo</span>; y las partidas financieras: <span class="u u-ve">ingreso por intereses</span>, <span class="u u-ve">ingreso por diferencia en cambio</span> y <span class="u u-ma">gasto por intereses</span>.</div>',
        '      <p>No hay nada que calcular por devengado: el enunciado ya da los montos del año. El trabajo es <b>clasificar</b> bien.</p>',
        paso(2, 'Ventas netas'),
        '      <div class="math">\\[\\text{VN}=865\\,000-10\\,000-250=\\ve{854\\,750}\\]</div>',
        '      <p>El descuento por pronto pago otorgado (concedido) resta de las ventas brutas: es el criterio del curso.</p>',
        paso(3, 'Utilidad bruta'),
        '      <div class="math">\\[\\text{UB}=854\\,750-350\\,000=504\\,750\\]</div>',
        paso(4, 'Partidas operativas'),
        '      <p>Gastos: 36&nbsp;000 + 14&nbsp;400 + 150&nbsp;000 + 6&nbsp;000 + 1&nbsp;600 + 20&nbsp;000 + 10&nbsp;150 + 5&nbsp;400 = 243&nbsp;550. La utilidad en venta de activo fijo (20&nbsp;000) va en la parte operativa (criterio del curso) y suma.</p>',
        '      <div class="math">\\[\\text{UO}=504\\,750-243\\,550+20\\,000=281\\,200\\]</div>',
        paso(5, 'Partidas financieras e impuesto'),
        '      <div class="math">\\[3\\,500+13\\,500-5\\,000=12\\,000\\qquad\\text{UAI}=281\\,200+12\\,000=293\\,200\\]</div>',
        '      <div class="math">\\[\\text{IR}=29.5\\%\\times293\\,200=86\\,494\\qquad\\text{UN}=293\\,200-86\\,494=\\am{206\\,706}\\]</div>',
        paso(6, 'El estado'), e.html()])
    resp = 'Utilidad neta de ' + so(e.un) + ' (ventas netas ' + so(e.vn) + ', utilidad bruta ' + so(e.ub) + ', utilidad operativa ' + so(e.uo) + ').'
    return art('er1', '1', 'El Coloquio: clasificar las cuentas', 1, dict(enun=enun, sol=sol, resp=resp), chip='warnc',
               teo='t-er-niveles t-er-ventas', goto=('ex-er1-1', 'Ver ejemplos similares →')) , e


def er2():
    cv, cn, t = cv_tabla(150000, 850000, mas=[('Fletes sobre compras', 25000), ('Seguros sobre compras', 15000)],
                         menos=[('Devoluciones sobre compras', 65000)], inv_f=250000, caption=('Costo de ventas', 'en soles'))
    assert cv == 725000 and cn == 825000
    enun = ('Se pide hallar el costo de ventas de la siguiente empresa si: inventario inicial de mercadería S/&nbsp;150&nbsp;000; compras de mercadería del periodo S/&nbsp;850&nbsp;000; '
            'fletes sobre compras S/&nbsp;25&nbsp;000; seguros sobre compras S/&nbsp;15&nbsp;000; devoluciones sobre compras S/&nbsp;65&nbsp;000; inventario físico final S/&nbsp;250&nbsp;000.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-az">Inventario inicial</span> S/ 150 000; <span class="u c-ccv">compras</span> S/ 850 000; <span class="u c-ccv">fletes sobre compras</span> S/ 25 000; <span class="u c-ccv">seguros sobre compras</span> S/ 15 000; <span class="u c-ccv">devoluciones sobre compras</span> S/ 65 000; <span class="u u-az">inventario físico final</span> S/ 250 000.</div>',
        '      <p>Los fletes y seguros son <b>sobre compras</b>: se suman al costo de la mercadería. Las devoluciones de compras restan, porque esa mercadería salió de vuelta al proveedor.</p>',
        paso(2, 'Compras netas'),
        '      <div class="math">\\[\\text{CN}=850\\,000+25\\,000+15\\,000-65\\,000=825\\,000\\]</div>',
        paso(3, 'Costo de ventas'),
        '      <div class="math">\\[\\text{CV}=150\\,000+825\\,000-250\\,000=\\am{725\\,000}\\]</div>', t])
    return art('er2', '2', 'Hallar el costo de ventas', 1, dict(enun=enun, sol=sol, resp='Costo de ventas de ' + so(cv) + '.'), chip='warnc',
               teo='t-er-costo', goto=('ex-er2-1', 'Ver ejemplos similares →'))


def er3():
    # ER1 parte 2: Gwendolyne
    cv, cn, tcv = cv_tabla(150000, 650000, menos=[('Devoluciones sobre compras', 15000), ('Descuento por pronto pago obtenido', 1000)], inv_f=35000,
                           caption=('Costo de ventas', 'Gwendolyne S.A.C. · 2023 · en soles'))
    assert cv == 749000
    e = ER('Gwendolyne S.A.C.', 'del 01.01.2023 al 31.12.2023', 1650000, dev=5000, cv=cv,
           oper=[('Gasto por sueldos y comisiones (120 000 + 24 000)', -144000), ('Gasto por luz, agua y teléfono', -150000), ('Gasto por seguros', -225000),
                 ('Gasto por depreciación de inmuebles', -87500), ('Gasto por depreciación de vehículos', -11000), ('Gasto de mantenimiento', -2000)],
           fin=[('Ingresos por intereses', 8000), ('Gasto por intereses', -12000)])
    assert (e.vn, e.ub, e.uo, e.uai, e.un) == (1645000, 896000, 276500, 272500, 192112.5), (e.vn, e.ub, e.uo, e.uai, e.un)
    enun = ('La empresa Gwendolyne S.A.C. se dedica a la compra y venta de polos publicitarios. Inició sus operaciones el 1 de enero del 2023. Durante el año se realizaron las siguientes operaciones: '
            '<ul><li>Las ventas brutas del año ascendieron a S/&nbsp;1&nbsp;650&nbsp;000.</li><li>Las devoluciones sobre ventas ascendieron a S/&nbsp;5&nbsp;000.</li><li>El inventario inicial de mercadería es S/&nbsp;150&nbsp;000.</li>'
            '<li>Las compras del periodo fueron S/&nbsp;650&nbsp;000.</li><li>Las devoluciones sobre compras, S/&nbsp;15&nbsp;000.</li><li>Al final del periodo se contaba con mercadería valorizada en S/&nbsp;35&nbsp;000.</li>'
            '<li>Los gastos del año por concepto de luz, agua y teléfono ascendieron a S/&nbsp;150&nbsp;000.</li><li>El 1 de enero la empresa adquirió una camioneta por S/&nbsp;155&nbsp;000. Este vehículo tiene una vida útil de 10 años y un valor de rescate de S/&nbsp;45&nbsp;000.</li>'
            '<li>La empresa cuenta con un inmueble que adquirió al inicio de sus operaciones por S/&nbsp;1&nbsp;250&nbsp;000. Dicho inmueble tiene una tasa de depreciación del 7&nbsp;% anual.</li>'
            '<li>Se pagó a los empleados un total de S/&nbsp;120&nbsp;000 por concepto de sueldos. Adicionalmente se pagaron comisiones a los vendedores por un total de S/&nbsp;24&nbsp;000.</li>'
            '<li>El 1 de julio la empresa adquirió un seguro que cubría el inmueble en caso de incendios hasta por un monto de S/&nbsp;2&nbsp;000&nbsp;000. La prima ascendió a S/&nbsp;450&nbsp;000 y el contrato tiene un año de duración.</li>'
            '<li>Durante todo el año los ahorros en cuentas bancarias de la empresa generaron un interés de S/&nbsp;8&nbsp;000.</li>'
            '<li>La empresa tenía una deuda con un banco desde el 01 de enero, para pagar en dos años, por un total de S/&nbsp;300&nbsp;000. El préstamo genera un interés de S/&nbsp;1&nbsp;000 mensuales. El interés de diciembre aún no ha sido pagado.</li>'
            '<li>La empresa paga anticipadamente una cuenta por pagar a un proveedor. La deuda era por S/&nbsp;11&nbsp;000, pero la empresa solamente pagó S/&nbsp;10&nbsp;000 y con ese monto termina de pagar toda la deuda.</li>'
            '<li>Al 31 de diciembre se incurrieron en gastos de mantenimiento del inmueble por S/&nbsp;2&nbsp;000.</li><li>La tasa del impuesto a la renta es del 29.5&nbsp;%.</li></ul>Elabore el estado de resultados.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas brutas S/ 1 650 000</span>, <span class="u u-ve">devoluciones sobre ventas S/ 5 000</span>; <span class="u u-az">inventario inicial S/ 150 000</span>, <span class="u c-ccv">compras S/ 650 000</span>, <span class="u c-ccv">devoluciones sobre compras S/ 15 000</span>, <span class="u u-az">inventario final S/ 35 000</span>; <span class="u u-ma">luz, agua y teléfono S/ 150 000</span>; camioneta de S/ 155 000, rescate S/ 45 000, 10 años (<span class="u u-ma">depreciación</span>); inmueble S/ 1 250 000 al 7 % (<span class="u u-ma">depreciación</span>); <span class="u u-ma">sueldos S/ 120 000</span> y <span class="u u-ma">comisiones S/ 24 000</span>; <span class="u u-ma">seguro</span> de S/ 450 000 por un año desde el 1 de julio; <span class="u u-ve">intereses ganados S/ 8 000</span>; préstamo con <span class="u u-ma">interés de S/ 1 000 mensuales</span>; deuda de S/ 11 000 cancelada con S/ 10 000 (<span class="u c-ccv">descuento por pronto pago obtenido</span>); <span class="u u-ma">mantenimiento S/ 2 000</span>.</div>',
        '      <p>El monto asegurado (S/&nbsp;2&nbsp;000&nbsp;000) <b>no</b> es un dato contable: lo que se paga es la prima. El préstamo de S/&nbsp;300&nbsp;000 tampoco va en el estado de resultados; solo sus intereses.</p>',
        paso(2, 'Costo de ventas (con el descuento obtenido)'),
        '      <p>Pagar S/&nbsp;10&nbsp;000 por una deuda de S/&nbsp;11&nbsp;000 es un descuento por pronto pago <b>obtenido</b> de S/&nbsp;1&nbsp;000. Con el criterio del curso resta en las compras netas.</p>', tcv,
        paso(3, 'Gastos devengados'),
        '      <ul><li>Seguro: \\(450\\,000\\div12=37\\,500\\) por mes × 6 meses (julio a diciembre) = 225&nbsp;000. Los otros 225&nbsp;000 son seguro pagado por adelantado (activo).</li>'
        '<li>Depreciación del inmueble: \\(1\\,250\\,000\\times7\\%=87\\,500\\). De la camioneta: \\((155\\,000-45\\,000)\\div10=11\\,000\\) (todo el año, desde el 1 de enero).</li>'
        '<li>Intereses: \\(1\\,000\\times12=12\\,000\\): el de diciembre no se pagó, pero ya se devengó.</li></ul>',
        paso(4, 'El estado'), e.html(),
        '      <p>Utilidad operativa: \\(896\\,000-619\\,500=276\\,500\\). Financieras: \\(8\\,000-12\\,000=-4\\,000\\). IR: \\(29.5\\%\\times272\\,500=80\\,387.50\\).</p>'])
    err = ('<b>En el solucionario:</b> el descuento por pronto pago obtenido (S/&nbsp;1&nbsp;000) aparece como «ingreso» en partidas financieras y el costo de ventas queda en S/&nbsp;750&nbsp;000. '
           'Con el criterio actual del curso es CCV y resta en el costo de ventas: S/&nbsp;749&nbsp;000. Cambian la utilidad bruta (896&nbsp;000, no 895&nbsp;000), la operativa (276&nbsp;500, no 275&nbsp;500) y las financieras (−4&nbsp;000, no −3&nbsp;000); '
           'la utilidad antes de impuesto (272&nbsp;500) y la neta (192&nbsp;112.50) no cambian.')
    return art('er3', '3', 'Gwendolyne: estado de resultados con devengados', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + ' (costo de ventas ' + so(cv) + ', utilidad operativa ' + so(e.uo) + ').', err=err),
               chip='bad', teo='t-er-costo t-er-devengado t-er-niveles', goto=('ex-er3-1', 'Ver ejemplos similares →'))


def er4():
    # EF1 Cieneguilla Express (Semana 5)
    cv, cn, tcv = cv_tabla(60000, 75000, mas=[('Fletes y seguros sobre compras', 4600)], menos=[('Rebajas sobre compras', 3000), ('Descuento por pronto pago obtenido', 500)],
                           inv_f=8900, caption=('Costo de ventas', 'Cieneguilla Express · 2022 · en soles'))
    assert cv == 127200, cv
    e = ER('Cieneguilla Express', 'del 01.06.2022 al 31.12.2022', 0, dev=17500, ppc=1200, cv=cv,
           ventas=[('Ventas al contado', 120000), ('Ventas al crédito', 80000)],
           oper=[('Gasto por sueldos', -35000), ('Gasto por luz, agua y teléfono', -7840), ('Gasto por alquileres', -5000), ('Gasto por fletes sobre ventas', -3200),
                 ('Gasto por depreciación de muebles y enseres', -2916.67), ('Gasto por depreciación de vehículos', -1250), ('Gasto por incobrables', -1050)],
           fin=[('Ganancia por venta de inversiones de corto plazo', 18000), ('Ingresos por intereses', 350), ('Gasto por intereses', -1200)])
    assert (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (181300, 54100, -2156.67, 14993.33, 4423.03, 10570.30), (e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    rl = r2(0.10 * e.un)
    # ESF (cifras del solucionario, verificadas)
    ef = r2(250000 + 117500 + 42800 - 40000 + 3000 - 4600 - 3200 - 28500 - 48000 + 120000 - 10000 - 1200 - 12000 + 24000 - 30000 - 6720 - 50000 + 350)
    assert ef == 323430, ef
    AC = [('Efectivo y equivalentes de efectivo', ef), ('Inversiones en valores de corto plazo', 6000), ('Cuentas por cobrar comerciales', 21000),
          ('Estimación de cobranza dudosa', -1050), ('Mercaderías', 8900), ('Alquiler pagado por adelantado (corto plazo)', 12000)]
    ANC = [('Alquiler pagado por adelantado (largo plazo)', 31000), ('Muebles y enseres', 25000), ('Depreciación acumulada de muebles y enseres', -2916.67),
           ('Vehículos', 50000), ('Depreciación acumulada de vehículos', -1250)]
    PC = [('Tributos por pagar (impuesto a la renta)', 4423.03), ('Remuneraciones por pagar', 5000), ('Cuentas por pagar comerciales', 6000),
          ('Cuentas por pagar diversas (luz, agua y teléfono)', 1120), ('Préstamo bancario (corto plazo)', 60000)]
    PNC = [('Préstamo bancario (largo plazo)', 50000)]
    PN = [('Capital social', 335000), ('Reserva legal', rl), ('Resultados acumulados', r2(e.un - rl))]
    s = lambda L: r2(sum(v for _, v in L))
    ta = r2(s(AC) + s(ANC)); tp = r2(s(PC) + s(PNC)); tpp = r2(tp + s(PN))
    assert abs(ta - tpp) < 0.006 and abs(ta - 472113.33) < 0.006, (ta, tpp)
    R = [('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in AC] + [('sub', 'Total activo corriente', s(AC)), ('grp', 'Activo no corriente')] + \
        [('i', a, v, 'c-act') for a, v in ANC] + [('sub', 'Total activo no corriente', s(ANC)), ('tot', 'Total activo', ta, '', 'ta'), ('grp', 'Pasivo corriente')] + \
        [('i', a, v, 'c-pas') for a, v in PC] + [('sub', 'Total pasivo corriente', s(PC)), ('grp', 'Pasivo no corriente')] + [('i', a, v, 'c-pas') for a, v in PNC] + \
        [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio')] + [('i', a, v, 'c-pn') for a, v in PN] + [('sub', 'Total patrimonio', s(PN)), ('tot', 'Total pasivo y patrimonio', tpp, '', 'tpp')]
    esf = tabla(R, ('Cieneguilla Express', 'Estado de situación financiera al 31 de diciembre de 2022 · en soles'), check='ta=tpp')
    enun = ('La empresa Cieneguilla Express se dedica a la compra y venta de alimentos para mascotas. El gerente general le solicita que elabore el estado de situación financiera y el estado de resultados del 2022. La empresa inició operaciones el 01 de junio del 2022.'
            '<ul><li>La empresa se constituyó el 01 de junio con los siguientes aportes: efectivo S/&nbsp;250&nbsp;000; mercadería S/&nbsp;60&nbsp;000; muebles y enseres S/&nbsp;25&nbsp;000.</li>'
            '<li>Realizó ventas al contado por S/&nbsp;120&nbsp;000. De las ventas al contado otorgó rebajas por S/&nbsp;2&nbsp;500.</li><li>Realizó ventas al crédito por S/&nbsp;80&nbsp;000, sin rebajas.</li>'
            '<li>Clientes que compraron al crédito realizaron devoluciones por S/&nbsp;15&nbsp;000 (se disminuye la deuda del cliente).</li>'
            '<li>Al final del año queda pendiente por cobrar a los clientes S/&nbsp;21&nbsp;000. Además, los clientes que realizaron pagos anticipados obtuvieron descuentos por S/&nbsp;1&nbsp;200.</li>'
            '<li>Las compras de mercadería al contado ascendieron a S/&nbsp;40&nbsp;000. Además, se aplicaron rebajas sobre compras por S/&nbsp;3&nbsp;000.</li>'
            '<li>Pagó al contado fletes y seguros sobre compras por S/&nbsp;4&nbsp;600, y fletes y seguros sobre ventas por S/&nbsp;3&nbsp;200.</li>'
            '<li>Las compras de mercadería al crédito ascendieron a S/&nbsp;35&nbsp;000. Al 31 de diciembre queda pendiente de pago S/&nbsp;6&nbsp;000. Al pagar, se accedió a descuentos por pronto pago de S/&nbsp;500.</li>'
            '<li>El 01 de agosto paga S/&nbsp;48&nbsp;000 por el alquiler de una tienda por 4 años.</li>'
            '<li>El 01 de noviembre recibió un préstamo bancario de S/&nbsp;120&nbsp;000, a pagar mensualmente durante dos años a partir del 30 de noviembre, con un interés mensual de S/&nbsp;600 (cada fin de mes).</li>'
            '<li>Adquirió acciones de corto plazo por S/&nbsp;12&nbsp;000. Al 31 de diciembre vendió la mitad obteniendo una ganancia del 300&nbsp;%.</li>'
            '<li>Los sueldos mensuales ascendieron a S/&nbsp;5&nbsp;000; el de diciembre está pendiente de pago. Luz, agua y telefonía: S/&nbsp;1&nbsp;120 mensuales; el recibo de diciembre está pendiente.</li>'
            '<li>El gasto por incobrables es 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li><li>Los muebles y enseres tienen un valor de rescate de S/&nbsp;5&nbsp;000 y se deprecian en 4 años.</li>'
            '<li>El 16 de septiembre adquirió un vehículo al contado por S/&nbsp;50&nbsp;000, que se deprecia a razón de 10&nbsp;% anual.</li>'
            '<li>Al 31 de diciembre, los depósitos a plazo fijo generaron intereses a favor por S/&nbsp;350.</li><li>El inventario final físico de mercadería es S/&nbsp;8&nbsp;900.</li>'
            '<li>La tasa del impuesto a la renta es 29.5&nbsp;% y la reserva legal, 10&nbsp;%.</li></ul>')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        '      <div class="lect">Aportes: <span class="u u-az">efectivo, mercadería y muebles</span> contra <span class="u u-mo">capital</span>. <span class="u u-ve">Ventas</span> al contado y al crédito; <span class="u u-ve">rebajas y devoluciones sobre ventas</span>; <span class="u u-ve">descuentos a clientes que pagaron antes</span> (pronto pago concedido). <span class="u c-ccv">Compras</span>, <span class="u c-ccv">rebajas sobre compras</span>, <span class="u c-ccv">fletes sobre compras</span>, <span class="u c-ccv">descuento por pronto pago obtenido</span>; <span class="u u-ma">fletes sobre ventas</span>. <span class="u u-ma">Alquiler</span> pagado por 4 años, <span class="u u-na">préstamo</span> con <span class="u u-ma">intereses</span>, <span class="u u-ve">ganancia en acciones</span>, <span class="u u-ma">sueldos</span>, <span class="u u-ma">luz, agua y teléfono</span>, <span class="u u-ma">incobrables</span>, <span class="u u-ma">depreciaciones</span>, <span class="u u-ve">intereses ganados</span>.</div>',
        '      <p>El periodo es de <b>7 meses</b> (junio a diciembre): todos los gastos mensuales se multiplican por 7.</p>',
        paso(2, 'Ventas netas'),
        '      <div class="math">\\[\\text{VN}=(120\\,000+80\\,000)-(2\\,500+15\\,000)-1\\,200=\\ve{181\\,300}\\]</div>',
        '      <p>Las rebajas y las devoluciones suman 17&nbsp;500. El descuento a los clientes que pagaron antes (1&nbsp;200) es pronto pago concedido: resta de las ventas.</p>',
        paso(3, 'Costo de ventas'),
        '      <p>El inventario inicial es la mercadería aportada (S/&nbsp;60&nbsp;000). Las compras brutas son 40&nbsp;000 al contado + 35&nbsp;000 al crédito. Los fletes sobre <b>ventas</b> (3&nbsp;200) no van aquí: son gasto de ventas.</p>', tcv,
        paso(4, 'Devengados del periodo'),
        grid(['Concepto', 'Cálculo', 'Gasto o ingreso'], [
            ['Alquiler (48 meses)', '48&nbsp;000 ÷ 48 × 5 meses (ago–dic)', '5&nbsp;000'],
            ['Intereses del préstamo', '600 × 2 meses (nov–dic)', '1&nbsp;200'],
            ['Sueldos', '5&nbsp;000 × 7 meses', '35&nbsp;000'],
            ['Luz, agua y teléfono', '1&nbsp;120 × 7 meses', '7&nbsp;840'],
            ['Incobrables', '5&nbsp;% × 21&nbsp;000', '1&nbsp;050'],
            ['Depreciación de muebles', '(25&nbsp;000 − 5&nbsp;000) ÷ 4 × 7/12', '2&nbsp;916.67'],
            ['Depreciación del vehículo', '50&nbsp;000 × 10&nbsp;% × 3/12 (oct–dic)', '1&nbsp;250'],
            ['Ganancia en acciones', 'costo de la mitad 6&nbsp;000 × 300&nbsp;%', '18&nbsp;000']], sticky=False),
        '      <p>El vehículo se compró el 16 de septiembre (segunda quincena): el solucionario empieza a depreciarlo en octubre. La ganancia de 300&nbsp;% es sobre el costo de lo vendido: se vendieron acciones que costaron 6&nbsp;000 y se recibió 6&nbsp;000 + 18&nbsp;000 = 24&nbsp;000.</p>',
        paso(5, 'Estado de resultados'), e.html(),
        '      <p>La utilidad operativa sale negativa (−2&nbsp;156.67): la empresa pierde en su giro y gana por la venta de acciones. Impuesto: \\(29.5\\%\\times14\\,993.33=4\\,423.03\\).</p>',
        paso(6, 'Reserva legal'),
        '      <div class="math">\\[10\\%\\times10\\,570.30=\\mo{1\\,057.03}\\qquad\\text{tope}=20\\%\\times335\\,000=67\\,000\\]</div>',
        '      <p>Cabe completa. Resultados acumulados = 10&nbsp;570.30 − 1&nbsp;057.03 = 9&nbsp;513.27.</p>',
        paso(7, 'Estado de situación financiera'),
        '      <p>Efectivo: 250&nbsp;000 + 117&nbsp;500 (ventas al contado netas de rebajas) + 42&nbsp;800 (cobrado a clientes) − 40&nbsp;000 + 3&nbsp;000 (rebaja devuelta) − 4&nbsp;600 − 3&nbsp;200 − 28&nbsp;500 (29&nbsp;000 de deuda pagada con 500 de descuento) − 48&nbsp;000 + 120&nbsp;000 − 10&nbsp;000 (dos cuotas) − 1&nbsp;200 − 12&nbsp;000 + 24&nbsp;000 − 30&nbsp;000 (6 sueldos pagados) − 6&nbsp;720 (6 recibos) − 50&nbsp;000 + 350 = 323&nbsp;430. '
        'El alquiler pagado por adelantado que queda (43 meses × 1&nbsp;000) se separa en 12&nbsp;000 de corto plazo y 31&nbsp;000 de largo plazo; el préstamo pendiente (22 cuotas de 5&nbsp;000), en 60&nbsp;000 y 50&nbsp;000.</p>', esf])
    err = ('<b>En el solucionario:</b> el descuento por pronto pago concedido (S/&nbsp;1&nbsp;200) y el obtenido (S/&nbsp;500) están en partidas financieras, como gasto e ingreso. '
           'Con el criterio actual del curso, el concedido resta de las ventas (ventas netas 181&nbsp;300, no 182&nbsp;500) y el obtenido resta del costo de ventas (127&nbsp;200, no 127&nbsp;700). '
           'La utilidad bruta queda en 54&nbsp;100 (no 54&nbsp;800) y la operativa en −2&nbsp;156.67 (no −1&nbsp;456.67). La utilidad neta (10&nbsp;570.30) y el estado de situación financiera no cambian. '
           'Además, el enunciado escribe «S/ 250,0000» por S/&nbsp;250&nbsp;000.')
    return art('er4', '4', 'Cieneguilla Express: estado de resultados y situación financiera', 3,
               dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '; reserva legal de ' + so(rl) + '; total activo = total pasivo y patrimonio = ' + so(ta) + '.', err=err),
               chip='bad', teo='t-er-ventas t-er-costo t-er-devengado t-er-reserva', goto=('ex-er4-1', 'Ver ejemplos similares →'))


def ejercicios():
    a1, _ = er1()
    arts = [a1, er2(), er3(), er4(), er5()]
    errt = '''  <div class="box">
    <h3>Errores encontrados</h3>
    <div class="tbl"><table>
      <thead><tr><th>Ejercicio</th><th>El solucionario dice</th><th>Lo correcto (criterio del curso)</th></tr></thead>
      <tbody>
        <tr><td>3</td><td>Descuento por pronto pago obtenido de 1&nbsp;000 como ingreso financiero; costo de ventas 750&nbsp;000</td><td>Resta en el costo de ventas: 749&nbsp;000; utilidad operativa 276&nbsp;500 (la neta no cambia)</td></tr>
        <tr><td>4</td><td>Pronto pago concedido (1&nbsp;200) y obtenido (500) en partidas financieras</td><td>Ventas netas 181&nbsp;300 y costo de ventas 127&nbsp;200; utilidad operativa −2&nbsp;156.67 (la neta no cambia)</td></tr>
        <tr><td>4</td><td>Enunciado: «Efectivo S/ 250,0000»</td><td>S/&nbsp;250&nbsp;000</td></tr>
      </tbody>
    </table></div>
  </div>'''
    jump = '  <div class="jump" aria-label="Ir al ejercicio"><button class="warnc" data-go="er1">1</button><button class="warnc" data-go="er2">2</button><button class="bad" data-go="er3">3</button><button class="bad" data-go="er4">4</button><button data-go="er5">5</button></div>'
    intro = ('  <div class="box"><p>Ejercicios de estado de resultados de la práctica dirigida 3 (2025-2) del material «para practicar» de las semanas 4 y 5 y el ejemplo de la presentación del descuento por pronto pago. '
             'Los solucionarios antiguos ponen el descuento por pronto pago en partidas financieras: aquí se resuelven con el criterio actual del curso y se señala la diferencia.</p></div>')
    return ('<div class="panel" id="pn-resultados-ejercicios" role="tabpanel" hidden>\n  ' + LEG % NOTE + '\n  ' + DIFLEG + '\n' + intro + '\n' + errt + '\n' + jump + '\n\n' + '\n\n'.join(arts) + '\n</div>\n')


def er5():
    cv, cn, tcv = cv_tabla(10000, 20000, mas=[('Fletes sobre compras', 2000), ('Seguros sobre compras', 1000)],
                           menos=[('Devoluciones y rebajas sobre compras', 8000), ('Descuento por pronto pago obtenido', 3000)], inv_f=0,
                           caption=('Costo de ventas', 'Comercializadora ABC S.A.C. · en soles'))
    e = ER('Comercializadora ABC S.A.C.', 'del 01.01.XX al 31.12.XX', 100000, dev=9000, ppc=7000, cv=cv,
           oper=[('Partidas operativas (total)', -10000)], fin=[('Partidas financieras (total)', -5000)])
    assert (cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (22000, 84000, 62000, 52000, 47000, 13865, 33135), (cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('(Presentación «Descuento por pronto pago», 2025-2.) Comercializadora ABC S.A.C. tiene: ventas brutas S/&nbsp;100&nbsp;000; devoluciones y rebajas sobre ventas S/&nbsp;9&nbsp;000; descuento por pronto pago concedido S/&nbsp;7&nbsp;000; '
            'inventario inicial S/&nbsp;10&nbsp;000; compras brutas S/&nbsp;20&nbsp;000; fletes sobre compras S/&nbsp;2&nbsp;000; seguros sobre compras S/&nbsp;1&nbsp;000; devoluciones y rebajas sobre compras S/&nbsp;8&nbsp;000; descuento por pronto pago obtenido S/&nbsp;3&nbsp;000; '
            'no queda inventario final. Partidas operativas netas: −S/&nbsp;10&nbsp;000; partidas financieras netas: −S/&nbsp;5&nbsp;000. Tasa del impuesto: 29.5&nbsp;%. Presente el estado de resultados con el tratamiento del descuento por pronto pago.')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect">Del lado de las ventas: <span class="u u-ve">ventas brutas</span>, <span class="u u-ve">devoluciones y rebajas</span> y <span class="u u-ve">descuento concedido</span>. Del lado de las compras: <span class="u c-ccv">compras, fletes, seguros, devoluciones</span> y <span class="u c-ccv">descuento obtenido</span>.</div>',
        '      <p>Es el ejemplo con que el curso presentó el cambio de criterio («Modificación» en la hoja): ninguno de los dos descuentos va a partidas financieras.</p>',
        paso(2, 'Ventas netas'), '      <div class="math">\\[100\\,000-9\\,000-7\\,000=84\\,000\\]</div>',
        paso(3, 'Costo de ventas'), tcv, paso(4, 'El estado'), e.html()])
    return art('er5', '5', 'El ejemplo del curso: los dos descuentos por pronto pago', 1, dict(enun=enun, sol=sol, resp='Ventas netas 84&nbsp;000, costo de ventas 22&nbsp;000 y utilidad neta ' + so(e.un) + '.'),
               chip='ok', teo='t-er-ventas t-er-costo', goto=('ex-er5-1', 'Ver ejemplos similares →'))
