from lib import *


def teo_btns(t):
    return dict(teo=t, goto=(t, 'Ver la teoría ↑'))


def ex_estado():
    e = ER('Comercial Lima S.A.C.', 'año 2025', 200000, cv=120000, oper=[('Gasto de sueldos', -30000), ('Gasto de alquiler', -12000)],
           fin=[('Gasto por intereses', -2000)])
    assert (e.ub, e.uo, e.uai, e.ir, e.un) == (80000, 38000, 36000, 10620, 25380)
    enun = ('Comercial Lima S.A.C. tuvo en 2025: ventas por S/&nbsp;200&nbsp;000 (S/&nbsp;50&nbsp;000 todavía por cobrar); costo de ventas S/&nbsp;120&nbsp;000; sueldos S/&nbsp;30&nbsp;000; alquiler del local S/&nbsp;12&nbsp;000; '
            'recibió un préstamo de S/&nbsp;40&nbsp;000 y pagó intereses por S/&nbsp;2&nbsp;000; compró un terreno por S/&nbsp;60&nbsp;000; cobró S/&nbsp;15&nbsp;000 de ventas del año anterior. Tasa de impuesto: 29.5&nbsp;%. ¿Qué datos van en el estado de resultados y cuál es la utilidad neta?')
    sol = '\n'.join([paso(1, 'Separar lo que es ingreso o gasto'),
        '      <div class="lect"><span class="u u-ve">ventas S/ 200 000</span> (todas, aunque falte cobrar 50 000), <span class="u c-ccv">costo de ventas</span>, <span class="u u-ma">sueldos</span>, <span class="u u-ma">alquiler</span>, <span class="u u-ma">intereses</span>. No van: el <span class="u u-na">préstamo</span> (es deuda), el <span class="u u-az">terreno</span> (es activo) ni el <span class="u u-az">cobro del año anterior</span> (cambia cuentas por cobrar por efectivo).</div>',
        paso(2, 'Ordenar y calcular'), e.html()])
    return art('ex-t-er-estado', 'T1', '¿Qué va en el estado de resultados?', 1, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '.'), cls='ej ex ex-teo', **teo_btns('t-er-estado'))


def ex_ventas():
    vb = 150000; cred = 90000; dev = 5000; base = 85000; ppc = r2(0.02 * base)
    vn = r2(vb - dev - ppc); assert vn == 143300
    t = tabla([('r', 'Ventas brutas', vb, 'c-ing'), ('i', '(−) Devoluciones y rebajas sobre ventas', -dev, 'c-ing'), ('i', '(−) Descuento por pronto pago concedido', -ppc, 'c-ing'), ('tot', 'Ventas netas', vn)])
    enun = ('Una empresa vendió 1&nbsp;500 mochilas a S/&nbsp;100 cada una: 40&nbsp;% al contado y 60&nbsp;% al crédito. De las ventas al crédito, los clientes devolvieron 50 mochilas fallidas. '
            'Todos los clientes al crédito pagaron dentro del plazo y recibieron un descuento por pronto pago de 2&nbsp;% sobre lo que debían. Halle las ventas netas y registre el cobro.')
    sol = '\n'.join([paso(1, 'Ventas brutas y devoluciones'),
        '      <div class="math">\\[\\text{VB}=1\\,500\\times100=150\\,000\\qquad\\text{crédito}=60\\%\\times150\\,000=90\\,000\\qquad\\text{devoluciones}=50\\times100=5\\,000\\]</div>',
        paso(2, 'Descuento por pronto pago'),
        '      <p>Los clientes deben 90&nbsp;000 − 5&nbsp;000 = 85&nbsp;000 (aquí el enunciado dice «sobre lo que debían»).</p>',
        '      <div class="math">\\[2\\%\\times85\\,000=1\\,700\\]</div>',
        paso(3, 'Ventas netas'), t,
        paso(4, 'Asiento del cobro'),
        asiento([('1', [('Efectivo y equivalentes de efectivo', 'act', 83300, 0), ('Descuento por pronto pago concedido', 'gas', 1700, 0), ('Cuentas por cobrar comerciales', 'act', 0, 85000)],
                  'Por el cobro a los clientes al crédito con 2 % de descuento por pronto pago.')])])
    return art('ex-t-er-ventas', 'T2', 'Mochilas: devoluciones y pronto pago', 1, dict(enun=enun, sol=sol, resp='Ventas netas de ' + so(vn) + '; se cobran S/&nbsp;83&nbsp;300.'), cls='ej ex ex-teo', **teo_btns('t-er-ventas'))


