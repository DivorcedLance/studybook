from lib import *

def src(t):
    return '<span class="chip src">%s</span>' % t

def sl(id, num, title, d, tag, teo, enun, sol, resp, err=None):
    return art('ej sl', id, num, title, d, src(tag), teo, enun, sol, resp, err=err)

A = []
A.append('''  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de flujo de efectivo que salieron en la PC2 y en exámenes parciales de ciclos anteriores, resueltas paso a paso. La etiqueta de cada una dice de qué evaluación y pregunta salió. Cuando la pregunta es un caso con varios estados, aquí se resuelve la parte del EFE (los demás estados están en sus temas y en «Los cuatro estados de una empresa»).</p>''' + DIF + '''</div>
  <div class="jump" aria-label="Ir al problema"><button class="jump-g" data-go="grp-flujo-g261">Ciclo 2026-1</button><button class="jump-g" data-go="grp-flujo-g260">Ciclo 2026-0</button><button class="jump-g" data-go="grp-flujo-g252">Ciclo 2025-2</button><button class="jump-g" data-go="grp-flujo-g251">Ciclo 2025-1</button><button class="jump-g" data-go="grp-flujo-g250">Ciclo 2025-0</button><button class="jump-g" data-go="grp-flujo-gant">2024 y 2023</button><button data-go="sl-efe-1">1</button><button data-go="sl-efe-2">2</button><button data-go="sl-efe-3">3</button><button data-go="sl-efe-4">4</button><button data-go="sl-efe-5">5</button><button data-go="sl-efe-6">6</button><button data-go="sl-efe-7">7</button><button class="bad" data-go="sl-efe-8">8</button><button data-go="sl-efe-9">9</button><button data-go="sl-efe-10">10</button><button data-go="sl-efe-11">11</button></div>''')

# ================= 2026-1 =================
A.append('\n  <h2 class="ex-group" id="grp-flujo-g261">Ciclo 2026-1</h2>\n  <p class="grp-note">PC2 2026-1 (venía con solucionario en Excel; cada línea del EFE valía 0.43 puntos).</p>')
t, fin, s = efe('Larissa S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', 750000, [
    ('Actividades de operación', [('Cobro por ventas', 495000), ('Pago a proveedores por compras al contado', -70000), ('Pago a proveedores por compras al crédito', -24000), ('Pago de fletes y seguros sobre compras', -8000), ('Pago de sueldos', -60000), ('Pago de luz, agua y teléfono', -12500), ('Pago de seguro por adelantado', -48000)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Pago de la cuota inicial del local', -140000), ('Cobro por venta de acciones de largo plazo', 60000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Cobro del préstamo bancario', 72000), ('Pago de cuotas del préstamo', -8000), ('Pago de intereses', -900), ('Cobro por aporte de accionistas', 800000)], 'Flujo de efectivo de actividades de financiamiento')],
    check=1805600, check_label='Saldo final según el solucionario oficial')
assert s == [272500, -80000, 863100]
enun = '''Larissa S.A.C. se dedica a la compra y venta de zapatos. A continuación, se muestra información del periodo 2025:
<ul><li>Durante el año 2025, la empresa vendió 2 000 pares de zapatos a S/ 250 cada par. La empresa otorgó descuentos por pronto pago por S/ 5 000. Al 31 de diciembre de 2025 la empresa no tenía ninguna cuenta por cobrar a sus clientes.</li><li>En el año 2025 se compró mercadería por S/ 100 000. El 70 % de las compras se realizaron al contado. De las compras al crédito al 31 de diciembre de 2025, solo se pagó el 80 %.</li><li>Los fletes y seguros sobre compras ascendieron a S/ 8 000 y fueron pagados al contado durante el 2025.</li><li>El 1 de octubre del 2025 se recibió un préstamo del Banco del Norte por S/ 72 000. Este préstamo se debe pagar en 18 cuotas mensuales a partir del 1 de noviembre del 2025. Los intereses mensuales fueron de S/ 450. La cuota y el interés mensual del préstamo se pagaron correctamente a partir del 1 de noviembre del año 2025 al término de cada mes.</li><li>Larissa S.A.C. registró gastos por sueldos del año 2025 por S/ 68 000. Al 31 de diciembre del 2025 permanece pendiente de pago S/ 8 000 del gasto referido.</li><li>El gasto de depreciación anual de los activos fijos fue de S/ 20 000.</li><li>Se registraron gastos anuales por servicios de luz, agua y teléfono por el importe de S/ 15 000. Al 31 de diciembre del 2025 permaneció pendiente de pago S/ 2 500 de estos gastos.</li><li>Durante el año 2025 la empresa pagó S/ 48 000 por un seguro por 2 años.</li><li>Larissa S.A.C. compró un local comercial por S/ 350 000. Se pagó una cuota inicial del 40 % el 08 de enero del 2025; el saldo restante se pagará a partir de 31 de enero del 2026.</li><li>A finales del año 2025, Larissa S.A.C. vendió el 40 % del total de acciones de inversión de largo plazo. La totalidad de las acciones estaban valorizadas en S/ 150 000. El efectivo se recibió el último día del año 2025.</li><li>La última semana del año 2025 los accionistas realizaron un aporte de capital en efectivo por la suma de S/ 800 000.</li><li>El saldo de la cuenta Efectivo al 01 de enero del 2025 fue de S/ 750 000.</li></ul>
Se pide: elaborar el estado de flujos de efectivo por el año 2025 (6 puntos).'''
sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">Vendió 2 000 pares a S/ 250. ''' + u('ma', 'Otorgó descuentos por pronto pago por S/ 5 000') + '. ' + u('ve', 'No tenía ninguna cuenta por cobrar') + ' al cierre (todo se cobró). Compró S/ 100 000: ' + u('ma', '70 % al contado') + '; del crédito ' + u('ma', 'solo se pagó el 80 %') + ' y ' + u('na', 'el 20 % queda por pagar') + '. ' + u('ma', 'Fletes y seguros pagados') + ' S/ 8 000. ' + u('ve', 'Se recibió un préstamo') + ' de S/ 72 000 en 18 cuotas; ' + u('ma', 'la cuota y el interés se pagaron desde noviembre') + '. Sueldos S/ 68 000, ' + u('na', 'pendiente S/ 8 000') + '. ' + u('mo', 'Depreciación S/ 20 000') + '. LAT S/ 15 000, ' + u('na', 'pendiente S/ 2 500') + '. ' + u('ma', 'Pagó S/ 48 000 por un seguro por 2 años') + '. Local de S/ 350 000: ' + u('ma', 'cuota inicial del 40 %') + ', ' + u('na', 'el saldo se paga desde 2026') + '. ' + u('ve', 'Vendió el 40 % de las acciones de largo plazo') + ' (valían S/ 150 000). ' + u('ve', 'Aporte de capital en efectivo') + ''' S/ 800 000. Efectivo al 01.01.2025: S/ 750 000.</div>
''' + paso(2, 'Cobro por ventas') + '''
      <p>Como al cierre no queda nada por cobrar, se cobró todo lo vendido menos el descuento por pronto pago concedido (el cliente pagó de menos a cambio de pagar rápido):</p>
      ''' + m('2\\,000\\times250-5\\,000=500\\,000-5\\,000=495\\,000') + '''
