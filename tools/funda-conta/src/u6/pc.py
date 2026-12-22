"""Tema 1: Principios contables (PCGA). Abreviatura de ids: pc."""
from lib import *

T = 'pcga'

# ---------------------------------------------------------------- TEORÍA
TEORIA = legend('En «Leer el enunciado», cada color une una frase del caso con el elemento que afecta (activo, pasivo, ingreso, gasto).') + '''
  <!-- video:pcga -->
  <div class="box" id="t-pc-marco">
    <h2 class="t-mo">1. Qué son los PCGA y el marco conceptual</h2>
    <p>Los <b>Principios de Contabilidad Generalmente Aceptados</b> (PCGA) son las reglas de procedimiento para preparar y presentar los estados financieros. Son «generalmente aceptados» porque tienen amplio respaldo de la profesión, y su propósito es que la información sea <b>útil y confiable</b>: que dos contadores, ante el mismo hecho, lo registren igual.</p>
    <p>Hoy las reglas detalladas son las NIIF (Normas Internacionales de Información Financiera) y las NIC. Encima de ellas está el <b>marco conceptual</b>, que dice para qué sirve la información financiera y qué cualidades debe tener:</p>
    <ul><li><b>Cualidades fundamentales</b>: <i>relevancia</i> (sirve para tomar decisiones; incluye la materialidad) y <i>representación fiel</i> (completa, neutral y sin errores).</li><li><b>Cualidades que la mejoran</b>: comparabilidad, verificabilidad, oportunidad y comprensibilidad.</li><li><b>Hipótesis de base</b>: empresa en marcha (y la base de acumulación o devengado).</li></ul>
    <p>En el curso se trabajan 15 principios. Conviene agruparlos por la pregunta que responden:</p>
    ''' + tbl(['Pregunta', 'Principios'], [
        ['¿De quién son los hechos y por cuánto tiempo?', 'Ente (entidad), empresa en marcha, periodo, unidad de medida (moneda común denominador), bien económico'],
        ['¿Cuándo se registra?', 'Devengado, realización, asociación (correlación de ingresos y gastos)'],
        ['¿Con qué valor y con qué sustento?', 'Costo histórico, objetividad, equidad'],
        ['¿Cómo se ajusta el criterio?', 'Conservadurismo (prudencia), materialidad (importancia relativa o significación), uniformidad (consistencia), revelación suficiente (exposición)'],
    ]) + steps(['Lee el caso y pregunta: ¿qué hizo el contador y qué debió hacer?', 'Ubica la pregunta que responde el error (¿de quién?, ¿cuándo?, ¿cuánto?, ¿criterio?).', 'Dentro de ese grupo, elige el principio que mejor describe el error.', 'Si te piden el ajuste, revierte lo mal hecho y registra lo correcto.']) + plan([
        'En el final no piden recitar definiciones: piden <b>distinguir principios parecidos</b> y aplicarlos a un caso. Por eso aquí cada principio va con su ejemplo y con el principio con el que se confunde.',
        '«Uniformidad» y «consistencia» son el mismo principio; «materialidad», «importancia relativa» y «significación» también; «revelación suficiente» y «exposición», también; «conservadurismo», «conservador», «prudencia» y «prudencial», también.',
        'Un caso puede incumplir más de un principio (por ejemplo, devengado y realización a la vez). Si la alternativa nombra los dos y los dos se incumplen, esa es la mejor.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-marco">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-pc-base">
    <h2 class="t-az">2. Los supuestos de base: ente, empresa en marcha, periodo, moneda, bien económico</h2>
    ''' + tbl(['Principio', 'Qué dice', 'Se incumple, por ejemplo, si…'], [
        ['<b>Ente (entidad mercantil)</b>', 'La empresa es distinta de sus dueños y de otras empresas: solo se registran sus bienes, derechos y deudas.', 'El dueño paga con dinero de la empresa un viaje personal y se registra como gasto de la empresa.'],
        ['<b>Empresa en marcha</b>', 'Se asume que el negocio seguirá funcionando por tiempo indefinido; no se va a liquidar mañana.', 'Se valorizan los activos a precio de remate «por si se cierra». Sustenta el costo histórico, la depreciación y la amortización.'],
        ['<b>Periodo</b>', 'La vida de la empresa se divide en periodos (mes, año) para medir resultados y comparar.', 'Se mezclan en un mismo estado de resultados ingresos de dos años distintos.'],
        ['<b>Unidad de medida (moneda común denominador)</b>', 'Todo se expresa en una sola moneda, que se asume estable; si no lo es, se ajusta por cambios en el nivel de precios.', 'Se suman soles y dólares sin convertirlos.'],
        ['<b>Bien económico</b>', 'Solo se registran bienes y derechos con valor económico que se pueden medir en dinero.', 'El inventario se anota en unidades físicas («300 cajas») y no en soles.'],
    ]) + plan([
        '<b>Empresa en marcha → costo histórico.</b> Como se asume que la empresa no se liquidará, no interesa el precio al que se venderían hoy sus activos: se mantienen al costo y se deprecian a lo largo de su vida útil. Esta es la relación que pidió el final 2026-1 (preg. 8).',
        '<b>Ente</b> es la respuesta casi siempre que aparece un gasto <b>personal</b> del dueño, del gerente o de un socio pagado por la empresa: el ajuste lo pasa a una cuenta por cobrar a esa persona.',
        '<b>Periodo</b> es la base de los ajustes y del cierre: sin cortes no habría «gastos de este año» ni «de otro año».',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-base">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-pc-reconoce">
    <h2 class="t-ve">3. Cuándo se registra: devengado, realización y asociación</h2>
    ''' + tbl(['Principio', 'Qué dice', 'Se incumple, por ejemplo, si…'], [
        ['<b>Devengado</b>', 'Los ingresos, gastos y variaciones patrimoniales se reconocen en el periodo al que corresponden, <b>sin importar si se cobraron o pagaron</b>.', 'Se registra como gasto de este año un seguro de tres años pagado hoy; no se registra la luz de diciembre porque se paga en enero.'],
        ['<b>Realización</b>', 'Un <b>ingreso</b> se reconoce cuando se realiza: el proceso para obtenerlo terminó (se entregó el bien o se prestó el servicio, se transfirieron riesgos y beneficios) y la operación de intercambio se efectuó, con evidencia de su valor.', 'Se registra como venta un adelanto de un cliente por un servicio que se prestará el próximo año (debe ir a anticipos de clientes).'],
        ['<b>Asociación (correlación)</b>', 'Está vinculado al devengado: el gasto que ayudó a generar un ingreso se registra en el mismo periodo que ese ingreso.', 'Se registra la venta en diciembre, pero la comisión del vendedor por esa venta recién en enero.'],
    ]) + steps(['¿Es un <b>ingreso</b>? Pregunta primero «¿ya se entregó el bien o se prestó el servicio?» (realización). Si sí, va en este periodo aunque no se haya cobrado (devengado).', '¿Es un <b>gasto</b>? Pregunta «¿a qué periodo corresponde el consumo?» (devengado) y «¿qué ingreso ayudó a generar?» (asociación).', 'El dinero (cobro o pago) <b>no</b> decide el periodo: decide el hecho económico.']) + plan([
        '<b>Devengado vs. realización</b> (final 2026-1, preg. 7): el devengado es general (ingresos y gastos, cuando ocurren, sin mirar la caja); la realización es solo para ingresos y fija el momento: cuando el proceso comercial está terminado y hay evidencia de su valor.',
        'Trampa: «el devengado exige el cobro» es falso; justo dice lo contrario. «La realización permite registrar ingresos aunque no se hayan transferido riesgos y beneficios» también es falso.',
        'Un adelanto recibido es <span class="c-pas">pasivo</span> (anticipo de clientes o ingreso diferido) hasta que se entrega el bien o se presta el servicio; un pago adelantado es <span class="c-act">activo</span> (gasto pagado por adelantado) hasta que se consume.',
        'Si el caso dice que una venta <b>ya se entregó</b> pero se registra recién cuando se cobre, se incumplen <b>devengado y realización</b> a la vez (final 2026-0, preg. 4).',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-reconoce">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-pc-mide">
    <h2 class="t-na">4. Con qué valor y con qué sustento: costo histórico, objetividad, equidad</h2>
    ''' + tbl(['Principio', 'Qué dice', 'Se incumple, por ejemplo, si…'], [
        ['<b>Costo histórico</b>', 'Los bienes se registran a su costo de adquisición (lo que se pagó, más lo necesario para dejarlos listos para usar), no a su valor de mercado de hoy.', 'Sube el precio de la mercadería y el contador la «actualiza» con un abono a ingresos.'],
        ['<b>Objetividad</b>', 'Todo registro debe tener sustento verificable por otros (factura, contrato, documento).', 'Se registra un gasto sin comprobante de pago ni otro sustento.'],
        ['<b>Equidad</b>', 'Los estados financieros deben mostrar la situación con imparcialidad, sin favorecer a ningún interesado (gerente, socios, Estado, bancos).', 'El gerente ordena inflar la utilidad para conservar su puesto o para que el banco le preste; o registrar compras como gasto para pagar menos impuestos.'],
    ]) + plan([
        '<b>Costo histórico vs. conservadurismo</b>: si el valor de mercado <b>sube</b>, el costo histórico no deja registrar la ganancia (no hay venta que la realice). Si el caso dice que un activo «parece» valer menos porque una máquina <b>parecida</b> está más barata, eso no es evidencia objetiva del valor: se mantiene el costo histórico (final 2025-0, preg. 13).',
        '<b>Objetividad vs. equidad</b>: objetividad mira el <b>documento</b> (¿hay sustento?); equidad mira la <b>intención</b> (¿se está favoreciendo a alguien?). Si el caso cuenta un motivo («para que el gerente no pierda su puesto», «para pagar menos impuestos»), es equidad.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-mide">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-pc-mod">
    <h2 class="t-ma">5. Los criterios que modifican: conservadurismo, materialidad, uniformidad, revelación suficiente</h2>
    ''' + tbl(['Principio', 'Qué dice', 'Se incumple, por ejemplo, si…'], [
        ['<b>Conservadurismo (prudencia)</b>', 'En caso de duda, se elige la solución que tenga menos posibilidad de sobreestimar el activo y el ingreso: las pérdidas probables se registran; las ganancias, solo cuando se realizan.', 'No se provisiona una cobranza dudosa muy probable. Ojo: también se aplica mal si se registra una pérdida <b>poco probable</b> (un juicio que se espera ganar).'],
        ['<b>Materialidad (importancia relativa, significación)</b>', 'Se equilibra el detalle de los datos con la utilidad de la información: lo insignificante puede tratarse de forma simple (por ejemplo, como gasto directo).', 'Se activa y se «deprecia» un paquete de plumones de S/&nbsp;100 en una empresa enorme; o al revés, se manda a gasto una compra de computadoras de S/&nbsp;35&nbsp;000 «por insignificante».'],
        ['<b>Uniformidad (consistencia)</b>', 'Las transacciones se tratan igual de un periodo a otro para poder comparar los estados financieros.', 'Se cambia cada año (o cuatro veces en un año) el método de depreciación o de inventarios. Un cambio <b>justificado y revelado</b> sí se permite.'],
        ['<b>Revelación suficiente (exposición)</b>', 'Los estados financieros deben traer toda la información necesaria para interpretarlos, incluidas las notas.', 'Se ocultan sobregiros netos en Efectivo; no se informa en notas un juicio importante.'],
    ]) + plan([
        'El conservadurismo <b>no</b> es «elegir siempre lo que da menos utilidad» ni «paralizar el registro»: es, ante la duda, no sobreestimar activos ni ingresos (final 2026-1, preg. 9).',
        '<b>Conservadurismo vs. materialidad</b>: el primero responde a la <b>duda</b> (¿pasará o no?); el segundo, al <b>tamaño</b> (¿importa o no?).',
        '<b>Uniformidad</b> no prohíbe cambiar de método: prohíbe cambiar sin motivo. Si el contador dice «nunca se puede cambiar», se equivoca.',
        'Materialidad depende del tamaño de la empresa: S/&nbsp;100 es insignificante si tiene activos por millones; S/&nbsp;35&nbsp;000 en computadoras no lo es.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-mod">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-pc-pares">
    <h2 class="t-mo">6. Pares que se confunden</h2>
    ''' + tbl(['Par', 'Cómo distinguirlos'], [
        ['Devengado / Realización', 'Devengado: ingresos y gastos en su periodo, sin mirar la caja. Realización: solo ingresos, cuando se entregó el bien o se prestó el servicio.'],
        ['Devengado / Asociación', 'Devengado ubica cada partida en su periodo; asociación junta el gasto con el ingreso que ayudó a generar.'],
        ['Costo histórico / Conservadurismo', 'Si el valor sube: costo histórico (no se registra la ganancia). Si hay una pérdida probable y medible: conservadurismo (se registra).'],
        ['Objetividad / Equidad', 'Falta un documento → objetividad. Hay un interés que se favorece → equidad.'],
        ['Materialidad / Revelación suficiente', 'Materialidad: cuánto detalle merece una partida según su tamaño. Revelación: qué información debe aparecer (en el estado o en notas).'],
        ['Ente / Empresa en marcha', 'Ente: ¿de quién es el gasto? Empresa en marcha: ¿seguirá funcionando la empresa?'],
        ['Uniformidad / Periodo', 'Uniformidad: mismo método todos los periodos. Periodo: cortar la vida de la empresa en periodos.'],
    ]) + plan([
        'Si dos alternativas parecen buenas, vuelve al <b>error concreto</b> del caso: ¿es de fecha (devengado/realización), de valor (costo histórico), de documento (objetividad), de intención (equidad), de tamaño (materialidad) o de método (uniformidad)?',
        'Las alternativas trampa suelen nombrar un principio real con una definición de otro: «el principio conservador dice que los ingresos se reconocen aunque no se hayan cobrado» (eso es devengado).',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-pares">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-pc-casos">
    <h2 class="t-az">7. Cómo resolver un caso: ¿qué principio se incumple? ¿cómo cambia la utilidad?</h2>
    <p>En los casos del curso, el contador registró algo mal. Se pide decir qué principio se incumple, hacer el asiento de ajuste y, a veces, decir cómo cambia la utilidad.</p>
    ''' + steps(['<b>Leer el enunciado</b> marcando qué cuentas tocó el contador y de qué elemento son.', 'Escribir el asiento que hizo el contador y el que debió hacer.', '<b>Ajuste</b> = lo que falta para pasar del primero al segundo: se revierte lo mal registrado y se registra lo correcto. Cada cuenta con su elemento (Act, Act-, Pas, Pn, Ing, Ing-, Gas, CCV).', '<b>Efecto en la utilidad</b>: mira solo las cuentas de ingreso y gasto del ajuste. Un ingreso que se agrega o un gasto que se quita suben la utilidad; un gasto que se agrega o un ingreso que se quita la bajan.']) + tbl(['Si se omite…', 'Activo o pasivo', 'Utilidad (y patrimonio)'], [
        ['un gasto devengado no pagado (luz de diciembre)', 'pasivo subestimado', 'sobreestimada'],
        ['un ingreso devengado no cobrado (intereses ganados)', 'activo subestimado', 'subestimada'],
        ['el consumo de un pago adelantado (seguro vencido)', 'activo sobreestimado', 'sobreestimada'],
        ['el ingreso ganado de un cobro adelantado', 'pasivo sobreestimado', 'subestimada'],
        ['la depreciación del periodo', 'activo sobreestimado', 'sobreestimada'],
    ]) + plan([
        'Regla rápida: <b>un gasto que falta</b> deja la utilidad <b>más alta</b> de lo que es; <b>un ingreso que falta</b>, más baja. El balance sigue cuadrado; lo que está mal es cuánto vale cada parte (final 2026-1, preg. 10).',
        'El ajuste nunca toca Efectivo si el error fue de periodo o de clasificación: el dinero ya entró o salió bien.',
        'Si el contador puso «debitó Bancos» al pagar, es una errata del enunciado: cargar y debitar son lo mismo; al pagar se <b>abona</b> Efectivo.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pc-casos">Ver ejemplos de esta parte →</button>
  </div>
'''

# ---------------------------------------------------------------- EJERCICIOS
WC = chip('warnc', 'Sin solucionario')


def caso(id, num, title, d, teo, enun, lec, pasos, ajuste, resp, efecto, exid=None, extra=''):
    btns = goto(exid, 'Ver ejemplos similares →') if exid else ''
    sol = paso(1, 'Leer el enunciado') + lect(lec)
    n = 2
    for t, h in pasos:
        sol += paso(n, t) + h
        n += 1
    if ajuste:
        sol += paso(n, 'Asiento de ajuste') + ajuste
        n += 1
    sol += paso(n, 'Efecto en la utilidad') + efecto
    return article('ej', id, head(num, title, d, WC, teo, btns), enun, sol, resp, extra)


EJ = []
EJ.append(caso('pc1', 1, 'Venta a plazo registrada como diferida', 2, 't-pc-reconoce t-pc-casos',
    'El 01/06/17 la empresa Honda del Perú le vende a la municipalidad de San Borja 5 vehículos para su servicio de Serenazgo a un valor total de S/ 150_000. Este monto será cancelado en 2 años a partir de la fecha. El contador de Honda registró la operación como una venta diferida dado que no se había cobrado la operación.',
    'El 01/06/17 la empresa Honda del Perú <span class="u u-ve">le vende</span> a la municipalidad de San Borja <b>5 vehículos</b> (entregados) a un valor total de S/&nbsp;150&nbsp;000. Este monto <span class="u u-az">será cancelado en 2 años</span>. El contador registró la operación como una <span class="u u-na">venta diferida</span> dado que no se había cobrado.',
    [('¿Qué hizo y qué debió hacer?', '<p>Los vehículos ya se <b>entregaron</b>: el proceso de venta terminó y hay un precio pactado. Por <b>realización</b>, el ingreso se reconoce ahora; por <b>devengado</b>, que se cobre en dos años no cambia el periodo del ingreso. «Venta diferida» es un <span class="c-pas">pasivo</span> que solo se usa cuando se cobró <b>antes</b> de entregar.</p><p>Lo correcto era: cuentas por cobrar (a largo plazo, porque se cobran en 2 años) contra Ventas. El contador puso Ventas diferidas en lugar de Ventas.</p>')],
    asiento([(1, [('Ventas diferidas', 'Pas', 150000, 0), ('Ventas', 'Ing', 0, 150000)], 'Por reconocer la venta de los 5 vehículos ya entregados (realización y devengado).')]),
    'El contador actuó mal: incumple <b>realización</b> y <b>devengado</b> (y asociación). Ajuste: cargo a Ventas diferidas y abono a Ventas por S/&nbsp;150&nbsp;000.',
    '<p>La utilidad estaba <b>subestimada</b> en S/&nbsp;150&nbsp;000 (menos el costo de los vehículos, que con sistema periódico ya está en el costo de ventas porque no están en el inventario final). Por eso también se incumplía <b>asociación</b>: el costo estaba en 2017 y el ingreso no.</p>',
    'ex-pc1-1'))

EJ.append(caso('pc2', 2, 'Mercadería «actualizada» a precio de mercado', 1, 't-pc-mide t-pc-casos',
    'El 30/06/17 la empresa adquiere mercadería a S/ 750_000. El mes siguiente la mercadería sube de precio a S/ 950_000. El contador, con la finalidad de que el Balance General muestre un valor más certero, registra un asiento de ajuste: debita mercadería y abona ingreso extraordinario.',
    'El 30/06/17 la empresa <span class="u u-az">adquiere mercadería a S/&nbsp;750&nbsp;000</span>. El mes siguiente la mercadería <b>sube de precio</b> a S/&nbsp;950&nbsp;000. El contador <span class="u u-az">debita mercadería</span> y <span class="u u-ve">abona ingreso extraordinario</span>.',
    [('¿Qué hizo y qué debió hacer?', '<p>Registró una ganancia de S/&nbsp;950&nbsp;000 − S/&nbsp;750&nbsp;000 = S/&nbsp;200&nbsp;000 sin haber vendido nada. Por <b>costo histórico</b>, la mercadería se queda en lo que costó (S/&nbsp;750&nbsp;000). Además, el ingreso no se ha <b>realizado</b> (no hubo venta) y el <b>conservadurismo</b> no deja anticipar ganancias.</p>')],
    asiento([(1, [('Ingreso extraordinario', 'Ing', 200000, 0), ('Mercaderías', 'Act', 0, 200000)], 'Por revertir la revaluación de la mercadería (costo histórico).')]),
    'El contador actuó mal: incumple <b>costo histórico</b> (también realización y conservadurismo). Ajuste: cargo a Ingreso extraordinario y abono a Mercaderías por S/&nbsp;200&nbsp;000.',
    '<p>La utilidad estaba <b>sobreestimada</b> en S/&nbsp;200&nbsp;000 y el activo también. El ajuste los baja.</p>', 'ex-pc2-1'))

EJ.append(caso('pc3', 3, 'Viaje de placer del gerente', 1, 't-pc-base t-pc-casos',
    'El 25/07/17 el gerente de la Compañía Unión S.A. realizó un viaje de placer a Europa, pagando los boletos de avión con un cheque de la misma empresa. El contador cargó el gasto a la cuenta de viajes y viáticos por S/ 7_000.',
    'El gerente realizó un <b>viaje de placer</b> (personal), pagando los boletos <span class="u u-az">con un cheque de la misma empresa</span>. El contador <span class="u u-ma">cargó el gasto a viajes y viáticos</span> por S/&nbsp;7&nbsp;000.',
    [('¿Qué hizo y qué debió hacer?', '<p>Un viaje de placer es un gasto <b>personal</b> del gerente, no de la empresa. Por el principio de <b>ente</b>, la empresa solo registra sus propios gastos. Lo que tiene la empresa es un derecho a que el gerente le devuelva el dinero: una cuenta por cobrar.</p>')],
    asiento([(1, [('Cuentas por cobrar al personal', 'Act', 7000, 0), ('Gasto de viajes y viáticos', 'Gas', 0, 7000)], 'Por reclasificar el viaje personal del gerente como cuenta por cobrar (ente).')]),
    'El contador actuó mal: incumple el principio de <b>ente</b>. Ajuste: cargo a Cuentas por cobrar al personal y abono a Gasto de viajes y viáticos por S/&nbsp;7&nbsp;000.',
    '<p>El gasto estaba <b>sobreestimado</b> y la utilidad <b>subestimada</b> en S/&nbsp;7&nbsp;000. Al ajustar, la utilidad sube S/&nbsp;7&nbsp;000.</p>', 'ex-pc3-1'))

EJ.append(caso('pc4', 4, '¿Se puede cambiar el método de depreciación?', 2, 't-pc-mod',
    'El 30/06/17 el gerente de la empresa Fokada quería cambiar el método de depreciación de las maquinarias, pero el contador le comentó que eso es totalmente imposible. Por ningún motivo se puede cambiar de método. ¿El contador actuó bien o mal? ¿Qué principio se encuentra involucrado?',
    'El gerente quería <b>cambiar el método de depreciación</b>. El contador le dijo que <b>«por ningún motivo se puede cambiar»</b>.',
    [('¿Qué dice el principio?', '<p>El principio de <b>uniformidad (consistencia)</b> pide usar el mismo método de un periodo a otro para que los estados sean comparables. Pero no lo prohíbe para siempre: se puede cambiar si hay una <b>razón justificada</b> (por ejemplo, el nuevo método refleja mejor el uso de la máquina) y se <b>revela</b> en las notas el cambio y su efecto (revelación suficiente).</p><p>Lo que sí incumple la uniformidad es cambiar sin motivo o muchas veces.</p>')],
    '', 'El contador actuó <b>mal</b>: el principio de <b>uniformidad</b> permite un cambio justificado y revelado en notas. No hay asiento de ajuste.',
    '<p>Ninguno por ahora. Si se cambia el método, cambiará el gasto por depreciación de los periodos siguientes, y eso es lo que se explica en las notas.</p>', 'ex-pc4-1'))

EJ.append(caso('pc5', 5, 'Impuesto a la renta del año anterior', 2, 't-pc-reconoce t-pc-casos',
    'El 31/07/17 la empresa Orchids Expedition S.A.C. pagó el impuesto a la renta correspondiente al año 2016. Debido a que el pago se llevó a cabo recientemente, se registró la operación cargando a la cuenta Gasto por impuesto a la renta y debitó a la cuenta Bancos por S/ 15_000.',
    'El 31/07/17 la empresa <span class="u u-az">pagó</span> el impuesto a la renta <b>correspondiente al año 2016</b>. Se registró <span class="u u-ma">cargando Gasto por impuesto a la renta</span> y <span class="u u-az">Bancos</span> por S/&nbsp;15&nbsp;000.',
    [('¿Qué hizo y qué debió hacer?', '<p>El impuesto es del <b>2016</b>: por <b>devengado</b>, su gasto se reconoció al cierre de 2016 con un pasivo (Tributos por pagar). En 2017 el pago solo cancela ese pasivo: cargo a Tributos por pagar, abono a Bancos. El contador, en cambio, volvió a registrar un gasto en 2017.</p><p>(El enunciado dice «debitó a Bancos»: es una errata, al pagar se <b>abona</b> Bancos.)</p>')],
    asiento([(1, [('Tributos por pagar', 'Pas', 15000, 0), ('Gasto por impuesto a la renta', 'Gas', 0, 15000)], 'Por cancelar el impuesto de 2016 contra el pasivo y no contra el gasto de 2017 (devengado).')]),
    'El contador actuó mal: incumple el principio de <b>devengado</b> (y de periodo). Ajuste: cargo a Tributos por pagar y abono a Gasto por impuesto a la renta por S/&nbsp;15&nbsp;000.',
    '<p>La utilidad neta de 2017 estaba <b>subestimada</b> en S/&nbsp;15&nbsp;000 (gasto de más) y el pasivo <b>sobreestimado</b> (el impuesto de 2016 seguía como deuda).</p><div class="warn"><b>Supuesto:</b> se asume que al cierre de 2016 sí se registró el impuesto por pagar. Si no se hubiera registrado, el gasto de 2016 iría contra Resultados acumulados, no contra el resultado de 2017.</div>', 'ex-pc5-1'))

EJ.append(caso('pc6', 6, 'Una demanda que se espera ganar', 2, 't-pc-mod t-pc-casos',
    'El 20/10/17 la empresa recibe una notificación de demanda de un cliente por S/ 100_000. Según los abogados, se tienen muchas chances de ganar el juicio. Sin embargo, el contador registra una pérdida extraordinaria por S/ 100_000 contra cuentas por pagar.',
    'La empresa recibe una <b>demanda</b> por S/&nbsp;100&nbsp;000. Según los abogados, <b>se tienen muchas chances de ganar</b>. El contador registra una <span class="u u-ma">pérdida extraordinaria</span> contra <span class="u u-na">cuentas por pagar</span>.',
    [('¿Qué hizo y qué debió hacer?', '<p>El <b>conservadurismo</b> pide registrar las pérdidas <b>probables</b>, no todas las posibles. Si lo más probable es ganar, no hay pérdida ni deuda que registrar: se aplicó mal la prudencia. Lo correcto es informar el juicio en las notas (<b>revelación suficiente</b>).</p>')],
    asiento([(1, [('Cuentas por pagar', 'Pas', 100000, 0), ('Pérdida extraordinaria', 'Gas', 0, 100000)], 'Por revertir la pérdida por un juicio que se espera ganar; se revela en notas.')]),
    'El contador actuó mal: aplicó en exceso el <b>conservadurismo</b>; el juicio solo se <b>revela</b> en notas. Ajuste: cargo a Cuentas por pagar y abono a Pérdida extraordinaria por S/&nbsp;100&nbsp;000.',
    '<p>La utilidad estaba <b>subestimada</b> en S/&nbsp;100&nbsp;000 y el pasivo sobreestimado. El ajuste sube la utilidad.</p>', 'ex-pc6-1'))

EJ.append(caso('pc7', 7, 'Computadoras mandadas al gasto', 1, 't-pc-mod t-pc-casos',
    'El 2/11/17 el contador registró una compra de computadoras por S/ 35_000 de la siguiente manera: cargó la cuenta «Otros gastos» y debitó efectivo. La razón de registrarla de esa manera fue que el contador consideró insignificante el monto adquirido.',
    'El contador registró una <span class="u u-az">compra de computadoras por S/&nbsp;35&nbsp;000</span>: <span class="u u-ma">cargó «Otros gastos»</span> y <span class="u u-az">efectivo</span>. Consideró <b>insignificante</b> el monto.',
    [('¿Qué hizo y qué debió hacer?', '<p>Unas computadoras se usan varios años: son <span class="c-act">activo</span> (equipos de cómputo) y se deprecian. S/&nbsp;35&nbsp;000 no es un monto insignificante; usar la <b>materialidad</b> para mandarlo al gasto es aplicarla mal. (El enunciado dice «debitó efectivo»: al pagar se <b>abona</b> Efectivo.)</p>')],
    asiento([(1, [('Equipos de cómputo', 'Act', 35000, 0), ('Otros gastos', 'Gas', 0, 35000)], 'Por reclasificar la compra de computadoras como activo fijo.')]),
    'El contador actuó mal: aplicó mal la <b>materialidad</b>. Ajuste: cargo a Equipos de cómputo y abono a Otros gastos por S/&nbsp;35&nbsp;000; luego se registra su depreciación.',
    '<p>La utilidad estaba <b>subestimada</b> en S/&nbsp;35&nbsp;000. Después del ajuste, la utilidad baja solo por la depreciación de noviembre y diciembre (el enunciado no da la tasa).</p>', 'ex-pc7-1'))

EJ.append(caso('pc8', 8, 'Viáticos escondidos como entregas a rendir', 2, 't-pc-mide t-pc-casos',
    'El 30/11/17 se convocó a una junta de accionistas de la empresa Goya SAC. El gerente de la empresa se encontraba preocupado de que la poca utilidad del año pueda afectar su estabilidad laboral, por lo que le ordenó al contador que los gastos operativos de viáticos los registre como entregas a rendir cuentas para tener menores gastos y generar mayores utilidades. El monto fue de S/ 90_000.',
    'El gerente, preocupado por <b>su estabilidad laboral</b>, ordena registrar los <span class="u u-ma">gastos de viáticos</span> como <span class="u u-az">entregas a rendir cuentas</span> para <b>tener menores gastos y mayores utilidades</b>. Monto: S/&nbsp;90&nbsp;000.',
    [('¿Qué hizo y qué debió hacer?', '<p>Los viáticos ya se gastaron: son <span class="c-gas">gasto</span>. «Entregas a rendir cuenta» es un <span class="c-act">activo</span> (dinero que alguien todavía debe justificar). Se infló el activo y la utilidad <b>para favorecer al gerente</b>: se incumple la <b>equidad</b> (la información no puede favorecer intereses particulares).</p>')],
    asiento([(1, [('Gasto de viáticos', 'Gas', 90000, 0), ('Entregas a rendir cuenta', 'Act', 0, 90000)], 'Por registrar como gasto los viáticos ya consumidos.')]),
    'El contador actuó mal: incumple la <b>equidad</b> (también devengado). Ajuste: cargo a Gasto de viáticos y abono a Entregas a rendir cuenta por S/&nbsp;90&nbsp;000.',
    '<p>La utilidad estaba <b>sobreestimada</b> en S/&nbsp;90&nbsp;000 y el activo también.</p>', 'ex-pc8-1'))

EJ.append(caso('pc9', 9, 'Un gasto sin comprobante', 1, 't-pc-mide t-pc-casos',
    'El 15/12/17 el contador registró un gasto por mantenimiento por S/ 25_000. Sin embargo, esta operación no tenía comprobante de pago ni sustento alguno.',
    'El contador registró un <span class="u u-ma">gasto por mantenimiento</span> por S/&nbsp;25&nbsp;000, <b>sin comprobante de pago ni sustento alguno</b>.',
    [('¿Qué hizo y qué debió hacer?', '<p>Sin documento no hay forma de verificar que el gasto existió ni su monto: se incumple la <b>objetividad</b>. Mientras no haya sustento, el dinero que salió se controla como una cuenta a cargo de quien lo recibió (entregas a rendir cuenta).</p>')],
    asiento([(1, [('Entregas a rendir cuenta', 'Act', 25000, 0), ('Gasto por mantenimiento', 'Gas', 0, 25000)], 'Por anular el gasto sin sustento hasta que se presente el comprobante.')]),
    'El contador actuó mal: incumple la <b>objetividad</b>. Ajuste: cargo a Entregas a rendir cuenta y abono a Gasto por mantenimiento por S/&nbsp;25&nbsp;000.',
    '<p>La utilidad estaba <b>subestimada</b> en S/&nbsp;25&nbsp;000. Si nunca hubo desembolso, el abono iría contra la cuenta que se usó al registrar (por ejemplo, Cuentas por pagar).</p>', 'ex-pc9-1'))

EJ.append(caso('pc10', 10, 'Plumones «depreciados»', 1, 't-pc-mod t-pc-casos',
    'El 30/11/17 la empresa Aticorp compra plumones al contado por S/ 100. El contador decide registrar las tizas como un activo corriente: «insumos y materiales», y procederá con un procedimiento minucioso a pasar según el uso, poco a poco, el desgaste por depreciación. Se sabe que la universidad posee activos por US$ 350_000_000.',
    'La empresa <span class="u u-az">compra plumones al contado por S/&nbsp;100</span>. El contador los registra como <span class="u u-az">activo corriente</span> y los irá «depreciando» poco a poco. Tiene <b>activos por US$&nbsp;350&nbsp;000&nbsp;000</b>.',
    [('¿Qué hizo y qué debió hacer?', '<p>S/&nbsp;100 frente a US$&nbsp;350 millones de activos es insignificante. Por <b>materialidad</b>, se registra directamente como gasto: el seguimiento minucioso cuesta más de lo que informa. (Además, los suministros no se deprecian: se consumen.)</p>')],
    asiento([(1, [('Gasto por suministros', 'Gas', 100, 0), ('Insumos y materiales', 'Act', 0, 100)], 'Por llevar al gasto los plumones (materialidad).')]),
    'El contador actuó mal: no aplicó la <b>materialidad</b>. Ajuste: cargo a Gasto por suministros y abono a Insumos y materiales por S/&nbsp;100.',
    '<p>La utilidad baja S/&nbsp;100: un efecto sin importancia, que es justamente la idea.</p>', 'ex-pc7-1'))

ERR_S14 = tbl(['Ejercicio', 'El enunciado dice', 'Lo correcto'], [
    ['1', 'S/ 150,0000', 'S/ 150 000 (se asume)'],
    ['5', '«cargando Gasto por IR y debitó a Bancos»', 'Al pagar se abona Bancos (cargar y debitar son lo mismo)'],
    ['7', '«cargó Otros gastos y debitó efectivo»', 'Se abona Efectivo'],
    ['8', '31/11/17', 'Noviembre tiene 30 días: 30/11/17'],
    ['10', '«plumones», luego «tizas»; «la universidad posee activos»', 'Son plumones de la empresa Aticorp; los suministros no se deprecian'],
    ['11 a 18', 'Seminario 1 pre final 2021-1, sin clave de respuestas', 'Resueltos aquí; las preguntas 15 y 17 son discutibles (ver cada una)'],
], k=False)


def sem(id, num, title, d, teo, stem, opts, ok, why, pre, src, post='', exid=None, extra=''):
    btns = goto(exid, 'Ver ejemplos similares →') if exid else ''
    return mcq('ej', id, num, title, d, WC + chip('src', src), teo, btns, stem, opts, ok, why, pre, post, extra, blk='pc')


EJ.append(sem('pc11', 11, 'El hotel que cobra al reservar', 1, 't-pc-reconoce',
    'El hotel La Perla del Cabo reconoce sus ingresos de alquiler de habitaciones en la fecha en que se recibe la reservación. Para la temporada de verano, varios huéspedes hacen reservaciones con anticipación de hasta 8 meses. ¿Qué principio de contabilidad no se está cumpliendo?',
    ['Ninguna respuesta es correcta.', 'Entidad.', 'Costo histórico.', 'Materialidad.', 'Realización.'], 4,
    ['Sí hay una correcta: la e).', 'Los ingresos son del hotel; no se mezclan con los de sus dueños.', 'No se está valorizando un activo.', 'No es un problema de tamaño del monto.', 'El servicio (el alojamiento) se presta meses después: el ingreso todavía no se ha realizado. Al reservar, como mucho hay un anticipo (pasivo).'],
    paso(1, 'Leer el enunciado') + lect('El hotel <span class="u u-ve">reconoce sus ingresos</span> en la fecha en que <b>se recibe la reservación</b>, hasta <b>8 meses antes</b> de la estadía.') + paso(2, 'Idea') + '<p>El ingreso de un hotel se gana cuando el huésped se aloja. Registrarlo al reservar es adelantarlo.</p>',
    'Seminario 1 2021-1 · Preg. 2', exid='ex-pc1-1'))

EJ.append(sem('pc12', 12, 'Cuatro cambios de método en un año', 1, 't-pc-mod',
    'El contador de la empresa AZC SAC decide cambiar constantemente el método de registro de mercadería de periódico a permanente. En lo que va del año ya ha cambiado la manera de registrar la mercadería 4 veces. ¿Qué principio contable está incumpliendo?',
    ['Devengado.', 'Uniformidad o consistencia.', 'Realización.', 'Asociación.', 'Ninguna respuesta es correcta.'], 1,
    ['No es un problema de periodo de un ingreso o gasto.', 'Cambiar de método sin justificación (y cuatro veces) impide comparar: se incumple la uniformidad.', 'No hay un ingreso reconocido antes de tiempo.', 'No se separa un gasto de su ingreso.', 'La b) es correcta.'],
    paso(1, 'Idea') + '<p>Las palabras clave son «cambiar constantemente el método». Eso siempre apunta a uniformidad.</p>',
    'Seminario 1 2021-1 · Preg. 3', post='<p>Esta pregunta se repitió casi igual en el final 2024-1 (preg. 19): <button class="sim-btn" type="button" data-goto="sl-pc-6">ver solucionario →</button></p>', exid='ex-pc4-1'))

EJ.append(sem('pc13', 13, 'Asesoría de dos años pagada al inicio', 2, 't-pc-reconoce t-pc-casos',
    'El dueño de un equipo de fútbol firma un contrato por servicios para recibir asesoría técnica especializada por un periodo de dos años a un valor de S/ 50_000 por los dos años. El contador efectúa el pago y registra la operación como un gasto de S/ 50_000 al momento del desembolso y de la firma del contrato.',
    ['Se debería registrar un «gasto pagado por adelantado» e irse devengando conforme se brinde la asesoría.', 'No ha sido aplicado el principio conservador.', 'Ninguna respuesta es correcta.', 'Esta transacción está correctamente registrada a favor del principio de devengado.', 'El principio afectado es el de uniformidad.'], 0,
    ['El pago cubre dos años de servicio: es un <span class="c-act">activo</span> que se va pasando a gasto mes a mes, conforme se recibe la asesoría (devengado).', 'El problema no es de duda ni de prudencia, sino de periodo.', 'La a) es correcta.', 'Es al revés: mandar todo al gasto el día del pago va <b>contra</b> el devengado.', 'No hay un cambio de método.'],
    paso(1, 'Leer el enunciado') + lect('Asesoría <b>por dos años</b> a S/&nbsp;50&nbsp;000. El contador <span class="u u-az">efectúa el pago</span> y registra <span class="u u-ma">un gasto de S/&nbsp;50&nbsp;000</span> al firmar.') + paso(2, 'Cuánto es gasto de cada año') + M('\\frac{50\\,000}{24\\text{ meses}}\\approx 2\\,083.33\\text{ por mes}') + '<p>Cada mes de asesoría recibida pasa S/&nbsp;2&nbsp;083.33 del activo al gasto.</p>',
    'Seminario 1 2021-1 · Preg. 4', exid='ex-pc5-1'))

EJ.append(sem('pc14', 14, 'Luz de 2020 pagada en 2021', 1, 't-pc-reconoce',
    '¿Qué principio contable de los que se señalan a continuación estamos aplicando al registrar, por ejemplo, un gasto por suministro de energía eléctrica en el año 2020, cuando es pagado en el año 2021?',
    ['Uniformidad.', 'Importancia relativa.', 'Costo histórico.', 'Ninguna respuesta es correcta.', 'Devengado.'], 4,
    ['No se habla de mantener un método.', 'No se habla del tamaño del monto.', 'No se valoriza un activo.', 'La e) es correcta.', 'El gasto se registra cuando se consume la luz (2020), aunque se pague después (2021): eso es devengado.'],
    paso(1, 'Idea') + '<p>Consumo en un año, pago en otro, y se registra en el año del consumo: es la definición de devengado.</p>',
    'Seminario 1 2021-1 · Preg. 5', post='<p>Se repitió en el final 2024-1 (preg. 18): <button class="sim-btn" type="button" data-goto="sl-pc-5">ver solucionario →</button></p>', exid='ex-pc5-1'))

EJ.append(sem('pc15', 15, 'En qué principios se basan los ajustes', 2, 't-pc-reconoce t-pc-base',
    'El proceso de ajuste se basa primordialmente en dos principios contables. Marque la afirmación correcta (solamente marque una opción).',
    ['Realización y Periodo.', 'Asociación y devengado.', 'Asociación y Periodo.', 'Ninguna respuesta es correcta.', 'Materialidad y Devengado.'], 1,
    ['La realización solo trata ingresos; la mayoría de ajustes son de gastos (depreciación, seguros, alquileres).', 'Los ajustes ponen cada ingreso y gasto en su periodo (devengado) y junto al ingreso que ayudan a generar (asociación). Es la mejor opción.', 'Le falta el devengado, que es la base de todos los ajustes.', 'Hay una opción aceptable: la b).', 'La materialidad no es la base de los ajustes.'],
    paso(1, 'Idea') + '<p>Un ajuste existe porque el periodo cerró y hay ingresos o gastos que todavía no están en su periodo. El principio central es el <b>devengado</b>; el que se nombra «vinculado al devengado» en el curso es la <b>asociación</b>.</p>',
    'Seminario 1 2021-1 · Preg. 6', extra='<div class="warn"><b>Pregunta discutible:</b> también se podría decir «devengado y periodo», pero esa pareja no está entre las opciones. Entre las que hay, la b) es la única que incluye el devengado junto con un principio de registro.</div>'))

EJ.append(sem('pc16', 16, 'Compras registradas como gasto para pagar menos impuesto', 2, 't-pc-mide',
    'En el mes de diciembre la empresa REX SAC, dedicada a la comercialización de celulares, realizó compras de celulares por S/ 500_000. Debido a que había sido una compra importante, el gerente general solicitó al gerente financiero que registrara dichas compras del último mes del año como gasto de empresa, porque esto permitiría aumentar el gasto operativo y disminuir las utilidades antes del impuesto a la renta.',
    ['El registro a gasto es incorrecto de acuerdo con el principio de equidad.', 'El registro solicitado es correcto de acuerdo con el principio de materialidad.', 'El registro solicitado es correcto de acuerdo con el principio de exposición.', 'El registro a gasto sería correcto de acuerdo con el principio de devengado.', 'Ninguna respuesta es correcta.'], 0,
    ['Se quiere bajar la utilidad <b>para pagar menos impuesto</b>: la información favorecería a la empresa frente al Estado. Eso va contra la equidad.', 'S/&nbsp;500&nbsp;000 de mercadería no es insignificante, y la materialidad no autoriza a cambiar la naturaleza de una cuenta.', 'Exposición (revelación) trata de mostrar información suficiente, no de convertir compras en gastos.', 'Por devengado (y asociación), el costo de los celulares es gasto cuando se venden, como costo de ventas, no al comprarlos como gasto operativo.', 'La a) es correcta.'],
    paso(1, 'Leer el enunciado') + lect('Compras de <span class="u u-az">celulares (mercadería)</span> por S/&nbsp;500&nbsp;000. El gerente pide registrarlas <span class="u u-ma">como gasto</span> para <b>disminuir las utilidades antes del impuesto a la renta</b>.') + paso(2, 'Idea') + '<p>La mercadería comprada y no vendida es inventario. El motivo que da el caso (pagar menos impuesto) es la pista de <b>equidad</b>.</p>',
    'Seminario 1 2021-1 · Preg. 10', exid='ex-pc8-1'))

EJ.append(sem('pc17', 17, 'Sobregiros escondidos en Efectivo', 3, 't-pc-mide t-pc-mod',
    'El contador de la empresa Maquillaje SAC decidió no reflejar en su estado de situación financiera los sobregiros bancarios como un pasivo sino presentarlos netos en la cuenta efectivo. El motivo fue que el monto era muy significativo y no quería que alguno de los socios mostrara su inconformidad por el descuido y le hiciese pagar los intereses generados.',
    ['El contador procedió en contra del principio de objetividad.', 'El contador aplicó correctamente el principio de prudencia.', 'El contador aplicó correctamente el principio de realización.', 'El contador procedió en contra del principio de equidad.', 'Ninguna respuesta es correcta.'], 3,
    ['El sobregiro sí tiene sustento (el estado de cuenta del banco); el problema no es la falta de documento, sino cómo y por qué se presenta.', 'Esconder una deuda es lo contrario de la prudencia: subestima el pasivo.', 'No se reconoce ningún ingreso.', 'El contador presenta la información de forma que lo favorece a él (para que no le cobren los intereses): va contra la equidad.', 'La d) es la mejor opción.'],
    paso(1, 'Leer el enunciado') + lect('Los <span class="u u-na">sobregiros bancarios</span> (pasivo) se presentan <span class="u u-az">netos en Efectivo</span>. El monto era <b>muy significativo</b> y el contador <b>no quería que le hicieran pagar los intereses</b>.') + paso(2, 'Idea') + '<p>Hay dos fallas: se oculta un pasivo importante (revelación suficiente) y se hace para proteger un interés particular (equidad). Entre las opciones solo aparece la equidad.</p>',
    'Seminario 1 2021-1 · Preg. 13', extra='<div class="warn"><b>Pregunta discutible:</b> el principio más directamente afectado es la <b>revelación suficiente (exposición)</b>, que no está entre las opciones. Por eso se elige la equidad, que también se incumple.</div>'))

EJ.append(sem('pc18', 18, 'Depósito por un concierto del próximo año', 2, 't-pc-reconoce t-pc-casos',
    'La empresa Conciertos Perú realiza el depósito de S/ 420_000 a la empresa que representa a BTS, grupo coreano de K-pop, para que realicen un concierto en Lima el próximo año. El contador de la representante registra el depósito como ingreso por ventas este año. Marque la afirmación correcta.',
    ['Se debe hacer un ajuste de la siguiente manera: debitar ventas brutas por S/ 420_000 y abonar anticipo de clientes por S/ 420_000. Por el principio contable de realización.', 'Se debe hacer un ajuste de la siguiente manera: cargar ventas diferidas por S/ 420_000 y acreditar ventas brutas por S/ 420_000. Siguiendo el principio conservador o prudencial.', 'El contador hizo un mal registro de la transacción por el principio contable de entidad mercantil.', 'El contador registró adecuadamente la operación por el principio de devengado.', 'Ninguna respuesta es correcta.'], 0,
    ['El concierto es el próximo año: el ingreso no se ha realizado. El ajuste quita la venta (cargo a Ventas) y deja la deuda de prestar el servicio (abono a Anticipo de clientes).', 'Es el asiento al revés: así se reconocería más venta, no menos.', 'El dinero sí es de la representante; no se mezcla con el de sus dueños.', 'Por devengado, el ingreso va en el año del concierto, no en el del cobro.', 'La a) es correcta.'],
    paso(1, 'Leer el enunciado') + lect('Se recibe un <span class="u u-az">depósito de S/&nbsp;420&nbsp;000</span> para un concierto <b>el próximo año</b>. El contador lo registra como <span class="u u-ve">ingreso por ventas</span> este año.') + paso(2, 'Asiento de ajuste') + asiento([(1, [('Ventas brutas', 'Ing', 420000, 0), ('Anticipo de clientes', 'Pas', 0, 420000)], 'Por reclasificar el cobro adelantado como pasivo (realización).')]),
    'Seminario 1 2021-1 · Preg. 14', exid='ex-pc1-1'))

EJERCICIOS = legend() + DIFLEG + '''
  <div class="box"><p>Primero, los 10 casos del ejercicio de PCGA de la semana 14 (de un ciclo anterior: «evalúe si el contador registró bien; si no, haga el ajuste e identifique los principios»). Después, las 8 preguntas de PCGA del Seminario 1 pre final 2021-1. Ninguno trae solucionario: las soluciones son de esta página.</p></div>
  <div class="box"><h3>Errores encontrados en el material</h3>''' + ERR_S14 + '''</div>
  <div class="jump" aria-label="Ir al ejercicio">''' + ''.join(f'<button class="warnc" data-go="pc{i}">{i}</button>' for i in range(1, 19)) + '</div>\n' + ''.join(EJ)

# ---------------------------------------------------------------- EJEMPLOS
def ex(id, num, title, d, teo, enun, sol, resp, back, backlabel, kind='ex'):
    return article(kind, id, head(num, title, d, '', teo, goto(back, backlabel)), enun, sol, resp)


EXT = [
    ex('ex-t-pc-marco', 'T1', '¿Qué grupo de principios?', 1, 't-pc-marco', 'Para cada error, di qué pregunta responde el principio incumplido: ¿de quién?, ¿cuándo?, ¿con qué valor o sustento?, ¿qué criterio? (a) Se registra un gasto sin factura. (b) Se registra en enero la luz de diciembre. (c) El dueño paga su auto personal con dinero de la empresa y se registra como activo de la empresa.',
       paso(1, 'Clasificar cada error') + '<ul><li>(a) Falta el documento: «¿con qué sustento?» → <b>objetividad</b>.</li><li>(b) Periodo equivocado: «¿cuándo?» → <b>devengado</b>.</li><li>(c) El bien no es de la empresa: «¿de quién?» → <b>ente</b>.</li></ul>',
       '(a) objetividad · (b) devengado · (c) ente.', 't-pc-marco', 'Ver la teoría ↑', 'ext'),
    ex('ex-t-pc-base', 'T2', 'Empresa en marcha y costo histórico', 1, 't-pc-base', 'Una empresa compró un local en S/ 400_000 hace cinco años. Un tasador dice que, si la empresa cerrara mañana y tuviera que rematarlo, solo recibiría S/ 250_000. La empresa no piensa cerrar. ¿Se debe bajar el local a S/ 250_000?',
       paso(1, 'Qué supuesto aplica') + '<p>La empresa no piensa cerrar: por <b>empresa en marcha</b>, el valor de remate no interesa. El local se sigue mostrando a su <b>costo histórico</b> menos la depreciación acumulada.</p>',
       'No. Se mantiene al costo histórico menos la depreciación (empresa en marcha).', 't-pc-base', 'Ver la teoría ↑', 'ext'),
    ex('ex-t-pc-reconoce', 'T3', 'Devengado y realización en un mismo caso', 2, 't-pc-reconoce', 'En diciembre, una consultora termina y entrega un estudio por S/ 30_000; el cliente pagará en febrero. En la misma fecha, otro cliente le adelanta S/ 12_000 por un estudio que se hará en marzo. ¿Cuánto ingreso de diciembre se registra?',
       paso(1, 'Primer estudio') + '<p>Se entregó: el ingreso se realizó. Que se cobre en febrero no importa (devengado): <span class="c-ing">S/&nbsp;30&nbsp;000 de ingreso</span> contra cuentas por cobrar.</p>' + paso(2, 'Segundo estudio') + '<p>No se ha hecho: el ingreso no se realizó. Los S/&nbsp;12&nbsp;000 son <span class="c-pas">anticipo de clientes</span> (pasivo).</p>',
       'S/ 30 000 de ingreso; los S/ 12 000 van como anticipo de clientes.', 't-pc-reconoce', 'Ver la teoría ↑', 'ext'),
    ex('ex-t-pc-mide', 'T4', '¿Objetividad o equidad?', 2, 't-pc-mide', 'Caso A: un gasto de S/ 4_000 de movilidad no tiene ningún recibo. Caso B: el gerente pide no registrar S/ 4_000 de multas para que su bono, que depende de la utilidad, sea mayor. ¿Qué principio se incumple en cada caso?',
       paso(1, 'Buscar la pista') + '<p>A: falta el <b>documento</b> → objetividad. B: hay un <b>interés particular</b> (el bono) → equidad (además, devengado, porque la multa es gasto del periodo).</p>',
       'A: objetividad · B: equidad.', 't-pc-mide', 'Ver la teoría ↑', 'ext'),
    ex('ex-t-pc-mod', 'T5', 'Prudencia y materialidad', 2, 't-pc-mod', 'Al cierre, un cliente que debe S/ 18_000 entró en quiebra y es muy probable que no pague. Además, se compró una engrapadora de S/ 25 en una empresa con ventas de S/ 9 millones. ¿Qué se hace con cada uno?',
       paso(1, 'El cliente en quiebra') + '<p>La pérdida es <b>probable y medible</b>: por <b>conservadurismo</b> se registra la estimación de cobranza dudosa (<span class="c-gas">gasto</span> contra una cuenta <span class="c-act">Act-</span>).</p>' + asiento([(1, [('Gasto por cobranza dudosa', 'Gas', 18000, 0), ('Estimación de cobranza dudosa', 'Act-', 0, 18000)], 'Por la estimación de la cuenta del cliente en quiebra.')]) + paso(2, 'La engrapadora') + '<p>Dura años, pero S/&nbsp;25 es insignificante: por <b>materialidad</b> va directo a gasto.</p>',
       'Se registra la estimación de S/ 18 000 (conservadurismo); la engrapadora va a gasto (materialidad).', 't-pc-mod', 'Ver la teoría ↑', 'ext'),
    ex('ex-t-pc-pares', 'T6', 'Una alternativa trampa', 2, 't-pc-pares', '¿Es verdadera o falsa? «El principio conservador establece que los ingresos y gastos deben reconocerse independientemente de que hayan sido cobrados o pagados.»',
       paso(1, 'Comparar con las definiciones') + '<p>Esa es la definición del <b>devengado</b>. El conservadurismo dice otra cosa: ante la duda, no sobreestimar activos ni ingresos. Es la trampa típica: nombre de un principio con la definición de otro (final 2023-2, preg. 9).</p>',
       'Falsa: describe el devengado, no el conservadurismo.', 't-pc-pares', 'Ver la teoría ↑', 'ext'),
    ex('ex-t-pc-casos', 'T7', 'Cómo cambia la utilidad si no se ajusta', 2, 't-pc-casos', 'Al 31 de diciembre no se registraron: (1) S/ 3_000 de intereses ganados y no cobrados; (2) S/ 5_000 de sueldos de diciembre que se pagan en enero; (3) S/ 2_000 de depreciación. La utilidad sin ajustes es S/ 40_000. ¿Cuál es la utilidad correcta y qué principio se incumplió?',
       paso(1, 'Efecto de cada omisión') + '<ul><li>(1) Falta un <span class="c-ing">ingreso</span>: la utilidad sube 3&nbsp;000.</li><li>(2) Falta un <span class="c-gas">gasto</span>: la utilidad baja 5&nbsp;000.</li><li>(3) Falta un <span class="c-gas">gasto</span>: la utilidad baja 2&nbsp;000.</li></ul>' + M('40\\,000+3\\,000-5\\,000-2\\,000=\\am{36\\,000}') + '<p>Sin ajustes, la utilidad estaba <b>sobreestimada</b> en S/&nbsp;4&nbsp;000. Se incumplió el <b>devengado</b> (y el periodo).</p>',
       'S/ 36 000; estaba sobreestimada en S/ 4 000 (devengado).', 't-pc-casos', 'Ver la teoría ↑', 'ext'),
]


def exp(id, num, title, d, teo, enun, sol, resp, n):
    return ex(id, num, title, d, teo, enun, sol, resp, f'pc{n}', f'Parecido al ejercicio {n} ↑')


EXP = [
    exp('ex-pc1-1', '1.1', 'Venta entregada que se registra al cobrar', 2, 't-pc-reconoce t-pc-casos', 'El 15/12/26 una empresa entrega mercadería vendida a crédito por S/ 48_000 (cobro en marzo de 2027). El contador no registra la venta «hasta que se cobre». ¿Qué principios se incumplen, cuál es el ajuste al 31/12/26 y cómo cambia la utilidad?',
        paso(1, 'Qué falló') + '<p>Se entregó la mercadería: el ingreso está <b>realizado</b>, y por <b>devengado</b> va en 2026 aunque se cobre en 2027.</p>' + paso(2, 'Ajuste') + asiento([(1, [('Cuentas por cobrar comerciales', 'Act', 48000, 0), ('Ventas', 'Ing', 0, 48000)], 'Por la venta al crédito entregada el 15/12/26.')]) + paso(3, 'Efecto') + '<p>La utilidad de 2026 estaba subestimada en S/&nbsp;48&nbsp;000 (con sistema periódico, el costo de esa mercadería ya está en el costo de ventas, porque no está en el inventario final).</p>',
        'Realización y devengado. Ajuste: Cuentas por cobrar comerciales a Ventas, S/ 48 000. La utilidad sube S/ 48 000.', 1),
    exp('ex-pc2-1', '2.1', 'Un terreno que «se revalúa»', 1, 't-pc-mide', 'Un terreno costó S/ 200_000. Un vecino vendió uno parecido en S/ 260_000 y el contador registra la diferencia como ingreso. ¿Qué principio se incumple y cuál es el ajuste?',
        paso(1, 'Qué falló') + '<p>El terreno no se vendió: la ganancia no está realizada y, por <b>costo histórico</b>, sigue a S/&nbsp;200&nbsp;000.</p>' + paso(2, 'Ajuste') + asiento([(1, [('Ingreso por revaluación', 'Ing', 60000, 0), ('Terrenos', 'Act', 0, 60000)], 'Por revertir la revaluación del terreno.')]),
        'Costo histórico. Ajuste: Ingreso por revaluación a Terrenos, S/ 60 000; la utilidad baja S/ 60 000.', 2),
    exp('ex-pc3-1', '3.1', 'El colegio de los hijos del dueño', 1, 't-pc-base', 'La empresa pagó S/ 6_000 de pensiones del colegio de los hijos del dueño y lo registró como gasto de capacitación. Ajuste y efecto en la utilidad.',
        paso(1, 'Qué falló') + '<p>Es un gasto personal del dueño: principio de <b>ente</b>. Para la empresa es una cuenta por cobrar al accionista.</p>' + paso(2, 'Ajuste') + asiento([(1, [('Cuentas por cobrar a accionistas', 'Act', 6000, 0), ('Gasto de capacitación', 'Gas', 0, 6000)], 'Por reclasificar el pago personal del dueño.')]),
        'Ente. Ajuste: Cuentas por cobrar a accionistas a Gasto de capacitación, S/ 6 000; la utilidad sube S/ 6 000.', 3),
    exp('ex-pc4-1', '4.1', 'Cambio de método justificado', 2, 't-pc-mod', 'Una empresa usó línea recta por cinco años. Ahora compra máquinas que se desgastan según las horas de uso y decide usar el método de unidades producidas, explicándolo en las notas. ¿Incumple la uniformidad?',
        paso(1, 'Qué dice la uniformidad') + '<p>Pide no cambiar <b>sin motivo</b>. Aquí hay una razón (el desgaste depende del uso) y el cambio se <b>revela</b> en notas. Es un cambio permitido.</p>',
        'No la incumple: es un cambio justificado y revelado.', 4),
    exp('ex-pc5-1', '5.1', 'Seguro de dos años como gasto', 2, 't-pc-reconoce t-pc-casos', 'El 01/10/26 se paga un seguro de 24 meses por S/ 9_600 y se registra todo como gasto. ¿Cuál es el ajuste al 31/12/26?',
        paso(1, 'Cuánto es gasto de 2026') + M('\\frac{9\\,600}{24}=400\\text{ por mes}\\qquad 400\\times3=\\ma{1\\,200}') + '<p>El resto, 9&nbsp;600 − 1&nbsp;200 = 8&nbsp;400, todavía no se consume: es <span class="c-act">seguro pagado por adelantado</span>.</p>' + paso(2, 'Ajuste') + asiento([(1, [('Seguros pagados por adelantado', 'Act', 8400, 0), ('Gasto por seguros', 'Gas', 0, 8400)], 'Por los 21 meses de seguro que aún no se consumen (devengado).')]),
        'Seguros pagados por adelantado a Gasto por seguros, S/ 8 400. La utilidad sube S/ 8 400 (devengado).', 5),
    exp('ex-pc6-1', '6.1', 'Un juicio que se espera perder', 2, 't-pc-mod t-pc-casos', 'Los abogados dicen que es muy probable perder un juicio laboral y estiman pagar S/ 30_000. El contador no registra nada «hasta que haya sentencia». ¿Actuó bien?',
        paso(1, 'Qué falló') + '<p>La pérdida es <b>probable y se puede estimar</b>: por <b>conservadurismo</b> se registra ahora (provisión).</p>' + paso(2, 'Ajuste') + asiento([(1, [('Gasto por provisión de litigios', 'Gas', 30000, 0), ('Provisión para litigios', 'Pas', 0, 30000)], 'Por la pérdida probable del juicio laboral.')]),
        'Actuó mal (conservadurismo). Se provisiona S/ 30 000; la utilidad baja S/ 30 000.', 6),
    exp('ex-pc7-1', '7.1', '¿Activo o gasto?', 1, 't-pc-mod', 'Una empresa con activos por S/ 50 millones compra: (a) un tacho de basura de S/ 40; (b) un servidor de S/ 28_000. ¿Cómo registra cada uno?',
        paso(1, 'Aplicar materialidad') + '<p>(a) Insignificante: <span class="c-gas">gasto</span>. (b) Importante y dura varios años: <span class="c-act">activo</span> (equipo de cómputo) que se deprecia.</p>',
        '(a) gasto; (b) activo fijo que se deprecia (materialidad).', 7),
    exp('ex-pc8-1', '8.1', 'La utilidad inflada para el banco', 2, 't-pc-mide t-pc-casos', 'Para conseguir un préstamo, el gerente pide no registrar la depreciación del año (S/ 15_000). ¿Qué principios se incumplen y cuál es el ajuste?',
        paso(1, 'Qué falló') + '<p>Se busca favorecer a la empresa frente al banco: <b>equidad</b>. Y la depreciación es gasto del periodo: <b>devengado</b>.</p>' + paso(2, 'Ajuste') + asiento([(1, [('Gasto por depreciación', 'Gas', 15000, 0), ('Depreciación acumulada', 'Act-', 0, 15000)], 'Por la depreciación del año.')]),
        'Equidad y devengado. Ajuste: Gasto por depreciación a Depreciación acumulada, S/ 15 000; la utilidad baja S/ 15 000.', 8),
    exp('ex-pc9-1', '9.1', 'La factura que llegó después', 1, 't-pc-mide', 'Se registró un gasto de S/ 1_800 con solo una nota a mano. En enero llega la factura del proveedor por S/ 1_800 con fecha de diciembre. ¿Qué principio se cumple ahora?',
        paso(1, 'Idea') + '<p>Con la factura, el gasto tiene <b>sustento verificable</b>: se cumple la objetividad. Como es de diciembre, va en diciembre (devengado).</p>',
        'Objetividad (y devengado): el gasto queda en diciembre con su factura.', 9),
]

EJEMPLOS = legend() + DIFLEG + '''
  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después, ejemplos parecidos a los ejercicios (por ejemplo, 5.1 se parece al ejercicio 5), con su ajuste y su efecto en la utilidad.</p></div>
  <div class="jump" aria-label="Ir a los ejemplos"><button data-go="grp-pcga-teo">Teoría</button>''' + ''.join(f'<button data-go="ex-pc{i}-1">{i}</button>' for i in range(1, 10)) + '''</div>
  <h2 class="ex-group" id="grp-pcga-teo">Ejemplos de la teoría</h2>''' + ''.join(EXT) + '''
  <h2 class="ex-group" id="grp-pcga-ej">Ejemplos parecidos a los ejercicios</h2>''' + ''.join(EXP)

# ---------------------------------------------------------------- SOLUCIONARIOS
NOSOL = chip('warnc', 'Sin solucionario oficial')


def sl(id, num, title, d, teo, src, stem, opts, ok, why, pre='', post='', extra='', chips=None, sim=None):
    btns = goto(sim, 'Parecido a un ejercicio →') if sim else ''
    return mcq('sl', id, num, title, d, chip('src', src) + (chips if chips is not None else NOSOL), teo, btns, stem, opts, ok, why, pre, post, extra, blk='pc')


SL = [
    sl('sl-pc-1', 1, 'Equidad, realización y devengado', 2, 't-pc-mide t-pc-reconoce', 'EF 2025-1 · Preg. 16', 'Marque la alternativa correcta.',
       ['El principio de contabilidad referido a la equidad se asegura que la información contable no se elabore con la finalidad de favorecer determinados intereses particulares.', 'El principio de realización implica que en situaciones específicas un ingreso se puede reconocer aun cuando no se haya transferido el conjunto de beneficios y riesgos asociados al bien o servicio.', 'El principio de contabilidad referido al devengado implica que un ingreso debe reconocerse o registrarse en el ejercicio en el que se genera, independientemente de que se haya cobrado o no. Asimismo, para el caso de un gasto, este debe ser reconocido o registrado en el periodo en el que se incurre en él, independientemente de que se haya pagado o no.', 'Las alternativas a y c son correctas.', 'Ninguna de las alternativas es correcta.'], 3,
       ['Es la definición de equidad: verdadera (pero no es la única verdadera).', 'Falsa: la realización exige justamente que se hayan transferido los riesgos y beneficios (bien entregado o servicio prestado).', 'Es la definición de devengado: verdadera (pero no es la única).', 'a) y c) son verdaderas a la vez: esta es la respuesta.', 'Hay alternativas correctas.'],
       paso(1, 'Idea') + '<p>Cuando a) y c) son verdaderas y existe «a y c son correctas», hay que marcar esa. Con puntos en contra, marcar solo a) o solo c) resta.</p>'),
    sl('sl-pc-2', 2, 'La máquina que «vale menos»', 2, 't-pc-mide t-pc-mod', 'EF 2025-0 · Preg. 13', 'El contador de la empresa «Perú al Mundial SAC» se enteró de que una máquina que adquirieron por S/ 65_000 ahora tiene un valor menor en el mercado. Un proveedor vende una máquina similar, pero no igual, a S/ 45_000. Marque la alternativa correcta.',
       ['El contador, aplicando el principio conservador y tratando de mostrar y reflejar la información más realista, realiza el siguiente asiento: carga la cuenta Pérdida de maquinaria por S/ 20_000 y abona la cuenta Maquinaria por S/ 20_000.', 'El contador, aplicando el principio de costo histórico, no realiza ningún registro adicional.', 'El contador, aplicando el principio de entidad, realiza un ajuste al valor de la maquinaria.', 'El contador aplica el principio de costo histórico y realiza el ajuste de la maquinaria aumentándole el valor a S/ 65_000.'], 1,
       ['El precio de una máquina <b>parecida pero no igual</b> no es evidencia objetiva del valor de la propia: no justifica una pérdida.', 'La máquina se mantiene a su costo histórico (menos su depreciación); no se registra nada.', 'El principio de ente no tiene que ver con el valor de un activo.', 'La máquina ya está registrada a S/&nbsp;65&nbsp;000: no hay nada que «aumentar».'],
       paso(1, 'Leer el enunciado') + lect('Máquina <span class="u u-az">adquirida por S/&nbsp;65&nbsp;000</span>. Un proveedor vende una <b>similar, pero no igual</b>, a S/&nbsp;45&nbsp;000.') + paso(2, 'Idea') + '<p>Por costo histórico, el activo queda a lo que costó. La prudencia exigiría una pérdida solo con evidencia fiable de que la propia máquina perdió valor, y una máquina distinta no lo es.</p>'),
    sl('sl-pc-3', 3, 'Adelantos de un viaje de estudios', 1, 't-pc-reconoce', 'EF 2025-0 · Preg. 14', 'Tramp Travel es una agencia de viajes que promueve el programa Work and Travel. Esta empresa recibe de los estudiantes un adelanto de US$ 3_500, meses antes de realizar el viaje. Marque la opción que identifique el PCGA para el caso presentado.',
       ['El contador, aplicando el principio de objetividad, debería registrar el ingreso como venta bruta.', 'El contador, aplicando el principio de asociación, debería registrar el ingreso del dinero como venta bruta.', 'El contador, aplicando el principio de realización, debería registrar el adelanto como anticipo de clientes y, una vez que los estudiantes viajen, registrarlo como un ingreso por ventas.', 'El contador, aplicando el principio conservador, debería provisionar un gasto para posibles quejas de sus clientes.'], 2,
       ['Tener un recibo del cobro no convierte el cobro en venta: el servicio no se ha prestado.', 'La asociación junta gastos con ingresos; no adelanta ingresos.', 'Correcto: hasta que el servicio se presta, el adelanto es pasivo (anticipo de clientes).', 'No hay ninguna queja probable que provisionar.'],
       paso(1, 'Idea') + '<p>Adelanto recibido antes de prestar el servicio = pasivo. El ingreso se reconoce al realizarse (el viaje).</p>', sim='pc18'),
    sl('sl-pc-4', 4, 'Riesgos y beneficios transferidos', 1, 't-pc-reconoce', 'EF 2024-1 · Preg. 11', 'Una venta debe ser reconocida como ingreso siempre que en la transacción el bien se haya entregado o el servicio se haya prestado. En consecuencia, se debe dar de alta a un ingreso si es que los beneficios y los riesgos asociados a ese bien o servicio han sido transferidos hacia la otra parte. La aseveración anterior se construye sobre la base del siguiente principio contable:',
       ['Principio de devengado.', 'Principio de empresa en marcha.', 'Principio de asociación.', 'Principio de realización.'], 3,
       ['El devengado ubica ingresos y gastos en su periodo, pero el criterio «bien entregado, riesgos transferidos» es el de la realización.', 'Empresa en marcha trata de la continuidad del negocio.', 'Asociación junta gastos con ingresos.', 'Es la definición de realización.'],
       paso(1, 'Idea') + '<p>«Bien entregado», «servicio prestado», «riesgos y beneficios transferidos»: son las palabras de la <b>realización</b>.</p>'),
    sl('sl-pc-5', 5, 'Luz de 2023 pagada en 2024', 1, 't-pc-reconoce', 'EF 2024-1 · Preg. 18', '¿Qué principio contable de los que se señalan en las opciones se está aplicando al registrar un gasto por suministro de energía eléctrica en el año 2023, cuando es pagado en el año 2024?',
       ['Importancia relativa.', 'Uniformidad.', 'Devengado.', 'Ninguna alternativa es correcta.'], 2,
       ['No se trata del tamaño del monto.', 'No se trata de mantener un método.', 'El gasto va en el año del consumo, aunque se pague después.', 'La c) es correcta.'],
       paso(1, 'Idea') + '<p>Es la misma pregunta del Seminario 1 (ejercicio 14).</p>', sim='pc14'),
    sl('sl-pc-6', 6, 'Cuatro cambios de método', 1, 't-pc-mod', 'EF 2024-1 · Preg. 19', 'El contador de la empresa PLANETAS S.A.C. decide cambiar constantemente el método de registro de mercadería de periódico a permanente. En lo que va del año ya ha cambiado la manera de registrar la mercadería 4 veces. ¿Qué principio contable está incumpliendo?',
       ['Uniformidad o consistencia.', 'Realización.', 'Asociación.', 'Devengado.'], 0,
       ['Cambiar de método sin justificación impide comparar: uniformidad.', 'No hay un ingreso adelantado.', 'No se separa un gasto de su ingreso.', 'No es un problema de periodo.'],
       paso(1, 'Idea') + '<p>Es la misma pregunta del Seminario 1 (ejercicio 12).</p>', sim='pc12'),
    sl('sl-pc-7', 7, 'Definiciones cruzadas', 2, 't-pc-pares t-pc-marco', 'EF 2023-2 · Preg. 9', 'Marque la afirmación correcta:',
       ['Los Principios de Contabilidad Generalmente Aceptados son normas específicas para determinadas cuentas del activo, pasivo, patrimonio, ingresos y gastos.', 'El principio conservador se refiere a que los ingresos y gastos deben ser reconocidos independientemente de que hayan sido cobrados o pagados.', 'El principio de realización considera entre una de sus implicancias reconocer el ingreso cuando la operación de intercambio se ha efectuado.', 'Ninguna de las anteriores es correcta.'], 2,
       ['Los PCGA son reglas generales para todos los estados financieros, no normas para cuentas específicas.', 'Trampa: esa es la definición del devengado.', 'Es una de las dos condiciones de la realización (proceso terminado y operación de intercambio efectuada).', 'La c) es correcta.'],
       paso(1, 'Idea') + '<p>Compara cada alternativa con la definición del curso. La b) pone el nombre de un principio con la definición de otro.</p>'),
    sl('sl-pc-8', 8, 'Detalle vs. utilidad de la información', 1, 't-pc-mod', 'EF 2023-2 · Preg. 16', 'El principio de contabilidad que se refiere al equilibrio que debe existir entre el detalle y la multiplicidad de los datos, con los requisitos de utilidad y finalidad de la información es:',
       ['Principio de Equidad.', 'Principio de Materialidad o Importancia relativa.', 'Principio de Objetividad.', 'Principio Conservador o de Prudencia.'], 1,
       ['La equidad trata de no favorecer intereses.', 'Es, palabra por palabra, la definición de materialidad del curso.', 'La objetividad trata del sustento documentario.', 'La prudencia trata de la duda en la medición.'],
       paso(1, 'Idea') + '<p>«Equilibrio entre el detalle y la utilidad» = materialidad.</p>'),
]

SOLUCIONARIOS = legend() + '''
  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de PCGA de exámenes finales (EF) de ciclos anteriores, resueltas paso a paso. Ninguno de estos exámenes trae solucionario oficial: las respuestas son de esta página y se explica por qué cada alternativa incorrecta no lo es.</p>''' + DIFLEG + '''</div>
  <div class="box"><h3>PCGA en los finales de 2026</h3><p>Las preguntas de PCGA de los finales más recientes están resueltas dentro de su examen completo, en el tema «Repaso del examen final»:</p><p><button class="sim-btn" type="button" data-goto="sl-fin-7">EF 2026-1 · Preg. 7: devengado vs. realización →</button> <button class="sim-btn" type="button" data-goto="sl-fin-8">Preg. 8: empresa en marcha y costo histórico →</button> <button class="sim-btn" type="button" data-goto="sl-fin-9">Preg. 9: conservadurismo →</button> <button class="sim-btn" type="button" data-goto="sl-fin-10">Preg. 10: gasto acumulado omitido →</button> <button class="sim-btn" type="button" data-goto="sl-fin-20">EF 2026-0 · Preg. 4: devengado y realización →</button></p></div>
  <div class="jump" aria-label="Ir al problema"><button class="jump-g" data-go="grp-pcga-g25">Ciclo 2025</button><button class="jump-g" data-go="grp-pcga-g24">Ciclos 2024 y 2023</button>''' + ''.join(f'<button data-go="sl-pc-{i}">{i}</button>' for i in range(1, 9)) + '''</div>
  <h2 class="ex-group" id="grp-pcga-g25">Ciclo 2025 (finales 2025-1 y 2025-0)</h2>''' + ''.join(SL[:3]) + '''
  <h2 class="ex-group" id="grp-pcga-g24">Ciclos 2024 y 2023 (finales 2024-1 y 2023-2)</h2>''' + ''.join(SL[3:])

# ---------------------------------------------------------------- INTERACTIVO
INTERACTIVO = legend() + '''
  <div class="box"><h3>Para practicar</h3><p>Cada vez sale un caso distinto. Elige el principio y lee la explicación: dice por qué es ese y no el que se le parece.</p></div>
  <section class="iw" data-iw="pc-quiz" id="iw-pc-quiz">
    <h2 class="t-mo">1. ¿Qué principio aplica o se incumple?</h2>
    <p class="iw-lead">Más de 30 casos cortos, como los del final. Las alternativas incluyen siempre el principio con el que más se confunde.</p>
    <div class="iw-body"></div>
  </section>
  <section class="iw" data-iw="pc-utilidad" id="iw-pc-utilidad">
    <h2 class="t-ma">2. ¿Cómo cambia la utilidad si no se aplica?</h2>
    <p class="iw-lead">Se omitió un ajuste o se registró algo mal. Decide si la utilidad quedó sobreestimada o subestimada y en cuánto; los montos cambian cada vez.</p>
    <div class="iw-body"></div>
  </section>
'''

PANELS = {'teoria': TEORIA, 'ejercicios': EJERCICIOS, 'ejemplos': EJEMPLOS, 'solucionarios': SOLUCIONARIOS, 'interactivo': INTERACTIVO}
COUNT = len(EJ)