def ex_costo():
    cv, cn, t = cv_tabla(40000, 180000, mas=[('Fletes sobre compras', 6000), ('Seguros sobre compras', 2000)],
                         menos=[('Devoluciones sobre compras', 9000), ('Descuento por pronto pago obtenido', 3000)], inv_f=50000, caption=('Costo de ventas', 'en soles'))
    assert cv == 166000 and cn == 176000
    enun = ('Datos del año: inventario inicial S/&nbsp;40&nbsp;000; compras S/&nbsp;180&nbsp;000; fletes sobre compras S/&nbsp;6&nbsp;000; seguros sobre compras S/&nbsp;2&nbsp;000; devoluciones sobre compras S/&nbsp;9&nbsp;000; '
            'descuento por pronto pago obtenido S/&nbsp;3&nbsp;000; fletes sobre ventas S/&nbsp;4&nbsp;000; inventario final S/&nbsp;50&nbsp;000. Halle el costo de ventas.')
    sol = '\n'.join([paso(1, 'Qué entra en el costo'),
        '      <p>Todo lo que es <b>sobre compras</b> entra; los fletes <b>sobre ventas</b> (4&nbsp;000) no: son gasto de ventas, van en partidas operativas.</p>', t,
        '      <div class="math">\\[\\text{CV}=40\\,000+176\\,000-50\\,000=\\am{166\\,000}\\]</div>'])
    return art('ex-t-er-costo', 'T3', 'Costo de ventas con todas sus piezas', 1, dict(enun=enun, sol=sol, resp='Costo de ventas de ' + so(cv) + '.'), cls='ej ex ex-teo', **teo_btns('t-er-costo'))


def ex_devengado():
    rows = [['Seguro anual pagado el 01/04/2025', '36&nbsp;000 ÷ 12 = 3&nbsp;000', '9 (abr–dic)', '27&nbsp;000', '9&nbsp;000 (activo)'],
            ['Publicidad por 24 meses pagada el 01/10/2025', '48&nbsp;000 ÷ 24 = 2&nbsp;000', '3 (oct–dic)', '6&nbsp;000', '42&nbsp;000 (activo)'],
            ['Alquiler cobrado el 01/07/2025 por 2 años', '30&nbsp;000 ÷ 24 = 1&nbsp;250', '6 (jul–dic)', '7&nbsp;500 (ingreso)', '22&nbsp;500 (pasivo)'],
            ['Camión del 01/05/2025: 90&nbsp;000, rescate 18&nbsp;000, 6 años', '72&nbsp;000 ÷ 72 = 1&nbsp;000', '8 (may–dic)', '8&nbsp;000', '—'],
            ['Préstamo del 01/09/2025: interés 800 al mes (pagado hasta noviembre)', '800', '4 (sep–dic)', '3&nbsp;200', '800 por pagar (pasivo)']]
    assert 36000 / 12 * 9 == 27000 and 48000 / 24 * 3 == 6000 and 30000 / 24 * 6 == 7500 and (90000 - 18000) / 72 * 8 == 8000
    enun = ('Para el año 2025 (del 01/01 al 31/12), calcule lo que va al estado de resultados por: un seguro anual pagado el 01/04/2025 por S/&nbsp;36&nbsp;000; publicidad por 24 meses pagada el 01/10/2025 por S/&nbsp;48&nbsp;000; '
            'el alquiler de un piso cobrado el 01/07/2025 por 2 años, S/&nbsp;30&nbsp;000; un camión comprado el 01/05/2025 por S/&nbsp;90&nbsp;000, con valor de rescate S/&nbsp;18&nbsp;000 y vida útil de 6 años; '
            'y los intereses de un préstamo recibido el 01/09/2025, de S/&nbsp;800 mensuales, pagados solo hasta noviembre.')
    sol = '\n'.join([paso(1, 'Cuota mensual × meses del periodo'),
        grid(['Concepto', 'Cuota mensual', 'Meses en 2025', 'Al estado de resultados', 'Queda'], rows),
        '      <p>Lo pagado por adelantado que queda es un activo (se gastará en 2026 o después); lo cobrado por adelantado es un pasivo (la empresa debe el uso del piso). El interés de diciembre es gasto de 2025 aunque se pague en 2026.</p>'])
    return art('ex-t-er-devengado', 'T4', 'Cinco devengados de un año', 2, dict(enun=enun, sol=sol, resp='Gastos: seguro 27&nbsp;000, publicidad 6&nbsp;000, depreciación 8&nbsp;000, intereses 3&nbsp;200; ingreso por alquiler 7&nbsp;500.'),
               cls='ej ex ex-teo', **teo_btns('t-er-devengado'))


