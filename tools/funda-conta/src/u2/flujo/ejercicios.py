from lib import *

A = []
A.append('''  ''' + DIF + '''
  <div class="box"><p>Los ejercicios de flujo de efectivo de la Unidad 2: el caso práctico de la clase, el caso 3 de la práctica dirigida 3 y la pregunta 1 de la práctica dirigida 4. En cada uno, el primer paso es leer el enunciado marcando qué <b>mueve efectivo</b> y qué no.</p></div>
  <div class="box">
    <h3>Errores encontrados</h3>
    <div class="tbl"><table>
      <thead><tr><th>Ejercicio</th><th>El material dice</th><th>Lo correcto</th></tr></thead>
      <tbody>
        <tr><td>1</td><td>No trae solución (caso práctico de la presentación)</td><td>Saldo final S/ 9 500 (resuelto aquí)</td></tr>
        <tr><td>2</td><td>No trae solucionario; da el saldo final S/ 60 534</td><td>Cuadra: 25 500 + 35 034 = 60 534</td></tr>
        <tr><td>3</td><td>Solucionario sin errores de cifras (sus letras a, b, e, f… saltan porque omite los datos que no son flujo)</td><td>Saldo final S/ 1 663 250, igual al dato</td></tr>
      </tbody>
    </table></div>
  </div>
  <div class="jump" aria-label="Ir al ejercicio"><button class="warnc" data-go="efe1">1</button><button class="warnc" data-go="efe2">2</button><button data-go="efe3">3</button></div>
''')

# ---------- 1. CASH S.A. ----------
t1, fin1, s1 = efe('CASH S.A.', 'por el año 2024', 1000, [
    ('Actividades de operación', [('Cobro por ventas al contado', 13000), ('Pago a proveedores de mercadería', -2700), ('Pago de sueldos', -1500), ('Pago de luz y agua', -800)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra de maquinaria', -2000), ('Compra de acciones', -3000), ('Cobro por venta de activo fijo', 1000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de socios en efectivo', 5000), ('Préstamo recibido del banco', 2500), ('Pago de dividendos', -3000)], 'Flujo de efectivo de actividades de financiamiento')])
assert s1 == [8000, -4000, 4500] and fin1 == 9500
enun1 = '''A continuación se proporciona información del año 2024 de la empresa CASH S.A. Se le pide elaborar el estado de flujos de efectivo y determinar el saldo final.''' + table(['Concepto', '#S/'], [
    ['Saldo inicial de efectivo', 1000], ['Ventas al contado', 13000], ['Pago de sueldos', 1500], ['Compra de maquinaria', 2000], ['Aportes de socios', 5000], ['Pago de luz y agua', 800],
    ['Compra de acciones', 3000], ['Préstamo otorgado por el banco', 2500], ['Venta de activo fijo', 1000], ['Pago a proveedores por mercadería', 2700], ['Pago de dividendos', 3000]])