''' + paso(3, 'Pagos de operación') + '''
      ''' + m('\\text{Compras al contado}=70\\%\\times100\\,000=70\\,000') + '''
      ''' + m('\\text{Compras al crédito pagadas}=80\\%\\times30\\,000=24\\,000') + '''
      ''' + m('\\text{Sueldos}=68\\,000-8\\,000=60\\,000\\qquad\\text{LAT}=15\\,000-2\\,500=12\\,500') + '''
      <p>Fletes y seguros sobre compras (S/ 8 000) y el seguro de 2 años (S/ 48 000, pagado entero aunque en el ER solo vaya una parte): los dos son pagos de operación. La depreciación no va.</p>
      ''' + m('495\\,000-70\\,000-24\\,000-8\\,000-60\\,000-12\\,500-48\\,000=272\\,500') + '''
''' + paso(4, 'Inversión') + '''
      ''' + m('\\text{Local}=-40\\%\\times350\\,000=-140\\,000\\qquad\\text{Acciones}=40\\%\\times150\\,000=60\\,000') + '''
      ''' + m('-140\\,000+60\\,000=-80\\,000') + '''
''' + paso(5, 'Financiamiento') + '''
      <p>Cada cuota es \\(72\\,000\\div18=4\\,000\\). Se pagaron las de noviembre y diciembre, con sus intereses de S/ 450 cada mes (criterio del curso: los intereses pagados van en financiamiento).</p>
      ''' + m('72\\,000-2(4\\,000)-2(450)+800\\,000=72\\,000-8\\,000-900+800\\,000=863\\,100') + '''
''' + paso(6, 'El estado') + '\n' + t + '''
      ''' + m('750\\,000+272\\,500-80\\,000+863\\,100=1\\,805\\,600')
A.append(sl('sl-efe-1', '1', 'Larissa S.A.C.: zapatos, préstamo y un local', 3, 'PC2 2026-1 · Preg. 2', 't-efe-devengado t-efe-criterios t-efe-directo', enun, sol,
            'Operación S/ 272 500, inversión (S/ 80 000), financiamiento S/ 863 100; aumento neto S/ 1 055 600 y saldo final S/ 1 805 600 (igual al solucionario oficial).'))

# ================= 2026-0 =================
A.append('\n  <h2 class="ex-group" id="grp-flujo-g260">Ciclo 2026-0</h2>\n  <p class="grp-note">PC2 del verano 2026 (venía con solucionario en Excel).</p>')
t, fin, s = efe('Rotdham S.A.C.', 'del 01.01.2026 al 31.12.2026', 300000, [
    ('Actividades de operación', [('Cobro a clientes', 400000), ('Pago a proveedores', -125000), ('Pago de tributos', -5000), ('Pago de luz, agua y teléfono', -24000)], 'Efectivo proveniente de actividades de operación'),
    ('Actividades de inversión', [('Compra de maquinaria (montacarga)', -40000)], 'Efectivo proveniente de actividades de inversión'),
    ('Actividades de financiamiento', [('Pago de intereses financieros', -12000)], 'Efectivo proveniente de actividades de financiamiento')],
    check=494000, check_label='Saldo final según el solucionario oficial')
assert s == [246000, -40000, -12000]
enun = '''La empresa Rotdham S.A.C. se dedica a la comercialización de abarrotes. Saldo final de efectivo al 31.12.25: S/ 300 000. Durante el ejercicio 2026:
<ul><li>Las ventas totales ascendieron a S/ 500 000. El 80 % se dieron al contado y lo restante quedó pendiente de cobro para el 2027.</li><li>Las compras totales de mercadería (abarrotes) ascendieron a S/ 125 000. Todas estas operaciones fueron al contado.</li><li>La depreciación mensual de activos fijos asciende a S/ 2 000 y la amortización mensual asciende a S/ 500.</li><li>SUNAT extendió una orden de pago de S/ 5 000 por tributos y la empresa desembolsó lo correspondiente.</li><li>Se compró un montacarga (maquinaria) por S/ 40 000 al contado.</li><li>Los pagos de suministros como luz, agua y teléfono se pagan al contado y el importe mensual es de S/ 2 000.</li><li>Se pagan intereses financieros mensuales por S/ 1 000.</li></ul>
Se solicita: elaborar el estado de flujos de efectivo al 31 de diciembre de 2026, debidamente clasificado (3 puntos).'''
sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">Ventas S/ 500 000: ''' + u('ve', 'el 80 % al contado') + ' y ' + u('az', 'lo restante quedó pendiente de cobro para el 2027') + '. Compras S/ 125 000, ' + u('ma', 'todas al contado') + '. ' + u('mo', 'La depreciación mensual') + ' S/ 2 000 y ' + u('mo', 'la amortización mensual') + ' S/ 500. ' + u('ma', 'La empresa desembolsó') + ' S/ 5 000 de tributos. ' + u('ma', 'Se compró un montacarga') + ' por S/ 40 000 ' + u('ma', 'al contado') + '. LAT ' + u('ma', 'se pagan al contado') + ': S/ 2 000 al mes. ' + u('ma', 'Se pagan intereses financieros') + ''' mensuales por S/ 1 000.</div>
''' + paso(2, 'Operación') + '''
      ''' + m('\\text{Cobro a clientes}=80\\%\\times500\\,000=400\\,000') + '''
      ''' + m('400\\,000-125\\,000-5\\,000-12(2\\,000)=246\\,000') + '''
      <p>Depreciación y amortización (\\(12\\times2\\,500=30\\,000\\)) son gastos del ER, pero no salen de la caja: no van. Los tributos sí van, en operación.</p>
''' + paso(3, 'Inversión y financiamiento') + '''
      <p>El montacarga es maquinaria (activo fijo): inversión, S/ 40 000. Los intereses: \\(12\\times1\\,000=12\\,000\\) en financiamiento, por criterio del curso.</p>
''' + paso(4, 'El estado') + '\n' + t
A.append(sl('sl-efe-2', '2', 'Rotdham S.A.C.: abarrotes', 2, 'PC2 2026-0 · Preg. 3', 't-efe-devengado t-efe-criterios', enun, sol,
            'Operación S/ 246 000, inversión (S/ 40 000), financiamiento (S/ 12 000); saldo final S/ 494 000.'))