def ex_niveles():
    vn = 500000 - 12000 - 3000; com = r2(0.02 * vn)
    e = ER('Andina Hogar S.A.C.', 'año 2025', 500000, dev=12000, ppc=3000, cv=280000,
           oper=[('Sueldos de administración', -60000), ('Comisiones de vendedores (2 % de las ventas netas)', -com), ('Gasto de alquiler', -24000), ('Depreciación', -15000),
                 ('Ingreso por alquiler', 6000), ('Ganancia por venta de activo fijo', 10000)],
           fin=[('Ingreso por intereses', 1500), ('Gasto por intereses', -8000)])
    assert (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (485000, 205000, 112300, 105800, 31211, 74589), (e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Andina Hogar S.A.C. (2025): ventas brutas S/&nbsp;500&nbsp;000; devoluciones S/&nbsp;12&nbsp;000; descuento por pronto pago concedido S/&nbsp;3&nbsp;000; costo de ventas S/&nbsp;280&nbsp;000; sueldos de administración S/&nbsp;60&nbsp;000; '
            'comisiones de 2&nbsp;% sobre las ventas netas; alquiler pagado S/&nbsp;24&nbsp;000; alquiler cobrado por un depósito S/&nbsp;6&nbsp;000; vendió una máquina con valor en libros de S/&nbsp;30&nbsp;000 en S/&nbsp;40&nbsp;000; depreciación S/&nbsp;15&nbsp;000; '
            'intereses ganados S/&nbsp;1&nbsp;500; intereses pagados S/&nbsp;8&nbsp;000. Tasa: 29.5&nbsp;%.')
    sol = '\n'.join([paso(1, 'Ventas netas y comisiones'),
        '      <div class="math">\\[\\text{VN}=500\\,000-12\\,000-3\\,000=485\\,000\\qquad\\text{comisiones}=2\\%\\times485\\,000=9\\,700\\]</div>',
        paso(2, 'Ganancia por venta de activo fijo'),
        '      <div class="math">\\[40\\,000-30\\,000=10\\,000\\]</div><p>Va en la parte operativa (criterio del curso), igual que el alquiler cobrado.</p>',
        paso(3, 'El estado'), e.html()])
    return art('ex-t-er-niveles', 'T5', 'Andina Hogar: las cuatro utilidades', 2, dict(enun=enun, sol=sol, resp='Utilidad bruta 205&nbsp;000; operativa 112&nbsp;300; antes de impuesto 105&nbsp;800; neta ' + so(e.un) + '.'),
               cls='ej ex ex-teo', **teo_btns('t-er-niveles'))


def ex_reserva():
    cap = 200000; tope = 40000
    cases = [('a', 10000, 80000), ('b', 36000, 80000), ('c', 40000, 80000), ('d', 15000, -20000)]
    rows = []
    for k, ri, un in cases:
        diez = max(0, r2(0.1 * un)); esp = tope - ri; res = min(diez, esp) if un > 0 else 0
        rows.append(['(%s)' % k, f(ri), f(un), f(diez), f(esp), f(res), f(ri + res)])
    assert rows[0][5] == '8&nbsp;000' and rows[1][5] == '4&nbsp;000' and rows[2][5] == '0' and rows[3][5] == '0'
    enun = 'Una empresa tiene capital social de S/&nbsp;200&nbsp;000. Halle la reserva legal del periodo y la final en cuatro casos: (a) reserva inicial 10&nbsp;000 y utilidad neta 80&nbsp;000; (b) reserva 36&nbsp;000 y utilidad 80&nbsp;000; (c) reserva 40&nbsp;000 y utilidad 80&nbsp;000; (d) reserva 15&nbsp;000 y pérdida de 20&nbsp;000.'
    sol = '\n'.join([paso(1, 'Tope'), '      <div class="math">\\[20\\%\\times200\\,000=40\\,000\\]</div>',
        paso(2, 'Menor entre el 10 % y el espacio que queda'),
        grid(['Caso', 'Reserva inicial', 'Utilidad neta', '10 %', 'Espacio hasta el tope', 'Reserva del periodo', 'Reserva final'], rows),
        '      <p>(b) El 10&nbsp;% da 8&nbsp;000, pero solo caben 4&nbsp;000. (c) Ya está en el tope. (d) Con pérdida no se constituye reserva.</p>'])
    return art('ex-t-er-reserva', 'T6', 'Reserva legal en cuatro casos', 1, dict(enun=enun, sol=sol, resp='(a) 8&nbsp;000 → 18&nbsp;000; (b) 4&nbsp;000 → 40&nbsp;000; (c) 0 → 40&nbsp;000; (d) 0 → 15&nbsp;000.'),
               cls='ej ex ex-teo', **teo_btns('t-er-reserva'))


def ex_er1_1():
    e = ER('Los Andes S.A.C.', 'año 2025', 640000, dev=8000, ppc=2000, cv=300000,
           oper=[('Gasto de sueldos', -48000), ('Luz, agua y teléfono', -9600), ('Gasto de alquiler', -36000), ('Depreciación de vehículos', -5000), ('Depreciación de inmuebles', -12000),
                 ('Gasto por incobrables', -4400), ('Donación de efectivo', -3000), ('Utilidad en venta de activo fijo', 7000)],
           fin=[('Ingreso por intereses', 2500), ('Ganancia por diferencia en cambio', 1500), ('Gasto por intereses', -6000)])
    assert (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (630000, 330000, 219000, 217000, 64015, 152985), (e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Elabore el estado de resultados 2025 de Los Andes S.A.C. (en soles; tasa 29.5&nbsp;%): ventas brutas 640&nbsp;000; devoluciones sobre ventas 8&nbsp;000; descuento por pronto pago otorgado 2&nbsp;000; costo de ventas 300&nbsp;000; sueldos 48&nbsp;000; '
            'luz, agua y teléfono 9&nbsp;600; alquiler 36&nbsp;000; depreciación de vehículos 5&nbsp;000; depreciación de inmuebles 12&nbsp;000; incobrables 4&nbsp;400; donación de efectivo 3&nbsp;000; utilidad en venta de activo fijo 7&nbsp;000; '
            'ingreso por intereses 2&nbsp;500; ganancia por diferencia en cambio 1&nbsp;500; gasto por intereses 6&nbsp;000.')
    sol = '\n'.join([paso(1, 'Clasificar'), '      <p>Ventas y lo que les resta; costo de ventas; operativas (gastos − ingresos del giro y la utilidad en venta de activo fijo); financieras (intereses y diferencia en cambio).</p>',
        '      <div class="math">\\[\\text{VN}=640\\,000-8\\,000-2\\,000=630\\,000\\qquad\\text{operativas}=-118\\,000+7\\,000=-111\\,000\\]</div>',
        paso(2, 'El estado'), e.html()])
    return art('ex-er1-1', '1.1', 'Los Andes: clasificar y ordenar', 1, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '.'), cls='ej ex', teo='t-er-niveles', goto=('er1', 'Parecido al ejercicio 1 ↑'))


def ex_er1_2():
    e = ER('Sur Textil S.A.C.', 'año 2025', 320000, dev=6000, ppc=1000, cv=190000,
           oper=[('Gasto de sueldos', -40000), ('Gasto de alquiler', -18000), ('Depreciación', -4000), ('Publicidad', -7500), ('Pérdida en venta de activo fijo', -3000), ('Ingreso por alquiler', 4500)],
           fin=[('Ingreso por intereses', 300), ('Gasto por intereses', -3200), ('Pérdida por diferencia en cambio', -800)], tasa=0.30)
    assert (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (313000, 123000, 55000, 51300, 15390, 35910), (e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Sur Textil S.A.C. (2025, tasa 30&nbsp;%): ventas brutas 320&nbsp;000; devoluciones 6&nbsp;000; descuento por pronto pago concedido 1&nbsp;000; costo de ventas 190&nbsp;000; sueldos 40&nbsp;000; alquiler pagado 18&nbsp;000; depreciación 4&nbsp;000; '
            'publicidad 7&nbsp;500; pérdida en venta de activo fijo 3&nbsp;000; alquiler cobrado 4&nbsp;500; intereses ganados 300; intereses pagados 3&nbsp;200; pérdida por diferencia en cambio 800.')
    sol = '\n'.join([paso(1, 'Ojo con las pérdidas'), '      <p>Una pérdida en venta de activo fijo es operativa y resta; la pérdida por diferencia en cambio es financiera y resta.</p>', paso(2, 'El estado'), e.html()])
    return art('ex-er1-2', '1.2', 'Sur Textil: con pérdidas y tasa de 30 %', 2, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '.'), cls='ej ex', teo='t-er-niveles', goto=('er1', 'Parecido al ejercicio 1 ↑'))


def ex_er2_1():
    cv, cn, t = cv_tabla(80000, 420000, mas=[('Fletes sobre compras', 12000), ('Seguros sobre compras', 6000)], menos=[('Devoluciones sobre compras', 18000)], inv_f=95000,
                         caption=('Costo de ventas', 'en soles'))
    assert cv == 405000
    enun = 'Inventario inicial S/&nbsp;80&nbsp;000; compras S/&nbsp;420&nbsp;000; fletes sobre compras S/&nbsp;12&nbsp;000; seguros sobre compras S/&nbsp;6&nbsp;000; devoluciones sobre compras S/&nbsp;18&nbsp;000; inventario final S/&nbsp;95&nbsp;000. Halle el costo de ventas.'
    sol = '\n'.join([paso(1, 'Compras netas y costo'), t])
    return art('ex-er2-1', '2.1', 'Costo de ventas directo', 1, dict(enun=enun, sol=sol, resp='Costo de ventas de ' + so(cv) + '.'), cls='ej ex', teo='t-er-costo', goto=('er2', 'Parecido al ejercicio 2 ↑'))


def ex_er2_2():
    cn = 310000 + 5000 - 10000 - 2000; mdv = 50000 + cn; inf = mdv - 300000
    assert inf == 53000
    enun = 'El costo de ventas del año fue S/&nbsp;300&nbsp;000. El inventario inicial era S/&nbsp;50&nbsp;000; las compras brutas, S/&nbsp;310&nbsp;000; los fletes sobre compras, S/&nbsp;5&nbsp;000; las devoluciones sobre compras, S/&nbsp;10&nbsp;000; y el descuento por pronto pago obtenido, S/&nbsp;2&nbsp;000. ¿Cuánto vale el inventario final?'
    sol = '\n'.join([paso(1, 'Mercadería disponible'), '      <div class="math">\\[\\text{CN}=310\\,000+5\\,000-10\\,000-2\\,000=303\\,000\\qquad 50\\,000+303\\,000=353\\,000\\]</div>',
        paso(2, 'Despejar el inventario final'), '      <div class="math">\\[300\\,000=353\\,000-\\text{IF}\\quad\\Rightarrow\\quad\\text{IF}=\\am{53\\,000}\\]</div>',
        '      <p>La fórmula sirve en los dos sentidos: si te dan el costo de ventas, puedes despejar el inventario final (o el inicial, o las compras).</p>'])
    return art('ex-er2-2', '2.2', 'Despejar el inventario final', 2, dict(enun=enun, sol=sol, resp='Inventario final de S/&nbsp;53&nbsp;000.'), cls='ej ex', teo='t-er-costo', goto=('er2', 'Parecido al ejercicio 2 ↑'))


def ex_er3_1():
    cv, cn, tcv = cv_tabla(60000, 500000, menos=[('Devoluciones sobre compras', 10000), ('Descuento por pronto pago obtenido', 600)], inv_f=70000, caption=('Costo de ventas', 'en soles'))
    e = ER('Textil Norte S.A.C.', 'año 2025', 900000, dev=15000, cv=cv,
           oper=[('Sueldos', -96000), ('Comisiones', -18000), ('Luz, agua y teléfono', -36000), ('Seguro (60 000 × 3/12)', -15000), ('Depreciación del inmueble (5 %)', -40000),
                 ('Depreciación de la camioneta', -20000), ('Mantenimiento', -2500)],
           fin=[('Intereses ganados', 3000), ('Intereses del préstamo (900 × 12)', -10800)])
    assert cv == 479400 and (e.ub, e.uo, e.uai, e.ir, e.un) == (405600, 178100, 170300, 50238.5, 120061.5), (cv, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Textil Norte S.A.C. (2025, tasa 29.5&nbsp;%): ventas brutas S/&nbsp;900&nbsp;000; devoluciones sobre ventas S/&nbsp;15&nbsp;000; inventario inicial S/&nbsp;60&nbsp;000; compras S/&nbsp;500&nbsp;000; devoluciones sobre compras S/&nbsp;10&nbsp;000; '
            'pagó por adelantado una deuda de S/&nbsp;20&nbsp;000 con S/&nbsp;19&nbsp;400; inventario final S/&nbsp;70&nbsp;000; luz, agua y teléfono S/&nbsp;36&nbsp;000; una camioneta del 01/01 de S/&nbsp;120&nbsp;000 con rescate de S/&nbsp;20&nbsp;000 y 5 años de vida; '
            'un inmueble de S/&nbsp;800&nbsp;000 que se deprecia al 5&nbsp;% anual; sueldos S/&nbsp;96&nbsp;000 y comisiones S/&nbsp;18&nbsp;000; un seguro de un año contratado el 01/10 con prima de S/&nbsp;60&nbsp;000 (cubre hasta S/&nbsp;1&nbsp;000&nbsp;000); '
            'intereses ganados S/&nbsp;3&nbsp;000; un préstamo con interés de S/&nbsp;900 mensuales todo el año (el de diciembre sin pagar); mantenimiento S/&nbsp;2&nbsp;500.')
    sol = '\n'.join([paso(1, 'Costo de ventas'), '      <p>Pagar 19&nbsp;400 por una deuda de 20&nbsp;000 es un descuento por pronto pago obtenido de 600: resta en compras netas.</p>', tcv,
        paso(2, 'Devengados'), '      <p>Seguro: 60&nbsp;000 ÷ 12 × 3 (oct–dic) = 15&nbsp;000 (la cobertura de 1&nbsp;000&nbsp;000 no es dato contable). Camioneta: (120&nbsp;000 − 20&nbsp;000) ÷ 5 = 20&nbsp;000. Inmueble: 800&nbsp;000 × 5&nbsp;% = 40&nbsp;000. Intereses: 900 × 12 = 10&nbsp;800.</p>',
        paso(3, 'El estado'), e.html()])
    return art('ex-er3-1', '3.1', 'Textil Norte: devengados y pronto pago obtenido', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '.'), cls='ej ex', teo='t-er-costo t-er-devengado', goto=('er3', 'Parecido al ejercicio 3 ↑'))


