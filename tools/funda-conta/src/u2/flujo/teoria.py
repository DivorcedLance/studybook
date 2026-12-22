from lib import *

ex_cash, fin_cash, _ = efe('CASH S.A.', 'por el año 2024', 1000, [
    ('Actividades de operación', [('Cobro por ventas al contado', 13000), ('Pago a proveedores de mercadería', -2700), ('Pago de sueldos', -1500), ('Pago de luz y agua', -800)], 'Flujo de efectivo de actividades de operación'),
    ('Actividades de inversión', [('Compra de maquinaria', -2000), ('Compra de acciones', -3000), ('Cobro por venta de activo fijo', 1000)], 'Flujo de efectivo de actividades de inversión'),
    ('Actividades de financiamiento', [('Aporte de socios en efectivo', 5000), ('Préstamo recibido del banco', 2500), ('Pago de dividendos', -3000)], 'Flujo de efectivo de actividades de financiamiento')])
assert fin_cash == 9500

B = []
B.append('''  <!-- video:flujo -->

  <div class="box" id="t-efe-actividades">
    <h2 class="t-az">1. Qué es el EFE: fuentes, usos y tres actividades</h2>
    <p>El <b>estado de flujos de efectivo</b> (EFE) resume el efectivo que <b>entró</b> y el que <b>salió</b> de la empresa en un periodo («del 1 de enero al 31 de diciembre»). Es el único estado que <b>no</b> usa el devengado: aquí solo importa cuándo se cobra o se paga, no cuándo se gana o se consume.</p>
    <ul><li><b>Fuente</b>: toda operación que hace entrar efectivo (cobro a clientes, venta de un activo, aporte de capital en efectivo, préstamo recibido).</li><li><b>Uso</b>: toda operación que hace salir efectivo (pago de sueldos, pago a proveedores, compra de activo fijo, pago de dividendos).</li></ul>
    <p>Cada cobro o pago se clasifica según su <b>naturaleza</b> en una de tres actividades:</p>
    <div class="ctab-wrap"><table class="ctab">
<thead><tr><th>Actividad</th><th>Qué agrupa</th><th>Ejemplos</th></tr></thead>
<tbody>
<tr><td><b>Operación</b></td><td>El giro del negocio: comprar y vender mercadería y pagar lo que cuesta funcionar.</td><td>Cobro a clientes, pago a proveedores, sueldos, alquileres, luz, agua y teléfono, seguros, publicidad, <b>tributos</b> (impuesto a la renta incluido), entregas a rendir.</td></tr>
<tr><td><b>Inversión</b></td><td>Comprar y vender activos de largo plazo.</td><td>Compra o venta de inmuebles, maquinaria, equipos y vehículos; compra o venta de acciones de largo plazo; pago de intangibles (software).</td></tr>
<tr><td><b>Financiamiento</b></td><td>De dónde viene el dinero de la empresa: socios y bancos.</td><td>Aportes de capital en efectivo, préstamos recibidos, pago de cuotas de préstamos, pago de dividendos, <b>pago de intereses</b> (criterio del curso).</td></tr>
</tbody></table></div>
    <div class="steps-box"><ol><li>Para cada dato del enunciado, pregunta primero: <b>¿entró o salió efectivo en este periodo?</b> Si no, no va en el EFE.</li><li>Si movió efectivo, decide la actividad: ¿es del giro (operación), de activos de largo plazo (inversión) o de socios y bancos (financiamiento)?</li><li>Anota entradas en positivo y salidas entre paréntesis.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>La pregunta clave no es «¿qué cuenta es?», sino «<b>¿pasó dinero por la caja?</b>». Una venta al crédito es ingreso en el ER, pero no entra al EFE hasta que se cobra.</li><li>La <b>mercadería</b> se compra para venderla: pagarla es operación. Un <b>camión</b> o un <b>local</b> se compran para usarlos varios años: pagarlos es inversión.</li><li>Pagar un préstamo es financiamiento, pero <b>prestarle</b> dinero a otro o comprar acciones de otra empresa es inversión.</li><li>Trampa de examen: «compra de acciones» de largo plazo es <b>inversión</b>; «aporte de accionistas» (la empresa emite acciones) es <b>financiamiento</b>.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-efe-actividades">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-efe-directo">
    <h2 class="t-ve">2. El método directo, paso a paso</h2>
    <p>En el curso el EFE se hace (y se evalúa) por el <b>método directo</b>: se presentan por separado los principales <b>cobros</b> y <b>pagos</b> de cada actividad. El formato es siempre el mismo:</p>
    <div class="math">\\[\\text{Saldo inicial}+\\underbrace{\\text{flujo de operación}+\\text{flujo de inversión}+\\text{flujo de financiamiento}}_{\\text{aumento o disminución neta}}=\\text{Saldo final}\\]</div>
    <p>El caso práctico de la clase (CASH S.A., año 2024): saldo inicial S/&nbsp;1&nbsp;000 y estos movimientos.</p>
''' + ex_cash + '''
    <div class="steps-box"><ol><li><b>Encabezado</b>: nombre de la empresa, «Estado de flujos de efectivo», el <b>periodo</b> («por el año terminado el 31 de diciembre de 2024» o «del 01.01 al 31.12») y la moneda.</li><li>Lista los cobros y pagos de <b>operación</b> y súmalos: flujo de operación.</li><li>Haz lo mismo con <b>inversión</b> y <b>financiamiento</b>.</li><li>Suma los tres flujos: aumento (o disminución) neta de efectivo.</li><li>Súmale el saldo inicial: el saldo final <b>tiene que ser</b> el efectivo del estado de situación financiera al cierre (o el dato del enunciado).</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>El saldo final del EFE es tu <b>comprobación</b>: si el enunciado da el efectivo final y no te cuadra, falta o sobra un movimiento. Vuelve a la lista.</li><li>Un flujo de actividad puede ser negativo: en inversión casi siempre lo es (la empresa compra activos). No es un error.</li><li>Pon nombres de flujo, no de cuentas: «<b>cobro</b> a clientes», «<b>pago</b> de sueldos», no «ventas» ni «gasto de sueldos».</li><li>En la PC se califica cada línea por separado (en 2026-1, 0.43 puntos cada una): una línea de más (como la depreciación) o de menos cuesta puntos aunque el saldo final salga bien por casualidad.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-efe-directo">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-efe-devengado">
    <h2 class="t-ma">3. Separar lo devengado de lo cobrado o pagado</h2>
    <p>El estado de resultados registra lo <b>devengado</b> (lo ganado o consumido en el periodo, aunque no se haya cobrado ni pagado). El EFE registra lo <b>cobrado o pagado</b>. En casi todos los problemas el enunciado mezcla las dos cosas y hay que separarlas:</p>
    <div class="ctab-wrap"><table class="ctab">
<thead><tr><th>Dato del enunciado</th><th>En el estado de resultados</th><th>En el EFE</th></tr></thead>
<tbody>
<tr><td>Ventas de 100 000, 70 % al contado; del crédito se cobró la mitad</td><td>Ventas 100 000</td><td>Cobro 70 000 + 15 000 = 85 000</td></tr>
<tr><td>Saldo inicial de cuentas por cobrar que se cobró en el año</td><td>Nada (ya fue venta el año pasado)</td><td>Cobro a clientes</td></tr>
<tr><td>Compras al crédito, se pagó el 80 %</td><td>Forman el costo de ventas</td><td>Solo el 80 % pagado</td></tr>
<tr><td>Costo de ventas</td><td>Sí</td><td><b>Nunca</b>: lo que se paga son las compras</td></tr>
<tr><td>Sueldos de 5 000 al mes que se pagan el mes siguiente</td><td>12 × 5 000</td><td>Lo que se pagó en el año: el sueldo pendiente del año anterior + 11 meses</td></tr>
<tr><td>Depreciación y amortización</td><td>Gasto</td><td><b>Nunca</b>: no sale efectivo</td></tr>
<tr><td>Seguro o alquiler pagado por adelantado por 2 años</td><td>Solo los meses consumidos</td><td>Todo lo pagado, el día que se pagó</td></tr>
<tr><td>Estimación de cobranza dudosa (incobrables)</td><td>Gasto</td><td>Nunca</td></tr>
<tr><td>Impuesto a la renta del año que se paga el próximo año</td><td>Gasto</td><td>Nada este año; el IR del año <b>anterior</b> pagado este año sí va (operación)</td></tr>
</tbody></table></div>
    <div class="steps-box"><ol><li>Para cada ingreso o gasto, calcula cuánto se <b>cobró o pagó</b> de verdad en el periodo.</li><li>Suma lo cobrado o pagado de <b>saldos del año anterior</b> (cuentas por cobrar, cuentas por pagar, sueldos por pagar, tributos por pagar) si el enunciado dice que se cancelaron.</li><li>Descarta lo que no movió efectivo: costo de ventas, depreciación, amortización, incobrables, compras y ventas al crédito no cobradas ni pagadas.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>Fórmula útil: <b>cobro a clientes = saldo inicial de cuentas por cobrar + ventas (netas de devoluciones y pronto pago) − saldo final de cuentas por cobrar − castigos</b>. Lo mismo para pagos a proveedores con las cuentas por pagar.</li><li>El <b>descuento por pronto pago concedido</b> reduce lo que se cobra: si se vende 500 000 al crédito y se concede 5 000 de descuento, entran 495 000.</li><li>Las <b>devoluciones</b> de clientes reducen las cuentas por cobrar: no se cobran.</li><li>Trampa frecuente: el enunciado da los fletes de las compras por separado. Si se pagaron, son un pago de operación más (van con los proveedores).</li><li>Lee el verbo: «se registró un gasto», «devengó» o «ascendió a» no es lo mismo que «se pagó» o «se canceló».</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-efe-devengado">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-efe-criterios">
    <h2 class="t-na">4. Criterios del curso para los casos que confunden</h2>
    <p>La norma (NIC 7) deja elegir dónde poner algunos flujos. En el curso se usan estos criterios (son los de los solucionarios de 2026-1): respétalos siempre.</p>
    <div class="ctab-wrap"><table class="ctab">
<thead><tr><th>Movimiento</th><th>Actividad en el curso</th><th>Ojo</th></tr></thead>
<tbody>
<tr><td>Pago de intereses de un préstamo</td><td><b>Financiamiento</b></td><td>Aunque en el ER el gasto por intereses es «financiero», no operativo.</td></tr>
<tr><td>Pago de dividendos</td><td><b>Financiamiento</b></td><td>Solo lo <b>pagado</b>; los dividendos declarados por pagar no son flujo.</td></tr>
<tr><td>Pago de tributos (impuesto a la renta, órdenes de pago de SUNAT)</td><td><b>Operación</b></td><td>—</td></tr>
<tr><td>Cobro por venta de un activo fijo o de un terreno</td><td><b>Inversión</b></td><td>Por el <b>efectivo recibido</b>, no por la ganancia del ER.</td></tr>
<tr><td>Compra de activo fijo pagando una parte</td><td><b>Inversión</b></td><td>Solo la parte pagada; el saldo es una cuenta por pagar diversa.</td></tr>
<tr><td>Cuotas de un préstamo pagadas</td><td><b>Financiamiento</b></td><td>Cuenta cuántas cuotas vencieron dentro del periodo.</td></tr>
<tr><td>Aporte de capital en bienes (inmueble, mercadería, maquinaria)</td><td><b>No es flujo</b></td><td>Cambia el patrimonio (ECPN), pero no entra efectivo.</td></tr>
<tr><td>Capitalización de utilidades, reserva legal</td><td><b>No es flujo</b></td><td>Son movimientos dentro del patrimonio.</td></tr>
<tr><td>Compra de activo fijo o mercadería totalmente al crédito</td><td><b>No es flujo</b> este periodo</td><td>Será flujo cuando se pague.</td></tr>
</tbody></table></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>Si el préstamo es de \\(72\\,000\\) en 18 cuotas, cada cuota es \\(72\\,000\\div18=4\\,000\\). Si se pagaron noviembre y diciembre, en el EFE van \\(2\\times4\\,000=8\\,000\\) de cuotas y, aparte, los intereses pagados.</li><li>Una venta de activo fijo con <b>ganancia</b> aparece en dos estados: la ganancia en el ER (parte operativa) y el <b>precio cobrado</b> en el EFE (inversión). No pongas la ganancia en el EFE.</li><li>En el material del curso también se ubica el <b>cobro de intereses</b> en financiamiento y los <b>dividendos cobrados</b> de inversiones en inversión; los intereses que el banco deposita en la cuenta de la empresa sí aumentan el efectivo.</li><li>Trampa de examen: «el préstamo se negoció el 1 de agosto y se desembolsó el 1 de octubre». El efectivo entra el 1 de octubre.</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-efe-criterios">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-efe-indirecto">
    <h2 class="t-mo">5. Nociones del método indirecto</h2>
    <p>El método indirecto llega al <b>mismo</b> flujo de operación por otro camino: parte de la <b>utilidad neta</b> del ER y la corrige por todo lo que fue devengado pero no movió efectivo. Inversión y financiamiento se presentan igual que en el directo. En el curso solo se pide reconocerlo.</p>
    <div class="math">\\[\\text{Flujo de operación}=\\text{Utilidad neta}+\\text{depreciación y amortización}-\\Delta\\az{\\text{activos corrientes}}+\\Delta\\na{\\text{pasivos corrientes}}\\]</div>
    <div class="steps-box"><ol><li>Empieza con la utilidad neta.</li><li>Suma los gastos que no son salida de efectivo (depreciación, amortización, incobrables).</li><li>Resta el aumento de cuentas por cobrar e inventarios (se vendió o compró, pero el dinero no está); suma el aumento de cuentas por pagar, sueldos por pagar o tributos por pagar (se gastó, pero aún no se paga).</li><li>Quita las ganancias por venta de activo fijo (ese dinero ya está en inversión).</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul><li>Directo: «¿cuánto cobré y cuánto pagué?». Indirecto: «¿por qué mi utilidad no es igual a mi efectivo?». Los dos dan el mismo flujo de operación.</li><li>Pregunta de teoría que se repite: «el estado que <b>no</b> se elabora sobre la base del devengado es el estado de flujos de efectivo».</li></ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-efe-indirecto">Ver ejemplos de esta parte →</button>
  </div>''')

write('teoria', '\n'.join(B))