sol1 = paso(1, 'Leer el enunciado') + '''
      <div class="lect">''' + u('ve', 'Ventas al contado 13 000') + ' · ' + u('ma', 'Pago de sueldos 1 500') + ' · ' + u('ma', 'Compra de maquinaria 2 000') + ' · ' + u('ve', 'Aportes de socios 5 000') + ' · ' + u('ma', 'Pago de luz y agua 800') + ' · ' + u('ma', 'Compra de acciones 3 000') + ' · ' + u('ve', 'Préstamo otorgado por el banco 2 500') + ' · ' + u('ve', 'Venta de activo fijo 1 000') + ' · ' + u('ma', 'Pago a proveedores por mercadería 2 700') + ' · ' + u('ma', 'Pago de dividendos 3 000') + '''</div>
      <p>Aquí todo mueve efectivo: las ventas son <b>al contado</b> y todo lo demás dice «pago», «compra», «aporte», «préstamo» o «venta». Lo único que hay que decidir es la actividad.</p>
''' + paso(2, 'Clasificar cada movimiento') + '''
''' + table(['Movimiento', 'Actividad', 'Por qué'], [
    ['Ventas al contado', 'Operación', 'Es el giro: vender mercadería.'],
    ['Pago a proveedores, sueldos, luz y agua', 'Operación', 'Lo que cuesta funcionar día a día.'],
    ['Compra de maquinaria, compra de acciones', 'Inversión', 'Activos que la empresa conserva varios años.'],
    ['Venta de activo fijo', 'Inversión', 'Es la salida de un activo de largo plazo: entra su precio.'],
    ['Aporte de socios, préstamo del banco, pago de dividendos', 'Financiamiento', 'Es la relación con socios y bancos.']]) + '''
''' + paso(3, 'Sumar cada actividad') + '''
      ''' + m('\\text{Operación}=13\\,000-2\\,700-1\\,500-800=8\\,000') + '''
      ''' + m('\\text{Inversión}=-2\\,000-3\\,000+1\\,000=-4\\,000') + '''
      ''' + m('\\text{Financiamiento}=5\\,000+2\\,500-3\\,000=4\\,500') + '''
''' + paso(4, 'Armar el EFE') + '''
''' + t1 + '''
      <p>El aumento neto es \\(8\\,000-4\\,000+4\\,500=8\\,500\\); con el saldo inicial: \\(1\\,000+8\\,500=9\\,500\\).</p>'''
A.append(art('ej', 'efe1', '1', 'CASH S.A.: el caso práctico de la clase', 1, CHIP['warnc'], 't-efe-actividades t-efe-directo', enun1, sol1,
             'Flujos: operación S/ 8 000, inversión (S/ 4 000) y financiamiento S/ 4 500. Saldo final de efectivo S/ 9 500.', 'ex-efe1-1', 'Ver ejemplos similares →'))

# ---------- 2. A&Z (PD3 caso 3) ----------
t2, fin2, s2 = efe('A&amp;Z S.A.C.', 'por el periodo 2024', 25500, [
    ('Actividades de operación', [('Cobranza a clientes', 80000), ('Pago a proveedores', -50000), ('Pago de remuneraciones', -8000), ('Pago de tributos', -19966)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra al contado de intangibles', -10000), ('Cobro por venta de inversiones en valores de largo plazo', 4000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de capital en efectivo', 91500), ('Pago de préstamo bancario', -18000), ('Pago de dividendos', -34500)], 'Flujo de efectivo de actividades de financiamiento')],
    check=60534, check_label='Saldo de caja al cierre según el enunciado')
assert s2 == [2034, -6000, 39000]
enun2 = '''A continuación, se muestra la información de A&amp;Z S.A.C. respecto del periodo 2024 (expresado en soles):''' + table(['Concepto', '#S/', 'Concepto', '#S/'], [
    ['Pago a proveedores', 50000, 'Pago de tributos', 19966], ['Pago de remuneraciones', 8000, 'Aporte de capital en efectivo', 91500],
    ['Compra al contado de intangibles', 10000, 'Pago de préstamo bancario', 18000], ['Pago de dividendos', 34500, 'Cobros por venta de inversiones en valores de largo plazo', 4000],
    ['Cobranza a clientes', 80000, '', '']], sticky=True) + '''<p>Nos informan que el saldo de caja al inicio del ejercicio 2024 fue de S/ 25 500 y al cierre de diciembre 2024 asciende a S/ 60 534. Nos solicitan elaborar el estado de flujos de efectivo por el periodo 2024.</p>'''