def ex_er4_1():
    cv, cn, tcv = cv_tabla(30000, 70000, mas=[('Fletes sobre compras', 1800)], menos=[('Rebajas sobre compras', 2000), ('Descuento por pronto pago obtenido', 400)], inv_f=12000,
                           caption=('Costo de ventas', 'del 01.07 al 31.12.2025 · en soles'))
    e = ER('Patitas S.A.C.', 'del 01.07.2025 al 31.12.2025', 0, dev=5500, ppc=800, cv=cv, ventas=[('Ventas al contado', 90000), ('Ventas al crédito', 60000)],
           oper=[('Sueldos (4 000 × 6)', -24000), ('Luz, agua y teléfono (600 × 6)', -3600), ('Alquiler (36 000 ÷ 36 × 4)', -4000), ('Fletes sobre ventas', -2200),
                 ('Incobrables (4 % × 15 000)', -600), ('Depreciación de muebles', -1500)],
           fin=[('Intereses ganados', 200), ('Intereses del préstamo (500 × 2)', -1000)])
    assert cv == 87400 and (e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (143700, 56300, 20400, 19600, 5782, 13818), (cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    rl = r2(0.1 * e.un)
    enun = ('Patitas S.A.C. empezó el 01/07/2025 con un aporte de mercadería de S/&nbsp;30&nbsp;000 (y efectivo). Hasta el 31/12: ventas al contado S/&nbsp;90&nbsp;000 con rebajas de S/&nbsp;1&nbsp;500; ventas al crédito S/&nbsp;60&nbsp;000 con devoluciones de S/&nbsp;4&nbsp;000; '
            'descuentos a clientes que pagaron antes S/&nbsp;800; quedan por cobrar S/&nbsp;15&nbsp;000. Compras al contado S/&nbsp;50&nbsp;000 con rebajas de S/&nbsp;2&nbsp;000; fletes sobre compras S/&nbsp;1&nbsp;800; fletes sobre ventas S/&nbsp;2&nbsp;200; '
            'compras al crédito S/&nbsp;20&nbsp;000, pagadas antes con un descuento de S/&nbsp;400. El 01/09 pagó S/&nbsp;36&nbsp;000 de alquiler por 3 años. Sueldos S/&nbsp;4&nbsp;000 y luz, agua y teléfono S/&nbsp;600 al mes. Incobrables: 4&nbsp;% de las cuentas por cobrar finales. '
            'Muebles comprados el 01/07 por S/&nbsp;18&nbsp;000 (rescate S/&nbsp;3&nbsp;000, 5 años). Préstamo del 01/11 con interés de S/&nbsp;500 mensuales. Intereses ganados S/&nbsp;200. Inventario final S/&nbsp;12&nbsp;000. Tasa 29.5&nbsp;%; reserva legal 10&nbsp;%. Elabore el estado de resultados y halle la reserva legal.')
    sol = '\n'.join([paso(1, 'Ventas netas'), '      <div class="math">\\[150\\,000-(1\\,500+4\\,000)-800=143\\,700\\]</div>', paso(2, 'Costo de ventas'), tcv,
        paso(3, 'Devengados (6 meses)'), '      <p>Depreciación de muebles: (18&nbsp;000 − 3&nbsp;000) ÷ 5 × 6/12 = 1&nbsp;500. Alquiler: 1&nbsp;000 × 4 (sep–dic). Intereses: 500 × 2 (nov–dic).</p>',
        paso(4, 'El estado'), e.html(), paso(5, 'Reserva legal'), '      <div class="math">\\[10\\%\\times13\\,818=1\\,381.80\\]</div>'])
    return art('ex-er4-1', '4.1', 'Patitas: un semestre con todo', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '; reserva legal de ' + so(rl) + '.'), cls='ej ex', teo='t-er-ventas t-er-costo t-er-devengado', goto=('er4', 'Parecido al ejercicio 4 ↑'))


def ex_er3_2():
    cv, cn, tcv = cv_tabla(25000, 210000, mas=[('Fletes sobre compras', 4000)], menos=[('Descuento por pronto pago obtenido', 1500)], inv_f=30000, caption=('Costo de ventas', 'en soles'))
    e = ER('Café Altura S.A.C.', 'año 2025', 420000, dev=6000, cv=cv,
           oper=[('Sueldos', -60000), ('Seguro (18 000 ÷ 12 × 8)', -12000), ('Depreciación de la cafetera industrial ((50 000 − 5 000) ÷ 9 × 6/12)', -2500), ('Fletes sobre ventas', -3500)],
           fin=[('Intereses del préstamo (400 × 9)', -3600), ('Intereses ganados', 600)])
    assert (cv, e.ub, e.uo, e.uai, e.ir, e.un) == (207500, 206500, 128500, 125500, 37022.5, 88477.5), (cv, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Café Altura S.A.C. (2025, tasa 29.5&nbsp;%): ventas brutas S/&nbsp;420&nbsp;000 con devoluciones de S/&nbsp;6&nbsp;000; inventario inicial S/&nbsp;25&nbsp;000; compras S/&nbsp;210&nbsp;000; fletes sobre compras S/&nbsp;4&nbsp;000 y sobre ventas S/&nbsp;3&nbsp;500; '
            'una deuda de S/&nbsp;30&nbsp;000 con el proveedor se pagó antes con S/&nbsp;28&nbsp;500; inventario final S/&nbsp;30&nbsp;000; sueldos S/&nbsp;60&nbsp;000; un seguro anual de S/&nbsp;18&nbsp;000 contratado el 01/05; una cafetera industrial comprada el 01/07 por S/&nbsp;50&nbsp;000 (rescate S/&nbsp;5&nbsp;000, 9 años); '
            'un préstamo recibido el 01/04 con intereses de S/&nbsp;400 al mes (diciembre sin pagar); intereses ganados S/&nbsp;600.')
    sol = '\n'.join([paso(1, 'Costo de ventas'), '      <p>30&nbsp;000 − 28&nbsp;500 = 1&nbsp;500 de descuento obtenido: resta en compras netas. Los fletes sobre ventas no entran.</p>', tcv,
        paso(2, 'Devengados'), '      <p>Seguro: 1&nbsp;500 × 8 (may–dic). Cafetera: 45&nbsp;000 ÷ 9 = 5&nbsp;000 al año × 6/12. Intereses: 400 × 9 (abr–dic).</p>', paso(3, 'El estado'), e.html()])
    return art('ex-er3-2', '3.2', 'Café Altura: pronto pago obtenido y devengados', 3, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '.'), cls='ej ex', teo='t-er-costo t-er-devengado', goto=('er3', 'Parecido al ejercicio 3 ↑'))