ini = table(['Cuenta', '#Monto'], [['Efectivo', 48000], ['Cuentas por cobrar comerciales', 32000], ['Mercadería', 45000], ['Muebles y enseres', 60000], ['Depreciación acumulada muebles y enseres', -12000], ['Capital social', 120000], ['Resultados acumulados', '¿x?'], ['Total patrimonio neto', 173000]])
enun = '''La empresa NutriVida S.A. se dedica a la comercialización de barras energéticas artesanales e inició operaciones el 01 de enero de 2024. I. Saldos al 31/12/2024 (en soles):''' + ini + '''<p>II. Transacciones del ejercicio 2025:</p>
<ul><li>La empresa realizó ventas de mercadería por un total de S/ 280 000, de las cuales el 70 % fue al crédito y el 30 % al contado.</li><li>Los clientes cancelaron el 80 % del saldo de las cuentas por cobrar comerciales, considerando tanto el saldo inicial como las ventas realizadas al crédito.</li><li>La empresa efectuó compras de mercadería al contado por S/ 150 000, las cuales fueron pagadas en su totalidad durante el ejercicio. Asimismo, el costo de ventas incurrido por la empresa fue de S/ 165 000.</li><li>Los gastos operativos del año fueron: (i) sueldos del personal: S/ 4 000 mensuales, pagados cada fin de mes y (ii) luz, agua y teléfono: S/ 700 mensuales. Solo el gasto de LAT correspondiente a diciembre de 2025 no ha sido cancelado al cierre del ejercicio.</li><li>La empresa registra la depreciación anual de los muebles y enseres, con una vida útil de 5 años, método lineal, sin valor de rescate.</li><li>La empresa consideró pagar el impuesto a la renta el siguiente año. Además, se registró la reserva legal del periodo.</li></ul>
Se le solicita determinar los saldos finales al corte del 2025 de: resultado del ejercicio (1.5), reserva legal (1.5), <b>flujo de efectivo proveniente de actividades de operación (1.5)</b>, <b>efectivo (1.5)</b>, mercadería (1.5), cuentas por cobrar comerciales (1) y patrimonio neto (1). <i>Aquí se resuelven las dos partes de efectivo; al final están las demás cifras.</i>'''
sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">Ventas S/ 280 000: ''' + u('az', '70 % al crédito') + ' y ' + u('ve', '30 % al contado') + '. ' + u('ve', 'Los clientes cancelaron el 80 % del saldo') + ' de cuentas por cobrar, ' + u('az', 'considerando tanto el saldo inicial como las ventas al crédito') + '. ' + u('ma', 'Compras al contado') + ' S/ 150 000; ' + u('mo', 'costo de ventas') + ' S/ 165 000. Sueldos S/ 4 000 ' + u('ma', 'pagados cada fin de mes') + '; LAT S/ 700 al mes, ' + u('na', 'diciembre no cancelado') + '. ' + u('mo', 'Depreciación') + ' de los muebles. ' + u('na', 'El impuesto a la renta se paga el siguiente año') + '''.</div>
''' + paso(2, 'Cobros a clientes') + '''
      ''' + m('\\text{Contado}=30\\%\\times280\\,000=84\\,000') + '''
      ''' + m('\\text{Cuentas por cobrar}=32\\,000+70\\%\\times280\\,000=32\\,000+196\\,000=228\\,000') + '''
      ''' + m('\\text{Cobrado del crédito}=80\\%\\times228\\,000=182\\,400') + '''
      <p>Ojo: el 80 % se aplica a <b>todo</b> el saldo (inicial + ventas al crédito del año), como dice el enunciado.</p>
''' + paso(3, 'Pagos de operación') + '''
      ''' + m('\\text{Compras}=150\\,000\\qquad\\text{Sueldos}=12(4\\,000)=48\\,000\\qquad\\text{LAT}=11(700)=7\\,700') + '''
      <p>No van: el costo de ventas (ya se pagaron las compras), la depreciación ni el impuesto a la renta, que se pagará en 2026.</p>
''' + paso(4, 'Flujo de operación y efectivo final') + '''
      ''' + m('\\am{84\\,000+182\\,400-150\\,000-48\\,000-7\\,700=60\\,700}') + '''
      <p>No hay inversión ni financiamiento en el año (no se compró ni vendió activo fijo, no hubo préstamos, aportes ni dividendos):</p>
      ''' + m('\\am{\\text{Efectivo al }31.12.2025=48\\,000+60\\,700=108\\,700}') + '''
''' + paso(5, 'Las demás cifras (para comprobar)') + '''
      <ul><li>Resultados acumulados iniciales: \\(173\\,000-120\\,000=53\\,000\\).</li><li>Depreciación: \\(60\\,000\\div5=12\\,000\\). Utilidad antes de impuestos: ventas 280 000 − costo 165 000 − sueldos 48 000 − LAT 8 400 − depreciación 12 000 = 46 600.</li><li>IR: \\(29.5\\%\\times46\\,600=13\\,747\\); resultado del ejercicio: 32 853.</li><li>Reserva legal: \\(10\\%\\times32\\,853=3\\,285.30\\) (tope: 20 % de 120 000 = 24 000).</li><li>Mercadería: 45 000 + 150 000 − 165 000 = 30 000. Cuentas por cobrar: 228 000 − 182 400 = 45 600.</li><li>Patrimonio neto: 173 000 + 32 853 = 205 853.</li></ul>'''
A.append(sl('sl-efe-3', '3', 'NutriVida S.A.: efectivo sin hacer todo el EFE', 3, 'PC2 2026-0 · Preg. 4 (partes de efectivo)', 't-efe-devengado t-efe-directo t-er-niveles', enun, sol,
            'Flujo de operación S/ 60 700 y efectivo final S/ 108 700. Las demás: resultado S/ 32 853, reserva legal S/ 3 285.30, mercadería S/ 30 000, cuentas por cobrar S/ 45 600, patrimonio neto S/ 205 853 (iguales al solucionario).'))

# ================= 2025-2 =================
A.append('\n  <h2 class="ex-group" id="grp-flujo-g252">Ciclo 2025-2</h2>\n  <p class="grp-note">PC2 2025-2: un solo caso de 20 puntos con los cuatro estados (venía con solucionario en Excel). Aquí, la parte c).</p>')
t, fin, s = efe('Full Tennis S.A.', 'del 1° de enero al 31 de diciembre de 2024', 58880, [
    ('Actividades de operación', [('Cobros a clientes', 418020), ('Pago a proveedores', -110100), ('Pago de sueldos', -104000), ('Pago de impuestos', -11520), ('Pago de luz, agua y teléfono', -36000)], 'Efectivo proveniente de actividades de operación'),
    ('Actividades de inversión', [('Pago por compra de vehículo (70 %)', -84000)], 'Efectivo proveniente de actividades de inversión'),
    ('Actividades de financiamiento', [('Préstamo recibido', 120000), ('Pago de cuotas del préstamo', -7500)], 'Efectivo proveniente de actividades de financiamiento')],
    check=243780, check_label='Efectivo del ESF al 31.12.2024 (solucionario)')
assert s == [156400, -84000, 112500]
esf = table(['Activo', '#S/', 'Pasivo y patrimonio neto', '#S/'], [
    ['Efectivo', 58880, 'Tributos por pagar', 11520], ['Cuentas por cobrar comerciales', 65620, 'Sueldos por pagar', 16000], ['Mercaderías', 128000, 'Cuentas por pagar comerciales', 57600],
    ['Equipos', 125000, 'Capital social', 212500], ['Dep. acum. equipos', -17250, 'Reserva legal', 9062], ['', '', 'Resultados acumulados', 53568], ['<b>Total activo</b>', 360250, '<b>Total pasivo y patrimonio</b>', 360250]], sticky=True)
enun = '''La empresa «Full Tennis S.A.», comercializadora de artículos de tenis, se constituyó el 1° de diciembre de 2022. Durante el 2024 presenta las siguientes operaciones:
<ol><li>Las ventas en 2024 ascendieron a S/ 400 000. Estas ventas fueron en un 80 % al crédito y lo restante al contado.</li><li>Las compras de mercadería durante 2024 ascendieron a S/ 75 000 y el inventario final de mercadería en dicho periodo fue S/ 98 201. Todas las compras fueron al crédito.</li><li>La empresa cobró todas las cuentas por cobrar pendientes del año anterior (2023), con excepción de un cliente que mantiene facturas por S/ 15 600. La gerencia decidió provisionar la incobrabilidad de estas facturas por el monto total de S/ 15 600. La empresa al cierre del ejercicio 2024 ha cobrado el 90 % de sus ventas al crédito.</li><li>La empresa pagó todas sus cuentas por pagar comerciales pendientes del periodo 2023 y pagó el 70 % de las compras al crédito de 2024.</li><li>El impuesto a la renta del periodo 2023, ascendente a S/ 11 520, se pagó en marzo de 2024.</li><li>El 1° de agosto de 2024, la empresa solicitó un crédito bancario que recién fue desembolsado el 1° de octubre. El préstamo asciende a S/ 120 000 y se paga en cuotas mensuales durante 4 años, iniciando el 31 de octubre. Este préstamo devenga intereses por S/ 600 mensuales, que se pagan semestralmente.</li><li>El 01 de noviembre la empresa adquiere un camión de transporte por S/ 120 000, con vida útil de 8 años. La empresa pagó el 70 % al contado y el 30 % restante se pagará al tercer mes de la compra.</li><li>Durante 2024 los sueldos mensuales ascendieron a S/ 8 000, que se pagan al tercer día del mes siguiente. Asimismo, en 2024 se pagaron todos los sueldos pendientes del periodo anterior.</li><li>Los gastos mensuales de luz, agua y teléfono ascendieron a S/ 3 000 cada mes, que se pagaron (tal y como ocurrió durante 2023) durante la última semana de cada mes.</li><li>Los equipos fueron adquiridos el 1° de julio de 2022, con vida útil de 10 años y valor de rescate de S/ 10 000.</li><li>En junta general de accionistas se capitalizó utilidades por S/ 15 500.</li><li>Impuesto a la renta 29.5 %, reserva legal 10 %.</li><li>Se sabe que la utilidad neta del año 2024 es S/ 92 919.70.</li><li>El estado de situación financiera al 31 de diciembre de 2023 es:</li></ol>''' + esf + '''<p>Se solicita: a) estado de resultados (7.50 puntos); b) ECPN (3.50 puntos); <b>c) estado de flujos de efectivo del periodo 2024 (6.75 puntos)</b>; d) activo corriente, activo no corriente y pasivo no corriente (0.75 cada uno).</p>'''
sol = paso(1, 'Leer el enunciado (solo lo que mueve efectivo)') + '''
      <div class="lect">1) Ventas S/ 400 000: ''' + u('az', '80 % al crédito') + ' y ' + u('ve', 'lo restante al contado') + '. 2) ' + u('na', 'Todas las compras fueron al crédito') + '. 3) ' + u('ve', 'Cobró todas las cuentas por cobrar del año anterior') + ', ' + u('az', 'con excepción de un cliente con S/ 15 600') + '; ' + u('ve', 'ha cobrado el 90 % de sus ventas al crédito') + '. 4) ' + u('ma', 'Pagó todas sus cuentas por pagar de 2023') + ' y ' + u('ma', 'el 70 % de las compras al crédito de 2024') + '. 5) ' + u('ma', 'El IR de 2023 se pagó en marzo de 2024') + '. 6) ' + u('ve', 'Desembolsado el 1° de octubre') + ' S/ 120 000, ' + u('ma', 'cuotas mensuales durante 4 años desde el 31 de octubre') + '; intereses ' + u('na', 'que se pagan semestralmente') + '. 7) Camión: ' + u('ma', 'pagó el 70 % al contado') + ', ' + u('na', 'el 30 % al tercer mes') + '. 8) Sueldos ' + u('na', 'se pagan al tercer día del mes siguiente') + '; ' + u('ma', 'se pagaron los sueldos pendientes del periodo anterior') + '. 9) LAT ' + u('ma', 'pagados la última semana de cada mes') + '. 11) ' + u('mo', 'Capitalizó utilidades') + ''' (no es flujo).</div>
