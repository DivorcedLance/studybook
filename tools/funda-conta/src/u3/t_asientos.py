"""Tema 1 · Asientos y partida doble (abreviatura as)."""
from lib import *

T = 'asientos'
NOTE = 'En «Leer el enunciado», cada color une una frase con el elemento que afecta. Las cuentas del haber van sangradas.'

# ---------------------------------------------------------------- TEORÍA
def teoria():
    s = '  ' + LEGEND % NOTE + '\n  <!-- video:asientos -->\n'
    s += box_teo('t-as-cuenta', 't-az', '1. La cuenta: debe, haber y saldo', '''
    <p>Una <b>cuenta</b> es el registro de una sola partida: Efectivo, Mercadería, Cuentas por pagar comerciales, Ventas, Gasto por sueldos… Se dibuja como una <b>T</b>: el lado izquierdo es el <b>debe</b> y el derecho, el <b>haber</b>.</p>
    <ul><li><b>Cargar</b> o <b>debitar</b> una cuenta: anotar un monto en su debe.</li><li><b>Abonar</b> o <b>acreditar</b> una cuenta: anotar un monto en su haber.</li><li><b>Saldo</b>: la diferencia entre lo que suma el debe y lo que suma el haber. Si gana el debe, el saldo es <b>deudor</b>; si gana el haber, es <b>acreedor</b>. Si son iguales, la cuenta está <b>saldada</b> (saldo cero).</li></ul>
    <div class="ctas-t"><div class="cta-t"><div class="t-nom c-act">Efectivo</div><div class="t-dh"><span>Debe</span><span>Haber</span></div><div class="t-cuerpo"><div class="t-d"><span>35&nbsp;500</span><span>25&nbsp;000</span></div><div class="t-h"><span>500</span><span>3&nbsp;500</span><span>1&nbsp;500</span></div></div><div class="t-saldo t-sum"><span>60&nbsp;500</span><span>5&nbsp;500</span></div><div class="t-saldo"><span>55&nbsp;000</span><span></span></div></div></div>
    <p>En Efectivo, el debe junta lo que <b>entra</b> (60&nbsp;500) y el haber lo que <b>sale</b> (5&nbsp;500). Saldo deudor: \\(60\\,500-5\\,500=55\\,000\\).</p>
    <p>Las cuentas se agrupan en <b>reales</b> (bienes, derechos y obligaciones: las del estado de situación financiera), <b>nominales</b> (ingresos y gastos: aumentan o disminuyen el patrimonio y se cierran al final del año) y <b>de orden</b> (control, sin efecto en el patrimonio).</p>''',
        ['Ubica la cuenta y dibuja su T.', 'Anota cada monto del lado que corresponde (con el número de asiento entre paréntesis).',
         'Suma cada lado.', 'Resta: el lado mayor menos el menor. Ese es el saldo, y se dice de qué lado quedó.'],
        ['«Debe» y «haber» son solo <b>izquierda</b> y <b>derecha</b>. No significan «lo que debo» ni «lo que tengo».',
         'El saldo se escribe del lado que <b>gana</b>: Efectivo con más entradas que salidas tiene saldo deudor.',
         'Una cuenta de activo con saldo acreedor (por ejemplo, Efectivo negativo) casi siempre delata un error de registro.'], 'ex-t-as-cuenta')

    s += box_teo('t-as-reglas', 't-na', '2. Partida doble: reglas de cargo y abono', '''
    <p>Toda transacción toca <b>al menos dos cuentas</b> y en cada asiento la suma del debe es igual a la suma del haber. Eso mantiene siempre la ecuación contable:</p>
    <div class="math">\\[\\az{\\text{Activo}}=\\na{\\text{Pasivo}}+\\mo{\\text{Patrimonio}}\\qquad\\text{Total cargos}=\\text{Total abonos}\\]</div>
    <p>Qué lado aumenta cada cuenta depende de su elemento:</p>
    <div class="tbl"><table><thead><tr><th>Elemento</th><th>Aumenta por el</th><th>Disminuye por el</th><th>Saldo normal</th></tr></thead><tbody>
    <tr><td class="c-act">Activo (Act)</td><td>debe</td><td>haber</td><td>deudor</td></tr>
    <tr><td class="c-act">Activo que resta (Act-): depreciación acumulada, estimación de cobranza dudosa</td><td>haber</td><td>debe</td><td>acreedor</td></tr>
    <tr><td class="c-pas">Pasivo (Pas)</td><td>haber</td><td>debe</td><td>acreedor</td></tr>
    <tr><td class="c-pn">Patrimonio (Pn)</td><td>haber</td><td>debe</td><td>acreedor</td></tr>
    <tr><td class="c-ing">Ingreso (Ing)</td><td>haber</td><td>—</td><td>acreedor</td></tr>
    <tr><td class="c-ing">Ingreso que resta (Ing-): devoluciones y rebajas sobre ventas</td><td>debe</td><td>—</td><td>deudor</td></tr>
    <tr><td class="c-gas">Gasto (Gas): sueldos, alquileres… y también la cuenta <b>Costo de ventas</b></td><td>debe</td><td>—</td><td>deudor</td></tr>
    <tr><td class="c-ccv">Cuentas del costo de ventas (CCV): compras, fletes sobre compras</td><td>debe</td><td>—</td><td>deudor</td></tr>
    <tr><td class="c-ccv">CCV que resta: devoluciones y rebajas sobre compras, pronto pago obtenido</td><td>haber</td><td>—</td><td>acreedor</td></tr>
    </tbody></table></div>
    <p><b>¿Por qué?</b> El activo está a la izquierda de la ecuación, así que crece por la izquierda (debe); pasivo y patrimonio están a la derecha y crecen por la derecha (haber). Un ingreso hace crecer el patrimonio, por eso va al haber; un gasto lo reduce, por eso va al debe.</p>''',
        ['Pregunta: ¿qué cuentas cambian con esta operación? (mínimo dos).', 'Pon a cada una su elemento.',
         '¿Aumenta o disminuye?', 'Con la tabla, decide el lado: aumento de Act/Gas/CCV → debe; aumento de Pas/Pn/Ing → haber; las disminuciones, al revés.',
         'Comprueba que debe = haber.'],
        ['El truco para recordar: <b>A</b>ctivo, <b>G</b>asto y <b>C</b>osto aumentan por el <b>debe</b>; todo lo demás aumenta por el haber.',
         'Las cuentas «que restan» (Act-, Ing- y las CCV que rebajan el costo) funcionan <b>al revés</b> de su grupo: la depreciación acumulada crece por el haber; las devoluciones sobre ventas crecen por el debe.',
         'Si un asiento no cuadra, hay un error. Pero que cuadre no prueba que esté bien: puedes haber usado una cuenta equivocada del mismo lado.'], 'ex-t-as-reglas')

    s += box_teo('t-as-elemento', 't-mo', '3. El elemento de cada cuenta (criterio del curso)', '''
    <p>En las PC del curso, cada línea del asiento lleva su <b>elemento</b>: <span class="el act">Act</span> <span class="el act">Act-</span> <span class="el pas">Pas</span> <span class="el pn">Pn</span> <span class="el ing">Ing</span> <span class="el ing">Ing-</span> <span class="el gas">Gas</span> <span class="el ccv">CCV</span>. En la PC3 de 2026-1 la rúbrica daba el puntaje solo si cuenta, cifra y elemento estaban bien y descontaba 0.25 por asiento (cada asiento valía 0.66 a 0.75) si el elemento faltaba o estaba mal.</p>
    <div class="tbl"><table><thead><tr><th>Elemento</th><th>Cuentas típicas de esta unidad</th></tr></thead><tbody>
    <tr><td><span class="el act">Act</span></td><td>Efectivo, Cuentas por cobrar comerciales, Cuentas por cobrar diversas, Cuentas por cobrar al personal, Letras por cobrar, Entregas a rendir cuenta, Anticipo a proveedores, Mercadería, Mercadería en tránsito, Gastos pagados por adelantado, Terrenos, Maquinaria y equipo, Muebles y enseres</td></tr>
    <tr><td><span class="el act">Act-</span></td><td>Depreciación acumulada, Estimación de cobranza dudosa</td></tr>
    <tr><td><span class="el pas">Pas</span></td><td>Cuentas por pagar comerciales, Otras cuentas por pagar, Tributos por pagar, Sueldos por pagar, Dividendos por pagar, Préstamo por pagar, Intereses por pagar, Anticipo de clientes, Alquiler cobrado por adelantado</td></tr>
    <tr><td><span class="el pn">Pn</span></td><td>Capital social, Reserva legal, Resultados acumulados</td></tr>
    <tr><td><span class="el ing">Ing</span></td><td>Ventas, Ingreso por donaciones, Ganancia por venta de activo fijo</td></tr>
    <tr><td><span class="el ing">Ing-</span></td><td>Devoluciones y rebajas sobre ventas</td></tr>
    <tr><td><span class="el gas">Gas</span></td><td>Gasto por sueldos, Viáticos, Descuento por pronto pago concedido, Fletes sobre ventas, Gasto por intereses, Gasto por donaciones, Pérdida de mercadería</td></tr>
    <tr><td><span class="el ccv">CCV</span></td><td>Compras, Fletes sobre compras, Seguros sobre compras, Devoluciones y rebajas sobre compras, Descuento por pronto pago obtenido</td></tr>
    </tbody></table></div>''',
        ['Lee el nombre de la cuenta y pregúntate: ¿es algo que la empresa <b>tiene</b> o le <b>deben</b> (Act), algo que <b>debe</b> (Pas), de los <b>socios</b> (Pn), lo que <b>gana</b> (Ing) o lo que <b>consume</b> (Gas)?',
         'Si la cuenta corrige a otra (resta en el estado), lleva el signo «-»: Act- o Ing-.',
         'Si la cuenta forma el costo de la mercadería en el sistema periódico, es CCV.'],
        ['<b>Efectivo es siempre Act</b>, aunque esté en el haber (porque sale dinero). Un solucionario de 2026-1 lo etiquetó «Pas»: es una errata.',
         '<b>Depreciación acumulada es Act-</b>, no Pas ni Act: es un activo que resta. Otra errata frecuente de los solucionarios es ponerle «Act».',
         '<b>Anticipo a proveedores</b> es Act (nos deben mercadería); <b>Anticipo de clientes</b> es Pas (debemos mercadería).',
         '<b>Devoluciones y rebajas sobre ventas</b> es Ing- (no Gas). <b>Pronto pago concedido</b> es Gas; <b>pronto pago obtenido</b> es CCV (no Ing).',
         'Compras, Fletes sobre compras y Devoluciones sobre compras son CCV, no Act: en el sistema periódico no tocan la cuenta Mercadería durante el año.'], 'ex-t-as-elemento')

    s += box_teo('t-as-diario', 't-az', '4. El libro diario y las partes del asiento', '''
    <p>El <b>libro diario</b> registra las transacciones en <b>orden cronológico</b>, cada una como un <b>asiento</b>: la representación de la transacción con sus cargos, sus abonos y una explicación corta llamada <b>glosa</b>. Su ventaja: muestra en un solo lugar todo lo de cada transacción y ayuda a no olvidar un cargo o un abono.</p>
    <p>Partes del asiento: fecha, número de asiento, nombre de la cuenta (primero las del debe y luego, sangradas, las del haber), elemento, columna debe, columna haber y glosa. Es <b>simple</b> si tiene un cargo y un abono, y <b>compuesto</b> si tiene más.</p>''' + diario([A('1', '1 de febrero. Por el aporte de los socios en efectivo.', [('Efectivo', 5000)], [('Capital social', 5000)])]),
        ['Escribe la fecha y el número del asiento.', 'Escribe las cuentas del <b>debe</b> con su elemento y monto.',
         'Debajo, sangradas, las cuentas del <b>haber</b> con su elemento y monto.', 'Suma: debe = haber.', 'Escribe la glosa: «Por …».'],
        ['Primero van todas las cuentas del debe y después las del haber, aunque el enunciado las mencione en otro orden.',
         'Un asiento puede tener varias cuentas en cada lado (asiento compuesto): por ejemplo, una venta cobrada en parte al contado y en parte con letra.',
         'Cada transacción lleva su propio asiento. Si el enunciado dice «se vende… y luego se cobra», son dos asientos.'], 'ex-t-as-diario')

    s += box_teo('t-as-clases', 't-mo', '5. Clases de asiento: apertura y reapertura', '''
    <p>Por su origen, los asientos son de: <b>apertura</b> (el primero, cuando nace la empresa con los aportes), <b>reapertura</b> (al inicio de cada año, con los saldos del estado de situación financiera del cierre anterior), <b>operación</b> (las transacciones del año), <b>ajuste</b> (para que los saldos sean reales al cierre), <b>reversión o extorno</b> (asiento inverso que anula uno anterior) y <b>cierre</b> (al final del periodo).</p>
    <p>En la <b>reapertura</b> cada cuenta vuelve a su lado normal: los activos al <b>debe</b>; las cuentas Act- (depreciación acumulada, estimación de cobranza dudosa), los pasivos y el patrimonio al <b>haber</b>.</p>
    <p>El cierre sigue este orden en el curso: impuesto a la renta, gastos, ingresos, resultado, dividendos, reserva legal y, al final, las cuentas del balance (que son la base de la reapertura siguiente).</p>''',
        ['Copia cada cuenta del estado de situación financiera inicial.', 'Activos: al debe.', 'Depreciación acumulada y estimación: al haber, con monto positivo.',
         'Pasivos y patrimonio: al haber.', 'Comprueba: total debe = total haber.'],
        ['En el estado la depreciación acumulada aparece con signo menos (−1&nbsp;050). En el asiento <b>no</b> se escribe negativa en el debe: va al <b>haber</b> con 1&nbsp;050.',
         'Por eso el total del asiento de reapertura <b>no</b> es el total activo: es el total activo más la depreciación acumulada. En Muletas (PC3 2026-1): \\(530\\,000+1\\,050=531\\,050\\).',
         'La reapertura vale puntaje en las PC (1 punto en 2026-1 y 2025-2) y su elemento se califica cuenta por cuenta: no olvides poner Act- a la depreciación.'], 'ex-t-as-clases')

    s += box_teo('t-as-operaciones', 't-ve', '6. Operaciones frecuentes que no son de mercadería', '''
    <div class="tbl"><table><thead><tr><th>Operación</th><th>Debe</th><th>Haber</th></tr></thead><tbody>
    <tr><td>Aporte de los socios</td><td class="c-act">Efectivo, Mercadería, Inmuebles…</td><td class="c-pn">Capital social</td></tr>
    <tr><td>Préstamo recibido</td><td class="c-act">Efectivo</td><td class="c-pas">Préstamo por pagar (CP lo de los próximos 12 meses; LP el resto)</td></tr>
    <tr><td>Pago de una cuota e intereses</td><td><span class="c-pas">Préstamo por pagar</span> y <span class="c-gas">Gasto por intereses</span></td><td class="c-act">Efectivo</td></tr>
    <tr><td>Adelanto a un proveedor</td><td class="c-act">Anticipo a proveedores</td><td class="c-act">Efectivo</td></tr>
    <tr><td>Adelanto recibido de un cliente</td><td class="c-act">Efectivo</td><td class="c-pas">Anticipo de clientes</td></tr>
    <tr><td>Donación recibida</td><td class="c-act">Efectivo o Mercadería</td><td class="c-ing">Ingreso por donaciones</td></tr>
    <tr><td>Donación entregada</td><td class="c-gas">Gasto por donaciones</td><td class="c-act">Efectivo o Mercadería</td></tr>
    <tr><td>Dinero entregado para un viaje</td><td class="c-act">Entregas a rendir cuenta</td><td class="c-act">Efectivo</td></tr>
    <tr><td>Rendición del viaje</td><td><span class="c-gas">Viáticos</span> (gastos aprobados), <span class="c-act">Efectivo</span> (lo devuelto), <span class="c-act">Cuentas por cobrar al personal</span> (lo personal o rechazado)</td><td class="c-act">Entregas a rendir cuenta</td></tr>
    <tr><td>Junta acuerda dividendos</td><td class="c-pn">Resultados acumulados</td><td class="c-pas">Dividendos por pagar</td></tr>
    <tr><td>Pago de los dividendos</td><td class="c-pas">Dividendos por pagar</td><td class="c-act">Efectivo</td></tr>
    <tr><td>Venta de un activo fijo</td><td><span class="c-act">Cuentas por cobrar diversas</span> y <span class="c-act">Depreciación acumulada</span></td><td><span class="c-act">el activo (a su costo)</span> y <span class="c-ing">Ganancia por venta de activo fijo</span></td></tr>
    </tbody></table></div>
    <p>En la venta de un activo fijo, la ganancia es el precio menos el valor en libros:</p>
    <div class="math">\\[\\ve{\\text{Ganancia}}=\\text{precio de venta}-(\\az{\\text{costo}}-\\az{\\text{depreciación acumulada}})\\]</div>''',
        ['Identifica qué recibe o entrega la empresa (dinero, un bien, una promesa).', '¿Es algo que se tiene (Act), que se debe (Pas), de los socios (Pn), una ganancia (Ing) o un consumo (Gas)?',
         'Arma el asiento con la tabla y comprueba el cuadre.'],
        ['<b>Entregas a rendir cuenta</b> es un activo, no un gasto: el gasto aparece recién cuando el trabajador rinde y presenta comprobantes. Lo personal (regalos, city tours, entradas a conciertos) no es gasto de la empresa: el trabajador lo debe (<b>Cuentas por cobrar al personal</b>).',
         'Lo comprado al crédito que <b>no es mercadería</b> (una computadora, un servicio) va a <b>Otras cuentas por pagar</b>, no a Cuentas por pagar comerciales.',
         'Los dividendos <b>no son gasto</b>: se descuentan de Resultados acumulados. Los intereses sí son gasto (financiero).',
         'Una venta de activo fijo «al contado» sigue el mismo criterio de la venta de mercadería: primero <b>Cuentas por cobrar diversas</b> y luego Efectivo (así lo resuelve la PC3 2026-1).',
         'Al dar de baja el activo vendido, la depreciación acumulada se elimina por el <b>debe</b> (es Act-: disminuye por el debe).'], 'ex-t-as-operaciones')
    return s