def ex_er5_1():
    cv, cn, tcv = cv_tabla(15000, 60000, mas=[('Fletes sobre compras', 3000)], menos=[('Devoluciones sobre compras', 4000), ('Descuento por pronto pago obtenido', 1000)], inv_f=18000,
                           caption=('Costo de ventas', 'en soles'))
    e = ER('Dulce Norte S.A.C.', 'año 2025', 140000, dev=5000, ppc=2500, cv=cv, oper=[('Partidas operativas (total)', -30000)], fin=[('Partidas financieras (total)', -2000)])
    assert (cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un) == (55000, 132500, 77500, 47500, 45500, 13422.5, 32077.5), (cv, e.vn, e.ub, e.uo, e.uai, e.ir, e.un)
    enun = ('Dulce Norte S.A.C.: ventas brutas S/&nbsp;140&nbsp;000; devoluciones S/&nbsp;5&nbsp;000; descuento por pronto pago concedido S/&nbsp;2&nbsp;500; inventario inicial S/&nbsp;15&nbsp;000; compras S/&nbsp;60&nbsp;000; fletes sobre compras S/&nbsp;3&nbsp;000; '
            'devoluciones sobre compras S/&nbsp;4&nbsp;000; descuento por pronto pago obtenido S/&nbsp;1&nbsp;000; inventario final S/&nbsp;18&nbsp;000; partidas operativas −S/&nbsp;30&nbsp;000 y financieras −S/&nbsp;2&nbsp;000; tasa 29.5&nbsp;%.')
    sol = '\n'.join([paso(1, 'Ventas netas'), '      <div class="math">\\[140\\,000-5\\,000-2\\,500=132\\,500\\]</div>', paso(2, 'Costo de ventas'), tcv, paso(3, 'El estado'), e.html()])
    return art('ex-er5-1', '5.1', 'Dulce Norte: los dos descuentos en su lugar', 1, dict(enun=enun, sol=sol, resp='Utilidad neta de ' + so(e.un) + '.'), cls='ej ex', teo='t-er-ventas t-er-costo', goto=('er5', 'Parecido al ejercicio 5 ↑'))