''' + paso(2, 'Cobros a clientes') + '''
      ''' + m('\\underbrace{65\\,620-15\\,600}_{\\text{cuentas de 2023}}+\\underbrace{20\\%\\times400\\,000}_{\\text{contado}}+\\underbrace{90\\%\\times320\\,000}_{\\text{crédito 2024}}=50\\,020+80\\,000+288\\,000=418\\,020') + '''
      <p>La provisión de S/ 15 600 es un gasto del ER: no se cobró ni se pagó nada.</p>
''' + paso(3, 'Pagos de operación') + '''
      ''' + m('\\text{Proveedores}=57\\,600+70\\%\\times75\\,000=57\\,600+52\\,500=110\\,100') + '''
      <p>Sueldos: se pagan el día 3 del mes siguiente, así que en 2024 se pagan los S/ 16 000 pendientes de 2023 y los sueldos de enero a noviembre de 2024 (el de diciembre se paga en enero de 2025):</p>
      ''' + m('\\text{Sueldos}=16\\,000+11\\times8\\,000=104\\,000\\qquad\\text{LAT}=12\\times3\\,000=36\\,000\\qquad\\text{IR 2023}=11\\,520') + '''
      ''' + m('418\\,020-110\\,100-104\\,000-11\\,520-36\\,000=156\\,400') + '''
''' + paso(4, 'Inversión') + '''
      ''' + m('\\text{Camión}=70\\%\\times120\\,000=84\\,000') + '''
      <p>El 30 % (S/ 36 000) se paga en 2025: es una cuenta por pagar diversa.</p>
''' + paso(5, 'Financiamiento') + '''
      <p>El préstamo entra el 1° de octubre (no el 1° de agosto, cuando se solicitó). Cuota: \\(120\\,000\\div48=2\\,500\\); vencen octubre, noviembre y diciembre: \\(3\\times2\\,500=7\\,500\\). Los intereses se pagan cada seis meses: el primer pago cae en 2025, así que en 2024 no hay pago de intereses (quedan S/ 1 800 por pagar).</p>
      ''' + m('120\\,000-7\\,500=112\\,500') + '''