# ---------------------------------------------------------------- EJERCICIOS
def ejercicios():
    s = '  ' + LEGEND % NOTE + '\n  ' + DIF_LEG + '\n'
    s += ('  <div class="box"><p>Ejercicios de registro del material «para practicar» del curso (2025-2 y extras de la semana 7). Se resuelven con los criterios de 2026-1: elemento en cada línea, sistema periódico y venta al contado primero por cuentas por cobrar. '
          'En los problemas de texto, el primer paso es leer el enunciado marcando cada dato con el color de su elemento.</p></div>\n')
    s += errores_tabla([
        ('1 · i)', 'Devoluciones y rebajas sobre ventas como <b>GAS</b>', 'Es <b>Ing-</b>: resta de las ventas, no es un gasto.'),
        ('1 · b)', 'Venta registrada directo a Efectivo y Cuentas por cobrar', 'No es un error, es otro criterio. En 2026-1 la venta se registra completa en Cuentas por cobrar y luego se cobra la parte al contado.'),
        ('2 · 5)', 'Ingreso por «Venta diferida»', 'Correcto como idea (es un pasivo). El curso usa el nombre <b>Anticipo de clientes</b>.'),
    ])
    s += jump([('as1', '1', 'bad'), ('as2', '2', ''), ('as3', '3', '')])

    # ---- as1 TOY
    A1 = [
        A('a', 'Por la compra de 500 muñecos a S/&nbsp;20 (20&nbsp;% al contado) y el pago de fletes y seguros.',
          [('Compras', 10000), ('Fletes sobre compras', 400)], [('Efectivo', 2400), ('Cuentas por pagar comerciales', 8000)]),
        A('b1', 'Por la venta de juguetes (se registra completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 8500)], [('Ventas', 8500)]),
        A('b2', 'Por el cobro del 15&nbsp;% al contado.', [('Efectivo', 1275)], [('Cuentas por cobrar comerciales', 1275)]),
        A('c', 'Por la compra de una computadora al contado.', [('Equipos de cómputo', 4500)], [('Efectivo', 4500)]),
        A('d', 'Por el pago del recibo de electricidad.', [('Gasto por luz', 1500)], [('Efectivo', 1500)]),
        A('e', 'Por la donación recibida en efectivo.', [('Efectivo', 1200)], [('Ingreso por donaciones', 1200)]),
        A('f', 'Por el alquiler cobrado por adelantado por dos años.', [('Efectivo', 24000)], [('Alquiler cobrado por adelantado', 24000)]),
        A('g', 'Por el pago adelantado de publicidad por dos años.', [('Publicidad pagada por adelantado', 10000)], [('Efectivo', 10000)]),
        A('h', 'Por la devolución al proveedor; la nota de abono se aplicará a una compra futura.', [('Anticipo a proveedores', 500)], [('Devoluciones y rebajas sobre compras', 500)]),
        A('i', 'Por la devolución del cliente; la nota de abono se aplicará a una venta futura.', [('Devoluciones y rebajas sobre ventas', 1000)], [('Anticipo de clientes', 1000)]),
    ]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">a) Se adquieren <span class="u u-ccv">500 muñecos a S/.20</span> cada uno. Se pagó <span class="u u-az">20% al contado</span> y <span class="u u-na">el resto al crédito</span>. Se pagaron además <span class="u u-ccv">fletes y seguros por S/. 400</span>. · b) Se venden juguetes por <span class="u u-ve">S/. 8,500</span> […] <span class="u u-az">15% al contado</span>. · f) La juguetería <span class="u u-na">recibió S/. 24,000 por dos años</span> de alquiler. · h) El proveedor emite <span class="u u-az">la nota de abono</span>, aplicada contra una compra futura. · i) La juguetería emite <span class="u u-na">la nota de abono</span>, aplicada contra una venta futura.</div>
      <p>Sistema periódico: la mercadería comprada va a <b>Compras</b> (CCV), no a Mercadería. Lo que se cobra o paga «por adelantado» por un servicio futuro es un activo (si pagamos) o un pasivo (si cobramos), no un gasto ni un ingreso todavía.</p>
''' + paso(2, 'Calcular los montos') + '''
      <ul><li>a) Compra: \\(500\\times20=10\\,000\\). Al contado: \\(20\\%\\times10\\,000=2\\,000\\); con los fletes salen \\(2\\,000+400=2\\,400\\) de Efectivo. Al crédito: \\(10\\,000-2\\,000=8\\,000\\).</li><li>b) Al contado: \\(15\\%\\times8\\,500=1\\,275\\); queda por cobrar \\(8\\,500-1\\,275=7\\,225\\).</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(A1) + '''
      <p><b>Por qué cada uno:</b> c) la computadora es un activo fijo que dura años, no un gasto. f) el alquiler cobrado por adelantado es una obligación: debemos dos años de uso del local (Pas). g) la publicidad pagada por adelantado es un derecho a recibir el servicio (Act). h) la nota de abono del proveedor es dinero a nuestro favor para la próxima compra: <b>Anticipo a proveedores</b>. i) la nota de abono al cliente es una deuda con él: <b>Anticipo de clientes</b>.</p>'''
    s += art('as1', '1', 'Juguetería TOY: asientos de todo tipo', 2,
             'Se presentan algunos ejemplos de transacciones de la juguetería TOY para que las registre en el Diario General (método periódico):<br>'
             'a) <b>Compra de mercadería.</b> Se adquieren 500 muñecos a S/&nbsp;20 cada uno. Se pagó 20&nbsp;% al contado y el resto al crédito. Se pagaron además fletes y seguros por S/&nbsp;400.<br>'
             'b) <b>Venta de mercadería.</b> Se venden juguetes por un monto de S/&nbsp;8&nbsp;500. La venta se realizó 15&nbsp;% al contado y el resto al crédito.<br>'
             'c) <b>Adquisición de activo fijo.</b> Se adquiere una computadora por S/&nbsp;4&nbsp;500 al contado.<br>'
             'd) <b>Gasto.</b> Se desembolsa S/&nbsp;1&nbsp;500 para cancelar el recibo de electricidad.<br>'
             'e) <b>Ingreso.</b> Se recibe una donación en efectivo por S/&nbsp;1&nbsp;200.<br>'
             'f) <b>Crédito diferido.</b> La juguetería alquiló una parte de su local a la empresa Woody. Por este concepto recibió S/&nbsp;24&nbsp;000 por dos años.<br>'
             'g) <b>Gastos pagados por adelantado.</b> Se cancela publicidad por S/&nbsp;10&nbsp;000. El contrato tiene vigencia de 2 años.<br>'
             'h) <b>Devoluciones sobre compras.</b> Se devuelve al proveedor juguetes adquiridos anteriormente por S/&nbsp;500. El proveedor emite la respectiva nota de abono, la cual será aplicada contra una compra futura.<br>'
             'i) <b>Devoluciones sobre ventas.</b> Un cliente le devuelve a la juguetería juguetes vendidos en días anteriores por S/&nbsp;1&nbsp;000. La juguetería emite la nota de abono correspondiente, la cual será aplicada contra una venta futura.',
             sol, 'Los diez asientos de la tabla (la venta b) son dos asientos con el criterio del curso).', chip='bad',
             teo='t-as-reglas t-as-elemento t-as-operaciones', goto=('ex-as1-1', 'Ver ejemplos similares →'),
             err='<b>En el solucionario:</b> la devolución sobre ventas (i) aparece como «GAS». Es <b>Ing-</b>: no es un consumo de la empresa, es una venta que se deshace y resta de las ventas brutas. Además, la venta b) se registra directo en Efectivo 1&nbsp;275 y Cuentas por cobrar 7&nbsp;225: con el criterio de 2026-1 primero va completa a Cuentas por cobrar y luego se registra el cobro.')

    # ---- as2 Larusso 1-12
    A2 = [
        A('1', '1 de enero. Por la constitución de la empresa con aportes en efectivo, mercadería e inmuebles.',
          [('Efectivo', 350000), ('Mercadería', 200000), ('Inmuebles', 500000)], [('Capital social', 1050000)]),
        A('2', '2 de enero. Por la compra de maquinaria y equipo al contado.', [('Maquinaria y equipo', 100000)], [('Efectivo', 100000)]),
        A('3', '3 de enero. Por la compra de equipos de cómputo al crédito.', [('Equipos de cómputo', 15000)], [('Otras cuentas por pagar', 15000)]),
        A('4', '5 de enero. Por la compra de acciones para especular con su cotización.', [('Inversiones en valores CP', 45000)], [('Efectivo', 45000)]),
        A('5', '15 de enero. Por el dinero recibido como reserva de mercadería que se entregará en marzo.', [('Efectivo', 32000)], [('Anticipo de clientes', 32000)]),
        A('6', '16 de enero. Por el adelanto pagado al proveedor por una compra de mercadería.', [('Anticipo a proveedores', 10000)], [('Efectivo', 10000)]),
        A('7', '18 de enero. Por el pago de los equipos de cómputo comprados el 3 de enero.', [('Otras cuentas por pagar', 15000)], [('Efectivo', 15000)]),
        A('8', '20 de enero. Por el dinero entregado al gerente de ventas para su viaje.', [('Entregas a rendir cuenta', 5000)], [('Efectivo', 5000)]),
        A('9', '25 de enero. Por el préstamo bancario a 60 meses (12 cuotas en el corto plazo).', [('Efectivo', 300000)], [('Préstamo por pagar CP', 60000), ('Préstamo por pagar LP', 240000)]),
        A('10', '30 de enero. Por el pago de la planilla de enero.', [('Gasto por sueldos', 15600)], [('Efectivo', 15600)]),
        A('11', '30 de enero. Por el pago de luz, agua y teléfono del mes.', [('Gasto por servicios', 3400)], [('Efectivo', 3400)]),
        A('12', '30 de enero. Por la fumigación del local, que se pagará el próximo mes.', [('Gasto por fumigación', 500)], [('Otras cuentas por pagar', 500)]),
    ]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">1. Aportes: <span class="u u-az">Efectivo 350,000; Mercadería 200,000; Inmuebles 500,000</span> → <span class="u u-mo">capital</span>. · 3. Equipos de cómputo <span class="u u-na">al crédito</span>. · 5. Se recibe S/32,000 por la <span class="u u-na">reserva de una mercadería que será entregada en marzo</span>. · 6. <span class="u u-az">Adelanto de compra</span> al proveedor. · 8. Se entrega S/ 5,000 al gerente <span class="u u-az">para un viaje</span>. · 9. Préstamo de S/ 300,000 que <span class="u u-na">se pagará en 60 meses</span>. · 12. Fumigación: <span class="u u-ma">S/ 500</span> que <span class="u u-na">se pagará el próximo mes</span>.</div>
