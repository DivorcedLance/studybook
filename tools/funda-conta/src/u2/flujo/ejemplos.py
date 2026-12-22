from lib import *

A = []
A.append('  ' + DIF + '''
  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay dos ejemplos por cada ejercicio (por ejemplo, 2.1 y 2.2 se parecen al ejercicio 2), con cifras nuevas que cuadran.</p></div>
  <div class="jump" aria-label="Ir a los ejemplos del ejercicio"><button data-go="grp-flujo-teo">Teoría</button><button data-go="ex-efe1-1">1</button><button data-go="ex-efe2-1">2</button><button data-go="ex-efe3-1">3</button></div>

  <h2 class="ex-group" id="grp-flujo-teo">Ejemplos de la teoría</h2>''')

def ex_teo(id, num, title, d, teo, enun, sol, resp):
    return art('ej ex ex-teo', id, num, title, d, '', teo, enun, sol, resp, teo.split()[0], 'Ver la teoría ↑')

def ex(id, num, title, d, teo, enun, sol, resp, ej):
    return art('ej ex', id, num, title, d, '', teo, enun, sol, resp, 'efe%d' % ej, 'Parecido al ejercicio %d ↑' % ej)

# T1 actividades
A.append(ex_teo('ex-t-efe-actividades', 'T1', 'Clasificar ocho movimientos', 1, 't-efe-actividades',
 'Clasifique cada movimiento de Comercial Ríos S.A.C. en operación, inversión o financiamiento, o indique que no es flujo de efectivo: (1) cobro a clientes; (2) pago de sueldos; (3) compra al contado de un camión de reparto; (4) préstamo recibido del banco; (5) pago de dividendos; (6) cobro por la venta de acciones de largo plazo; (7) pago del impuesto a la renta del año anterior; (8) aporte de un socio con una máquina.',
 paso(1, 'Preguntar primero si pasó dinero por la caja') + '''
      <p>Los siete primeros mueven efectivo. El (8) no: el socio entrega una máquina, no dinero.</p>
''' + paso(2, 'Decidir la actividad') + '\n' + table(['Movimiento', 'Actividad', 'Por qué'], [
  ['1. Cobro a clientes', 'Operación', 'Viene de vender mercadería: es el giro.'],
  ['2. Pago de sueldos', 'Operación', 'Es un costo de funcionar.'],
  ['3. Compra del camión', 'Inversión', 'El camión se usará varios años: es activo fijo.'],
  ['4. Préstamo recibido', 'Financiamiento', 'El dinero viene de un banco.'],
  ['5. Pago de dividendos', 'Financiamiento', 'Es dinero que vuelve a los socios.'],
  ['6. Venta de acciones de largo plazo', 'Inversión', 'Sale una inversión de largo plazo: entra su precio.'],
  ['7. Pago del impuesto a la renta', 'Operación', 'Criterio del curso: los tributos van en operación.'],
  ['8. Aporte con una máquina', 'No es flujo', 'Aumenta el capital (ECPN) y el activo fijo, pero no entra efectivo.']]),
 'Operación: 1, 2 y 7. Inversión: 3 y 6. Financiamiento: 4 y 5. No es flujo: 8.'))

# T2 directo
t, fin, s = efe('Librería Pacífico S.A.C.', 'por el año 2026', 4000, [
    ('Actividades de operación', [('Cobro a clientes', 30000), ('Pago a proveedores', -12000), ('Pago de sueldos', -6000)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra de equipo de cómputo', -9000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Préstamo recibido', 5000), ('Pago de intereses', -400)], 'Flujo de efectivo de actividades de financiamiento')])