''' + paso(6, 'El estado') + '\n' + t
A.append(sl('sl-efe-4', '4', 'Full Tennis S.A.: el EFE dentro del caso completo', 3, 'PC2 2025-2 · Preg. 1c', 't-efe-devengado t-efe-criterios t-int-mapa', enun, sol,
            'Operación S/ 156 400, inversión (S/ 84 000), financiamiento S/ 112 500; aumento neto S/ 184 900 y saldo final S/ 243 780, igual al efectivo del ESF del solucionario.'))

# ================= 2025-1 =================
A.append('\n  <h2 class="ex-group" id="grp-flujo-g251">Ciclo 2025-1</h2>\n  <p class="grp-note">PC2 2025-1: caso de 20 puntos con ESF, ER, EFE y ECPN (venía con solucionario en Excel). Aquí, la parte 2b.</p>')
t, fin, s = efe('Organa S.A.C.', 'del 01.01.2024 al 31.12.2024', 166625, [
    ('Actividades de operación', [('Cobro por ventas al contado', 62000), ('Pago de fletes sobre compras', -1000), ('Cobro de cuentas por cobrar', 148800), ('Pago de cuentas por pagar', -32000), ('Pago de alquileres por adelantado', -48000), ('Pago de sueldos', -81000), ('Pago de luz, agua y teléfono', -6600)], 'Total actividades de operación'),
    ('Actividades de inversión', [('Pago por compra de terreno', -450000)], 'Total actividades de inversión'),
    ('Actividades de financiamiento', [('Cobro por préstamo', 600000), ('Pago de cuota del préstamo', -10000), ('Pago de intereses', -2000)], 'Total actividades de financiamiento')],
    check=346825, check_label='Efectivo del ESF al 31.12.2024 (solucionario)')
assert s == [42200, -450000, 588000]
esf = table(['Partida', '#S/', 'Partida', '#S/'], [
    ['Efectivo', 166625, 'Cuentas por pagar comerciales', 50000], ['Cuentas por cobrar comerciales', 54000, 'Dividendos por pagar', 12000], ['Mercadería', 58000, 'Capital social', 154000],
    ['Terrenos', 40000, 'Reserva legal', 20000], ['Tributos por pagar', 13625, 'Resultados acumulados', 30000], ['Sueldos por pagar', 39000, '', '']], sticky=True)
enun = '''La empresa Organa S.A.C. se dedica a la comercialización de jugos naturales embotellados e inició operaciones el 01 de junio de 2023. Registros enero – diciembre 2024:
<ol><li>Saldos finales al 31/12/2023:''' + esf + '''</li><li>El 15 de febrero se vende mercadería por S/ 310 000: 80 % al crédito y 20 % al contado.</li><li>El 21 de febrero la empresa adquiere al crédito mercadería por S/ 40 000. Además, se pagan al contado los fletes y seguros por S/ 1 000.</li><li>El 23 de febrero el cliente de la venta del 15 de febrero cancela el 60 % del monto que adeudaba.</li><li>El 25 de febrero la empresa cancela el 80 % de la deuda contraída en la compra del día 21 de febrero.</li><li>El 1 de agosto se paga por el alquiler de un inmueble S/ 48 000. Este pago le da derecho a usar el local por 2 años.</li><li>El 1 de septiembre se adquirieron a crédito muebles y enseres valorizados en S/ 60 000.</li><li>El 1 de noviembre se recibe un préstamo por S/ 600 000 a 5 años. Se paga todos los primeros de cada mes junto a los intereses de S/ 2 000 mensuales (a partir del 01 de diciembre de 2024). Con el dinero recibido la empresa adquirió un terreno al contado por S/ 450 000.</li></ol>
Información adicional: a) gastos operativos 2024: sueldos S/ 3 500 mensuales y luz, agua y teléfono S/ 600 mensuales; todos los sueldos fueron pagados oportunamente, incluyendo el saldo inicial a enero 2024; los recibos de LAT de diciembre 2024 no han sido cancelados. b) Costo de ventas 2024: S/ 75 500. c) Muebles y enseres: vida útil de 5 años. d) Estimación de cobranza dudosa: 5 % del saldo final de cuentas por cobrar. e) Impuesto a la renta 29.5 %, se cancelará el 28 de marzo de 2025; calcule también la reserva legal.
<p>Se pide: 1) cinco partidas del ESF al 31.12.2024 (5 puntos); 2) ER (5.36 puntos), <b>EFE (7.50 puntos)</b> y ECPN (2.14 puntos).</p>'''
sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">2) ''' + u('az', '80 % al crédito') + ' y ' + u('ve', '20 % al contado') + '. 3) ' + u('na', 'Al crédito mercadería por S/ 40 000') + '; ' + u('ma', 'se pagan al contado los fletes y seguros') + '. 4) ' + u('ve', 'El cliente cancela el 60 %') + '. 5) ' + u('ma', 'La empresa cancela el 80 %') + ' de la deuda. 6) ' + u('ma', 'Se paga por el alquiler S/ 48 000') + ' (2 años). 7) ' + u('na', 'A crédito muebles y enseres') + '. 8) ' + u('ve', 'Se recibe un préstamo por S/ 600 000') + ', ' + u('ma', 'cuota e intereses desde el 01 de diciembre') + '; ' + u('ma', 'terreno al contado S/ 450 000') + '. a) ' + u('ma', 'Sueldos pagados, incluyendo el saldo inicial') + '; ' + u('na', 'LAT de diciembre no cancelado') + '. ' + u('mo', 'Costo de ventas, depreciación, cobranza dudosa') + ' e ' + u('na', 'IR que se paga en 2025') + ''': no son flujo.</div>
''' + paso(2, 'Operación') + '''
      ''' + m('\\text{Contado}=20\\%\\times310\\,000=62\\,000\\qquad\\text{Cobro del crédito}=60\\%\\times248\\,000=148\\,800') + '''
      ''' + m('\\text{Proveedores}=80\\%\\times40\\,000=32\\,000\\qquad\\text{Fletes}=1\\,000') + '''
      ''' + m('\\text{Sueldos}=39\\,000+12\\times3\\,500=81\\,000\\qquad\\text{LAT}=11\\times600=6\\,600') + '''
      <p>El alquiler de 2 años se paga entero (S/ 48 000) aunque en el ER solo vayan 5 meses (S/ 10 000). Los tributos por pagar iniciales y los dividendos por pagar no se pagaron en 2024: no van.</p>
      ''' + m('62\\,000-1\\,000+148\\,800-32\\,000-48\\,000-81\\,000-6\\,600=42\\,200') + '''
''' + paso(3, 'Inversión y financiamiento') + '''
      <p>Los muebles se compraron al crédito: no son flujo. El terreno sí (S/ 450 000). El préstamo se paga en \\(5\\times12=60\\) cuotas de \\(600\\,000\\div60=10\\,000\\); el 1 de diciembre se pagan la primera cuota y S/ 2 000 de intereses.</p>
      ''' + m('600\\,000-10\\,000-2\\,000=588\\,000') + '''
''' + paso(4, 'El estado') + '\n' + t
A.append(sl('sl-efe-5', '5', 'Organa S.A.C.: jugos, alquiler adelantado y terreno', 3, 'PC2 2025-1 · Preg. 2b', 't-efe-devengado t-efe-criterios', enun, sol,
            'Operación S/ 42 200, inversión (S/ 450 000), financiamiento S/ 588 000; aumento neto S/ 180 200 y saldo final S/ 346 825 (igual al solucionario).'))

# ================= 2025-0 =================
A.append('\n  <h2 class="ex-group" id="grp-flujo-g250">Ciclo 2025-0</h2>\n  <p class="grp-note">Examen parcial del verano 2025: 16 preguntas de opción múltiple (venía con hoja de respuestas).</p>')
A.append(sl('sl-efe-6', '6', 'El estado que no usa el devengado', 1, 'Parcial 2025-0 · Preg. 5', 't-efe-actividades t-efe-indirecto',
 'Estado financiero que se caracteriza por no ser elaborado sobre la base del devengado: a) Estado de situación financiera. b) Estado de cambios en el patrimonio neto. c) Estado de flujos de efectivo. d) Estado de resultados.',
 paso(1, 'Qué significa «devengado»') + '''
      <p>Devengado: los ingresos y gastos se registran cuando se ganan o se consumen, aunque no se cobren ni se paguen. El ESF, el ER y el ECPN se arman así (por eso hay cuentas por cobrar, sueldos por pagar o seguros pagados por adelantado).</p>
''' + paso(2, 'El que solo mira la caja') + '''
      <p>El EFE solo registra lo que <b>entró o salió</b> de efectivo: es «base de caja».</p>''',
 'c) Estado de flujos de efectivo.'))