''' + paso(2, 'Decidir la cuenta difícil de cada operación') + '''
      <ul><li><b>1.</b> Lo que los socios entregan (sea dinero, mercadería o un inmueble) entra al debe por su valor; todo junto forma el Capital social: \\(350\\,000+200\\,000+500\\,000\\) \\(=1\\,050\\,000\\).</li>
      <li><b>3.</b> Una computadora no es mercadería: la deuda va a <b>Otras cuentas por pagar</b> (Cuentas por pagar <i>comerciales</i> es solo para proveedores de mercadería).</li>
      <li><b>5.</b> Cobramos antes de entregar: debemos la mercadería → <b>Anticipo de clientes</b> (Pas). Todavía no hay venta.</li>
      <li><b>6.</b> Pagamos antes de recibir: nos deben mercadería → <b>Anticipo a proveedores</b> (Act).</li>
      <li><b>8.</b> El dinero del viaje no es gasto todavía: el gerente tiene que rendir cuentas → <b>Entregas a rendir cuenta</b> (Act).</li>
      <li><b>9.</b> 60 cuotas mensuales iguales de \\(300\\,000\\div60=5\\,000\\). En los próximos 12 meses vencen \\(12\\times5\\,000=60\\,000\\) (corto plazo); el resto, \\(240\\,000\\), es largo plazo.</li>
      <li><b>12.</b> El servicio ya se recibió (es gasto de enero) aunque se pague en febrero: la deuda queda en Otras cuentas por pagar.</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(A2) + '\n' + paso(4, 'Cuenta T de Efectivo (para ver el saldo)') + '\n' + mayor(A2, only=['Efectivo']) + '''
      <p>Entradas \\(682\\,000\\), salidas \\(194\\,000\\): saldo deudor de \\(488\\,000\\).</p>'''
    s += art('as2', '2', 'Larusso S.A.C.: constitución y primeras operaciones', 2,
             'Registre los siguientes asientos:<br>1. El 01 de enero se constituye la empresa Larusso SAC con los siguientes aportes: Efectivo 350,000; Mercadería 200,000; Inmuebles 500,000.<br>'
             '2. El 02 de enero se adquiere al contado maquinarias y equipo por S/ 100,000 en efectivo.<br>3. El 03 de enero se adquiere al crédito equipos de cómputo por S/ 15,000.<br>'
             '4. El 05 de enero se compran en efectivo acciones de corto plazo para especular con su cotización. El monto de compra ascendió a S/ 45,000.<br>'
             '5. El 15 de enero se recibe S/ 32,000 por la reserva de una mercadería que será entregada en marzo de este año.<br>'
             '6. El 16 de enero se paga S/ 10,000 al proveedor Cobra Kai por concepto de adelanto de compra de mercadería.<br>7. El 18 de enero se paga la compra del 03 de enero.<br>'
             '8. El 20 de enero se entrega S/ 5,000 al gerente de ventas para que lo utilice en un viaje de negocios.<br>'
             '9. El 25 de enero se solicita un préstamo al banco del Nuevo Monte por S/ 300,000. El préstamo se pagará en 60 meses.<br>'
             '10. El 30 de enero se pagan los sueldos de los trabajadores. La planilla asciende a S/ 15,600.<br>11. El 30 de enero se pagan los servicios de LAT. El monto del mes ascendió a S/ 3,400.<br>'
             '12. El 30 de enero se realiza la fumigación del local. El monto a pagar es de S/ 500; este monto se pagará el próximo mes.',
             sol, 'Los doce asientos de la tabla. El saldo de Efectivo queda en S/&nbsp;488&nbsp;000.', chip='ok',
             teo='t-as-operaciones t-as-elemento t-as-diario', goto=('ex-as2-1', 'Ver ejemplos similares →'),
             warn='<b>Sobre el solucionario:</b> no indica el elemento de las cuentas (aquí se agrega) y llama «Venta diferida» al anticipo del cliente; es la misma idea (un pasivo).')

    # ---- as3 TOY variante semana 7
    A3 = [
        A('7', 'Por la donación de mercadería recibida.', [('Mercadería', 1200)], [('Ingreso por donaciones', 1200)]),
        A('8', 'Por la donación de mercadería entregada.', [('Gasto por donaciones', 4000)], [('Mercadería', 4000)]),
        A('9', 'Por el robo de mercadería del almacén.', [('Pérdida de mercadería', 2100)], [('Mercadería', 2100)]),
        A('10', 'Por el pago de publicidad por dos años (un año en el corto plazo y otro en el largo plazo).',
          [('Publicidad pagada por adelantado CP', 5000), ('Publicidad pagada por adelantado LP', 5000)], [('Efectivo', 10000)]),
        A('11', 'Por el alquiler cobrado por adelantado por dos años.', [('Efectivo', 24000)], [('Alquiler cobrado por adelantado CP', 12000), ('Alquiler cobrado por adelantado LP', 12000)]),
    ]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">7. Se <span class="u u-ve">recibe una donación</span> de <span class="u u-az">mercadería</span> por S/. 1,200. · 8. Se <span class="u u-ma">realiza una donación</span> de <span class="u u-az">mercadería</span> por S/ 4000. · 9. Se <span class="u u-ma">robaron</span> […] mercadería valorizada en S/2100. · 10. Se paga publicidad por S/. 10,000; <span class="u u-az">vigencia de 2 años</span>. · 11. La juguetería recibió S/. 24,000 <span class="u u-na">por dos años</span> de alquiler.</div>