sol2 = paso(1, 'Leer el enunciado') + '''
      <div class="lect">''' + u('ma', 'Pago a proveedores 50 000') + ' · ' + u('ma', 'Pago de tributos 19 966') + ' · ' + u('ma', 'Pago de remuneraciones 8 000') + ' · ' + u('ve', 'Aporte de capital en efectivo 91 500') + ' · ' + u('ma', 'Compra al contado de intangibles 10 000') + ' · ' + u('ma', 'Pago de préstamo bancario 18 000') + ' · ' + u('ma', 'Pago de dividendos 34 500') + ' · ' + u('ve', 'Cobros por venta de inversiones en valores de largo plazo 4 000') + ' · ' + u('ve', 'Cobranza a clientes 80 000') + '''. Saldo de caja al inicio S/ 25 500 y <span class="u u-az">al cierre S/ 60 534</span>.</div>
      <p>Todos los datos ya vienen como cobros o pagos: no hay nada devengado que separar. El saldo final que da el enunciado sirve para comprobar.</p>
''' + paso(2, 'Operación: el giro del negocio') + '''
      <p>Cobranza a clientes, pago a proveedores, remuneraciones y <b>tributos</b> (criterio del curso: los tributos van en operación).</p>
      ''' + m('80\\,000-50\\,000-8\\,000-19\\,966=2\\,034') + '''
''' + paso(3, 'Inversión: activos de largo plazo') + '''
      <p>Los intangibles (por ejemplo, un software) son activos de largo plazo; las inversiones en valores de <b>largo plazo</b> también.</p>
      ''' + m('-10\\,000+4\\,000=-6\\,000') + '''
''' + paso(4, 'Financiamiento: socios y bancos') + '''
      ''' + m('91\\,500-18\\,000-34\\,500=39\\,000') + '''
''' + paso(5, 'Armar el EFE y comprobar') + '''
''' + t2 + '''
      ''' + m('25\\,500+(2\\,034-6\\,000+39\\,000)=25\\,500+35\\,034=60\\,534') + '''
      <p>Coincide con el saldo al cierre que da el enunciado: no falta ningún movimiento.</p>'''
A.append(art('ej', 'efe2', '2', 'A&amp;Z S.A.C.: flujos ya clasificables', 1, CHIP['warnc'], 't-efe-actividades t-efe-directo t-efe-criterios', enun2, sol2,
             'Operación S/ 2 034, inversión (S/ 6 000), financiamiento S/ 39 000; aumento neto S/ 35 034 y saldo final S/ 60 534, igual al dato.', 'ex-efe2-1', 'Ver ejemplos similares →'))

# ---------- 3. TERRACAN (PD4 P1) ----------
t3, fin3, s3 = efe('TERRACAN S.A.', 'por el periodo terminado el 31 de diciembre de 2024', 20000, [
    ('Actividades de operación', [('Cobranza a clientes (ventas al contado)', 1550000), ('Pago a proveedores', -1060000), ('Pago de sueldos y salarios', -80000), ('Pago de alquileres', -62500), ('Pago de luz, agua y teléfono', -30000)], 'Aumento de efectivo por actividades de operación'),
    ('Actividades de inversión', [('Pago del 50 % de la compra de muebles y enseres', -564250)], 'Disminución de efectivo por actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de capital en efectivo', 700000), ('Préstamo bancario recibido', 1190000)], 'Aumento de efectivo por actividades de financiamiento')],
    check=1663250, check_label='Saldo de efectivo al 31.12.2024 según el enunciado')