A.append(sl('sl-efe-7', '7', 'CHUTYZIR S.A.C.: préstamo, seguro y alquiler en enero', 2, 'Parcial 2025-0 · Preg. 7', 't-efe-devengado t-er-devengado t-efe-criterios',
 '''La empresa «CHUTYZIR S.A.C.» comercializa cinturones. Algunas de sus operaciones en 2025:
<ul><li>01-Ene-25: negocia un préstamo por S/ 180 000 que es desembolsado el 1° de febrero. Se paga en 5 cuotas semestrales, a partir del 1° de junio. Devenga intereses por S/ 200 mensuales que se pagan a partir del 1° de octubre.</li><li>05-Ene-25: contrata y paga un seguro por S/ 12 000, vigente desde el 1° de febrero de dicho año, con vigencia de 6 meses.</li><li>05-Ene-25: alquila un local para un evento, pagando S/ 3 000. Este evento se realizó en marzo de dicho año.</li></ul>
La siguiente afirmación es <b>incorrecta</b>: a) El estado de resultados del mes de marzo incluye gastos de alquiler por S/ 1 000 y gastos de seguros por S/ 2 000. b) El estado de flujos de efectivo del mes de enero incluye pagos de alquileres por S/ 3 000 y pagos de seguros por S/ 12 000. c) El ESF al 31 de marzo muestra obligaciones financieras de corto plazo por S/ 72 000 y de largo plazo por S/ 108 000. d) El ESF al 31 de mayo muestra intereses por pagar por S/ 800 y seguros pagados por adelantado por S/ 4 000.''',
 paso(1, 'Leer el enunciado') + '''
      <div class="lect">Préstamo ''' + u('ve', 'desembolsado el 1° de febrero') + ', ' + u('na', '5 cuotas semestrales desde el 1° de junio') + '; intereses de S/ 200 al mes ' + u('na', 'que se pagan desde el 1° de octubre') + '. Seguro: ' + u('ma', 'contrata y paga S/ 12 000 el 5 de enero') + ', ' + u('az', 'vigente desde el 1° de febrero por 6 meses') + '. Local: ' + u('ma', 'pagando S/ 3 000 en enero') + ', ' + u('az', 'el evento se realizó en marzo') + '''.</div>
''' + paso(2, 'Revisar cada alternativa') + '''
      <ul><li><b>a)</b> El alquiler es de un evento que ocurre <b>todo en marzo</b>: el gasto de marzo es S/ 3 000, no S/ 1 000. El seguro sí: \\(12\\,000\\div6=2\\,000\\) al mes. <b>Incorrecta.</b></li><li><b>b)</b> En enero salieron S/ 3 000 y S/ 12 000 de la caja: el EFE de enero incluye los dos pagos completos, aunque el gasto sea de otros meses. Correcta.</li><li><b>c)</b> Cuota semestral \\(180\\,000\\div5=36\\,000\\). Al 31 de marzo vencen dentro de 12 meses las cuotas de junio y diciembre de 2025: corto plazo \\(2\\times36\\,000=72\\,000\\); largo plazo \\(108\\,000\\). Correcta.</li><li><b>d)</b> Al 31 de mayo devengaron intereses de febrero a mayo: \\(4\\times200=800\\), aún no pagados. Seguro: de 6 meses se consumieron 4 (febrero a mayo); quedan \\(2\\times2\\,000=4\\,000\\) por adelantado. Correcta.</li></ul>''',
 'a) es la incorrecta (el gasto de alquiler de marzo es S/ 3 000).'))

# ================= 2024 y 2023 =================
A.append('\n  <h2 class="ex-group" id="grp-flujo-gant">Ciclos 2024-2, 2024-0 y 2023-2</h2>\n  <p class="grp-note">PC2 2024-2 (con solucionario en Excel) y preguntas de opción múltiple de los parciales 2024-0 y 2023-2 (con hoja de respuestas) y la parte d) de la PC2 2023-2 (con solucionario en Excel; aunque es de 2023-2, sus fechas son de 2024 y 2025).</p>')
t, fin, s = efe('La Cuchareable S.A.', 'del 1° de enero al 31 de diciembre de 2023', 31800, [
    ('Actividades de operación', [('Cobro por ventas al contado', 52500), ('Cobro a clientes (crédito)', 208250), ('Pago de fletes y seguros de compras', -2300), ('Pago del impuesto a la renta 2022', -7200), ('Pago de alquiler por adelantado', -60000), ('Pago de sueldos', -92500), ('Pago de luz, agua y teléfono', -20000)], 'Efectivo proveniente de actividades de operación'),
    ('Actividades de inversión', [('Pago por compra de equipo (20 %)', -21000)], 'Efectivo proveniente de actividades de inversión'),
    ('Actividades de financiamiento', [('Pago del préstamo bancario', -30000), ('Pago de intereses', -4000)], 'Efectivo proveniente de actividades de financiamiento')],
    check=55550, check_label='Efectivo del ESF según el solucionario oficial')
assert s == [78750, -21000, -34000]
saldos = table(['Cuenta', '#S/', 'Cuenta', '#S/'], [
    ['Efectivo', 31800, 'Cuentas por pagar comerciales', 36000], ['Cuentas por cobrar comerciales', 45700, 'Préstamos bancarios CP', 30000], ['Mercadería', 80000, 'Sueldos por pagar', 10000],
    ['Equipos', 140000, 'Tributos por pagar', 7200], ['Depreciación acumulada de equipos', -1000, 'Capital social', 150000], ['', '', 'Reserva legal', 29000], ['', '', 'Resultados acumulados', 34300]], sticky=True)