def ejemplos():
    teo = [ex_estado(), ex_ventas(), ex_costo(), ex_devengado(), ex_niveles(), ex_reserva()]
    g1 = [ex_er1_1(), ex_er1_2()]; g2 = [ex_er2_1(), ex_er2_2()]; g3 = [ex_er3_1(), ex_er3_2()]; g4 = [ex_er4_1()]; g5 = [ex_er5_1()]
    jump = ('  <div class="jump" aria-label="Ir a los ejemplos del ejercicio"><button data-go="grp-resultados-teo">Teoría</button><button data-go="ex-er1-1">1</button>'
            '<button data-go="ex-er2-1">2</button><button data-go="ex-er3-1">3</button><button data-go="ex-er4-1">4</button><button data-go="ex-er5-1">5</button></div>')
    intro = '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero, un ejemplo por cada parte de la teoría. Después, ejemplos parecidos a cada ejercicio (1.1 y 1.2 se parecen al ejercicio 1), con cifras nuevas que cuadran.</p></div>'
    body = ['  <h2 class="ex-group" id="grp-resultados-teo">Ejemplos de la teoría</h2>'] + teo + \
           ['  <h2 class="ex-group">Parecidos al ejercicio 1</h2>'] + g1 + ['  <h2 class="ex-group">Parecidos al ejercicio 2</h2>'] + g2 + \
           ['  <h2 class="ex-group">Parecidos al ejercicio 3</h2>'] + g3 + ['  <h2 class="ex-group">Parecido al ejercicio 4</h2>'] + g4 + ['  <h2 class="ex-group">Parecido al ejercicio 5</h2>'] + g5
    return ('<div class="panel" id="pn-resultados-ejemplos" role="tabpanel" hidden>\n  ' + LEG % NOTE + '\n  ' + DIFLEG + '\n' + intro + '\n' + jump + '\n\n' + '\n\n'.join(body) + '\n</div>\n')
