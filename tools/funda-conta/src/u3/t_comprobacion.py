"""Tema 3 · Mayor y balance de comprobación (abreviatura bc)."""
from lib import *

NOTE = 'En las cuentas T, el número entre paréntesis es el asiento. En el balance, cada cuenta va con el color de su elemento.'


def teoria():
    s = '  ' + LEGEND % NOTE + '\n  <!-- video:comprobacion -->\n'
    s += box_teo('t-bc-mayor', 't-az', '1. El libro mayor: del diario a las cuentas T', '''
    <p>El <b>libro mayor</b> agrupa todas las cuentas y muestra, en cada una, sus movimientos y su saldo. Se arma <b>pasando</b> el diario: cada línea de cada asiento se copia en la cuenta T de su cuenta, <b>del mismo lado</b> (lo que estaba en el debe del asiento va al debe de la T), con el número de asiento entre paréntesis.</p>''' +
        mayor([A('1', '', [('Efectivo', 20000)], [('Capital social', 20000)]), A('2', '', [('Compras', 8000)], [('Efectivo', 8000)]),
               A('3', '', [('Cuentas por cobrar comerciales', 12000)], [('Ventas', 12000)]), A('4', '', [('Efectivo', 12000)], [('Cuentas por cobrar comerciales', 12000)])]),
        ['Haz una T por cada cuenta que aparece en el diario (incluida la reapertura).', 'Recorre los asientos en orden y copia cada monto en su T, del mismo lado, con el número de asiento.',
         'Suma el debe y el haber de cada T.', 'Calcula el saldo: lado mayor menos lado menor.'],
        ['Se pasa al mayor <b>todo</b> el diario: también el asiento de reapertura. Los saldos iniciales son el primer movimiento de cada T.',
         'Una cuenta que aparece en varios asientos tiene una sola T. No hagas una T por asiento.',
         'Si la cuenta entra y sale por lo mismo (Cuentas por cobrar de una venta al contado), su T queda con saldo cero, pero igual aparece en el mayor y en el balance de sumas.'], 'ex-t-bc-mayor')

    s += box_teo('t-bc-saldos', 't-na', '2. Saldos deudores y acreedores', '''
    <p>Si en una cuenta suma más el debe, su saldo es <b>deudor</b>; si suma más el haber, es <b>acreedor</b>. Cada elemento tiene un <b>saldo normal</b>, el del lado por el que aumenta:</p>
    <div class="tbl"><table><thead><tr><th>Saldo normal deudor</th><th>Saldo normal acreedor</th></tr></thead><tbody>
    <tr><td class="c-act">Activo (Act): Efectivo, Cuentas por cobrar, Mercadería…</td><td class="c-act">Act-: Depreciación acumulada, Estimación de cobranza dudosa</td></tr>
    <tr><td class="c-gas">Gasto (Gas)</td><td class="c-pas">Pasivo (Pas)</td></tr>
    <tr><td class="c-ccv">CCV: Compras, Fletes sobre compras</td><td class="c-pn">Patrimonio (Pn)</td></tr>
    <tr><td class="c-ing">Ing-: Devoluciones y rebajas sobre ventas</td><td class="c-ing">Ingreso (Ing)</td></tr>
    <tr><td></td><td class="c-ccv">CCV que resta: Devoluciones y rebajas sobre compras, Pronto pago obtenido</td></tr></tbody></table></div>''',
        ['Suma cada lado de la T.', 'Resta el menor del mayor.', 'Escribe el saldo en la columna del lado que ganó: deudor o acreedor.', 'Compara con el saldo normal de su elemento.'],
        ['Un saldo <b>anormal</b> (Efectivo acreedor, Capital deudor, Cuentas por pagar deudor) casi siempre es un error de registro: búscalo antes de seguir.',
         'Saldo cero no es saldo anormal: la cuenta se canceló (por ejemplo, Terrenos después de venderlo, o Cuentas por cobrar diversas ya cobradas).',
         'En el sistema periódico, Mercadería queda con su saldo inicial todo el año (más donaciones o pérdidas): no se actualiza con las compras ni con las ventas.'], 'ex-t-bc-saldos')

    s += box_teo('t-bc-balance', 't-mo', '3. El balance de comprobación de sumas y saldos', '''
    <p>Es una <b>hoja de trabajo</b> que muestra todas las cuentas del mayor con las <b>sumas</b> de su debe y su haber y con su <b>saldo</b>, antes de los ajustes. Sirve para comprobar que el paso del diario al mayor está bien. Tiene dos igualdades:</p>
    <div class="math">\\[\\sum\\text{sumas del debe}=\\sum\\text{sumas del haber}=\\text{total del libro diario}\\]</div>
    <div class="math">\\[\\sum\\text{saldos deudores}=\\sum\\text{saldos acreedores}\\]</div>''' + bc([
        A('1', '', [('Efectivo', 20000)], [('Capital social', 20000)]), A('2', '', [('Compras', 8000)], [('Efectivo', 8000)]),
        A('3', '', [('Cuentas por cobrar comerciales', 12000)], [('Ventas', 12000)]), A('4', '', [('Efectivo', 12000)], [('Cuentas por cobrar comerciales', 12000)])],
        'Ejemplo', 'fin de mes', ck='teo'),
        ['Escribe todas las cuentas del mayor (en el orden de la plantilla si te la dan).', 'Copia la suma del debe y la del haber de cada cuenta (balance de sumas).',
         'Calcula cada saldo y ponlo en la columna deudor o acreedor (balance de saldos).', 'Suma las cuatro columnas y comprueba las dos igualdades.'],
        ['La suma del debe del balance de sumas es <b>igual al total del libro diario</b>: si el diario suma 791&nbsp;050, el balance de sumas también.',
         'Las cuentas con saldo cero también van en el balance de sumas (con sus sumas iguales) y en el de saldos con «—».',
         'En la PC3 2026-1 cada cuenta del balance valía 0.40 puntos (7.20 en total); si la cifra estaba mal por arrastrar un error del diario, se daba la mitad.',
         'Si el balance cuadra, no prueba que todo esté bien: ver la parte 4.'], 'ex-t-bc-balance')

    s += box_teo('t-bc-errores', 't-ma', '4. Cómo detectar errores', '''
    <div class="tbl"><table><thead><tr><th>El balance <b>sí</b> detecta (no cuadra)</th><th>El balance <b>no</b> detecta (cuadra igual)</th></tr></thead><tbody>
    <tr><td>Un asiento que no cuadra (debe ≠ haber)</td><td>Un asiento omitido por completo</td></tr>
    <tr><td>Un monto pasado al mayor solo en un lado, o en el lado equivocado</td><td>Un asiento registrado dos veces</td></tr>
    <tr><td>Una suma mal hecha en una T</td><td>Una cuenta equivocada pero del mismo lado (Gasto por luz en vez de Gasto por sueldos)</td></tr>
    <tr><td>Un saldo puesto en la columna equivocada</td><td>Debe y haber invertidos en todo un asiento; dos errores que se compensan</td></tr></tbody></table></div>
    <p>Pistas con la diferencia \\(D\\) entre los totales:</p>
    <ul><li>Si \\(D\\) es igual a un monto del diario, quizá ese monto no se pasó en un lado.</li><li>Si \\(D\\div2\\) es un monto del diario, quizá se pasó en el lado equivocado.</li><li>Si \\(D\\) es múltiplo de 9, quizá se cambiaron dos dígitos de lugar (4&nbsp;500 por 5&nbsp;400: \\(D=900=9\\times100\\)).</li></ul>''',
        ['Calcula la diferencia entre los totales.', 'Prueba las tres pistas.', 'Revisa los saldos anormales.', 'Si cuadra pero algo se ve raro, revisa la cuenta y el lado de cada asiento.'],
        ['«Cuadra» ≠ «está bien». En las PC de ajustes (PC3 2024-1, 2024-2) los errores eran justamente de los que el balance no detecta: monto equivocado en ambos lados o cuenta equivocada.',
         'Corregir un error es un asiento nuevo: lo que falta, al lado que falta; lo que sobra, al lado contrario. No se borra el asiento original.'], 'ex-t-bc-errores')
    return s