''' + paso(2, 'Por qué estas cuentas') + '''
      <ul><li><b>7 y 8.</b> Aquí sí se usa la cuenta <b>Mercadería</b> (no Compras): no es una compra, entra o sale mercadería sin pagar. Recibir es ingreso; regalar es gasto.</li>
      <li><b>9.</b> Lo robado sale del activo y es una <b>pérdida</b> (Gas).</li>
      <li><b>10 y 11.</b> El plazo es de 2 años: lo que se consumirá en los próximos 12 meses es de corto plazo (CP) y el resto, de largo plazo (LP). \\(10\\,000\\div2=5\\,000\\) y \\(24\\,000\\div2=12\\,000\\).</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(A3)
    s += art('as3', '3', 'TOY: donaciones, robo y cobros y pagos por adelantado', 1,
             'Registre en el Diario General las siguientes transacciones de la juguetería TOY:<br>7. Ingreso por donaciones de mercadería: se recibe una donación de mercadería por S/&nbsp;1&nbsp;200.<br>'
             '8. Gasto por donaciones de mercadería: se realiza una donación de mercadería por S/&nbsp;4&nbsp;000.<br>9. Pérdida por robo de mercadería: se robaron de los almacenes de la empresa mercadería valorizada en S/&nbsp;2&nbsp;100.<br>'
             '10. Gastos pagados por adelantado: se paga por concepto de publicidad S/&nbsp;10&nbsp;000. El contrato tiene vigencia de 2 años.<br>'
             '11. Ingresos cobrados por adelantado: la juguetería alquiló una parte de su local a la empresa BIG. Por este concepto recibió S/&nbsp;24&nbsp;000 por dos años.',
             sol, 'Los cinco asientos de la tabla.', chip='ok', teo='t-as-operaciones t-as-elemento', goto=('ex-as3-1', 'Ver ejemplos similares →'))
    return s


