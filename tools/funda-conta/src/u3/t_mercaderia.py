"""Tema 2 · Compra y venta de mercadería (abreviatura me)."""
from lib import *

NOTE = 'En «Leer el enunciado», cada color une una frase con el elemento que afecta (ámbar: cuentas del costo de ventas).'
CCV = lambda t: '<span class="u u-ccv">%s</span>' % t


def teoria():
    s = '  ' + LEGEND % NOTE + '\n  <!-- video:mercaderia -->\n'
    s += box_teo('t-me-periodico', 't-mo', '1. Sistema periódico: la cuenta Compras', '''
    <p>El curso usa el <b>sistema periódico</b> (también llamado «de compras y ventas»): durante el año la cuenta <b>Mercadería</b> no se mueve con las compras ni con las ventas. Las compras se acumulan en cuentas de <b>costo de ventas</b> (CCV) y el costo de lo vendido se calcula recién al cierre, con el inventario físico.</p>
    <div class="tbl"><table><thead><tr><th>Cuenta (CCV)</th><th>Qué guarda</th><th>Lado</th></tr></thead><tbody>
    <tr><td class="c-ccv">Compras</td><td>el precio de lista de la mercadería comprada</td><td>debe</td></tr>
    <tr><td class="c-ccv">Fletes sobre compras · Seguros sobre compras · Otros desembolsos sobre compras (aranceles)</td><td>lo que cuesta traer la mercadería hasta el almacén</td><td>debe</td></tr>
    <tr><td class="c-ccv">Devoluciones y rebajas sobre compras</td><td>lo que se devuelve al proveedor o la rebaja que concede</td><td>haber</td></tr>
    <tr><td class="c-ccv">Descuento por pronto pago obtenido</td><td>el descuento por pagar antes del plazo</td><td>haber</td></tr></tbody></table></div>
    <p>Al cierre (eso se ve en la unidad de ajustes):</p>
    <div class="math">\\[\\text{Costo de ventas}=\\az{\\text{inv. inicial}}+\\text{compras}+\\text{fletes y seguros}-\\text{devoluciones y rebajas}-\\text{pronto pago obtenido}-\\az{\\text{inv. final}}\\]</div>
    <p>En el <b>sistema permanente</b>, en cambio, cada compra va directo a Mercadería y cada venta lleva un segundo asiento «Costo de ventas / Mercadería» con el costo del kárdex.</p>''',
        ['¿Es mercadería comprada para vender? → <b>Compras</b> (CCV), no Mercadería.', '¿Es el transporte o seguro de esa compra? → <b>Fletes/Seguros sobre compras</b> (CCV).',
         '¿Se devuelve o se rebaja algo de una compra? → <b>Devoluciones y rebajas sobre compras</b> (CCV, al haber).', 'En una venta, no hay asiento de costo de ventas: solo el de la venta.'],
        ['La cuenta Mercadería sí se mueve en el periódico cuando <b>no</b> hay compra: aportes de los socios, donaciones recibidas o entregadas, robos y pérdidas.',
         'Compras, fletes, devoluciones y pronto pago obtenido son <b>CCV</b>, no Act ni Gas ni Ing. Es el error de elemento más común en las PC.',
         'Si el enunciado da «el costo de lo vendido» en una venta con sistema periódico, ese dato no se usa en el asiento (solo serviría en el permanente).'], 'ex-t-me-periodico')

    s += box_teo('t-me-compras', 't-na', '2. Compras: rebajas, devoluciones, fletes y tránsito', '''
    <ul><li><b>Compra al crédito:</b> Compras / Cuentas por pagar comerciales. Al contado: Compras / Efectivo.</li>
    <li><b>Rebaja en la misma factura</b> (criterio de 2026-1): Compras por el monto <b>bruto</b>, la rebaja al haber en Devoluciones y rebajas sobre compras y la deuda por el neto.</li>
    <li><b>Fletes y seguros de la compra</b> pagados al contado: Fletes sobre compras / Efectivo, en el mismo asiento de la compra o aparte.</li>
    <li><b>Devolución posterior:</b> si todavía debemos, baja la deuda (Cuentas por pagar comerciales / Devoluciones…); si ya pagamos y el proveedor da una <b>nota de crédito</b>, nace un Anticipo a proveedores; si nos devuelve el dinero, entra Efectivo.</li>
    <li><b>Mercadería en tránsito</b> (importación, o pagada y todavía no recibida): se registra en Mercadería en tránsito (Act) con sus fletes y seguros; cuando <b>llega</b> al almacén, pasa a Compras y Fletes sobre compras.</li></ul>''' + diario([
        A('1', 'Por la compra al crédito con una rebaja en la factura (PC3 2026-1).', [('Compras', 50000)], [('Devoluciones y rebajas sobre compras', 8000), ('Cuentas por pagar comerciales', 42000)])]),
        ['Escribe Compras por el valor bruto.', 'Si hay rebaja o devolución, va al haber en Devoluciones y rebajas sobre compras.', 'La contrapartida es lo que realmente se debe o se paga.',
         'Fletes y seguros de la compra: CCV al debe.', 'Si la mercadería no llegó, usa Mercadería en tránsito y pásala a Compras cuando llegue.'],
        ['El flete de una compra es CCV, pero el flete para llevar lo vendido al cliente es <b>Gas</b> (Fletes sobre ventas).',
         'Los fletes «siempre se pagan al contado» (dice un solucionario): si el enunciado dice que se pagaron, sale Efectivo, no aumenta la deuda con el proveedor de la mercadería.',
         'Si había un anticipo al proveedor, al recibir la factura se aplica: Anticipo a proveedores va al <b>haber</b> y solo se debe la diferencia.',
         'Una compra de un activo fijo (computadora, vehículo) no es Compras: va a su cuenta de activo.'], 'ex-t-me-compras')

    s += box_teo('t-me-ventas', 't-ve', '3. Ventas: crédito, contado, rebajas y devoluciones', '''
    <p><b>Criterio del curso (solucionarios 2026-1):</b> toda venta se registra primero completa en <b>Cuentas por cobrar comerciales</b>; lo que se cobra al contado va en un segundo asiento (Efectivo / Cuentas por cobrar comerciales).</p>''' + diario([
        A('1', 'Por la venta de mercadería al contado.', [('Cuentas por cobrar comerciales', 40000)], [('Ventas', 40000)]),
        A('2', 'Por el cobro de la venta.', [('Efectivo', 40000)], [('Cuentas por cobrar comerciales', 40000)])]) + '''
    <ul><li><b>Rebaja en la venta</b> (por volumen, en la misma factura): Ventas por el bruto; la rebaja al debe en Devoluciones y rebajas sobre ventas (Ing-); Cuentas por cobrar por el neto.</li>
    <li><b>Devolución posterior del cliente:</b> Devoluciones y rebajas sobre ventas al debe; al haber, lo que corresponda: Cuentas por cobrar (si todavía debía), Efectivo (si se le devuelve el dinero) o Anticipo de clientes (si queda una nota de crédito para otra compra).</li>
    <li><b>Fletes sobre ventas</b> (llevar la mercadería al cliente): Gas.</li>
    <li><b>Letra por cobrar:</b> si el saldo se documenta con una letra, Letras por cobrar / Cuentas por cobrar comerciales.</li></ul>''',
        ['Venta: Cuentas por cobrar comerciales / Ventas, por el total facturado.', 'Cobro al contado (todo o una parte): Efectivo / Cuentas por cobrar comerciales.',
         'Rebaja o devolución: Devoluciones y rebajas sobre ventas (Ing-) al debe.', 'No hay asiento de costo de ventas (sistema periódico).'],
        ['«Se cobra al contado el 40&nbsp;%»: el asiento de venta es por el <b>100&nbsp;%</b> y el cobro por el 40&nbsp;%. Si lo partes en un solo asiento, la cifra puede estar bien, pero no sigue el criterio de 2026-1.',
         'Devoluciones y rebajas sobre ventas es <b>Ing-</b>, no Gas: un solucionario antiguo la etiqueta «GAS».',
         'Rebaja ≠ pronto pago. La rebaja se da por volumen o por un defecto; el pronto pago, por pagar antes. Confundirlas fue una pregunta de PC3 (2023-2).'], 'ex-t-me-ventas')

    s += box_teo('t-me-prontopago', 't-ma', '4. Descuento por pronto pago', '''
    <p>La condición <b>«a/b, n/c»</b> se lee: <b>a&nbsp;%</b> de descuento si se paga dentro de <b>b días</b>; si no, se paga el total (<b>neto</b>) a los <b>c días</b>. Por ejemplo, 5/15, n/30: 5&nbsp;% si se paga hasta el día 15; si no, el total hasta el día 30.</p>
    <div class="math">\\[\\text{días}=\\text{fecha de pago}-\\text{fecha de la factura}\\qquad \\text{si días}\\le b:\\quad \\ma{\\text{descuento}}=a\\%\\times(\\text{factura}-\\text{devoluciones y rebajas})\\]</div>
    <div class="tbl"><table><thead><tr><th></th><th>Quién lo da</th><th>Cuenta y elemento</th><th>Dónde se presenta</th></tr></thead><tbody>
    <tr><td><b>Obtenido</b> (recibido)</td><td>el proveedor a nosotros</td><td class="c-ccv">Descuento por pronto pago obtenido · CCV · haber</td><td>resta en el costo de ventas</td></tr>
    <tr><td><b>Concedido</b> (otorgado)</td><td>nosotros al cliente</td><td class="c-gas">Descuento por pronto pago concedido · Gas · debe</td><td>en el estado de resultados resta de las ventas brutas</td></tr></tbody></table></div>
    <p>El curso lo basa en la NIIF 15 (ingresos, párrafos 50–51) y la NIC 2 (inventarios, párrafos 10–11).</p>''' + diario([
        A('1', 'Por el pago dentro del plazo de descuento (5&nbsp;% de 42&nbsp;000).', [('Cuentas por pagar comerciales', 42000)], [('Efectivo', 39900), ('Descuento por pronto pago obtenido', 2100)]),
        A('2', 'Por el cobro dentro del plazo (15&nbsp;% de 18&nbsp;000).', [('Efectivo', 15300), ('Descuento por pronto pago concedido', 2700)], [('Cuentas por cobrar comerciales', 18000)])]),
        ['Cuenta los días entre la factura y el pago.', 'Compara con el plazo del descuento (b).', 'Calcula la base: lo que se debe de esa factura, después de devoluciones y rebajas.',
         'Descuento = a&nbsp;% de la base. Lo pagado o cobrado = base − descuento.', 'Obtenido: CCV al haber. Concedido: Gas al debe.'],
        ['Cuenta bien los días: del 22 de enero al 3 de febrero son \\(9+3=12\\) días (enero tiene 31). Del 15 de enero al 13 de marzo son \\(16+28+13=57\\).',
         'El descuento se calcula sobre lo que se paga, <b>no</b> sobre la factura original si hubo devoluciones o rebajas, y no incluye los fletes.',
         'Si se paga solo una parte dentro del plazo, el descuento es sobre esa parte (Ejercicio 2: la mitad de 24&nbsp;000).',
         'Si se paga fuera del plazo, no hay descuento: el asiento es solo Cuentas por pagar / Efectivo.',
         'Criterio del curso: concedido = <b>gasto</b> en el asiento; obtenido = <b>CCV</b>. Hay notas antiguas que dicen «pronto pago recibido → ingreso»: en 2026-1 no se califica así.'], 'ex-t-me-prontopago')

    s += box_teo('t-me-anticipos', 't-az', '5. Anticipos y notas de crédito', '''
    <div class="tbl"><table><thead><tr><th>Situación</th><th>Debe</th><th>Haber</th></tr></thead><tbody>
    <tr><td>Pagamos antes de recibir la mercadería</td><td class="c-act">Anticipo a proveedores</td><td class="c-act">Efectivo</td></tr>
    <tr><td>Llega la factura y se aplica el anticipo</td><td class="c-ccv">Compras</td><td><span class="c-act">Anticipo a proveedores</span> y <span class="c-pas">Cuentas por pagar comerciales</span> (la diferencia)</td></tr>
    <tr><td>El cliente paga antes de recibir</td><td class="c-act">Efectivo</td><td class="c-pas">Anticipo de clientes</td></tr>
    <tr><td>Se cobra una venta aplicando el anticipo del cliente</td><td><span class="c-pas">Anticipo de clientes</span> y <span class="c-act">Efectivo</span></td><td class="c-act">Cuentas por cobrar comerciales</td></tr>
    <tr><td>Devolvemos mercadería pagada y nos dan nota de crédito</td><td class="c-act">Anticipo a proveedores</td><td class="c-ccv">Devoluciones y rebajas sobre compras</td></tr>
    <tr><td>El cliente devuelve y le damos nota de crédito</td><td class="c-ing">Devoluciones y rebajas sobre ventas</td><td class="c-pas">Anticipo de clientes</td></tr></tbody></table></div>''',
        ['¿Quién pagó antes? Si fuimos nosotros, nos deben mercadería (Act). Si fue el cliente, le debemos (Pas).', 'Cuando se entrega la mercadería, el anticipo se cancela por el lado contrario.'],
        ['Anticipo a proveedores = <b>Act</b>; Anticipo de clientes = <b>Pas</b>. Cambiarlos es una trampa clásica.',
         'Un adelanto recibido de un cliente <b>no es venta</b> todavía: la venta se registra cuando se entrega la mercadería.',
         'Una nota de crédito (o nota de abono) «para una compra/venta futura» es un anticipo; si en cambio rebaja una deuda que existe, se carga o abona directamente a Cuentas por pagar o por cobrar.'], 'ex-t-me-anticipos')
    return s