assert s == [12000, -9000, 4600] and fin == 11600
A.append(ex_teo('ex-t-efe-directo', 'T2', 'Un EFE completo y corto', 1, 't-efe-directo',
 'Librería Pacífico S.A.C. empezó 2026 con S/ 4 000 en caja. En el año cobró S/ 30 000 a clientes, pagó S/ 12 000 a proveedores y S/ 6 000 de sueldos, compró al contado equipo de cómputo por S/ 9 000, recibió un préstamo de S/ 5 000 y pagó S/ 400 de intereses. Elabore el EFE.',
 paso(1, 'Clasificar') + '''
      <p>Cobro a clientes, proveedores y sueldos: operación. Equipo: inversión. Préstamo e <b>intereses</b>: financiamiento (criterio del curso).</p>
''' + paso(2, 'Sumar y armar el estado') + '\n      ' + m('\\text{Op.}=30\\,000-12\\,000-6\\,000=12\\,000\\qquad\\text{Inv.}=-9\\,000\\qquad\\text{Fin.}=5\\,000-400=4\\,600') + '\n' + t + '''
      ''' + m('4\\,000+12\\,000-9\\,000+4\\,600=11\\,600'),
 'Aumento neto S/ 7 600; saldo final de efectivo S/ 11 600.'))

# T3 devengado
A.append(ex_teo('ex-t-efe-devengado', 'T3', 'Del devengado al efectivo', 2, 't-efe-devengado t-er-devengado',
 'Andina Hogar S.A.C. tiene en 2026: ventas por S/ 80 000 (60 % al contado; del crédito se cobró el 75 % en el año); cuentas por cobrar al 01.01.2026 por S/ 10 000, que se cobraron completas; sueldos de S/ 3 000 mensuales que se pagan el primer día del mes siguiente (al 01.01.2026 había sueldos por pagar de S/ 2 500); depreciación de S/ 5 000; y un seguro por dos años pagado el 1 de julio por S/ 6 000. Calcule cada cifra en el ER y en el EFE.',
 paso(1, 'Leer el enunciado') + '''
      <div class="lect">Ventas por S/ 80 000 (''' + u('ve', '60 % al contado') + '''; del crédito ''' + u('ve', 'se cobró el 75 %') + ''' y ''' + u('az', 'el 25 % sigue por cobrar') + '''); ''' + u('ve', 'cuentas por cobrar al 01.01.2026 por S/ 10 000, que se cobraron') + '''; sueldos de S/ 3 000 mensuales ''' + u('na', 'que se pagan el primer día del mes siguiente') + ''' (''' + u('ma', 'sueldos por pagar de S/ 2 500') + ''' del año anterior); ''' + u('mo', 'depreciación de S/ 5 000') + '''; un seguro por dos años ''' + u('ma', 'pagado el 1 de julio por S/ 6 000') + '''.</div>
''' + paso(2, 'Cobro a clientes') + '''
      ''' + m('\\underbrace{60\\%\\times80\\,000}_{48\\,000}+\\underbrace{75\\%\\times32\\,000}_{24\\,000}+\\underbrace{10\\,000}_{\\text{saldo inicial}}=82\\,000') + '''
      <p>En el ER las ventas son S/ 80 000: todo lo vendido en 2026, cobrado o no.</p>
''' + paso(3, 'Pago de sueldos') + '''
      <p>En 2026 se pagan el sueldo de diciembre de 2025 (S/ 2 500, el pendiente) y los sueldos de enero a noviembre de 2026. El de diciembre de 2026 se paga el 1 de enero de 2027.</p>
      ''' + m('2\\,500+11\\times3\\,000=35\\,500\\qquad\\text{(gasto en el ER: }12\\times3\\,000=36\\,000)') + '''
''' + paso(4, 'Depreciación y seguro') + '''
      <p>La depreciación no se paga: 0 en el EFE, S/ 5 000 en el ER. El seguro se paga entero el 1 de julio (S/ 6 000 en el EFE), pero en el ER solo va lo consumido de julio a diciembre: \\(6\\,000\\times\\frac{6}{24}=1\\,500\\).</p>
''' + table(['Concepto', '#En el ER', '#En el EFE'], [['Ventas / cobro a clientes', 80000, 82000], ['Sueldos', 36000, 35500], ['Depreciación', 5000, 0], ['Seguro', 1500, 6000]]),
 'Cobro a clientes S/ 82 000 (ventas S/ 80 000); pago de sueldos S/ 35 500 (gasto S/ 36 000); depreciación: nada en el EFE; seguro: S/ 6 000 pagados (gasto S/ 1 500).'))