# ---------------------------------------------------------------- EJEMPLOS
def ejemplos():
    s = '  ' + LEGEND % NOTE + '\n  ' + DIF_LEG + '\n'
    s += '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay ejemplos parecidos a cada ejercicio (por ejemplo, 2.1 se parece al ejercicio 2), con cifras nuevas que cuadran.</p></div>\n'
    s += jump([('grp-asientos-teo', 'Teoría', ''), ('ex-as1-1', '1', ''), ('ex-as2-1', '2', ''), ('ex-as3-1', '3', '')], 'Ir a los ejemplos del ejercicio')
    s += '  <h2 class="ex-group" id="grp-asientos-teo">Ejemplos de la teoría</h2>\n'
    teo = lambda t: [(t, 'Ver la teoría ↑')]
    # T1 cuenta
    s += art('ex-t-as-cuenta', 'T1', 'El saldo de Caja', 1,
             'La cuenta Efectivo de una bodega empieza el mes con S/&nbsp;8&nbsp;000. En el mes: (1) cobra S/&nbsp;3&nbsp;500 a un cliente, (2) paga S/&nbsp;1&nbsp;200 de luz, (3) paga S/&nbsp;2&nbsp;600 a un proveedor y (4) cobra S/&nbsp;4&nbsp;000 por ventas. Dibuje la cuenta T y halle su saldo.',
             paso(1, 'Qué lado') + '\n      <p>Efectivo es Act: lo que <b>entra</b> va al debe y lo que <b>sale</b> va al haber. El saldo inicial (S.I.) también va al debe.</p>\n' + paso(2, 'Cuenta T') + '''
      <div class="ctas-t"><div class="cta-t"><div class="t-nom c-act">Efectivo</div><div class="t-dh"><span>Debe</span><span>Haber</span></div><div class="t-cuerpo"><div class="t-d"><span><small>(S.I.)</small>8&nbsp;000</span><span><small>(1)</small>3&nbsp;500</span><span><small>(4)</small>4&nbsp;000</span></div><div class="t-h"><span><small>(2)</small>1&nbsp;200</span><span><small>(3)</small>2&nbsp;600</span></div></div><div class="t-saldo t-sum"><span>15&nbsp;500</span><span>3&nbsp;800</span></div><div class="t-saldo"><span>11&nbsp;700</span><span></span></div></div></div>
''' + paso(3, 'Saldo') + '\n      <div class="math">\\[15\\,500-3\\,800=11\\,700\\ \\text{(deudor)}\\]</div>',
             'Saldo deudor de S/&nbsp;11&nbsp;700.', teo='t-as-cuenta', goto=teo('t-as-cuenta'), cls='ej ex ex-teo')
    E = [A('a', 'Por el aporte de los socios en efectivo.', [('Efectivo', 20000)], [('Capital social', 20000)]),
         A('b', 'Por la compra de muebles al crédito.', [('Muebles y enseres', 6000)], [('Otras cuentas por pagar', 6000)]),
         A('c', 'Por el pago del recibo de luz.', [('Gasto por luz', 400)], [('Efectivo', 400)]),
         A('d', 'Por el servicio prestado y cobrado.', [('Efectivo', 1500)], [('Ingreso por servicios', 1500)])]
    s += art('ex-t-as-reglas', 'T2', 'Cuatro operaciones, cuatro reglas', 1,
             'Registre: a) los socios aportan S/&nbsp;20&nbsp;000 en efectivo; b) se compran muebles al crédito por S/&nbsp;6&nbsp;000; c) se paga la luz, S/&nbsp;400; d) se presta un servicio y se cobra S/&nbsp;1&nbsp;500.',
             paso(1, 'Cuentas, elemento y lado') + '''
      <div class="tbl"><table><thead><tr><th></th><th>Cuenta</th><th>Elemento</th><th>¿Aumenta o disminuye?</th><th>Lado</th></tr></thead><tbody>
      <tr><td>a</td><td>Efectivo · Capital social</td><td>Act · Pn</td><td>aumenta · aumenta</td><td>debe · haber</td></tr>
      <tr><td>b</td><td>Muebles y enseres · Otras cuentas por pagar</td><td>Act · Pas</td><td>aumenta · aumenta</td><td>debe · haber</td></tr>
      <tr><td>c</td><td>Gasto por luz · Efectivo</td><td>Gas · Act</td><td>aumenta · disminuye</td><td>debe · haber</td></tr>
      <tr><td>d</td><td>Efectivo · Ingreso por servicios</td><td>Act · Ing</td><td>aumenta · aumenta</td><td>debe · haber</td></tr></tbody></table></div>
''' + paso(2, 'Asientos') + '\n' + diario(E), 'Los cuatro asientos de la tabla.', teo='t-as-reglas', goto=teo('t-as-reglas'), cls='ej ex ex-teo')
    s += art('ex-t-as-elemento', 'T3', '¿Qué elemento es?', 1,
             'Indique el elemento de: Anticipo de clientes, Depreciación acumulada, Devoluciones y rebajas sobre ventas, Descuento por pronto pago obtenido, Entregas a rendir cuenta, Dividendos por pagar, Fletes sobre ventas, Fletes sobre compras.',
             paso(1, 'Pregunta clave para cada una') + '''
      <div class="tbl"><table><thead><tr><th>Cuenta</th><th>Elemento</th><th>Por qué</th></tr></thead><tbody>
      <tr><td>Anticipo de clientes</td><td><span class="el pas">Pas</span></td><td>El cliente ya pagó: le debemos la mercadería.</td></tr>
      <tr><td>Depreciación acumulada</td><td><span class="el act">Act-</span></td><td>Resta del activo fijo; crece por el haber.</td></tr>
      <tr><td>Devoluciones y rebajas sobre ventas</td><td><span class="el ing">Ing-</span></td><td>Resta de las ventas brutas.</td></tr>
      <tr><td>Descuento por pronto pago obtenido</td><td><span class="el ccv">CCV</span></td><td>Criterio del curso: rebaja el costo de lo comprado.</td></tr>
      <tr><td>Entregas a rendir cuenta</td><td><span class="el act">Act</span></td><td>El trabajador debe rendir o devolver el dinero.</td></tr>
      <tr><td>Dividendos por pagar</td><td><span class="el pas">Pas</span></td><td>Ya se acordó pagar a los socios: es una deuda.</td></tr>
      <tr><td>Fletes sobre ventas</td><td><span class="el gas">Gas</span></td><td>Es para llevar lo vendido al cliente: gasto de ventas.</td></tr>
      <tr><td>Fletes sobre compras</td><td><span class="el ccv">CCV</span></td><td>Es parte del costo de traer la mercadería.</td></tr></tbody></table></div>''',
             'Pas, Act-, Ing-, CCV, Act, Pas, Gas y CCV.', teo='t-as-elemento', goto=teo('t-as-elemento'), cls='ej ex ex-teo')
    E = [A('1', 'Por la compra de una camioneta: S/&nbsp;10&nbsp;000 al contado y el resto con un préstamo bancario.', [('Vehículos', 30000)], [('Efectivo', 10000), ('Préstamo por pagar', 20000)])]
    s += art('ex-t-as-diario', 'T4', 'Un asiento compuesto', 1,
             'Se compra una camioneta por S/&nbsp;30&nbsp;000: se pagan S/&nbsp;10&nbsp;000 al contado y el resto lo financia un préstamo del banco. Registre el asiento.',
             paso(1, 'Cuentas') + '\n      <p>Entra un activo (Vehículos, debe 30&nbsp;000). Sale efectivo (haber 10&nbsp;000) y nace una deuda (Préstamo por pagar, haber 20&nbsp;000). Es <b>compuesto</b>: un cargo y dos abonos.</p>\n' + paso(2, 'Asiento') + '\n' + diario(E) +
             '\n      <p>Cuadre: \\(30\\,000=10\\,000+20\\,000\\).</p>', 'Vehículos 30&nbsp;000 al debe; Efectivo 10&nbsp;000 y Préstamo por pagar 20&nbsp;000 al haber.', teo='t-as-diario', goto=teo('t-as-diario'), cls='ej ex ex-teo')
    E = [A('1', '1 de enero. Asiento de reapertura con los saldos al 31 de diciembre.',
           [('Efectivo', 18000), ('Cuentas por cobrar comerciales', 7000), ('Mercadería', 12000), ('Muebles y enseres', 15000)],
           [('Depreciación acumulada', 3000), ('Cuentas por pagar comerciales', 9000), ('Tributos por pagar', 2000), ('Capital social', 30000), ('Resultados acumulados', 8000)])]
    s += art('ex-t-as-clases', 'T5', 'Asiento de reapertura', 2,
             'Al 31 de diciembre una empresa tiene: Efectivo 18&nbsp;000; Cuentas por cobrar comerciales 7&nbsp;000; Mercadería 12&nbsp;000; Muebles y enseres 15&nbsp;000; Depreciación acumulada (3&nbsp;000); Cuentas por pagar comerciales 9&nbsp;000; Tributos por pagar 2&nbsp;000; Capital social 30&nbsp;000; Resultados acumulados 8&nbsp;000. Registre la reapertura del 1 de enero.',
             paso(1, 'Comprobar el estado') + '\n      <div class="math">\\[\\az{18\\,000+7\\,000+12\\,000+15\\,000-3\\,000}=\\az{49\\,000}\\qquad\\na{9\\,000+2\\,000}+\\mo{30\\,000+8\\,000}=49\\,000\\]</div>\n' +
             paso(2, 'Asiento') + '\n' + diario(E) + '\n      <p>El total del asiento es \\(52\\,000=49\\,000+3\\,000\\): la depreciación acumulada se suma al haber en lugar de restarse en el debe.</p>',
             'Activos al debe (52&nbsp;000); depreciación acumulada, pasivos y patrimonio al haber (52&nbsp;000).', teo='t-as-clases', goto=teo('t-as-clases'), cls='ej ex ex-teo')
    E = [A('1', 'Por el dinero entregado a la jefa de ventas para su viaje.', [('Entregas a rendir cuenta', 6000)], [('Efectivo', 6000)]),
         A('2', 'Por la rendición del viaje: gastos aprobados, gasto personal y devolución.', [('Viáticos', 3800), ('Cuentas por cobrar al personal', 700), ('Efectivo', 1500)], [('Entregas a rendir cuenta', 6000)]),
         A('3', 'Por los dividendos acordados en junta.', [('Resultados acumulados', 12000)], [('Dividendos por pagar', 12000)]),
         A('4', 'Por el pago de los dividendos.', [('Dividendos por pagar', 12000)], [('Efectivo', 12000)])]
    s += art('ex-t-as-operaciones', 'T6', 'Viaje con rendición y dividendos', 2,
             'Se entregan S/&nbsp;6&nbsp;000 a la jefa de ventas para un viaje. Al volver presenta: hospedaje y movilidad S/&nbsp;3&nbsp;800 (aprobados) y regalos personales S/&nbsp;700, y devuelve S/&nbsp;1&nbsp;500. Luego la junta acuerda dividendos por S/&nbsp;12&nbsp;000, que se pagan un mes después. Registre los asientos.',
             paso(1, 'Repartir la entrega') + '\n      <div class="math">\\[\\ma{3\\,800}+\\az{700}+\\az{1\\,500}=6\\,000\\]</div>\n      <p>Lo aprobado es gasto (Viáticos); lo personal lo debe la trabajadora (Cuentas por cobrar al personal); lo devuelto vuelve a Efectivo. Las tres cosas cancelan la entrega de 6&nbsp;000.</p>\n' +
             paso(2, 'Asientos') + '\n' + diario(E) + '\n      <p>Los dividendos no pasan por gastos: salen de Resultados acumulados.</p>',
             'Los cuatro asientos de la tabla.', teo='t-as-operaciones', goto=teo('t-as-operaciones'), cls='ej ex ex-teo')

    # por ejercicio
    s += '  <h2 class="ex-group" id="grp-asientos-ej">Parecidos a los ejercicios</h2>\n'
    E = [A('1', 'Por la compra de 300 cuadernos a S/&nbsp;15 (30&nbsp;% al contado) y el pago del flete.', [('Compras', 4500), ('Fletes sobre compras', 250)], [('Efectivo', 1600), ('Cuentas por pagar comerciales', 3150)]),
         A('2', 'Por la venta de útiles (completa en cuentas por cobrar).', [('Cuentas por cobrar comerciales', 6000)], [('Ventas', 6000)]),
         A('3', 'Por el cobro del 20&nbsp;% al contado.', [('Efectivo', 1200)], [('Cuentas por cobrar comerciales', 1200)]),
         A('4', 'Por la devolución al proveedor, con nota de abono para una compra futura.', [('Anticipo a proveedores', 300)], [('Devoluciones y rebajas sobre compras', 300)]),
         A('5', 'Por la devolución del cliente, con nota de crédito para una venta futura.', [('Devoluciones y rebajas sobre ventas', 450)], [('Anticipo de clientes', 450)])]
    s += art('ex-as1-1', '1.1', 'Librería Sol', 2,
             'Librería Sol (sistema periódico): 1) compra 300 cuadernos a S/&nbsp;15; paga 30&nbsp;% al contado y el resto al crédito; además paga al contado un flete de S/&nbsp;250. 2) Vende útiles por S/&nbsp;6&nbsp;000, 20&nbsp;% al contado y el resto al crédito. 3) Devuelve al proveedor cuadernos por S/&nbsp;300; recibe una nota de abono para una compra futura. 4) Un cliente devuelve útiles por S/&nbsp;450; se le emite una nota de crédito para una venta futura.',
             paso(1, 'Montos') + '\n      <p>Compra: \\(300\\times15=4\\,500\\). Al contado \\(30\\%\\times4\\,500=1\\,350\\), más el flete: \\(1\\,350+250=1\\,600\\) de Efectivo. Al crédito: \\(4\\,500-1\\,350=3\\,150\\). Venta al contado: \\(20\\%\\times6\\,000=1\\,200\\).</p>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los cinco asientos de la tabla.', teo='t-as-reglas t-as-elemento', goto=[('as1', 'Parecido al ejercicio 1 ↑')], cls='ej ex')
    E = [A('1', 'Por la constitución: aportes en efectivo y un vehículo.', [('Efectivo', 80000), ('Vehículos', 40000)], [('Capital social', 120000)]),
         A('2', 'Por la compra de equipos de cómputo al crédito.', [('Equipos de cómputo', 9000)], [('Otras cuentas por pagar', 9000)]),
         A('3', 'Por el préstamo a 24 meses (12 cuotas en el corto plazo).', [('Efectivo', 120000)], [('Préstamo por pagar CP', 60000), ('Préstamo por pagar LP', 60000)]),
         A('4', 'Por el adelanto recibido de un cliente.', [('Efectivo', 7500)], [('Anticipo de clientes', 7500)]),
         A('5', 'Por el dinero entregado para un viaje de cobranza.', [('Entregas a rendir cuenta', 2000)], [('Efectivo', 2000)]),
         A('6', 'Por los sueldos del mes, que se pagarán el día 5.', [('Gasto por sueldos', 6200)], [('Sueldos por pagar', 6200)])]
    s += art('ex-as2-1', '2.1', 'Andes S.A.C. empieza a operar', 2,
             'Andes S.A.C.: 1) los socios aportan S/&nbsp;80&nbsp;000 en efectivo y un vehículo valorizado en S/&nbsp;40&nbsp;000; 2) compra equipos de cómputo al crédito por S/&nbsp;9&nbsp;000; 3) recibe un préstamo de S/&nbsp;120&nbsp;000 a pagar en 24 cuotas mensuales iguales; 4) un cliente adelanta S/&nbsp;7&nbsp;500 por mercadería que recibirá el próximo mes; 5) entrega S/&nbsp;2&nbsp;000 a un vendedor para un viaje de cobranza; 6) los sueldos del mes, S/&nbsp;6&nbsp;200, se pagarán el día 5 del mes siguiente.',
             paso(1, 'Las decisiones') + '\n      <ul><li>Préstamo: \\(120\\,000\\div24=5\\,000\\) por cuota; en 12 meses vencen \\(60\\,000\\) (CP) y quedan \\(60\\,000\\) (LP).</li><li>Sueldos no pagados: el gasto es de este mes; la deuda queda en Sueldos por pagar.</li></ul>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los seis asientos de la tabla.', teo='t-as-operaciones', goto=[('as2', 'Parecido al ejercicio 2 ↑')], cls='ej ex')
    E = [A('1', 'Por la donación de efectivo a un albergue.', [('Gasto por donaciones', 1500)], [('Efectivo', 1500)]),
         A('2', 'Por la mercadería malograda en una inundación.', [('Pérdida de mercadería', 900)], [('Mercadería', 900)]),
         A('3', 'Por el seguro pagado por dos años.', [('Seguro pagado por adelantado', 4800)], [('Efectivo', 4800)]),
         A('4', 'Por el alquiler cobrado por 18 meses (12 en el corto plazo).', [('Efectivo', 9000)], [('Alquiler cobrado por adelantado CP', 6000), ('Alquiler cobrado por adelantado LP', 3000)])]
    s += art('ex-as3-1', '3.1', 'Donación, pérdida y adelantos', 1,
             'Registre: 1) se donan S/&nbsp;1&nbsp;500 en efectivo a un albergue; 2) una inundación malogra mercadería por S/&nbsp;900; 3) se paga un seguro de S/&nbsp;4&nbsp;800 por dos años; 4) se cobran por adelantado S/&nbsp;9&nbsp;000 por alquilar una oficina durante 18 meses (separe corto y largo plazo).',
             paso(1, 'Corto y largo plazo') + '\n      <div class="math">\\[\\frac{9\\,000}{18}=500\\ \\text{por mes}\\qquad 12\\times500=6\\,000\\ (\\text{CP})\\qquad 6\\times500=3\\,000\\ (\\text{LP})\\]</div>\n' + paso(2, 'Asientos') + '\n' + diario(E),
             'Los cuatro asientos de la tabla.', teo='t-as-operaciones', goto=[('as3', 'Parecido al ejercicio 3 ↑')], cls='ej ex')
    return s