def ejercicios():
    s = '  ' + LEGEND % NOTE + '\n  ' + DIF_LEG + '\n'
    s += ('  <div class="box"><p>Ejercicios de compra y venta de mercadería del material «para practicar» (2025-2 y semana 7), resueltos con el sistema periódico y los criterios de 2026-1. '
          'Cuando el enunciado trae la versión con sistema permanente, se comenta la diferencia al final.</p></div>\n')
    s += errores_tabla([
        ('2', 'Nota al margen: «Descuento por pronto pago recibido → INGRESO»', 'Criterio 2026-1: <b>CCV</b> (resta en el costo de ventas). En el asiento el solucionario sí usa CCV.'),
        ('2 · 6)', 'Venta registrada directo en Efectivo y Cuentas por cobrar', 'Criterio distinto (no es un error): primero Cuentas por cobrar por 70&nbsp;000 y luego el cobro.'),
        ('3 · 14)', 'Cuentas por pagar comerciales 50&nbsp;500 en el periódico', 'Los fletes se pagaron: Cuentas por pagar <b>50&nbsp;000</b> y Efectivo <b>500</b> (así lo hace su propio asiento del permanente).'),
        ('4 · 14)', '«Ingreso por descuento por pronto pago»', 'Descuento por pronto pago obtenido, <b>CCV</b>.'),
    ])
    s += jump([('me1', '1', ''), ('me2', '2', 'bad'), ('me3', '3', 'bad'), ('me4', '4', 'bad')])

    # me1 Realizable
    E = [A('1', '5 de abril. Por la compra al crédito (10/15, n/30) y el flete pagado.', [('Compras', 10000), ('Fletes sobre compras', 2000)], [('Cuentas por pagar comerciales', 10000), ('Efectivo', 2000)]),
         A('2', '18 de abril. Por la devolución al proveedor (baja la deuda).', [('Cuentas por pagar comerciales', 3000)], [('Devoluciones y rebajas sobre compras', 3000)]),
         A('3', '20 de abril. Por el pago del saldo con 10&nbsp;% de pronto pago.', [('Cuentas por pagar comerciales', 7000)], [('Efectivo', 6300), ('Descuento por pronto pago obtenido', 700)]),
         A('4', '20 de abril. Por la venta al crédito (5/10, n/30).', [('Cuentas por cobrar comerciales', 14000)], [('Ventas', 14000)]),
         A('5', '20 de abril. Por el flete para llevar la mercadería al cliente.', [('Fletes sobre ventas', 500)], [('Efectivo', 500)]),
         A('6', '28 de abril. Por la devolución del cliente.', [('Devoluciones y rebajas sobre ventas', 3000)], [('Cuentas por cobrar comerciales', 3000)]),
         A('7', '30 de abril. Por el cobro con 5&nbsp;% de pronto pago.', [('Efectivo', 10450), ('Descuento por pronto pago concedido', 550)], [('Cuentas por cobrar comerciales', 11000)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">a) Abril 5: <span class="u u-ccv">compra al crédito de mercadería</span> por S/. 10,000, bajo condiciones <span class="u u-ma">10/15, n/30</span>, pagándose el <span class="u u-ccv">flete</span> […] por S/. 2,000. · b) Abril 18: <span class="u u-ccv">se devolvió al proveedor</span> mercadería por S/. 3,000. · c) Abril 20: se paga el saldo […]. Se obtiene <span class="u u-ccv">el descuento por pronto pago</span>. · d) Abril 20: se vendió […] <span class="u u-ve">al crédito por S/. 14,000</span>, bajo condiciones <span class="u u-ma">5/10, n/30</span>. Pagamos <span class="u u-ma">fletes para llevar la mercadería hasta los almacenes del cliente</span> por S/. 500. · e) Abril 28: el cliente nos <span class="u u-ve">devuelve</span> mercadería por S/. 3,000. · f) Abril 30: se cobra la factura […]. Se otorga <span class="u u-ma">el descuento por pronto pago</span>.</div>
''' + paso(2, 'Los dos descuentos') + '''
      <ul><li><b>Compra:</b> del 5 al 20 de abril hay 15 días \\(\\le15\\): aplica el 10&nbsp;%. La base es lo que se debe después de la devolución: \\(10\\,000-3\\,000=7\\,000\\). Descuento \\(10\\%\\times7\\,000=700\\); se paga \\(6\\,300\\).</li>
      <li><b>Venta:</b> del 20 al 30 de abril hay 10 días \\(\\le10\\): aplica el 5&nbsp;%. Base \\(14\\,000-3\\,000=11\\,000\\). Descuento \\(5\\%\\times11\\,000=550\\); se cobra \\(10\\,450\\).</li></ul>
      <p>El flete de 2&nbsp;000 no entra en la base del descuento: se le paga a la empresa de transportes, no al proveedor.</p>
''' + paso(3, 'Asientos (sistema periódico)') + '\n' + diario(E) + '''
      <p><b>¿Y en el sistema permanente?</b> La compra iría a Mercadería (12&nbsp;000), la devolución y el pronto pago obtenido bajarían Mercadería, y la venta llevaría además «Costo de ventas / Mercadería» por 10&nbsp;000 (y la devolución del cliente, «Mercadería / Costo de ventas» por 2&nbsp;413).</p>'''
    s += art('me1', '1', 'Realizable S.A.: compra, venta y los dos pronto pagos', 2,
             'Se presentan los siguientes datos y operaciones de la Compañía «Realizable S.A.» realizadas durante el mes de abril del 20X5 (sistema de compras y ventas o periódico):<br>'
             '1) El inventario inicial de mercaderías al 1 de abril asciende a S/. 5,000.<br>2) Las operaciones realizadas durante el mes son las siguientes:<br>'
             'a) Abril 5: compra al crédito de mercadería a «ABC S.A.» por S/. 10,000, bajo condiciones 10/15, n/30, pagándose el flete a la compañía «Transportes y Servicios Portuarios S.A.» por S/. 2,000.<br>'
             'b) Abril 18: se devolvió al proveedor mercadería comprada el 5 de abril por S/. 3,000.<br>c) Abril 20: se paga el saldo de la compra del día 5 de abril. Se obtiene del proveedor el descuento por pronto pago.<br>'
             'd) Abril 20: se vendió mercadería a «XYZ S.A.» al crédito por S/. 14,000, bajo condiciones 5/10, n/30. Pagamos fletes para llevar la mercadería hasta los almacenes del cliente por S/. 500.<br>'
             'e) Abril 28: el cliente nos devuelve mercadería vendida el 20 de abril por S/. 3,000.<br>f) Abril 30: se cobra la factura por la venta del 20/04. Se otorga al cliente el descuento por pronto pago.<br>Se pide: registre las operaciones mediante asientos de diario.',
             sol, 'Los siete asientos de la tabla. Pronto pago obtenido S/&nbsp;700; concedido S/&nbsp;550.', chip='ok', teo='t-me-periodico t-me-prontopago t-me-ventas',
             goto=('ex-me1-1', 'Ver ejemplos similares →'),
             warn='<b>Sobre el solucionario:</b> registra los fletes primero en Cuentas por pagar y luego su pago (dos asientos); aquí van directo a Efectivo. El efecto es el mismo. El inventario inicial no se usa en ningún asiento: sirve para el costo de ventas del cierre.')

    # me2 Ejercicio 2
    E = [A('1', '1 de enero. Por la constitución con aportes en efectivo y mercadería.', [('Efectivo', 35000), ('Mercadería', 15000)], [('Capital social', 50000)]),
         A('2', '2 de enero. Por la compra de vehículos al contado.', [('Vehículos', 12000)], [('Efectivo', 12000)]),
         A('3', '3 de enero. Por la compra al crédito (10/10, n/30) y los fletes y seguros pagados.', [('Compras', 24000), ('Fletes y seguros sobre compras', 1000)], [('Cuentas por pagar comerciales', 24000), ('Efectivo', 1000)]),
         A('4', '4 de enero. Por la compra de muebles al contado.', [('Muebles y enseres', 4600)], [('Efectivo', 4600)]),
         A('5', '5 de enero. Por el pago de la mitad de la compra con 10&nbsp;% de pronto pago.', [('Cuentas por pagar comerciales', 12000)], [('Efectivo', 10800), ('Descuento por pronto pago obtenido', 1200)]),
         A('6', '6 de enero. Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 70000)], [('Ventas', 70000)]),
         A('6a', '6 de enero. Por el cobro del 60&nbsp;% al contado.', [('Efectivo', 42000)], [('Cuentas por cobrar comerciales', 42000)]),
         A('7', '7 de enero. Por la devolución al proveedor (baja la deuda).', [('Cuentas por pagar comerciales', 800)], [('Devoluciones y rebajas sobre compras', 800)]),
         A('8', '20 de enero. Por el cobro de la mitad del crédito con 10&nbsp;% de pronto pago.', [('Efectivo', 12600), ('Descuento por pronto pago concedido', 1400)], [('Cuentas por cobrar comerciales', 14000)]),
         A('9', '31 de enero. Por el pago de los sueldos de enero.', [('Gasto por sueldos', 18400)], [('Efectivo', 18400)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">1. Los socios aportan <span class="u u-az">S/ 35,000 en efectivo y S/ 15,000 en mercadería</span>. · 3. <span class="u u-ccv">Se adquiere al crédito mercadería por 24,000</span>; se pagan <span class="u u-ccv">fletes y seguros por S/ 1,000</span> <span class="u u-ma">(10/10, n/30)</span>. · 5. El 05 de enero se paga <span class="u u-na">la mitad</span> de la compra del 03. · 6. Venta <span class="u u-az">60% al contado</span> y <span class="u u-az">40% al crédito</span> <span class="u u-ma">(10/15, n/30)</span> por <span class="u u-ve">S/ 70,000</span>. · 7. Se <span class="u u-ccv">devuelve mercadería</span> por S/ 800; <span class="u u-na">se disminuye la deuda</span>. · 8. El 20 de enero se cobra <span class="u u-az">la mitad de la venta al crédito</span>.</div>
''' + paso(2, 'Montos y plazos') + '''
      <ul><li><b>5 de enero:</b> se paga la mitad, \\(24\\,000\\div2=12\\,000\\), a los 2 días (\\(\\le10\\)): descuento \\(10\\%\\times12\\,000=1\\,200\\); sale \\(10\\,800\\).</li>
      <li><b>6 de enero:</b> al contado \\(60\\%\\times70\\,000=42\\,000\\); al crédito \\(28\\,000\\).</li>
      <li><b>20 de enero:</b> la mitad del crédito, \\(14\\,000\\), a los 14 días (\\(\\le15\\)): descuento \\(10\\%\\times14\\,000=1\\,400\\); entra \\(12\\,600\\).</li>
      <li><b>7 de enero:</b> todavía se deben 12&nbsp;000, así que la devolución baja la deuda.</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(E) + '\n' + paso(4, 'Preguntas de alternativas') + '''
      <ol><li><b>Asiento del 01-01:</b> se abona Capital social por S/&nbsp;50&nbsp;000 → <b>d)</b>. (La mercadería aportada va a Mercadería, no a Compras; el efectivo se carga.)</li>
      <li><b>Asiento del 02-01:</b> Vehículos al debe y Efectivo al haber por 12&nbsp;000 → <b>c)</b>.</li>
      <li><b>Asiento del 03-01:</b> a) es falsa (en el periódico es Compras, no Mercadería); b) es falsa (los fletes van al debe); c) es falsa (la deuda es 24&nbsp;000: los fletes se pagaron) → <b>d)</b>.</li>
      <li><b>Asiento del 05-01:</b> el descuento es de 1&nbsp;200 y va al haber → <b>c)</b> es la alternativa del solucionario. Ojo: la alternativa lo llama «ingreso»; con el criterio de 2026-1 es una cuenta de costo de ventas (CCV) que va al haber.</li></ol>'''
    s += art('me2', '2', 'Registro con aportes, pronto pago y alternativas', 2,
             'Se pide registrar los asientos contables de las siguientes operaciones (método periódico):<br>1. El 01 de enero se crea la empresa, para lo cual los socios aportan S/ 35,000 en efectivo y S/ 15,000 en mercadería.<br>'
             '2. El 02 de enero se adquieren vehículos por el valor de S/ 12,000. La compra se realizó al contado.<br>3. El 03 de enero se adquiere al crédito mercadería por 24,000 soles. Además, se pagan fletes y seguros por S/ 1,000 (10/10, n/30).<br>'
             '4. El 04 de enero se compran al contado muebles por un valor de S/ 4,600.<br>5. El 05 de enero se paga la mitad de la compra del 03 de enero.<br>'
             '6. El 06 de enero se realiza una venta 60% al contado y 40% al crédito (10/15, n/30) por S/ 70,000.<br>7. El 07 de enero se devuelve mercadería comprada el 03 de enero valorizada en S/ 800. Acuerdan con el proveedor que se disminuya la deuda que se mantenía.<br>'
             '8. El 20 de enero se cobra la mitad de la venta al crédito del 06 de enero.<br>9. El 31 de enero se pagan los sueldos de los trabajadores del mes de enero por S/ 18,400.<br>'
             'Marque la opción correcta:<br>1. En el asiento del 01-01: a) se debita compras brutas por S/15,000; b) se abona efectivo por S/ 50,000; c) se carga capital social por S/ 35,000; d) se abona capital social por S/ 50,000; e) ninguna de las anteriores.<br>'
             '2. En el asiento del 02-01: a) se registra efectivo en el debe y vehículos en el haber; b) se registra vehículos en el haber por S/ 12,000; c) se registra vehículos en el debe por S/ 12,000 y efectivo en el haber por S/ 12,000; d) ninguna de las anteriores.<br>'
             '3. En el asiento del 03-01: a) se registra mercadería en el debe por S/ 24,000; b) se registra fletes sobre compras en el haber por S/ 1,000; c) cuentas por pagar comerciales aumenta en el haber por S/ 25,000; d) ninguna de las anteriores.<br>'
             '4. En el asiento del 05-01: a) se recibe un descuento por pronto pago de S/ 1,600; b) la empresa tiene un gasto por descuento por pronto pago de S/ 1,000 y lo registra en el debe; c) la empresa tiene un ingreso por descuento por pronto pago de S/ 1,200 y lo registra en el haber; d) ninguna de las anteriores.',
             sol, '1 d) · 2 c) · 3 d) · 4 c) (con la salvedad del nombre «ingreso»). Asientos en la tabla.', chip='bad', teo='t-me-prontopago t-me-compras t-me-ventas',
             goto=('ex-me2-1', 'Ver ejemplos similares →'),
             err='<b>En el solucionario:</b> una nota dice «Descuento por pronto pago recibido → INGRESO». Con el criterio de 2026-1 es <b>CCV</b> (resta en el costo de ventas); el propio asiento del solucionario lo etiqueta CCV. La venta del 06-01 se registra directo en Efectivo y Cuentas por cobrar: no es un error, pero en 2026-1 se califica primero por Cuentas por cobrar.')

    # me3 Larusso 13-18
    E = [A('13', '30 de enero. Por la compra de mercadería al contado.', [('Compras', 35000)], [('Efectivo', 35000)]),
         A('14', '30 de enero. Por la compra al crédito y los fletes y seguros pagados.', [('Compras', 50000), ('Fletes y seguros sobre compras', 500)], [('Cuentas por pagar comerciales', 50000), ('Efectivo', 500)]),
         A('15', '31 de enero. Por la compra al contado con rebaja.', [('Compras', 20000)], [('Devoluciones y rebajas sobre compras', 1000), ('Efectivo', 19000)]),
         A('16', '31 de enero. Por la devolución de la compra del 15 de enero, con reembolso.', [('Efectivo', 3000)], [('Devoluciones y rebajas sobre compras', 3000)]),
         A('17', '31 de enero. Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 90000)], [('Ventas', 90000)]),
         A('17a', '31 de enero. Por el cobro de la mitad al contado.', [('Efectivo', 45000)], [('Cuentas por cobrar comerciales', 45000)]),
         A('18', '31 de enero. Por la devolución del cliente, con nota de abono (baja lo que debe).', [('Devoluciones y rebajas sobre ventas', 5000)], [('Cuentas por cobrar comerciales', 5000)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">13. Se adquiere <span class="u u-ccv">mercadería</span> <span class="u u-az">al contado</span> por S/35,000. · 14. Se adquiere <span class="u u-ccv">mercadería</span> <span class="u u-na">al crédito</span> por S/50,000; además <span class="u u-az">se paga</span> S/500 por <span class="u u-ccv">fletes y seguros</span>. · 15. Al contado por S/ 20,000. Se recibe <span class="u u-ccv">una rebaja de S/1000</span>. · 16. Se <span class="u u-ccv">devuelve una compra</span> […] por S/3,000. <span class="u u-az">Se recibe el dinero</span>. · 17. Venta <span class="u u-az">mitad al contado</span> y mitad al crédito por <span class="u u-ve">S/ 90,000</span>. · 18. El cliente <span class="u u-ve">devuelve</span> S/ 5,000; se emite la nota de abono.</div>
''' + paso(2, 'Asientos (sistema periódico)') + '\n' + diario(E) + '''
      <p><b>14:</b> «se paga» el flete: sale de Efectivo; la deuda con el proveedor es solo por la mercadería (50&nbsp;000). <b>15:</b> la rebaja se registra aparte y se paga el neto, \\(20\\,000-1\\,000=19\\,000\\). <b>18:</b> el cliente aún debe la mitad a crédito (45&nbsp;000), así que la nota de abono baja su deuda.</p>
      <p><b>Diferencia con el permanente:</b> allí la compra va a Mercadería y la venta lleva «Costo de ventas 15&nbsp;000 / Mercadería 15&nbsp;000»; la devolución, «Mercadería 500 / Costo de ventas 500». En el periódico esos datos del kárdex no se usan.</p>'''
    s += art('me3', '3', 'Larusso S.A.C.: compras y ventas del 30 y 31 de enero', 2,
             'Registre con el método periódico:<br>13. El 30 de enero se adquiere mercadería al contado por S/35,000.<br>14. El 30 de enero se adquiere mercadería al crédito por S/50,000; además, se paga S/500 por fletes y seguros.<br>'
             '15. El 31 de enero se adquiere mercadería al contado por S/ 20,000. Se recibe una rebaja de S/1000.<br>16. El 31 de enero se devuelve una compra realizada el 15 de enero por S/3,000. Se recibe el dinero correspondiente.<br>'
             '17. El 31 de enero se realiza una venta mitad al contado y mitad al crédito por S/ 90,000. (Permanente: el valor de lo vendido, según kárdex, ascendió a S/15,000.)<br>'
             '18. El 31 de enero el cliente realiza una devolución por S/ 5,000. Se emitió la nota de abono correspondiente. (Permanente: el valor de la mercadería devuelta ascendió a S/500.)',
             sol, 'Los siete asientos de la tabla.', chip='bad', teo='t-me-compras t-me-ventas t-me-periodico', goto=('ex-me3-1', 'Ver ejemplos similares →'),
             err='<b>En el solucionario:</b> en la operación 14 del periódico, Cuentas por pagar comerciales queda en 50&nbsp;500 y no aparece Efectivo. Como el flete se pagó, lo correcto es Cuentas por pagar <b>50&nbsp;000</b> y Efectivo <b>500</b> (su propio asiento del permanente lo hace bien).')

    # me4 TOY variante
    E = [A('1', 'Por la compra con rebaja: 20&nbsp;% al contado, el resto al crédito, y los fletes y seguros pagados.', [('Compras', 10000), ('Fletes y seguros sobre compras', 400)], [('Devoluciones y rebajas sobre compras', 150), ('Efectivo', 2370), ('Cuentas por pagar comerciales', 7880)]),
         A('3', 'Por la venta con rebaja (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 8300), ('Devoluciones y rebajas sobre ventas', 200)], [('Ventas', 8500)]),
         A('3a', 'Por el cobro del 15&nbsp;% al contado.', [('Efectivo', 1245)], [('Cuentas por cobrar comerciales', 1245)]),
         A('14', 'Por el pago al proveedor con descuento por pronto pago.', [('Cuentas por pagar comerciales', 5000)], [('Efectivo', 4800), ('Descuento por pronto pago obtenido', 200)]),
         A('15', 'Por el cobro anticipado al cliente con descuento por pronto pago.', [('Efectivo', 4200), ('Descuento por pronto pago concedido', 300)], [('Cuentas por cobrar comerciales', 4500)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">1. Se adquieren <span class="u u-ccv">500 muñecos a S/.20</span>. Se pagó <span class="u u-az">20% al contado</span> y <span class="u u-na">el resto al crédito</span>. <span class="u u-ccv">Fletes y seguros por S/. 400</span>. Se recibió <span class="u u-ccv">una rebaja sobre compra de S/ 150</span>. · 3. Se venden juguetes por <span class="u u-ve">S/. 8,500</span>; <span class="u u-az">15% al contado</span>. Se otorgó <span class="u u-ve">una rebaja de S/200</span>. · 14. Se paga al proveedor <span class="u u-na">5000</span>; se recibe <span class="u u-ccv">un descuento por pronto pago de S/ 200</span>. · 15. Se recibe el pago […] del cliente por <span class="u u-az">S/4,500</span>; se le otorga <span class="u u-ma">un descuento por pronto pago de S/300</span>.</div>
''' + paso(2, 'Los porcentajes se aplican sobre el neto') + '''
      <ul><li><b>Compra:</b> bruto \\(500\\times20=10\\,000\\); neto \\(10\\,000-150=9\\,850\\). Al contado \\(20\\%\\times9\\,850=1\\,970\\), más fletes: \\(1\\,970+400=2\\,370\\). Al crédito \\(80\\%\\times9\\,850=7\\,880\\).</li>
      <li><b>Venta:</b> neto \\(8\\,500-200=8\\,300\\). Al contado \\(15\\%\\times8\\,300=1\\,245\\); queda por cobrar \\(7\\,055\\).</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(E) + '\n      <p>En la operación 15, «pago por adelantado» quiere decir que el cliente paga <b>antes del vencimiento</b> una deuda que ya tenía (por eso se abona Cuentas por cobrar), no que sea un anticipo.</p>'
    s += art('me4', '4', 'TOY: rebajas en la factura y pronto pago', 2,
             'Registre en el Diario General (método periódico) estas transacciones de la juguetería TOY:<br>1. Se adquieren 500 muñecos a S/. 20 cada uno. Se pagó 20% al contado y el resto al crédito. Se pagaron además fletes y seguros por S/. 400. Por el monto de la operación se recibió una rebaja sobre compra de S/ 150.<br>'
             '3. Se venden juguetes por un monto de S/. 8,500. La venta se realizó 15% al contado y el resto al crédito. Se otorgó una rebaja de S/200.<br>'
             '14. Se paga al proveedor 5000 que se le adeudaba. Por pagar con anticipación a la fecha de vencimiento se recibe un descuento por pronto pago de S/ 200.<br>'
             '15. Se recibe el pago por adelantado del cliente Bang SAC por S/4,500. Se le otorga un descuento por pronto pago de S/300.',
             sol, 'Los cinco asientos de la tabla.', chip='bad', teo='t-me-compras t-me-ventas t-me-prontopago', goto=('ex-me4-1', 'Ver ejemplos similares →'),
             err='<b>En el solucionario:</b> la operación 14 usa «Ingreso por descuento por pronto pago». Con el criterio del curso es <b>Descuento por pronto pago obtenido (CCV)</b>. La venta se parte directo en Efectivo y Cuentas por cobrar (criterio distinto al de 2026-1).')
    return s


def ejemplos():
    s = '  ' + LEGEND % NOTE + '\n  ' + DIF_LEG + '\n'
    s += '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero los ejemplos de la teoría; después, uno o dos parecidos a cada ejercicio, con cifras nuevas que cuadran.</p></div>\n'
    s += jump([('grp-mercaderia-teo', 'Teoría', ''), ('ex-me1-1', '1', ''), ('ex-me2-1', '2', ''), ('ex-me3-1', '3', ''), ('ex-me4-1', '4', '')], 'Ir a los ejemplos del ejercicio')
    s += '  <h2 class="ex-group" id="grp-mercaderia-teo">Ejemplos de la teoría</h2>\n'
    teo = lambda t: [(t, 'Ver la teoría ↑')]
    s += art('ex-t-me-periodico', 'T1', 'Costo de ventas con el sistema periódico', 1,
             'Datos del año: inventario inicial S/&nbsp;20&nbsp;000; Compras 60&nbsp;000; Fletes sobre compras 2&nbsp;000; Devoluciones y rebajas sobre compras 3&nbsp;000; Descuento por pronto pago obtenido 1&nbsp;000; inventario final 18&nbsp;000. Halle el costo de ventas.',
             paso(1, 'Fórmula') + '\n      <div class="math">\\[\\text{CV}=\\az{20\\,000}+60\\,000+2\\,000-3\\,000-1\\,000-\\az{18\\,000}=60\\,000\\]</div>\n      <p>Lo que había más lo que entró (neto de devoluciones y descuentos) menos lo que quedó: eso es lo que salió vendido.</p>',
             'S/&nbsp;60&nbsp;000.', teo='t-me-periodico', goto=teo('t-me-periodico'), cls='ej ex ex-teo')
    E = [A('1', 'Por la compra al crédito con rebaja y el flete pagado.', [('Compras', 30000), ('Fletes sobre compras', 600)], [('Devoluciones y rebajas sobre compras', 1500), ('Cuentas por pagar comerciales', 28500), ('Efectivo', 600)]),
         A('2', 'Por la devolución de mercadería dañada (baja la deuda).', [('Cuentas por pagar comerciales', 2000)], [('Devoluciones y rebajas sobre compras', 2000)])]
    s += art('ex-t-me-compras', 'T2', 'Compra con rebaja, flete y devolución', 1,
             'Se compra mercadería al crédito por S/&nbsp;30&nbsp;000 con una rebaja de 5&nbsp;% en la factura; se paga al contado un flete de S/&nbsp;600. Días después se devuelven S/&nbsp;2&nbsp;000 de mercadería dañada, que el proveedor descuenta de la deuda.',
             paso(1, 'Montos') + '\n      <p>Rebaja \\(5\\%\\times30\\,000=1\\,500\\); deuda \\(28\\,500\\). Después de la devolución se deben \\(26\\,500\\).</p>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los dos asientos de la tabla; quedan por pagar S/&nbsp;26&nbsp;500.', teo='t-me-compras', goto=teo('t-me-compras'), cls='ej ex ex-teo')
    E = [A('1', 'Por la venta al contado con rebaja por volumen (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 22800), ('Devoluciones y rebajas sobre ventas', 1200)], [('Ventas', 24000)]),
         A('2', 'Por el cobro.', [('Efectivo', 22800)], [('Cuentas por cobrar comerciales', 22800)]),
         A('3', 'Por la devolución del cliente con reembolso en efectivo.', [('Devoluciones y rebajas sobre ventas', 3000)], [('Efectivo', 3000)]),
         A('4', 'Por el flete para llevar la mercadería al cliente.', [('Fletes sobre ventas', 350)], [('Efectivo', 350)])]
    s += art('ex-t-me-ventas', 'T3', 'Venta al contado con rebaja y devolución', 2,
             'Se vende mercadería al contado por S/&nbsp;24&nbsp;000 con 5&nbsp;% de rebaja por volumen; se paga un flete de S/&nbsp;350 para entregarla. Una semana después el cliente devuelve S/&nbsp;3&nbsp;000 y se le reembolsa en efectivo.',
             paso(1, 'Montos') + '\n      <p>Rebaja \\(5\\%\\times24\\,000=1\\,200\\); se cobra \\(22\\,800\\).</p>\n' + paso(2, 'Asientos (criterio del curso)') + '\n' + diario(E),
             'Los cuatro asientos de la tabla.', teo='t-me-ventas', goto=teo('t-me-ventas'), cls='ej ex ex-teo')
    E = [A('1', '18 de marzo. Por el pago dentro del plazo (2&nbsp;% de 15&nbsp;000).', [('Cuentas por pagar comerciales', 15000)], [('Efectivo', 14700), ('Descuento por pronto pago obtenido', 300)]),
         A('2', '25 de marzo. Por el cobro fuera del plazo de descuento.', [('Efectivo', 9000)], [('Cuentas por cobrar comerciales', 9000)])]
    s += art('ex-t-me-prontopago', 'T4', '¿Hay descuento o no?', 2,
             'a) El 10 de marzo se compra mercadería al crédito por S/&nbsp;15&nbsp;000 (2/10, n/30) y se paga el 18 de marzo. b) El 5 de marzo se vende al crédito por S/&nbsp;9&nbsp;000 (3/15, n/45) y el cliente paga el 25 de marzo.',
             paso(1, 'Contar los días') + '\n      <ul><li>a) del 10 al 18: 8 días \\(\\le10\\) → descuento \\(2\\%\\times15\\,000=300\\).</li><li>b) del 5 al 25: 20 días \\(>15\\) → sin descuento; paga los 9&nbsp;000 completos.</li></ul>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'a) Descuento obtenido de S/&nbsp;300. b) Sin descuento.', teo='t-me-prontopago', goto=teo('t-me-prontopago'), cls='ej ex ex-teo')
    E = [A('1', 'Por el adelanto al proveedor.', [('Anticipo a proveedores', 6000)], [('Efectivo', 6000)]),
         A('2', 'Por la factura recibida, aplicando el anticipo.', [('Compras', 20000)], [('Anticipo a proveedores', 6000), ('Cuentas por pagar comerciales', 14000)]),
         A('3', 'Por el adelanto recibido de un cliente.', [('Efectivo', 5000)], [('Anticipo de clientes', 5000)]),
         A('4', 'Por la venta entregada, aplicando el anticipo.', [('Cuentas por cobrar comerciales', 12000)], [('Ventas', 12000)]),
         A('5', 'Por el cobro: se aplica el anticipo y se cobra la diferencia.', [('Anticipo de clientes', 5000), ('Efectivo', 7000)], [('Cuentas por cobrar comerciales', 12000)])]
    s += art('ex-t-me-anticipos', 'T5', 'Anticipos de ida y de vuelta', 2,
             'a) Se adelantan S/&nbsp;6&nbsp;000 a un proveedor; luego llega la mercadería con factura de S/&nbsp;20&nbsp;000 y el resto queda al crédito. b) Un cliente adelanta S/&nbsp;5&nbsp;000; luego se le entrega mercadería por S/&nbsp;12&nbsp;000 y paga la diferencia.',
             paso(1, 'Asientos') + '\n' + diario(E) + '\n      <p>Al entregar la mercadería, cada anticipo se cancela por el lado contrario a donde nació.</p>',
             'Los cinco asientos de la tabla.', teo='t-me-anticipos', goto=teo('t-me-anticipos'), cls='ej ex ex-teo')

    s += '  <h2 class="ex-group" id="grp-mercaderia-ej">Parecidos a los ejercicios</h2>\n'
    E = [A('1', '2 de mayo. Por la compra al crédito (5/10, n/30) y el flete pagado.', [('Compras', 20000), ('Fletes sobre compras', 1200)], [('Cuentas por pagar comerciales', 20000), ('Efectivo', 1200)]),
         A('2', '6 de mayo. Por la devolución al proveedor.', [('Cuentas por pagar comerciales', 2000)], [('Devoluciones y rebajas sobre compras', 2000)]),
         A('3', '11 de mayo. Por el pago con 5&nbsp;% de pronto pago.', [('Cuentas por pagar comerciales', 18000)], [('Efectivo', 17100), ('Descuento por pronto pago obtenido', 900)]),
         A('4', '12 de mayo. Por la venta al crédito (2/10, n/30).', [('Cuentas por cobrar comerciales', 25000)], [('Ventas', 25000)]),
         A('5', '12 de mayo. Por el flete de la entrega.', [('Fletes sobre ventas', 700)], [('Efectivo', 700)]),
         A('6', '15 de mayo. Por la devolución del cliente.', [('Devoluciones y rebajas sobre ventas', 4000)], [('Cuentas por cobrar comerciales', 4000)]),
         A('7', '24 de mayo. Por el cobro fuera del plazo de descuento.', [('Efectivo', 21000)], [('Cuentas por cobrar comerciales', 21000)])]
    s += art('ex-me1-1', '1.1', 'Comercial Pino: un descuento sí y otro no', 2,
             '2 de mayo: compra al crédito por S/&nbsp;20&nbsp;000 (5/10, n/30); flete pagado S/&nbsp;1&nbsp;200. 6 de mayo: devuelve S/&nbsp;2&nbsp;000. 11 de mayo: paga el saldo. 12 de mayo: vende al crédito por S/&nbsp;25&nbsp;000 (2/10, n/30) y paga S/&nbsp;700 de flete para entregar. 15 de mayo: el cliente devuelve S/&nbsp;4&nbsp;000. 24 de mayo: el cliente paga.',
             paso(1, 'Plazos') + '\n      <ul><li>Pago: del 2 al 11 de mayo, 9 días \\(\\le10\\): \\(5\\%\\times(20\\,000-2\\,000)=900\\).</li><li>Cobro: del 12 al 24 de mayo, 12 días \\(>10\\): sin descuento; cobra \\(25\\,000-4\\,000=21\\,000\\).</li></ul>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los siete asientos de la tabla.', teo='t-me-prontopago t-me-ventas', goto=[('me1', 'Parecido al ejercicio 1 ↑')], cls='ej ex')
    E = [A('1', '4 de junio. Por la compra al crédito (8/10, n/30) y los fletes pagados.', [('Compras', 30000), ('Fletes sobre compras', 900)], [('Cuentas por pagar comerciales', 30000), ('Efectivo', 900)]),
         A('2', '11 de junio. Por el pago del 40&nbsp;% con descuento.', [('Cuentas por pagar comerciales', 12000)], [('Efectivo', 11040), ('Descuento por pronto pago obtenido', 960)]),
         A('3', '12 de junio. Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 50000)], [('Ventas', 50000)]),
         A('3a', '12 de junio. Por el cobro del 70&nbsp;% al contado.', [('Efectivo', 35000)], [('Cuentas por cobrar comerciales', 35000)]),
         A('4', '2 de julio. Por el cobro del crédito fuera del plazo de descuento.', [('Efectivo', 15000)], [('Cuentas por cobrar comerciales', 15000)])]
    s += art('ex-me2-1', '2.1', 'Pago parcial con descuento y cobro sin descuento', 2,
             '4 de junio: compra al crédito por S/&nbsp;30&nbsp;000 (8/10, n/30) y paga S/&nbsp;900 de fletes. 11 de junio: paga el 40&nbsp;% de la deuda. 12 de junio: vende por S/&nbsp;50&nbsp;000, 70&nbsp;% al contado y el resto (5/15, n/30). 2 de julio: cobra todo el crédito.',
             paso(1, 'Montos y plazos') + '\n      <ul><li>11 de junio: 7 días \\(\\le10\\). Paga \\(40\\%\\times30\\,000=12\\,000\\) con descuento \\(8\\%\\times12\\,000=960\\).</li><li>Crédito de la venta: \\(30\\%\\times50\\,000=15\\,000\\). Del 12 de junio al 2 de julio hay \\(18+2=20\\) días \\(>15\\): sin descuento.</li></ul>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los cinco asientos de la tabla. Siguen pendientes S/&nbsp;18&nbsp;000 con el proveedor.', teo='t-me-prontopago', goto=[('me2', 'Parecido al ejercicio 2 ↑')], cls='ej ex')
    E = [A('1', 'Por la compra al contado con rebaja.', [('Compras', 16000)], [('Devoluciones y rebajas sobre compras', 800), ('Efectivo', 15200)]),
         A('2', 'Por la devolución con reembolso.', [('Efectivo', 1200)], [('Devoluciones y rebajas sobre compras', 1200)]),
         A('3', 'Por la venta (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 40000)], [('Ventas', 40000)]),
         A('3a', 'Por el cobro de la mitad al contado.', [('Efectivo', 20000)], [('Cuentas por cobrar comerciales', 20000)]),
         A('4', 'Por la devolución del cliente con nota de abono (baja lo que debe).', [('Devoluciones y rebajas sobre ventas', 2500)], [('Cuentas por cobrar comerciales', 2500)])]
    s += art('ex-me3-1', '3.1', 'Contado, rebaja, reembolso y nota de abono', 1,
             'Se compra mercadería al contado por S/&nbsp;16&nbsp;000 con rebaja de S/&nbsp;800; luego se devuelven S/&nbsp;1&nbsp;200 y el proveedor reembolsa en efectivo. Se vende por S/&nbsp;40&nbsp;000, mitad al contado y mitad al crédito; el cliente devuelve S/&nbsp;2&nbsp;500 y se le emite una nota de abono.',
             paso(1, 'Asientos') + '\n' + diario(E), 'Los cinco asientos de la tabla.', teo='t-me-compras t-me-ventas', goto=[('me3', 'Parecido al ejercicio 3 ↑')], cls='ej ex')
    E = [A('1', 'Por la compra con rebaja: 25&nbsp;% al contado, el resto al crédito, más el flete pagado.', [('Compras', 12000), ('Fletes sobre compras', 300)], [('Devoluciones y rebajas sobre compras', 400), ('Efectivo', 3200), ('Cuentas por pagar comerciales', 8700)]),
         A('2', 'Por la venta con rebaja (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 9600), ('Devoluciones y rebajas sobre ventas', 400)], [('Ventas', 10000)]),
         A('2a', 'Por el cobro del 30&nbsp;% al contado.', [('Efectivo', 2880)], [('Cuentas por cobrar comerciales', 2880)])]
    s += art('ex-me4-1', '4.1', 'Porcentajes sobre el neto', 2,
             'Se compran 400 unidades a S/&nbsp;30 con una rebaja de S/&nbsp;400; se paga 25&nbsp;% al contado y el resto al crédito, y además un flete de S/&nbsp;300. Se vende por S/&nbsp;10&nbsp;000 con rebaja de S/&nbsp;400, 30&nbsp;% al contado y el resto al crédito.',
             paso(1, 'Montos') + '\n      <ul><li>Compra: \\(400\\times30=12\\,000\\); neto \\(11\\,600\\). Al contado \\(25\\%\\times11\\,600=2\\,900\\), más flete: \\(3\\,200\\). Al crédito \\(8\\,700\\).</li><li>Venta: neto \\(9\\,600\\); al contado \\(30\\%\\times9\\,600=2\\,880\\).</li></ul>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los tres asientos de la tabla.', teo='t-me-compras t-me-ventas', goto=[('me4', 'Parecido al ejercicio 4 ↑')], cls='ej ex')
    return s


def solucionarios():
    s = '  ' + LEGEND % NOTE + '\n'
    s += ('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Operaciones de compra y venta de mercadería de las PC3 (2026-1, 2025-2 y 2025-1) y dos preguntas de corrección de asientos de PC anteriores. '
          'Las operaciones que no son de mercadería de las mismas preguntas están en «Asientos y partida doble».</p>' + DIF_LEG + '</div>\n')
    s += jump([('grp-mercaderia-g261', 'Ciclo 2026-1', 'jump-g'), ('grp-mercaderia-g252', 'Ciclo 2025-2', 'jump-g'), ('grp-mercaderia-g251', 'Ciclo 2025-1', 'jump-g'), ('grp-mercaderia-gant', 'Ciclos anteriores', 'jump-g'),
               ('sl-me-1', '1', ''), ('sl-me-2', '2', ''), ('sl-me-3', '3', ''), ('sl-me-4', '4', ''), ('sl-me-5', '5', '')], 'Ir al problema')

    s += '  <h2 class="ex-group" id="grp-mercaderia-g261">Ciclo 2026-1</h2>\n'
    E = [A('1', '2 de mayo. Por la compra al crédito con rebaja (5/15, n/30).', [('Compras', 50000)], [('Devoluciones y rebajas sobre compras', 8000), ('Cuentas por pagar comerciales', 42000)]),
         A('3', '15 de mayo. Por el pago dentro del plazo (5&nbsp;% de 42&nbsp;000).', [('Cuentas por pagar comerciales', 42000)], [('Efectivo', 39900), ('Descuento por pronto pago obtenido', 2100)]),
         A('4', '18 de junio. Por la venta al contado (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 75000)], [('Ventas', 75000)]),
         A('4a', '18 de junio. Por el cobro de la venta.', [('Efectivo', 75000)], [('Cuentas por cobrar comerciales', 75000)]),
         A('6', '26 de junio. Por la devolución del cliente, con reposición inmediata del efectivo.', [('Devoluciones y rebajas sobre ventas', 17000)], [('Efectivo', 17000)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">El 02 de mayo se <span class="u u-ccv">compra mercadería</span> <span class="u u-na">al crédito</span> por S/ 50,000 con <span class="u u-ccv">una rebaja de S/ 8,000</span>. Además, se tranza una condición comercial de <span class="u u-ma">(5/15, n/30)</span>. · El 15 de mayo se paga la compra pendiente del 02 de mayo. · El 18 de junio se vende mercadería <span class="u u-az">al contado</span> por <span class="u u-ve">S/ 75,000</span>. · El 26 de junio el cliente de la venta del 18 de junio <span class="u u-ve">devuelve S/ 17,000</span>. El cliente <span class="u u-az">exige la reposición del efectivo inmediatamente</span>.</div>
''' + paso(2, 'Pronto pago') + '''
      <p>Del 2 al 15 de mayo hay 13 días \\(\\le15\\): aplica el 5&nbsp;%. La base es lo que se debe, ya sin la rebaja: \\(50\\,000-8\\,000=42\\,000\\).</p>
      <div class="math">\\[\\ma{5\\%\\times42\\,000=2\\,100}\\qquad 42\\,000-2\\,100=39\\,900\\]</div>
''' + paso(3, 'Asientos') + '\n' + diario(E) + '\n      <p>Como al cliente se le devuelve el dinero, la contrapartida de la devolución es <b>Efectivo</b> (un activo que disminuye, por eso va al haber).</p>'
    s += art('sl-me-1', '1', 'Internacional S.A.C.: compra con rebaja, venta y devolución', 2,
             'Transacciones del 2026 de la empresa Internacional S.A.C. (sistema periódico; indique el elemento de cada cuenta). Operaciones de esta parte:<br>'
             '• El 02 de mayo se compra mercadería al crédito por S/ 50,000 con una rebaja de S/ 8,000. Además, se tranza una condición comercial de (5/15, n/30).<br>'
             '• El 15 de mayo se paga la compra pendiente del 02 de mayo.<br>• El 18 de junio se vende mercadería al contado por S/ 75,000.<br>'
             '• El 26 de junio el cliente de la venta del 18 de junio devuelve S/ 17,000. El cliente exige la reposición del efectivo inmediatamente.',
             sol, 'Los cinco asientos de la tabla (0.66 puntos cada uno).', src='PC3 2026-1 · Preg. 2 (parte)', teo='t-me-compras t-me-prontopago t-me-ventas',
             goto=[('sl-as-1', 'Las otras operaciones de esta pregunta →')],
             err='<b>En el solucionario oficial:</b> en la devolución del 26 de junio, Efectivo está etiquetado «Pas». Efectivo es siempre <b>Act</b>; aquí disminuye, por eso va al haber.')

    s += '  <h2 class="ex-group" id="grp-mercaderia-g252">Ciclo 2025-2</h2>\n'
    E = [A('1', '22 de enero. Por la compra aplicando el anticipo; la mercadería llegará el próximo mes.', [('Mercadería en tránsito', 18400)], [('Efectivo', 400), ('Cuentas por pagar comerciales', 14000), ('Anticipo a proveedores', 4000)]),
         A('2', '29 de enero. Por la llegada de la mercadería al almacén.', [('Compras', 18000), ('Fletes y seguros sobre compras', 400)], [('Mercadería en tránsito', 18400)]),
         A('3', '1 de abril. Por la compra al crédito con rebaja (10/30, n/60).', [('Compras', 20000)], [('Devoluciones y rebajas sobre compras', 3000), ('Cuentas por pagar comerciales', 17000)]),
         A('5', '29 de abril. Por el pago dentro del plazo (10&nbsp;% de 17&nbsp;000).', [('Cuentas por pagar comerciales', 17000)], [('Efectivo', 15300), ('Descuento por pronto pago obtenido', 1700)]),
         A('6', '2 de mayo. Por la venta al contado (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 45000)], [('Ventas', 45000)]),
         A('6a', '2 de mayo. Por el cobro de la venta.', [('Efectivo', 45000)], [('Cuentas por cobrar comerciales', 45000)]),
         A('8', '15 de mayo. Por la devolución del cliente, que queda como anticipo.', [('Devoluciones y rebajas sobre ventas', 9000)], [('Anticipo de clientes', 9000)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">1. El 22 de enero se realiza una <span class="u u-ccv">compra de mercadería por S/. 18,000</span> al proveedor con el que se tenía <span class="u u-az">un anticipo de S/ 4,000</span> […], el cual fue aplicado. Adicionalmente, <span class="u u-az">se pagaron al contado</span> <span class="u u-ccv">fletes y seguros por S/. 400</span>. <span class="u u-az">Se espera que la mercadería sea entregada a inicios del siguiente mes</span>. · 2. El 29 de enero <span class="u u-az">llega a los almacenes</span> la mercadería. · 3. El 01 de abril se compra al crédito por S/ 20,000, con <span class="u u-ccv">una rebaja de S/ 3,000</span>, bajo condición <span class="u u-ma">10/30, n/60</span>. · 5. El 29 de abril se paga la compra del 01/04. · 8. El cliente devuelve S/ 9,000 […]. <span class="u u-na">No se le devuelve el efectivo, y queda como anticipo</span>.</div>
''' + paso(2, 'Las decisiones') + '''
      <ul><li><b>22 de enero:</b> la mercadería todavía no llega → <b>Mercadería en tránsito</b> por \\(18\\,000+400=18\\,400\\). Se paga con el anticipo (4&nbsp;000), efectivo para el flete (400) y el resto queda como deuda: \\(18\\,000-4\\,000=14\\,000\\).</li>
      <li><b>29 de enero:</b> al llegar, pasa a Compras y a Fletes y seguros sobre compras (CCV).</li>
      <li><b>29 de abril:</b> del 1 al 29 de abril hay 28 días \\(\\le30\\): descuento \\(10\\%\\times17\\,000=1\\,700\\).</li>
      <li><b>15 de mayo:</b> la nota de crédito al cliente es una deuda con él: Anticipo de clientes (Pas).</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(E)
    s += art('sl-me-2', '2', 'Cía. ABC S.A.C.: tránsito con anticipo, rebaja, pronto pago y devolución', 3,
             'Operaciones de la Cía. ABC S.A.C. del primer semestre de 2025 (sistema periódico; indique el elemento). Operaciones de esta parte:<br>'
             '1. El 22 de enero se realiza una compra de mercadería por S/. 18,000 al proveedor con el que se tenía un anticipo de S/ 4,000 al 31.12.24, el cual fue aplicado. Adicionalmente, se pagaron al contado fletes y seguros por S/. 400. Se espera que la mercadería sea entregada a inicios del siguiente mes.<br>'
             '2. El 29 de enero llega a los almacenes de la empresa la mercadería comprada el 22/01.<br>3. El 01 de abril se compra mercadería al crédito, por S/ 20,000, con una rebaja de S/ 3,000, bajo condición 10/30, n/60.<br>'
             '5. El 29 de abril se paga la compra del 01/04.<br>6. El 02 de mayo se vende mercadería al contado por S/ 45,000.<br>8. El 15 de mayo el cliente devuelve S/ 9,000 por la venta del 02 de mayo. No se le devuelve el efectivo, y queda como anticipo para una futura operación.',
             sol, 'Los siete asientos de la tabla (0.75 puntos cada uno).', src='PC3 2025-2 · Preg. 2 (parte)', teo='t-me-compras t-me-prontopago t-me-anticipos',
             goto=[('sl-as-4', 'Las otras operaciones de esta pregunta →')])

    s += '  <h2 class="ex-group" id="grp-mercaderia-g251">Ciclo 2025-1</h2>\n'
    E = [A('2', '15 de enero. Por la compra al crédito con rebaja de 5&nbsp;% (10/60, n/90).', [('Compras', 100000)], [('Devoluciones y rebajas sobre compras', 5000), ('Cuentas por pagar comerciales', 95000)]),
         A('3', '15 de enero. Por los fletes pagados al contado.', [('Fletes sobre compras', 10000)], [('Efectivo', 10000)]),
         A('4', '1 de febrero. Por la compra al contado.', [('Compras', 40000)], [('Efectivo', 40000)]),
         A('5', '15 de febrero. Por la venta con rebaja de 5&nbsp;% (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 380000), ('Devoluciones y rebajas sobre ventas', 20000)], [('Ventas', 400000)]),
         A('5a', '15 de febrero. Por el cobro del 70&nbsp;% al contado.', [('Efectivo', 266000)], [('Cuentas por cobrar comerciales', 266000)]),
         A('6', '15 de febrero. Por los fletes sobre la venta.', [('Fletes sobre ventas', 6000)], [('Efectivo', 6000)]),
         A('7', '27 de febrero. Por la devolución de la compra del 1 de febrero, con nota de crédito.', [('Anticipo a proveedores', 10000)], [('Devoluciones y rebajas sobre compras', 10000)]),
         A('8', '28 de febrero. Por el pago de la deuda inicial aplicando el anticipo.', [('Cuentas por pagar comerciales', 90000)], [('Anticipo a proveedores', 50000), ('Efectivo', 40000)]),
         A('9', '13 de marzo. Por el pago de la compra del 15 de enero (57 días: 10&nbsp;% de descuento).', [('Cuentas por pagar comerciales', 95000)], [('Efectivo', 85500), ('Descuento por pronto pago obtenido', 9500)]),
         A('10', '13 de abril. Por el cobro del crédito del 15 de febrero, aplicando el anticipo del cliente.', [('Efectivo', 22600), ('Descuento por pronto pago concedido', 11400), ('Anticipo de clientes', 80000)], [('Cuentas por cobrar comerciales', 114000)]),
         A('11', '15 de mayo. Por la importación al crédito.', [('Mercadería en tránsito', 100000)], [('Cuentas por pagar comerciales', 100000)]),
         A('12', '20 de mayo. Por los fletes y seguros de la importación.', [('Mercadería en tránsito', 18000)], [('Efectivo', 18000)]),
         A('13', '30 de mayo. Por la mercadería perdida en el siniestro.', [('Pérdida de mercadería', 10000)], [('Mercadería', 10000)]),
         A('14', '30 de mayo. Por lo que paga el seguro.', [('Efectivo', 8000)], [('Ingreso por recupero de siniestro', 8000)]),
         A('15', '1 de junio. Por la mercadería donada.', [('Gasto por donaciones', 8900)], [('Mercadería', 8900)]),
         A('16', '15 de junio. Por la devolución del cliente con nota de crédito (no se le devuelve el efectivo).', [('Devoluciones y rebajas sobre ventas', 20000)], [('Anticipo de clientes', 20000)]),
         A('17', '20 de junio. Por la donación de mercadería recibida.', [('Mercadería', 12300)], [('Ingreso por donaciones', 12300)]),
         A('18', '28 de junio. Por la llegada de la importación al Callao.', [('Compras', 100000), ('Fletes sobre compras', 10000), ('Seguros sobre compras', 8000)], [('Mercadería en tránsito', 118000)]),
         A('19', '28 de junio. Por los aranceles de la importación.', [('Otros desembolsos sobre compras', 12000)], [('Efectivo', 12000)])]
    sol = paso(1, 'Leer el enunciado (las frases que deciden la cuenta)') + '''
      <div class="lect">15 ene: <span class="u u-ccv">Se aplica una rebaja del 5%</span> […] <span class="u u-ma">10/60 y n/90</span>. · 15 feb: venta […] por S/ 400,000; <span class="u u-ve">rebaja del 5%</span>; <span class="u u-az">70% al contado</span> y 30% al crédito (10/60, n/90). <span class="u u-ma">Fletes sobre la venta</span>. · 27 feb: devolvemos […]. Se recibe <span class="u u-az">la correspondiente nota de crédito (no se recibe el efectivo)</span>. · 28 feb: se paga S/ 90,000 […], <span class="u u-az">se aplica el anticipo a proveedores por S/ 50,000</span>. · 13 abr: el cliente solicita <span class="u u-na">aplicar el anticipo de clientes</span> por S/ 80,000. · 15 may: <span class="u u-az">se importa mercadería</span>. · 30 may: <span class="u u-ma">siniestro</span> […]; <span class="u u-ve">el seguro paga S/ 8,000</span>. · 15 jun: nota de crédito, <span class="u u-na">pero no se le devuelve el efectivo</span>. · 28 jun: <span class="u u-az">la mercadería importada llega</span>; <span class="u u-ccv">aranceles por S/ 12,000</span>.</div>
''' + paso(2, 'Cálculos') + '''
      <ul><li><b>15 feb:</b> rebaja \\(5\\%\\times400\\,000=20\\,000\\); neto \\(380\\,000\\); al contado \\(70\\%\\times380\\,000=266\\,000\\); al crédito \\(114\\,000\\).</li>
      <li><b>13 mar:</b> del 15 de enero al 13 de marzo hay \\(16+28+13=57\\) días \\(\\le60\\): \\(10\\%\\times95\\,000=9\\,500\\).</li>
      <li><b>13 abr:</b> del 15 de febrero al 13 de abril hay \\(13+31+13=57\\) días \\(\\le60\\): \\(10\\%\\times114\\,000=11\\,400\\). Se aplica el anticipo de 80&nbsp;000 y el cliente paga \\(114\\,000-11\\,400-80\\,000=22\\,600\\).</li>
      <li><b>Importación:</b> mientras viaja, todo va a Mercadería en tránsito (\\(100\\,000+10\\,000+8\\,000=118\\,000\\)); al llegar se pasa a Compras, Fletes y Seguros sobre compras.</li></ul>
''' + paso(3, 'Asientos (los números son los del solucionario oficial)') + '\n' + diario(E)
    s += art('sl-me-3', '3', 'Cía. ABC: un semestre completo de mercadería', 3,
             'Cía. ABC usa el sistema periódico. Operaciones del primer semestre del año 20x7 (la reapertura y los acuerdos de junta están en el tema 1):<br>'
             '15 ene: se compra mercadería a la Cía. XYZ por S/ 100,000 al crédito. Se aplica una rebaja del 5%. La condición de crédito es 10/60 y n/90. Se pagan fletes al contado a la Cía. HIJ por S/ 10,000.<br>'
             '01 feb: se compra mercadería al contado por S/ 40,000.<br>15 feb: se vende mercadería por S/ 400,000; por el volumen de venta, se le otorga una rebaja del 5% al cliente; 70% al contado y 30% al crédito (10/60, n/90). Se pagan fletes sobre la venta por S/ 6,000 al contado.<br>'
             '27 feb: devolvemos S/ 10,000 de la mercadería comprada el día 01 feb. Se recibe la correspondiente nota de crédito (no se recibe el efectivo).<br>'
             '28 feb: se paga S/ 90,000 de las cuentas por pagar comerciales del saldo inicial, pero se aplica el anticipo a proveedores por S/ 50,000. Se desembolsa la diferencia.<br>13 mar: se paga la compra del 15 de enero.<br>'
             '13 abr: se cobra la venta (la porción al crédito) del 15 feb. Para esto, el cliente solicita aplicar el «anticipo de clientes» correspondiente al saldo inicial por S/ 80,000.<br>'
             '15 may: se importa mercadería desde Japón por S/ 100,000; la operación ha sido realizada al crédito.<br>20 may: por la importación del 15/05, se paga fletes sobre la compra por S/ 10,000 y seguros por la compra por S/ 8,000, al contado.<br>'
             '30 may: se presentó un siniestro, perdiéndose mercadería por S/ 10,000. El seguro reconoce y paga solo S/ 8,000.<br>01 jun: se dona mercadería a una entidad sin fines de lucro por S/ 8,900.<br>'
             '15 jun: el cliente de la venta del 15 feb devuelve mercadería vendida por S/ 20,000; se había recibido en efectivo de la parte de la venta al contado. Se emite la correspondiente nota de crédito, pero no se le devuelve el efectivo al cliente.<br>'
             '20 jun: se recibe una donación de mercadería valorizada en S/ 12,300.<br>28 jun: la mercadería importada llega al Callao; además, se pagan aranceles por la importación por S/ 12,000.',
             sol, 'Los asientos de la tabla. En la PC cada asiento valía 0.75 y se calificaba «todo o nada».', src='PC3 2025-1 · Preg. 1 (parte)',
             teo='t-me-compras t-me-ventas t-me-prontopago t-me-anticipos', goto=[('sl-as-5', 'La reapertura y la junta de esta pregunta →')],
             warn='<b>Sobre el solucionario oficial:</b> no indica los elementos (aquí se agregan) y registra la venta del 15 de febrero en un solo asiento (Efectivo 266&nbsp;000 y Cuentas por cobrar 114&nbsp;000). Con el criterio de 2026-1 se registra primero completa en Cuentas por cobrar y luego el cobro: por eso aquí aparece el asiento 5a. Las cifras son las mismas.')

    s += '  <h2 class="ex-group" id="grp-mercaderia-gant">Ciclos anteriores (corrección de asientos)</h2>\n  <p class="grp-note">Las PC3 de 2023-2 a 2024-2 fueron de ajustes; estas dos preguntas son de registro de mercadería.</p>\n'
    E = [A('x', 'Por la devolución con rebaja de 6&nbsp;% y el reembolso en efectivo.', [('Devoluciones y rebajas sobre ventas', 6016)], [('Efectivo', 6016)])]
    s += art('sl-me-4', '4', 'Devolución de 80 unidades con rebaja', 1,
             'El 01 de marzo de 2023 uno de los clientes realizó una devolución de 80 unidades sobre las existencias vendidas a S/ 80 (por cada producto) con una rebaja del 6%. Asimismo, se sabe que la venta inicial fue en efectivo y que se devolvió el dinero correspondiente. La operación no fue registrada.',
             paso(1, 'Monto') + '\n      <div class="math">\\[80\\times80=6\\,400\\qquad 6\\%\\times6\\,400=384\\qquad 6\\,400-384=6\\,016\\]</div>\n      <p>Se devuelve lo que el cliente pagó de verdad: el precio con la rebaja.</p>\n' + paso(2, 'Asiento') + '\n' + diario(E),
             'Devoluciones y rebajas sobre ventas 6&nbsp;016 / Efectivo 6&nbsp;016.', src='PC3 2024-1 · Caso 1', teo='t-me-ventas')
    E = [A('x', 'Por la corrección: la rebaja se había registrado como pronto pago.', [('Devoluciones y rebajas sobre ventas', 10000)], [('Descuento por pronto pago concedido', 10000)])]
    s += art('sl-me-5', '5', 'Rebaja registrada como pronto pago', 2,
             'El 14 de marzo se efectuó una venta al contado por S/100,000 y se otorgó una rebaja al cliente del 10% sobre el monto de la venta. El asiento que registró el contador fue: cargo: efectivo S/90,000 y descuento por pronto pago otorgado S/10,000; abono: ventas S/100,000.',
             paso(1, 'Qué debió registrarse') + '\n      <p>Una rebaja sobre el monto de la venta no es pronto pago (nadie pagó antes de un plazo): va a <b>Devoluciones y rebajas sobre ventas</b> (Ing-).</p>\n' + paso(2, 'Comparar') + '''
      <div class="tbl"><table><thead><tr><th>Cuenta</th><th>Registrado</th><th>Correcto</th><th>Corrección</th></tr></thead><tbody>
      <tr><td>Efectivo</td><td>90&nbsp;000 debe</td><td>90&nbsp;000 debe</td><td>—</td></tr>
      <tr><td>Descuento por pronto pago concedido</td><td>10&nbsp;000 debe</td><td>—</td><td>10&nbsp;000 al haber</td></tr>
      <tr><td>Devoluciones y rebajas sobre ventas</td><td>—</td><td>10&nbsp;000 debe</td><td>10&nbsp;000 al debe</td></tr>
      <tr><td>Ventas</td><td>100&nbsp;000 haber</td><td>100&nbsp;000 haber</td><td>—</td></tr></tbody></table></div>
''' + paso(3, 'Asiento de corrección') + '\n' + diario(E),
             'Devoluciones y rebajas sobre ventas 10&nbsp;000 / Descuento por pronto pago concedido 10&nbsp;000.', src='PC3 2023-2 · Dato 7', teo='t-me-ventas t-me-prontopago')
    return s


def interactivo():
    s = '  ' + LEGEND % NOTE + '\n'
    s += '  <div class="box"><h3>Para explorar</h3><p>Calcula un pronto pago cambiando la condición, el día de pago y las devoluciones, y mira el asiento. Después practica con operaciones de mercadería que cambian cada vez.</p></div>\n'
    s += iw('me-pronto', 't-ma', '1. Calculadora de pronto pago', 'Elige si es una compra (descuento obtenido) o una venta (descuento concedido), la condición «a/b, n/c» y el día de pago. Verás si aplica, sobre qué base se calcula y el asiento.')
    s += iw('me-quiz', '', '2. Práctica: compras y ventas con sistema periódico', 'Preguntas con cifras nuevas cada vez: qué cuenta va, cuánto se paga o se cobra y qué elemento tiene.')
    return s


def panels():
    return {'teoria': teoria(), 'ejercicios': ejercicios(), 'ejemplos': ejemplos(), 'solucionarios': solucionarios(), 'interactivo': interactivo()}

SUB = 'Sistema periódico, compras, ventas, pronto pago y anticipos · 4 ejercicios'
