from lib import *


def teoria():
    B = []
    B.append('''  <div class="box" id="t-er-estado">
    <h2 class="t-ve">1. Qué es el estado de resultados</h2>
    <p>El estado de resultados (también «estado de ganancias y pérdidas») resume los <span class="c-ing"><b>ingresos</b></span> y los <span class="c-gas"><b>gastos</b></span> de <b>un periodo</b> y muestra si la empresa ganó (utilidad) o perdió (pérdida). No es acumulativo: cada año (o semestre, o trimestre) empieza de cero.</p>
    <ul>
      <li><span class="c-ing"><b>Ingreso</b></span>: aumento de los beneficios económicos (entra un activo) o disminución de una obligación (baja un pasivo). Tres tipos: ingresos ordinarios (las ventas del giro), ingresos financieros (intereses ganados, ganancia por diferencia en cambio) y otros ingresos.</li>
      <li><span class="c-gas"><b>Gasto</b></span>: disminución de los beneficios económicos (sale un activo) o aumento de una obligación (sube un pasivo). Tres tipos: gastos de operación (de administración y de ventas), gastos financieros (intereses) y otros gastos.</li>
      <li>El <span class="c-ccv"><b>costo de ventas</b></span> es el valor de la mercadería que se vendió. Se resta de las ventas para obtener la utilidad bruta.</li>
    </ul>
    <p>Se arma con dos principios:</p>
    <ul>
      <li><b>Devengado</b>: un ingreso o un gasto se registra en el periodo en que ocurre, <b>aunque todavía no se haya cobrado o pagado</b>.</li>
      <li><b>Asociación</b>: los ingresos del periodo se comparan con los costos y gastos que hicieron falta para obtenerlos.</li>
    </ul>
    <p>Encabezado (cuatro datos): nombre de la empresa, «Estado de resultados», el periodo («Del 01.01.2025 al 31.12.2025» o «por el primer semestre de 2025») y la moneda («expresado en soles»).</p>
    <div class="steps-box"><ol><li><b>Leer el enunciado</b> y marcar cada dato: ingreso (verde), gasto (magenta), costo de ventas (ámbar). Lo que solo mueve activos o pasivos (comprar un terreno, recibir un préstamo, cobrar una deuda) <b>no va</b> en el estado de resultados.</li><li>Calcular cada partida <b>por lo devengado</b> en el periodo, no por lo pagado.</li><li>Ordenar en el formato del curso y sacar las utilidades de arriba hacia abajo.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>Cobrar no es ganar: cobrar una factura del año pasado cambia un activo por otro (cuentas por cobrar por efectivo). No es ingreso de este año.</li><li>Pagar no es gastar: pagar un seguro de dos años por adelantado crea un activo («seguro pagado por adelantado»); el gasto aparece mes a mes.</li><li>Recibir un préstamo o un aporte de los socios no es ingreso; pagar la cuota del préstamo no es gasto. Solo los <b>intereses</b> del préstamo son gasto (financiero).</li><li>Comprar mercadería no es gasto: es <span class="c-ccv">compras</span>, que pasa a ser costo de ventas solo en la parte que se vendió (por eso se resta el inventario final).</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-er-estado">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-er-ventas">
    <h2 class="t-ve">2. Ventas netas: devoluciones y descuento por pronto pago concedido</h2>
    <div class="math">\\[\\begin{aligned}\\ve{\\text{Ventas netas}}=\\;&\\text{Ventas brutas}\\\\&-\\text{Devoluciones y rebajas sobre ventas}\\\\&-\\text{Descuento por pronto pago concedido}\\end{aligned}\\]</div>
    <ul>
      <li><b>Ventas brutas</b>: todo lo vendido, al contado y al crédito, a precio de venta (unidades × precio).</li>
      <li><b>Devoluciones sobre ventas</b>: productos que el cliente regresa (por fallas, por ejemplo). <b>Rebajas</b>: una reducción del precio que se le da al cliente. Las dos restan.</li>
      <li><b>Descuento por pronto pago concedido</b>: lo que se le perdona al cliente que paga antes del plazo. Se calcula sobre lo que dice el enunciado (por ejemplo, «sobre el importe de la venta al crédito»).</li>
    </ul>
    <p>Asientos del descuento concedido (sistema periódico), con una venta al crédito de S/&nbsp;300 y un descuento de S/&nbsp;100:</p>
''' + asiento([('1', [('Cuentas por cobrar comerciales', 'act', 300, 0), ('Ventas', 'ing', 0, 300)], 'Por la venta al crédito.'),
               ('2', [('Efectivo y equivalentes de efectivo', 'act', 200, 0), ('Descuento por pronto pago concedido', 'gas', 100, 0), ('Cuentas por cobrar comerciales', 'act', 0, 300)],
                'Por el cobro dentro del plazo de pronto pago: el cliente paga S/ 200 y cancela toda su deuda.')]) + '''
    <div class="steps-box"><ol><li>Ventas brutas = unidades vendidas × precio (al contado <b>y</b> al crédito).</li><li>Restar devoluciones y rebajas (si te dan unidades devueltas, multiplícalas por el <b>precio de venta</b>, no por el costo).</li><li>Restar el descuento por pronto pago concedido, calculado sobre la base que diga el enunciado.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li><b>Criterio del curso</b> (desde 2025-2, basado en la NIIF 15): en el asiento, el descuento concedido es una cuenta de <span class="c-gas">gasto</span>; en el estado de resultados <b>se resta de las ventas brutas</b>. En material antiguo (y en lecturas como «LECTURA PYG») lo verás en partidas financieras: hoy eso se corrige.</li><li>Las devoluciones de ventas se valorizan a precio de venta: 250 tomatodos a S/&nbsp;25 restan S/&nbsp;6&nbsp;250 de las ventas.</li><li>Trampa: el descuento se calcula sobre la base que da el enunciado. Si dice «sobre el importe de la venta al crédito», es sobre la venta al crédito, aunque luego haya devoluciones.</li><li>Los fletes que paga la empresa para <b>llevar</b> la mercadería al cliente (fletes sobre ventas) no restan de las ventas: son un gasto de ventas.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-er-ventas">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-er-costo">
    <h2 class="t-na">3. Costo de ventas y compras netas (sistema periódico)</h2>
    <p>En el curso se usa el <b>sistema periódico</b>: durante el año la mercadería que se compra va a la cuenta <span class="c-ccv">Compras</span> (elemento CCV) y el costo de lo vendido se calcula recién al cierre, contando el inventario final.</p>
    <div class="math">\\[\\text{Costo de ventas}=\\az{\\text{Inventario inicial}}+\\text{Compras netas}-\\az{\\text{Inventario final}}\\]</div>
    <div class="math">\\[\\begin{aligned}\\text{Compras netas}=\\;&\\text{Compras brutas}+\\text{Fletes y seguros sobre compras}\\\\&-\\text{Devoluciones y rebajas sobre compras}\\\\&-\\text{Descuento por pronto pago obtenido}\\end{aligned}\\]</div>
    <p>Inventario inicial + compras netas es la <b>mercadería disponible para la venta</b>: lo que pudo venderse. Lo que no se vendió es el inventario final; el resto se vendió y es el costo de ventas.</p>
    <p>Asientos del descuento por pronto pago <b>obtenido</b> (compra al crédito de S/&nbsp;200; la empresa paga antes y le descuentan S/&nbsp;50):</p>
''' + asiento([('1', [('Compras', 'ccv', 200, 0), ('Cuentas por pagar comerciales', 'pas', 0, 200)], 'Por la compra de mercadería al crédito (sistema periódico).'),
               ('2', [('Cuentas por pagar comerciales', 'pas', 200, 0), ('Descuento por pronto pago obtenido', 'ccv', 0, 50), ('Efectivo y equivalentes de efectivo', 'act', 0, 150)],
                'Por el pago dentro del plazo: se cancela la deuda de S/ 200 pagando S/ 150.')]) + '''
    <div class="steps-box"><ol><li>Compras brutas (al contado y al crédito; si te dan unidades, unidades × <b>costo</b>).</li><li>Sumar fletes y seguros <b>sobre compras</b> (traer la mercadería es parte de su costo).</li><li>Restar devoluciones y rebajas sobre compras y el descuento por pronto pago obtenido.</li><li>Sumar el inventario inicial y restar el inventario final (el físico, el que se contó).</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li><b>Criterio del curso</b> (NIC 2): el descuento por pronto pago <b>obtenido</b> es <span class="c-ccv">CCV</span> y <b>resta en el costo de ventas</b> (dentro de compras netas). No es un ingreso financiero, aunque el material antiguo lo ponga así.</li><li>Fletes <b>sobre compras</b> suman al costo; fletes <b>sobre ventas</b> son gasto de ventas. Es la trampa más repetida.</li><li>Si la empresa recién empieza, el inventario inicial es cero (o la mercadería que aportaron los socios al constituirla).</li><li>Si te dan el inventario final en unidades, multiplícalo por el costo unitario: 5&nbsp;640 tomatodos × S/&nbsp;15 = S/&nbsp;84&nbsp;600.</li><li>Robos, mermas y donaciones de mercadería también sacan mercadería: CV = disponible − inventario final − pérdidas − donaciones otorgadas (+ donaciones recibidas). La pérdida o la donación va como gasto aparte.</li><li>Si el enunciado <b>da</b> el costo de ventas, úsalo directamente: no lo recalcules.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-er-costo">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-er-devengado">
    <h2 class="t-ma">4. Lo devengado: seguros, publicidad, alquileres, depreciación e intereses</h2>
    <p>Cuando un pago (o un cobro) cubre varios meses, al estado de resultados va <b>solo la parte de los meses del periodo</b>. El resto queda como un activo (pagado por adelantado) o como un pasivo (cobrado por adelantado).</p>
    <div class="math">\\[\\ma{\\text{Gasto del periodo}}=\\frac{\\text{Monto pagado}}{\\text{meses del contrato}}\\times\\text{meses en el periodo}\\]</div>
    <div class="math">\\[\\text{Depreciación del periodo}=\\frac{\\text{Costo}-\\text{Valor de rescate}}{\\text{Vida útil}}\\times\\frac{\\text{meses de uso en el periodo}}{12}\\]</div>
    <ul>
      <li><b>Seguro o publicidad pagados por adelantado</b>: gasto = cuota mensual × meses del periodo. Lo demás es «seguro (o publicidad) pagado por adelantado», un activo.</li>
      <li><b>Alquiler cobrado por adelantado</b> (la empresa alquila un piso de su edificio y cobra 3 años juntos): ingreso = cuota mensual × meses del periodo. Lo demás es «ingresos diferidos», un pasivo.</li>
      <li><b>Sueldos, luz, agua y teléfono</b>: el gasto es el de todos los meses del periodo, aunque el de diciembre se pague en enero.</li>
      <li><b>Intereses de un préstamo</b>: gasto = interés mensual × meses desde que se recibió el préstamo, aunque se paguen después (por ejemplo, semestralmente).</li>
      <li><b>Depreciación</b>: el terreno no se deprecia. La tasa anual (por ejemplo 7&nbsp;%) es otra forma de dar la vida útil: costo × 7&nbsp;% al año.</li>
    </ul>
    <div class="steps-box"><ol><li>Cuota mensual = monto ÷ meses del contrato (2 años = 24 meses; 01/04/2025 al 30/09/2026 = 18 meses).</li><li>Contar los meses del contrato que caen dentro del periodo que se pide (un semestre son 6 meses; un trimestre, 3).</li><li>Multiplicar. Lo que sobra es el saldo por adelantado (activo si se pagó, pasivo si se cobró).</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>Cuenta los meses con calma: del 01/04 al 30/06 son abril, mayo y junio, <b>3</b> meses. Del 01/08 al 31/12 son <b>5</b>.</li><li>Fíjate en el periodo del estado: si se pide «primer semestre», todo se cuenta hasta el 30/06, no hasta diciembre.</li><li>Si un contrato empieza a fin de mes (por ejemplo, el 28/02), el curso cuenta desde el mes siguiente; lo mismo con la depreciación de un activo comprado en la segunda quincena (los solucionarios lo hacen así).</li><li>Trampa: en el estado de resultados nunca va el pago completo del seguro de un año contratado en julio; va solo julio a diciembre.</li><li>Los gastos que dependen de las ventas (comisiones de 2&nbsp;% «sobre las ventas netas») se calculan después de tener las ventas netas.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-er-devengado">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-er-niveles">
    <h2 class="t-az">5. El formato del curso: de las ventas a la utilidad neta</h2>
''' + tabla([('r', 'Ventas brutas', None, 'c-ing'), ('i', '(−) Devoluciones y rebajas sobre ventas', None, 'c-ing'), ('i', '(−) Descuento por pronto pago concedido', None, 'c-ing'),
             ('sub', 'Ventas netas', None), ('r', '(−) Costo de ventas', None, 'c-ccv'), ('sub', 'Utilidad bruta', None), ('grp', 'Partidas operativas'),
             ('i', 'Gastos de administración (sueldos administrativos, luz, agua, teléfono, depreciación, seguros…)', None, 'c-gas'),
             ('i', 'Gastos de ventas (comisiones, publicidad, fletes sobre ventas, incobrables…)', None, 'c-gas'),
             ('i', 'Otros ingresos y gastos operativos (alquiler ganado, ganancia o pérdida por venta de activo fijo, donaciones)', None, 'c-ing'),
             ('sub', 'Utilidad operativa', None), ('grp', 'Partidas financieras'), ('i', 'Ingresos financieros (intereses ganados, ganancia por diferencia en cambio, ganancia en venta de inversiones)', None, 'c-ing'),
             ('i', 'Gastos financieros (intereses de préstamos, pérdida por diferencia en cambio)', None, 'c-gas'),
             ('sub', 'Utilidad antes de impuesto a la renta', None), ('r', '(−) Impuesto a la renta', None, 'c-gas'), ('tot', 'Utilidad neta', None)],
            ('Empresa S.A.C.', 'Estado de resultados · del 01.01 al 31.12 · en soles')) + '''
    <div class="math">\\[\\text{Impuesto a la renta}=\\text{tasa}\\times\\text{Utilidad antes de impuesto}\\qquad\\text{Utilidad neta}=\\text{UAI}-\\text{IR}\\]</div>
    <div class="steps-box"><ol><li>Ventas netas − costo de ventas = <b>utilidad bruta</b>.</li><li>Utilidad bruta − gastos operativos + ingresos operativos = <b>utilidad operativa</b>.</li><li>Utilidad operativa + ingresos financieros − gastos financieros = <b>utilidad antes de impuesto a la renta</b>.</li><li>Impuesto a la renta = tasa del enunciado (29.5&nbsp;% o 30&nbsp;%) × utilidad antes de impuesto. Utilidad neta = UAI − IR.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li><b>Criterio del curso</b>: los alquileres (pagados o ganados) y la ganancia por venta de activo fijo van en la parte <b>operativa</b>; los intereses (ganados o pagados), en <b>partidas financieras</b>.</li><li>Una ganancia por venta de activo fijo es <b>precio de venta − valor en libros</b> (costo − depreciación acumulada), no el precio completo.</li><li>Si la utilidad antes de impuesto es negativa (pérdida), no hay impuesto a la renta.</li><li>La tasa del impuesto es la que dice el enunciado: en las PC recientes, 29.5&nbsp;%.</li><li>Trampa: si el enunciado te da la utilidad antes de impuesto (como en la PC2 2026-1), úsala para comprobar tu estado: si no te sale, revisa los meses de los devengados.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-er-niveles">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-er-reserva">
    <h2 class="t-mo">6. Reserva legal: 10&nbsp;% de la utilidad neta, con tope</h2>
    <p>La Ley General de Sociedades (Ley 26887, art. 229) obliga a separar cada año <b>al menos el 10&nbsp;%</b> de la utilidad neta (ya descontado el impuesto a la renta) como <span class="c-pn">reserva legal</span>, <b>hasta que la reserva llegue a la quinta parte (20&nbsp;%) del capital</b>. Lo que pase de ese límite no es reserva legal.</p>
    <div class="math">\\[\\mo{\\text{Reserva del periodo}}=\\min\\Big(10\\%\\times\\text{Utilidad neta}\\;;\\;20\\%\\times\\text{Capital}-\\text{Reserva legal que ya existe}\\Big)\\]</div>
''' + asiento([('1', [('Resultados acumulados', 'pn', 4000, 0), ('Reserva legal', 'pn', 0, 4000)], 'Por la reserva legal del periodo: se pasa una parte de las utilidades a la reserva (el patrimonio total no cambia).')]) + '''
    <div class="steps-box"><ol><li>10&nbsp;% de la utilidad neta.</li><li>Tope = 20&nbsp;% del capital social. Espacio que queda = tope − reserva legal inicial.</li><li>La reserva del periodo es el menor de los dos. Reserva final = reserva inicial + reserva del periodo.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>El 10&nbsp;% es sobre la <b>utilidad neta</b> (después del impuesto), no sobre la utilidad antes de impuesto.</li><li>El tope se calcula con el capital social <b>al cierre</b> (si hubo aportes o capitalizaciones en el año, con el capital ya aumentado; así lo hacen los solucionarios).</li><li>Si la reserva ya llegó al 20&nbsp;%, la reserva del periodo es cero. Si hubo pérdida, tampoco hay reserva.</li><li>La reserva legal no es un gasto: no va en el estado de resultados. Es un traslado dentro del patrimonio (de resultados acumulados a reserva legal), y se ve en el estado de cambios en el patrimonio.</li><li>Trampa (PC2 2026-1): 10&nbsp;% daba S/&nbsp;4&nbsp;370.36, pero solo cabían S/&nbsp;4&nbsp;000 hasta el tope de S/&nbsp;32&nbsp;000.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-er-reserva">Ver ejemplos de esta parte →</button>
  </div>''')
    return ('<div class="panel" id="pn-resultados-teoria" role="tabpanel" hidden>\n  ' + LEG % NOTE + '\n  <!-- video:resultados -->\n\n' + '\n\n'.join(B) + '\n</div>\n')