# ---------------------------------------------------------------- SOLUCIONARIOS
def solucionarios():
    s = '  ' + LEGEND % NOTE + '\n'
    s += ('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de registro que salieron en las PC3 de ciclos anteriores, resueltas paso a paso. La etiqueta dice de qué evaluación salieron. '
          'Las operaciones de mercadería de estas mismas preguntas están en el tema «Compra y venta de mercadería», y los casos con balance de comprobación, en «Mayor y balance de comprobación».</p>' + DIF_LEG + '</div>\n')
    s += jump([('grp-asientos-g261', 'Ciclo 2026-1', 'jump-g'), ('grp-asientos-g260', 'Ciclo 2026-0', 'jump-g'), ('grp-asientos-g252', 'Ciclo 2025-2', 'jump-g'), ('grp-asientos-g251', 'Ciclo 2025-1', 'jump-g'),
               ('sl-as-1', '1', ''), ('sl-as-2', '2', ''), ('sl-as-3', '3', ''), ('sl-as-4', '4', ''), ('sl-as-5', '5', '')], 'Ir al problema')

    s += '  <h2 class="ex-group" id="grp-asientos-g261">Ciclo 2026-1</h2>\n'
    E = [A('2', '14 de mayo. Por el dinero entregado al gerente para la feria en Suiza.', [('Entregas a rendir cuenta', 40000)], [('Efectivo', 40000)]),
         A('5', '20 de junio. Por la rendición del viaje.', [('Viáticos', 30000), ('Efectivo', 6000), ('Cuentas por cobrar al personal', 4000)], [('Entregas a rendir cuenta', 40000)]),
         A('7', '28 de junio. Por la donación de mercadería recibida.', [('Mercadería', 7000)], [('Ingreso por donaciones', 7000)]),
         A('8', '29 de junio. Por el adelanto al proveedor.', [('Anticipo a proveedores', 9000)], [('Efectivo', 9000)]),
         A('9', '30 de junio. Por la venta de maquinaria al crédito.', [('Cuentas por cobrar diversas', 12500), ('Depreciación acumulada', 4000)], [('Maquinaria y equipo', 10000), ('Ganancia por venta de activo fijo', 6500)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">El 14 de mayo se envía al Gerente […] a una feria en Suiza. Para dicho viaje <span class="u u-az">se le otorga la suma de S/ 40,000</span>. · El 20 de junio […] retorna presentando: <span class="u u-ma">Hospedaje y movilidad: S/ 30,000</span>; <span class="u u-az">Efectivo: S/ 6,000</span>; <span class="u u-az">City tours y regalos: S/ 4,000</span>. · El 28 de junio se <span class="u u-ve">recibe una donación</span> de mercadería por S/ 7,000. · El 29 de junio se deposita un <span class="u u-az">adelanto de S/ 9,000 a un proveedor</span>. · El 30 de junio se vende <span class="u u-az">maquinaria y equipo con un costo de S/ 10,000</span> <span class="u u-az">al crédito</span> por <span class="u u-ve">S/ 12,500</span>. La <span class="u u-az">depreciación acumulada</span> […] es de S/ 4,000.</div>
''' + paso(2, 'Rendición y venta del activo') + '''
      <ul><li>Rendición: \\(\\ma{30\\,000}+\\az{6\\,000}+\\az{4\\,000}=40\\,000\\). City tours y regalos son personales: no son gasto de la empresa, el gerente los debe.</li>
      <li>Valor en libros de la maquinaria: \\(10\\,000-4\\,000=6\\,000\\). Ganancia: \\(\\ve{12\\,500-6\\,000=6\\,500}\\).</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(E)
    s += art('sl-as-1', '1', 'Internacional S.A.C.: viaje, donación, anticipo y venta de maquinaria', 2,
             'Se muestran transacciones del 2026 de la empresa Internacional S.A.C. para registrarlas en el libro diario (sistema periódico; indique el elemento de cada cuenta). Operaciones de esta parte:<br>'
             '• El 14 de mayo se envía al Gerente de Desarrollo de Negocio a una feria especializada en Suiza. Para dicho viaje se le otorga la suma de S/ 40,000.<br>'
             '• El 20 de junio el Gerente retorna de su viaje presentando los siguientes documentos: Hospedaje y movilidad: S/ 30,000; Efectivo: S/ 6,000; City tours y regalos: S/ 4,000.<br>'
             '• El 28 de junio se recibe una donación de mercadería por S/ 7,000.<br>• El 29 de junio se deposita un adelanto de S/ 9,000 a un proveedor por una mercadería que se entregará el siguiente mes.<br>'
             '• El 30 de junio se vende maquinaria y equipo con un costo de S/ 10,000 al crédito por una suma de S/ 12,500. La depreciación acumulada a la fecha de venta es de S/ 4,000.',
             sol, 'Los cinco asientos de la tabla (0.66 puntos cada uno en la PC).', src='PC3 2026-1 · Preg. 2 (parte)',
             teo='t-as-operaciones t-as-elemento', goto=[('sl-me-1', 'Las compras y ventas de esta pregunta →')],
             err='<b>En el solucionario oficial:</b> en la venta de maquinaria, la depreciación acumulada está etiquetada «Act» (es <b>Act-</b>) y las cuentas se llaman «Muebles y enseres» aunque el enunciado habla de maquinaria y equipo. El resto coincide.')


    s += art('sl-as-2', '2', 'Alternativas del examen parcial: aportes, reglas y elementos', 1,
             '<b>Pregunta 3.</b> Los socios realizan un aporte de S/ 35,000 en efectivo y S/ 65,000 en mercadería. Marque la afirmación correcta: a) Cargar a Mercadería S/ 65,000 y Efectivo S/ 35,000 / Abonar a Resultados Acumulados S/ 100,000. b) Debitar a Mercadería S/ 65,000 y Efectivo S/ 35,000 / Acreditar a Capital Social S/ 100,000. c) Debitar a Compras S/ 65,000 y Efectivo S/ 35,000 / Abonar a Resultados Acumulados S/ 100,000. d) Cargar a Compras S/ 65,000 y Efectivo S/ 35,000 / Abonar a Capital Social S/ 100,000. e) Debitar a Mercadería S/ 35,000 y Efectivo S/ 65,000 / Acreditar a Capital Social S/ 100,000.<br>'
             '<b>Pregunta 4.</b> Marque la afirmación correcta: a) El Estado de Situación Financiera muestra los ingresos y los gastos dentro de un periodo determinado. b) El Estado de Resultados es de carácter acumulativo, es decir, muestra la posición financiera a una fecha determinada. c) El descuento por pronto pago obtenido disminuye las ventas brutas. d) La depreciación se presenta en el Estado de Flujo de Efectivo como parte de las actividades de operación. e) El saldo final de la cuenta Reserva legal tiene un tope máximo igual a la quinta parte del Capital Social.<br>'
             '<b>Pregunta 5.</b> Marque la afirmación correcta: a) La cuenta Devoluciones y rebajas sobre ventas es una cuenta complementaria de ingreso con saldo negativo. b) Los ingresos aumentan en el Debe y disminuyen en el Haber. c) Los préstamos que se deben pagar después del año a partir de la fecha del balance serán mostrados en el pasivo corriente. d) La cuenta Ingresos cobrados por adelantado forma parte del Estado de resultados. e) El aporte en efectivo de un accionista pertenece a las actividades de inversión en el estado de flujo de efectivo.',
             paso(1, 'Pregunta 3: el aporte') + """
      <p>Lo que entregan los socios entra al debe por su valor (Mercadería 65&nbsp;000 y Efectivo 35&nbsp;000; ojo con e), que invierte los montos) y forma el <b>Capital social</b>, no Resultados acumulados. La mercadería aportada no es una compra: va a Mercadería, no a Compras. → <b>b)</b>.</p>
""" + diario([A('1', 'Por el aporte de los socios en efectivo y mercadería.', [('Mercadería', 65000), ('Efectivo', 35000)], [('Capital social', 100000)])]) + '\n' + paso(2, 'Pregunta 4: descartar') + """
      <ul><li>a) y b) están cambiadas: el ER muestra ingresos y gastos de un periodo; el ESF, la posición a una fecha.</li><li>c) Falsa: el pronto pago <b>obtenido</b> es CCV y disminuye el <b>costo de ventas</b>; el que disminuye las ventas brutas es el <b>concedido</b>.</li><li>d) Falsa: la depreciación no es una salida de efectivo; no aparece en el EFE por el método directo.</li><li>e) Verdadera: el tope es 20&nbsp;% del capital, es decir, la quinta parte. → <b>e)</b>.</li></ul>
""" + paso(3, 'Pregunta 5: descartar') + """
      <ul><li>a) Verdadera: es Ing- (complementaria de ingreso), con saldo deudor que se resta de las ventas. → <b>a)</b>.</li><li>b) Falsa: los ingresos aumentan por el <b>haber</b>.</li><li>c) Falsa: lo que vence después de un año es pasivo <b>no corriente</b>.</li><li>d) Falsa: es un <b>pasivo</b> (se debe el bien o el servicio).</li><li>e) Falsa: los aportes son actividad de <b>financiamiento</b>.</li></ul>""",
             'Pregunta 3: b). Pregunta 4: e). Pregunta 5: a).', src='EP 2026-1 · Preg. 3, 4 y 5', teo='t-as-reglas t-as-elemento t-as-operaciones')
    s += '  <h2 class="ex-group" id="grp-asientos-g260">Ciclo 2026-0</h2>\n  <p class="grp-note">La PC3 de verano fue de ajustes; este dato es una rendición de cuentas.</p>\n'
    E = [A('x', '28 de diciembre. Por la rendición del viaje al centro del país.', [('Viáticos', 1200), ('Cuentas por cobrar al personal', 625), ('Efectivo', 175)], [('Entregas a rendir cuenta', 2000)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">«Entregas a rendir cuenta» incluye <span class="u u-az">S/2,000</span> entregados al vendedor […]. Rendición: Alimentación <span class="u u-ma">400 APROBADO</span>; Hospedaje <span class="u u-ma">800 APROBADO</span>; Entrada para concierto (zona VIP) <span class="u u-az">625 RECHAZADO</span>. <span class="u u-az">El importe restante fue depositado</span> a la cuenta bancaria.</div>
''' + paso(2, 'Repartir los 2 000') + '''
      <div class="math">\\[\\ma{400+800}=1\\,200\\qquad 2\\,000-1\\,200-\\az{625}=\\az{175}\\]</div>
      <p>Lo aprobado es gasto (Viáticos). Lo rechazado no es gasto de la empresa: el vendedor lo debe. Lo que sobra y se deposita vuelve a Efectivo.</p>
''' + paso(3, 'Asiento') + '\n' + diario(E)
    s += art('sl-as-3', '3', 'Uva Bombón: rendición con un gasto rechazado', 1,
             'La cuenta «entregas a rendir cuenta» incluye entregas por S/2,000 efectuadas el 20 de diciembre al vendedor, para visitar clientes por el centro del país. A su retorno (28 de diciembre) presentó la rendición correspondiente: Alimentación S/ 400 (aprobado), Hospedaje S/ 800 (aprobado), Entrada para concierto (zona VIP) S/ 625 (rechazado). El importe restante fue depositado a la cuenta bancaria de la empresa. El balance de comprobación no incluye la rendición del 28 de diciembre (2 puntos).',
             sol, 'Viáticos 1&nbsp;200, Cuentas por cobrar al personal 625 y Efectivo 175 al debe; Entregas a rendir cuenta 2&nbsp;000 al haber.', src='PC3 2026-0 · Dato 2', teo='t-as-operaciones')

    s += '  <h2 class="ex-group" id="grp-asientos-g252">Ciclo 2025-2</h2>\n'
    E = [A('4', '26 de abril. Por el dinero entregado al gerente de ventas para la feria.', [('Entregas a rendir cuenta', 14000)], [('Efectivo', 14000)]),
         A('7', '3 de mayo. Por la rendición del viaje.', [('Viáticos', 8000), ('Efectivo', 2000), ('Cuentas por cobrar al personal', 4000)], [('Entregas a rendir cuenta', 14000)]),
         A('9', '30 de mayo. Por la donación de mercadería recibida.', [('Mercadería', 5000)], [('Ingreso por donaciones', 5000)]),
         A('10', '20 de junio. Por el adelanto al proveedor.', [('Anticipo a proveedores', 17000)], [('Efectivo', 17000)]),
         A('11', '30 de junio. Por la venta de muebles y enseres al contado.', [('Efectivo', 6250), ('Depreciación acumulada', 900)], [('Muebles y enseres', 6000), ('Ganancia por venta de activo fijo', 1150)])]
    sol = paso(1, 'Leer el enunciado') + '''
      <div class="lect">El 26 de abril […] para dicho viaje <span class="u u-az">se le otorga la suma de S/. 14,000</span>. · El 03 de mayo el gerente regresa […]: <span class="u u-ma">Viáticos: S/. 8,000</span>; <span class="u u-az">Efectivo: S/. 2,000</span>; <span class="u u-az">Regalos personales: S/. 4,000</span>. · El 30 de mayo se <span class="u u-ve">recibe donación de mercadería</span> por S/. 5,000. · El 20 de junio se otorga un <span class="u u-az">adelanto de S/. 17,000 a un proveedor</span>. · El 30 de junio se venden <span class="u u-az">muebles y enseres con costo de S/ 6,000</span>, recibiendo <span class="u u-az">al contado</span> <span class="u u-ve">S/. 6,250</span>. La depreciación acumulada […] es de S/ 900.</div>
''' + paso(2, 'Cálculos') + '''
      <ul><li>Rendición: \\(8\\,000+2\\,000+4\\,000=14\\,000\\).</li><li>Valor en libros: \\(6\\,000-900=5\\,100\\); ganancia: \\(\\ve{6\\,250-5\\,100=1\\,150}\\).</li></ul>
''' + paso(3, 'Asientos') + '\n' + diario(E) + '''
      <p>Aquí el solucionario cobra directo a Efectivo en la venta del activo. Con el criterio de 2026-1 (y el de la PC3 de ese ciclo) también vale registrarla primero en Cuentas por cobrar diversas y luego el cobro.</p>'''
    s += art('sl-as-4', '4', 'Cía. ABC S.A.C.: viaje, donación, adelanto y venta de muebles', 2,
             'Se tienen las siguientes operaciones de la Cía. ABC S.A.C. referidas al primer semestre del año 2025 (sistema periódico; indique el elemento). Operaciones de esta parte:<br>'
             '4. El 26 de abril se envía al Gerente de Ventas a una feria especializada en el extranjero y hacer contactos con posibles proveedores; para dicho viaje se le otorga la suma de S/. 14,000.<br>'
             '7. El 03 de mayo el gerente regresa de su viaje, presentando los siguientes documentos: Viáticos: S/. 8,000; Efectivo: S/. 2,000; Regalos personales: S/. 4,000.<br>'
             '9. El 30 de mayo se recibe donación de mercadería por S/. 5,000.<br>10. El 20 de junio se otorga un adelanto de S/. 17,000 a un proveedor, por mercadería a ser entregada en nuestro local el 14 de julio.<br>'
             '11. El 30 de junio se venden muebles y enseres con costo de S/ 6,000, recibiendo al contado S/. 6,250. La depreciación acumulada a la fecha de venta es de S/ 900.',
             sol, 'Los cinco asientos de la tabla (0.75 puntos cada uno; la rendición, 1.05).', src='PC3 2025-2 · Preg. 2 (parte)',
             teo='t-as-operaciones t-as-elemento', goto=[('sl-me-2', 'Las compras y ventas de esta pregunta →')],
             err='<b>En el solucionario oficial:</b> la depreciación acumulada de los muebles vendidos está etiquetada «Act». Es <b>Act-</b>.')

    s += '  <h2 class="ex-group" id="grp-asientos-g251">Ciclo 2025-1</h2>\n'
    E = [A('1', '1 de enero. Asiento de reapertura.',
           [('Efectivo', 100000), ('Cuentas por cobrar comerciales', 200000), ('Anticipo a proveedores', 50000), ('Mercadería', 150000), ('Activo fijo', 230000)],
           [('Depreciación acumulada', 70000), ('Cuentas por pagar comerciales', 200000), ('Anticipo de clientes', 80000), ('Capital social', 250000), ('Reserva legal', 30000), ('Resultados acumulados', 100000)]),
         A('20', '30 de junio. Por los dividendos acordados en junta, que se pagarán el 31 de marzo del año siguiente.', [('Resultados acumulados', 40000)], [('Dividendos por pagar', 40000)]),
         A('21', '30 de junio. Por la reserva legal acordada en junta.', [('Resultados acumulados', 25000)], [('Reserva legal', 25000)])]
    sol = paso(1, 'Reapertura') + '''
      <p>Activos al debe; la depreciación acumulada (que en el estado aparece como (70,000)), los pasivos y el patrimonio al haber. Ojo: <b>Anticipo de clientes</b> es pasivo y <b>Anticipo a proveedores</b> es activo.</p>
      <div class="math">\\[\\text{Debe}=\\az{660\\,000}+70\\,000=730\\,000\\]</div>
''' + paso(2, 'Acuerdos de junta') + '''
      <p>Los dividendos y la reserva se toman de las utilidades guardadas: se cargan a <b>Resultados acumulados</b>. Los dividendos quedan como deuda con los socios hasta que se paguen.</p>
''' + paso(3, 'Asientos') + '\n' + diario(E)
    s += art('sl-as-5', '5', 'Cía. ABC: reapertura y acuerdos de la junta', 2,
             'Cía. ABC, estado de situación financiera al 31 de diciembre del 20x6: Efectivo 100,000; Cuentas por cobrar com. 200,000; Mercaderías 150,000; Anticipo a proveedores 50,000; Activo fijo 230,000; Depreciación acumulada (70,000); Total activo 660,000. Cuentas por pagar com. 200,000; Anticipo de clientes 80,000; Capital social 250,000; Reserva legal 30,000; Resultados acumulados 100,000; Total pasivo y patrimonio 660,000.<br>'
             'Operaciones de esta parte: 01 ene: se registra el asiento de reapertura. 30 jun: en junta general de accionistas se acuerda declarar dividendos en efectivo por S/ 40,000, que serán cancelados el 31 de marzo del 20x8, y se crea una reserva legal por S/ 25,000.',
             sol, 'Los tres asientos de la tabla.', src='PC3 2025-1 · Preg. 1 (parte)', teo='t-as-clases t-as-operaciones',
             goto=[('sl-me-3', 'Las operaciones de mercadería de esta pregunta →')],
             warn='<b>Sobre el enunciado:</b> la reserva legal tiene un tope de 20&nbsp;% del capital (\\(20\\%\\times250\\,000=50\\,000\\)). Con los 30&nbsp;000 que ya había, sumar 25&nbsp;000 la deja en 55&nbsp;000. La PC pide registrar lo acordado; en la vida real, lo que pase de 50&nbsp;000 sería una reserva facultativa. El solucionario oficial no indica los elementos (aquí se agregan).')
    return s


def interactivo():
    s = '  ' + LEGEND % NOTE + '\n'
    s += '  <div class="box"><h3>Para explorar</h3><p>Elige una transacción y mira su asiento, cómo cambian las cuentas T y cómo la ecuación contable sigue cuadrando. Después practica con preguntas que cambian cada vez.</p></div>\n'
    s += iw('as-trans', 't-az', '1. De la transacción al asiento', 'Elige una operación y cambia el monto. Verás el asiento con el elemento de cada cuenta, los saldos antes y después en las cuentas T, y la ecuación \\(A=P+PN\\) (con los ingresos y gastos del periodo) antes y después.')
    s += iw('as-quiz', '', '2. Práctica: elemento y lado', 'Cada vez sale una cuenta distinta. Di qué elemento es o a qué lado va cuando aumenta o disminuye; después de responder verás el porqué.')
    return s


def panels():
    return {'teoria': teoria(), 'ejercicios': ejercicios(), 'ejemplos': ejemplos(), 'solucionarios': solucionarios(), 'interactivo': interactivo()}

SUB = 'La cuenta, partida doble, elemento, reapertura y operaciones · 3 ejercicios'