# T4 criterios
t, fin, s = efe('Transportes Costa S.A.', 'por el año 2026 (solo inversión y financiamiento)', 0, [
    ('Actividades de inversión', [('Cobro por la venta de una máquina', 26000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Préstamo recibido', 60000), ('Pago de 3 cuotas del préstamo', -6000), ('Pago de intereses', -900), ('Pago de dividendos', -12000)], 'Flujo de efectivo de actividades de financiamiento')])
assert s == [26000, 41100]
t = '\n'.join(l for l in t.split('\n') if 'neta de efectivo' not in l and 'Saldo inicial' not in l and 'Saldo final' not in l)
A.append(ex_teo('ex-t-efe-criterios', 'T4', 'Venta con ganancia, dividendos y préstamo', 2, 't-efe-criterios t-pn-dividendos t-pn-aportes',
 'En 2026, Transportes Costa S.A.: vendió al contado una máquina que costó S/ 50 000 y tenía depreciación acumulada de S/ 30 000 en S/ 26 000; declaró dividendos por S/ 20 000 y pagó S/ 12 000; recibió un préstamo de S/ 60 000, pagó 3 cuotas de S/ 2 000 y S/ 900 de intereses; pagó S/ 4 500 de tributos; y un socio aportó un terreno valorizado en S/ 40 000. ¿Qué va en el EFE y en qué actividad?',
 paso(1, 'La venta de la máquina') + '''
      <p>Valor en libros: \\(50\\,000-30\\,000=20\\,000\\). Ganancia en el ER: \\(26\\,000-20\\,000=6\\,000\\) (parte operativa del ER). En el EFE va el <b>efectivo cobrado</b>, S/ 26 000, en inversión. La ganancia de S/ 6 000 no se pone.</p>
''' + paso(2, 'Dividendos, préstamo, tributos y aporte') + '''
      <ul><li>Dividendos: solo los S/ 12 000 pagados, en financiamiento. Los S/ 8 000 restantes son dividendos por pagar (pasivo).</li><li>Préstamo: entra S/ 60 000; salen \\(3\\times2\\,000=6\\,000\\) de cuotas y S/ 900 de intereses: todo en financiamiento.</li><li>Tributos pagados (S/ 4 500): operación.</li><li>Aporte con terreno: no es flujo; aparece en el ECPN como aumento de capital.</li></ul>
''' + paso(3, 'Las partes del EFE que se piden') + '\n' + t,
 'Inversión S/ 26 000 (no la ganancia de S/ 6 000); financiamiento 60 000 − 6 000 − 900 − 12 000 = S/ 41 100; tributos (S/ 4 500) en operación; el aporte con terreno no es flujo.'))

# T5 indirecto
A.append(ex_teo('ex-t-efe-indirecto', 'T5', 'El mismo flujo de operación por los dos métodos', 2, 't-efe-indirecto t-efe-devengado',
 'Pyme Sur S.A.C. tuvo en 2026 (sin impuesto, para simplificar): ventas S/ 100 000, costo de ventas S/ 50 000 (compró exactamente S/ 50 000, el inventario no cambió), sueldos S/ 24 000 y depreciación S/ 5 000. En el año, las cuentas por cobrar aumentaron S/ 8 000, las cuentas por pagar comerciales aumentaron S/ 3 000 y los sueldos por pagar aumentaron S/ 1 000. Halle el flujo de operación por el método indirecto y compruébelo con el directo.',
 paso(1, 'Utilidad neta') + '\n      ' + m('100\\,000-50\\,000-24\\,000-5\\,000=21\\,000') + '''
''' + paso(2, 'Método indirecto') + '\n      ' + m('21\\,000+\\underbrace{5\\,000}_{\\text{deprec.}}-\\underbrace{8\\,000}_{\\Delta\\text{CxC}}+\\underbrace{3\\,000}_{\\Delta\\text{CxP}}+\\underbrace{1\\,000}_{\\Delta\\text{sueldos por pagar}}=22\\,000') + '''
      <p>Se suma la depreciación porque se restó en la utilidad sin que saliera dinero. Se resta el aumento de cuentas por cobrar porque esa parte de las ventas no se cobró. Se suman los aumentos de pasivos porque son gastos que aún no se pagan.</p>
''' + paso(3, 'Comprobar con el método directo') + '\n      ' + m('\\underbrace{100\\,000-8\\,000}_{\\text{cobros}}-\\underbrace{(50\\,000-3\\,000)}_{\\text{proveedores}}-\\underbrace{(24\\,000-1\\,000)}_{\\text{sueldos}}=92\\,000-47\\,000-23\\,000=22\\,000'),
 'Flujo de operación S/ 22 000 por los dos métodos (la utilidad neta es S/ 21 000).'))

# ---- Ejercicio 1 ----
A.append('\n  <h2 class="ex-group" id="grp-flujo-e1">Parecidos al ejercicio 1</h2>')
t, fin, s = efe('Lumen S.A.', 'por el año 2026', 2000, [
    ('Actividades de operación', [('Cobro por ventas al contado', 18000), ('Pago a proveedores', -5600), ('Pago de sueldos', -2500), ('Pago de luz y agua', -900)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra de equipo', -4000), ('Compra de acciones de largo plazo', -2000), ('Cobro por venta de activo fijo', 1500)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de socios en efectivo', 6000), ('Préstamo bancario recibido', 3000), ('Pago de dividendos', -2000)], 'Flujo de efectivo de actividades de financiamiento')])
assert s == [9000, -4500, 7000] and fin == 13500
A.append(ex('ex-efe1-1', '1.1', 'Lumen S.A.', 1, 't-efe-actividades t-efe-directo',
 'Lumen S.A. empezó 2026 con S/ 2 000 en caja. Movimientos del año: ventas al contado S/ 18 000; pago de sueldos S/ 2 500; compra de equipo S/ 4 000; aporte de socios S/ 6 000; pago de luz y agua S/ 900; compra de acciones de largo plazo S/ 2 000; préstamo bancario S/ 3 000; venta de activo fijo S/ 1 500; pago a proveedores S/ 5 600; pago de dividendos S/ 2 000. Elabore el EFE.',
 paso(1, 'Clasificar') + '''
      <p>Operación: ventas al contado, proveedores, sueldos, luz y agua. Inversión: equipo, acciones de largo plazo, venta de activo fijo. Financiamiento: aporte, préstamo, dividendos.</p>
''' + paso(2, 'Sumar') + '\n      ' + m('\\text{Op.}=18\\,000-5\\,600-2\\,500-900=9\\,000') + '\n      ' + m('\\text{Inv.}=-4\\,000-2\\,000+1\\,500=-4\\,500\\qquad\\text{Fin.}=6\\,000+3\\,000-2\\,000=7\\,000') + '\n' + paso(3, 'El estado') + '\n' + t,
 'Aumento neto S/ 11 500; saldo final S/ 13 500.', 1))
t, fin, s = efe('Nexo S.A.C.', 'por el año 2026', 5000, [
    ('Actividades de operación', [('Cobro a clientes', 26000), ('Pago a proveedores', -9400), ('Pago de sueldos', -4800), ('Pago de tributos', -1300)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Cobro por la venta de un vehículo', 6500), ('Compra de terreno', -10000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Préstamo recibido', 8000), ('Pago de intereses', -600), ('Pago de dividendos', -1500)], 'Flujo de efectivo de actividades de financiamiento')])
assert s == [10500, -3500, 5900] and fin == 17900
A.append(ex('ex-efe1-2', '1.2', 'Nexo S.A.C.: con una venta de vehículo', 2, 't-efe-actividades t-efe-criterios',
 'Nexo S.A.C. tenía S/ 5 000 al 01.01.2026. En el año: cobró S/ 26 000 a clientes; pagó S/ 9 400 a proveedores, S/ 4 800 de sueldos y S/ 1 300 de tributos; vendió al contado en S/ 6 500 un vehículo que costó S/ 12 000 y tenía S/ 7 000 de depreciación acumulada; compró un terreno por S/ 10 000; recibió un préstamo de S/ 8 000; pagó S/ 600 de intereses y S/ 1 500 de dividendos. Elabore el EFE.',
 paso(1, 'La trampa: la venta del vehículo') + '''
      <p>El vehículo vale en libros \\(12\\,000-7\\,000=5\\,000\\) y se vende en 6 500: hay una ganancia de S/ 1 500 que va al ER. En el EFE va lo cobrado, <b>S/ 6 500</b>, en inversión.</p>
''' + paso(2, 'Sumar') + '\n      ' + m('\\text{Op.}=26\\,000-9\\,400-4\\,800-1\\,300=10\\,500\\qquad\\text{Inv.}=6\\,500-10\\,000=-3\\,500') + '\n      ' + m('\\text{Fin.}=8\\,000-600-1\\,500=5\\,900') + '\n' + paso(3, 'El estado') + '\n' + t,
 'Operación S/ 10 500, inversión (S/ 3 500), financiamiento S/ 5 900; saldo final S/ 17 900.', 1))

# ---- Ejercicio 2 ----
A.append('\n  <h2 class="ex-group" id="grp-flujo-e2">Parecidos al ejercicio 2</h2>')
t, fin, s = efe('Andes Café S.A.C.', 'por el periodo 2026', 18000, [
    ('Actividades de operación', [('Cobranza a clientes', 95000), ('Pago a proveedores', -52000), ('Pago de remuneraciones', -14000), ('Pago de tributos', -6500)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra al contado de software', -8000), ('Cobro por venta de terreno', 30000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de capital en efectivo', 20000), ('Pago de préstamo bancario', -12000), ('Pago de dividendos', -9000)], 'Flujo de efectivo de actividades de financiamiento')],
    check=61500, check_label='Saldo de caja al cierre según el enunciado')
assert s == [22500, 22000, -1000]
A.append(ex('ex-efe2-1', '2.1', 'Andes Café S.A.C.', 1, 't-efe-actividades t-efe-directo',
 'Andes Café S.A.C. tenía S/ 18 000 en caja al inicio de 2026 y S/ 61 500 al cierre. Movimientos del año: cobranza a clientes S/ 95 000; pago a proveedores S/ 52 000; pago de remuneraciones S/ 14 000; pago de tributos S/ 6 500; compra al contado de software S/ 8 000; cobro por venta de terreno S/ 30 000; aporte de capital en efectivo S/ 20 000; pago de préstamo bancario S/ 12 000; pago de dividendos S/ 9 000. Elabore el EFE y compruebe el saldo final.',
 paso(1, 'Sumar por actividad') + '\n      ' + m('\\text{Op.}=95\\,000-52\\,000-14\\,000-6\\,500=22\\,500') + '\n      ' + m('\\text{Inv.}=-8\\,000+30\\,000=22\\,000\\qquad\\text{Fin.}=20\\,000-12\\,000-9\\,000=-1\\,000') + '''
      <p>Aquí el flujo de inversión es positivo porque la venta del terreno trajo más dinero que la compra del software, y el de financiamiento es negativo porque se devolvió más a bancos y socios de lo que entró.</p>
''' + paso(2, 'El estado y la comprobación') + '\n' + t,
 'Aumento neto S/ 43 500; saldo final S/ 61 500, igual al dato.', 2))
t, fin, s = efe('Brisa Textil S.A.C.', 'por el periodo 2026', 9200, [
    ('Actividades de operación', [('Cobranza a clientes', 64000), ('Pago a proveedores', -38500), ('Pago de remuneraciones', -11000), ('Pago de tributos', -3200)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra de máquina al contado', -16000), ('Cobro por venta de inversiones de largo plazo', 7500)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Préstamo bancario recibido', 25000), ('Pago de intereses', -1800)], 'Flujo de efectivo de actividades de financiamiento')],
    check=35200, check_label='Saldo de caja al cierre según el enunciado')
assert s == [11300, -8500, 23200]
A.append(ex('ex-efe2-2', '2.2', 'Brisa Textil S.A.C.: dos datos que no son flujo', 2, 't-efe-criterios t-pn-aportes',
 'Brisa Textil S.A.C. tenía S/ 9 200 al inicio de 2026 y S/ 35 200 al cierre. Datos del año: cobranza a clientes S/ 64 000; pago a proveedores S/ 38 500; pago de remuneraciones S/ 11 000; pago de tributos S/ 3 200; compra de máquina al contado S/ 16 000; cobro por venta de inversiones de largo plazo S/ 7 500; préstamo bancario recibido S/ 25 000; pago de intereses S/ 1 800; aporte de capital en mercadería S/ 15 000; dividendos declarados que se pagarán en 2027 S/ 5 000. Elabore el EFE.',
 paso(1, 'Leer el enunciado') + '''
      <div class="lect">… ''' + u('ve', 'préstamo bancario recibido S/ 25 000') + '; ' + u('ma', 'pago de intereses S/ 1 800') + '; ' + u('mo', 'aporte de capital en mercadería S/ 15 000') + '; ' + u('na', 'dividendos declarados que se pagarán en 2027 S/ 5 000') + '''.</div>
      <p>El aporte en mercadería y los dividendos por pagar <b>no</b> mueven efectivo: se quedan fuera del EFE (sí aparecen en el ECPN).</p>
''' + paso(2, 'Sumar') + '\n      ' + m('\\text{Op.}=64\\,000-38\\,500-11\\,000-3\\,200=11\\,300\\qquad\\text{Inv.}=-16\\,000+7\\,500=-8\\,500') + '\n      ' + m('\\text{Fin.}=25\\,000-1\\,800=23\\,200') + '\n' + paso(3, 'El estado') + '\n' + t + '''
      <p>Si hubieras sumado el aporte en mercadería o restado los dividendos declarados, el saldo final no daría S/ 35 200: el dato del enunciado te avisa del error.</p>''',
 'Aumento neto S/ 26 000; saldo final S/ 35 200, igual al dato.', 2))

# ---- Ejercicio 3 ----
A.append('\n  <h2 class="ex-group" id="grp-flujo-e3">Parecidos al ejercicio 3</h2>')
t, fin, s = efe('Selva Viva S.A.', 'por el periodo terminado el 31 de diciembre de 2026', 15000, [
    ('Actividades de operación', [('Cobranza a clientes (ventas al contado)', 840000), ('Pago a proveedores', -520000), ('Pago de sueldos', -96000), ('Pago de alquileres', -36000), ('Pago de luz, agua y teléfono', -18000)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Pago del 40 % de la compra de vehículos', -96000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de capital en efectivo', 150000), ('Préstamo bancario recibido', 300000)], 'Flujo de efectivo de actividades de financiamiento')])
