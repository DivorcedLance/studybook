"""Examen parcial 2026-1: Parte I (opción múltiple) y caso ABC S.A. (ER, ECPN, ESF, EFE)."""
from lib import *

def build(start):
    A = []
    N = start
    # ---------------- Parte I ----------------
    enun = ('Parte I del examen parcial 2026-1 (6 puntos, 1 punto por pregunta, sin puntaje en contra). Marque la alternativa correcta.'
            '<ol>'
            '<li>Una empresa paga por adelantado S/&nbsp;12&nbsp;000 el 1 de enero de 2026 por un alquiler correspondiente a 12 meses. ¿Cuál es el efecto contable al 31 de marzo de 2026? '
            'a) Se reconoce un gasto por alquiler de S/&nbsp;12&nbsp;000 y no queda saldo en activo. b) Se reconoce un gasto por alquiler de S/&nbsp;3&nbsp;000 y queda un saldo en activos por S/&nbsp;9&nbsp;000. '
            'c) Se reconoce un gasto por alquiler de S/&nbsp;9&nbsp;000 y un activo de S/&nbsp;3&nbsp;000. d) No se reconoce gasto porque ya fue pagado. e) Se reconoce un pasivo por alquiler de S/&nbsp;3&nbsp;000.</li>'
            '<li>Una empresa adquiere un equipo por S/&nbsp;50&nbsp;000 con valor residual de S/&nbsp;10&nbsp;000 y vida útil de 5 años. ¿Cuál es la depreciación semestral bajo el método lineal? '
            'a) S/&nbsp;8&nbsp;000. b) S/&nbsp;4&nbsp;000. c) S/&nbsp;12&nbsp;000. d) S/&nbsp;40&nbsp;000. e) S/&nbsp;50&nbsp;000.</li>'
            '<li>Los socios realizan un aporte de S/&nbsp;35&nbsp;000 en efectivo y S/&nbsp;65&nbsp;000 en mercadería. '
            'a) Cargar a Mercadería S/&nbsp;65&nbsp;000 y Efectivo S/&nbsp;35&nbsp;000 / Abonar a Resultados acumulados S/&nbsp;100&nbsp;000. '
            'b) Debitar a Mercadería S/&nbsp;65&nbsp;000 y Efectivo S/&nbsp;35&nbsp;000 / Acreditar a Capital social S/&nbsp;100&nbsp;000. '
            'c) Debitar a Compras S/&nbsp;65&nbsp;000 y Efectivo S/&nbsp;35&nbsp;000 / Abonar a Resultados acumulados S/&nbsp;100&nbsp;000. '
            'd) Cargar a Compras S/&nbsp;65&nbsp;000 y Efectivo S/&nbsp;35&nbsp;000 / Abonar a Capital social S/&nbsp;100&nbsp;000. '
            'e) Debitar a Mercadería S/&nbsp;35&nbsp;000 y Efectivo S/&nbsp;65&nbsp;000 / Acreditar a Capital social S/&nbsp;100&nbsp;000.</li>'
            '<li>Marque la afirmación correcta: a) El estado de situación financiera es un informe que muestra los ingresos y los gastos dentro de un periodo determinado. '
            'b) El estado de resultados es de carácter acumulativo, es decir, muestra la posición financiera a una fecha determinada. '
            'c) El descuento por pronto pago obtenido disminuye las ventas brutas. '
            'd) La depreciación se presenta en el estado de flujo de efectivo como parte de las actividades de operación porque está relacionada al giro del negocio. '
            'e) El saldo final de la cuenta Reserva legal tiene un tope máximo igual a la quinta parte del capital social.</li>'
            '<li>Marque la afirmación correcta: a) La cuenta Devoluciones y rebajas sobre ventas es una cuenta complementaria de ingreso con saldo negativo. '
            'b) Los ingresos aumentan en el Debe y disminuyen en el Haber. '
            'c) Los préstamos que se deben pagar después del año a partir de la fecha del balance se muestran en el pasivo corriente. '
            'd) La cuenta Ingresos cobrados por adelantado forma parte del estado de resultados. '
            'e) El aporte en efectivo de un accionista pertenece a las actividades de inversión en el estado de flujo de efectivo.</li>'
            '<li>El 1 de agosto de 2025 se paga S/&nbsp;48&nbsp;000 por una prima de seguro contra incendio por 4 años. '
            'a) El 1 de agosto de 2025 se carga a Gasto por seguros y se abona a Efectivo por S/&nbsp;48&nbsp;000. '
            'b) El 31 de agosto de 2025 se carga Seguros pagados por adelantado y se abona Gasto por seguros por S/&nbsp;2&nbsp;000. '
            'c) El 31 de octubre de 2025 se devenga cargando a Gasto por seguros y abonando a Seguros pagados por adelantado por S/&nbsp;24&nbsp;000. '
            'd) Cada fin de mes, del 31 de agosto de 2025 al 31 de julio de 2029, se carga a Gasto por seguro y se abona a Seguros pagados por adelantado S/&nbsp;1&nbsp;000. '
            'e) Cada fin de mes, cuando se devenga el gasto mensual por el seguro, aumenta la utilidad operativa.</li></ol>')
    enun = mcfmt(enun)
    sol = '\n'.join([
        paso(1, 'Pregunta 1: alquiler pagado por adelantado'),
        p('Al pagar, el alquiler todavía no se usó: es un ' + u('az', 'activo') + ' (alquiler pagado por adelantado). Cada mes que pasa se consume una parte y esa parte se vuelve ' + u('ma', 'gasto') + '.'),
        m(r'\text{gasto mensual}=\frac{12\,000}{12}=1\,000\qquad \ma{\text{gasto a marzo}}=3\times1\,000=3\,000\qquad \az{\text{queda}}=12\,000-3\,000=9\,000'),
        p('Respuesta: <b>b</b>. La d) es la trampa típica: que esté pagado no quiere decir que sea gasto; el gasto se reconoce cuando se <b>usa</b> (devengado).'),
        paso(2, 'Pregunta 2: depreciación semestral'),
        m(r'\text{depreciación anual}=\frac{50\,000-10\,000}{5}=8\,000\qquad \text{semestral}=\frac{8\,000}{2}=4\,000'),
        p('Respuesta: <b>b</b>. La a) (8&nbsp;000) es la anual: lee bien si piden año, semestre o trimestre.'),
        paso(3, 'Pregunta 3: aporte en efectivo y en mercadería'),
        p('Lo que entra a la empresa (efectivo y mercadería) son ' + u('az', 'activos') + ' y se cargan (Debe). A cambio, los socios aumentan su ' + u('mo', 'capital social') + ' (Haber). La mercadería aportada va a <b>Mercadería</b>, no a Compras: no es una compra a un proveedor.'),
        p('Respuesta: <b>b</b>. Las alternativas con Resultados acumulados confunden un aporte con una utilidad; la e) invierte los montos.'),
        paso(4, 'Pregunta 4: afirmaciones de teoría'),
        ul(['a) Falsa: ingresos y gastos de un periodo los muestra el <b>estado de resultados</b>; el ESF muestra activos, pasivos y patrimonio a una fecha.',
            'b) Falsa: el ER <b>no</b> es acumulativo (empieza de cero cada periodo); el que muestra la posición a una fecha es el ESF.',
            'c) Falsa: el pronto pago <b>obtenido</b> (te lo dan tus proveedores) disminuye las <b>compras</b>; el que disminuye las ventas brutas es el <b>concedido</b>.',
            'd) Falsa: la depreciación no mueve efectivo, así que no aparece en el EFE por el método directo.',
            'e) Verdadera: la reserva legal llega como máximo a la quinta parte (20&nbsp;%) del capital social.']),
        p('Respuesta: <b>e</b>.'),
        paso(5, 'Pregunta 5: más afirmaciones'),
        ul(['a) Verdadera: Devoluciones y rebajas sobre ventas es <span class="el ing">Ing-</span>, resta de las ventas.',
            'b) Falsa: los ingresos aumentan en el <b>Haber</b>.',
            'c) Falsa: lo que se paga después de 12 meses es pasivo <b>no corriente</b>.',
            'd) Falsa: Ingresos cobrados por adelantado es un <b>pasivo</b> (se debe un servicio), no un ingreso.',
            'e) Falsa: el aporte de los accionistas es actividad de <b>financiamiento</b>.']),
        p('Respuesta: <b>a</b>.'),
        paso(6, 'Pregunta 6: seguro de 4 años'),
        m(r'\text{meses}=4\times12=48\qquad \frac{48\,000}{48}=1\,000\ \text{por mes}'),
        p('Del 1 de agosto de 2025 al 31 de julio de 2029 hay exactamente 48 meses; cada fin de mes se carga Gasto por seguros y se abona Seguros pagados por adelantado por 1&nbsp;000. '
          'La a) lo manda todo a gasto el primer día (error de devengado), la b) invierte el asiento, la c) usa 24&nbsp;000 y la e) dice que el gasto aumenta la utilidad (la disminuye).'),
        p('Respuesta: <b>d</b>.'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Opción múltiple: devengado, depreciación y teoría de los estados', 1, 'Examen parcial 2026-1 · Parte I, Preg. 1–6',
                     't-int-ajustes t-er-devengado t-pn-aportes', enun, sol, '1 b · 2 b · 3 b · 4 e · 5 a · 6 d.')); N += 1

    # ---------------- Caso ABC ----------------
    esf0 = eeff('ABC S.A.', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('g', 'Activo corriente'),
        ('r', 'Efectivo', 128000, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 84000, 'c-act'), ('r', 'Estimación para incobrables', -4000, 'c-act'),
        ('r', 'Mercadería', 92000, 'c-act'), ('r', 'Seguro contratado por adelantado CP (1)', 12000, 'c-act'),
        ('s', 'Total activo corriente', 312000),
        ('g', 'Activo no corriente'),
        ('r', 'Terreno', 70000, 'c-act'), ('r', 'Edificio (2)', 260000, 'c-act'), ('r', 'Depreciación acumulada Edificio', -26000, 'c-act'),
        ('r', 'Equipo de cómputo (3)', 110000, 'c-act'), ('r', 'Depreciación acumulada Equipo de cómputo', -44000, 'c-act'),
        ('r', 'Intangibles (4)', 30000, 'c-act'), ('r', 'Amortización acumulada', -7500, 'c-act'), ('r', 'Seguro contratado por adelantado LP (1)', 6000, 'c-act'),
        ('s', 'Total activo no corriente', 398500),
        ('t', 'Total activo', 710500, 'ta'),
        ('g', 'Pasivo corriente'),
        ('r', 'Cuentas por pagar comerciales', 58000, 'c-pas'), ('r', 'Sueldos por pagar', 9000, 'c-pas'), ('r', 'Servicios por pagar', 2500, 'c-pas'),
        ('r', 'Alquiler cobrado por adelantado (5)', 18000, 'c-pas'), ('r', 'Impuesto a la renta por pagar', 23000, 'c-pas'),
        ('r', 'Préstamo bancario, corto plazo (6)', 40000, 'c-pas'), ('r', 'Dividendos por pagar', 12000, 'c-pas'),
        ('s', 'Total pasivo corriente', 162500),
        ('g', 'Pasivo no corriente'),
        ('r', 'Préstamo bancario, largo plazo (6)', 120000, 'c-pas'), ('s', 'Total pasivo no corriente', 120000),
        ('g', 'Patrimonio neto'),
        ('r', 'Capital social', 320000, 'c-pn'), ('r', 'Reserva legal', 24000, 'c-pn'), ('r', 'Resultados acumulados', 84000, 'c-pn'),
        ('s', 'Total patrimonio neto', 428000),
        ('t', 'Total pasivo y patrimonio neto', 710500, 'tpp')], check='ta=tpp')
    assert 128000 + 84000 - 4000 + 92000 + 12000 == 312000 and 70000 + 260000 - 26000 + 110000 - 44000 + 30000 - 7500 + 6000 == 398500
    assert 58000 + 9000 + 2500 + 18000 + 23000 + 40000 + 12000 == 162500 and 162500 + 120000 + 428000 == 710500

    caso = ('<p>La compañía ABC S.A. se dedica a la comercialización de conservas de alimentos. Su estado de situación financiera al 31 de diciembre de 2024 es:</p>' + esf0 +
            '<p><b>Notas al estado de situación financiera:</b></p><ol>'
            '<li>El saldo inicial de Seguros contratados por adelantado corresponde a una póliza contratada el 01 de julio de 2024, por S/&nbsp;24&nbsp;000, con vigencia de 24 meses.</li>'
            '<li>El Edificio se deprecia al 3&nbsp;% anual sobre el costo.</li>'
            '<li>Los Equipos de cómputo se deprecian al 20&nbsp;% anual, sin valor residual.</li>'
            '<li>Los Intangibles corresponden a un software adquirido el 01 de enero de 2023, por S/&nbsp;30&nbsp;000, y se amortiza linealmente en 8 años.</li>'
            '<li>El alquiler cobrado por adelantado al 01 de enero de 2025 proviene de un contrato cobrado el 01 de julio de 2024 por 18 meses.</li>'
            '<li>Corresponde a un préstamo bancario recibido el 01 de julio de 2024, por S/&nbsp;160&nbsp;000. Se pagará en 4 cuotas iguales de S/&nbsp;40&nbsp;000 anuales, desde el 30 de junio de 2025 (1.er pago realizado).</li></ol>'
            '<p><b>Transacciones del año 2025:</b></p><ol>'
            '<li>Las ventas brutas del año al crédito ascienden a S/&nbsp;845&nbsp;000. Los descuentos por pronto pago concedidos ascienden a S/&nbsp;25&nbsp;350.</li>'
            '<li>Las compras de mercadería del año ascendieron a S/&nbsp;448&nbsp;000 al crédito. Los fletes sobre compras pagados en efectivo ascendieron a S/&nbsp;15&nbsp;500. Se perdió mercadería en un siniestro por S/&nbsp;5&nbsp;000, no cubierto por el seguro.</li>'
            '<li>Los gastos por sueldos del año ascienden a S/&nbsp;136&nbsp;000; los gastos del año de servicios (luz, agua y teléfono) ascienden a S/&nbsp;20&nbsp;400.</li>'
            '<li>El 01 de octubre de 2025 se renovó el seguro contra siniestros de sus activos pagando S/&nbsp;39&nbsp;600 por 18 meses de cobertura.</li>'
            '<li>El 01 de julio de 2025 la empresa cobró por adelantado S/&nbsp;33&nbsp;000 por el alquiler de una parte del almacén por 18 meses.</li>'
            '<li>El 31 de marzo de 2025 se vendió al contado por S/&nbsp;25&nbsp;000 un equipo de cómputo incluido en el saldo inicial, cuyo costo fue de S/&nbsp;32&nbsp;000 y con depreciación acumulada al 01 de enero de 2025 de S/&nbsp;19&nbsp;200.</li>'
            '<li>El 01 de julio de 2025 se adquirieron equipos de cómputo por S/&nbsp;54&nbsp;000; se pagó en efectivo S/&nbsp;22&nbsp;000 y por el saldo se firmó una letra por pagar al 31 de marzo de 2027.</li>'
            '<li>Los gastos de intereses del año ascienden a S/&nbsp;15&nbsp;200, de los cuales se pagaron S/&nbsp;13&nbsp;000.</li>'
            '<li>Se declararon dividendos en efectivo por S/&nbsp;34&nbsp;000, pagaderos en 2026, y dividendos en acciones por S/&nbsp;20&nbsp;000.</li>'
            '<li>La tasa del impuesto a la renta es de 30&nbsp;% y la de la reserva legal, 10&nbsp;% con tope de 20&nbsp;% del capital social. La utilidad antes de impuesto a la renta es de S/&nbsp;177&nbsp;486.</li></ol>'
            '<p><b>Algunos saldos finales al 31 de diciembre de 2025:</b> Cuentas por cobrar comerciales S/&nbsp;90&nbsp;161; Mercadería 99&nbsp;000; Cuentas por pagar comerciales 35&nbsp;840; Estimación para incobrables 8&nbsp;114; Efectivo 212&nbsp;829.</p>'
            '<p><b>Algunos movimientos de efectivo durante 2025:</b> pago de remuneraciones S/&nbsp;131&nbsp;400; pago de luz, agua y teléfono 20&nbsp;000; pago del impuesto a la renta por pagar 23&nbsp;000; pago de dividendos por pagar 12&nbsp;000.</p>'
            '<p><b>Se pide:</b> 1) Estado de resultados del 1 de enero al 31 de diciembre de 2025 (4.20 puntos). 2) Estado de cambios en el patrimonio del mismo periodo (1.75 puntos). '
            '3) Estado de situación financiera al 31 de diciembre de 2025 (5.25 puntos). 4) Estado de flujos de efectivo del periodo (2.80 puntos).</p>')

    # ---- cálculos ----
    VB, DPP = 845000, 25350; VN = VB - DPP
    II, C, FL, PER, IF = 92000, 448000, 15500, 5000, 99000
    CV = II + C + FL - PER - IF
    UB = VN - CV
    g_seg1 = 24000 / 24 * 12; g_seg2 = 39600 / 18 * 3
    g_inc = 8114 - 4000
    d_edif = 260000 * 0.03
    d_eq = (110000 - 32000) * 0.2; d_eqv = 32000 * 0.2 * 3 / 12; d_eqn = 54000 * 0.2 * 6 / 12
    i_alq1 = 18000; i_alq2 = 33000 / 18 * 6
    vl = 32000 - 19200 - d_eqv; gan = 25000 - vl
    amort = 30000 / 8
    ops = [('Gasto de sueldos', -136000, 'c-gas'), ('Gasto de seguros (póliza 2024: 12 meses)', -g_seg1, 'c-gas'), ('Gasto de seguros (póliza nueva: 3 meses)', -g_seg2, 'c-gas'),
           ('Gasto de incobrables', -g_inc, 'c-gas'), ('Depreciación del edificio', -d_edif, 'c-gas'), ('Gasto de luz, agua y teléfono', -20400, 'c-gas'),
           ('Ingreso por alquileres (contrato 2024: 12 meses)', i_alq1, 'c-ing'), ('Ingreso por alquileres (contrato nuevo: 6 meses)', i_alq2, 'c-ing'),
           ('Depreciación de equipos que se quedan', -d_eq, 'c-gas'), ('Depreciación del equipo vendido (3 meses)', -d_eqv, 'c-gas'),
           ('Depreciación de equipos nuevos (6 meses)', -d_eqn, 'c-gas'), ('Ganancia en venta de equipo', gan, 'c-ing'),
           ('Pérdida de mercadería por siniestro', -PER, 'c-gas'), ('Amortización del intangible', -amort, 'c-gas')]
    tot_op = sum(v for _, v, _ in ops)
    UO = UB + tot_op
    INT = 15200
    UAI = UO - INT
    assert r(UAI) == 177486, UAI
    IR = r(UAI * 0.30); UN = UAI - IR
    assert (VN, CV, UB, r(tot_op), r(UO), IR, UN) == (819650, 451500, 368150, -175464, 192686, 53246, 124240)

    er_rows = [('r', 'Ventas brutas', VB, 'c-ing'), ('r', 'Descuentos por pronto pago concedidos', -DPP, 'c-ing'), ('s', 'Ventas netas', VN),
               ('g', 'Costo de ventas'), ('r', 'Inventario inicial de mercadería', II, 'c-ccv', 'i2'), ('r', 'Compras', C, 'c-ccv', 'i2'), ('r', 'Fletes sobre compras', FL, 'c-ccv', 'i2'),
               ('r', 'Mercadería perdida en el siniestro (no se vendió)', -PER, 'c-ccv', 'i2'), ('r', 'Inventario final de mercadería', -IF, 'c-ccv', 'i2'),
               ('r', 'Costo de ventas', -CV, 'c-ccv'), ('s', 'Utilidad bruta', UB), ('g', 'Gastos e ingresos de operación')]
    er_rows += [('r', t, v, c, 'i2') for t, v, c in ops]
    er_rows += [('r', 'Total gastos e ingresos de operación', tot_op), ('s', 'Utilidad operativa', UO), ('g', 'Partidas financieras'),
                ('r', 'Gasto por intereses', -INT, 'c-gas'), ('s', 'Utilidad antes de impuesto a la renta', UAI), ('r', 'Impuesto a la renta (30 %)', -IR, 'c-gas'),
                ('t', 'Utilidad neta', UN)]
    er = eeff('ABC S.A.', 'Estado de resultados del 1 de enero al 31 de diciembre de 2025 · en soles', er_rows)

    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Ventas brutas ' + u('ve', 'al crédito') + ' 845&nbsp;000 con ' + u('ve', 'pronto pago concedido 25&nbsp;350') + '; compras ' + u('na', 'al crédito') + ' 448&nbsp;000 y '
             + u('ma', 'fletes 15&nbsp;500') + '; ' + u('ma', 'mercadería perdida 5&nbsp;000') + '; ' + u('ma', 'sueldos 136&nbsp;000') + ' y ' + u('ma', 'servicios 20&nbsp;400') + '; '
             + u('az', 'seguro renovado: 39&nbsp;600 por 18 meses') + '; ' + u('na', 'alquiler cobrado por adelantado: 33&nbsp;000 por 18 meses') + '; '
             + u('ve', 'venta de un equipo') + ' por 25&nbsp;000; ' + u('az', 'equipos nuevos 54&nbsp;000') + '; ' + u('ma', 'intereses 15&nbsp;200') + '; '
             + u('mo', 'dividendos en efectivo 34&nbsp;000 y en acciones 20&nbsp;000') + '; IR 30&nbsp;%; ' + u('ma', 'UAI = 177&nbsp;486') + '.'),
        p('El ER solo lleva lo <b>devengado</b> en 2025 (lo que corresponde al año), no lo cobrado ni lo pagado. Y el enunciado regala una comprobación: la utilidad antes de impuestos debe salir 177&nbsp;486.'),
        paso(2, 'Ventas netas'),
        p('Criterio del curso: el pronto pago <b>concedido</b> resta de las ventas brutas.'),
        m(r'\ve{\text{Ventas netas}}=845\,000-25\,350=819\,650'),
        paso(3, 'Costo de ventas (sistema periódico)'),
        p('Inventario inicial + compras + fletes (costo de traer la mercadería) − inventario final. La mercadería del siniestro no se vendió: se saca del costo de ventas y se muestra aparte como pérdida (gasto). '
          'El inventario final de 99&nbsp;000 es el conteo físico, que ya no incluye lo perdido.'),
        m(r'\text{CV}=92\,000+448\,000+15\,500-5\,000-99\,000=451\,500'),
        m(r'\text{Utilidad bruta}=819\,650-451\,500=368\,150'),
        paso(4, 'Lo devengado de cada contrato'),
        ul(['<b>Seguro 2024</b>: 24&nbsp;000 ÷ 24 = 1&nbsp;000 por mes; en 2025 se usan 12 meses → <b>12&nbsp;000</b>.',
            '<b>Seguro nuevo</b>: 39&nbsp;600 ÷ 18 = 2&nbsp;200 por mes; de octubre a diciembre son 3 meses → <b>6&nbsp;600</b>.',
            '<b>Alquiler 2024</b>: al 1 de enero quedaban 18&nbsp;000 por devengar, que son los 12 meses de 2025 → <b>18&nbsp;000</b> de ingreso.',
            '<b>Alquiler nuevo</b>: 33&nbsp;000 ÷ 18 = 1&nbsp;833.33 por mes × 6 meses (julio a diciembre) → <b>11&nbsp;000</b>.',
            '<b>Incobrables</b>: la estimación pasó de 4&nbsp;000 a 8&nbsp;114; el aumento es el gasto → <b>4&nbsp;114</b>.',
            '<b>Intereses</b>: el gasto es lo devengado, <b>15&nbsp;200</b>, aunque solo se pagaron 13&nbsp;000.']),
        paso(5, 'Depreciación, amortización y venta del equipo'),
        m(r'\text{Edificio}=3\%\times260\,000=7\,800\qquad \text{Software}=\frac{30\,000}{8}=3\,750'),
        p('De los 110&nbsp;000 de equipos, 32&nbsp;000 se vendieron el 31 de marzo. Se deprecia por separado lo que se queda, lo vendido (solo hasta la venta) y lo nuevo (desde julio):'),
        m(r'(110\,000-32\,000)\times20\%=15\,600\qquad 32\,000\times20\%\times\tfrac{3}{12}=1\,600\qquad 54\,000\times20\%\times\tfrac{6}{12}=5\,400'),
        p('Para la ganancia en la venta, primero se actualiza la depreciación acumulada del equipo vendido hasta el día de la venta:'),
        m(r'\text{valor en libros}=32\,000-(19\,200+1\,600)=11\,200\qquad \ve{\text{ganancia}}=25\,000-11\,200=13\,800'),
        p('Criterio del curso: los alquileres ganados y la ganancia por venta de activo fijo van en la parte <b>operativa</b>; los intereses, en partidas financieras.'),
        paso(6, 'Utilidades e impuesto'),
        m(r'\text{UO}=368\,150-175\,464=192\,686\qquad \text{UAI}=192\,686-15\,200=\am{177\,486}\ \checkmark'),
        m(r'\text{IR}=30\%\times177\,486=53\,245.8\approx53\,246\qquad \text{UN}=177\,486-53\,246=124\,240'),
        p('El examen pide trabajar con enteros: el solucionario deja 53&nbsp;245.80 y 124&nbsp;240.20; con enteros son 53&nbsp;246 y 124&nbsp;240 (y la reserva, 12&nbsp;424).'),
        p('Coincide con la UAI del enunciado: el ER está completo. Si no te sale, revisa primero las partidas fáciles de olvidar (pérdida por siniestro, la depreciación de los 3 meses del equipo vendido, el alquiler del contrato antiguo).'),
        er,
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso ABC S.A. (1): estado de resultados', 3, 'Examen parcial 2026-1 · Parte II, Preg. 1',
                     't-er-niveles t-er-devengado t-er-costo t-int-ajustes', caso, sol, 'Ventas netas 819&nbsp;650; utilidad bruta 368&nbsp;150; utilidad operativa 192&nbsp;686; UAI 177&nbsp;486; impuesto a la renta 53&nbsp;246; <b>utilidad neta 124&nbsp;240</b>.',
                     )); id_er = N; N += 1

    # ---- ECPN ----
    CAP0, RES0, RA0 = 320000, 24000, 84000
    DIVA, DIVE = 20000, 34000
    CAP1 = CAP0 + DIVA
    RL = r(UN * 0.10); tope = 0.2 * CAP1
    assert RES0 + RL <= tope
    # ESF final (para el patrimonio)
    PN1 = CAP1 + RES0 + RL + (RA0 + UN - RL - DIVA - DIVE)
    tab, fin = ecpn('ABC S.A.', 'Estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2025 · en soles', (CAP0, RES0, RA0),
                    [('Utilidad neta del ejercicio', None, None, UN), ('Dividendos en acciones', DIVA, None, -DIVA), ('Dividendos en efectivo', None, None, -DIVE),
                     ('Reserva legal (10 % de la utilidad neta)', None, RL, -RL)], PN1, 'Saldos al 31 de diciembre de 2025', 'Saldos al 1 de enero de 2025')
    assert fin == (340000, 36424, 141816, 518240), fin
    enun = 'Con los datos del caso ABC S.A. (problema anterior), elabore el estado de cambios en el patrimonio neto del 1 de enero al 31 de diciembre de 2025 (1.75 puntos). Recuerde: dividendos en efectivo S/&nbsp;34&nbsp;000 pagaderos en 2026, dividendos en acciones S/&nbsp;20&nbsp;000, reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital social.'
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('mo', 'Saldos iniciales: capital 320&nbsp;000, reserva legal 24&nbsp;000, resultados acumulados 84&nbsp;000') + '; ' + u('ve', 'utilidad neta 124&nbsp;240') + ' (del ER); '
             + u('mo', 'dividendos en acciones 20&nbsp;000') + '; ' + u('na', 'dividendos en efectivo 34&nbsp;000 pagaderos en 2026') + '; ' + u('mo', 'reserva legal 10&nbsp;%, tope 20&nbsp;% del capital') + '.'),
        paso(2, 'Qué mueve cada columna'),
        ul(['La <b>utilidad neta</b> entra a Resultados acumulados.',
            'Los <b>dividendos en acciones</b> no sacan dinero: pasan utilidades a Capital social (+20&nbsp;000 en capital, −20&nbsp;000 en resultados acumulados). El patrimonio total no cambia.',
            'Los <b>dividendos en efectivo</b> salen de Resultados acumulados. Aunque se paguen en 2026, se restan al <b>declararlos</b>; mientras tanto quedan como Dividendos por pagar (pasivo).',
            'La <b>reserva legal</b> también es un traslado: de Resultados acumulados a Reserva legal.']),
        paso(3, 'Reserva legal con su tope'),
        m(r'10\%\times124\,240=12\,424\qquad \text{tope}=20\%\times340\,000=68\,000'),
        m(r'24\,000+12\,424=36\,424\le68\,000\ \Rightarrow\ \text{se registra completa}'),
        p('El tope se mide con el capital al cierre (340&nbsp;000, ya con los dividendos en acciones). Aquí no llega al tope, así que la reserva es el 10&nbsp;% completo.'),
        paso(4, 'Estado de cambios en el patrimonio'),
        tab,
        m(r'\text{RA final}=84\,000+124\,240-20\,000-34\,000-12\,424=141\,816'),
        p('Comprobación: el patrimonio total final (518&nbsp;240) es el que va en el ESF.'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso ABC S.A. (2): estado de cambios en el patrimonio', 2, 'Examen parcial 2026-1 · Parte II, Preg. 2',
                     't-pn-ecpn t-pn-dividendos t-er-reserva', enun, sol, 'Capital social 340&nbsp;000; reserva legal 36&nbsp;424; resultados acumulados 141&nbsp;816; <b>patrimonio neto 518&nbsp;240</b>.',
                     goto=('sl-int-%d' % id_er, 'Ver el caso completo →'))); N += 1

    # ---- EFE ----
    cobro = 84000 + VN - 90161
    pprov = 58000 + C - 35840
    op = [('Cobro a clientes', cobro), ('Cobro de alquileres por adelantado', 33000), ('Pago a proveedores de mercadería', -pprov), ('Pago de fletes', -FL),
          ('Pago de seguros', -39600), ('Pago de remuneraciones', -131400), ('Pago de luz, agua y teléfono', -20000), ('Pago de tributos (impuesto a la renta 2024)', -23000)]
    inv = [('Cobro por venta de equipo', 25000), ('Pago por compra de equipos', -22000)]
    fin_ = [('Pago de cuota del préstamo', -40000), ('Pago de intereses', -13000), ('Pago de dividendos', -12000)]
    O, I, F = sum(v for _, v in op), sum(v for _, v in inv), sum(v for _, v in fin_)
    EF = 128000 + O + I + F
    assert (cobro, pprov, O, I, F, EF) == (813489, 470160, 146829, 3000, -65000, 212829)
    rows = [('g', 'Actividades de operación')] + [('r', t, v, 'c-ing' if v > 0 else 'c-gas') for t, v in op] + [('s', 'Efectivo neto de actividades de operación', O)]
    rows += [('g', 'Actividades de inversión')] + [('r', t, v) for t, v in inv] + [('s', 'Efectivo neto de actividades de inversión', I)]
    rows += [('g', 'Actividades de financiamiento')] + [('r', t, v) for t, v in fin_] + [('s', 'Efectivo neto de actividades de financiamiento', F)]
    rows += [('r', 'Aumento neto del efectivo', O + I + F, '', ''), ('r', 'Efectivo al 1 de enero de 2025', 128000, 'c-act', ''), ('t', 'Efectivo al 31 de diciembre de 2025', EF, 'eff'),
             ('k', 'Efectivo según el estado de situación financiera', 212829, 'efesf')]
    efe = eeff('ABC S.A.', 'Estado de flujos de efectivo del 1 de enero al 31 de diciembre de 2025 (método directo) · en soles', rows, check='eff=efesf')
    enun = 'Con los datos del caso ABC S.A., elabore el estado de flujos de efectivo del 1 de enero al 31 de diciembre de 2025 por el método directo (2.80 puntos). Saldos finales dados: Cuentas por cobrar comerciales 90&nbsp;161, Cuentas por pagar comerciales 35&nbsp;840, Efectivo 212&nbsp;829.'
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Busca solo lo que <b>movió efectivo</b>: ' + u('az', 'cobros a clientes (hay que calcularlos)') + ', ' + u('na', 'pagos a proveedores (hay que calcularlos)') + ', fletes 15&nbsp;500, seguro 39&nbsp;600, alquiler cobrado 33&nbsp;000, '
             'remuneraciones 131&nbsp;400, servicios 20&nbsp;000, impuesto 23&nbsp;000, venta de equipo 25&nbsp;000, compra de equipo (solo lo pagado: 22&nbsp;000), cuota del préstamo 40&nbsp;000, '
             'intereses pagados 13&nbsp;000 y dividendos pagados 12&nbsp;000.'),
        p('Depreciación, amortización, incobrables, la pérdida por siniestro, la ganancia en la venta, los dividendos en acciones y la reserva legal <b>no</b> mueven efectivo: no van en el EFE.'),
        paso(2, 'Cobro a clientes con la cuenta por cobrar'),
        p('Todas las ventas fueron al crédito. Lo que se cobró es lo que se debía al inicio, más lo que se vendió (neto del pronto pago, que el cliente no paga), menos lo que todavía se debe:'),
        m(r'\text{cobros}=84\,000+819\,650-90\,161=813\,489'),
        p('La estimación para incobrables no cambia este cálculo: es una cuenta aparte; no se castigó ninguna cuenta.'),
        paso(3, 'Pago a proveedores con la cuenta por pagar'),
        m(r'\text{pagos}=58\,000+448\,000-35\,840=470\,160'),
        p('Los fletes se pagaron en efectivo por separado (15&nbsp;500).'),
        paso(4, 'Clasificar según el criterio del curso'),
        ul(['Operación: todo lo del giro, incluidos el alquiler cobrado por adelantado y los <b>tributos</b>.',
            'Inversión: venta del equipo (25&nbsp;000) y la parte <b>pagada</b> de los equipos nuevos (22&nbsp;000; la letra por pagar no es salida de efectivo).',
            'Financiamiento: cuota del préstamo, <b>intereses pagados</b> y <b>dividendos pagados</b> (los 12&nbsp;000 de 2024; los 34&nbsp;000 nuevos se pagan en 2026).']),
        paso(5, 'Estado de flujos de efectivo'),
        efe,
        m(r'128\,000+146\,829+3\,000-65\,000=\am{212\,829}=\text{efectivo del ESF}\ \checkmark'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso ABC S.A. (3): estado de flujos de efectivo', 2, 'Examen parcial 2026-1 · Parte II, Preg. 4',
                     't-efe-directo t-efe-devengado t-efe-criterios', enun, sol, 'Operación 146&nbsp;829; inversión 3&nbsp;000; financiamiento (65&nbsp;000); aumento neto 84&nbsp;829; <b>efectivo final 212&nbsp;829</b>.',
                     goto=('sl-int-%d' % id_er, 'Ver el caso completo →'))); N += 1

    # ---- ESF ----
    seg_cp = (24000 - 18000 - 0)  # placeholder recomputed below
    seg_vieja_rest = 24000 / 24 * 6            # ene–jun 2026
    seg_nueva_rest = 39600 - g_seg2            # 33 000 = 15 meses
    seg_cp = seg_vieja_rest + 2200 * 12; seg_lp = 2200 * 3
    assert seg_cp + seg_lp == seg_vieja_rest + seg_nueva_rest and (seg_cp, seg_lp) == (32400, 6600)
    da_edif = 26000 + d_edif; da_eq = 44000 - 19200 + d_eq; amac = 7500 + amort
    act = [('g', 'Activo corriente'), ('r', 'Efectivo', 212829, 'c-act'), ('r', 'Cuentas por cobrar comerciales', 90161, 'c-act'), ('r', 'Estimación para incobrables', -8114, 'c-act'),
           ('r', 'Mercadería', 99000, 'c-act'), ('r', 'Seguro contratado por adelantado CP', seg_cp, 'c-act')]
    AC = 212829 + 90161 - 8114 + 99000 + seg_cp
    anc = [('r', 'Terreno', 70000, 'c-act'), ('r', 'Edificio', 260000, 'c-act'), ('r', 'Depreciación acumulada Edificio', -da_edif, 'c-act'),
           ('r', 'Equipos de cómputo (antiguos)', 78000, 'c-act'), ('r', 'Depreciación acumulada equipos antiguos', -da_eq, 'c-act'),
           ('r', 'Equipos de cómputo (nuevos)', 54000, 'c-act'), ('r', 'Depreciación acumulada equipos nuevos', -d_eqn, 'c-act'),
           ('r', 'Intangibles', 30000, 'c-act'), ('r', 'Amortización acumulada', -amac, 'c-act'), ('r', 'Seguro contratado por adelantado LP', seg_lp, 'c-act')]
    ANC = sum(x[2] for x in anc)
    TA = AC + ANC
    rem = 9000 + 136000 - 131400; serv = 2500 + 20400 - 20000; ipp = 15200 - 13000; divp = 12000 - 12000 + DIVE; alq = 33000 - i_alq2
    pc = [('r', 'Cuentas por pagar comerciales', 35840, 'c-pas'), ('r', 'Remuneraciones por pagar', rem, 'c-pas'), ('r', 'Servicios por pagar', serv, 'c-pas'),
          ('r', 'Intereses por pagar', ipp, 'c-pas'), ('r', 'Impuesto a la renta por pagar', IR, 'c-pas'), ('r', 'Dividendos por pagar', divp, 'c-pas'),
          ('r', 'Préstamo bancario, corto plazo', 40000, 'c-pas'), ('r', 'Alquiler cobrado por adelantado', alq, 'c-pas')]
    PC = sum(x[2] for x in pc)
    pnc = [('r', 'Préstamo bancario, largo plazo', 80000, 'c-pas'), ('r', 'Letra por pagar (vence el 31/03/2027)', 32000, 'c-pas')]
    PNC = 112000
    pn = [('r', 'Capital social', fin[0], 'c-pn'), ('r', 'Reserva legal', fin[1], 'c-pn'), ('r', 'Resultados acumulados', fin[2], 'c-pn')]
    TPP = PC + PNC + fin[3]
    assert (r(AC), r(ANC), r(TA), r(PC), r(TPP)) == (426276, 407750, 834026, 203786, 834026), (AC, ANC, TA, PC, TPP)
    esf = eeff('ABC S.A.', 'Estado de situación financiera al 31 de diciembre de 2025 · en soles',
               act + [('s', 'Total activo corriente', AC), ('g', 'Activo no corriente')] + anc + [('s', 'Total activo no corriente', ANC), ('t', 'Total activo', TA, 'ta'),
               ('g', 'Pasivo corriente')] + pc + [('s', 'Total pasivo corriente', PC), ('g', 'Pasivo no corriente')] + pnc + [('s', 'Total pasivo no corriente', PNC),
               ('s', 'Total pasivo', PC + PNC), ('g', 'Patrimonio neto')] + pn + [('s', 'Total patrimonio neto', fin[3]), ('t', 'Total pasivo y patrimonio neto', TPP, 'tpp')], check='ta=tpp')
    enun = 'Con los datos del caso ABC S.A., elabore el estado de situación financiera al 31 de diciembre de 2025 (5.25 puntos).'
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Ya tienes del enunciado ' + u('az', 'Efectivo 212&nbsp;829, Cuentas por cobrar 90&nbsp;161, Estimación 8&nbsp;114, Mercadería 99&nbsp;000') + ' y ' + u('na', 'Cuentas por pagar 35&nbsp;840') + '. '
             'Del ER sale el ' + u('na', 'impuesto por pagar') + ' y del ECPN, el ' + u('mo', 'patrimonio') + '. El resto se calcula con <b>saldo inicial + aumentos − disminuciones</b>.'),
        paso(2, 'Seguros por adelantado: qué parte es corriente'),
        p('Lo que queda por usar es activo. Lo que se usará en los próximos 12 meses es corriente; lo que se usará después, no corriente.'),
        ul(['Póliza 2024: quedan enero a junio de 2026 = 6 × 1&nbsp;000 = 6&nbsp;000, todo corriente (en 2024 era no corriente; con el paso del año se volvió corriente).',
            'Póliza nueva: quedan 15 meses × 2&nbsp;200 = 33&nbsp;000: 12 meses de 2026 (26&nbsp;400) son corrientes y 3 meses de 2027 (6&nbsp;600), no corrientes.']),
        m(r'\az{\text{Seguro CP}}=6\,000+26\,400=32\,400\qquad \az{\text{Seguro LP}}=6\,600'),
        paso(3, 'Activo fijo e intangible'),
        m(r'\text{DA edificio}=26\,000+7\,800=33\,800'),
        p('El equipo vendido sale con su costo (32&nbsp;000) y con toda su depreciación acumulada (19&nbsp;200 + 1&nbsp;600 = 20&nbsp;800):'),
        m(r'\text{Equipos antiguos}=110\,000-32\,000=78\,000\qquad \text{DA}=44\,000+1\,600-20\,800+15\,600=40\,400'),
        m(r'\text{Equipos nuevos}=54\,000,\ \text{DA}=5\,400\qquad \text{Amortización acumulada}=7\,500+3\,750=11\,250'),
        paso(4, 'Pasivos: saldo inicial + lo devengado − lo pagado'),
        m(r'\text{Remuneraciones}=9\,000+136\,000-131\,400=13\,600\qquad \text{Servicios}=2\,500+20\,400-20\,000=2\,900'),
        m(r'\text{Intereses}=15\,200-13\,000=2\,200\qquad \text{Dividendos}=12\,000-12\,000+34\,000=34\,000'),
        m(r'\text{IR por pagar}=23\,000-23\,000+53\,246=53\,246\qquad \text{Alquiler cobrado por adelantado}=18\,000+33\,000-18\,000-11\,000=22\,000'),
        p('Préstamo: quedan 160&nbsp;000 − 40&nbsp;000 = 120&nbsp;000; la cuota del 30/06/2026 (40&nbsp;000) es corriente y las otras dos (80&nbsp;000), no corrientes. '
          'La letra vence el 31/03/2027, a más de 12 meses del cierre: es <b>no corriente</b> (trampa frecuente). El alquiler por devengar (12 meses de 2026) es todo corriente.'),
        paso(5, 'Estado de situación financiera'),
        esf,
        m(r'\az{834\,026}=\na{315\,786}+\mo{518\,240}\ \checkmark'),
    ])
    A.append(article('sl-int-%d' % N, N, 'Caso ABC S.A. (4): estado de situación financiera', 3, 'Examen parcial 2026-1 · Parte II, Preg. 3',
                     't-int-cuadre t-int-ajustes t-int-mapa', enun, sol, 'Activo corriente 426&nbsp;276; activo no corriente 407&nbsp;750; <b>total activo 834&nbsp;026</b> = pasivo 315&nbsp;786 + patrimonio 518&nbsp;240.',
                     err='<b>En el solucionario:</b> el ESF de 2025 es correcto (salvo los decimales del impuesto: 53&nbsp;245.80). La columna comparativa de 2024 no coincide con el estado del enunciado: pone todo el seguro (18&nbsp;000) como corriente, «Impuesto a la renta por pagar» 18&nbsp;000 en lugar de 23&nbsp;000 y «Préstamos por pagar CP» 45&nbsp;000 en lugar de 40&nbsp;000 (los totales sí cuadran en 710&nbsp;500). Para estudiar, usa el estado inicial del enunciado.', bad=True,
                     goto=('sl-int-%d' % id_er, 'Ver el caso completo →'))); N += 1
    return A, N
