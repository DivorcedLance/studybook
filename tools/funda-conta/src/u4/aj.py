"""Tema 1 · Asientos de ajuste (abreviatura aj)."""
from lib import *

L = lambda c, t: '<span class="u u-%s">%s</span>' % (c, t)

# =====================================================================================  TEORÍA
TEORIA = '''
  <div class="box" id="t-aj-que">
    <h2 class="t-mo">1. ¿Qué es un asiento de ajuste?</h2>
    <p>Un ajuste es un asiento que <b>regulariza las cuentas para que muestren su saldo real al terminar el período</b>. Durante el año se registran las operaciones cuando ocurren (se compra, se paga, se cobra), pero al cierre hay cosas que «pasaron» sin un documento que las dispare: el seguro se fue consumiendo, la máquina se desgastó, los sueldos de diciembre se ganaron pero no se pagaron, un cliente ya no va a pagar.</p>
    <p>La idea que está detrás es el <b>devengado</b>: un gasto o un ingreso se reconoce en el período en que se genera, no cuando se paga o se cobra.</p>
    <p>Los tipos de ajuste del curso: <b>costo de ventas</b>; <b>gastos e ingresos acumulados</b>; <b>devengamiento de gastos pagados por adelantado e ingresos cobrados por adelantado</b>; <b>depreciación y amortización</b>; <b>estimación de cobranza dudosa</b>. En las PC también salen: rendición de cuentas, intereses no registrados, operaciones que nadie registró y errores de años anteriores.</p>
    ''' + steps([
        '<b>¿Qué saldo tiene hoy la cuenta?</b> Míralo en el balance de comprobación.',
        '<b>¿Qué saldo debería tener al 31 de diciembre?</b> Cuenta los meses, calcula la depreciación, la estimación, etc.',
        '<b>Ajusta solo la diferencia</b> con un asiento: casi siempre una cuenta del estado de resultados (gasto o ingreso) y una del estado de situación financiera (activo o pasivo).',
        'Escribe el <b>elemento</b> de cada cuenta (Act, Act-, Pas, Pn, Ing, Ing-, Gas, CCV) y una glosa corta.']) + plan([
        'En las PC de 2026-1, <b>no poner el elemento (o ponerlo mal) bajaba el 20 % del puntaje</b> de la pregunta. Act- es para las cuentas que restan a un activo: depreciación acumulada, amortización acumulada y estimación de cobranza dudosa.',
        'Un ajuste <b>casi nunca toca Efectivo</b>: el dinero ya se movió (o se moverá el próximo año). Si en tu ajuste aparece Efectivo, pregúntate si en realidad estás registrando una operación que se olvidó (eso también sale en las PC: ver la parte 8).',
        'Si un ítem <b>no requiere ajuste</b>, el enunciado pide «indicarlo expresamente». Escribir «No corresponde ajuste porque…» también da puntos.',
        'Se trabaja con dos decimales: S/&nbsp;2&nbsp;666.67, no S/&nbsp;2&nbsp;667.',
        'Cada ítem es independiente: no mezcles los datos de un ítem con los de otro, salvo que el enunciado lo diga.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-que">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-cv">
    <h2 class="t-ma">2. Costo de ventas (sistema periódico)</h2>
    <p>En el sistema periódico, durante el año las compras se registran en <b>Compras</b> (CCV) y no en Mercadería, y en cada venta no se registra el costo. Por eso, al cierre, la cuenta <b>Mercadería</b> todavía tiene el inventario <b>inicial</b>, y el costo de lo vendido no está en ninguna parte. El ajuste lo calcula con el <b>inventario físico</b> (el conteo del 31 de diciembre):</p>
    <div class="math">\\[\\ma{\\text{Costo de ventas}}=\\az{\\text{II}}+\\text{Compras}+\\text{Fletes s/compras}-\\text{Devol. y rebajas s/compras}-\\text{Desc. obtenidos}-\\az{\\text{IF}}\\]</div>
    <p>El asiento (así lo hacen los solucionarios 2026-1): <b>Costo de ventas</b> (Gas) al debe; las cuentas CCV se «cierran» al revés de su saldo (Compras y Fletes al haber; Devoluciones y descuentos obtenidos al debe); y <b>Mercadería</b> (Act) se mueve por la diferencia entre el inventario final y el inicial: al haber si bajó, al debe si subió.</p>
    ''' + steps([
        'Ubica en el balance: Mercadería (II), Compras, Fletes, Devoluciones y descuentos obtenidos.',
        'Antes del costo de ventas, corrige la mercadería: faltantes o robos (Pérdida de mercadería, Gas / Mercadería), donaciones recibidas (Mercadería / Ingreso por donación), mercadería en tránsito que ya llegó (Compras y Fletes / Mercadería en tránsito).',
        'Calcula el CV con la fórmula y el inventario físico.',
        'Arma el asiento y revisa que el saldo final de Mercadería sea el inventario físico.']) + plan([
        'El inventario inicial <b>es el saldo de Mercadería del balance de comprobación</b> (en el sistema periódico no se movió en todo el año).',
        'Si el kárdex dice S/&nbsp;3&nbsp;600 y el conteo S/&nbsp;3&nbsp;400, el inventario final es el <b>físico</b> (3&nbsp;400). Los S/&nbsp;200 que faltan son una pérdida.',
        '<b>Mercadería en tránsito</b>: si ya llegó, pasa a Compras y Fletes y entra en el costo; si no ha llegado, se queda como activo y no entra en el cálculo.',
        'Error típico: restar las devoluciones sobre <b>ventas</b>. Esas son Ing- y van al estado de resultados restando a las ventas, no al costo.',
        'El pronto pago <b>obtenido</b> (al comprar) es CCV y resta en el costo; el pronto pago <b>concedido</b> (al vender) es gasto y resta a las ventas en el ER.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-cv">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-acum">
    <h2 class="t-na">3. Gastos e ingresos acumulados (devengados y no registrados)</h2>
    <p>Son gastos que ya se consumieron o ingresos que ya se ganaron, pero que todavía <b>no se pagaron ni se cobraron</b>, y por eso nadie los registró. El ajuste los reconoce contra una cuenta por pagar o por cobrar.</p>
    ''' + tabla(['Caso', 'Debe', 'Haber'], [
        ['Sueldos de diciembre no pagados', 'Gasto por sueldos ' + el('Gas'), 'Sueldos por pagar ' + el('Pas')],
        ['Luz, agua y teléfono de diciembre (se paga en enero)', 'Gasto LAT ' + el('Gas'), 'Otras cuentas por pagar ' + el('Pas')],
        ['Intereses de un préstamo que se pagan al vencimiento', 'Gasto por intereses ' + el('Gas'), 'Intereses por pagar ' + el('Pas')],
        ['Intereses ganados por un depósito, aún no cobrados', 'Intereses por cobrar ' + el('Act'), 'Ingreso por intereses ' + el('Ing')],
    ], num_cols=[], sticky=False) + steps([
        'Cuenta los meses devengados en el año: desde que empezó (el préstamo, el contrato) hasta el 31 de diciembre.',
        'Multiplica por el monto mensual y resta lo que ya esté registrado.',
        'Registra la diferencia: gasto contra «por pagar» o «por cobrar» contra ingreso.']) + plan([
        'Los intereses se devengan <b>mes a mes desde el desembolso</b>, aunque se paguen al final. Préstamo del 1 de junio: junio a diciembre son <b>7 meses</b>.',
        'Para los sueldos, compara lo que debería haber en el año (12 × sueldo) con el saldo del balance: si dice 11 meses, falta diciembre.',
        'Si el sueldo se pagó y registró el último día del mes, <b>no hay ajuste</b>: ya está todo.',
        'Si un préstamo <b>no se registró en absoluto</b>, primero registra el desembolso (Efectivo / Préstamos por pagar), luego los pagos que hubo y al final el interés devengado.',
        'Contrato con meses gratis (2026-1): el gasto se reparte en línea recta en todo el contrato. 5 años, el año 1 gratis y 4 años a S/&nbsp;12&nbsp;000: gasto anual = 48&nbsp;000 ÷ 5 = 9&nbsp;600, aunque el año 1 no se pague nada.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-acum">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-dif">
    <h2 class="t-az">4. Pagos y cobros por adelantado (devengamiento)</h2>
    <p>Cuando se paga por adelantado (un seguro, publicidad, alquiler), se registra un <b>activo</b>: «Seguro pagado por adelantado». Al cierre, la parte del servicio que ya se usó deja de ser activo y pasa a gasto. Al revés, cuando se cobra por adelantado se registra un <b>pasivo</b> (se le debe el servicio o la mercadería al cliente) y al cierre la parte ya prestada pasa a ingreso.</p>
    ''' + tabla(['Caso', 'Debe', 'Haber'], [
        ['Pagado por adelantado, parte ya usada', 'Gasto (seguros, publicidad…) ' + el('Gas'), '… pagado por adelantado ' + el('Act')],
        ['Cobrado por adelantado, parte ya prestada', '… cobrado por adelantado / Ingresos diferidos ' + el('Pas'), 'Ingreso (alquileres, servicios…) ' + el('Ing')],
        ['Se cobró todo como ingreso, pero una parte aún no se gana', 'Ingreso ' + el('Ing'), '… cobrado por adelantado ' + el('Pas')],
        ['Se pagó todo como gasto, pero una parte aún no se usa', '… pagado por adelantado ' + el('Act'), 'Gasto ' + el('Gas')],
    ], num_cols=[], sticky=False) + steps([
        'Monto mensual = monto pagado o cobrado ÷ meses del contrato.',
        'Meses devengados = desde que <b>entra en vigencia</b> hasta el 31 de diciembre (no desde que se pagó).',
        'Devengado del año = monto mensual × meses devengados. Lo que queda es el saldo del activo o del pasivo.']) + plan([
        'Trampa frecuente: «se pagó el 1 de julio, la cobertura entró en vigencia en octubre». Se cuentan <b>3 meses</b> (octubre a diciembre), no 6.',
        'Si el servicio no es lineal (2026-1: «el 40 % del esfuerzo es el primer mes»), se devenga según lo que dice el contrato, mes por mes.',
        'Mira <b>cómo se registró</b> al cobrar o pagar. Si se abonó directamente a Ingresos, el ajuste va al revés: se saca de ingresos lo que aún no se gana.',
        'Un seguro de 2 años ya ajustado el año pasado: este año se devenga solo lo de este año (los meses del año pasado ya son gasto de ese año).',
        'En la diapositiva 7 del curso «Alquiler cobrado por adelantado» aparece como «Act»: es un error. Es <b>pasivo</b>.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-dif">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-dep">
    <h2 class="t-az">5. Depreciación y amortización</h2>
    <p>Los activos fijos (edificios, maquinaria, vehículos, muebles) se desgastan; los intangibles (software, marcas, patentes) se consumen con el tiempo. Cada año una parte del costo pasa a gasto: <b>depreciación</b> en los activos fijos y <b>amortización</b> en los intangibles. El costo del activo no se toca: lo acumulado se lleva en una cuenta correctora (Act-).</p>
    <div class="math">\\[\\ma{\\text{Depreciación del año}}=\\frac{\\az{\\text{Costo}}-\\text{Valor residual}}{\\text{Vida útil (años)}}\\times\\frac{\\text{meses de uso en el año}}{12}\\]</div>
    <p>Asiento: Gasto por depreciación (Gas) / Depreciación acumulada (Act-). En intangibles: Gasto por amortización (Gas) / Amortización acumulada (Act-).</p>
    ''' + steps([
        'Base depreciable = costo − valor residual (o de rescate). Si no hay valor residual, es el costo.',
        'Depreciación anual = base ÷ vida útil (o base × tasa anual). Depreciación mensual = anual ÷ 12.',
        'Meses del año: si se compró el 1 de abril, abril a diciembre = 9 meses. Si ya tiene años de uso, el año completo = 12 meses.',
        'Si hay años anteriores sin depreciar (o mal depreciados), la parte de esos años va a <b>Resultados acumulados</b> (Pn), no al gasto de este año.']) + plan([
        '<b>Los terrenos no se deprecian.</b> Si el balance trae «Depreciación acumulada de terrenos», es un error a corregir.',
        'Con tasa: «10 % anual» con valor residual = (costo − valor residual) × 10 %. Sin valor residual = costo × 10 %.',
        'Activo comprado un día distinto del 1: el curso suele contar desde el mes siguiente (2026-1: compra del 25 de octubre → desde noviembre). Si el enunciado dice «se puso en uso inmediatamente», cuenta ese mes.',
        'No se deprecia más allá de la vida útil: si al inicio del año ya quedaban 4 meses de vida, solo se deprecian 4 meses.',
        'Si el balance ya trae una depreciación acumulada, compárala con la que debería tener: la diferencia de años anteriores va a resultados acumulados.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-dep">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-cd">
    <h2 class="t-na">6. Cobranza dudosa: estimar, recuperar y castigar</h2>
    <p>Al final del período se estima la parte de las cuentas por cobrar que posiblemente no se va a cobrar. Se reconoce un gasto y se crea una cuenta correctora, <b>Estimación de cuentas de cobranza dudosa</b> (Act-), que resta a las cuentas por cobrar en el ESF. Las cuentas por cobrar no se tocan hasta que se cobra o se castiga.</p>
    ''' + tabla(['Situación', 'Asiento'], [
        ['Estimar (ajuste)', 'Gasto por cobranza dudosa ' + el('Gas') + ' / Estimación ' + el('Act-')],
        ['Se cobra una cuenta provisionada <b>en el mismo período</b>', '① Efectivo ' + el('Act') + ' / Cuentas por cobrar ' + el('Act') + '<br>② Estimación ' + el('Act-') + ' / Gasto por cobranza dudosa ' + el('Gas')],
        ['Se cobra una cuenta provisionada <b>en otro período</b>', '① Efectivo / Cuentas por cobrar<br>② Estimación ' + el('Act-') + ' / Ingreso por recupero de cuentas incobrables ' + el('Ing')],
        ['Castigo (ya no se cobrará; estaba provisionada)', 'Estimación ' + el('Act-') + ' / Cuentas por cobrar ' + el('Act')],
        ['Se cobra una cuenta ya castigada', 'Efectivo ' + el('Act') + ' / Ingreso por recupero de cuentas incobrables ' + el('Ing')],
    ], num_cols=[], sticky=False) + steps([
        'Primero registra cobros y castigos (cambian los saldos de cuentas por cobrar y de la estimación).',
        'Estimación requerida = % × saldo de cuentas por cobrar (o 100 % de las facturas específicas que no se cobrarán).',
        'Ajuste = estimación requerida − saldo actual de la estimación. Si sale negativo, sobra estimación: se revierte (Estimación / Ingreso por recupero).']) + plan([
        'El error más común: registrar el % completo sin restar lo que ya hay en la estimación. Si se requieren 1&nbsp;500 y ya hay 1&nbsp;100, el ajuste es 400.',
        'Si la estimación tiene <b>saldo deudor</b> (inusual, 2026-1), se suma: requerido 1&nbsp;500 acreedor desde 400 deudor → ajuste de 1&nbsp;900.',
        'El castigo <b>no es gasto</b>: el gasto ya se reconoció cuando se estimó. Solo se dan de baja las dos cuentas.',
        'Cuando una factura ya tiene estimación específica del 100 %, no vuelvas a aplicarle el % general: el % general va solo a «las demás facturas».',
        'En los solucionarios a veces la estimación aparece como «Act» o como «Provisión»: el elemento correcto es Act- (resta al activo).']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-cd">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-rend">
    <h2 class="t-ma">7. Rendición de cuentas (entregas a rendir)</h2>
    <p>Cuando la empresa le entrega dinero a un trabajador para un viaje o una compra, no es gasto todavía: es un activo, <b>Entregas a rendir cuenta</b> (el trabajador «debe» explicar en qué lo gastó). Cuando presenta la rendición, la cuenta se cancela así:</p>
    ''' + tabla(['Qué pasó con el dinero', 'Cuenta', 'Lado'], [
        ['Gastos aceptados (pasajes, hospedaje, alimentación)', 'Gasto por viáticos ' + el('Gas'), 'Debe'],
        ['Gastos rechazados (personales: souvenirs, perfumes, entradas)', 'Cuentas por cobrar al personal ' + el('Act'), 'Debe'],
        ['Sobrante devuelto', 'Efectivo ' + el('Act'), 'Debe'],
        ['Gastó más de lo entregado y se le aceptó', 'Cuentas por pagar al personal ' + el('Pas'), 'Haber'],
        ['Lo que se le entregó', 'Entregas a rendir cuenta ' + el('Act'), 'Haber'],
    ], num_cols=[], sticky=False) + plan([
        'Solo es gasto lo que <b>la empresa acepta</b>. Lo personal no es gasto de la empresa: el trabajador lo debe (cuenta por cobrar al personal) o se le descuenta.',
        'Cuadra siempre: entregado = aceptado + rechazado + devuelto (− lo que la empresa le debe si gastó de más).',
        'Si el saldo de «entregas a rendir» incluye varias entregas, solo se cancela la parte rendida.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-rend">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-err">
    <h2 class="t-mo">8. Operaciones no registradas, registros equivocados y errores de años anteriores</h2>
    <p>En las PC el contador «se olvidó» de registrar algo o lo registró mal. El ajuste deja las cuentas como si se hubiera hecho bien desde el principio.</p>
    ''' + steps([
        '<b>Operación no registrada</b> (un préstamo, la compra de una marca, la compra y venta de acciones): regístrala completa, con sus pagos, y después su ajuste (interés, amortización).',
        '<b>Registro equivocado</b>: escribe el asiento correcto y el que se hizo; el ajuste es la diferencia (se anula lo que sobra y se agrega lo que falta).',
        '<b>Error de un año anterior</b> (depreciación o amortización de años pasados que no se registró, o que se registró de más): la parte de años anteriores va a <b>Resultados acumulados</b> (Pn), porque esos gastos ya no son de este año.']) + plan([
        'Ejemplo de registro equivocado: una venta al crédito registrada como venta al contado. Lo hecho: Efectivo / Ventas. Lo correcto: Cuentas por cobrar / Ventas. Ajuste: Cuentas por cobrar / Efectivo.',
        'Un terreno «depreciado» por error el año pasado: se revierte la depreciación acumulada contra resultados acumulados (el gasto se fue a resultados de ese año).',
        'Inversiones compradas y vendidas en el año sin registrar: compra (Inversiones / Efectivo) y venta (Efectivo / Inversiones y la ganancia como ingreso).',
        'Los dividendos declarados <b>no son ajuste ni gasto</b>: se cargan a resultados acumulados (Pn) contra Dividendos por pagar (Pas).']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-err">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-aj-no">
    <h2 class="t-ve">9. Cuándo no hay ajuste (y hay que decirlo)</h2>
    <p>Todas las PC piden: «si no corresponde registrar ajuste alguno, indicarlo expresamente». Casos que se repiten:</p>
    <ul>
      <li><b>Cobros adelantados de mercadería que se entregará el próximo año</b> (anticipos de clientes): siguen siendo pasivo. No se ganó nada todavía (PC3 2026-0, ítem 8).</li>
      <li>Sueldos o servicios <b>pagados y registrados</b> el último día del mes: el gasto ya está.</li>
      <li><b>Terrenos</b>: no se deprecian.</li>
      <li>Mercadería en tránsito que <b>todavía no llega</b>: sigue como activo.</li>
      <li>Un seguro, alquiler o anticipo del que el enunciado no da ninguna información para devengar.</li>
      <li>Operaciones del <b>próximo año</b> (un préstamo que se negocia en diciembre pero se desembolsa en enero).</li>
    </ul>
    ''' + plan(['Escribe «No corresponde ajuste» <b>y el porqué</b> en una línea: así el corrector ve que lo analizaste.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-aj-no">Ver ejemplos de esta parte →</button>
  </div>
'''

# =====================================================================================  EJERCICIOS (PD6 2025-2)
PD6_ENUN = ('<p>Práctica dirigida 6 (2025-2). El contador de «Importadora Peruana de Neumáticos S.A.C.» dejó inconcluso el cierre de 2024. '
            'Con el balance de comprobación al 31 de diciembre de 2024 (está completo en el ejercicio 1 de «Balance constructivo») y su lista de ajustes:</p>')


def ej_aj1():
    a = asiento([
        ('1', [('Pérdida de mercadería', 'Gas', 200, 0), ('Mercadería', 'Act', 0, 200)], 'Por el faltante de inventario (kárdex 3&nbsp;600 − físico 3&nbsp;400).'),
        ('2', [('Mercadería', 'Act', 700, 0), ('Donaciones de mercadería recibidas', 'Ing', 0, 700)], 'Por la mercadería recibida en donación de una empresa relacionada.'),
        ('3', [('Costo de ventas', 'Gas', 61800, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 1800, 0), ('Compras', 'CCV', 0, 15000),
               ('Fletes y seguros sobre compras', 'CCV', 0, 1500), ('Mercadería', 'Act', 0, 47100)], 'Por el costo de ventas del año (sistema periódico).')])
    sol = (paso(1, 'Leer el enunciado') + lect('El resultado del ' + L('az', 'inventario físico') + ' al final del año fue de S/3,400 identificándose un faltante de S/200, pues el kárdex mostraba S/3,600, con lo cual se declara ' + L('ma', 'pérdida de mercadería por S/200') + '. Tampoco se había registrado la ' + L('ve', 'mercadería recibida como donación') + ' de una empresa relacionada por un valor de S/ 700.') +
           '<p>Del balance: Mercadería (inventario inicial) 50&nbsp;000; Compras 15&nbsp;000; Fletes y seguros s/compras 1&nbsp;500; Devoluciones y rebajas s/compras 1&nbsp;800.</p>' +
           paso(2, 'Primero, corregir la mercadería') + '<p>El faltante es una pérdida (gasto) y la donación es mercadería que entró sin pagar (ingreso). Las dos cambian la cuenta Mercadería antes de calcular el costo.</p>' +
           calc([('Mercadería según balance (inventario inicial)', 50000), ('− faltante', -200), ('+ donación recibida', 700), ('Mercadería antes del costo de ventas', 50500, 'sub')]) +
           paso(3, 'Calcular el costo de ventas') +
           calc([('Inventario inicial (corregido)', 50500), ('+ Compras', 15000), ('+ Fletes y seguros s/compras', 1500), ('− Devoluciones y rebajas s/compras', -1800), ('− Inventario final (físico)', -3400), ('Costo de ventas', 61800, 'tot')]) +
           '<p>Mercadería tiene que quedar en 3&nbsp;400 (el físico): baja de 50&nbsp;500 a 3&nbsp;400, o sea <b>47&nbsp;100 al haber</b>.</p>' +
           paso(4, 'Los asientos') + a)
    return art('aj1', '1', 'Costo de ventas con faltante y donación', 2, PD6_ENUN + '<p>1a. El resultado del inventario físico al final del año fue de S/&nbsp;3&nbsp;400, identificándose un faltante de S/&nbsp;200, pues el kárdex mostraba S/&nbsp;3&nbsp;600, con lo cual se declara pérdida de mercadería por S/&nbsp;200. Tampoco se había registrado la mercadería recibida como donación de una empresa relacionada por un valor de S/&nbsp;700.</p>',
               sol, 'Pérdida 200; donación 700; costo de ventas S/&nbsp;61&nbsp;800 y Mercadería queda en S/&nbsp;3&nbsp;400.', chip='ok', teo='t-aj-cv', goto='ex-aj1-1')


def ej_aj2():
    a = asiento([
        ('4', [('Gasto por sueldos', 'Gas', 1500, 0), ('Sueldos por pagar', 'Pas', 0, 1500)], 'Por el sueldo de diciembre, devengado y pagado recién en enero.'),
        ('5', [('Gasto por intereses', 'Gas', 1330, 0), ('Intereses por pagar', 'Pas', 0, 1330)], 'Por los intereses de junio a diciembre (7 × S/&nbsp;190).')])
    sol = (paso(1, 'Leer el enunciado') + lect('a. Los ' + L('ma', 'sueldos') + ' se pagan el último día útil de cada mes y ascienden a S/1,500 mensual; sin embargo, el pago de diciembre recién se realizó el 6 de enero de 2025. b. La empresa recibió un ' + L('na', 'préstamo bancario por S/ 38,000') + ' el 1 de junio de 2024 por un plazo de 1 año y con ' + L('ma', 'intereses mensuales de S/ 190') + '. El principal y los intereses se pagan al término del plazo.') +
           paso(2, 'Sueldos: lo que debería haber contra lo registrado') +
           calc([('Sueldos del año (12 × 1&nbsp;500)', 18000), ('Sueldos según balance (11 meses pagados)', -16500), ('Falta registrar (diciembre)', 1500, 'tot')]) +
           '<p>El sueldo de diciembre es gasto de 2024 (se trabajó en diciembre) aunque se pague en enero: queda como pasivo.</p>' +
           paso(3, 'Intereses: contar los meses desde el desembolso') +
           '<p>De junio a diciembre son 7 meses (junio, julio, agosto, setiembre, octubre, noviembre, diciembre).</p>' +
           calc([('Interés mensual', 190), ('× meses devengados en 2024', '× 7'), ('Gasto por intereses 2024', 1330, 'tot')]) +
           '<p>El préstamo en sí (38&nbsp;000) ya está registrado en el balance: no se toca. Solo falta el interés devengado.</p>' + paso(4, 'Los asientos') + a)
    return art('aj2', '2', 'Sueldos de diciembre e intereses del préstamo', 1, PD6_ENUN + '<p>2a. Por política de la empresa, los sueldos se pagan el último día útil de cada mes y ascienden a S/&nbsp;1&nbsp;500 mensuales; sin embargo, debido a la ausencia intempestiva del contador, el pago de diciembre recién se realizó el 6 de enero de 2025.</p><p>2b. La empresa recibió un préstamo bancario por S/&nbsp;38&nbsp;000 el 1 de junio de 2024 por un plazo de 1 año y con intereses mensuales de S/&nbsp;190. El pago del principal y de los intereses será abonado al término del plazo del préstamo.</p>',
               sol, 'Sueldos por pagar S/&nbsp;1&nbsp;500; intereses por pagar S/&nbsp;1&nbsp;330.', chip='ok', teo='t-aj-acum', goto='ex-aj2-1')


def ej_aj3():
    a = asiento([
        ('6', [('Gasto por publicidad', 'Gas', 1500, 0), ('Publicidad pagada por adelantado', 'Act', 0, 1500)], 'Por la publicidad de agosto a diciembre (5 × S/&nbsp;300).'),
        ('7', [('Gasto por seguros', 'Gas', 2250, 0), ('Seguros pagados por adelantado', 'Act', 0, 2250)], 'Por el seguro de octubre a diciembre (3 × S/&nbsp;750).'),
        ('8', [('Alquileres cobrados por adelantado', 'Pas', 800, 0), ('Ingreso por alquileres', 'Ing', 0, 800)], 'Por el alquiler devengado de mayo a diciembre (8 × S/&nbsp;100).')])
    sol = (paso(1, 'Leer el enunciado') + lect('a. El 1 de agosto pagó S/3,600 por ' + L('az', 'publicidad mensual por 12 meses') + ', vigente desde la firma. b. El 1 de julio pagó S/18,000 por ' + L('az', 'seguros') + '; la cobertura, de 24 meses, ' + L('ma', 'entró en vigencia en octubre') + '. c. Alquiló una maquinaria por 12 meses, ' + L('na', 'cobrando por adelantado') + ' S/1,200, firmado el 2 de mayo y vigente desde la firma.') +
           paso(2, 'Monto mensual y meses devengados') +
           tabla(['Concepto', 'Monto', 'Meses del contrato', 'Mensual', 'Meses en 2024', 'Devengado 2024', 'Queda'], [
               ['Publicidad (activo)', 3600, 12, 300, '5 (ago–dic)', 1500, 2100],
               ['Seguros (activo)', 18000, 24, 750, '3 (oct–dic)', 2250, 15750],
               ['Alquiler cobrado (pasivo)', 1200, 12, 100, '8 (may–dic)', 800, 400]]) +
           '<p>El seguro se pagó en julio, pero los meses se cuentan <b>desde que empieza la cobertura</b> (octubre). Contar desde julio (6 meses) es el error típico.</p>' +
           '<p>El alquiler cobrado es un pasivo: la empresa le debe al cliente el uso de la máquina. La parte de mayo a diciembre ya se prestó: deja de ser pasivo y pasa a ingreso.</p>' +
           paso(3, 'Los asientos') + a)
    return art('aj3', '3', 'Publicidad, seguros y alquiler por adelantado', 2, PD6_ENUN + '<p>3a. El 1 de agosto de 2024 la compañía pagó S/&nbsp;3&nbsp;600 por el servicio de publicidad mensual por 12 meses, que entró en vigencia al momento de la firma.</p><p>3b. El 1 de julio la empresa pagó S/&nbsp;18&nbsp;000 por seguros contra incendio y robo de mercadería. La cobertura, de 24 meses, entró en vigencia en octubre de 2024.</p><p>3c. La compañía alquiló una maquinaria a su empresa vinculada por un plazo de 12 meses, cobrándose de forma adelantada las 12 cuotas de alquiler por un total de S/&nbsp;1&nbsp;200, firmándose el día 2 de mayo de 2024. El contrato entró en vigencia el momento de la firma.</p>',
               sol, 'Gasto por publicidad S/&nbsp;1&nbsp;500; gasto por seguros S/&nbsp;2&nbsp;250; ingreso por alquileres S/&nbsp;800.', chip='ok', teo='t-aj-dif', goto='ex-aj3-1')


def ej_aj4():
    a = asiento([
        ('9', [('Gasto por depreciación de maquinaria', 'Gas', 2331.67, 0), ('Depreciación acumulada de maquinaria', 'Act-', 0, 2331.67)], 'Por la depreciación de 2024 (480 + 1&nbsp;851.67).'),
        ('10', [('Gasto por amortización de intangibles', 'Gas', 1500, 0), ('Resultados acumulados', 'Pn', 750, 0), ('Amortización acumulada de intangibles', 'Act-', 0, 2250)], 'Por la amortización del software: 2024 al gasto y 2023 (no registrada) contra resultados acumulados.')])
    sol = (paso(1, 'Leer el enunciado') + lect('a. Tasa de depreciación de ' + L('az', 'maquinarias y equipos') + ': 10 % anual. Incluye un ítem de S/4,800 adquirido el 1 de enero de 2024; el resto se adquirió el 1 de febrero de 2024. b. El 1 de julio de 2023 se adquirió el ' + L('az', 'derecho de uso de un software') + ' por 2 años, S/3,000. El contador ' + L('mo', 'nunca registró la amortización') + '.') +
           paso(2, 'Depreciación: separar por fecha de compra') +
           '<p>El balance trae Maquinaria y equipos por 25&nbsp;000: 4&nbsp;800 del 1 de enero y 25&nbsp;000 − 4&nbsp;800 = 20&nbsp;200 del 1 de febrero.</p>' +
           tabla(['Ítem', 'Costo', 'Anual (10 %)', 'Meses 2024', 'Depreciación 2024'], [
               ['Compra del 1 de enero', 4800, 480, 12, 480], ['Compra del 1 de febrero', 20200, 2020, '11 (feb–dic)', 1851.67],
               dict(cells=['Total', 25000, '', '', 2331.67], cls='tot')]) +
           '<div class="math">\\[20\\,200\\times10\\%\\times\\frac{11}{12}=1\\,851.67\\]</div>' +
           paso(3, 'Amortización: separar 2023 y 2024') +
           calc([('Amortización mensual (3&nbsp;000 ÷ 24 meses)', 125), ('2023: julio a diciembre (6 meses)', 750), ('2024: año completo (12 meses)', 1500), ('Amortización acumulada al 31.12.2024', 2250, 'tot')]) +
           '<p>Los 750 de 2023 son gasto de <b>otro año</b>: ese resultado ya se cerró y está en resultados acumulados. Por eso se cargan a Resultados acumulados (Pn), no al gasto de 2024.</p>' +
           paso(4, 'Los asientos') + a)
    return art('aj4', '4', 'Depreciación con dos fechas y amortización atrasada', 2, PD6_ENUN + '<p>4a. La tasa de depreciación de las maquinarias y equipos es del 10 % anual. La cuenta maquinarias y equipos incluye un ítem de S/&nbsp;4&nbsp;800 adquirido el 1 de enero de 2024. El resto de maquinarias fue adquirida el 1 de febrero de 2024.</p><p>4b. El 1 de julio de 2023 se adquirió el derecho de uso de un software informático por 2 años, valorizado en S/&nbsp;3&nbsp;000. El contador nunca registró la amortización de este activo intangible.</p>',
               sol, 'Depreciación 2024 S/&nbsp;2&nbsp;331.67; amortización 2024 S/&nbsp;1&nbsp;500 y S/&nbsp;750 contra resultados acumulados.', chip='ok', teo='t-aj-dep t-aj-err', goto='ex-aj4-1')


def ej_aj5():
    a = asiento([
        ('11', [('Efectivo', 'Act', 6000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 6000)], 'Por el cobro de la factura 13245.'),
        ('12', [('Estimación de cuentas de cobranza dudosa', 'Act-', 6000, 0), ('Ingreso por recupero de cuentas de cobranza dudosa', 'Ing', 0, 6000)], 'Por el recupero de una cuenta provisionada el año anterior.'),
        ('13', [('Estimación de cuentas de cobranza dudosa', 'Act-', 2000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 2000)], 'Por el castigo de la factura 10234.'),
        ('14', [('Gasto por cobranza dudosa', 'Gas', 5000, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 5000)], 'Por la estimación del 100 % de la factura de Camión City.'),
        ('15', [('Gasto por cobranza dudosa', 'Gas', 1550, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 1550)], 'Por la estimación del 5 % de las demás facturas (5 % × 31&nbsp;000).')])
    det = tabla(['Cliente', 'Factura N.º', 'Monto', 'Cobranza dudosa'], [['El Rayo S.A.C.', '13245', 6000, 6000], ['Motorbus S.A.C.', '10234', 2000, 2000], ['Camión City S.A.C.', '11945', 5000, ''], ['La 50 S.A.C.', '11980', 3000, ''], ['Otros clientes', '', 28000, ''], dict(cells=['Total', '', 44000, 8000], cls='tot')])
    sol = (paso(1, 'Leer el enunciado') + lect('i. Se ' + L('az', 'cobra la factura 13245') + ' (' + L('ve', 'provisionada el año pasado') + ') por S/ 6,000. ii. Se ' + L('mo', 'castiga') + ' la factura 10234 por S/ 2,000. iii. Camión City no podrá pagar: ' + L('ma', 'estimación del 100 %') + '. iv. Por las ' + L('ma', 'demás facturas, 5 %') + '.') +
           paso(2, 'i · Cobro de una cuenta provisionada en otro período') +
           '<p>Son dos asientos: el cobro normal (Efectivo / Cuentas por cobrar) y la reversión de la estimación. Como el gasto se reconoció <b>el año pasado</b>, no se puede «anular» ese gasto: se reconoce un <b>ingreso por recupero</b>.</p>' +
           paso(3, 'ii · Castigo') + '<p>Ya estaba provisionada: se dan de baja la cuenta por cobrar y su estimación. No hay gasto nuevo.</p>' +
           paso(4, 'iii y iv · Estimación nueva') +
           calc([('Camión City: 100 % de 5&nbsp;000', 5000), ('Demás facturas: La 50 (3&nbsp;000) + otros (28&nbsp;000) = 31&nbsp;000', ''), ('5 % de 31&nbsp;000', 1550), ('Gasto por cobranza dudosa del año', 6550, 'tot')]) +
           '<p>El 5 % <b>no</b> se aplica a Camión City (ya tiene el 100 %), ni a las facturas cobradas o castigadas (ya no están).</p>' +
           paso(5, 'Comprobar los saldos finales') +
           calc([('Cuentas por cobrar: 44&nbsp;000 − 6&nbsp;000 − 2&nbsp;000', 36000), ('Estimación: 8&nbsp;000 − 6&nbsp;000 − 2&nbsp;000 + 5&nbsp;000 + 1&nbsp;550', 6550, 'tot')]) +
           paso(6, 'Los asientos') + a)
    return art('aj5', '5', 'Cobranza dudosa: recupero, castigo y estimación', 3, PD6_ENUN + '<p>5a. Se tiene el siguiente detalle de las cuentas por cobrar y su estimación para cobranza dudosa por cada cliente:</p>' + det +
               '<p>Considere las siguientes situaciones para realizar los asientos de ajuste que correspondan: i. Se cobra la factura N.º 13245 (provisionada el año pasado) por S/&nbsp;6&nbsp;000, pendiente de cobro. ii. Se castiga la factura N.º 10234 por S/&nbsp;2&nbsp;000 por bancarrota del cliente sin posibilidad de cobranza. iii. Se estima que el cliente Camión City S.A.C. no podrá cancelar su factura, por lo que se decide reconocer la estimación para cobranza dudosa del 100 %. iv. Por las demás facturas, el contador recibió la estimación del departamento de cobranzas sobre un pronóstico de no cobro del 5 %.</p>',
               sol, 'Ingreso por recupero 6&nbsp;000; castigo 2&nbsp;000; gasto por cobranza dudosa 5&nbsp;000 + 1&nbsp;550 = S/&nbsp;6&nbsp;550. La estimación termina en 6&nbsp;550.',
               chip='bad', teo='t-aj-cd', goto='ex-aj5-1',
               err='en el asiento del castigo (factura 10234), «Cuentas por cobrar comerciales» aparece como «Act-»: es <b>Act</b>. Y en la estimación del 100 % (Camión City), «Estimación para cuentas de cobranza dudosa» aparece como «Act»: es <b>Act-</b> (así la etiqueta el mismo solucionario en los demás asientos).')


def ej_aj6():
    a = asiento([
        ('16', [('Terrenos', 'Act', 14500, 0), ('Efectivo', 'Act', 0, 14500)], 'Por la compra al contado de terrenos no registrada (01.01.2023).'),
        ('17', [('Depreciación acumulada de terrenos', 'Act-', 1450, 0), ('Resultados acumulados', 'Pn', 0, 1450)], 'Por la reversión de la depreciación de terrenos registrada por error en 2023.')])
    sol = (paso(1, 'Leer el enunciado') + lect('La empresa adquirió unos ' + L('az', 'terrenos al contado') + ' el 01.01.2023 por S/14,500. El contador ' + L('az', 'no registró la compra') + ', pero sí registró la ' + L('mo', 'depreciación de los terrenos por 2023') + ' (10 %).') +
           paso(2, 'La compra que falta') + '<p>Se registra como si se hiciera bien: entra el terreno y sale el efectivo. Esta es una de las pocas veces en que un ajuste toca Efectivo, porque se está registrando una operación olvidada.</p>' +
           paso(3, 'La depreciación que sobra') + '<p>Los terrenos <b>no se deprecian</b>. Los 1&nbsp;450 (10 % de 14&nbsp;500) se registraron como gasto de 2023, y ese gasto ya está dentro de resultados acumulados. Para anularlo, se elimina la depreciación acumulada y se le devuelven 1&nbsp;450 a resultados acumulados.</p>' +
           paso(4, 'Los asientos') + a)
    return art('aj6', '6', 'Terreno no registrado y depreciado por error', 2, PD6_ENUN + '<p>6a. La empresa adquirió unos terrenos al contado el 01.01.2023 valorizados en S/&nbsp;14&nbsp;500. Se sabe que el contador no registró la compra de los terrenos, pero sí registró la depreciación de los terrenos por el periodo 2023; la tasa anual aplicada a este activo fue del 10 %.</p>',
               sol, 'Terrenos / Efectivo 14&nbsp;500; Depreciación acumulada de terrenos / Resultados acumulados 1&nbsp;450.', chip='ok', teo='t-aj-err t-aj-dep', goto='ex-aj6-1')


# =====================================================================================  EJEMPLOS
def ex_teo():
    o = group('grp-ajustes-teo', 'Ejemplos de la teoría', 'Los de las diapositivas 7 y 7.1 del curso (2025-2), con el elemento de cada cuenta.')
    # T1 qué es / varios rápidos  (Pres 7.1: cierre al 31.10.24)
    o += art('ex-t-aj-que', 'T1', '¿Qué ajuste corresponde? Ocho casos al 31 de octubre', 2,
             '<p>Ejemplos de la presentación 7.1. Haga los ajustes que considere pertinentes al 31/10/24 (cierre a octubre: el año va de enero a octubre).</p><ol>'
             '<li>15 trabajadores con sueldo de S/&nbsp;1&nbsp;000 mensuales, que se pagan el último día útil del mes. Falta regularizar octubre.</li>'
             '<li>Deuda de S/&nbsp;10&nbsp;000 desde el 01/01/24 con intereses de 1 % mensual, que se pagan con la deuda.</li>'
             '<li>Facturas de agua, luz y teléfono de octubre por S/&nbsp;3&nbsp;000, que se pagarán el primer día útil de noviembre.</li></ol>',
             paso(1, 'Sueldos de octubre') + '<p>15 × 1&nbsp;000 = 15&nbsp;000. Se pagan el último día útil de octubre, así que se registra el gasto y la salida de efectivo (si no se pagaran, iría a Sueldos por pagar).</p>' +
             asiento([('1', [('Gasto por sueldos', 'Gas', 15000, 0), ('Efectivo', 'Act', 0, 15000)], 'Por los sueldos de octubre pagados el último día útil.')]) +
             paso(2, 'Intereses devengados') + '<p>1 % × 10&nbsp;000 = 100 por mes; de enero a octubre son 10 meses: 1&nbsp;000. Se pagan con la deuda (al final), así que quedan por pagar.</p>' +
             asiento([('2', [('Gasto por intereses', 'Gas', 1000, 0), ('Intereses por pagar', 'Pas', 0, 1000)], 'Por los intereses de enero a octubre.')]) +
             paso(3, 'Servicios de octubre') + asiento([('3', [('Gasto por luz, agua y teléfono', 'Gas', 3000, 0), ('Otras cuentas por pagar', 'Pas', 0, 3000)], 'Por los servicios de octubre, que se pagan en noviembre.')]),
             'Sueldos 15&nbsp;000 (pagados); intereses por pagar 1&nbsp;000; servicios por pagar 3&nbsp;000.', kind='ex-teo', teo='t-aj-que t-aj-acum', goto='t-aj-que')
    # T2 costo de ventas
    o += art('ex-t-aj-cv', 'T2', 'Costo de ventas de la diapositiva 7', 1,
             '<p>Inventario inicial de mercadería S/&nbsp;37&nbsp;500; compras S/&nbsp;150&nbsp;000; fletes sobre compras S/&nbsp;7&nbsp;500; devoluciones y rebajas sobre compras S/&nbsp;15&nbsp;000; inventario final de mercadería S/&nbsp;31&nbsp;333. Registre el costo de ventas.</p>',
             paso(1, 'Fórmula') + calc([('Inventario inicial', 37500), ('+ Compras', 150000), ('+ Fletes sobre compras', 7500), ('− Devoluciones y rebajas s/compras', -15000), ('− Inventario final', -31333), ('Costo de ventas', 148667, 'tot')]) +
             paso(2, 'Mercadería') + '<p>Baja de 37&nbsp;500 a 31&nbsp;333: 6&nbsp;167 al haber.</p>' +
             asiento([('1', [('Costo de ventas', 'Gas', 148667, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 15000, 0), ('Fletes sobre compras', 'CCV', 0, 7500), ('Mercadería', 'Act', 0, 6167), ('Compras', 'CCV', 0, 150000)], 'Por el costo de ventas del período.')]),
             'Costo de ventas S/&nbsp;148&nbsp;667.', kind='ex-teo', teo='t-aj-cv', goto='t-aj-cv')
    o += art('ex-t-aj-cv-2', 'T3', 'Costo de ventas de la diapositiva 7.1', 1,
             '<p>Compras S/&nbsp;2&nbsp;000; fletes y seguros sobre compras S/&nbsp;1&nbsp;000; devoluciones y rebajas sobre compras S/&nbsp;300; inventario inicial S/&nbsp;3&nbsp;000; inventario final S/&nbsp;2&nbsp;500.</p>',
             calc([('II + Compras + Fletes − Devoluciones − IF', ''), ('3&nbsp;000 + 2&nbsp;000 + 1&nbsp;000 − 300 − 2&nbsp;500', 3200, 'tot')]) +
             asiento([('1', [('Costo de ventas', 'Gas', 3200, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 300, 0), ('Compras', 'CCV', 0, 2000), ('Fletes y seguros sobre compras', 'CCV', 0, 1000), ('Mercadería', 'Act', 0, 500)], 'Por el costo de ventas (Mercadería baja de 3&nbsp;000 a 2&nbsp;500).')]),
             'Costo de ventas S/&nbsp;3&nbsp;200.', kind='ex-teo', teo='t-aj-cv', goto='t-aj-cv')
    # acumulados
    o += art('ex-t-aj-acum', 'T4', 'Sueldo no pagado e intereses ganados', 1,
             '<p>Diapositiva 7: el sueldo de la secretaria de diciembre (S/&nbsp;1&nbsp;000) no se pagó. Además, hay ingresos por intereses de depósitos bancarios por S/&nbsp;2&nbsp;000 que no se registraron.</p>',
             paso(1, 'Gasto acumulado') + asiento([('1', [('Gasto por sueldos', 'Gas', 1000, 0), ('Sueldos por pagar', 'Pas', 0, 1000)], 'Por el sueldo de diciembre no pagado.')]) +
             paso(2, 'Ingreso acumulado') + '<p>El banco ya «debe» esos intereses: son un activo (por cobrar) y un ingreso del año.</p>' +
             asiento([('2', [('Intereses por cobrar', 'Act', 2000, 0), ('Ingreso por intereses', 'Ing', 0, 2000)], 'Por los intereses ganados y no cobrados.')]),
             'Sueldos por pagar 1&nbsp;000; intereses por cobrar 2&nbsp;000.', kind='ex-teo', teo='t-aj-acum', goto='t-aj-acum')
    # diferidos
    o += art('ex-t-aj-dif', 'T5', 'Seguro de 3 años y alquiler cobrado por 3 años', 1,
             '<p>Diapositiva 7. (a) El 1 de enero se adquiere un seguro por 3 años a S/&nbsp;54&nbsp;000. (b) El 1 de enero se alquila a un tercero un local de la empresa por 3 años a S/&nbsp;30&nbsp;000, cobrados por adelantado. Ajustes al 31 de diciembre.</p>',
             paso(1, 'Al pagar y al cobrar (1 de enero)') + asiento([
                 ('1', [('Seguro pagado por adelantado', 'Act', 54000, 0), ('Efectivo', 'Act', 0, 54000)], 'Por el pago del seguro de 3 años.'),
                 ('2', [('Efectivo', 'Act', 30000, 0), ('Alquiler cobrado por adelantado', 'Pas', 0, 30000)], 'Por el cobro adelantado del alquiler de 3 años.')]) +
             paso(2, 'Ajustes al 31 de diciembre: 1 de 3 años') + '<p>Seguro: 54&nbsp;000 ÷ 3 = 18&nbsp;000 por año. Alquiler: 30&nbsp;000 ÷ 3 = 10&nbsp;000 por año.</p>' + asiento([
                 ('3', [('Gasto por seguros', 'Gas', 18000, 0), ('Seguro pagado por adelantado', 'Act', 0, 18000)], 'Por el seguro devengado del año.'),
                 ('4', [('Alquiler cobrado por adelantado', 'Pas', 10000, 0), ('Ingreso por alquileres', 'Ing', 0, 10000)], 'Por el alquiler devengado del año.')]) +
             nota('En la diapositiva, «Alquiler cobrado por adelantado» lleva «(Act)». Es un pasivo: la empresa le debe 3 años de local al inquilino.'),
             'Gasto por seguros 18&nbsp;000 (quedan 36&nbsp;000 de activo); ingreso por alquileres 10&nbsp;000 (quedan 20&nbsp;000 de pasivo).', kind='ex-teo', teo='t-aj-dif', goto='t-aj-dif')
    o += art('ex-t-aj-dif-2', 'T6', 'Seguro de 2 años ya ajustado el año anterior', 2,
             '<p>Diapositiva 7.1. Se adquirió una póliza de seguro antirrobo por 2 años el 01/01/23 y se pagó una prima de S/&nbsp;24&nbsp;000. La cuenta solo se había ajustado al 31/12/23. Haga el ajuste al 31/10/24.</p>',
             calc([('Gasto mensual: 24&nbsp;000 ÷ 24 meses', 1000), ('Ya ajustado: 2023 (12 meses)', 12000), ('Falta: enero a octubre de 2024 (10 meses)', 10000, 'tot')]) +
             asiento([('1', [('Gasto por seguros', 'Gas', 10000, 0), ('Seguro pagado por adelantado', 'Act', 0, 10000)], 'Por el seguro de enero a octubre de 2024.')]),
             'Gasto por seguros S/&nbsp;10&nbsp;000 (quedan S/&nbsp;2&nbsp;000 para noviembre y diciembre).', kind='ex-teo', teo='t-aj-dif', goto='t-aj-dif')
    # depreciación
    o += art('ex-t-aj-dep', 'T7', 'Depreciación con valor de rescate', 1,
             '<p>Diapositiva 7. Costo del activo S/&nbsp;5&nbsp;000; vida útil 5 años; valor de rescate 10 % del costo. Al cabo de un año se registra la depreciación del período.</p>',
             '<div class="math">\\[\\frac{5\\,000-500}{5}=900\\]</div>' + asiento([('1', [('Gasto por depreciación', 'Gas', 900, 0), ('Depreciación acumulada', 'Act-', 0, 900)], 'Por la depreciación del año.')]),
             'Depreciación anual S/&nbsp;900.', kind='ex-teo', teo='t-aj-dep', goto='t-aj-dep')
    o += art('ex-t-aj-dep-2', 'T8', 'Vehículos y una patente con fracción de año', 2,
             '<p>Diapositiva 7.1, ajustes al 31/10/24. (a) Dos vehículos de S/&nbsp;20&nbsp;000 cada uno, adquiridos el 01/03/24, con vida útil de 10 años. (b) Una patente de S/&nbsp;6&nbsp;000 adquirida el 30/04/24, con vigencia de 2 años.</p>',
             paso(1, 'Vehículos') + '<p>40&nbsp;000 ÷ 10 = 4&nbsp;000 por año. De marzo a octubre son 8 meses.</p><div class="math">\\[4\\,000\\times\\frac{8}{12}=2\\,666.67\\]</div>' +
             paso(2, 'Patente') + '<p>6&nbsp;000 ÷ 24 = 250 por mes. Comprada el 30 de abril: se cuenta desde mayo; mayo a octubre son 6 meses: 1&nbsp;500.</p>' +
             asiento([('1', [('Gasto por depreciación de vehículos', 'Gas', 2666.67, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, 2666.67)], 'Por la depreciación de marzo a octubre.'),
                      ('2', [('Gasto por amortización', 'Gas', 1500, 0), ('Amortización acumulada de intangibles', 'Act-', 0, 1500)], 'Por la amortización de la patente de mayo a octubre.')]),
             'Depreciación S/&nbsp;2&nbsp;666.67; amortización S/&nbsp;1&nbsp;500.', kind='ex-teo', teo='t-aj-dep', goto='t-aj-dep')
    # cobranza dudosa
    o += art('ex-t-aj-cd', 'T9', 'Los cinco asientos de cobranza dudosa', 2,
             '<p>Diapositivas 7 y 7.1. (a) De cuentas por cobrar de S/&nbsp;25&nbsp;000 se provisiona el 10 %. (b) Ese cliente paga en el mismo período. (c) Un cliente paga S/&nbsp;4&nbsp;000 de una deuda provisionada el año pasado. (d) Se castiga una cuenta de S/&nbsp;7&nbsp;500 ya provisionada. (e) Se cobra S/&nbsp;1&nbsp;000 de una cuenta castigada hace tiempo.</p>',
             asiento([
                 ('1', [('Gasto por cobranza dudosa', 'Gas', 2500, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 2500)], '(a) Por la estimación del 10 % de 25&nbsp;000.'),
                 ('2a', [('Efectivo', 'Act', 2500, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 2500)], '(b) Por el cobro.'),
                 ('2b', [('Estimación de cuentas de cobranza dudosa', 'Act-', 2500, 0), ('Gasto por cobranza dudosa', 'Gas', 0, 2500)], '(b) Mismo período: se revierte el gasto.'),
                 ('3a', [('Efectivo', 'Act', 4000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 4000)], '(c) Por el cobro.'),
                 ('3b', [('Estimación de cuentas de cobranza dudosa', 'Act-', 4000, 0), ('Ingreso por recupero de cuentas incobrables', 'Ing', 0, 4000)], '(c) Otro período: ingreso por recupero.'),
                 ('4', [('Estimación de cuentas de cobranza dudosa', 'Act-', 7500, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 7500)], '(d) Por el castigo.'),
                 ('5', [('Efectivo', 'Act', 1000, 0), ('Ingreso por recupero de cuentas incobrables', 'Ing', 0, 1000)], '(e) Cobro de una cuenta ya castigada (ya no está en cuentas por cobrar).')]),
             'Ver los asientos: cambia la cuenta de la reversión según el período.', kind='ex-teo', teo='t-aj-cd', goto='t-aj-cd')
    # rendición
    o += art('ex-t-aj-rend', 'T10', 'Rendición con sobrante y gasto personal', 1,
             '<p>Se entregaron S/&nbsp;3&nbsp;000 a un vendedor para un viaje (registrado en Entregas a rendir cuenta). A su regreso rinde: pasajes S/&nbsp;1&nbsp;200, hospedaje S/&nbsp;900 y un regalo personal S/&nbsp;300 (rechazado). Devuelve el resto en efectivo.</p>',
             calc([('Entregado', 3000), ('Aceptado: 1&nbsp;200 + 900', -2100), ('Rechazado (personal)', -300), ('Devuelto en efectivo', 600, 'tot')]) +
             asiento([('1', [('Gasto por viáticos', 'Gas', 2100, 0), ('Cuentas por cobrar al personal', 'Act', 300, 0), ('Efectivo', 'Act', 600, 0), ('Entregas a rendir cuenta', 'Act', 0, 3000)], 'Por la rendición del viaje.')]),
             'Viáticos 2&nbsp;100; por cobrar al personal 300; efectivo 600.', kind='ex-teo', teo='t-aj-rend', goto='t-aj-rend')
    # errores
    o += art('ex-t-aj-err', 'T11', 'Venta registrada como al contado y depreciación de años anteriores', 2,
             '<p>(a) Una venta al crédito por S/&nbsp;9&nbsp;000 se registró debitando Efectivo. (b) Una máquina de S/&nbsp;24&nbsp;000 (vida 4 años, sin valor residual) se compró el 1 de enero del año pasado y nunca se depreció. Ajustes al 31 de diciembre de este año.</p>',
             paso(1, 'Registro equivocado') + '<p>Se hizo Efectivo / Ventas y debió ser Cuentas por cobrar / Ventas. Las ventas están bien; solo hay que pasar el monto de Efectivo a Cuentas por cobrar.</p>' +
             asiento([('1', [('Cuentas por cobrar comerciales', 'Act', 9000, 0), ('Efectivo', 'Act', 0, 9000)], 'Por la corrección de la venta al crédito registrada como al contado.')]) +
             paso(2, 'Depreciación atrasada') + '<p>24&nbsp;000 ÷ 4 = 6&nbsp;000 por año. Este año: 6&nbsp;000 al gasto. Año pasado: 6&nbsp;000 a resultados acumulados.</p>' +
             asiento([('2', [('Gasto por depreciación', 'Gas', 6000, 0), ('Resultados acumulados', 'Pn', 6000, 0), ('Depreciación acumulada', 'Act-', 0, 12000)], 'Por la depreciación de este año y la del año anterior no registrada.')]),
             'Cuentas por cobrar / Efectivo 9&nbsp;000; depreciación 6&nbsp;000 al gasto y 6&nbsp;000 a resultados acumulados.', kind='ex-teo', teo='t-aj-err', goto='t-aj-err')
    o += art('ex-t-aj-no', 'T12', '¿Ajuste o no?', 1,
             '<p>Al 31 de diciembre: (a) los clientes pagaron en diciembre S/&nbsp;8&nbsp;000 por mercadería que recibirán en enero (registrado en Anticipos de clientes); (b) los sueldos de diciembre se pagaron y registraron el 31 de diciembre; (c) el terreno de la empresa costó S/&nbsp;200&nbsp;000.</p>',
             '<ul><li>(a) <b>No corresponde ajuste.</b> La mercadería no se entregó: la empresa sigue debiéndola. Sigue siendo pasivo (anticipos de clientes).</li><li>(b) <b>No corresponde ajuste.</b> El gasto de diciembre ya está registrado.</li><li>(c) <b>No corresponde ajuste.</b> Los terrenos no se deprecian.</li></ul>',
             'Ninguno de los tres requiere ajuste (y hay que decirlo con su porqué).', kind='ex-teo', teo='t-aj-no', goto='t-aj-no')
    return o


def ex_sim():
    o = group('grp-ajustes-sim', 'Ejemplos parecidos a los ejercicios', 'Con cifras nuevas. Intenta hacerlos antes de mirar la solución.')
    # aj1
    o += art('ex-aj1-1', '1.1', 'Costo de ventas con faltante', 2,
             '<p>Saldos al 31 de diciembre: Mercadería S/&nbsp;40&nbsp;000; Compras S/&nbsp;120&nbsp;000; Fletes sobre compras S/&nbsp;6&nbsp;000; Devoluciones sobre compras S/&nbsp;4&nbsp;000. El kárdex muestra S/&nbsp;22&nbsp;000 pero el conteo físico da S/&nbsp;21&nbsp;500. Registre los ajustes.</p>',
             paso(1, 'Faltante') + '<p>22&nbsp;000 − 21&nbsp;500 = 500 de pérdida.</p>' +
             paso(2, 'Costo de ventas') + calc([('Inventario inicial corregido: 40&nbsp;000 − 500', 39500), ('+ Compras + Fletes − Devoluciones', 122000), ('− Inventario final físico', -21500), ('Costo de ventas', 140000, 'tot')]) +
             asiento([('1', [('Pérdida de mercadería', 'Gas', 500, 0), ('Mercadería', 'Act', 0, 500)], 'Por el faltante.'),
                      ('2', [('Costo de ventas', 'Gas', 140000, 0), ('Devoluciones sobre compras', 'CCV', 4000, 0), ('Compras', 'CCV', 0, 120000), ('Fletes sobre compras', 'CCV', 0, 6000), ('Mercadería', 'Act', 0, 18000)], 'Por el costo de ventas (Mercadería de 39&nbsp;500 a 21&nbsp;500).')]),
             'Pérdida 500; costo de ventas S/&nbsp;140&nbsp;000.', kind='ex', teo='t-aj-cv')
    o += art('ex-aj1-2', '1.2', 'Inventario que sube, donación y descuento obtenido', 3,
             '<p>Mercadería S/&nbsp;18&nbsp;000; Compras S/&nbsp;90&nbsp;000; Fletes S/&nbsp;2&nbsp;500; Devoluciones sobre compras S/&nbsp;3&nbsp;000; Descuentos por pronto pago obtenidos S/&nbsp;1&nbsp;200. Se recibió en donación mercadería por S/&nbsp;1&nbsp;000 que no se registró. Inventario físico: S/&nbsp;25&nbsp;000.</p>',
             paso(1, 'Donación') + asiento([('1', [('Mercadería', 'Act', 1000, 0), ('Ingreso por donaciones', 'Ing', 0, 1000)], 'Por la mercadería recibida en donación.')]) +
             paso(2, 'Costo de ventas') + calc([('Inventario inicial corregido', 19000), ('+ Compras', 90000), ('+ Fletes', 2500), ('− Devoluciones', -3000), ('− Descuentos obtenidos', -1200), ('− Inventario final', -25000), ('Costo de ventas', 82300, 'tot')]) +
             '<p>Esta vez el inventario <b>sube</b> (de 19&nbsp;000 a 25&nbsp;000): Mercadería va al <b>debe</b> por 6&nbsp;000.</p>' +
             asiento([('2', [('Costo de ventas', 'Gas', 82300, 0), ('Devoluciones sobre compras', 'CCV', 3000, 0), ('Descuentos por pronto pago obtenidos', 'CCV', 1200, 0), ('Mercadería', 'Act', 6000, 0), ('Compras', 'CCV', 0, 90000), ('Fletes sobre compras', 'CCV', 0, 2500)], 'Por el costo de ventas.')]),
             'Costo de ventas S/&nbsp;82&nbsp;300; Mercadería +6&nbsp;000 (debe).', kind='ex', teo='t-aj-cv')
    # aj2
    o += art('ex-aj2-1', '2.1', 'Sueldos e intereses que faltan', 1,
             '<p>El sueldo mensual es S/&nbsp;2&nbsp;400 y el balance trae Sueldos por S/&nbsp;26&nbsp;400. El 1 de setiembre se recibió un préstamo de S/&nbsp;50&nbsp;000 al 1.5 % mensual, que se paga (capital e intereses) al vencimiento. Ajustes al 31 de diciembre.</p>',
             calc([('Sueldos del año: 12 × 2&nbsp;400', 28800), ('Registrado', -26400), ('Falta (diciembre)', 2400, 'tot'), ('Interés mensual: 1.5 % × 50&nbsp;000', 750), ('Setiembre a diciembre: 4 meses', 3000, 'tot')]) +
             asiento([('1', [('Gasto por sueldos', 'Gas', 2400, 0), ('Sueldos por pagar', 'Pas', 0, 2400)], 'Por el sueldo de diciembre.'),
                      ('2', [('Gasto por intereses', 'Gas', 3000, 0), ('Intereses por pagar', 'Pas', 0, 3000)], 'Por los intereses de setiembre a diciembre.')]),
             'Sueldos por pagar 2&nbsp;400; intereses por pagar 3&nbsp;000.', kind='ex', teo='t-aj-acum')
    o += art('ex-aj2-2', '2.2', 'Intereses por cobrar y servicios por pagar', 1,
             '<p>El 1 de noviembre la empresa hizo un depósito a plazo de S/&nbsp;80&nbsp;000 que paga 0.5 % mensual al vencimiento (marzo). La factura de luz, agua y teléfono de diciembre, S/&nbsp;1&nbsp;200, llegó el 3 de enero.</p>',
             calc([('Interés: 0.5 % × 80&nbsp;000 × 2 meses (nov y dic)', 800, 'tot')]) +
             asiento([('1', [('Intereses por cobrar', 'Act', 800, 0), ('Ingreso por intereses', 'Ing', 0, 800)], 'Por los intereses ganados de noviembre y diciembre.'),
                      ('2', [('Gasto por luz, agua y teléfono', 'Gas', 1200, 0), ('Otras cuentas por pagar', 'Pas', 0, 1200)], 'Por los servicios de diciembre (el consumo es de diciembre aunque la factura llegue en enero).')]),
             'Intereses por cobrar 800; servicios por pagar 1&nbsp;200.', kind='ex', teo='t-aj-acum')
    # aj3
    o += art('ex-aj3-1', '3.1', 'Seguro pagado antes de su vigencia', 2,
             '<p>El 1 de marzo se pagó S/&nbsp;24&nbsp;000 por un seguro de 24 meses que entra en vigencia el 1 de mayo. Ajuste al 31 de diciembre.</p>',
             calc([('Mensual: 24&nbsp;000 ÷ 24', 1000), ('Mayo a diciembre: 8 meses', 8000, 'tot'), ('Queda como activo', 16000)]) +
             asiento([('1', [('Gasto por seguros', 'Gas', 8000, 0), ('Seguros pagados por adelantado', 'Act', 0, 8000)], 'Por el seguro de mayo a diciembre.')]),
             'Gasto por seguros S/&nbsp;8&nbsp;000 (no 10&nbsp;000: marzo y abril no tuvieron cobertura).', kind='ex', teo='t-aj-dif')
    o += art('ex-aj3-2', '3.2', 'Alquiler cobrado y publicidad pagada', 1,
             '<p>(a) El 1 de setiembre se cobraron S/&nbsp;6&nbsp;000 por 12 meses de alquiler de un depósito (Alquileres cobrados por adelantado). (b) El 1 de noviembre se pagaron S/&nbsp;4&nbsp;800 por 6 meses de publicidad (Publicidad pagada por adelantado).</p>',
             calc([('Alquiler: 500 × 4 meses (set–dic)', 2000), ('Publicidad: 800 × 2 meses (nov–dic)', 1600)]) +
             asiento([('1', [('Alquileres cobrados por adelantado', 'Pas', 2000, 0), ('Ingreso por alquileres', 'Ing', 0, 2000)], 'Por el alquiler devengado.'),
                      ('2', [('Gasto por publicidad', 'Gas', 1600, 0), ('Publicidad pagada por adelantado', 'Act', 0, 1600)], 'Por la publicidad devengada.')]),
             'Ingreso por alquileres 2&nbsp;000; gasto por publicidad 1&nbsp;600.', kind='ex', teo='t-aj-dif')
    # aj4
    o += art('ex-aj4-1', '4.1', 'Equipo con valor residual comprado en abril', 1,
             '<p>El 1 de abril se compró un equipo por S/&nbsp;60&nbsp;000, con vida útil de 5 años y valor residual de S/&nbsp;6&nbsp;000. Depreciación al 31 de diciembre.</p>',
             '<div class="math">\\[\\frac{60\\,000-6\\,000}{5}\\times\\frac{9}{12}=10\\,800\\times\\frac{9}{12}=8\\,100\\]</div>' +
             asiento([('1', [('Gasto por depreciación', 'Gas', 8100, 0), ('Depreciación acumulada', 'Act-', 0, 8100)], 'Por la depreciación de abril a diciembre.')]),
             'Depreciación S/&nbsp;8&nbsp;100.', kind='ex', teo='t-aj-dep')
    o += art('ex-aj4-2', '4.2', 'Licencia nunca amortizada', 2,
             '<p>El 1 de julio del año pasado se compró una licencia de software de 3 años por S/&nbsp;7&nbsp;200. Nunca se registró su amortización. Ajuste al 31 de diciembre de este año.</p>',
             calc([('Mensual: 7&nbsp;200 ÷ 36', 200), ('Año pasado: 6 meses → resultados acumulados', 1200), ('Este año: 12 meses → gasto', 2400), ('Amortización acumulada', 3600, 'tot')]) +
             asiento([('1', [('Gasto por amortización', 'Gas', 2400, 0), ('Resultados acumulados', 'Pn', 1200, 0), ('Amortización acumulada de intangibles', 'Act-', 0, 3600)], 'Por la amortización de este año y la del año pasado no registrada.')]),
             'Gasto 2&nbsp;400; resultados acumulados 1&nbsp;200; amortización acumulada 3&nbsp;600.', kind='ex', teo='t-aj-dep t-aj-err')
    # aj5
    o += art('ex-aj5-1', '5.1', 'Recupero, castigo y nueva estimación', 3,
             '<p>Cuentas por cobrar S/&nbsp;60&nbsp;000; estimación de cobranza dudosa S/&nbsp;1&nbsp;800 (del año pasado). (i) Se cobran S/&nbsp;1&nbsp;000 de una factura provisionada el año pasado. (ii) Se castiga una factura de S/&nbsp;800 provisionada. (iii) Se estima 4 % del saldo final de cuentas por cobrar.</p>',
             asiento([('1a', [('Efectivo', 'Act', 1000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 1000)], '(i) Por el cobro.'),
                      ('1b', [('Estimación de cuentas de cobranza dudosa', 'Act-', 1000, 0), ('Ingreso por recupero de cuentas incobrables', 'Ing', 0, 1000)], '(i) Provisionada en otro período.'),
                      ('2', [('Estimación de cuentas de cobranza dudosa', 'Act-', 800, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 800)], '(ii) Por el castigo.')]) +
             calc([('Cuentas por cobrar: 60&nbsp;000 − 1&nbsp;000 − 800', 58200), ('Estimación requerida: 4 % × 58&nbsp;200', 2328), ('Estimación actual: 1&nbsp;800 − 1&nbsp;000 − 800', 0), ('Ajuste', 2328, 'tot')]) +
             asiento([('3', [('Gasto por cobranza dudosa', 'Gas', 2328, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 2328)], '(iii) Por la estimación del 4 %.')]),
             'Recupero 1&nbsp;000; castigo 800; gasto por cobranza dudosa S/&nbsp;2&nbsp;328.', kind='ex', teo='t-aj-cd')
    o += art('ex-aj5-2', '5.2', 'Sobra estimación', 2,
             '<p>Cuentas por cobrar S/&nbsp;40&nbsp;000; estimación de cobranza dudosa S/&nbsp;3&nbsp;000. La política es estimar el 5 % del saldo.</p>',
             calc([('Requerida: 5 % × 40&nbsp;000', 2000), ('Actual', 3000), ('Sobra (se revierte)', 1000, 'tot')]) +
             asiento([('1', [('Estimación de cuentas de cobranza dudosa', 'Act-', 1000, 0), ('Ingreso por recupero de cuentas incobrables', 'Ing', 0, 1000)], 'Por el exceso de estimación.')]),
             'Se reduce la estimación en S/&nbsp;1&nbsp;000 (queda 2&nbsp;000).', kind='ex', teo='t-aj-cd')
    # aj6
    o += art('ex-aj6-1', '6.1', 'Mueble no registrado y terreno depreciado', 2,
             '<p>(a) El 1 de diciembre se compró al crédito un mueble de S/&nbsp;3&nbsp;000 (10 % anual) y no se registró. (b) El año pasado se registró por error una depreciación del 5 % sobre un terreno de S/&nbsp;20&nbsp;000.</p>',
             asiento([('1', [('Muebles y enseres', 'Act', 3000, 0), ('Cuentas por pagar', 'Pas', 0, 3000)], '(a) Por la compra no registrada.'),
                      ('2', [('Gasto por depreciación', 'Gas', 25, 0), ('Depreciación acumulada', 'Act-', 0, 25)], '(a) 3&nbsp;000 × 10 % × 1/12 (diciembre).'),
                      ('3', [('Depreciación acumulada de terrenos', 'Act-', 1000, 0), ('Resultados acumulados', 'Pn', 0, 1000)], '(b) Por la reversión de la depreciación de un terreno (5 % × 20&nbsp;000).')]),
             'Mueble 3&nbsp;000 con depreciación de 25; se devuelven 1&nbsp;000 a resultados acumulados.', kind='ex', teo='t-aj-err t-aj-dep')
    return o


# =====================================================================================  SOLUCIONARIOS 2026-1 y 2026-0
def sl_261():
    o = group('grp-ajustes-c261', 'Ciclo 2026-1', 'PC4 2026-1: pregunta 1 (7.5 puntos, cinco casos de 1.5) y pregunta 2 (5 puntos). Venía con solucionario.')
    o += art('sl-aj-1', '1', 'Estimación con saldo deudor', 2, '<p>La cuenta Estimación para cuentas incobrables tiene un saldo deudor (inusual) de S/&nbsp;400 antes de ajustes. Al cierre del ejercicio, la empresa estima que el 3 % de sus cuentas por cobrar (que suman S/&nbsp;50&nbsp;000) serán incobrables. ¿Cuál es el asiento de ajuste? (1.5 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect('La ' + L('az', 'estimación') + ' tiene un ' + L('ma', 'saldo deudor de S/ 400') + '. Se estima el ' + L('ma', '3 % de S/ 50,000') + '.') +
             paso(2, 'Saldo que debe quedar') + '<p>3 % × 50&nbsp;000 = 1&nbsp;500, con saldo <b>acreedor</b> (la estimación resta al activo).</p>' +
             paso(3, 'Cuánto hay que mover') + '<p>Para ir de 400 deudor a 1&nbsp;500 acreedor: primero 400 para llegar a cero y luego 1&nbsp;500 más.</p><div class="math">\\[400+1\\,500=1\\,900\\]</div>' +
             asiento([('1', [('Gasto por cobranza dudosa', 'Gas', 1900, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 1900)], 'Por la estimación del 3 % considerando el saldo deudor previo.')]),
             'Gasto por cobranza dudosa / Estimación S/&nbsp;1&nbsp;900.', kind='sl', chip='PC4 2026-1 · Preg. 1a', teo='t-aj-cd')
    o += art('sl-aj-2', '2', 'Alquiler con un año de gracia', 2, '<p>Una empresa firma un contrato de alquiler por 5 años para una bodega. Año 1: gratis (periodo de gracia). Años 2 al 5: S/&nbsp;12&nbsp;000 anuales. Al 31 de diciembre del año 1, la empresa no ha efectuado pago alguno. ¿Cuál es el ajuste por gasto devengado? (1.5 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect('Contrato de ' + L('ma', 'alquiler por 5 años') + ': año 1 gratis; años 2 a 5, S/ 12,000 anuales. No se ha pagado nada.') +
             paso(2, 'El gasto se reparte en todo el contrato') + '<p>La bodega se usa los 5 años, también el año gratis. El costo total del contrato se reparte en línea recta:</p>' +
             calc([('Costo total: 0 + 4 × 12&nbsp;000', 48000), ('Gasto anual: 48&nbsp;000 ÷ 5', 9600, 'tot')]) +
             '<p>Como no se pagó nada, el gasto queda como pasivo (el uso del año 1 se «paga» en los años siguientes).</p>' +
             asiento([('1', [('Gasto por alquiler', 'Gas', 9600, 0), ('Alquileres por pagar', 'Pas', 0, 9600)], 'Por el alquiler devengado del año 1.')]),
             'Gasto por alquiler / Alquileres por pagar S/&nbsp;9&nbsp;600. Responder «no hay gasto porque es gratis» es la trampa.', kind='sl', chip='PC4 2026-1 · Preg. 1b', teo='t-aj-acum')
    o += art('sl-aj-3', '3', 'Amortización de software con valor residual', 2, '<p>Una empresa desarrolla un software y gasta S/&nbsp;100&nbsp;000 en la fase de desarrollo (donde ya se demostró viabilidad técnica). El software se lanza el 1 de septiembre. Se estima que será útil por 4 años, pero se espera que al final de esos 4 años se pueda vender el código base a un aliado por S/&nbsp;20&nbsp;000. ¿Cuál es el gasto de amortización al cierre del primer año? (1.5 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect(L('az', 'Software de S/ 100,000') + ', lanzado el ' + L('ma', '1 de septiembre') + ', útil 4 años, ' + L('az', 'valor residual S/ 20,000') + '.') +
             calc([('Base amortizable: 100&nbsp;000 − 20&nbsp;000', 80000), ('Anual: 80&nbsp;000 ÷ 4', 20000), ('Setiembre a diciembre: 20&nbsp;000 × 4/12', 6666.67, 'tot')]) +
             asiento([('1', [('Gasto por amortización de software', 'Gas', 6666.67, 0), ('Amortización acumulada de software', 'Act-', 0, 6666.67)], 'Por la amortización de setiembre a diciembre.')]),
             'S/&nbsp;6&nbsp;666.67.', kind='sl', chip='PC4 2026-1 · Preg. 1c', teo='t-aj-dep')
    o += art('sl-aj-4', '4', 'Campaña con 40 % en el primer mes', 3, '<p>Una agencia de marketing firma un contrato de S/&nbsp;60&nbsp;000 para una campaña que dura 6 meses e inicia el 1 de octubre. Sin embargo, el contrato estipula que el 40 % del esfuerzo se realiza en el primer mes (lanzamiento) y el resto de forma lineal. Se cobró el total el 1 de octubre y se registró como Ingresos no devengados. Realice el ajuste al 31 de diciembre. (1.5 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect('Se ' + L('na', 'cobró S/ 60,000 por adelantado') + ' (ingresos no devengados). Campaña de 6 meses desde el 1 de octubre: ' + L('ve', '40 % en octubre') + ' y el resto lineal.') +
             calc([('Octubre: 40 % × 60&nbsp;000', 24000), ('Resto: 36&nbsp;000 ÷ 5 meses (nov a mar)', 7200), ('Noviembre', 7200), ('Diciembre', 7200), ('Devengado al 31 de diciembre', 38400, 'tot')]) +
             asiento([('1', [('Ingresos no devengados', 'Pas', 38400, 0), ('Ingreso por servicios de publicidad', 'Ing', 0, 38400)], 'Por el servicio prestado de octubre a diciembre.')]),
             'Ingresos no devengados / Ingresos por servicios S/&nbsp;38&nbsp;400 (quedan 21&nbsp;600 de pasivo).', kind='sl', chip='PC4 2026-1 · Preg. 1d', teo='t-aj-dif')
    o += art('sl-aj-5', '5', 'Renta cobrada registrada como ingreso', 2, '<p>El 1 de noviembre una inmobiliaria cobra S/&nbsp;15&nbsp;000 correspondientes a 5 meses de renta por adelantado. Al recibir el dinero, se acreditó la cuenta Ingresos por alquiler (en lugar de la cuenta de pasivo). Realice los ajustes al 31 de diciembre. (1.5 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect(L('na', '5 meses de renta por adelantado') + ', S/ 15,000, ' + L('ve', 'registrados como ingreso') + '.') +
             paso(2, 'Lo que está registrado y lo que debería estar') + calc([('Registrado como ingreso', 15000), ('Ganado: nov y dic (2 × 3&nbsp;000)', 6000), ('No ganado todavía: 3 meses', 9000, 'tot')]) +
             '<p>Como todo está en ingresos, el ajuste va <b>al revés</b> de lo habitual: se saca de ingresos lo no ganado y se pasa al pasivo.</p>' +
             asiento([('1', [('Ingresos por alquiler', 'Ing', 9000, 0), ('Alquiler cobrado por adelantado', 'Pas', 0, 9000)], 'Por la renta de enero a marzo cobrada por adelantado.')]),
             'Ingresos por alquiler / Alquiler cobrado por adelantado S/&nbsp;9&nbsp;000.', kind='sl', chip='PC4 2026-1 · Preg. 1e', teo='t-aj-dif')
    # Pregunta 2
    bal = [['Efectivo', 558975, ''], ['Cuentas por cobrar comerciales', 1582875, ''], ['Provisión para cuentas de cobranza dudosa', '', 222390], ['Entregas a rendir cuenta', 18900, ''],
           ['Mercadería', 1542051, ''], ['Mercadería en tránsito', 459000, ''], ['Alquileres pagados por adelantado', 810000, ''], ['Seguros pagados por adelantado', 25290, ''],
           ['Terrenos', 4050000, ''], ['Equipos de cómputo', 566250, ''], ['Depreciación acumulada', '', 303750], ['Sueldos por pagar', '', 67500], ['Cuentas por pagar comerciales', '', 506250],
           ['Ingresos cobrados por adelantado', '', 573750], ['Capital social', '', 2700000], ['Reserva legal', '', 90000], ['Resultados acumulados', '', 129375], ['Compras', 7931250, ''],
           ['Fletes sobre compras', 202500, ''], ['Devoluciones sobre compras', '', 253125], ['Gastos de luz, agua y teléfono', 379674, ''], ['Gastos de movilidad', 151875, ''],
           ['Gastos de sueldos', 6480000, ''], ['Ventas', '', 19912500]]
    sd = sum(r[1] for r in bal if r[1] != ''); sa = sum(r[2] for r in bal if r[2] != '')
    assert sd == sa == 24758640
    tb = tabla(['Cuenta', 'Saldo deudor', 'Saldo acreedor'], bal + [dict(cells=['Totales', sd, sa], cls='tot')], caption='La Mundialista S.A.C.<small>Balance de comprobación al 31 de diciembre de 2025 · en soles</small>', sticky=False)
    E2 = '<p>La Mundialista S.A.C., dedicada a la comercialización de electrodomésticos, presenta el siguiente balance de comprobación al 31 de diciembre de 2025:</p>' + tb
    o += art('sl-aj-6', '6', 'Rendición de cuentas con gasto personal', 2, E2 + '<p>Las entregas a rendir cuenta incluyen S/&nbsp;1&nbsp;600 que fueron depositadas a un vendedor. Antes de fin de año, se encontró en el escritorio del contador la siguiente rendición: alimentación 750; hospedaje 900; perfumes comprados en el duty free 350; total 2&nbsp;000; solicitud de devolución 400; aceptado 1&nbsp;650. El balance de comprobación no incluye la rendición del 28 de diciembre. (1 punto)</p>',
             paso(1, 'Leer el enunciado') + lect('Se entregaron ' + L('az', 'S/ 1,600') + '. Gastos: ' + L('ma', 'alimentación 750, hospedaje 900') + ', ' + L('az', 'perfumes 350 (personal)') + '. ' + L('ma', 'Aceptado: 1,650') + '.') +
             paso(2, 'Qué se acepta y qué se debe') + '<p>La empresa acepta 750 + 900 = 1&nbsp;650 (los perfumes son personales: no se aceptan ni se reembolsan). Le había entregado 1&nbsp;600, así que <b>le debe 50</b> al vendedor. El vendedor pedía 400 (2&nbsp;000 − 1&nbsp;600) porque incluía los perfumes.</p>' +
             asiento([('1', [('Gasto por viáticos', 'Gas', 1650, 0), ('Entregas a rendir cuenta', 'Act', 0, 1600), ('Cuentas por pagar al personal', 'Pas', 0, 50)], 'Por la rendición del vendedor: se acepta 1&nbsp;650 y se le reembolsan 50.')]),
             'Viáticos 1&nbsp;650; Entregas a rendir 1&nbsp;600; Cuentas por pagar al personal 50.', kind='sl', chip='PC4 2026-1 · Preg. 2a', teo='t-aj-rend')
    m = 481312.5 / 72
    o += art('sl-aj-7', '7', 'Depreciación con años anteriores mal registrados', 3, '<p>(Mismo balance de La Mundialista.) Los activos fijos depreciables se adquirieron el 25 de octubre de 2020. Se deprecian en 6 años. Su valor residual es el 15 % del valor de los bienes. (1 punto)</p>',
             paso(1, 'Leer el enunciado') + lect(L('az', 'Equipos de cómputo S/ 566,250') + ' (balance), comprados el ' + L('ma', '25 de octubre de 2020') + ', vida 6 años, ' + L('az', 'valor residual 15 %') + '. ' + L('az', 'Depreciación acumulada en el balance: 303,750') + '.') +
             paso(2, 'Depreciación mensual') + calc([('Costo', 566250), ('− Valor residual (15 %)', -84937.5), ('Base depreciable', 481312.5, 'sub'), ('Mensual: 481&nbsp;312.50 ÷ 72 meses', round(m, 2))]) +
             paso(3, '¿Cuánto debería estar acumulado al 31.12.2024?') + '<p>El solucionario cuenta desde el mes siguiente a la compra (25 de octubre → noviembre): noviembre y diciembre de 2020 (2) + 2021 a 2024 (48) = <b>50 meses</b>.</p>' +
             calc([('Debería: 50 × 6&nbsp;684.90', 334244.79), ('Registrado en el balance', -303750), ('Falta de años anteriores → resultados acumulados', 30494.79, 'tot'), ('2025: 12 × 6&nbsp;684.90', 80218.75, 'tot')]) +
             asiento([('1', [('Gasto por depreciación', 'Gas', 80218.75, 0), ('Resultados acumulados', 'Pn', 30494.79, 0), ('Depreciación acumulada de equipos de cómputo', 'Act-', 0, 110713.54)], 'Por la depreciación de 2025 y la corrección de 2020–2024.')]),
             'Gasto 2025 S/&nbsp;80&nbsp;218.75; resultados acumulados S/&nbsp;30&nbsp;494.79; depreciación acumulada +110&nbsp;713.54.', kind='sl', chip='PC4 2026-1 · Preg. 2b', teo='t-aj-dep t-aj-err')
    o += art('sl-aj-8', '8', 'Préstamo que nadie registró', 3, '<p>(Mismo balance.) La gerencia negoció en marzo de 2025 un préstamo con el Banco del Parque por S/&nbsp;180&nbsp;000. Esta operación fue desembolsada el 1 de agosto de ese año. El 1 de octubre inició el pago de las 6 cuotas mensuales iguales. Este préstamo genera intereses de S/&nbsp;6&nbsp;000 mensuales. El capital se cancela junto con los intereses mensualmente. Se detectó que no se registró ningún asiento relacionado con esta transacción. (1 punto)</p>',
             paso(1, 'Leer el enunciado') + lect(L('na', 'Préstamo de S/ 180,000') + ' desembolsado el ' + L('ma', '1 de agosto') + '; 6 cuotas mensuales desde el 1 de octubre; ' + L('ma', 'intereses S/ 6,000 al mes') + '. ' + L('na', 'Nada está registrado') + '.') +
             paso(2, 'Desembolso y pagos de capital') + '<p>Cuota de capital: 180&nbsp;000 ÷ 6 = 30&nbsp;000. Al 31 de diciembre se pagaron 3 cuotas (1 de octubre, 1 de noviembre y 1 de diciembre): 90&nbsp;000.</p>' +
             paso(3, 'Intereses devengados') + '<p>De agosto a diciembre: 5 meses × 6&nbsp;000 = 30&nbsp;000.</p>' +
             asiento([('1', [('Efectivo', 'Act', 180000, 0), ('Préstamos por pagar', 'Pas', 0, 180000)], 'Por el desembolso del 1 de agosto.'),
                      ('2', [('Préstamos por pagar', 'Pas', 90000, 0), ('Efectivo', 'Act', 0, 90000)], 'Por las 3 cuotas de capital pagadas (octubre a diciembre).'),
                      ('3', [('Gasto por intereses', 'Gas', 30000, 0), ('Intereses por pagar', 'Pas', 0, 30000)], 'Por los intereses de agosto a diciembre.')]) +
             nota('El solucionario deja los 30&nbsp;000 de interés como «por pagar». Si el enunciado se lee como que cada cuota pagó también los intereses, la parte pagada en octubre, noviembre y diciembre se abonaría a Efectivo y solo quedaría por pagar el resto. En el examen se calificó como arriba; si te toca uno parecido, escribe el supuesto que usas.'),
             'Préstamo neto por pagar 90&nbsp;000 y gasto por intereses 30&nbsp;000.', kind='sl', chip='PC4 2026-1 · Preg. 2c', teo='t-aj-err t-aj-acum')
    o += art('sl-aj-9', '9', 'Estimación que sobra', 2, '<p>(Mismo balance.) La gerencia mantiene la política de constituir una provisión para cuentas de cobranza dudosa por el 5 % del saldo de las cuentas por cobrar comerciales. (1 punto)</p>',
             paso(1, 'Leer el enunciado') + lect(L('az', 'Cuentas por cobrar 1,582,875') + '; ' + L('az', 'provisión actual 222,390') + '; política ' + L('ma', '5 %') + '.') +
             calc([('Requerida: 5 % × 1&nbsp;582&nbsp;875', 79143.75), ('Actual', 222390), ('Sobra: se revierte', 143246.25, 'tot')]) +
             '<p>La estimación es <b>demasiado grande</b>: hay que bajarla, cargándola al debe. La contrapartida es un ingreso por recupero (o una reducción del gasto por cobranza dudosa, si se hubiera registrado gasto en el año).</p>' +
             asiento([('1', [('Estimación de cuentas de cobranza dudosa', 'Act-', 143246.25, 0), ('Ingreso por recupero de cuentas de cobranza dudosa', 'Ing', 0, 143246.25)], 'Por el exceso de estimación.')]),
             'Se reduce la estimación en S/&nbsp;143&nbsp;246.25.', kind='sl', chip='PC4 2026-1 · Preg. 2d', teo='t-aj-cd',
             err='la estimación lleva el elemento «Act»; debe ser <b>Act-</b>.', extra_chip='<span class="chip bad">Error en el solucionario</span>')
    o += art('sl-aj-10', '10', 'Costo de ventas con mercadería en tránsito', 2, '<p>(Mismo balance.) El 31 de diciembre de 2025 se efectuó un conteo físico de mercadería. El valor del inventario ascendía a S/&nbsp;803&nbsp;000. (1 punto)</p>',
             paso(1, 'Leer el enunciado') + lect(L('az', 'Inventario físico S/ 803,000') + '. Del balance: Mercadería 1,542,051; Compras 7,931,250; Fletes 202,500; Devoluciones 253,125.') +
             calc([('Inventario inicial', 1542051), ('+ Compras', 7931250), ('+ Fletes sobre compras', 202500), ('− Devoluciones sobre compras', -253125), ('− Inventario final', -803000), ('Costo de ventas', 8619676, 'tot')]) +
             '<p>La <b>mercadería en tránsito</b> (459&nbsp;000) no entra: el enunciado no dice que haya llegado, sigue como activo. Mercadería baja de 1&nbsp;542&nbsp;051 a 803&nbsp;000: 739&nbsp;051 al haber.</p>' +
             asiento([('1', [('Costo de ventas', 'Gas', 8619676, 0), ('Devoluciones sobre compras', 'CCV', 253125, 0), ('Compras', 'CCV', 0, 7931250), ('Fletes sobre compras', 'CCV', 0, 202500), ('Mercadería', 'Act', 0, 739051)], 'Por el costo de ventas de 2025.')]) +
             nota('Las demás cuentas del balance (alquileres y seguros pagados por adelantado, ingresos cobrados por adelantado) no tienen información para devengar: no se ajustan.'),
             'Costo de ventas S/&nbsp;8&nbsp;619&nbsp;676.', kind='sl', chip='PC4 2026-1 · Preg. 2e', teo='t-aj-cv t-aj-no')
    return o


def sl_260():
    bal = [['Efectivo', 186325, ''], ['Cuentas por cobrar comerciales', 527625, ''], ['Provisión para cuentas de cobranza dudosa', '', 74130], ['Entregas a rendir cuenta', 6300, ''],
           ['Mercadería', 514017, ''], ['Mercadería en tránsito', 153000, ''], ['Alquileres pagados por adelantado', 270000, ''], ['Seguros pagados por adelantado', 8430, ''],
           ['Terrenos', 1350000, ''], ['Equipos de cómputo', 188750, ''], ['Depreciación acumulada', '', 101250], ['Sueldos por pagar', '', 22500], ['Cuentas por pagar comerciales', '', 168750],
           ['Ingresos cobrados por adelantado', '', 191250], ['Capital social', '', 900000], ['Reserva legal', '', 30000], ['Resultados acumulados', '', 43125], ['Compras', 2643750, ''],
           ['Fletes sobre compras', 67500, ''], ['Devoluciones sobre compras', '', 84375], ['Gastos de luz, agua y teléfono', 126558, ''], ['Gastos de movilidad', 50625, ''],
           ['Gastos de sueldos', 2160000, ''], ['Ventas', '', 6637500]]
    sd = sum(r[1] for r in bal if r[1] != ''); sa = sum(r[2] for r in bal if r[2] != '')
    assert sd == sa == 8252880, (sd, sa)
    tb = tabla(['Cuenta', 'Saldo deudor', 'Saldo acreedor'], bal + [dict(cells=['Totales', sd, sa], cls='tot')], caption='Uva Bombón S.A.C.<small>Balance de comprobación al 31 de diciembre de 2025 · en soles</small>', sticky=False)
    E = '<p>Uva Bombón S.A.C., dedicada a la comercialización de frutas, presenta el siguiente balance de comprobación al 31 de diciembre de 2025. Registre los ajustes que considere necesarios; si no se requiere ajuste, indíquelo claramente.</p>'
    o = group('grp-ajustes-c260', 'Ciclo 2026-0 (verano)', 'PC3 2026-0: una sola pregunta de ajustes (10 ítems, 20 puntos). Venía con solucionario, pero sin el elemento de las cuentas: aquí está agregado.')
    o += art('sl-aj-11', '11', 'El balance y las acciones compradas y vendidas', 2, E + tb + '<p>1) El 26 de diciembre la empresa adquirió inversiones por S/&nbsp;10&nbsp;000, con el propósito de conseguir ganancias inmediatas en la Bolsa de Valores. Estas inversiones fueron vendidas el 29 de diciembre por S/&nbsp;10&nbsp;400. La compañía no registró ni la compra ni la venta de acciones. (2 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect('Compró ' + L('az', 'inversiones por S/ 10,000') + ' y las vendió por ' + L('az', 'S/ 10,400') + '. ' + L('ve', 'No registró nada') + '.') +
             paso(2, 'Registrar las dos operaciones olvidadas') + '<p>Es una operación no registrada: se registra la compra y la venta, y la diferencia (400) es una ganancia.</p>' +
             asiento([('1a', [('Inversiones en valores negociables', 'Act', 10000, 0), ('Efectivo', 'Act', 0, 10000)], 'Por la compra del 26 de diciembre.'),
                      ('1b', [('Efectivo', 'Act', 10400, 0), ('Inversiones en valores negociables', 'Act', 0, 10000), ('Ganancia por venta de valores', 'Ing', 0, 400)], 'Por la venta del 29 de diciembre.')]),
             'Ganancia por venta de valores S/&nbsp;400 (el efectivo neto sube 400).', kind='sl', chip='PC3 2026-0 · Ítem 1', teo='t-aj-err')
    o += art('sl-aj-12', '12', 'Rendición con entrada a un concierto', 2, '<p>(Mismo balance de Uva Bombón.) 2) La cuenta entregas a rendir cuenta incluye S/&nbsp;2&nbsp;000 entregados el 20 de diciembre a un vendedor para visitar clientes. A su retorno (28 de diciembre) presentó la rendición: alimentación 400 (aprobado), hospedaje 800 (aprobado), entrada para concierto zona VIP 625 (rechazado). El importe restante fue depositado en la cuenta bancaria de la empresa. El balance no incluye la rendición. (2 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect('Entregado ' + L('az', 'S/ 2,000') + '. ' + L('ma', 'Aprobado: 400 + 800') + '; ' + L('az', 'rechazado 625') + '; el ' + L('az', 'resto se depositó') + '.') +
             calc([('Entregado', 2000), ('Aprobado (gasto)', -1200), ('Rechazado (lo debe el vendedor)', -625), ('Devuelto en efectivo', 175, 'tot')]) +
             asiento([('1', [('Gasto por viáticos', 'Gas', 1200, 0), ('Cuentas por cobrar al personal', 'Act', 625, 0), ('Efectivo', 'Act', 175, 0), ('Entregas a rendir cuenta', 'Act', 0, 2000)], 'Por la rendición del 28 de diciembre.')]),
             'Viáticos 1&nbsp;200; por cobrar al personal 625; efectivo 175.', kind='sl', chip='PC3 2026-0 · Ítem 2', teo='t-aj-rend')
    o += art('sl-aj-13', '13', 'Depreciación, seguro y marca no registrada', 2, '<p>(Mismo balance.) 4) Los activos fijos depreciables se adquirieron el 1 de enero de 2022. Se deprecian en 5 años y tienen un valor residual de S/&nbsp;20&nbsp;000 (2 puntos). 5) Los seguros pagados por adelantado fueron adquiridos el 2 de abril de 2025 y brindan una cobertura de 12 meses. Entraron en vigencia el 1 de octubre (1 punto). 9) El 4 de abril de 2025 la compañía adquirió al contado el derecho de uso de una marca por 5 años a un valor de S/&nbsp;120&nbsp;000, que fue inmediatamente puesto en uso. La compañía no efectuó ningún registro relacionado con este activo (2 puntos).</p>',
             paso(1, 'Leer el enunciado') + lect(L('az', 'Equipos S/ 188,750') + ' desde el 1 de enero de 2022, 5 años, ' + L('az', 'residual S/ 20,000') + '. ' + L('az', 'Seguro S/ 8,430') + ' de 12 meses, ' + L('ma', 'vigente desde el 1 de octubre') + '. ' + L('az', 'Marca S/ 120,000') + ', 5 años, ' + L('ma', 'en uso desde el 4 de abril') + ', ' + L('ve', 'no registrada') + '.') +
             paso(2, 'Depreciación') + calc([('Base: 188&nbsp;750 − 20&nbsp;000', 168750), ('Mensual: 168&nbsp;750 ÷ 60', 2812.5), ('Acumulada que debería haber al 31.12.2024: 36 meses', 101250), ('Coincide con el balance: no hay corrección', ''), ('2025: 12 meses', 33750, 'tot')]) +
             paso(3, 'Seguro') + '<p>8&nbsp;430 ÷ 12 = 702.50 por mes; se pagó en abril pero la cobertura empezó en octubre: 3 meses = 2&nbsp;107.50.</p>' +
             paso(4, 'Marca') + '<p>Primero se registra la compra. Se puso en uso de inmediato en abril: abril a diciembre = 9 meses × (120&nbsp;000 ÷ 60) = 18&nbsp;000.</p>' +
             asiento([('4', [('Gasto por depreciación', 'Gas', 33750, 0), ('Depreciación acumulada de equipos de cómputo', 'Act-', 0, 33750)], 'Por la depreciación de 2025.'),
                      ('5', [('Gasto por seguros', 'Gas', 2107.5, 0), ('Seguros pagados por adelantado', 'Act', 0, 2107.5)], 'Por el seguro de octubre a diciembre.'),
                      ('9a', [('Intangibles (marca)', 'Act', 120000, 0), ('Efectivo', 'Act', 0, 120000)], 'Por la compra no registrada del derecho de uso de la marca.'),
                      ('9b', [('Gasto por amortización', 'Gas', 18000, 0), ('Amortización acumulada de intangibles', 'Act-', 0, 18000)], 'Por la amortización de abril a diciembre.')]),
             'Depreciación 33&nbsp;750; seguro 2&nbsp;107.50; marca 120&nbsp;000 y amortización 18&nbsp;000.', kind='sl', chip='PC3 2026-0 · Ítems 4, 5 y 9', teo='t-aj-dep t-aj-dif t-aj-err')
    o += art('sl-aj-14', '14', 'Préstamo no registrado a 180 días', 2, '<p>(Mismo balance.) 6) La gerencia negoció en marzo de 2025 un préstamo por S/&nbsp;30&nbsp;000, que fue desembolsado el 1 de octubre. Este préstamo genera intereses de S/&nbsp;600 mensuales, tiene una vigencia de 180 días y será cancelado (junto con los intereses) al finalizar el préstamo. No se había efectuado ningún registro relacionado con este préstamo. (3 puntos)</p>',
             paso(1, 'Leer el enunciado') + lect(L('na', 'Préstamo de S/ 30,000') + ' desembolsado el ' + L('ma', '1 de octubre') + ', ' + L('ma', 'S/ 600 de interés al mes') + ', se paga todo al final. ' + L('ve', 'No registrado') + '.') +
             '<p>La negociación de marzo no es una operación (no entra ni sale nada): se registra desde el desembolso. Interés de octubre a diciembre: 3 × 600 = 1&nbsp;800, por pagar.</p>' +
             asiento([('1', [('Efectivo', 'Act', 30000, 0), ('Préstamos por pagar', 'Pas', 0, 30000)], 'Por el desembolso del 1 de octubre.'),
                      ('2', [('Gasto por intereses', 'Gas', 1800, 0), ('Intereses por pagar', 'Pas', 0, 1800)], 'Por los intereses de octubre a diciembre.')]),
             'Préstamo 30&nbsp;000 e intereses por pagar 1&nbsp;800.', kind='sl', chip='PC3 2026-0 · Ítem 6', teo='t-aj-err t-aj-acum')
    o += art('sl-aj-15', '15', 'Provisión del 20 % y cobros adelantados', 2, '<p>(Mismo balance.) 7) La gerencia mantiene la política de constituir una provisión para cuentas de cobranza dudosa por el 20 % del saldo de las cuentas por cobrar comerciales (2 puntos). 8) Los ingresos cobrados por adelantado corresponden a pagos efectuados por clientes en diciembre de 2025. Sin embargo, se constató que los clientes recibirán estas mercaderías en enero de 2026 (2 puntos).</p>',
             paso(1, 'Provisión') + calc([('Requerida: 20 % × 527&nbsp;625', 105525), ('Actual', -74130), ('Ajuste', 31395, 'tot')]) +
             asiento([('7', [('Gasto por cobranza dudosa', 'Gas', 31395, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 31395)], 'Por la estimación adicional para llegar al 20 %.')]) +
             paso(2, 'Ingresos cobrados por adelantado') + '<p><b>No corresponde ajuste.</b> La mercadería se entrega en enero de 2026: la empresa todavía no ha ganado ese ingreso y sigue debiendo la mercadería. Los 191&nbsp;250 siguen siendo pasivo.</p>',
             'Gasto por cobranza dudosa 31&nbsp;395; ítem 8: no corresponde ajuste.', kind='sl', chip='PC3 2026-0 · Ítems 7 y 8', teo='t-aj-cd t-aj-no')
    o += art('sl-aj-16', '16', 'Mercadería en tránsito que llegó y costo de ventas', 3, '<p>(Mismo balance.) 3) La mercadería en tránsito está comprendida por el valor de compra (S/&nbsp;150&nbsp;000) y fletes sobre compras (S/&nbsp;3&nbsp;000). El 30 de diciembre arribó esta mercadería (1 punto). 10) El 31 de diciembre de 2025 se efectuó un conteo físico de mercadería. El valor del inventario ascendía a S/&nbsp;75&nbsp;000 (3 puntos).</p>',
             paso(1, 'Leer el enunciado') + lect('La ' + L('az', 'mercadería en tránsito') + ' (compra 150,000 y fletes 3,000) ' + L('ma', 'llegó el 30 de diciembre') + '. ' + L('az', 'Inventario físico S/ 75,000') + '.') +
             paso(2, 'La mercadería que llegó pasa a Compras') + asiento([('3', [('Compras', 'CCV', 150000, 0), ('Fletes sobre compras', 'CCV', 3000, 0), ('Mercadería en tránsito', 'Act', 0, 153000)], 'Por la llegada de la mercadería en tránsito.')]) +
             paso(3, 'Costo de ventas') + calc([('Inventario inicial', 514017), ('+ Compras: 2&nbsp;643&nbsp;750 + 150&nbsp;000', 2793750), ('+ Fletes: 67&nbsp;500 + 3&nbsp;000', 70500), ('− Devoluciones sobre compras', -84375), ('− Inventario final', -75000), ('Costo de ventas', 3218892, 'tot')]) +
             asiento([('10', [('Costo de ventas', 'Gas', 3218892, 0), ('Devoluciones sobre compras', 'CCV', 84375, 0), ('Compras', 'CCV', 0, 2793750), ('Fletes sobre compras', 'CCV', 0, 70500), ('Mercadería', 'Act', 0, 439017)], 'Por el costo de ventas (Mercadería de 514&nbsp;017 a 75&nbsp;000).')]),
             'Costo de ventas S/&nbsp;3&nbsp;218&nbsp;892.', kind='sl', chip='PC3 2026-0 · Ítems 3 y 10', teo='t-aj-cv')
    return o


# =====================================================================================  INTERACTIVO
INTER = '''  <div class="box"><h3>Para explorar</h3><p>Mueve los controles y mira cómo cambian el gasto del año y lo que queda como activo. Puedes probar cuanto quieras; aquí nada se califica.</p></div>

  <section class="iw" data-iw="aj-linea" id="iw-aj-linea">
    <h2 class="t-az">1. Seguro pagado por adelantado: ¿cuánto es gasto y cuánto sigue siendo activo?</h2>
    <p class="iw-lead">Elige el monto, los meses de cobertura y el mes en que empieza la vigencia. Cada cuadrito es un mes: los de este año son gasto; los demás siguen como «seguro pagado por adelantado».</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="aj-dep" id="iw-aj-dep">
    <h2 class="t-ma">2. Depreciación con valor residual y fracción de año</h2>
    <p class="iw-lead">Cambia el costo, el valor residual, la vida útil y el mes de compra. Mira la depreciación de cada año y cómo baja el valor en libros hasta el valor residual (nunca por debajo).</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="aj-cd" id="iw-aj-cd">
    <h2 class="t-na">3. Estimación de cobranza dudosa: solo se registra la diferencia</h2>
    <p class="iw-lead">Cambia el saldo de cuentas por cobrar, el porcentaje y el saldo que ya tiene la estimación (puede ser deudor). El ajuste es lo que falta para llegar a lo requerido.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="aj-quiz" id="iw-aj-quiz">
    <h2>4. Práctica: ¿qué ajuste corresponde?</h2>
    <p class="iw-lead">Cada vez sale un caso distinto. Elige el asiento correcto (o «no corresponde ajuste»); después de responder verás el cálculo.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="aj-quiz-monto" id="iw-aj-quiz-monto">
    <h2>5. Práctica: el monto del ajuste</h2>
    <p class="iw-lead">Calcula el monto: meses devengados, depreciación, costo de ventas o estimación. Las cifras cambian cada vez.</p>
    <div class="iw-body"></div>
  </section>
'''


def panels():
    ej = ej_aj1() + ej_aj2() + ej_aj3() + ej_aj4() + ej_aj5() + ej_aj6()
    return dict(teoria=TEORIA, ejercicios=ej, ejemplos=ex_teo() + ex_sim(), solucionarios=sl_261() + sl_260(), interactivo=INTER,
                intro_ej='Los ajustes de la práctica dirigida 6 (2025-2, con solucionario) y los ejercicios para practicar de la semana 9. En cada uno, el primer paso es leer el enunciado marcando qué cuenta afecta cada frase.',
                errores=[('5 (PD6, ítem 5 ii)', 'Castigo: Cuentas por cobrar comerciales con elemento «Act-»', 'Act'), ('5 (PD6, ítem 5 iii)', 'Estimación del 100 %: Estimación para cuentas de cobranza dudosa con elemento «Act»', 'Act- (cuenta correctora del activo)')])