# ------------------------------------------------- casos completos
ABC = [A('1', '1 de enero. Asiento de reapertura.', [('Efectivo', 13000), ('Cuentas por cobrar comerciales', 4600), ('Muebles y enseres', 18000)],
         [('Depreciación acumulada', 5000), ('Tributos por pagar', 1800), ('Dividendos por pagar', 2000), ('Préstamo por pagar', 2600), ('Cuentas por pagar comerciales', 3300), ('Capital social', 10000), ('Resultados acumulados', 10900)]),
       A('2', 'Por la compra de mercadería al crédito.', [('Compras', 2500)], [('Cuentas por pagar comerciales', 2500)]),
       A('3', 'Por el cobro de facturas pendientes.', [('Efectivo', 1300)], [('Cuentas por cobrar comerciales', 1300)]),
       A('4', 'Por la venta de mercadería al contado (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 4800)], [('Ventas', 4800)]),
       A('4a', 'Por el cobro de la venta.', [('Efectivo', 4800)], [('Cuentas por cobrar comerciales', 4800)]),
       A('5', 'Por el pago de una cuota del préstamo.', [('Préstamo por pagar', 500)], [('Efectivo', 500)]),
       A('6', 'Por el pago de sueldos.', [('Gasto por sueldos', 3000)], [('Efectivo', 3000)]),
       A('7', 'Por la devolución de mercadería con reembolso en efectivo.', [('Efectivo', 500)], [('Devoluciones y rebajas sobre compras', 500)])]

PD5 = [A('0', '1 de enero. Asiento de reapertura.',
         [('Efectivo', 100000), ('Inversiones en valores CP', 25000), ('Cuentas por cobrar comerciales', 12800), ('Anticipo a proveedores', 15000), ('Mercadería', 50000), ('Seguro pagado por adelantado CP', 20000), ('Maquinaria y equipo', 60000)],
         [('Estimación de cobranza dudosa', 2800), ('Depreciación acumulada', 6000), ('Tributos por pagar', 70000), ('Cuentas por pagar comerciales', 16000), ('Capital social', 115520), ('Reserva legal', 15000), ('Resultados acumulados', 57480)]),
       A('1', '25 de enero. Por la compra al crédito (15/30, n/90) con fletes y seguros.', [('Compras', 35000), ('Fletes y seguros sobre compras', 1400)], [('Cuentas por pagar comerciales', 36400)]),
       A('1a', '25 de enero. Por el pago al contado de los fletes y seguros.', [('Cuentas por pagar comerciales', 1400)], [('Efectivo', 1400)]),
       A('2', '15 de febrero. Por el pago de la compra con 15&nbsp;% de pronto pago.', [('Cuentas por pagar comerciales', 35000)], [('Efectivo', 29750), ('Descuento por pronto pago obtenido', 5250)]),
       A('3', '2 de marzo. Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 60000)], [('Ventas', 60000)]),
       A('3a', '2 de marzo. Por el cobro del 70&nbsp;% al contado.', [('Efectivo', 42000)], [('Cuentas por cobrar comerciales', 42000)]),
       A('4', '10 de marzo. Por el cobro del saldo con 10&nbsp;% de pronto pago.', [('Efectivo', 16200), ('Descuento por pronto pago concedido', 1800)], [('Cuentas por cobrar comerciales', 18000)]),
       A('5', '1 de mayo. Por el alquiler de la tienda por un año.', [('Alquiler pagado por adelantado CP', 25000)], [('Otras cuentas por pagar', 25000)]),
       A('5a', '1 de mayo. Por el pago del alquiler.', [('Otras cuentas por pagar', 25000)], [('Efectivo', 25000)]),
       A('6', '15 de mayo. Por los honorarios del influencer.', [('Gasto por honorarios', 8000)], [('Otras cuentas por pagar', 8000)]),
       A('6a', '15 de mayo. Por el pago de los honorarios.', [('Otras cuentas por pagar', 8000)], [('Efectivo', 8000)]),
       A('7', '16 de agosto. Por el dinero entregado al jefe de ventas para el viaje.', [('Entregas a rendir cuenta', 5000)], [('Efectivo', 5000)]),
       A('8', '10 de setiembre. Por el préstamo al personal.', [('Cuentas por cobrar al personal', 3000)], [('Efectivo', 3000)]),
       A('9', '11 de setiembre. Por la rendición del viaje.', [('Viáticos', 4900), ('Cuentas por cobrar al personal', 100)], [('Entregas a rendir cuenta', 5000)]),
       A('10', '21 de octubre. Por la compra al crédito con rebaja.', [('Compras', 25000)], [('Devoluciones y rebajas sobre compras', 2000), ('Cuentas por pagar comerciales', 23000)]),
       A('11', '30 de octubre. Por la venta al contado con rebaja de 5&nbsp;% (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 95000), ('Devoluciones y rebajas sobre ventas', 5000)], [('Ventas', 100000)]),
       A('11a', '30 de octubre. Por el cobro de la venta.', [('Efectivo', 95000)], [('Cuentas por cobrar comerciales', 95000)]),
       A('12', '2 de noviembre. Por la venta de una máquina (costo 15&nbsp;000, depreciación 1&nbsp;000).', [('Cuentas por cobrar diversas', 20000), ('Depreciación acumulada', 1000)], [('Maquinaria y equipo', 15000), ('Ganancia por venta de activo fijo', 6000)]),
       A('12a', '2 de noviembre. Por el cobro de la máquina.', [('Efectivo', 20000)], [('Cuentas por cobrar diversas', 20000)]),
       A('13', '5 de noviembre. Por el pago de la compra del 21 de octubre (esa compra no tenía condición de pronto pago).', [('Cuentas por pagar comerciales', 23000)], [('Efectivo', 23000)]),
       A('14', '10 de noviembre. Por las comisiones de ventas.', [('Gasto por comisiones de ventas', 5000)], [('Otras cuentas por pagar', 5000)]),
       A('14a', '10 de noviembre. Por el pago de las comisiones.', [('Otras cuentas por pagar', 5000)], [('Efectivo', 5000)]),
       A('15', '14 de diciembre. Por la donación en efectivo a una fundación.', [('Gasto por donaciones', 10000)], [('Efectivo', 10000)]),
       A('16', 'Por los sueldos del año.', [('Gasto por sueldos', 50000)], [('Sueldos por pagar', 50000)]),
       A('16a', 'Por el pago de los sueldos.', [('Sueldos por pagar', 50000)], [('Efectivo', 50000)])]

MUL = [A('1', '1 de enero. Asiento de reapertura.',
         [('Efectivo', 234000), ('Valores negociables', 120000), ('Cuentas por cobrar comerciales', 80000), ('Mercadería', 56000), ('Gastos pagados por adelantado', 5650), ('Terrenos', 24900), ('Maquinaria y equipo', 10500)],
         [('Depreciación acumulada', 1050), ('Tributos por pagar', 8000), ('Sueldos por pagar', 110000), ('Cuentas por pagar comerciales', 90000), ('Capital social', 210000), ('Reserva legal', 22000), ('Resultados acumulados', 90000)]),
       A('2', '22 de enero. Por la venta de mercadería (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 30000)], [('Ventas', 30000)]),
       A('3', '22 de enero. Por el cobro del 40&nbsp;% al contado.', [('Efectivo', 12000)], [('Cuentas por cobrar comerciales', 12000)]),
       A('4', '3 de febrero. Por el cobro del saldo con 15&nbsp;% de pronto pago (12 días).', [('Efectivo', 15300), ('Descuento por pronto pago concedido', 2700)], [('Cuentas por cobrar comerciales', 18000)]),
       A('5', '28 de marzo. Por la venta al contado (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 40000)], [('Ventas', 40000)]),
       A('6', '28 de marzo. Por el cobro de la venta.', [('Efectivo', 40000)], [('Cuentas por cobrar comerciales', 40000)]),
       A('7', '31 de marzo. Por la venta del terreno.', [('Cuentas por cobrar diversas', 60000)], [('Ganancia por venta de terreno', 35100), ('Terrenos', 24900)]),
       A('8', '31 de marzo. Por el cobro del terreno.', [('Efectivo', 60000)], [('Cuentas por cobrar diversas', 60000)])]

NOM = [A('1', '1 de enero. Asiento de reapertura.',
         [('Efectivo', 75000), ('Inversiones', 9000), ('Cuentas por cobrar comerciales', 9200), ('Anticipo a proveedores', 4000), ('Mercadería', 40000), ('Muebles y enseres', 10500)],
         [('Depreciación acumulada', 1050), ('Cuentas por pagar comerciales', 18300), ('Capital social', 80000), ('Resultados acumulados', 48350)]),
       A('2', '18 de enero. Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 50000)], [('Ventas', 50000)]),
       A('3', '18 de enero. Por el cobro del 60&nbsp;% al contado.', [('Efectivo', 30000)], [('Cuentas por cobrar comerciales', 30000)]),
       A('4', '1 de febrero. Por el cobro del saldo con 10&nbsp;% de pronto pago (14 días).', [('Efectivo', 18000), ('Descuento por pronto pago concedido', 2000)], [('Cuentas por cobrar comerciales', 20000)]),
       A('5', '17 de marzo. Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 80000)], [('Ventas', 80000)]),
       A('6', '17 de marzo. Por el cobro del 50&nbsp;% al contado.', [('Efectivo', 40000)], [('Cuentas por cobrar comerciales', 40000)]),
       A('7', '17 de marzo. Por la letra a 60 días por el saldo.', [('Letras por cobrar', 40000)], [('Cuentas por cobrar comerciales', 40000)])]

CAZ = [A('1', '5 de enero. Por la compra de mercadería al crédito.', [('Compras', 18000)], [('Cuentas por pagar comerciales', 18000)]),
       A('2', '10 de enero. Por la venta al contado con rebaja de 5&nbsp;% (según la plantilla, sin cuentas por cobrar).', [('Efectivo', 23750), ('Rebajas sobre ventas', 1250)], [('Ventas', 25000)]),
       A('3', '15 de enero. Por el pago del alquiler (la plantilla usa Alquileres pagados por adelantado).', [('Alquiler pagado por adelantado CP', 3600)], [('Efectivo', 3600)])]


def _lect_mul():
    return '''      <div class="lect">Se registra el <span class="u u-mo">asiento de reapertura</span>. · El 22 de enero se vende mercadería por <span class="u u-ve">S/ 30,000</span>. Se cobra <span class="u u-az">al contado el 40%</span> y el resto […] bajo las condiciones <span class="u u-ma">(15/30, n/45)</span>. · El 03 de febrero el cliente cancela la venta del 22 de enero. · El 28 de marzo […] venta de mercadería <span class="u u-az">al contado</span> por S/ 40,000. · El 31 de marzo se vendió <span class="u u-az">el terreno</span> por <span class="u u-ve">S/ 60,000</span> al contado.</div>'''


def ejercicios():
    s = '  ' + LEGEND % NOTE + '\n  ' + DIF_LEG + '\n'
    s += ('  <div class="box"><p>Los dos ejercicios de libro diario, mayor y balance de comprobación del curso: el ejercicio de práctica de 2025-2 y la práctica dirigida 5 (PD5) de 2025-2. '
          'Las cuentas T y el balance se arman a partir de los asientos.</p></div>\n')
    s += errores_tabla([
        ('1', 'Reapertura: depreciación acumulada como «(Act)» y «Capital social 10&nbsp;900»', 'Depreciación acumulada es <b>Act-</b>; los 10&nbsp;900 son <b>Resultados acumulados</b> (el balance del propio solucionario lo dice bien).'),
        ('1', 'Venta al contado directo a Efectivo', 'Criterio distinto: con 2026-1 pasa por Cuentas por cobrar. Las sumas suben de 48&nbsp;200 a 53&nbsp;000; los saldos no cambian (42&nbsp;900).'),
        ('2', 'Balance: pronto pago recibido con «I» y devoluciones sobre ventas con «I»', 'Pronto pago obtenido es <b>CCV</b> (así lo pone su propio diario); devoluciones sobre ventas es <b>Ing-</b>. «CVV» es una errata de CCV.'),
        ('2', 'Balance: estimación de cobranza dudosa y depreciación acumulada con «A»', 'Son <b>Act-</b>: tienen saldo acreedor.'),
    ])
    s += jump([('bc1', '1', 'bad'), ('bc2', '2', 'bad')])

    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">1. Se compra <span class="u u-ccv">mercadería por S/. 2,500</span> <span class="u u-na">al crédito</span>. · 2. Se cobra a los clientes <span class="u u-az">facturas pendientes</span> por S/. 1,300. · 3. Se vende mercadería <span class="u u-az">al contado</span> por <span class="u u-ve">S/. 4,800</span>. · 4. Se paga <span class="u u-na">una cuota del préstamo</span> por S/. 500. · 5. Se pagan <span class="u u-ma">sueldos</span> por S/. 3,000. · 6. Se <span class="u u-ccv">devuelve parte de la mercadería comprada</span> por S/. 500. El proveedor entrega la nota de abono y <span class="u u-az">el efectivo correspondiente</span>.</div>
''' + paso(2, 'Libro diario') + '\n' + diario(ABC) + '\n' + paso(3, 'Libro mayor') + '\n' + mayor(ABC) + '\n' + paso(4, 'Balance de comprobación') + '\n' + \
        bc(ABC, 'ABC S.A.', '31 de enero de 2025', expect=(53000, 42900), ck='bc1') + '''
      <p>Total del diario = total del balance de sumas = 53&nbsp;000. Cuentas por cobrar suma 9&nbsp;400 en el debe (4&nbsp;600 iniciales + 4&nbsp;800 de la venta) y 6&nbsp;100 en el haber: saldo deudor 3&nbsp;300. Mercadería no aparece porque la empresa no tenía saldo inicial.</p>'''
    s += art('bc1', '1', 'ABC S.A.: diario, mayor y balance de comprobación', 2,
             'La empresa ABC S.A. muestra los siguientes saldos al 31/12/24 (estado de situación financiera, en soles):' +
             saldos_tabla([('Efectivo', 13000), ('Cuentas por cobrar comerciales', 4600), ('Muebles y enseres', 18000), ('Depreciación acumulada', -5000), ('Tributos por pagar', 1800), ('Dividendos por pagar', 2000),
                           ('Préstamo por pagar', 2600), ('Cuentas por pagar comerciales', 3300), ('Capital social', 10000), ('Resultados acumulados', 10900)], 'ABC S.A.', 'Saldos al 31 de diciembre de 2024 · total activo 30&nbsp;600 = total pasivo y patrimonio 30&nbsp;600') +
             'Operaciones de enero de 2025: 1. Se compra mercadería por S/. 2,500 al crédito. 2. Se cobra a los clientes facturas pendientes por S/. 1,300. 3. Se vende mercadería al contado por S/. 4,800. 4. Se paga una cuota del préstamo por S/. 500. 5. Se pagan sueldos por S/. 3,000. '
             '6. Se devuelve parte de la mercadería comprada por S/. 500. El proveedor entrega la nota de abono y el efectivo correspondiente. La empresa utiliza el sistema periódico.<br>Se pide: 1. Registrar los asientos del libro diario indicando el elemento. 2. Elaborar el balance de comprobación al 31/01/25.',
             sol, 'Balance de sumas 53&nbsp;000 = 53&nbsp;000; balance de saldos 42&nbsp;900 = 42&nbsp;900 (el solucionario, sin pasar la venta por cuentas por cobrar, suma 48&nbsp;200).', chip='bad',
             teo='t-bc-mayor t-bc-balance t-as-clases', goto=('ex-bc1-1', 'Ver ejemplos similares →'),
             err='<b>En el solucionario:</b> en la reapertura la depreciación acumulada lleva «(Act)» (es <b>Act-</b>) y la última línea dice «Capital social 10&nbsp;900» cuando es <b>Resultados acumulados</b>.')

    sol = paso(1, 'Leer el enunciado (lo que decide cada cuenta)') + '''
      <div class="lect">25 ene: <span class="u u-ccv">compra a crédito</span> por S/ 35,000 <span class="u u-ma">(15/30; n/90)</span>; <span class="u u-az">se pagaron al contado</span> <span class="u u-ccv">fletes y seguros por S/ 600 y S/ 800</span>. · 2 mar: se vende por <span class="u u-ve">S/ 60,000</span>; <span class="u u-az">70% al contado</span> y el resto <span class="u u-ma">(10/15; n/30)</span>. · 1 may: se contrata <span class="u u-az">por un año el alquiler</span> […] S/ 25,000. · 15 may: <span class="u u-ma">honorarios del influencer</span>. · 16 ago: <span class="u u-az">se le otorga la suma de S/ 5,000</span> para el viaje. · 10 set: <span class="u u-az">préstamo al personal</span>. · 11 set: hospedaje […] S/ 3,900; <span class="u u-ma">cenas de negocios con clientes en representación de la empresa: S/ 1,000</span>; <span class="u u-az">regalos personales: S/ 100</span>. · 30 oct: venta al contado por S/ 100,000; <span class="u u-ve">rebaja sobre ventas de 5%</span>. · 2 nov: se vende <span class="u u-az">una de las máquinas</span> […] S/ 20,000; costo S/ 15,000; depreciación acumulada S/ 1,000.</div>
''' + paso(2, 'Cálculos') + '''
      <ul><li><b>15 feb:</b> del 25 de enero al 15 de febrero hay \\(6+15=21\\) días \\(\\le30\\): \\(15\\%\\times35\\,000=5\\,250\\); se paga \\(29\\,750\\). (Los fletes ya se habían pagado y no entran en la base.)</li>
      <li><b>2 y 10 mar:</b> al contado \\(70\\%\\times60\\,000=42\\,000\\); el saldo \\(18\\,000\\) se cobra a los 8 días \\(\\le15\\): \\(10\\%\\times18\\,000=1\\,800\\).</li>
      <li><b>11 set:</b> gastos de la empresa \\(3\\,900+1\\,000=4\\,900\\) (Viáticos); los regalos personales (100) los debe el jefe de ventas.</li>
      <li><b>30 oct:</b> rebaja \\(5\\%\\times100\\,000=5\\,000\\); se cobra \\(95\\,000\\).</li>
      <li><b>2 nov:</b> valor en libros \\(15\\,000-1\\,000=14\\,000\\); ganancia \\(20\\,000-14\\,000=6\\,000\\).</li></ul>
''' + paso(3, 'Libro diario') + '\n' + diario(PD5) + '''
      <p>El solucionario pasa varias operaciones al contado por una cuenta por pagar y luego registra el pago (1–1a, 5–5a, 6–6a, 14–14a, 16–16a). Aquí se sigue igual para que las sumas coincidan con las suyas; si registras directo contra Efectivo, cambian las sumas de esas cuentas pero <b>no los saldos</b>.</p>
''' + paso(4, 'Libro mayor') + '\n' + mayor(PD5) + '\n' + paso(5, 'Balance de comprobación') + '\n' + \
        bc(PD5, 'Comercializadora S.A.C.', '31 de diciembre de 2024', expect=(958600, 455050), ck='bc2')
    s += art('bc2', '2', 'PD5 · Comercializadora S.A.C.: un año completo', 3,
             'La empresa «Comercializadora S.A.C.» se dedica a la compra y venta de quesos. Se le pide registrar los asientos del año 2024 y elaborar el balance de comprobación al 31 de diciembre de 2024. Usa el sistema de registro periódico. Saldos iniciales:' +
             saldos_tabla([('Efectivo', 100000), ('Inversiones en valores CP', 25000), ('Cuentas por cobrar comerciales', 12800), ('Estimación de cobranza dudosa', -2800), ('Anticipo a proveedores', 15000), ('Mercadería', 50000),
                           ('Seguro pagado por adelantado CP', 20000), ('Maquinaria y equipo', 60000), ('Depreciación acumulada', -6000), ('Tributos por pagar', 70000), ('Cuentas por pagar comerciales', 16000),
                           ('Capital social', 115520), ('Reserva legal', 15000), ('Resultados acumulados', 57480)], 'Comercializadora S.A.C.', 'Estado de situación financiera al 31 de diciembre de 2023 · total activo 274&nbsp;000 = total pasivo y patrimonio 274&nbsp;000') +
             'Operaciones 2024: El 25 de enero se compra mercadería a crédito por S/ 35,000 (15/30; n/90). Adicionalmente, se pagaron al contado fletes y seguros por S/ 600 y S/ 800, respectivamente. El 15 de febrero se paga la factura de la compra del 25 de enero. '
             'El 02 de marzo se vende mercadería por S/ 60,000. Se cobra al contado el 70% y el resto al crédito (10/15; n/30). El 10 de marzo se cobra la venta del día 2 de marzo. El 01 de mayo se contrata por un año el alquiler de la nueva tienda en Paracas. Se pagó por dicho alquiler la suma de S/ 25,000. '
             'El 15 de mayo se paga S/ 8,000 por los honorarios del influencer para que promocione los quesos en redes. El 16 de agosto se envía al jefe de ventas a provincia para que cierre un convenio con una empresa; para dicho viaje se le otorga la suma de S/ 5,000. El 10 de septiembre se otorgó un préstamo al personal por S/ 3,000. '
             'El 11 de septiembre el jefe de ventas regresa de su viaje, presentando: hospedaje, alimentación y movilidad: S/ 3,900; cenas de negocios con clientes en representación de la empresa: S/ 1,000; regalos personales: S/ 100. El 21 de octubre se adquiere al crédito mercadería por S/ 25,000 obteniéndose una rebaja de S/ 2,000. '
             'El 30 de octubre se realiza una venta al contado por S/ 100,000. Se otorgó una rebaja sobre ventas de 5% del total de la venta. El 02 de noviembre se vende una de las máquinas al contado por S/ 20,000. El costo de este activo fijo era de S/ 15,000 y a la fecha de la venta tenía una depreciación acumulada de S/ 1,000. '
             'El 05 de noviembre se cancela la compra del 21 de octubre. El 10 de noviembre se registra el pago de comisiones de ventas por S/ 5,000. El 14 de diciembre se dona a una fundación de caridad S/ 10,000 en efectivo. Los sueldos del año fueron S/ 50,000 y fueron pagados en su totalidad.<br>'
             'Se le solicita: 1. Registrar las transacciones. 2. Desarrollar el balance de comprobación al 31 de diciembre de 2024.',
             sol, 'Balance de sumas 958&nbsp;600 = 958&nbsp;600; balance de saldos 455&nbsp;050 = 455&nbsp;050 (igual al solucionario).', chip='bad',
             teo='t-bc-balance t-me-prontopago t-as-operaciones', goto=('ex-bc2-1', 'Ver ejemplos similares →'),
             warn='<b>Sobre el enunciado:</b> el estado de situación financiera inicial venía como imagen; las cifras son las de la hoja «ESF inicial» del solucionario.',
             err='<b>En el solucionario:</b> el diario está bien, pero en la columna de elemento del balance pone «I» al descuento por pronto pago recibido (es <b>CCV</b>) y a las devoluciones sobre ventas (es <b>Ing-</b>), y «A» a la estimación de cobranza dudosa y a la depreciación acumulada (son <b>Act-</b>).')
    return s


def ejemplos():
    s = '  ' + LEGEND % NOTE + '\n  ' + DIF_LEG + '\n'
    s += '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero los ejemplos de la teoría; después, casos parecidos a cada ejercicio, con el mayor y el balance armados desde los asientos.</p></div>\n'
    s += jump([('grp-comprobacion-teo', 'Teoría', ''), ('ex-bc1-1', '1', ''), ('ex-bc2-1', '2', '')], 'Ir a los ejemplos del ejercicio')
    s += '  <h2 class="ex-group" id="grp-comprobacion-teo">Ejemplos de la teoría</h2>\n'
    teo = lambda t: [(t, 'Ver la teoría ↑')]
    E = [A('1', 'Por el aporte en efectivo.', [('Efectivo', 15000)], [('Capital social', 15000)]),
         A('2', 'Por la compra al crédito.', [('Compras', 6000)], [('Cuentas por pagar comerciales', 6000)]),
         A('3', 'Por el pago parcial al proveedor.', [('Cuentas por pagar comerciales', 4000)], [('Efectivo', 4000)])]
    s += art('ex-t-bc-mayor', 'T1', 'Pasar tres asientos al mayor', 1,
             'Pase al mayor: (1) aporte en efectivo de S/&nbsp;15&nbsp;000; (2) compra de mercadería al crédito por S/&nbsp;6&nbsp;000; (3) pago de S/&nbsp;4&nbsp;000 al proveedor.',
             paso(1, 'Diario') + '\n' + diario(E) + '\n' + paso(2, 'Mayor') + '\n' + mayor(E) + '\n      <p>Cuentas por pagar comerciales: haber 6&nbsp;000, debe 4&nbsp;000 → saldo acreedor 2&nbsp;000 (todavía se deben 2&nbsp;000).</p>',
             'Efectivo 11&nbsp;000 deudor; Capital social 15&nbsp;000 acreedor; Compras 6&nbsp;000 deudor; Cuentas por pagar 2&nbsp;000 acreedor.', teo='t-bc-mayor', goto=teo('t-bc-mayor'), cls='ej ex ex-teo')
    s += art('ex-t-bc-saldos', 'T2', '¿Deudor o acreedor? ¿Normal?', 1,
             'Sumas de algunas cuentas: Efectivo debe 48&nbsp;000 / haber 51&nbsp;000; Ventas haber 30&nbsp;000; Depreciación acumulada haber 4&nbsp;000; Cuentas por cobrar debe 9&nbsp;000 / haber 9&nbsp;000; Devoluciones y rebajas sobre compras haber 700. Indique cada saldo y si es normal.',
             paso(1, 'Saldos') + '''
      <div class="tbl"><table><thead><tr><th>Cuenta</th><th>Saldo</th><th>¿Normal?</th></tr></thead><tbody>
      <tr><td>Efectivo</td><td>3&nbsp;000 acreedor</td><td><b>No</b>: no se puede sacar más efectivo del que hay. Hay un error.</td></tr>
      <tr><td>Ventas</td><td>30&nbsp;000 acreedor</td><td>Sí (Ing)</td></tr>
      <tr><td>Depreciación acumulada</td><td>4&nbsp;000 acreedor</td><td>Sí (Act-)</td></tr>
      <tr><td>Cuentas por cobrar</td><td>0</td><td>Sí: está saldada (se cobró todo)</td></tr>
      <tr><td>Devoluciones y rebajas sobre compras</td><td>700 acreedor</td><td>Sí (CCV que resta)</td></tr></tbody></table></div>''',
             'Solo Efectivo tiene un saldo anormal.', teo='t-bc-saldos', goto=teo('t-bc-saldos'), cls='ej ex ex-teo')
    E = [A('1', 'Reapertura.', [('Efectivo', 9000), ('Mercadería', 6000)], [('Cuentas por pagar comerciales', 5000), ('Capital social', 10000)]),
         A('2', 'Por la venta al crédito.', [('Cuentas por cobrar comerciales', 7000)], [('Ventas', 7000)]),
         A('3', 'Por el cobro parcial.', [('Efectivo', 4000)], [('Cuentas por cobrar comerciales', 4000)]),
         A('4', 'Por el pago de sueldos.', [('Gasto por sueldos', 2500)], [('Efectivo', 2500)])]
    s += art('ex-t-bc-balance', 'T3', 'Un balance de comprobación pequeño', 2,
             'Saldos iniciales: Efectivo 9&nbsp;000, Mercadería 6&nbsp;000, Cuentas por pagar comerciales 5&nbsp;000, Capital social 10&nbsp;000. En el mes: venta al crédito por S/&nbsp;7&nbsp;000; cobro de S/&nbsp;4&nbsp;000; pago de sueldos S/&nbsp;2&nbsp;500. Prepare el balance de comprobación.',
             paso(1, 'Diario') + '\n' + diario(E) + '\n' + paso(2, 'Balance') + '\n' + bc(E, 'Ejemplo T3', 'fin de mes', ck='ext3') +
             '\n      <p>Total del diario: \\(15\\,000+7\\,000+4\\,000+2\\,500=28\\,500\\), igual a las sumas del balance.</p>',
             'Sumas 28&nbsp;500; saldos 22&nbsp;000.', teo='t-bc-balance', goto=teo('t-bc-balance'), cls='ej ex ex-teo')
    s += art('ex-t-bc-errores', 'T4', 'Buscar el error con la diferencia', 2,
             'Tres balances no cuadran. a) Sumas del debe 52&nbsp;400 y del haber 51&nbsp;200. b) Saldos deudores 30&nbsp;000 y acreedores 31&nbsp;600; en el diario hay un pago de luz de 800. c) Saldos deudores 31&nbsp;400 y acreedores 30&nbsp;500; en el diario hay un cobro de 4&nbsp;500. ¿Qué error puede explicar cada caso?',
             paso(1, 'Diferencias') + '''
      <ul><li>a) \\(D=1\\,200\\). Si en el diario hay un monto de 1&nbsp;200, quizá no se pasó al haber. Si hay uno de 600, quizá se pasó dos veces al debe (o al debe en vez del haber).</li>
      <li>b) \\(D=1\\,600=2\\times800\\): el pago de luz se pasó al lado equivocado (el gasto en el haber en vez del debe).</li>
      <li>c) \\(D=900=9\\times100\\): múltiplo de 9. Sospecha de dígitos cambiados: el cobro de 4&nbsp;500 se pasó al debe de Efectivo como 5&nbsp;400 (\\(5\\,400-4\\,500=900\\)). Como sobran 900 en los deudores, el error está en una cuenta de saldo deudor.</li></ul>''',
             'a) monto no pasado (1&nbsp;200) o pasado dos veces (600); b) 800 en el lado equivocado; c) transposición: 4&nbsp;500 pasado como 5&nbsp;400.', teo='t-bc-errores', goto=teo('t-bc-errores'), cls='ej ex ex-teo')

    s += '  <h2 class="ex-group" id="grp-comprobacion-ej">Parecidos a los ejercicios</h2>\n'
    E = [A('1', '1 de marzo. Asiento de reapertura.', [('Efectivo', 8000), ('Cuentas por cobrar comerciales', 3500), ('Mercadería', 4000), ('Muebles y enseres', 9000)],
           [('Depreciación acumulada', 1500), ('Préstamo por pagar', 3000), ('Cuentas por pagar comerciales', 2000), ('Capital social', 12000), ('Resultados acumulados', 6000)]),
         A('2', 'Por la compra al crédito.', [('Compras', 3200)], [('Cuentas por pagar comerciales', 3200)]),
         A('3', 'Por la venta al contado (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 6500)], [('Ventas', 6500)]),
         A('3a', 'Por el cobro de la venta.', [('Efectivo', 6500)], [('Cuentas por cobrar comerciales', 6500)]),
         A('4', 'Por el cobro a clientes antiguos.', [('Efectivo', 2000)], [('Cuentas por cobrar comerciales', 2000)]),
         A('5', 'Por el pago de una cuota del préstamo.', [('Préstamo por pagar', 1000)], [('Efectivo', 1000)]),
         A('6', 'Por la devolución al proveedor (baja la deuda).', [('Cuentas por pagar comerciales', 400)], [('Devoluciones y rebajas sobre compras', 400)])]
    s += art('ex-bc1-1', '1.1', 'Tienda Lima: reapertura, seis operaciones y balance', 2,
             'Saldos al 28 de febrero: Efectivo 8&nbsp;000; Cuentas por cobrar comerciales 3&nbsp;500; Mercadería 4&nbsp;000; Muebles y enseres 9&nbsp;000; Depreciación acumulada (1&nbsp;500); Préstamo por pagar 3&nbsp;000; Cuentas por pagar comerciales 2&nbsp;000; Capital social 12&nbsp;000; Resultados acumulados 6&nbsp;000. '
             'En marzo (sistema periódico): compra al crédito S/&nbsp;3&nbsp;200; venta al contado S/&nbsp;6&nbsp;500; cobro a clientes S/&nbsp;2&nbsp;000; pago de una cuota del préstamo S/&nbsp;1&nbsp;000; devolución al proveedor S/&nbsp;400, que baja la deuda. Prepare el diario, el mayor y el balance de comprobación al 31 de marzo.',
             paso(1, 'Diario') + '\n' + diario(E) + '\n' + paso(2, 'Mayor') + '\n' + mayor(E) + '\n' + paso(3, 'Balance de comprobación') + '\n' + bc(E, 'Tienda Lima', '31 de marzo', ck='exbc11'),
             'El balance cuadra en las dos igualdades.', teo='t-bc-mayor t-bc-balance', goto=[('bc1', 'Parecido al ejercicio 1 ↑')], cls='ej ex')
    E = [A('0', 'Reapertura.', [('Efectivo', 40000), ('Cuentas por cobrar comerciales', 6000), ('Mercadería', 15000), ('Maquinaria y equipo', 30000)],
           [('Depreciación acumulada', 3000), ('Cuentas por pagar comerciales', 8000), ('Capital social', 60000), ('Resultados acumulados', 20000)]),
         A('1', 'Por la compra al crédito (4/10, n/30) y los fletes pagados.', [('Compras', 20000), ('Fletes sobre compras', 500)], [('Cuentas por pagar comerciales', 20000), ('Efectivo', 500)]),
         A('2', 'Por el pago a los 8 días con 4&nbsp;% de pronto pago.', [('Cuentas por pagar comerciales', 20000)], [('Efectivo', 19200), ('Descuento por pronto pago obtenido', 800)]),
         A('3', 'Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 35000)], [('Ventas', 35000)]),
         A('3a', 'Por el cobro del 60&nbsp;% al contado.', [('Efectivo', 21000)], [('Cuentas por cobrar comerciales', 21000)]),
         A('4', 'Por el cobro del saldo a los 12 días con 5&nbsp;% de pronto pago.', [('Efectivo', 13300), ('Descuento por pronto pago concedido', 700)], [('Cuentas por cobrar comerciales', 14000)]),
         A('5', 'Por el viaje: dinero entregado a rendir.', [('Entregas a rendir cuenta', 1500)], [('Efectivo', 1500)]),
         A('6', 'Por la rendición: viáticos y devolución.', [('Viáticos', 1100), ('Efectivo', 400)], [('Entregas a rendir cuenta', 1500)]),
         A('7', 'Por el pago de sueldos.', [('Gasto por sueldos', 6000)], [('Efectivo', 6000)])]
    s += art('ex-bc2-1', '2.1', 'Quesera Andina: un mes con pronto pago y rendición', 3,
             'Saldos iniciales: Efectivo 40&nbsp;000; Cuentas por cobrar comerciales 6&nbsp;000; Mercadería 15&nbsp;000; Maquinaria y equipo 30&nbsp;000; Depreciación acumulada (3&nbsp;000); Cuentas por pagar comerciales 8&nbsp;000; Capital social 60&nbsp;000; Resultados acumulados 20&nbsp;000. '
             'En el mes: compra al crédito S/&nbsp;20&nbsp;000 (4/10, n/30) con fletes pagados S/&nbsp;500; se paga a los 8 días. Venta por S/&nbsp;35&nbsp;000, 60&nbsp;% al contado y el resto (5/15, n/30), cobrado a los 12 días. Se entregan S/&nbsp;1&nbsp;500 para un viaje; se rinden S/&nbsp;1&nbsp;100 de viáticos y se devuelven S/&nbsp;400. Se pagan sueldos por S/&nbsp;6&nbsp;000. Prepare el diario y el balance de comprobación.',
             paso(1, 'Cálculos') + '\n      <ul><li>Pago: 8 días \\(\\le10\\): \\(4\\%\\times20\\,000=800\\).</li><li>Cobro: \\(40\\%\\times35\\,000=14\\,000\\) a los 12 días \\(\\le15\\): \\(5\\%\\times14\\,000=700\\).</li></ul>\n' +
             paso(2, 'Diario') + '\n' + diario(E) + '\n' + paso(3, 'Balance de comprobación') + '\n' + bc(E, 'Quesera Andina S.A.C.', 'fin de mes', ck='exbc21'),
             'El balance cuadra en las dos igualdades.', teo='t-bc-balance t-me-prontopago', goto=[('bc2', 'Parecido al ejercicio 2 ↑')], cls='ej ex')
    return s


def solucionarios():
    s = '  ' + LEGEND % NOTE + '\n'
    s += ('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Casos de diario y balance de comprobación de las PC3 de 2026-1, 2025-2 y 2025-1, una pregunta de alternativas del examen parcial 2026-0 y dos correcciones de asientos de PC anteriores (errores que el balance no detecta). '
          'Los mayores y balances se arman desde los asientos y coinciden con los totales oficiales.</p>' + DIF_LEG + '</div>\n')
    s += jump([('grp-comprobacion-g261', 'Ciclo 2026-1', 'jump-g'), ('grp-comprobacion-g260', 'Ciclo 2026-0', 'jump-g'), ('grp-comprobacion-g252', 'Ciclo 2025-2', 'jump-g'), ('grp-comprobacion-g251', 'Ciclo 2025-1', 'jump-g'), ('grp-comprobacion-gant', 'Ciclos anteriores', 'jump-g'),
               ('sl-bc-1', '1', ''), ('sl-bc-2', '2', ''), ('sl-bc-3', '3', ''), ('sl-bc-4', '4', ''), ('sl-bc-5', '5', ''), ('sl-bc-6', '6', '')], 'Ir al problema')

    s += '  <h2 class="ex-group" id="grp-comprobacion-g261">Ciclo 2026-1</h2>\n'
    sol = paso(1, 'Leer el enunciado') + '\n' + _lect_mul() + '\n' + paso(2, 'Cálculos') + '''
      <ul><li><b>22 de enero:</b> al contado \\(40\\%\\times30\\,000=12\\,000\\); queda \\(18\\,000\\) con (15/30, n/45).</li>
      <li><b>3 de febrero:</b> del 22 de enero al 3 de febrero hay \\(9+3=12\\) días \\(\\le30\\): descuento \\(\\ma{15\\%\\times18\\,000=2\\,700}\\); entra \\(15\\,300\\).</li>
      <li><b>Terreno:</b> se vende en 60&nbsp;000 y costó 24&nbsp;900 (los terrenos no se deprecian): ganancia \\(\\ve{60\\,000-24\\,900=35\\,100}\\).</li>
      <li><b>Reapertura:</b> total del asiento \\(530\\,000+1\\,050=531\\,050\\).</li></ul>
''' + paso(3, 'Libro diario') + '\n' + diario(MUL) + '\n' + paso(4, 'Libro mayor') + '\n' + mayor(MUL) + '\n' + paso(5, 'Balance de comprobación') + '\n' + \
        bc(MUL, 'Muletas LCA S.A.C.', '31 de marzo de 2026', expect=(791050, 636150), ck='sl261') + '''
      <p>Terrenos y Cuentas por cobrar diversas quedan con saldo cero, pero igual van en el balance de sumas (0.40 puntos cada una). Mercadería mantiene su saldo inicial (sistema periódico).</p>'''
    s += art('sl-bc-1', '1', 'Muletas LCA S.A.C.: reapertura, ventas y balance de comprobación', 3,
             'Muletas LCA S.A.C. se dedica al ensamble y fabricación de muletas médicas. El contador le proporciona el siguiente estado de situación financiera:' +
             saldos_tabla([('Efectivo', 234000), ('Valores negociables', 120000), ('Cuentas por cobrar comerciales', 80000), ('Mercadería', 56000), ('Gastos pagados por adelantado', 5650), ('Terrenos', 24900),
                           ('Maquinaria y equipo', 10500), ('Depreciación acumulada', -1050), ('Tributos por pagar', 8000), ('Sueldos por pagar', 110000), ('Cuentas por pagar comerciales', 90000),
                           ('Capital social', 210000), ('Reserva legal', 22000), ('Resultados acumulados', 90000)], 'Muletas LCA S.A.C.', 'Estado de situación financiera al 31 de diciembre de 2025 · total activo 530&nbsp;000 = total pasivo y patrimonio 530&nbsp;000') +
             'Registre las transacciones al 31 de marzo del 2026 (sistema periódico): se registra el asiento de reapertura. El 22 de enero se vende mercadería por S/ 30,000. Se cobra al contado el 40% y el resto de la factura queda pendiente de pago bajo las siguientes condiciones: (15/30, n/45). '
             'El 03 de febrero el cliente cancela la venta del 22 de enero. El 28 de marzo se realizó una venta de mercadería al contado por S/ 40,000. El 31 de marzo se vendió el terreno por S/ 60,000 al contado.<br>'
             'Se pide: a) registre los asientos en el libro diario indicando el elemento (6.25 puntos); b) prepare el balance de comprobación al 31 de marzo del 2026 (7.20 puntos).',
             sol, 'Diario y balance de sumas 791&nbsp;050; balance de saldos 636&nbsp;150 (iguales al solucionario).', src='PC3 2026-1 · Preg. 1', teo='t-bc-balance t-as-clases t-me-prontopago t-me-ventas')

    s += '  <h2 class="ex-group" id="grp-comprobacion-g260">Ciclo 2026-0</h2>\n  <p class="grp-note">Pregunta de alternativas del examen parcial de verano.</p>\n'
    s += art('sl-bc-2', '2', '¿Para qué sirve el balance de comprobación?', 1,
             'El Balance de Comprobación tiene como finalidad principal: a) Determinar la utilidad del ejercicio. b) Presentar los estados financieros. c) Verificar la igualdad entre débitos y créditos. d) Clasificar las cuentas en activo, pasivo y patrimonio.',
             paso(1, 'Descartar') + """
      <ul><li>a) La utilidad sale del estado de resultados, después de los ajustes.</li><li>b) No es un estado financiero: es una hoja de trabajo previa.</li><li>d) Lista todas las cuentas, pero su objetivo no es clasificarlas.</li><li>c) Sí: comprueba que las sumas del debe y del haber, y los saldos deudores y acreedores, sean iguales (que el paso del diario al mayor esté bien).</li></ul>""",
             'c).', src='EP 2026-0 · Preg. 4', teo='t-bc-balance t-bc-errores')
    s += '  <h2 class="ex-group" id="grp-comprobacion-g252">Ciclo 2025-2</h2>\n'
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">Se registra el <span class="u u-mo">asiento de reapertura</span>. · El 18 de enero se vende mercadería por <span class="u u-ve">S/. 50,000</span>. Se cobra <span class="u u-az">al contado el 60%</span> y el resto al crédito <span class="u u-ma">(10/15, n/30)</span>. · El 01 de febrero el cliente cancela la venta del 18 de enero. · El 17 de marzo se realizó una venta por S/. 80,000, cobrándose <span class="u u-az">50% al contado</span> y el saldo en <span class="u u-az">una letra por cobrar a 60 días</span>.</div>
''' + paso(2, 'Cálculos') + '''
      <ul><li>Crédito del 18 de enero: \\(40\\%\\times50\\,000=20\\,000\\). Del 18 de enero al 1 de febrero hay \\(13+1=14\\) días \\(\\le15\\): descuento \\(10\\%\\times20\\,000=2\\,000\\).</li>
      <li>17 de marzo: \\(40\\,000\\) al contado y \\(40\\,000\\) se documentan con una letra: pasan de Cuentas por cobrar comerciales a Letras por cobrar.</li></ul>
''' + paso(3, 'Libro diario') + '\n' + diario(NOM) + '\n' + paso(4, 'Libro mayor') + '\n' + mayor(NOM) + '\n' + paso(5, 'Balance de comprobación') + '\n' + \
        bc(NOM, 'NOMARC S.A.C.', '31 de marzo de 2025', expect=(407700, 277700), ck='sl252')
    s += art('sl-bc-3', '3', 'NOMARC S.A.C.: ventas con pronto pago, letra y balance', 3,
             'La empresa NOMARC S.A.C. se dedica a la comercialización de bocaditos al por mayor. El contador le proporciona el siguiente estado de situación financiera:' +
             saldos_tabla([('Efectivo', 75000), ('Inversiones', 9000), ('Cuentas por cobrar comerciales', 9200), ('Anticipo a proveedores', 4000), ('Mercadería', 40000), ('Muebles y enseres', 10500), ('Depreciación acumulada', -1050),
                           ('Cuentas por pagar comerciales', 18300), ('Capital social', 80000), ('Resultados acumulados', 48350)], 'NOMARC S.A.C.', 'Estado de situación financiera al 31 de diciembre de 2024 · total activo 146&nbsp;650 = total pasivo y patrimonio 146&nbsp;650') +
             'Información del primer trimestre de 2025 (sistema periódico): 1. Se registra el asiento de reapertura. 2. El 18 de enero se vende mercadería por S/. 50,000. Se cobra al contado el 60% y el resto de la factura al crédito bajo las siguientes condiciones: (10/15, n/30). '
             '3. El 01 de febrero el cliente cancela la venta del 18 de enero. 4. El 17 de marzo se realizó una venta por S/. 80,000, cobrándose 50% al contado y el saldo en una letra por cobrar a 60 días.<br>'
             'Se pide: 1) registre los asientos en el libro diario (5.50 puntos); 2) prepare el balance de comprobación al 31 de marzo del 2025 (5.20 puntos). Indique el elemento de cada cuenta.',
             sol, 'Diario y balance de sumas 407&nbsp;700; balance de saldos 277&nbsp;700 (iguales al solucionario).', src='PC3 2025-2 · Preg. 1', teo='t-bc-balance t-as-clases t-me-prontopago')

    s += '  <h2 class="ex-group" id="grp-comprobacion-g251">Ciclo 2025-1</h2>\n'
    sol = paso(1, 'Asientos (con las cuentas de la plantilla)') + '\n' + diario(CAZ) + '''
      <p>Venta: rebaja \\(5\\%\\times25\\,000=1\\,250\\); se cobra \\(23\\,750\\). La plantilla trae «Caja» (es Efectivo) y «Rebajas sobre ventas» (Ing-).</p>
''' + paso(2, 'Balance de comprobación') + '\n' + bc(CAZ, 'Casas A&amp;Z S.A.', '31 de enero de 2025', expect=(46600, 43000), ck='sl251') + '''
      <p><b>Con el criterio de 2026-1</b>, la venta al contado pasaría por Cuentas por cobrar comerciales (sumas 23&nbsp;750 en el debe y en el haber, saldo cero): las sumas subirían a 70&nbsp;350 y los saldos seguirían en 43&nbsp;000. La plantilla no tenía esa fila, así que aquí se sigue la plantilla.</p>'''
    s += art('sl-bc-4', '4', 'Casas A&amp;Z: tres operaciones y la plantilla del balance', 1,
             'La empresa Casas A&amp;Z S.A. se dedica a la comercialización de artefactos eléctricos y muebles para el hogar. Tres operaciones de enero de 2025 (sistema periódico): 05 de enero: se compra mercadería al crédito por S/ 18,000. 10 de enero: se vende un juego de sala por S/ 25,000 al contado; se otorga una rebaja del 5%. 15 de enero: se paga S/ 3,600 por el alquiler del local correspondiente a enero.<br>'
             'Se solicita: 1. Registrar los asientos contables. 2. Completar la plantilla del balance de comprobación (cuentas: Compras, Cuentas por pagar comerciales, Caja, Ventas, Rebajas sobre ventas, Alquileres pagados por adelantado CP).',
             sol, 'Sumas 46&nbsp;600 = 46&nbsp;600; saldos 43&nbsp;000 = 43&nbsp;000 (iguales al solucionario).', src='PC3 2025-1 · Preg. 2', teo='t-bc-balance t-me-ventas',
             warn='<b>Sobre el enunciado:</b> el alquiler «correspondiente a enero» pagado el 15 de enero es, en rigor, un gasto del mes (Gasto por alquileres). La plantilla y el solucionario lo ponen como Alquileres pagados por adelantado; el ajuste de fin de mes lo pasaría a gasto. Si te dan plantilla, usa sus cuentas.')

    s += '  <h2 class="ex-group" id="grp-comprobacion-gant">Ciclos anteriores (errores que el balance no detecta)</h2>\n  <p class="grp-note">De las PC3 de ajustes: los dos errores cuadraban en el balance, por eso hubo que encontrarlos leyendo los asientos.</p>\n'
    E = [A('x', 'Por la corrección: la venta era al contado por 32&nbsp;000.', [('Efectivo', 32000)], [('Ventas', 9000), ('Cuentas por cobrar comerciales', 23000)])]
    sol = paso(1, 'Registrado y correcto') + '''
      <div class="tbl"><table><thead><tr><th>Cuenta</th><th>Registrado</th><th>Correcto</th><th>Corrección</th></tr></thead><tbody>
      <tr><td>Efectivo</td><td>—</td><td>32&nbsp;000 debe</td><td>32&nbsp;000 al debe</td></tr>
      <tr><td>Cuentas por cobrar comerciales</td><td>23&nbsp;000 debe</td><td>— (con el criterio de 2026-1, entra y sale: saldo 0)</td><td>23&nbsp;000 al haber</td></tr>
      <tr><td>Ventas</td><td>23&nbsp;000 haber</td><td>32&nbsp;000 haber</td><td>9&nbsp;000 al haber</td></tr></tbody></table></div>
      <p>El asiento original cuadraba (23&nbsp;000 = 23&nbsp;000): el balance no podía detectarlo. La diferencia \\(32\\,000-23\\,000=9\\,000\\) es múltiplo de 9: dígitos cambiados de lugar.</p>
''' + paso(2, 'Asiento de corrección') + '\n' + diario(E)
    s += art('sl-bc-5', '5', 'Venta registrada con dígitos cambiados', 2,
             'El analista contable registró la venta por S/ 32,000 cargando cuentas por cobrar comerciales por S/ 23,000 y abonando a ventas brutas por el mismo monto. Se sabe que la venta fue al contado. Realizar el ajuste necesario.',
             sol, 'Efectivo 32&nbsp;000 / Ventas 9&nbsp;000 y Cuentas por cobrar comerciales 23&nbsp;000 (igual al solucionario).', src='PC3 2024-1 · Caso 5', teo='t-bc-errores t-me-ventas')
    E = [A('x', 'Por la corrección de la compra al contado mal registrada.', [('Compras', 49500)], [('Cuentas por pagar comerciales', 4500), ('Efectivo', 45000)])]
    sol = paso(1, 'Qué pasó') + '''
      <p>Se registró <b>Cuentas por pagar 4&nbsp;500 al debe y Compras 4&nbsp;500 al haber</b>: monto equivocado (4&nbsp;500 en vez de 45&nbsp;000), cuentas equivocadas (no había deuda: fue al contado) y lados invertidos. Aun así cuadraba.</p>
''' + paso(2, 'Corregir en un solo asiento') + '''
      <ul><li>Anular lo mal hecho: Compras 4&nbsp;500 al debe y Cuentas por pagar 4&nbsp;500 al haber.</li><li>Registrar lo correcto: Compras 45&nbsp;000 al debe y Efectivo 45&nbsp;000 al haber.</li><li>Juntos: Compras \\(4\\,500+45\\,000=49\\,500\\).</li></ul>
''' + paso(3, 'Asiento') + '\n' + diario(E)
    s += art('sl-bc-6', '6', 'Compra con monto, cuentas y lados equivocados', 2,
             'El contador registró una compra de mercadería al contado por S/ 45,000; sin embargo, cometió un error al registrar solo S/ 4,500 en cuentas por pagar comerciales (debe) y S/ 4,500 en compras (haber). Registre el ajuste.',
             sol, 'Compras 49&nbsp;500 / Cuentas por pagar comerciales 4&nbsp;500 y Efectivo 45&nbsp;000 (igual al solucionario).', src='PC3 2024-2 · Dato 1', teo='t-bc-errores t-me-compras')
    return s


def interactivo():
    s = '  ' + LEGEND % NOTE + '\n'
    s += '  <div class="box"><h3>Para explorar</h3><p>Mete un error en un diario pequeño y mira si el balance de comprobación lo detecta. Después practica hallando saldos de cuentas T que cambian cada vez.</p></div>\n'
    s += iw('bc-errores', 't-ma', '1. ¿Qué errores detecta el balance?', 'Elige un tipo de error. Verás el diario con el error, el balance de sumas y saldos recalculado y si cuadra o no.')
    s += iw('bc-quiz', '', '2. Práctica: el saldo de la cuenta T', 'Cada vez sale una cuenta T distinta. Halla el saldo y di si es deudor o acreedor.')
    return s


def panels():
    return {'teoria': teoria(), 'ejercicios': ejercicios(), 'ejemplos': ejemplos(), 'solucionarios': solucionarios(), 'interactivo': interactivo()}

SUB = 'Libro mayor, cuentas T, saldos, balance de sumas y saldos, errores · 2 ejercicios'