assert s3 == [317500, -564250, 1890000]
enun3 = '''TERRACAN S.A. es una empresa comercializadora de productos naturales de la selva peruana que inició sus operaciones el 1 de enero del 2024 con efectivo por S/ 20 000. Se sabe que al 31 de diciembre de 2024 el saldo de efectivo asciende a S/ 1 663 250. A continuación, se informa las transacciones que realizó la empresa durante el año 2024:
<ol type="a"><li>Ventas al contado por S/ 1 550 000.</li><li>Compra de mercaderías al contado por S/ 1 060 000.</li><li>El costo de ventas fue S/ 1 060 000.</li><li>En junta general de accionistas del 28 de noviembre del 2024 se aprobó el pago de dividendos y se cancelaron los primeros días de enero del 2025 por S/ 70 000.</li><li>Se pagó sueldos y salarios por S/ 80 000.</li><li>Se pagó los gastos de alquiler del año por S/ 62 500.</li><li>El gasto de depreciación del ejercicio fue de S/ 48 000.</li><li>Se pagó gastos de luz, agua y teléfono por S/ 30 000.</li><li>Se recibió a cierre de año un aporte en efectivo de accionistas por S/ 700 000.</li><li>La empresa recibió un préstamo bancario por S/ 1 190 000.</li><li>Se compró muebles y enseres por S/ 1 128 500, pagándose el 50 % a la fecha de la compra. El saldo se pagaría en enero de 2025.</li></ol>
Se solicita elaborar el estado de flujos de efectivo al 31.12.2024.'''
sol3 = paso(1, 'Leer el enunciado') + '''
      <div class="lect">a) ''' + u('ve', 'Ventas al contado') + ''' por S/ 1 550 000. b) ''' + u('ma', 'Compra de mercaderías al contado') + ''' por S/ 1 060 000. c) ''' + u('mo', 'El costo de ventas') + ''' fue S/ 1 060 000. d) Se aprobó el pago de dividendos y ''' + u('na', 'se cancelaron los primeros días de enero del 2025') + ''' por S/ 70 000. e) ''' + u('ma', 'Se pagó sueldos') + ''' por S/ 80 000. f) ''' + u('ma', 'Se pagó los gastos de alquiler') + ''' por S/ 62 500. g) ''' + u('mo', 'El gasto de depreciación') + ''' fue de S/ 48 000. h) ''' + u('ma', 'Se pagó gastos de luz, agua y teléfono') + ''' por S/ 30 000. i) ''' + u('ve', 'Se recibió un aporte en efectivo') + ''' por S/ 700 000. j) ''' + u('ve', 'La empresa recibió un préstamo bancario') + ''' por S/ 1 190 000. k) Se compró muebles y enseres por S/ 1 128 500, ''' + u('ma', 'pagándose el 50 %') + ''' a la fecha de la compra. ''' + u('na', 'El saldo se pagaría en enero de 2025') + '''.</div>
      <p>Tres datos son trampas porque <b>no mueven efectivo en 2024</b>:</p>
      <ul><li><b>c) Costo de ventas</b>: es el costo de la mercadería que salió del almacén (ER). El efectivo ya salió en b) al pagar la compra; ponerlo otra vez sería contar dos veces.</li><li><b>d) Dividendos</b>: se aprobaron en 2024, pero se pagan en enero de 2025. Al 31.12.2024 son un pasivo (dividendos por pagar).</li><li><b>g) Depreciación</b>: es un gasto que reparte el costo del activo; no sale dinero.</li></ul>
''' + paso(2, 'Operación') + '''
      ''' + m('1\\,550\\,000-1\\,060\\,000-80\\,000-62\\,500-30\\,000=317\\,500') + '''
''' + paso(3, 'Inversión: solo la parte pagada del activo fijo') + '''
      ''' + m('50\\%\\times1\\,128\\,500=564\\,250') + '''
      <p>El otro 50 % (S/ 564 250) se pagará en 2025: hoy es una cuenta por pagar diversa, no un flujo.</p>
''' + paso(4, 'Financiamiento') + '''
      ''' + m('700\\,000+1\\,190\\,000=1\\,890\\,000') + '''
''' + paso(5, 'Armar el EFE y comprobar con el saldo final') + '''
''' + t3 + '''
      ''' + m('20\\,000+317\\,500-564\\,250+1\\,890\\,000=1\\,663\\,250')
A.append(art('ej', 'efe3', '3', 'TERRACAN S.A.: lo que no es flujo', 2, CHIP['ok'], 't-efe-devengado t-efe-criterios t-efe-directo', enun3, sol3,
             'Operación S/ 317 500, inversión (S/ 564 250), financiamiento S/ 1 890 000; aumento neto S/ 1 643 250 y saldo final S/ 1 663 250. No van el costo de ventas, la depreciación ni los dividendos que se pagan en 2025.', 'ex-efe3-1', 'Ver ejemplos similares →'))

write('ejercicios', '\n\n'.join(A))