enun = '''La empresa «La Cuchareable S.A.» comercializa cremas (huancaína, mayonesa, mostaza…) que adquiere de un proveedor local; inició operaciones en 2020. Saldos al 31 de diciembre de 2022:''' + saldos + '''<p>Movimientos de 2023:</p>
<ol><li>5 de enero: vendió mercadería por S/ 350 000; el 15 % fue recibido en efectivo y el 85 % a crédito.</li><li>12 de enero: adquirió mercaderías al crédito por S/ 55 000. Además, pagó S/ 2 300 al contado por transporte y seguros de esta compra.</li><li>20 de enero: el cliente de la venta del 5 de enero pagó el 70 % del saldo pendiente.</li><li>31 de marzo: se pagó el impuesto a la renta pendiente del periodo anterior.</li><li>10 de julio: pagó S/ 60 000 por el alquiler de un almacén por 4 años, que inicia el 1° de octubre de 2023.</li><li>01 de agosto: compra un equipo por S/ 105 000 (20 % al contado y 80 % a crédito), con valor de rescate de S/ 15 000.</li><li>25 de septiembre: pagó la totalidad del préstamo bancario y de los intereses totales generados, que ascendieron a S/ 4 000.</li></ol>
Información adicional: a) Los sueldos anuales ascendieron a S/ 100 000; al cierre queda pendiente de pago los sueldos de diciembre 2023 (S/ 17 500). b) Gastos mensuales de servicios: luz S/ 700, agua S/ 800, teléfono S/ 500; al cierre no se pagaron los recibos de noviembre y diciembre. c) Se sabe que el saldo final de «Efectivo» al 31/12/2023 es S/ 70 550. d) Equipos: vida útil de 10 años (equipo 1: 1-dic-22, costo 140 000, rescate 20 000; equipo 2: 1-ago-23, costo 105 000, rescate 15 000). e) Inventario final S/ 12 000. f) Impuesto a la renta 29.5 % (se pagará el siguiente año), reserva legal 10 %. g) Se capitalizaron utilidades por S/ 10 000 y se aprobó el reparto de dividendos por S/ 50 000 (se pagará el siguiente año).
<p>Se solicita: ESF (5 puntos), ER (5 puntos), ECPN (3 puntos), <b>EFE (5.5 puntos)</b> y los totales de activo y pasivo corriente y no corriente.</p>'''
sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">1) ''' + u('ve', 'El 15 % fue recibido en efectivo') + ', ' + u('az', 'el 85 % a crédito') + '. 2) ' + u('na', 'Al crédito S/ 55 000') + '; ' + u('ma', 'pagó S/ 2 300 al contado') + '. 3) ' + u('ve', 'Pagó el 70 % del saldo pendiente') + '. 4) ' + u('ma', 'Se pagó el impuesto a la renta pendiente') + '. 5) ' + u('ma', 'Pagó S/ 60 000 por el alquiler') + ' (4 años). 6) ' + u('ma', '20 % al contado') + ' y ' + u('na', '80 % a crédito') + '. 7) ' + u('ma', 'Pagó la totalidad del préstamo y de los intereses') + '. a) ' + u('na', 'Pendientes los sueldos de diciembre') + '. b) ' + u('na', 'No se pagaron noviembre y diciembre') + '. f) y g) ' + u('na', 'IR y dividendos se pagan el siguiente año') + '''.</div>
''' + paso(2, 'Operación') + '''
      ''' + m('\\text{Contado}=15\\%\\times350\\,000=52\\,500\\qquad\\text{Crédito cobrado}=70\\%\\times297\\,500=208\\,250') + '''
      <p>El solucionario paga también los S/ 10 000 de sueldos por pagar de 2022 (al cierre solo quedan los S/ 17 500 de diciembre de 2023):</p>
      ''' + m('\\text{Sueldos}=10\\,000+(100\\,000-17\\,500)=92\\,500\\qquad\\text{LAT}=10\\times(700+800+500)=20\\,000') + '''
      ''' + m('52\\,500+208\\,250-2\\,300-7\\,200-60\\,000-92\\,500-20\\,000=78\\,750') + '''
''' + paso(3, 'Inversión y financiamiento') + '''
      ''' + m('\\text{Equipo}=20\\%\\times105\\,000=21\\,000\\qquad\\text{Financiamiento}=-30\\,000-4\\,000=-34\\,000') + '''
''' + paso(4, 'El estado') + '\n' + t + '''
      <p>Con los datos del enunciado el saldo final es S/ 55 550, que es el efectivo que usa el solucionario en su ESF (y con el que cuadra: total activo = total pasivo y patrimonio = S/ 487 000).</p>'''
A.append(sl('sl-efe-8', '8', 'La Cuchareable S.A.: el dato del efectivo final no cuadra', 3, 'PC2 2024-2 · Preg. 4', 't-efe-devengado t-efe-criterios t-efe-directo', enun, sol,
            'Operación S/ 78 750, inversión (S/ 21 000), financiamiento (S/ 34 000); aumento neto S/ 23 750 y saldo final S/ 55 550.',
            err='<b>En el enunciado:</b> el dato c) dice que el efectivo final es S/ 70 550, pero con los movimientos da S/ 55 550 (diferencia de S/ 15 000), y el propio solucionario usa S/ 55 550. Si en el examen el saldo no te cuadra con un dato así, presenta el que sale de los movimientos y anótalo.'))

A.append(sl('sl-efe-9', '9', 'CHOCO SNACKS S.A.: compras y gastos que no son pagos', 2, 'Parcial 2024-0 · Preg. 7', 't-efe-devengado t-efe-criterios',
 'Se presenta información de «CHOCO SNACKS S.A.» al 31 de diciembre de 2023: cobro a clientes S/ 10 000; cobro por venta de maquinaria S/ 20 200; compra de mercadería S/ 3 400; gasto de intereses S/ 2 200; pago a proveedores S/ 4 600; pago de dividendos S/ 1 000; pago de impuestos S/ 650; préstamos recibidos S/ 18 500. Determine el flujo de efectivo de actividades de operación y el flujo de efectivo del periodo: a) S/ 8 150 y S/ 45 850. b) S/ 1 350 y S/ 39 050. c) S/ 8 150 y S/ 40 250. d) S/ 4 750 y S/ 42 450.',
 paso(1, 'Leer el enunciado') + '''
      <div class="lect">''' + u('ve', 'Cobro a clientes') + ' · ' + u('ve', 'Cobro por venta de maquinaria') + ' · ' + u('mo', 'Compra de mercadería') + ' · ' + u('mo', 'Gasto de intereses') + ' · ' + u('ma', 'Pago a proveedores') + ' · ' + u('ma', 'Pago de dividendos') + ' · ' + u('ma', 'Pago de impuestos') + ' · ' + u('ve', 'Préstamos recibidos') + '''</div>
      <p>La trampa está en dos palabras: «<b>compra</b> de mercadería» y «<b>gasto</b> de intereses» no dicen que se haya pagado. Lo que salió por las compras ya está en «pago a proveedores». Por eso no se cuentan.</p>
''' + paso(2, 'Operación') + '\n      ' + m('10\\,000-4\\,600-650=4\\,750') + '''
''' + paso(3, 'Flujo del periodo') + '\n      ' + m('\\underbrace{4\\,750}_{\\text{op.}}+\\underbrace{20\\,200}_{\\text{inv.}}+\\underbrace{18\\,500-1\\,000}_{\\text{fin.}}=42\\,450') + '''
      <p>Si se restan la compra y el gasto de intereses se obtiene la alternativa b), que es la trampa.</p>''',
 'd) S/ 4 750 y S/ 42 450.'))

A.append(sl('sl-efe-10', '10', 'Fuentes, inversión y financiamiento', 2, 'Parcial 2023-2 · Parte II, preg. 1', 't-efe-actividades t-efe-criterios',
 'Considerando los siguientes movimientos: cobro de clientes S/ 113 500; pago a proveedores S/ 48 500; pago de impuestos S/ 20 500; cobro por aumento de capital S/ 21 500; pago de intangibles S/ 18 500; aportes en mercadería S/ 28 500; pago por préstamo S/ 8 500; cobro por venta de vehículo S/ 13 500. Marque la afirmación correcta: a) El efectivo neto generado por las actividades de inversión y de financiamiento es S/ 26 500. b) La variación neta de efectivo (total) es S/ 81 000. c) El total de las fuentes de efectivo es S/ 148 500. d) El efectivo neto generado por las actividades de inversión y de financiamiento es S/ 16 500.',
 paso(1, 'Separar lo que no es flujo') + '''
      <p>Los aportes en mercadería no mueven efectivo: fuera.</p>