assert s == [170000, -96000, 450000] and fin == 539000
A.append(ex('ex-efe3-1', '3.1', 'Selva Viva S.A.', 2, 't-efe-devengado t-efe-criterios',
 'Selva Viva S.A. inició 2026 con S/ 15 000. En el año: ventas al contado S/ 840 000; compras de mercadería al contado S/ 520 000; costo de ventas S/ 500 000; sueldos pagados S/ 96 000; alquileres pagados S/ 36 000; depreciación S/ 22 000; luz, agua y teléfono pagados S/ 18 000; aporte en efectivo de accionistas S/ 150 000; préstamo bancario S/ 300 000; compra de vehículos por S/ 240 000, pagando el 40 % y el resto en 2027; dividendos aprobados en diciembre por S/ 40 000, que se pagan en enero de 2027. Elabore el EFE.',
 paso(1, 'Descartar lo que no es flujo') + '''
      <p>Fuera: el costo de ventas (ya se contó el pago de las compras), la depreciación y los dividendos que se pagan en 2027. El vehículo entra solo por lo pagado: \\(40\\%\\times240\\,000=96\\,000\\).</p>
''' + paso(2, 'Sumar') + '\n      ' + m('\\text{Op.}=840\\,000-520\\,000-96\\,000-36\\,000-18\\,000=170\\,000') + '\n      ' + m('\\text{Inv.}=-96\\,000\\qquad\\text{Fin.}=150\\,000+300\\,000=450\\,000') + '\n' + paso(3, 'El estado') + '\n' + t,
 'Operación S/ 170 000, inversión (S/ 96 000), financiamiento S/ 450 000; saldo final S/ 539 000.', 3))