''' + paso(2, 'Cada actividad') + '\n      ' + m('\\text{Op.}=113\\,500-48\\,500-20\\,500=44\\,500\\qquad\\text{Inv.}=13\\,500-18\\,500=-5\\,000\\qquad\\text{Fin.}=21\\,500-8\\,500=13\\,000') + '''
''' + paso(3, 'Probar las alternativas') + '''
      <ul><li>a) y d): inversión + financiamiento \\(=-5\\,000+13\\,000=8\\,000\\). Falsas.</li><li>b): variación total \\(=44\\,500-5\\,000+13\\,000=52\\,500\\). Falsa.</li><li>c): fuentes (todo lo que entra) \\(=113\\,500+21\\,500+13\\,500=148\\,500\\). <b>Verdadera.</b></li></ul>
      <p>Si se suma el aporte en mercadería como fuente, salen 177 000: por eso hay que descartarlo primero.</p>''',
 'c) El total de las fuentes de efectivo es S/ 148 500.',
 err='<b>En el solucionario:</b> la hoja de cálculo pone S/ 36 000 como variación neta para revisar la alternativa b); lo correcto es S/ 52 500. La respuesta marcada (c) sí es correcta.'))

t, fin, s = efe('Compañía ABC', 'del 1 de enero al 30 de junio de 2025', 10000, [
    ('Actividades de operación', [('Cobro por ventas al contado', 100000), ('Cobro de cuentas por cobrar del semestre (con descuento)', 27000), ('Cobro de cuentas por cobrar del año anterior', 7000), ('Pago por compras al contado', -10000), ('Pago de fletes sobre compras', -5000), ('Pago de cuentas por pagar del año anterior', -13000), ('Pago de sueldos', -50000)], 'Total actividades de operación'),
    ('Actividades de inversión', [], 'Total actividades de inversión'),
    ('Actividades de financiamiento', [('Cobro por préstamo', 18000)], 'Total actividades de financiamiento')],
    check=84000, check_label='Saldo final según el solucionario oficial')
assert s == [56000, 0, 18000]
esf = table(['Activo', '#S/', 'Pasivo y patrimonio neto', '#S/'], [
    ['Efectivo', 10000, 'Cuentas por pagar comerciales', 19000], ['Cuentas por cobrar comerciales', 40000, 'Dividendos por pagar', 1000], ['Estimación para incobrables', -4000, 'Capital social', 70000],
    ['Mercaderías', 20000, 'Reserva legal', 12000], ['Alquiler pagado por adelantado', 9000, 'Resultados acumulados', 56000], ['Seguro pagado por adelantado', 22000, '', ''],
    ['Muebles y enseres', 60000, '', ''], ['Depreciación acumulada', -15000, '', ''], ['Vehículos', 24000, '', ''], ['Depreciación acumulada', -8000, '', ''], ['<b>Total activo</b>', 158000, '<b>Total pasivo y patrimonio</b>', 158000]], sticky=True)
enun = """La Compañía ABC comercializa equipos de cómputo. Se presenta su estado de situación financiera al 31 de diciembre de 2024:""" + esf + """<p>Información del primer semestre 2025 (resumen de lo que afecta al efectivo; las notas de alquiler, seguro y activo fijo solo afectan al ER):</p>
<ol><li>Las ventas del semestre ascendieron a S/ 150 000 (S/ 100 000 contado y S/ 50 000 crédito). De estas ventas al crédito, se cobraron S/ 30 000, otorgando un descuento por pronto pago del 10 %, recibiendo solo S/ 27 000. Además, se cobró S/ 7 000 de cuentas por cobrar comerciales del saldo al 31 de diciembre de 2024.</li><li>Las compras de mercadería del semestre ascendieron a S/ 50 000 (S/ 10 000 contado y S/ 40 000 crédito). Las compras al crédito aún no se han pagado al 30 de junio de 2025. Del saldo de cuentas por pagar comerciales al 31 de diciembre de 2024, se ha cancelado S/ 13 000.</li><li>Pago de fletes sobre compras por S/ 5 000.</li><li>El 01 de febrero de 2025 se recibió un préstamo por S/ 18 000, con un interés mensual de S/ 150; se cancelará junto con los intereses en dos cuotas: el 31 de mayo de 2026 y el 30 de noviembre de 2026.</li><li>Los sueldos mensuales ascienden a S/ 10 000; se cancelan el primer día del mes siguiente.</li><li>Estimación de cobranza dudosa: 10 % del saldo final de cuentas por cobrar. 7) Inventario final S/ 40 000. 8) IR 29.5 %, por pagar en marzo de 2026, y la reserva legal. 9) El 30 de junio de 2025 se capitalizan utilidades por S/ 17 000.</li></ol>
<p>Se solicita: ESF (5.60 puntos), ER (8 puntos), ECPN (2.40 puntos) y <b>EFE del 01 de enero al 30 de junio de 2025 (4 puntos)</b>.</p>"""
sol = paso(1, 'Leer el enunciado') + """
      <div class="lect">1) """ + u('ve', 'S/ 100 000 contado') + ' y ' + u('az', 'S/ 50 000 crédito') + '; ' + u('ve', 'recibiendo solo S/ 27 000') + '; ' + u('ve', 'se cobró S/ 7 000') + ' del saldo de 2024. 2) ' + u('ma', 'S/ 10 000 contado') + ', ' + u('na', 'las compras al crédito aún no se han pagado') + '; ' + u('ma', 'se ha cancelado S/ 13 000') + ' del saldo de 2024. 3) ' + u('ma', 'Pago de fletes S/ 5 000') + '. 4) ' + u('ve', 'Se recibió un préstamo por S/ 18 000') + ', ' + u('na', 'se cancela en 2026 con sus intereses') + '. 5) Sueldos ' + u('na', 'se cancelan el primer día del mes siguiente') + '. 8) y 9) ' + u('mo', 'IR por pagar y capitalización') + """: no son flujo.</div>
""" + paso(2, 'Cobros') + """
      <p>Por el descuento por pronto pago (10 % de 30 000 = 3 000), de los S/ 30 000 que se cancelaron solo entran S/ 27 000. El descuento es un gasto, no un cobro.</p>
      """ + m('100\\,000+27\\,000+7\\,000=134\\,000') + """
""" + paso(3, 'Pagos') + """
      <p>Proveedores: S/ 10 000 al contado y S/ 13 000 de la deuda de 2024 (el solucionario junta los fletes con las compras al contado: «pago por compras (neto)» S/ 15 000; el total es el mismo). Sueldos: el 1 de cada mes se paga el anterior; en el semestre se pagan enero a mayo, \\(5\\times10\\,000=50\\,000\\) (el de junio se paga el 1 de julio).</p>
      """ + m('134\\,000-10\\,000-5\\,000-13\\,000-50\\,000=56\\,000') + """
""" + paso(4, 'Inversión y financiamiento') + """
      <p>No hubo compras ni ventas de activo fijo: inversión 0. El préstamo entra completo; ni cuotas ni intereses se pagan en el semestre.</p>
""" + paso(5, 'El estado') + '\n' + t
A.append(sl('sl-efe-11', '11', 'Compañía ABC: un semestre con pronto pago', 2, 'PC2 2023-2 · Preg. d', 't-efe-devengado t-er-ventas t-efe-criterios', enun, sol,
            'Operación S/ 56 000, inversión S/ 0, financiamiento S/ 18 000; aumento neto S/ 74 000 y saldo final S/ 84 000 (igual al solucionario).'))

write('solucionarios', '\n\n'.join(A))