t, fin, s = efe('Kallpa Natural S.A.C.', 'por el año 2026', 32000, [
    ('Actividades de operación', [('Cobro a clientes', 540000), ('Pago a proveedores', -342000), ('Pago de sueldos', -66000)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra de muebles al contado', -90000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Préstamo recibido', 120000), ('Pago de 4 cuotas del préstamo', -20000), ('Pago de intereses', -2400), ('Pago de dividendos', -18000)], 'Flujo de efectivo de actividades de financiamiento')])
assert s == [132000, -90000, 79600] and fin == 153600
A.append(ex('ex-efe3-2', '3.2', 'Kallpa Natural S.A.C.: con porcentajes', 3, 't-efe-devengado t-efe-criterios',
 'Kallpa Natural S.A.C. inició 2026 con S/ 32 000. Datos del año: ventas por S/ 600 000, 75 % al contado y 25 % al crédito, del que se cobró el 60 %; compras de mercadería por S/ 380 000, 80 % al contado, y del crédito se pagó la mitad; sueldos devengados S/ 72 000, de los que se pagaron S/ 66 000; depreciación S/ 15 000; préstamo recibido S/ 120 000, del que se pagaron 4 cuotas de S/ 5 000 y S/ 2 400 de intereses; compra de muebles al contado S/ 90 000; dividendos declarados S/ 30 000, pagados S/ 18 000. Elabore el EFE.',
 paso(1, 'Leer el enunciado') + '''
      <div class="lect">Ventas por S/ 600 000, ''' + u('ve', '75 % al contado') + ' y 25 % al crédito, del que ' + u('ve', 'se cobró el 60 %') + '; compras por S/ 380 000, ' + u('ma', '80 % al contado') + ', y del crédito ' + u('ma', 'se pagó la mitad') + '; sueldos devengados S/ 72 000, ' + u('ma', 'se pagaron S/ 66 000') + '; ' + u('mo', 'depreciación S/ 15 000') + '; ' + u('ve', 'préstamo recibido S/ 120 000') + ', ' + u('ma', '4 cuotas de S/ 5 000') + ' y ' + u('ma', 'S/ 2 400 de intereses') + '; ' + u('ma', 'compra de muebles al contado S/ 90 000') + '; dividendos declarados S/ 30 000, ' + u('ma', 'pagados S/ 18 000') + '''.</div>
''' + paso(2, 'Cobros y pagos de operación') + '\n      ' + m('\\text{Cobros}=75\\%(600\\,000)+60\\%\\,[25\\%(600\\,000)]=450\\,000+90\\,000=540\\,000') + '\n      ' + m('\\text{Proveedores}=80\\%(380\\,000)+50\\%\\,[20\\%(380\\,000)]=304\\,000+38\\,000=342\\,000') + '''
      <p>Sueldos: los S/ 66 000 pagados (los S/ 6 000 restantes son sueldos por pagar). Depreciación: no va.</p>
''' + paso(3, 'Inversión y financiamiento') + '\n      ' + m('\\text{Fin.}=120\\,000-4(5\\,000)-2\\,400-18\\,000=79\\,600') + '\n' + paso(4, 'El estado') + '\n' + t,
 'Operación S/ 132 000, inversión (S/ 90 000), financiamiento S/ 79 600; saldo final S/ 153 600.', 3))

write('ejemplos', '\n\n'.join(A))
