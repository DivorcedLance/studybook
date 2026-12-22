"""Tema 2: Repaso del examen final. Abreviatura de ids: fin."""
from lib import *

T = 'final'

# ---------------------------------------------------------------- TEORÍA
MAPA = tbl(['Bloque', 'EF 2026-1', 'EF 2026-0 (verano)', 'EF 2025-1'], [
    ['Costos de producción, CIF y CVU', '6 (preg. 1 a 6)', '4 (preg. 1, 12, 13, 14)', '4 (preg. 2, 4, 5, 7)'],
    ['PCGA y ajustes', '4 (preg. 7 a 10)', '1 (preg. 4)', '2 (preg. 9, 16)'],
    ['Análisis financiero (ratios)', '3 (preg. 11 a 13)', '4 (preg. 2, 3, 15, 16)', '4 (preg. 11 a 14)'],
    ['Cierre, dividendos, reserva legal y patrimonio', '3 (preg. 14 a 16)', '6 (preg. 5 a 8, 10, 11)', '2 (preg. 1, 15)'],
    ['Costo de ventas, activo fijo, cobranza dudosa, EFE', '—', '1 (preg. 9)', '4 (preg. 3, 6, 8, 10)'],
    ['Formato', '16 preguntas de 4 alternativas · 1.25 por correcta · <b>−0.25 por incorrecta</b> · 120 min', '16 preguntas de 5 alternativas · 1.25 por correcta · sin puntos en contra · 120 min', '16 preguntas de 5 alternativas · 1.25 · <b>−0.25</b>'],
], k=True)

TEORIA = legend('En las preguntas de cálculo, «Leer el enunciado» marca con color cada dato y el elemento al que pertenece.') + '''
  <!-- video:final -->
  <div class="box" id="t-fin-mapa">
    <h2 class="t-mo">1. Qué entra en el examen final</h2>
    <p>El final es <b>todo de opción múltiple</b> (16 preguntas, 20 puntos, 120 minutos, con calculadora financiera y un anexo de fórmulas de ratios y CVU). Cubre la segunda mitad del curso: costos y CVU, PCGA, análisis financiero y cierre, pero puede volver a preguntar ajustes, costo de ventas o patrimonio.</p>
    ''' + MAPA + steps(['Repasa primero los bloques que siempre salen: <b>costos y CVU</b>, <b>ratios</b> y <b>cierre</b> (en 2026-1 fueron 12 de 16 preguntas).', 'Luego PCGA: son preguntas cortas y seguras si distingues los pares que se confunden.', 'Practica con los finales completos de la pestaña Solucionarios y con el simulacro de la pestaña Interactivo.']) + plan([
        '<b>Qué se repite</b>: punto de equilibrio y utilidad meta (con y sin impuesto), costo primo y de conversión, despejar inventarios de productos en proceso, CIF sub o sobreaplicado, comparar dos empresas con ratios (liquidez, endeudamiento, rentabilidad, rotación), el asiento de cierre del resultado del ejercicio, qué cuentas quedan abiertas, la reserva legal con tope y la pregunta de devengado vs. realización.',
        'Las preguntas de ratios casi siempre comparan <b>dos o tres empresas</b> y las alternativas mezclan «mayor» y «menor»: calcula todos los ratios de todas las empresas y revisa cada frase completa.',
        'Lee la portada: en 2026-1 y 2025-1 había <b>puntos en contra</b>; en 2026-0 y 2025-0, no. También dice cómo redondear («a la unidad más cercana», «dos decimales»).',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-fin-mapa">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-fin-estrategia">
    <h2 class="t-na">2. Estrategia para opción múltiple con puntos en contra</h2>
    <p>En 2026-1 cada correcta sumaba 1.25 y cada incorrecta restaba 0.25; una pregunta en blanco vale 0. ¿Conviene arriesgar? Se compara lo que se gana en promedio:</p>
    <p><b>4 alternativas, al azar:</b></p>''' + M('\\tfrac14(1.25)-\\tfrac34(0.25)=0.3125-0.1875=\\am{+0.125}') + '<p><b>5 alternativas, al azar:</b></p>' + M('\\tfrac15(1.25)-\\tfrac45(0.25)=0.25-0.20=\\am{+0.05}') + '<p><b>Descartando 2 de 4:</b></p>' + M('\\tfrac12(1.25)-\\tfrac12(0.25)=\\am{+0.50}') + '''
    <p>Aun respondiendo al azar, el promedio es positivo: la penalidad es pequeña frente al premio. <b>Conviene responder todas</b>, sobre todo si se descarta al menos una alternativa. Solo hay que evitar las respuestas por descuido, que son las que de verdad restan.</p>
    ''' + steps(['Primera vuelta (unos 60 minutos): responde las preguntas de teoría y las de un solo cálculo.', 'Segunda vuelta: los ratios de varias empresas y los costos con varios pasos.', 'En cada pregunta, <b>calcula antes de mirar las alternativas</b>; luego busca tu número. Si no está, revisa si redondeaste distinto o si usaste un dato de más.', 'Últimos 10 minutos: pasa las respuestas a la hoja y, donde dudes, descarta lo que puedas y marca.']) + plan([
        'Las alternativas trampa son los números que salen de un error típico: sumar un gasto operativo cuando piden utilidad bruta, usar la utilidad neta en vez de la utilidad antes de impuestos, sumar el CIF sobreaplicado en vez de restarlo. Si tu número coincide con una alternativa, revisa igual el signo.',
        'Cuando hay «a y c son correctas» y a y c lo son, la respuesta es esa: marcar solo a) cuenta como incorrecta.',
        '«Ninguna de las anteriores» rara vez es la respuesta si tu cálculo coincide con otra alternativa; pero si tu cálculo es firme y no aparece, márcala.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-fin-estrategia">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-fin-costos">
    <h2 class="t-ma">3. Formulario: costos de producción y CIF</h2>
    ''' + M('\\text{Costo primo}=\\text{MPD}+\\text{MOD}\\qquad\\text{Costo de conversión}=\\text{MOD}+\\text{CIF}') + M('\\text{MPD utilizada}=\\text{II MP}+\\text{Compras MP}-\\text{IF MP}') + '<p>CPP es el costo de producción del periodo:</p>' + M('\\text{CPP}=\\text{MPD}+\\text{MOD}+\\text{CIF}') + M('\\text{COPT}=\\text{II PP}+\\text{CPP}-\\text{IF PP}\\qquad\\text{CV}=\\text{II PT}+\\text{COPT}-\\text{IF PT}') + M('\\text{CIF aplicado}>\\text{CIF real}\\Rightarrow\\text{sobreaplicado}') + '<p>El CIF sobreaplicado se resta del costo de ventas (o de PP, PT y CV si se prorratea); el subaplicado se suma.</p>' + steps(['Separa MPD, MOD y CIF. Todo lo de <b>fábrica</b> que no es MPD ni MOD es CIF (MPI, MOI, luz y alquiler de planta, depreciación de máquinas). Lo de oficina y ventas es gasto, no costo.', 'Para hallar un inventario que falta, escribe la ecuación del inventario (inicial + entradas − final = salidas) y despeja.', 'CIF sobreaplicado: se cargó de más al producto; el ajuste <b>abona</b> (resta) CV, o PP, PT y CV en proporción a sus saldos si la diferencia es significativa. Subaplicado: al revés, se <b>carga</b>.']) + plan([
        '«Costo de productos en proceso disponibles» es II PP + CPP (antes de restar el inventario final): sirve para despejar el inventario inicial (final 2026-0, preg. 14).',
        'El prorrateo del CIF se hace con los <b>saldos</b> de PP, PT y CV; los porcentajes suman 100 %.',
        'Si la diferencia de CIF no es significativa, va completa al costo de ventas.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-fin-costos">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-fin-cvu">
    <h2 class="t-ve">4. Formulario: costo-volumen-utilidad (CVU)</h2>
    ''' + M('\\text{MCu}=P-CVu\\qquad\\text{RMC}=\\frac{P-CVu}{P}') + M('\\text{PE (unidades)}=\\frac{CF}{\\text{MCu}}\\qquad\\text{PE (soles)}=\\frac{CF}{\\text{RMC}}') + M('\\text{Unidades para una utilidad meta}=\\frac{CF+\\text{UAI meta}}{\\text{MCu}}\\qquad\\text{UAI}=\\frac{\\text{UN}}{1-t}') + M('\\text{Mezcla: }\\ \\text{MCu ponderado}=\\sum(\\%\\text{ de la mezcla})\\times\\text{MCu}') + steps(['Si te dan la utilidad <b>neta</b> (después de impuestos), conviértela primero a utilidad antes de impuestos dividiendo entre (1 − tasa).', 'Con varios productos, calcula el MCu ponderado, halla el total de unidades y repártelo según la mezcla.', 'El anexo dice que el punto de equilibrio en unidades se redondea al entero superior.']) + plan([
        'Error típico: sumar la utilidad neta a los costos fijos sin quitarle el impuesto (en 2026-1, preg. 3, eso da 3&nbsp;700 en vez de 4&nbsp;000).',
        'Costo variable unitario: material y mano de obra por unidad (cambia el total con la cantidad). Costo fijo: no cambia con la cantidad (alquiler, una suscripción mensual).',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-fin-cvu">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-fin-ratios">
    <h2 class="t-az">5. Formulario: ratios (los del anexo del examen)</h2>
    ''' + tbl(['Ratio', 'Fórmula', 'Se lee'], [
        ['Liquidez corriente', 'Activo corriente ÷ Pasivo corriente', 'veces; más alto, más capacidad de pago de corto plazo'],
        ['Liquidez ácida', '(Efectivo + Inversiones CP + Cuentas por cobrar netas) ÷ Pasivo corriente', 'sin inventarios ni gastos pagados por adelantado'],
        ['Liquidez absoluta', '(Efectivo + Inversiones CP) ÷ Pasivo corriente', 'solo lo disponible'],
        ['Rotación de cuentas por cobrar', 'Ventas al crédito ÷ Promedio de CxC', 'veces; periodo promedio de cobro = 360 ÷ rotación (menos días, mejor)'],
        ['Rotación de cuentas por pagar', 'Compras al crédito ÷ Promedio de CxP', 'periodo promedio de pago = 360 ÷ rotación'],
        ['Rotación de inventarios', 'Costo de ventas ÷ Promedio de inventarios', 'periodo = 360 ÷ rotación'],
        ['Rotación de activos totales', 'Ventas netas ÷ Activos totales', 'más alta, más eficiente'],
        ['Endeudamiento patrimonial', 'Pasivo total ÷ Patrimonio neto', 'más alto, más endeudada'],
        ['Margen bruto, operativo, neto', 'Utilidad bruta, operativa o neta ÷ Ventas netas', '%'],
        ['ROE · ROE específico · ROA', 'Utilidad neta ÷ Patrimonio · ÷ Capital social · ÷ Activos totales', '%'],
    ]) + steps(['Arma primero lo que falta: activo = pasivo + patrimonio; activo corriente = activo total − activo no corriente; ventas netas = utilidad bruta + costo de ventas.', 'Calcula el ratio de <b>cada</b> empresa o año con dos decimales.', 'Lee cada alternativa entera: «A tiene mayor X pero B tiene menor Y» exige que las dos partes sean ciertas.']) + plan([
        'Las devoluciones sobre ventas ya están descontadas en las ventas netas: si te dan la utilidad bruta y el costo de ventas, no vuelvas a restarlas (final 2026-0, preg. 15).',
        'Diferencia entre liquidez corriente y ácida = inventarios (y gastos pagados por adelantado). Diferencia entre ácida y absoluta = cuentas por cobrar. Así se ve de qué depende la empresa para pagar.',
        'Un ratio de endeudamiento mayor significa <b>más</b> deuda por cada sol de patrimonio; la «mejor posición de liquidez» es la de mayor liquidez corriente.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-fin-ratios">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-fin-cierre">
    <h2 class="t-mo">6. Formulario: cierre, dividendos y reserva legal</h2>
    <p>Las cuentas <b>nominales</b> (ingresos, gastos, costo de ventas, compras y sus ajustes, dividendos declarados) se cierran: quedan en cero. Las cuentas <b>reales</b> (activo, incluidas las Act- como depreciación acumulada y estimación de cobranza dudosa; pasivo; patrimonio) quedan abiertas y pasan al siguiente periodo.</p>
    ''' + steps(['Impuesto a la renta del periodo.', 'Cerrar gastos (y costo de ventas): se <b>abonan</b> contra Resultado del ejercicio.', 'Cerrar ingresos: se <b>cargan</b> contra Resultado del ejercicio; las Ing- (devoluciones y descuentos sobre ventas) se abonan.', 'Cerrar Resultado del ejercicio contra Resultados acumulados: si hay utilidad (saldo acreedor) se carga Resultado del ejercicio; si hay pérdida, se carga Resultados acumulados.', 'Dividendos y reserva legal contra Resultados acumulados.', 'Cerrar las cuentas de balance.']) + '<p>Aumento de la reserva legal (RL), con UN = utilidad neta y «RL previa» = reserva ya acumulada:</p>' + M('\\text{RL}=\\min\\big(10\\%\\cdot\\text{UN};\\ 20\\%\\cdot\\text{Capital}-\\text{RL previa}\\big)') + plan([
        'Resultado del ejercicio es una cuenta <b>transitoria</b>: al final del cierre queda con saldo cero.',
        'Declarar dividendos no es un gasto ni toca el resultado del ejercicio: se carga Resultados acumulados y se abona Dividendos por pagar (o Capital social si son en acciones).',
        'La reserva legal no siempre aumenta: si ya llegó al 20 % del capital, no se registra más.',
        'Ventas diferidas es un pasivo: no se cierra.',
    ]) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-fin-cierre">Ver ejemplos de esta parte →</button>
  </div>
'''

# ---------------------------------------------------------------- utilidades
NOSOL = chip('warnc', 'Sin solucionario oficial')
OK = chip('ok', 'Solucionario correcto')
BAD = chip('bad', 'Error en el solucionario')
WC = chip('warnc', 'Sin solucionario')


def mini(headers, rows):
    h = ''.join(f'<th>{x}</th>' for x in headers)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="ctab-wrap"><table class="mini u6-mini"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def Q(kind, id, num, title, d, teo, src, stem, opts, ok, why, pre='', post='', extra='', chips='', blk=None, sim=None, simlabel='Parecido a un ejercicio →'):
    btns = goto(sim, simlabel) if sim else ''
    c = (chip('src', src) if src else '') + chips
    return mcq(kind, id, num, title, d, c, teo, btns, stem, opts, ok, why, pre, post, extra, blk=blk)


# ---------------------------------------------------------------- EF 2026-1
S261 = []
s = 'EF 2026-1 · Preg. '
S261.append(Q('sl', 'sl-fin-1', 1, 'Mezcla de servicios y utilidad meta', 3, 't-fin-cvu', s + '1',
    'Una firma de consultoría tiene costos fijos de $200_000 anuales. Ofrece servicios de Auditoría (precio: $2_000; costo variable: $800) y Asesoría Fiscal (precio: $3_500; costo variable: $1_500). La gerencia quiere obtener una utilidad antes de impuestos de $100_000. Si la mezcla histórica de ventas es de 40 % Auditoría y 60 % Asesoría Fiscal, ¿cuántos servicios de Asesoría Fiscal debe vender para alcanzar la meta financiera planteada?',
    ['107 servicios', '150 servicios', '101 servicios', '71 servicios'], 0,
    ['Total de servicios × 60 % = 178.57 × 0.6 ≈ 107.', 'Es 300&nbsp;000 ÷ 2&nbsp;000: como si solo se vendiera Asesoría, sin mezcla.', 'No sale de un planteamiento correcto con la mezcla.', 'Son los servicios de <b>Auditoría</b> (178.57 × 40 %), no los de Asesoría.'],
    paso(1, 'Leer el enunciado') + lect('<span class="u u-ma">Costos fijos de $200&nbsp;000</span>. Auditoría: precio $2&nbsp;000, costo variable $800. Asesoría: precio $3&nbsp;500, costo variable $1&nbsp;500. <span class="u u-ve">Utilidad antes de impuestos de $100&nbsp;000</span>. Mezcla <b>40 % y 60 %</b>. Piden los servicios de <b>Asesoría</b>.') +
    paso(2, 'Margen de contribución de cada servicio') + M('\\text{MCu Auditoría}=2\\,000-800=1\\,200\\qquad\\text{MCu Asesoría}=3\\,500-1\\,500=2\\,000') +
    paso(3, 'Margen ponderado por la mezcla') + M('0.40(1\\,200)+0.60(2\\,000)=480+1\\,200=1\\,680') +
    paso(4, 'Total de servicios y los de Asesoría') + M('\\frac{200\\,000+100\\,000}{1\\,680}=178.57\\qquad 178.57\\times0.60=\\am{107.14\\approx107}') + '<p>Si se redondea primero el total hacia arriba (179), Asesoría sería 179 × 0.6 = 107.4 ≈ 107: la respuesta no cambia.</p>',
    chips=NOSOL, blk='cos', sim='ex-fin1-1', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-2', 2, 'Costo primo y costo de conversión', 1, 't-fin-costos', s + '2',
    'Un analista de costos sabe que el costo primo de una línea de producción es de S/ 100_000. Si el costo de los materiales directos es de S/ 60_000 y los costos indirectos de fabricación (CIF) son de S/ 50_000, ¿cuál es el costo de conversión?',
    ['S/ 110_000', 'S/ 150_000', 'S/ 40_000', 'S/ 90_000'], 3,
    ['Es MPD + CIF: esa suma no es ningún costo del curso.', 'Es costo primo + CIF: cuenta dos veces los materiales.', 'Es solo la MOD; falta sumarle el CIF.', 'MOD 40&nbsp;000 + CIF 50&nbsp;000 = 90&nbsp;000.'],
    paso(1, 'Leer el enunciado') + lect('<b>Costo primo</b> S/&nbsp;100&nbsp;000; <b>materiales directos</b> S/&nbsp;60&nbsp;000; <b>CIF</b> S/&nbsp;50&nbsp;000. Piden el <b>costo de conversión</b>.') + paso(2, 'Despejar la MOD del costo primo') + M('\\text{MOD}=100\\,000-60\\,000=40\\,000') + paso(3, 'Costo de conversión') + M('\\text{MOD}+\\text{CIF}=40\\,000+50\\,000=\\am{90\\,000}'),
    chips=NOSOL, blk='cos', sim='fin3'))

S261.append(Q('sl', 'sl-fin-3', 3, 'Utilidad neta meta con impuesto', 2, 't-fin-cvu', s + '3',
    'Una fábrica produce un artículo industrial con un precio de S/ 50, costos variables de S/ 20 y costos fijos de S/ 90_000. Si el gobierno introduce un impuesto corporativo del 30 % sobre las utilidades operativas y la empresa desea obtener una utilidad neta después de impuestos de S/ 21_000, ¿cuántas unidades debe comercializar?',
    ['4_700 unidades', '4_000 unidades', '3_700 unidades', '3_000 unidades'], 1,
    ['Suma la utilidad neta y además la utilidad antes de impuestos: (90&nbsp;000 + 21&nbsp;000 + 30&nbsp;000) ÷ 30.', '(90&nbsp;000 + 30&nbsp;000) ÷ 30 = 4&nbsp;000.', 'Usa la utilidad neta sin quitarle el impuesto: (90&nbsp;000 + 21&nbsp;000) ÷ 30.', 'Es el punto de equilibrio (utilidad cero).'],
    paso(1, 'Pasar la utilidad neta a antes de impuestos') + M('\\text{UAI}=\\frac{21\\,000}{1-0.30}=30\\,000') + paso(2, 'Unidades') + M('\\frac{90\\,000+30\\,000}{50-20}=\\frac{120\\,000}{30}=\\am{4\\,000}') + '<p>Comprobación: 4&nbsp;000 × 30 − 90&nbsp;000 = 30&nbsp;000; menos 30 % de impuesto (9&nbsp;000) = 21&nbsp;000. ✓</p>',
    chips=NOSOL, blk='cos', sim='ex-fin1-1', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-4', 4, 'Utilidad bruta con CIF sobreaplicado', 2, 't-fin-costos', s + '4',
    'La empresa vende productos cuyo costo de inventario PT y vendidos era S/ 526_600 y aún no se ha incluido una variación de CIF sobreaplicados por S/ 10_200 al costo de ventas. Las ventas totalizan S/ 750_000 y unos gastos operativos de S/ 24_000. ¿Cuál es la utilidad bruta correcta?',
    ['S/ 233_600', 'S/ 209_600', 'S/ 213_200', 'S/ 237_200'], 0,
    ['750&nbsp;000 − (526&nbsp;600 − 10&nbsp;200) = 233&nbsp;600.', 'Le resta los gastos operativos: eso ya sería la utilidad operativa, no la bruta.', 'Suma el CIF sobreaplicado al costo de ventas, cuando hay que restarlo.', 'No sale de ningún planteamiento correcto (213&nbsp;200 + 24&nbsp;000).'],
    paso(1, 'Leer el enunciado') + lect('Costo de los productos vendidos <span class="c-gas">S/&nbsp;526&nbsp;600</span>; falta incluir <b>CIF sobreaplicado</b> por S/&nbsp;10&nbsp;200. <span class="u u-ve">Ventas S/&nbsp;750&nbsp;000</span>; <span class="u u-ma">gastos operativos S/&nbsp;24&nbsp;000</span> (distractor). Piden la <b>utilidad bruta</b>.') + paso(2, 'Corregir el costo de ventas') + '<p>Sobreaplicado = se cargó al producto más CIF del real: el costo de ventas está inflado y se <b>resta</b>.</p>' + M('\\text{CV}=526\\,600-10\\,200=516\\,400') + paso(3, 'Utilidad bruta') + M('750\\,000-516\\,400=\\am{233\\,600}'),
    chips=NOSOL, blk='cos', sim='ex-fin2-1', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-5', 5, 'Inventario final de productos en proceso', 1, 't-fin-costos', s + '5',
    'Durante un periodo, una planta registró costos totales de producción por S/ 120_000. El inventario inicial de productos en proceso era de S/ 20_000 y el costo de los productos terminados durante el periodo fue de S/ 115_000. ¿Cuál es el saldo del inventario final de productos en proceso?',
    ['S/ 25_000', 'S/ 140_000', 'S/ 15_000', 'S/ 5_000'], 0,
    ['20&nbsp;000 + 120&nbsp;000 − 115&nbsp;000 = 25&nbsp;000.', 'Es el costo de productos en proceso disponibles (II + CPP), antes de restar lo terminado.', 'Resta en vez de sumar la diferencia entre lo producido y lo terminado.', 'Es solo 120&nbsp;000 − 115&nbsp;000; falta el inventario inicial.'],
    paso(1, 'Ecuación de productos en proceso') + M('\\text{II PP}+\\text{CPP}-\\text{IF PP}=\\text{COPT}') + M('20\\,000+120\\,000-\\text{IF}=115\\,000') + M('\\text{IF PP}=\\am{25\\,000}'),
    chips=NOSOL, blk='cos', sim='fin10'))

S261.append(Q('sl', 'sl-fin-6', 6, 'Fundas para celulares: fijo o variable', 1, 't-fin-cvu', s + '6',
    'Imagina que decides emprender un negocio en casa: vas a fabricar y vender fundas personalizadas para teléfonos celulares. Para hacer una funda, necesitas comprar el plástico transparente y las calcomanías que le vas a pegar. Además, usas una aplicación en tu celular que te cobra una suscripción mensual fija de $10 al mes para ayudarte a diseñar los dibujos. Si el plástico y las calcomanías de cada funda te cuestan $3 en total, ¿cómo se clasifican estos costos en tu negocio?',
    ['Los $3 de la funda son un costo fijo y los $10 de la aplicación son un costo variable.', 'Los $3 de la funda son un costo variable (cambia según cuántas fundas hagas) y los $10 de la aplicación son un costo fijo (pagas lo mismo hagas 0 o 100 fundas).', 'Ambos son costos fijos porque la tecnología no cambia los costos.', 'Ambos son costos variables porque los precios de los celulares siempre cambian.'], 1,
    ['Está al revés.', 'El material sube con cada funda (variable); la suscripción es la misma con 0 o 100 fundas (fija).', 'El material por funda sí cambia el total con la cantidad.', 'La clasificación depende de la cantidad producida, no del precio de los celulares.'],
    paso(1, 'Idea') + '<p>Pregunta para cada costo: si hago el doble de fundas, ¿el total se duplica? Material: sí (variable). Suscripción: no (fijo).</p>',
    chips=NOSOL, blk='cos'))

S261.append(Q('sl', 'sl-fin-7', 7, 'Devengado vs. realización', 2, 't-pc-reconoce t-pc-pares', s + '7',
    'Dentro de los Principios de Contabilidad Generalmente Aceptados (PCGA), ¿cuál es la distinción de fondo fundamental entre el principio de «Devengado» y el principio de «Realización»?',
    ['El devengado regula exclusivamente los gastos del ejercicio, mientras que la realización está enfocada en el control de activos fijos de la entidad.', 'El devengado registra los efectos de las operaciones cuando ocurren sin importar el flujo de efectivo, mientras que la realización determina cuándo debe reconocerse un ingreso basándose en que el proceso comercial esté terminado y exista evidencia de su valor.', 'El devengado exige el cobro inmediato de la venta, mientras que la realización permite estimar flujos de caja futuros sin transacciones reales.', 'Ambos principios son sinónimos absolutos y se aplican indistintamente para registrar salidas de almacén bajo cualquier circunstancia operativa.'], 1,
    ['El devengado vale para ingresos y gastos; la realización trata de ingresos, no de activos fijos.', 'Es la diferencia correcta: devengado = cuándo ocurre, sin mirar la caja; realización = cuándo se reconoce un ingreso (proceso terminado y valor con evidencia).', 'Es lo contrario del devengado, que no depende del cobro; y la realización exige una transacción real.', 'No son sinónimos: la realización es más específica (solo ingresos).'],
    paso(1, 'Recordar las definiciones') + '<p><b>Devengado</b>: ingresos, gastos y variaciones patrimoniales en el periodo al que corresponden, se hayan cobrado o pagado o no. <b>Realización</b>: el ingreso se reconoce cuando el proceso de obtención terminó y la operación de intercambio se efectuó.</p>',
    chips=NOSOL, blk='pc', sim='ex-t-pc-reconoce', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-8', 8, 'Empresa en marcha y costo histórico', 2, 't-pc-base', s + '8',
    'De acuerdo con la doctrina contable expuesta, ¿por qué el supuesto de «Empresa en marcha» sirve de base de sustentación para el principio de «Costo histórico»? Es decir, selecciona la opción que explique por qué el primero es necesario para aplicar el segundo.',
    ['Al asumir que la vida del negocio es indefinida, no se justifica ni interesa valorizar los activos a precios de mercado actuales como si la entidad fuera a ser liquidada inmediatamente.', 'Porque obliga a que todos los activos fijos se revalúen mensualmente de acuerdo al índice de precios al por mayor.', 'Asegura que los registros contables se realicen únicamente en moneda extranjera para garantizar la estabilidad frente a terceros.', 'Permite ignorar la depreciación periódica si el activo fijo se encuentra en óptimas condiciones físicas de funcionamiento.'], 0,
    ['Si la empresa seguirá funcionando, no importa a cuánto se venderían hoy sus activos: se usan y se mantienen al costo.', 'Revaluar todos los meses es lo contrario del costo histórico.', 'La moneda no tiene que ver; y el curso usa una moneda común, no necesariamente extranjera.', 'Al revés: la depreciación se sustenta justamente en la empresa en marcha (el activo se usa varios periodos).'],
    paso(1, 'La doctrina del curso') + '<p>«Se asume que la vida de un negocio será indefinida. Este supuesto sirve de base para el principio de valoración al costo». Los conceptos de depreciación y amortización también se sustentan en él.</p>',
    chips=NOSOL, blk='pc', sim='ex-t-pc-base', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-9', 9, 'La directriz del conservadurismo', 1, 't-pc-mod', s + '9',
    'El principio de «Conservadorismo» (o Prudencia) actúa como un criterio modificador de la teoría contable. ¿Cuál es su directriz principal ante situaciones de incertidumbre en la medición?',
    ['Se debe optar siempre por la alternativa que maximice el patrimonio neto y minimice los gastos acumulados.', 'Ante la duda, se debe paralizar el registro de transacciones hasta el siguiente ejercicio contable.', 'En caso de duda, se debe elegir la solución que tenga menos posibilidad de sobreestimar el activo y el ingreso.', 'Obliga a igualar permanentemente el valor de rescate estimado con el costo de adquisición inicial.'], 2,
    ['Es lo opuesto: maximizar el patrimonio es sobreestimar.', 'La duda no detiene el registro; se registra con prudencia.', 'Es la definición del curso, palabra por palabra.', 'El valor de rescate es una estimación del final de la vida útil; no tiene que ver con la prudencia.'],
    paso(1, 'Idea') + '<p>Prudencia = no sobreestimar activos ni ingresos cuando hay duda. Registrar pérdidas probables; no anticipar ganancias.</p>',
    chips=NOSOL, blk='pc', sim='ex-t-pc-mod', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-10', 10, 'Gasto acumulado que no se registró', 2, 't-pc-casos', s + '10',
    'Si al cierre del ejercicio contable se omite por completo registrar el ajuste de un gasto acumulado por pagar (como los servicios públicos consumidos, pero no facturados todavía), ¿cuál es el impacto neto en los estados financieros del periodo?',
    ['Los activos se muestran sobreestimados y los pasivos sobreestimados.', 'Los pasivos se muestran subestimados y la utilidad neta se muestra sobreestimada.', 'No produce ningún impacto porque el balance general permanece cuadrado.', 'Los pasivos se muestran sobreestimados y el patrimonio neto subestimado.'], 1,
    ['Este ajuste no toca activos, y el pasivo queda <b>sub</b>estimado (falta la deuda).', 'Falta un gasto (la utilidad queda más alta) y falta la deuda (el pasivo queda más bajo).', 'Que cuadre no significa que esté bien: pasivo y patrimonio están mal en el mismo monto.', 'Es al revés: pasivo subestimado y patrimonio sobreestimado.'],
    paso(1, 'El asiento que faltó') + asiento([(1, [('Gasto por servicios públicos', 'Gas', 1000, 0), ('Cuentas por pagar diversas', 'Pas', 0, 1000)], 'Ejemplo con S/ 1 000: servicios consumidos en diciembre y aún no facturados.')]) + paso(2, 'Efecto de no hacerlo') + '<p>Sin el cargo al <span class="c-gas">gasto</span>, la utilidad (y el patrimonio) queda más alta; sin el abono al <span class="c-pas">pasivo</span>, la deuda queda más baja.</p>',
    chips=NOSOL, blk='pc', sim='ex-t-pc-casos', simlabel='Ver un ejemplo similar →'))

BICA = mini(['Concepto', 'Si puedo S.A.', 'Bica S.A.'], [
    ['Ventas netas', '8&nbsp;540&nbsp;000', '5&nbsp;280&nbsp;000'], ['Utilidad operativa', '826&nbsp;750', '715&nbsp;800'], ['Utilidad neta', '542&nbsp;500', '384&nbsp;000'],
    ['Activo corriente', '2&nbsp;340&nbsp;000', '1&nbsp;920&nbsp;000'], ['Pasivo corriente', '1&nbsp;350&nbsp;000', '1&nbsp;080&nbsp;000'], ['Patrimonio neto', '3&nbsp;100&nbsp;000', '2&nbsp;400&nbsp;000'],
    ['Ventas al crédito', '6&nbsp;240&nbsp;000', '4&nbsp;300&nbsp;000'], ['Promedio de cuentas por cobrar comerciales', '700&nbsp;000', '575&nbsp;000']])

S261.append(Q('sl', 'sl-fin-11', 11, 'Margen operativo y ROE de dos empresas', 2, 't-fin-ratios', s + '11',
    'Se presenta la siguiente información correspondiente al ejercicio 2025 (en soles):' + BICA + 'Marque la alternativa correcta:',
    ['Bica S.A. presenta un mayor margen operativo y un mayor retorno sobre el patrimonio.', 'Si puedo S.A. presenta un mayor margen operativo y un mayor retorno sobre el patrimonio.', 'Si puedo S.A. presenta un menor margen operativo, pero Bica S.A. presenta un menor retorno sobre el patrimonio.', 'Bica S.A. presenta un menor margen operativo, pero Si puedo S.A. presenta un mayor retorno sobre el patrimonio.'], 2,
    ['Bica sí tiene mayor margen operativo, pero su ROE es menor (16.00 % vs. 17.50 %).', 'Si puedo tiene mayor ROE, pero menor margen operativo (9.68 % vs. 13.56 %).', 'Si puedo: margen 9.68 % (menor) y Bica: ROE 16.00 % (menor). Las dos partes son ciertas.', 'La primera parte es falsa: Bica tiene el <b>mayor</b> margen operativo.'],
    paso(1, 'Margen operativo = utilidad operativa ÷ ventas netas') + M('\\text{Si puedo: }\\frac{826\\,750}{8\\,540\\,000}=9.68\\,\\%\\qquad\\text{Bica: }\\frac{715\\,800}{5\\,280\\,000}=13.56\\,\\%') + paso(2, 'ROE = utilidad neta ÷ patrimonio') + M('\\text{Si puedo: }\\frac{542\\,500}{3\\,100\\,000}=17.50\\,\\%\\qquad\\text{Bica: }\\frac{384\\,000}{2\\,400\\,000}=16.00\\,\\%') + '<p>Bica gana en margen; Si puedo gana en ROE. Ninguna gana en las dos.</p>',
    chips=NOSOL, blk='rat', sim='fin23', simlabel='Parecido a un ejercicio →'))

S261.append(Q('sl', 'sl-fin-12', 12, 'Liquidez y cobranza de dos empresas', 2, 't-fin-ratios', s + '12',
    'Con los mismos datos de la pregunta anterior, si usted fuera un inversionista que valora tanto la capacidad de pago de corto plazo como la eficiencia en la recuperación de las cuentas por cobrar comerciales, marque la alternativa correcta:',
    ['Bica S.A. presenta una mejor liquidez corriente, mientras que Si puedo S.A. presenta una mejor gestión de cobranza.', 'Bica S.A. es superior tanto en liquidez corriente como en gestión de cobranza.', 'Si puedo S.A. presenta una mejor liquidez corriente, mientras que Bica S.A. presenta una mejor gestión de cobranza.', 'Si puedo S.A. es superior tanto en liquidez corriente como en gestión de cobranza.'], 0,
    ['Bica: liquidez 1.78 (mejor). Si puedo: cobra en 40 días (mejor que 48).', 'Bica cobra más lento (48 días).', 'Está al revés en las dos partes.', 'Si puedo tiene menor liquidez corriente (1.73).'],
    paso(1, 'Liquidez corriente') + M('\\text{Si puedo: }\\frac{2\\,340\\,000}{1\\,350\\,000}=1.73\\qquad\\text{Bica: }\\frac{1\\,920\\,000}{1\\,080\\,000}=1.78') + paso(2, 'Rotación y periodo de cobro') + M('\\text{Si puedo: }\\frac{6\\,240\\,000}{700\\,000}=8.91\\text{ veces}\\Rightarrow\\frac{360}{8.91}=40.38\\text{ días}') + M('\\text{Bica: }\\frac{4\\,300\\,000}{575\\,000}=7.48\\text{ veces}\\Rightarrow\\frac{360}{7.48}=48.14\\text{ días}') + '<p>Mejor cobranza = más rotación y menos días: Si puedo.</p>',
    chips=NOSOL, blk='rat'))

S261.append(Q('sl', 'sl-fin-13', 13, 'Qué dicen tres ratios de liquidez', 3, 't-fin-ratios', s + '13',
    'La empresa «La Mundialista S.A.» presenta la siguiente información para 2025, correspondiente a sus ratios de liquidez:' + mini(['Concepto', '2025'], [['Liquidez general', '1.10'], ['Liquidez ácida', '0.80'], ['Liquidez absoluta', '0.05']]) + 'Al respecto, marque la respuesta correcta:',
    ['La empresa podrá cumplir sin problemas sus obligaciones corrientes de corto plazo.', 'Para cumplir con sus obligaciones de corto plazo, la empresa debe poner especial atención en los inventarios.', 'Para cumplir con sus obligaciones de corto plazo, la empresa debe poner especial atención en sus cuentas por cobrar.', 'La empresa evidencia alto efectivo disponible en bancos, que podría ser mejor utilizado.'], 2,
    ['Con 1.10 apenas cubre su pasivo corriente, y casi nada es efectivo (0.05): no es «sin problemas».', 'Los inventarios explican solo 0.30 de la liquidez; si ya cobrara todo, le faltarían solo 0.15 por cada sol de deuda. Es lo segundo en importancia, no lo principal.', 'Las cuentas por cobrar son 0.75 de cada sol de pasivo corriente: casi toda su capacidad de pago depende de cobrar.', 'Al contrario: la liquidez absoluta de 0.05 muestra muy poco efectivo.'],
    paso(1, 'Descomponer los ratios (por cada sol de pasivo corriente)') + tbl(['Parte del activo corriente', 'Cálculo', 'Por cada S/ 1 de deuda corriente'], [
        ['Efectivo e inversiones de corto plazo', 'liquidez absoluta', '0.05'], ['Cuentas por cobrar', '0.80 − 0.05', '0.75'], ['Inventarios y gastos pagados por adelantado', '1.10 − 0.80', '0.30']]) +
    paso(2, 'Interpretar') + '<p>Con su efectivo cubre solo el 5 % de lo que debe en el corto plazo. Para pagar el resto necesita, sobre todo, <b>cobrar</b> a sus clientes (0.75). Por eso la atención debe ir a las cuentas por cobrar.</p>',
    extra='<div class="warn"><b>La respuesta menos segura de este examen:</b> el examen no tiene solucionario oficial y la b) también tiene algo de lógica (la ácida es menor que 1, así que sin vender inventario no alcanza). Se elige la c) porque las cuentas por cobrar son, de lejos, la parte más grande de lo que la empresa usaría para pagar.</div>',
    chips=NOSOL, blk='rat'))

S261.append(Q('sl', 'sl-fin-14', 14, 'Cerrar el Resultado del ejercicio', 1, 't-fin-cierre', s + '14',
    'Al finalizar el periodo contable, la empresa «Servicios Lumina S.A.» ha trasladado con éxito los saldos de todas sus cuentas de ingresos (S/ 450_000) y de gastos (S/ 310_000) a la cuenta transitoria Resultado del Ejercicio. En este momento, dicha cuenta refleja un saldo acreedor de S/ 140_000. ¿Cuál es el asiento de cierre definitivo que se debe realizar para transferir este resultado al estado de situación financiera?',
    ['Un cargo (débito) a Resultados acumulados por S/ 140_000 y un abono (crédito) a Resultado del ejercicio por S/ 140_000.', 'Un cargo (débito) a Resultado del ejercicio por S/ 140_000 y un abono (crédito) a Resultados acumulados por S/ 140_000.', 'Un cargo (débito) a Efectivo por S/ 140_000 y un abono (crédito) a Resultado del ejercicio por S/ 140_000.', 'No se requiere ningún asiento adicional; la cuenta Resultado del ejercicio permanece abierta con ese saldo para el siguiente año.'], 1,
    ['Ese es el asiento cuando hay <b>pérdida</b> (saldo deudor).', 'Saldo acreedor = utilidad: se carga para dejarla en cero y se abona Resultados acumulados (Pn).', 'El cierre no mueve efectivo.', 'Resultado del ejercicio es transitoria: debe quedar en cero.'],
    paso(1, 'Asiento') + asiento([(1, [('Resultado del ejercicio', 'Pn', 140000, 0), ('Resultados acumulados', 'Pn', 0, 140000)], 'Por trasladar la utilidad del ejercicio a resultados acumulados.')]),
    chips=NOSOL, blk='cie', sim='ex-t-fin-cierre', simlabel='Ver un ejemplo similar →'))

S261.append(Q('sl', 'sl-fin-15', 15, 'Qué cuenta queda abierta', 1, 't-fin-cierre', s + '15',
    '¿Cuál de las siguientes cuentas permanecerá abierta y con saldo después de haber concluido exitosamente todo el proceso de asientos de cierre?',
    ['Depreciación acumulada.', 'Gasto por seguros.', 'Costo de ventas.', 'Ingresos por servicios financieros.'], 0,
    ['Es una cuenta real (Act-): pasa al siguiente periodo con su saldo.', 'Gasto: nominal, se cierra.', 'Costo de ventas: nominal, se cierra.', 'Ingreso: nominal, se cierra.'],
    paso(1, 'Idea') + '<p>Se cierran las cuentas de resultados (ingresos, gastos, costo de ventas). Las de balance, incluidas las Act-, quedan abiertas.</p>',
    chips=NOSOL, blk='cie'))

S261.append(Q('sl', 'sl-fin-16', 16, 'Para qué se cierran las nominales', 1, 't-fin-cierre t-pc-base', s + '16',
    '¿Cuál es el objetivo fundamental de dejar las cuentas nominales con saldo cero mediante los asientos de cierre?',
    ['Reducir el volumen físico de las hojas del Libro Mayor.', 'Separar los ingresos y gastos de un periodo específico para que no se mezclen con los del periodo siguiente, cumpliendo el principio de devengado.', 'Ocultar la información financiera del periodo a la administración.', 'Evitar el pago de impuestos acumulando los saldos en el activo.'], 1,
    ['No es un tema de espacio.', 'Cada periodo empieza sus ingresos y gastos desde cero; así se mide la utilidad de cada periodo (devengado y periodo).', 'El cierre no oculta nada.', 'El cierre no cambia los impuestos ni lleva resultados al activo.'],
    paso(1, 'Idea') + '<p>Si no se cerraran, la venta de 2026 se sumaría con la de 2027. El principio más directo es el de <b>periodo</b>; la alternativa dice «devengado», que también es correcto porque cada ingreso y gasto queda en su periodo.</p>',
    chips=NOSOL, blk='cie'))

# ---------------------------------------------------------------- EF 2026-0
S260 = []
s = 'EF 2026-0 · Preg. '
TEL = mini(['Partidas', 'Teléfonol S.A.C.', 'Rimetel S.A.C.', 'Cobimos S.A.C.'], [
    ['Pasivo no corriente', '5&nbsp;000', '4&nbsp;000', '8&nbsp;000'], ['Total pasivo', '12&nbsp;000', '9&nbsp;000', '16&nbsp;000'],
    ['Total activo', '20&nbsp;000', '14&nbsp;000', '30&nbsp;000'], ['Activo no corriente', '10&nbsp;000', '8&nbsp;000', '12&nbsp;000']])

S260.append(Q('sl', 'sl-fin-17', 1, 'Punto de equilibrio de blusas', 1, 't-fin-cvu', s + '1',
    'Rommel Confecciones S.A.C. confecciona y comercializa blusas de vestir para damas. El precio de venta de cada blusa es de S/ 180.00. El costo variable de cada blusa es S/ 70. Los costos fijos de producción ascienden a S/ 330_000. El punto de equilibrio en unidades es el siguiente:',
    ['3_000 blusas.', '2_100 blusas.', '3_500 blusas.', '4_000 blusas.', 'Ninguna de las anteriores.'], 0,
    ['330&nbsp;000 ÷ 110 = 3&nbsp;000.', 'No sale de las fórmulas.', 'No sale de las fórmulas.', 'No sale de las fórmulas.', 'La a) es correcta.'],
    paso(1, 'Margen de contribución unitario') + M('180-70=110') + paso(2, 'Punto de equilibrio') + M('\\frac{330\\,000}{110}=\\am{3\\,000}'),
    chips=OK, blk='cos'))

S260.append(Q('sl', 'sl-fin-18', 2, 'La mejor posición de liquidez', 2, 't-fin-ratios', s + '2',
    'Teniendo en cuenta la siguiente información expresada en miles de soles, marque la alternativa correcta, si usted es un futuro inversionista (trabaje con dos decimales):' + TEL,
    ['Teléfonol S.A.C. tiene la mejor posición de liquidez.', 'Rimetel S.A.C. tiene la mejor posición de liquidez.', 'Cobimos S.A.C. tiene la mejor posición de liquidez.', 'Todas las empresas tienen una capacidad de liquidez parecida.', 'Ninguna de las anteriores.'], 2,
    ['Teléfonol: 1.43.', 'Rimetel: 1.20 (la más baja).', 'Cobimos: 2.25 (la más alta).', 'Van de 1.20 a 2.25: no son parecidas.', 'La c) es correcta.'],
    paso(1, 'Armar activo y pasivo corriente') + tbl(['Empresa', 'Activo corriente', 'Pasivo corriente', 'Liquidez corriente'], [
        ['Teléfonol', '20 000 − 10 000 = 10 000', '12 000 − 5 000 = 7 000', '1.43'], ['Rimetel', '14 000 − 8 000 = 6 000', '9 000 − 4 000 = 5 000', '1.20'], ['Cobimos', '30 000 − 12 000 = 18 000', '16 000 − 8 000 = 8 000', '<b>2.25</b>']]),
    chips=OK, blk='rat', sim='fin23'))

S260.append(Q('sl', 'sl-fin-19', 3, 'La empresa más endeudada', 2, 't-fin-ratios', s + '3',
    'Sobre la base de la información de la pregunta 2, marque la alternativa correcta (trabaje con dos decimales):',
    ['Teléfonol S.A.C. es la empresa más endeudada.', 'Rimetel S.A.C. es la empresa más endeudada.', 'Cobimos S.A.C. es la empresa más endeudada.', 'Todas las empresas tienen niveles similares de apalancamiento.', 'Ninguna de las anteriores.'], 1,
    ['Teléfonol: 1.50.', 'Rimetel: 1.80 (la más alta).', 'Cobimos: 1.14 (la menos endeudada).', 'Van de 1.14 a 1.80.', 'La b) es correcta.'],
    paso(1, 'Patrimonio = activo − pasivo; endeudamiento = pasivo ÷ patrimonio') + tbl(['Empresa', 'Patrimonio', 'Pasivo ÷ Patrimonio'], [['Teléfonol', '8 000', '1.50'], ['Rimetel', '5 000', '<b>1.80</b>'], ['Cobimos', '14 000', '1.14']]) + '<p>Con pasivo ÷ activo (0.60, 0.64 y 0.53) el orden es el mismo.</p>',
    chips=OK, blk='rat'))

S260.append(Q('sl', 'sl-fin-20', 4, 'Venta no registrada y gastos omitidos', 2, 't-pc-reconoce', s + '4',
    'Comercial Andina S.A.C., dedicada a la venta de equipos tecnológicos, atraviesa serios problemas financieros durante el año 2025. En diciembre, la empresa vendió computadoras por S/ 120_000 a crédito, pactando el cobro en 90 días. Las computadoras fueron entregadas al cliente. Sin embargo, debido a la falta de liquidez, la gerencia decidió no registrar esta venta en diciembre y postergarla hasta que el cliente pague en marzo de 2026. Además, para «mejorar» los resultados del año, la empresa dejó de reconocer gastos por servicios básicos y alquiler correspondientes a diciembre (S/ 15_000), argumentando que serían pagados en el siguiente ejercicio.',
    ['El caso describe una transgresión a los principios de devengado y realización.', 'El caso describe una transgresión del principio de conservadurismo y empresa en marcha.', 'El caso describe una transgresión del principio de materialidad e importancia relativa.', 'Se requiere de mayor información para determinar el incumplimiento de un principio contable.', 'Ninguna de las anteriores.'], 0,
    ['La venta entregada debe registrarse en diciembre (realización) y los gastos de diciembre también, aunque se paguen después (devengado).', 'Hay problemas de liquidez, pero no se duda de que la empresa siga; y el error no es de prudencia ante una duda.', 'S/&nbsp;120&nbsp;000 y S/&nbsp;15&nbsp;000 no son montos insignificantes, y el error es de periodo.', 'El caso da toda la información.', 'La a) es correcta.'],
    paso(1, 'Leer el enunciado') + lect('<span class="u u-ve">Vendió computadoras por S/&nbsp;120&nbsp;000 a crédito</span>, <b>entregadas</b> en diciembre; no la registra hasta cobrar. Dejó de reconocer <span class="u u-ma">gastos de diciembre por S/&nbsp;15&nbsp;000</span> porque se pagarán después.') + paso(2, 'Efecto en la utilidad de 2025') + '<p>Sin la venta, la utilidad queda subestimada en S/&nbsp;120&nbsp;000; sin los gastos, sobreestimada en S/&nbsp;15&nbsp;000. Neto: subestimada en S/&nbsp;105&nbsp;000 (antes del costo de las computadoras).</p>',
    chips=OK, blk='pc', sim='pc1'))

S260.append(Q('sl', 'sl-fin-21', 5, 'Cuatro afirmaciones de costos y patrimonio', 2, 't-fin-cierre t-fin-costos', s + '5',
    'Marque la alternativa correcta.',
    ['Un costo directo no puede ser variable y primo en simultáneo.', 'La distribución de dividendos implica un movimiento en la partida de resultado del ejercicio.', 'La reserva legal siempre debe incrementarse porque así lo exige la Ley General de Sociedades.', 'La cuenta de estimación de cobranza dudosa es una cuenta de activo con saldo negativo.', 'Ninguna de las anteriores.'], 3,
    ['La materia prima directa es directa, variable y parte del costo primo a la vez.', 'Los dividendos se cargan a Resultados acumulados, no a Resultado del ejercicio.', 'Deja de incrementarse cuando llega al 20 % del capital.', 'Es Act- (activo negativo): resta de las cuentas por cobrar y tiene saldo acreedor.', 'La d) es correcta.'],
    paso(1, 'Idea') + '<p>Revisa cada frase con un contraejemplo: la MPD desmiente la a); el tope de 20 % desmiente la c).</p>',
    chips=OK, blk='cie'))

S260.append(Q('sl', 'sl-fin-22', 6, 'Cerrar una pérdida', 2, 't-fin-cierre', s + '6',
    'En el balance constructivo de la empresa Maquinsa S.A.C. tenemos los siguientes datos: total de ingresos por S/ 2_500_000; total de gastos por S/ 3_800_000. Respecto al asiento de cierre de la cuenta de Resultado del ejercicio, marque la alternativa correcta.',
    ['Se carga a la cuenta resultado del ejercicio y se abona a la cuenta resultados acumulados por S/ 1_300_000.', 'Se carga a la cuenta pérdidas acumuladas y se abona a la cuenta resultado del ejercicio por S/ 3_800_000.', 'Se carga a la cuenta resultados acumulados y se abona a la cuenta pérdidas acumuladas por S/ 2_500_000.', 'Se carga a la cuenta de resultados acumulados y se abona a la cuenta de resultado del ejercicio por S/ 1_300_000.', 'Ninguna de las anteriores.'], 3,
    ['Ese asiento es para una utilidad.', 'El monto no es la pérdida, sino el total de gastos.', 'No se cierra contra «pérdidas acumuladas» por el total de ingresos.', 'Pérdida de 1&nbsp;300&nbsp;000: Resultado del ejercicio tiene saldo deudor, se abona para dejarlo en cero.', 'La d) es correcta.'],
    paso(1, 'Resultado') + M('2\\,500\\,000-3\\,800\\,000=-1\\,300\\,000\\ (\\text{pérdida})') + paso(2, 'Asiento') + asiento([(1, [('Resultados acumulados', 'Pn', 1300000, 0), ('Resultado del ejercicio', 'Pn', 0, 1300000)], 'Por trasladar la pérdida del ejercicio a resultados acumulados.')]),
    chips=OK, blk='cie', sim='ex-t-fin-cierre', simlabel='Ver un ejemplo similar →'))

S260.append(Q('sl', 'sl-fin-23', 7, 'Cerrar las cuentas de ingresos', 2, 't-fin-cierre', s + '7',
    'En el balance constructivo de la empresa Piedrahita S.A.C., tenemos las siguientes cuentas: ventas brutas, gastos de ventas, capital social, ventas diferidas, costo de ventas, efectivo, estimación de cuentas de cobranza dudosa y devoluciones y rebajas sobre ventas. Respecto al asiento de cierre de las cuentas de ingresos, marque la alternativa correcta.',
    ['Se carga a las cuentas ventas brutas y ventas diferidas y se abona a la cuenta resultado del ejercicio.', 'Se carga a las cuentas de activo negativo y se abona a las cuentas de ingresos.', 'Se carga a la cuenta ventas brutas y se abona a la cuenta resultado del ejercicio y a la cuenta devoluciones y rebajas sobre ventas.', 'Se carga a la cuenta resultado del ejercicio y se abona a la cuenta resultados acumulados.', 'Ninguna de las anteriores.'], 2,
    ['Ventas diferidas es un <b>pasivo</b>: no se cierra.', 'Las Act- no se cierran contra ingresos.', 'Ventas brutas (Ing, saldo acreedor) se carga; Devoluciones y rebajas (Ing-, saldo deudor) se abona; la diferencia va a Resultado del ejercicio.', 'Ese es el cierre del resultado, no el de los ingresos.', 'La c) es correcta.'],
    paso(1, 'Clasificar las cuentas') + '<p>Ingresos: <span class="c-ing">Ventas brutas (Ing)</span> y <span class="c-ing">Devoluciones y rebajas sobre ventas (Ing-)</span>. Ventas diferidas es <span class="c-pas">Pas</span>; estimación de cobranza dudosa es <span class="c-act">Act-</span>.</p>',
    chips=OK, blk='cie'))

S260.append(Q('sl', 'sl-fin-24', 8, 'Reserva legal con tope', 2, 't-fin-cierre', s + '8',
    'La empresa ABC S.A.C. tiene los siguientes datos: saldo al 31/12/25 de capital social S/ 2_600_000; saldo al 1/12/25 de reserva legal S/ 100_000; utilidad neta del año 2025 S/ 4_300_000. Respecto al incremento de la reserva legal, marque la alternativa correcta:',
    ['No es necesario aumentar la reserva legal.', 'Se debe aumentar la reserva legal en S/ 420_000.', 'Se debe aumentar la reserva legal en S/ 430_000.', 'Se debe aumentar la reserva legal en S/ 520_000.', 'Se precisan más datos.'], 1,
    ['Todavía no llega al tope (100&nbsp;000 &lt; 520&nbsp;000).', 'Falta 520&nbsp;000 − 100&nbsp;000 = 420&nbsp;000 para el tope, y el 10 % (430&nbsp;000) lo supera.', 'Es el 10 % de la utilidad, pero pasaría el tope (530&nbsp;000 &gt; 520&nbsp;000).', 'Es el tope total, no el aumento.', 'Hay datos suficientes.'],
    paso(1, '10 % de la utilidad y tope') + M('10\\,\\%\\times4\\,300\\,000=430\\,000\\qquad 20\\,\\%\\times2\\,600\\,000=520\\,000') + paso(2, 'Lo que falta para el tope') + M('520\\,000-100\\,000=420\\,000\\lt430\\,000\\Rightarrow\\am{420\\,000}'),
    chips=OK, blk='cie', sim='fin7'))

S260.append(Q('sl', 'sl-fin-25', 9, 'Costo de ventas con sistema periódico', 2, 't-fin-costos', s + '9',
    'Se tienen las siguientes cuentas de la empresa Marquis S.A.C.: descuento por pronto pago recibido S/ 2_000; compras S/ 100_000; devoluciones y rebajas sobre ventas S/ 8_000; ventas diferidas S/ 40_000; inventario inicial de mercadería S/ 20_000; seguros por incendio del local S/ 4_000; fletes sobre compras S/ 1_000; inventario final de mercadería S/ 28_000; devoluciones y rebajas sobre compras S/ 3_000; descuento por pronto pago otorgado S/ 5_000. Respecto a la cifra del costo de ventas, marque la alternativa correcta:',
    ['El costo de ventas es S/ 116_000.', 'El costo de ventas es S/ 118_000.', 'El costo de ventas es S/ 88_000.', 'El costo de ventas es S/ 90_000.', 'Ninguna de las anteriores.'], 2,
    ['Olvida restar el inventario final y suma de más.', 'No resta el inventario final ni los descuentos.', '20&nbsp;000 + 100&nbsp;000 + 1&nbsp;000 − 3&nbsp;000 − 2&nbsp;000 − 28&nbsp;000 = 88&nbsp;000.', 'No resta el pronto pago recibido.', 'La c) es correcta.'],
    paso(1, 'Leer el enunciado') + lect('Entran al costo: <span class="c-ccv">compras, fletes sobre compras, devoluciones y rebajas sobre compras, pronto pago recibido</span> e inventarios. No entran: <span class="u u-ve">devoluciones sobre ventas y pronto pago otorgado</span> (restan ventas), <span class="u u-na">ventas diferidas</span> (pasivo) y <span class="u u-ma">seguros del local</span> (gasto).') + paso(2, 'Costo de ventas') + M('20\\,000+100\\,000+1\\,000-3\\,000-2\\,000-28\\,000=\\am{88\\,000}'),
    chips=OK, blk='cos', sim='fin23'))

S260.append(Q('sl', 'sl-fin-26', 10, 'Saldos al término del ejercicio', 1, 't-fin-cierre', s + '10',
    'Marque la alternativa correcta. Al término de un ejercicio los saldos de las cuentas deben ser los siguientes:',
    ['La cuenta estimación de cuentas de cobranza dudosa debe tener un saldo deudor.', 'La cuenta gasto por dividendos debe tener un saldo deudor.', 'La cuenta resultados acumulados debe tener un saldo deudor.', 'La cuenta resultado del ejercicio debe tener saldo cero.', 'Ninguna de las anteriores.'], 3,
    ['Es Act-: su saldo es acreedor.', 'Los dividendos no son gasto y, tras el cierre, no queda saldo en una cuenta de dividendos.', 'Normalmente es acreedor (utilidades); deudor solo si hay pérdidas acumuladas, no «debe».', 'Es transitoria: tras el cierre queda en cero.', 'La d) es correcta.'],
    paso(1, 'Idea') + '<p>Recuerda qué cuentas son transitorias (Resultado del ejercicio) y cuál es el saldo normal de cada elemento.</p>',
    chips=OK, blk='cie'))

S260.append(Q('sl', 'sl-fin-27', 11, 'Dividendos en acciones', 1, 't-fin-cierre', s + '11',
    'Respecto a los dividendos, marque la alternativa correcta.',
    ['La declaración de dividendos implica el registro de un gasto en el estado de resultados.', 'La repartición de los dividendos en acciones implica un aumento en el capital social de la empresa.', 'La declaración de dividendos implica necesariamente un pago inmediato al accionista.', 'La declaración de dividendos implica un cargo en la cuenta resultado del ejercicio.', 'Ninguna de las anteriores.'], 1,
    ['Los dividendos son reparto de utilidades, no gasto.', 'Se carga Resultados acumulados y se abona Capital social: el capital aumenta.', 'Al declararlos nace un pasivo (dividendos por pagar); el pago puede ser después.', 'El cargo es a Resultados acumulados.', 'La b) es correcta.'],
    paso(1, 'Asiento de dividendos en acciones (ejemplo con S/ 10 000)') + asiento([(1, [('Resultados acumulados', 'Pn', 10000, 0), ('Capital social', 'Pn', 0, 10000)], 'Por la capitalización de utilidades (dividendos en acciones).')]),
    chips=OK, blk='cie', sim='fin13'))

S260.append(Q('sl', 'sl-fin-28', 12, 'CIF sobreaplicado y prorrateo', 2, 't-fin-costos', s + '12',
    'Una empresa utiliza una tasa predeterminada de CIF basada en horas-máquina. Al cierre del periodo, los CIF reales fueron $120_000 y los CIF aplicados fueron $125_000. Si la variación se considera significativa y debe prorratearse, ¿cuál es el efecto del asiento de cierre en la cuenta CIF sobreaplicado? Marque la alternativa correcta.',
    ['Se carga a Inventario de Materias Primas y se abona a CIF aplicados.', 'Se abonan las cuentas de Inventario de Producción en Proceso, Producto Terminado y Costo de Ventas.', 'Se cargan las cuentas de Inventario de Producción en Proceso, Producto Terminado y Costo de Ventas.', 'Se carga el Costo de Ventas y se abona a CIF Control.', 'Ninguna de las anteriores.'], 1,
    ['Las materias primas no reciben CIF.', 'Sobreaplicado: se cargó de más a PP, PT y CV; el ajuste les <b>abona</b> (resta) $5&nbsp;000 en proporción.', 'Cargarles sería para un CIF <b>sub</b>aplicado.', 'Eso aumentaría el costo de ventas y no prorratea.', 'La b) es correcta.'],
    paso(1, 'Tipo de variación') + M('\\text{aplicado }125\\,000>\\text{real }120\\,000\\Rightarrow\\text{sobreaplicado por }5\\,000'),
    chips=OK, blk='cos', sim='fin16'))

S260.append(Q('sl', 'sl-fin-29', 13, 'Prorrateo de CIF sobreaplicado', 2, 't-fin-costos', s + '13',
    'Marque la alternativa correcta. Una empresa presenta los siguientes saldos: CIF reales: S/ 980_000; CIF aplicados: S/ 1_020_000. Saldos antes del ajuste: Producción en Proceso: S/ 200_000; Productos Terminados: S/ 300_000; Costo de Ventas: S/ 500_000. La empresa prorratea la diferencia (significativa) de CIF según saldos de estas cuentas. ¿Cuál es el ajuste correcto?',
    ['Débito: CIF sobreaplicado S/ 40_000; Crédito: Producción en Proceso S/ 8_000, Productos Terminados S/ 12_000, Costo de Ventas S/ 20_000.', 'Débito: Producción en Proceso S/ 8_000, Productos Terminados S/ 12_000, Costo de Ventas S/ 20_000; Crédito: CIF sobreaplicado S/ 40_000.', 'Débito: CIF sobreaplicado S/ 40_000; Crédito: Costo de Ventas S/ 40_000.', 'Faltan más datos.', 'Ninguna de las anteriores.'], 0,
    ['Montos con 20 %, 30 % y 50 %, y al haber (se resta).', 'Signo al revés: sería para un subaplicado.', 'Así se haría si la diferencia no fuera significativa; aquí se pide prorratear.', 'Hay datos suficientes.', 'La a) es correcta.'],
    paso(1, 'Diferencia y proporciones') + M('1\\,020\\,000-980\\,000=40\\,000\\qquad 200\\,000+300\\,000+500\\,000=1\\,000\\,000') + M('\\text{PP }20\\,\\%=8\\,000\\quad\\text{PT }30\\,\\%=12\\,000\\quad\\text{CV }50\\,\\%=20\\,000') + paso(2, 'Asiento') + asiento([(1, [('CIF sobreaplicado', 'Act-', 40000, 0), ('Productos en proceso', 'Act', 0, 8000), ('Productos terminados', 'Act', 0, 12000), ('Costo de ventas', 'Gas', 0, 20000)], 'Por prorratear el CIF sobreaplicado según los saldos.')]),
    chips=OK, blk='cos', sim='fin16'))

S260.append(Q('sl', 'sl-fin-30', 14, 'Inventario inicial de productos en proceso', 2, 't-fin-costos', s + '14',
    'La empresa EL BOSQUE S.A., dedicada a la fabricación y comercialización de sillas, nos presenta al 30 de junio la información del primer semestre del año 2025 (en soles):' + mini(['Concepto', 'S/'], [
        ['Inventario inicial de materias primas directas al 01/01/25', '3&nbsp;600'], ['Inventario final de materias primas directas (el examen dice «al 31/01/25»)', '4&nbsp;800'], ['Compras de materias primas directas', '160&nbsp;000'],
        ['Mano de obra directa', '76&nbsp;000'], ['Mano de obra indirecta', '68&nbsp;000'], ['Servicios de luz y agua', '20&nbsp;000'], ['Costos diversos de fabricación', '40&nbsp;000'], ['Costo de depreciación de maquinaria', '40&nbsp;000'],
        ['Costo de productos en proceso disponibles', '412&nbsp;000'], ['Costo de productos vendidos', '420&nbsp;000'], ['Gastos de venta', '20&nbsp;000'], ['Gastos de administración', '24&nbsp;000'],
        ['Inventario inicial de productos terminados', '100&nbsp;000'], ['Inventario final de productos terminados', '28&nbsp;000'], ['Ingresos por ventas del semestre', '500&nbsp;000']]) + 'Marque la alternativa correcta. Indicar el valor del inventario inicial de productos en proceso:',
    ['S/ 9_200.', 'S/ 20_000.', 'S/ 24_000.', 'S/ 3_600.', 'Ninguna de las anteriores.'], 0,
    ['412&nbsp;000 − 402&nbsp;800 = 9&nbsp;200.', 'Es la luz y agua.', 'Son los gastos de administración.', 'Es el inventario inicial de materias primas, no de productos en proceso.', 'La a) es correcta.'],
    paso(1, 'MPD utilizada') + M('3\\,600+160\\,000-4\\,800=158\\,800') + paso(2, 'CIF') + M('68\\,000+20\\,000+40\\,000+40\\,000=168\\,000') + paso(3, 'Costo de producción del periodo') + M('158\\,800+76\\,000+168\\,000=402\\,800') + paso(4, 'Despejar el inventario inicial') + M('\\text{II PP}+402\\,800=412\\,000\\Rightarrow\\text{II PP}=\\am{9\\,200}'),
    extra='<div class="warn"><b>Erratas del enunciado:</b> el inventario final de materias primas dice «al 31/01/25» (y el Excel del solucionario, «al 31/12/25»); por el contexto es al 30/06/25. No cambia la respuesta.</div>',
    chips=OK, blk='cos', sim='fin10'))

S260.append(Q('sl', 'sl-fin-31', 15, 'Rotación de activos totales', 2, 't-fin-ratios', s + '15',
    'Las empresas Marcus S.A.C. y Normic S.A.C., ambas pertenecientes al mismo sector económico, le muestran la siguiente información financiera del año 2026:' + mini(['Datos', 'Marcus S.A.C.', 'Normic S.A.C.'], [
        ['Utilidad bruta', '82&nbsp;540', '91&nbsp;500'], ['Devoluciones y rebajas sobre ventas', '4&nbsp;200', '5&nbsp;000'], ['Total pasivo', '46&nbsp;000', '34&nbsp;000'], ['Costo de ventas', '65&nbsp;560', '52&nbsp;800'], ['Patrimonio neto', '76&nbsp;000', '68&nbsp;000']]) + 'Indique la respuesta correcta en relación al ratio de rotación de activos totales:',
    ['Marcus S.A.C. es más eficiente que Normic S.A.C.', 'Normic S.A.C. es más eficiente que Marcus S.A.C.', 'El ratio de rotación de activos totales de Marcus S.A.C. es 1.60 y el de Normic S.A.C. 1.30.', 'El ratio de rotación de activos totales de Normic S.A.C. es igual al de Marcus S.A.C.', 'Ninguna de las anteriores.'], 1,
    ['Marcus rota 1.21 veces, menos que Normic.', 'Normic: 1.41 veces; Marcus: 1.21. Normic genera más ventas por cada sol de activo.', 'Los valores son 1.21 y 1.41.', 'No son iguales.', 'La b) es correcta.'],
    paso(1, 'Ventas netas = utilidad bruta + costo de ventas') + M('\\text{Marcus: }82\\,540+65\\,560=148\\,100\\qquad\\text{Normic: }91\\,500+52\\,800=144\\,300') + '<p>Las devoluciones ya están restadas en las ventas netas: son un distractor.</p>' + paso(2, 'Activos = pasivo + patrimonio') + M('\\text{Marcus: }122\\,000\\qquad\\text{Normic: }102\\,000') + paso(3, 'Rotación') + M('\\frac{148\\,100}{122\\,000}=1.21\\qquad\\frac{144\\,300}{102\\,000}=1.41'),
    extra='<div class="err"><b>En el solucionario oficial (Excel):</b> calcula con otras cifras (ventas 136&nbsp;400 y 142&nbsp;000; utilidad bruta 66&nbsp;640 y 84&nbsp;200), que no son las del enunciado, y obtiene 1.08 y 1.34. Con los datos del examen las rotaciones son 1.21 y 1.41. La alternativa marcada (b) sigue siendo correcta.</div>',
    chips=BAD, blk='rat', sim='ex-fin3-1', simlabel='Ver un ejemplo similar →'))

S260.append(Q('sl', 'sl-fin-32', 16, 'Margen, ROA y ROE con impuesto', 3, 't-fin-ratios', s + '16',
    'Se presenta la siguiente información de la empresa Conexión S.A.C. (importes en soles): ventas netas S/ 146_000; gastos financieros S/ 8_240; ingresos operativos S/ 6_000; total pasivo S/ 38_000; gastos operativos S/ 25_000; total patrimonio S/ 62_000. Teniendo en consideración que Conexión S.A.C. maneja un margen bruto de 48 % y que la tasa del impuesto a la renta es de 29.5 %, marque la alternativa correcta:',
    ['El ratio del costo de ventas sobre ventas netas es 48 %.', 'El ROA es mayor al 35 %.', 'El ROE es menor al 30 %.', 'El ROA es menor que el ROE.', 'Ninguna de las anteriores.'], 3,
    ['Si el margen bruto es 48 %, el costo de ventas es 52 % de las ventas.', 'ROA = 30.20 %.', 'ROE = 48.71 %.', '30.20 % &lt; 48.71 %: verdadera.', 'La d) es correcta.'],
    paso(1, 'Estado de resultados') + eeff('Conexión S.A.C.', 'Estado de resultados · en soles', [
        ('row', 'Ventas netas', 146000, 'c-ing'), ('row', 'Costo de ventas (52 %)', -75920, 'c-gas'), ('sub', 'Utilidad bruta (48 %)', 70080), ('row', 'Gastos operativos', -25000, 'c-gas'), ('row', 'Ingresos operativos', 6000, 'c-ing'),
        ('sub', 'Utilidad operativa', 51080), ('row', 'Gastos financieros', -8240, 'c-gas'), ('sub', 'Utilidad antes de impuestos', 42840), ('row', 'Impuesto a la renta (29.5 %)', -12637.8, 'c-gas'), ('tot', 'Utilidad neta', 30202.2)]) +
    paso(2, 'ROA y ROE') + M('\\text{Activos}=38\\,000+62\\,000=100\\,000') + M('\\text{ROA}=\\frac{30\\,202.20}{100\\,000}=30.20\\,\\%\\qquad\\text{ROE}=\\frac{30\\,202.20}{62\\,000}=48.71\\,\\%'),
    chips=OK, blk='rat', sim='fin21'))

ERR_260 = tbl(['Pregunta', 'El material dice', 'Lo correcto'], [
    ['8', 'Reserva legal «saldo al 1/12/25»', 'Probablemente 1/1/25; no cambia la respuesta'],
    ['13', 'Alternativa a): «S/ 40.000» y «S/ 8.000» (punto como separador)', 'S/ 40 000 y S/ 8 000'],
    ['14', 'Inventario final de materias primas «al 31/01/25» (Excel: «31/12/25»)', 'Al 30/06/25 (primer semestre)'],
    ['15', 'Excel: ventas 136 400 y 142 000; rotaciones 1.08 y 1.34', 'Con el enunciado: 148 100 y 144 300; rotaciones 1.21 y 1.41 (la respuesta b sigue)'],
    ['16', 'Excel muestra la tasa como 0.29', 'Es 29.5 % (el cálculo sí la usa bien)'],
], k=False)

# ---------------------------------------------------------------- EJERCICIOS (seminarios)
EJ = []


def sem(id, num, title, d, teo, src, stem, opts, ok, why, pre='', post='', extra='', blk='cos', sim=None, simlabel='Ver ejemplos similares →', resp=None):
    btns = goto(sim, simlabel) if sim else ''
    return mcq('ej', id, num, title, d, chip('src', src) + WC, teo, btns, stem, opts, ok, why, pre, post, extra, resp=resp, blk=blk)


s1 = 'Seminario 1 2021-1 · Preg. '
s2 = 'Seminario 2 2022-0 · Preg. '
EJ.append(sem('fin1', 1, 'Asiento del costo de ventas', 2, 't-fin-costos', s1 + '1',
    'La empresa Zephyrhills SAC le presenta la siguiente información: compras de mercadería por S/ 150 mil, inventario inicial de mercadería por S/ 100 mil e inventario final de mercadería por S/ 50 mil; fletes sobre compras 0 y devoluciones sobre compras 0. El asiento referido al costo de ventas debe incluir:',
    ['cargo al costo de ventas por S/ 200 mil y abono a mercadería por S/ 50 mil.', 'cargo al costo de ventas por S/ 100 mil y abono a mercadería por S/ 50 mil.', 'abono a compras por S/ 150 mil y cargo a mercadería por S/ 50 mil.', 'ninguna respuesta es correcta.', 'abono a compras por S/ 150 mil y cargo a mercadería por S/ 50 mil.'], 0,
    ['CV = 100 + 150 − 50 = 200; el inventario bajó de 100 a 50, así que Mercaderías se abona por 50.', 'El costo de ventas es 200, no 100.', 'Compras sí se abona por 150, pero Mercaderías se <b>abona</b> (bajó), no se carga.', 'La a) es correcta.', 'Es igual a la c) (el seminario repite la alternativa).'],
    paso(1, 'Costo de ventas') + M('\\text{CV}=100+150-50=\\am{200}\\text{ mil}') + paso(2, 'Asiento (en miles)') + asiento([(1, [('Costo de ventas', 'Gas', 200, 0), ('Compras', 'CCV', 0, 150), ('Mercaderías', 'Act', 0, 50)], 'Por el costo de ventas: se cierra Compras y Mercaderías baja de 100 a 50.')]),
    sim='ex-fin2-1'))

EJ.append(sem('fin2', 2, 'Primo, conversión y costo unitario', 2, 't-fin-costos', s1 + '7',
    'Moderna es una empresa que produce muebles para el hogar. Se sabe que envió a producción S/ 35_000 de materiales directos e incurrió en S/ 10_000 de mano de obra directa. Se devolvió a almacén S/ 4_000 de materiales directos y de estos S/ 2_500 fueron devueltos al proveedor. Los CIF reales ascendían a S/ 2_000. Las unidades producidas fueron 40_000. Marque la opción correcta:',
    ['Los costos primos ascendieron a S/ 41_000 y los de conversión a S/ 11_000.', 'Los materiales directos utilizados ascienden a S/ 28_500.', 'El costo unitario de las unidades producidas asciende a S/ 1.18.', 'El costo de producción asciende a S/ 43_000.', 'Ninguna respuesta es correcta.'], 3,
    ['El primo sí es 41&nbsp;000, pero la conversión es 10&nbsp;000 + 2&nbsp;000 = 12&nbsp;000.', 'Resta dos veces: lo devuelto al proveedor sale del almacén, no de producción. MPD = 31&nbsp;000.', '43&nbsp;000 ÷ 40&nbsp;000 = 1.075 ≈ 1.08.', '31&nbsp;000 + 10&nbsp;000 + 2&nbsp;000 = 43&nbsp;000.', 'La d) es correcta.'],
    paso(1, 'Leer el enunciado') + lect('Enviados a producción <b>35&nbsp;000</b> de MD; <b>devueltos al almacén 4&nbsp;000</b> (salen de producción); de esos, 2&nbsp;500 al proveedor (salen del almacén, no afectan producción). MOD 10&nbsp;000; CIF 2&nbsp;000.') + paso(2, 'Cálculos') + M('\\text{MPD}=35\\,000-4\\,000=31\\,000\\qquad\\text{primo}=41\\,000\\qquad\\text{conversión}=12\\,000') + M('\\text{costo de producción}=31\\,000+10\\,000+2\\,000=\\am{43\\,000}'),
    extra='<div class="warn"><b>Errata del seminario:</b> dice «las unidades producidas fueron S/ 40,000»; son 40 000 unidades.</div>', sim='ex-fin2-1'))

EJ.append(sem('fin3', 3, 'Lo que se carga a productos en proceso', 3, 't-fin-costos', s1 + '8',
    'Empresa Fábrica SAC se dedica a la producción de chocolates y, para su lote de producción para el día de la madre, mandó a producción materiales por S/ 7_500, de los cuales el 80 % son directos. Por otro lado, se sabe que incurrió en mano de obra directa S/ 2_300 y mano de obra indirecta S/ 1_100, así como en otros costos indirectos de fabricación reales por S/ 900. Con los datos brindados hasta este momento, ¿cuál es el monto cargado a productos en proceso?',
    ['S/ 11_800.', 'S/ 8_300.', 'S/ 9_800.', 'S/ 10_900.', 'Ninguna respuesta es correcta.'], 1,
    ['Suma los CIF <b>reales</b>; esos van a CIF control. A productos en proceso se carga el CIF <b>aplicado</b>, que aún no se conoce.', 'MPD 6&nbsp;000 + MOD 2&nbsp;300 = 8&nbsp;300: lo único que se carga directamente a productos en proceso.', 'Toma todos los materiales como directos (7&nbsp;500 + 2&nbsp;300).', 'Suma todos los materiales, la MOD y la MOI.', 'La b) es la que corresponde a «hasta este momento».'],
    paso(1, 'Separar directos e indirectos') + M('\\text{MPD}=80\\,\\%\\times7\\,500=6\\,000\\qquad\\text{MPI}=1\\,500') + paso(2, 'Qué va a productos en proceso') + '<p>Con costeo normal, a productos en proceso van la MPD, la MOD y el CIF <b>aplicado</b> (con la tasa predeterminada). Los CIF reales (MPI 1&nbsp;500, MOI 1&nbsp;100 y otros 900) se acumulan en CIF control. «Hasta este momento» no hay tasa ni CIF aplicado.</p>' + M('6\\,000+2\\,300=\\am{8\\,300}'),
    extra='<div class="warn"><b>Pregunta discutible:</b> si el curso cargara los CIF reales directamente a productos en proceso, la respuesta sería 11&nbsp;800 (a). La frase «con los datos brindados hasta este momento» apunta a la b).</div>', sim='ex-fin2-1'))

EJ.append(sem('fin4', 4, 'CIF sobreestimado', 2, 't-fin-costos', s1 + '9',
    'Kim Tae SAC es una empresa que se dedica a la fabricación de galletas. El contador informa que el CIF aplicado registrado durante el mes fue de S/ 10_000. Luego se da cuenta de que sobreestimaron el CIF en S/ 1_000. Si la materia prima directa utilizada fue de S/ 25_000 y la mano de obra directa utilizada fue de S/ 5_000, marque la afirmación correcta:',
    ['El costo de producción fue de S/ 40_000.', 'El costo de producción fue de S/ 39_000.', 'Los costos de conversión son S/ 15_000.', 'Los costos primos son S/ 34_000.', 'Ninguna respuesta es correcta.'], 1,
    ['Usa el CIF aplicado sin corregir la sobreestimación.', 'CIF real = 10&nbsp;000 − 1&nbsp;000 = 9&nbsp;000; 25&nbsp;000 + 5&nbsp;000 + 9&nbsp;000 = 39&nbsp;000.', 'Conversión = 5&nbsp;000 + 9&nbsp;000 = 14&nbsp;000.', 'Primo = 25&nbsp;000 + 5&nbsp;000 = 30&nbsp;000.', 'La b) es correcta.'],
    paso(1, 'Corregir el CIF') + M('\\text{CIF}=10\\,000-1\\,000=9\\,000') + paso(2, 'Costo de producción') + M('25\\,000+5\\,000+9\\,000=\\am{39\\,000}') + '<p>Si se usara el CIF sin corregir, la a) y la c) serían verdaderas a la vez: otra señal de que hay que corregirlo. Esta pregunta se repitió en el final 2024-1 (preg. 20).</p>'))

EJ.append(sem('fin5', 5, 'Ajuste de la cuenta Mercaderías', 2, 't-fin-costos', s1 + '11',
    'La Cía. HIJ le brinda la siguiente información: saldo inicial de mercaderías por S/ 30_000 al 01.01.20, compras de mercadería por S/ 60_000, se recibió donación de mercadería por S/ 4_000, se entregan mercaderías como donación por S/ 3_000 y se perdió mercadería por S/ 800. Si el inventario final de mercadería es de S/ 40_000, determine el monto a ajustar en la cuenta de mercaderías.',
    ['Se carga la cuenta de mercaderías por S/ 9_800.', 'Se carga la cuenta de mercaderías por S/ 10_200.', 'Se carga la cuenta de mercaderías por S/ 17_800.', 'Se carga la cuenta de mercaderías por S/ 11_800.', 'Ninguna respuesta es correcta.'], 0,
    ['Saldo de Mercaderías antes del ajuste: 30&nbsp;000 + 4&nbsp;000 − 3&nbsp;000 − 800 = 30&nbsp;200; para llegar a 40&nbsp;000 falta cargar 9&nbsp;800.', 'Resta la donación recibida en vez de sumarla.', 'No sale de un planteamiento correcto.', 'No sale de un planteamiento correcto.', 'La a) es correcta.'],
    paso(1, 'Qué pasa por la cuenta Mercaderías (sistema periódico)') + '<p>Las compras van a la cuenta <span class="c-ccv">Compras</span>, no a Mercaderías. Las donaciones y la pérdida sí mueven Mercaderías directamente.</p>' + M('30\\,000+4\\,000-3\\,000-800=30\\,200') + paso(2, 'Ajuste al inventario final') + M('40\\,000-30\\,200=\\am{9\\,800}\\ (\\text{cargo})')))

EJ.append(sem('fin6', 6, 'Venta de un vehículo depreciado', 3, 't-fin-cierre', s1 + '12',
    'El 01 de marzo del 2021 se vende al contado un vehículo propiedad de la empresa en S/ 50_000. El vehículo fue adquirido en S/ 65_000 el 14 de mayo del 2017. Si la tasa de depreciación del vehículo es de 10 % anual, respecto al asiento de venta del activo fijo, marque la afirmación correcta.',
    ['Se debita vehículo y ganancia en venta de activo fijo por S/ 65_000 y S/ 9_916.67, respectivamente.', 'Se carga efectivo y depreciación acumulada por S/ 50_000 y S/ 24_916.67, respectivamente.', 'Se produce una pérdida en venta de activo fijo por S/ 9_916.67.', 'La depreciación acumulada del vehículo al momento de la venta era de S/ 25_458.33.', 'Ninguna respuesta es correcta.'], 1,
    ['El vehículo y la ganancia van al <b>haber</b>, no al debe.', 'Con 46 meses de depreciación (mayo de 2017 a febrero de 2021): 541.67 × 46 = 24&nbsp;916.67.', 'Es una <b>ganancia</b>: se vende en 50&nbsp;000 algo que vale 40&nbsp;083.33 en libros.', 'Serían 47 meses.', 'La b) es correcta.'],
    paso(1, 'Depreciación acumulada') + M('\\frac{65\\,000\\times10\\,\\%}{12}=541.67\\text{ por mes}\\qquad 541.67\\times46=24\\,916.67') + '<p>Se cuenta mayo de 2017 completo (se compró antes del 15) hasta febrero de 2021: 8 + 36 + 2 = 46 meses.</p>' + paso(2, 'Valor en libros y resultado') + M('65\\,000-24\\,916.67=40\\,083.33\\qquad 50\\,000-40\\,083.33=9\\,916.67\\ (\\text{ganancia})') + paso(3, 'Asiento') + asiento([(1, [('Efectivo', 'Act', 50000, 0), ('Depreciación acumulada', 'Act-', 24916.67, 0), ('Vehículos', 'Act', 0, 65000), ('Ganancia en venta de activo fijo', 'Ing', 0, 9916.67)], 'Por la venta al contado del vehículo.')]),
    blk='cie'))

EJ.append(sem('fin7', 7, 'Impuesto, utilidad y reserva legal', 2, 't-fin-cierre', s1 + '15',
    'En el balance constructivo de la empresa Miramar se tiene la siguiente información: la suma del debe y del haber de las columnas del estado de resultados son de S/ 134_000 y S/ 200_000, respectivamente; el saldo inicial de reserva legal es de S/ 18_000; el saldo final de capital social es de S/ 100_000. Si la tasa del impuesto a la renta es de 29.5 % y la reserva legal es de 10 %, marque la afirmación correcta.',
    ['El impuesto a la renta es de S/ 19_400.', 'El incremento de la reserva legal en el periodo es de S/ 2_000.', 'El incremento de la reserva legal en el periodo es de S/ 4_653.', 'La utilidad neta es de S/ 46_500.', 'Ninguna respuesta es correcta.'], 1,
    ['29.5 % × 66&nbsp;000 = 19&nbsp;470.', 'El 10 % sería 4&nbsp;653, pero el tope es 20&nbsp;000 y ya hay 18&nbsp;000: solo caben 2&nbsp;000.', 'Pasa el tope de 20 % del capital.', 'La utilidad neta es 46&nbsp;530.', 'La b) es correcta.'],
    paso(1, 'Utilidad antes de impuestos') + '<p>Debe del estado de resultados = gastos; haber = ingresos.</p>' + M('200\\,000-134\\,000=66\\,000') + paso(2, 'Impuesto y utilidad neta') + M('66\\,000\\times29.5\\,\\%=19\\,470\\qquad 66\\,000-19\\,470=46\\,530') + paso(3, 'Reserva legal') + M('10\\,\\%\\times46\\,530=4\\,653\\qquad\\text{tope: }20\\,000-18\\,000=\\am{2\\,000}'),
    blk='cie', sim='sl-fin-24', simlabel='Parecido a EF 2026-0 · Preg. 8 →'))

EJ.append(sem('fin8', 8, 'Pollo y tomates para sánguches', 2, 't-fin-costos', s2 + '1',
    'Daniel tiene una fuente de soda; el platillo que más se vende son los sánguches de pollo con tomate. Para producirlos, el 2 de enero realizó las siguientes transacciones: (1) compra pollo por S/ 6_000 en efectivo; (2) compra al crédito tomates por S/ 3_000; (3) el 15 de enero, para la preparación de los sánguches se requirió S/ 1_200 en pollo y S/ 300 en tomates. El sueldo del cocinero asciende a S/ 2_000 y se le paga cada mes, de manera puntual, los días 15. Considerando que el objeto de costo es el sánguche, señale el asiento correcto:',
    ['Se carga MPD por S/ 6_000 y se abona efectivo por S/ 6_000.', 'Se carga MPD por S/ 3_000 y se abona proveedores por S/ 3_000.', 'Se carga MOD por S/ 2_000 y se abona PenP por S/ 2_000.', 'Se carga PenP por S/ 1_500 y se abona MPD por S/ 1_500.'], 3,
    ['Al comprar, el pollo entra al almacén como materia prima; recién es «directa» de un sánguche cuando se usa.', 'Igual que la a): la compra va al inventario de materias primas.', 'Al revés: la MOD se carga a productos en proceso.', 'Se usaron 1&nbsp;200 + 300 = 1&nbsp;500 de materia prima en los sánguches: se carga a productos en proceso.'],
    paso(1, 'Idea') + '<p>Con el sánguche como objeto de costo, lo que se le asigna es lo que se <b>usa</b> en él: S/&nbsp;1&nbsp;500 de pollo y tomate, cargados a productos en proceso.</p>',
    extra='<div class="warn"><b>Pregunta discutible:</b> si «MPD» se entiende como el nombre de la cuenta de inventario, la a) y la b) también describen bien las compras. La d) es la única que trata el costo del sánguche, que es lo que pide el enunciado.</div>'))

EJ.append(sem('fin9', 9, 'Alquiler de diez meses', 1, 't-pc-casos', s2 + '2',
    'La empresa ABC SAC alquila el local donde realiza sus operaciones. El 1 de mayo de 2022 se hizo el pago por 10 meses por S/ 35_000. Al 31.12.22 usted ha encontrado que el gasto por alquiler ha sido registrado por S/ 35_000. Señale el asiento de ajuste correspondiente:',
    ['Se carga gasto por alquiler por S/ 35_000 y se abona alquiler contratado por adelantado por S/ 35_000.', 'Se carga alquiler contratado por adelantado por S/ 28_000 y se abona gasto por alquiler por S/ 28_000.', 'Se carga alquiler contratado por adelantado por S/ 7_000 y se abona gasto por alquiler por S/ 7_000.', 'Se carga gasto por alquiler por S/ 7_000 y se abona alquiler contratado por adelantado por S/ 7_500.'], 2,
    ['Duplicaría el gasto.', '28&nbsp;000 es el gasto correcto de 2022, no lo que hay que quitar.', 'Quedan 2 meses sin usar (enero y febrero de 2023): 2 × 3&nbsp;500 = 7&nbsp;000 pasan al activo.', 'No cuadra (7&nbsp;000 contra 7&nbsp;500) y va en sentido contrario.'],
    paso(1, 'Gasto de 2022') + M('\\frac{35\\,000}{10}=3\\,500\\text{ por mes}\\qquad\\text{mayo a diciembre: }8\\times3\\,500=28\\,000') + paso(2, 'Ajuste') + asiento([(1, [('Alquiler contratado por adelantado', 'Act', 7000, 0), ('Gasto por alquiler', 'Gas', 0, 7000)], 'Por los 2 meses de alquiler que corresponden a 2023 (devengado).')]),
    blk='pc', sim='ex-pc5-1'))

EJ.append(sem('fin10', 10, 'Costo de productos terminados y vendidos', 2, 't-fin-costos', s2 + '3',
    'La empresa ABC tiene la siguiente información del periodo que acaba de finalizar (en soles): ventas 400_000; inventario inicial de productos en proceso 32_000; inventario final de productos en proceso 16_000; materia prima directa utilizada 62_000; inventario final de productos terminados 61_000; mano de obra directa utilizada 90_000; inventario inicial de productos terminados 24_000; costos indirectos de fabricación 58_000; gastos operativos 110_000. Señale la alternativa correcta:',
    ['Costo de productos terminados es S/ 242_000.', 'Costo de productos terminados y vendidos es S/ 226_000.', 'Costo de productos terminados y vendidos es S/ 189_000.', 'Todas las anteriores.'], 2,
    ['El costo de productos terminados es 226&nbsp;000.', '226&nbsp;000 es el costo de productos terminados, no el de los vendidos.', 'CV = 24&nbsp;000 + 226&nbsp;000 − 61&nbsp;000 = 189&nbsp;000.', 'Solo la c) es verdadera.'],
    paso(1, 'Costo de producción del periodo') + M('62\\,000+90\\,000+58\\,000=210\\,000') + paso(2, 'Costo de productos terminados') + M('32\\,000+210\\,000-16\\,000=226\\,000') + paso(3, 'Costo de productos vendidos') + M('24\\,000+226\\,000-61\\,000=\\am{189\\,000}'), sim='ex-fin2-1'))

EJ.append(sem('fin11', 11, 'Seguro que empieza en octubre', 2, 't-pc-casos', s2 + '4',
    'El 1 de junio de 2020, la empresa «La Modernísima SA» contrató un seguro anual contra incendio por S/ 6_000. Este seguro entró en vigencia el 1 de octubre, brindando una cobertura de hasta S/ 500_000. Al 31 de diciembre de 2020, el saldo de la cuenta seguros pagados por adelantado y el gasto de seguros es:',
    ['Seguros pagados por adelantado por S/ 2_500 y gastos de seguros por S/ 3_500.', 'Seguros pagados por adelantado por S/ 4_500 y gastos de seguros por S/ 1_500.', 'Seguros pagados por adelantado por S/ 375_000 y gastos de seguros por S/ 125_000.', 'Seguros pagados por adelantado por S/ 3_000 y gastos de seguros por S/ 3_000.'], 1,
    ['Cuenta los meses desde junio (fecha de contrato); el seguro corre desde octubre.', 'Octubre a diciembre: 3 meses × 500 = 1&nbsp;500 de gasto; quedan 4&nbsp;500.', 'Usa la cobertura (500&nbsp;000), que no es lo que se pagó.', 'Supone medio año de vigencia.'],
    paso(1, 'Gasto de 2020') + M('\\frac{6\\,000}{12}=500\\text{ por mes}\\qquad 3\\times500=1\\,500') + '<p>La cobertura de S/&nbsp;500&nbsp;000 es un distractor; la fecha del contrato también: cuenta desde que <b>empieza</b> la vigencia.</p>',
    blk='pc'))

EJ.append(sem('fin12', 12, 'Depreciación con un vehículo vendido', 3, 't-fin-cierre', s2 + '5',
    'Su asistente realizó una revisión al final de las cuentas e identificó que no se había dado de baja al vehículo que fue adquirido el 31 de marzo de 2022 a un costo de S/ 80_000 y vendido al contado el 30 de setiembre a S/ 60_000. Asimismo, se sabe que había más vehículos, que estos fueron adquiridos el 1 de mayo de 2022 y que el periodo de depreciación es 5 años. El saldo al 31.12.22 de los vehículos era de S/ 125_000. Señale la alternativa correcta:',
    ['Al 31 de diciembre de 2022, el gasto por depreciación de los vehículos no vendidos es S/ 6_000.', 'Al 31 de diciembre de 2022, el gasto por depreciación de los vehículos no vendidos es S/ 9_000.', 'Al 31 de diciembre de 2022, el gasto por depreciación de los vehículos no vendidos es S/ 8_000.', 'Al 31 de diciembre de 2022, el gasto por depreciación de los vehículos vendidos es S/ 9_000.'], 0,
    ['Otros vehículos: 125&nbsp;000 − 80&nbsp;000 = 45&nbsp;000; 45&nbsp;000 ÷ 5 = 9&nbsp;000 al año × 8/12 = 6&nbsp;000.', 'Es la depreciación de un año completo; solo corren 8 meses.', 'Es la depreciación del vehículo <b>vendido</b>.', 'El vendido se deprecia 6 meses: 16&nbsp;000 × 6/12 = 8&nbsp;000.'],
    paso(1, 'Separar el vehículo vendido') + M('125\\,000-80\\,000=45\\,000\\ (\\text{no vendidos})') + paso(2, 'Depreciación de mayo a diciembre') + M('\\frac{45\\,000}{5}\\times\\frac{8}{12}=\\am{6\\,000}') + '<p>El vendido: 80&nbsp;000 ÷ 5 × 6/12 = 8&nbsp;000 (abril a setiembre).</p>', blk='cie'))

EJ.append(sem('fin13', 13, 'Dividendos en acciones y por pagar', 2, 't-fin-cierre', s2 + '6',
    'La empresa PIKZEL SAC se encuentra en el cierre del año 2021 y le proporciona los siguientes datos: tiene resultados acumulados por S/ 260_000, de los cuales el 15 % se repartiría como dividendos. De dicho 15 %, el 60 % se repartió en acciones y lo restante quedó pendiente de pago. El asiento correspondiente es:',
    ['Cargo a Dividendos y abono a dividendos por pagar por S/ 23_400.', 'Cargo a Resultados acumulados y abono a Capital social por S/ 39_000.', 'Cargo a Resultados acumulados y abono a Capital social por S/ 23_400.', 'Ninguna de las anteriores.'], 2,
    ['Lo pendiente de pago es el 40 %: 15&nbsp;600.', '39&nbsp;000 es el total de dividendos; solo el 60 % va a capital.', '60 % × 39&nbsp;000 = 23&nbsp;400 en acciones: se capitalizan.', 'La c) es correcta.'],
    paso(1, 'Montos') + M('15\\,\\%\\times260\\,000=39\\,000\\qquad 60\\,\\%=23\\,400\\ (\\text{acciones})\\qquad 40\\,\\%=15\\,600\\ (\\text{por pagar})') + paso(2, 'Asientos') + asiento([(1, [('Resultados acumulados', 'Pn', 23400, 0), ('Capital social', 'Pn', 0, 23400)], 'Por los dividendos en acciones.'), (2, [('Resultados acumulados', 'Pn', 15600, 0), ('Dividendos por pagar', 'Pas', 0, 15600)], 'Por los dividendos en efectivo pendientes de pago.')]),
    blk='cie'))

EJ.append(sem('fin14', 14, 'Venta de acciones de inversión', 1, 't-fin-cierre', s2 + '7',
    'La empresa INVERSUR compra 1_000 acciones de UNACEM a S/ 12 cada una. Al cabo de un mes vende el 40 % de las acciones a S/ 15 cada una. Respecto de la operación de venta, marque la respuesta correcta:',
    ['Obtiene ganancia en venta de S/ 7_200.', 'El saldo de la cuenta Inversiones es S/ 6_000.', 'El costo de las acciones vendidas fue de S/ 4_800.', 'La operación arroja una utilidad de S/ 3_000.'], 2,
    ['La ganancia es 6&nbsp;000 − 4&nbsp;800 = 1&nbsp;200; 7&nbsp;200 es el saldo que queda.', 'Quedan 600 × 12 = 7&nbsp;200; 6&nbsp;000 es lo cobrado.', '400 × 12 = 4&nbsp;800.', 'No sale de los datos (sería 1&nbsp;000 × 3).'],
    paso(1, 'Cálculos') + M('400\\times12=4\\,800\\ (\\text{costo})\\qquad 400\\times15=6\\,000\\ (\\text{cobro})\\qquad\\text{ganancia}=1\\,200'),
    blk='cie'))

EJ.append(sem('fin15', 15, 'Vehículo vendido sin ganancia ni pérdida', 3, 't-fin-cierre', s2 + '8',
    'El 1 de junio de 2020 la empresa DLM vendió un vehículo en efectivo sin generar utilidad ni pérdida. Este vehículo fue adquirido el 1 de enero de 2017 por S/ 35_000; se le estimó una vida útil de 5 años con un valor de rescate de S/ 4_200. Señale la alternativa correcta:',
    ['El asiento de registro de la venta carga efectivo y acredita depreciación acumulada y vehículos.', 'La depreciación acumulada al momento de la venta fue S/ 21_560.', 'La venta fue por S/ 30_800.', 'Ninguna de las anteriores.'], 3,
    ['La depreciación acumulada (Act-) se <b>carga</b> al dar de baja el vehículo, no se acredita.', 'Serían 42 meses (3.5 años); del 1/1/2017 al 1/6/2020 hay 41 meses: 21&nbsp;046.67.', '30&nbsp;800 es la base depreciable (35&nbsp;000 − 4&nbsp;200), no el precio de venta.', 'Ninguna de las tres es correcta.'],
    paso(1, 'Depreciación') + M('\\frac{35\\,000-4\\,200}{5}=6\\,160\\text{ al año}\\qquad 6\\,160\\times\\frac{41}{12}=21\\,046.67') + paso(2, 'Precio de venta sin ganancia ni pérdida') + M('35\\,000-21\\,046.67=13\\,953.33'),
    extra='<div class="warn"><b>Ojo con los meses:</b> enero de 2017 a mayo de 2020 son 41 meses. Si se contara junio, serían 42 y la b) sería verdadera; pero el 1 de junio el vehículo ya se vendió.</div>', blk='cie'))

EJ.append(sem('fin16', 16, 'Prorrateo con signo', 3, 't-fin-costos', s2 + '9',
    'La empresa BCS EIRL le presenta la siguiente información sobre sus costos al cierre del año 2021: CIF real 4_200; CIF sobreaplicado 1_200; inventario final de productos en proceso 350; inventario inicial de productos en proceso 220; costo de ventas 1_890; inventario inicial de productos terminados 860; inventario final de productos terminados 1_000. La empresa ha adoptado el método del prorrateo del CIF. Señale la alternativa correcta:',
    ['El importe prorrateado requiere un cargo a la cuenta Productos en proceso por S/ 130.', 'El importe prorrateado requiere un cargo a la cuenta Productos terminados por S/ 370.', 'El importe prorrateado requiere un cargo a la cuenta Costo de ventas por S/ 540.', 'Ninguna de las anteriores.'], 3,
    ['El monto (130) está bien, pero el sobreaplicado se <b>abona</b>, no se carga.', 'El monto (370) está bien, pero también es un abono.', 'A costo de ventas le tocan 700, y también es abono.', 'Las tres dicen «cargo»: ninguna es correcta.'],
    paso(1, 'Proporciones con los saldos finales') + M('350+1\\,000+1\\,890=3\\,240') + M('\\text{PP}=\\tfrac{350}{3\\,240}\\times1\\,200=129.63\\quad\\text{PT}=\\tfrac{1\\,000}{3\\,240}\\times1\\,200=370.37\\quad\\text{CV}=\\tfrac{1\\,890}{3\\,240}\\times1\\,200=700') + paso(2, 'Sentido del ajuste') + '<p>Sobreaplicado: se cargó de más; el ajuste <b>abona</b> PP, PT y CV.</p>', sim='sl-fin-29', simlabel='Parecido a EF 2026-0 · Preg. 13 →'))

EJ.append(sem('fin17', 17, 'Reserva legal con impuesto', 2, 't-fin-cierre', s2 + '10',
    'Skyler está revisando los registros de su car wash. Ha notado que el saldo inicial de la reserva legal es S/ 25_000 y del capital social es S/ 350_000. Asimismo, ha confirmado que la utilidad antes del impuesto a la renta es de S/ 580_000. La tasa del IR es 29.5 % y la de la RL es 10 %. Señale la alternativa correcta:',
    ['Se debe registrar la reserva legal por S/ 40_890.', 'Se debe registrar la reserva legal por S/ 45_000.', 'Se debe registrar la reserva legal por S/ 45_890.', 'Ninguna de las anteriores.'], 0,
    ['UN = 408&nbsp;900; 10 % = 40&nbsp;890, que cabe en el tope (faltan 45&nbsp;000).', '45&nbsp;000 es lo que falta para el tope; el 10 % es menor.', 'No sale de un planteamiento correcto.', 'La a) es correcta.'],
    paso(1, 'Utilidad neta') + M('580\\,000\\times(1-0.295)=408\\,900') + paso(2, 'Reserva y tope') + M('10\\,\\%\\times408\\,900=40\\,890\\qquad 20\\,\\%\\times350\\,000-25\\,000=45\\,000') + '<p>Como 40&nbsp;890 &lt; 45&nbsp;000, se registran S/&nbsp;40&nbsp;890.</p>',
    blk='cie', sim='sl-fin-24', simlabel='Parecido a EF 2026-0 · Preg. 8 →'))

EJ.append(sem('fin18', 18, 'Prorrateo de CIF subaplicado', 3, 't-fin-costos', s2 + '11',
    'La empresa XYZ se dedica a la producción de rabanitos enlatados y el contador le ha proporcionado la siguiente información: saldo de productos en proceso S/ 22_000; saldo de productos terminados S/ 63_000; saldo de costo de ventas S/ 55_000. Se sabe además que el CIF aplicado fue S/ 32_000, que la depreciación de la maquinaria de producción del periodo fue S/ 8_000, que los gastos de luz, agua y teléfono (LAT) del periodo fueron S/ 5_000 (40 % producción y 60 % administración), la MPI fue S/ 11_000 y la MOI S/ 16_000; asimismo, que la depreciación del vehículo del contador fue de S/ 5_000. Marque la respuesta correcta:',
    ['El saldo final de los productos en proceso es S/ 22_876.', 'El saldo final de los productos terminados es S/ 40_488.', 'El saldo final del costo de venta es S/ 58_929.', 'La suma del saldo final de los productos en proceso y de los productos terminados es S/ 88_036.'], 3,
    ['PP queda en 22&nbsp;785.71.', 'PT queda en 65&nbsp;250.', 'CV queda en 56&nbsp;964.29.', '22&nbsp;785.71 + 65&nbsp;250 = 88&nbsp;035.71 ≈ 88&nbsp;036.'],
    paso(1, 'CIF real (solo lo de fábrica)') + M('8\\,000+40\\,\\%(5\\,000)+11\\,000+16\\,000=37\\,000') + '<p>La depreciación del vehículo del contador y el 60 % de LAT son gastos de administración.</p>' + paso(2, 'Subaplicado y prorrateo') + M('37\\,000-32\\,000=5\\,000\\qquad 22\\,000+63\\,000+55\\,000=140\\,000') + M('\\text{PP}+\\tfrac{22}{140}(5\\,000)=22\\,785.71\\quad\\text{PT}+\\tfrac{63}{140}(5\\,000)=65\\,250\\quad\\text{CV}+\\tfrac{55}{140}(5\\,000)=56\\,964.29'),
    extra='<div class="warn"><b>Errata del seminario:</b> dice «inventario final de costo de ventas»; el costo de ventas no es un inventario, es un saldo.</div>', sim='sl-fin-29', simlabel='Parecido a EF 2026-0 · Preg. 13 →'))

EJ.append(sem('fin19', 19, 'Cuáles son CIF', 2, 't-fin-costos', s2 + '13',
    'La empresa XYZ se dedica a la producción y comercialización de compota de fruta. Conceptos de enero a marzo de 2022 (en soles): frutas 16_500; fletes de distribución de productos 6_000; impuesto predial del local de ventas 1_100; suministros de planta utilizados 700; agua del área administrativa 800; agua del área de producción 1_100; supervisor de planta 2_200; sueldo del gerente general 5_000; electricidad de fábrica 2_100; mano de obra directa 10_000; personal de mantenimiento de fábrica 6_000; comisión de vendedores 3_100; seguro de planta 3_000; lubricantes de maquinarias de planta 180; depreciación de la máquina de producción 500. Señale el importe de los costos indirectos de fabricación:',
    ['S/ 17_000', 'S/ 16_680', 'S/ 20_480', 'S/ 15_780', 'N/A'], 3,
    ['No sale de la suma de los conceptos de fábrica.', 'No sale de la suma de los conceptos de fábrica.', 'No sale de la suma de los conceptos de fábrica.', 'Suma de los 8 conceptos de planta que no son MPD ni MOD.', 'La d) es correcta.'],
    paso(1, 'Elegir solo lo de fábrica que no es MPD ni MOD') + M('700+1\\,100+2\\,200+2\\,100+6\\,000+3\\,000+180+500=\\am{15\\,780}') + '<p>Frutas = MPD; mano de obra directa = MOD; lo de ventas y administración es gasto.</p>'))

EJ.append(sem('fin20', 20, 'Depreciación de tres activos', 3, 't-fin-cierre', s2 + '14',
    'Se muestra información de los activos fijos del año 2021:' + mini(['Activo fijo', 'Costo histórico', 'Valor de rescate', 'Vida útil (el seminario dice «tasa anual o número de años»)', 'Dep. acumulada al 2020'], [
        ['Inmuebles', '1&nbsp;850&nbsp;000', '200&nbsp;000', '30', '275&nbsp;000'], ['Muebles y enseres', '50&nbsp;000', '5&nbsp;000', '10', '0'], ['Maquinaria y equipos', '600&nbsp;000', '30&nbsp;000', '12', '237&nbsp;500']]) + 'Los muebles y enseres fueron adquiridos el 1/02/21. Señale la respuesta <b>incorrecta</b>:',
    ['Se carga la depreciación acumulada de muebles y enseres por S/ 4_125 y se abona el gasto por depreciación del vehículo por S/ 4_125.', 'El gasto de 2021 por la depreciación de los muebles y enseres y la maquinaria y equipos es de S/ 51_625.', 'Al 31 de diciembre de 2021 la suma de la depreciación acumulada de los activos fijos es de S/ 619_125.', 'Se debita gasto por depreciación de inmueble por S/ 55_000 y se acredita depreciación acumulada de inmuebles por S/ 55_000.'], 0,
    ['<b>Esta es la incorrecta</b>: el asiento está al revés (se carga el gasto y se abona la depreciación acumulada) y habla de un vehículo que no existe.', 'Verdadera: 4&nbsp;125 + 47&nbsp;500 = 51&nbsp;625.', 'Verdadera: 330&nbsp;000 + 4&nbsp;125 + 285&nbsp;000 = 619&nbsp;125.', 'Verdadera: (1&nbsp;850&nbsp;000 − 200&nbsp;000) ÷ 30 = 55&nbsp;000.'],
    paso(1, 'Leer la tabla') + '<p>El seminario pone «30 %», «10 %» y «12 %», pero las alternativas solo cuadran si son <b>años de vida útil</b>. Con tasas, ninguna alternativa sería verdadera.</p>' + paso(2, 'Depreciación de 2021') + M('\\text{Inmuebles: }\\tfrac{1\\,650\\,000}{30}=55\\,000\\quad\\text{Muebles: }\\tfrac{45\\,000}{10}\\times\\tfrac{11}{12}=4\\,125\\quad\\text{Maquinaria: }\\tfrac{570\\,000}{12}=47\\,500') + paso(3, 'Depreciación acumulada al 31/12/21') + M('330\\,000+4\\,125+285\\,000=619\\,125'),
    resp='a) es la afirmación incorrecta (el asiento está invertido y menciona un vehículo).', extra='<div class="warn"><b>Errata del seminario:</b> la columna dice «%», pero son años de vida útil.</div>', blk='cie'))

EJ.append(sem('fin21', 21, 'Márgenes e impuesto', 2, 't-fin-ratios', s2 + '15',
    'La empresa BBFF realizó ventas en el ejercicio por S/ 550_000, de las cuales el 60 % fueron cobradas. El costo de ventas ascendió a S/ 185_000 y los gastos operativos a S/ 155_000. Se sabe que los gastos financieros fueron S/ 35_000. Considere la tasa del impuesto a la renta de 29.5 %. Marque la afirmación correcta:',
    ['El ratio del margen bruto es 62 %.', 'El ratio del margen operativo es 35 %.', 'Para el registro del impuesto a la renta se carga a resultado del ejercicio y se abona a tributos por pagar por S/ 51_265.', 'Ninguna de las anteriores.'], 3,
    ['Margen bruto = 365&nbsp;000 ÷ 550&nbsp;000 = 66.36 %.', 'Margen operativo = 210&nbsp;000 ÷ 550&nbsp;000 = 38.18 %.', 'El impuesto es 51&nbsp;625 (la alternativa invierte dos cifras).', 'Ninguna es correcta.'],
    paso(1, 'Estado de resultados') + eeff('BBFF', 'Estado de resultados · en soles', [('row', 'Ventas', 550000, 'c-ing'), ('row', 'Costo de ventas', -185000, 'c-gas'), ('sub', 'Utilidad bruta', 365000), ('row', 'Gastos operativos', -155000, 'c-gas'), ('sub', 'Utilidad operativa', 210000), ('row', 'Gastos financieros', -35000, 'c-gas'), ('sub', 'Utilidad antes de impuestos', 175000), ('row', 'Impuesto a la renta (29.5 %)', -51625, 'c-gas'), ('tot', 'Utilidad neta', 123375)]) + '<p>Que se cobrara el 60 % no cambia las ventas (devengado): es un distractor.</p>',
    blk='rat'))

EJ.append(sem('fin22', 22, 'Intereses de un préstamo en cuotas', 2, 't-pc-casos', s2 + '16',
    'La empresa ABC SAC obtuvo un préstamo de S/ 380_000 el 2 de octubre de 2021 con una tasa de interés mensual sobre el préstamo de 1.5 %. Se sabe que el préstamo y el interés se pagarán cada fin de mes a partir del 31 de diciembre de 2021 en 5 cuotas iguales. Marque la opción correcta:',
    ['El préstamo por pagar asciende a S/ 385_700.', 'El gasto por intereses del 2021 asciende a S/ 28_500.', 'El gasto por intereses del 2021 asciende a S/ 17_100.', 'Ninguna de las anteriores.'], 2,
    ['El préstamo es 380&nbsp;000; el interés va aparte, como gasto financiero.', 'Son 5 meses de interés; en 2021 solo corren 3.', 'Octubre, noviembre y diciembre: 3 × 5&nbsp;700 = 17&nbsp;100.', 'La c) es correcta.'],
    paso(1, 'Interés devengado en 2021') + M('380\\,000\\times1.5\\,\\%=5\\,700\\text{ por mes}\\qquad 3\\times5\\,700=\\am{17\\,100}') + '<p>Se aproxima del 2 de octubre al 31 de diciembre como 3 meses; hasta la primera cuota el saldo sigue siendo 380&nbsp;000.</p>',
    blk='pc'))

EJ.append(sem('fin23', 23, 'Costo de ventas con un pronto pago sin aclarar', 3, 't-fin-costos', s2 + '17',
    'La empresa Rechanfles tiene un inventario inicial de mercadería de S/ 140_000. Se sabe que las compras de mercadería ascendieron a S/ 50_000, los fletes sobre ventas fueron de S/ 3_000, las devoluciones y rebajas sobre compras S/ 4_500, los descuentos por pronto pago S/ 5_000 y las devoluciones y rebajas sobre ventas S/ 2_000. Asimismo, el inventario final de mercadería fue de S/ 14_500.',
    ['El costo de ventas es de S/ 170_500.', 'El costo de ventas es de S/ 171_000.', 'El costo de ventas es de S/ 173_500.', 'El costo de ventas es de S/ 178_500.'], 1,
    ['No sale de un planteamiento correcto.', '140&nbsp;000 + 50&nbsp;000 − 4&nbsp;500 − 14&nbsp;500 = 171&nbsp;000, tomando el pronto pago como <b>otorgado</b> (resta ventas, no costo).', 'Suma por error los fletes sobre ventas, que son gasto de ventas.', 'No sale de un planteamiento correcto.'],
    paso(1, 'Qué entra al costo de ventas') + '<p>Fletes sobre <b>ventas</b> y devoluciones sobre <b>ventas</b> no entran. El pronto pago no dice si es recibido u otorgado: si fuera recibido, el costo sería 166&nbsp;000, que no está entre las alternativas; por eso se toma como otorgado.</p>' + M('140\\,000+50\\,000-4\\,500-14\\,500=\\am{171\\,000}'),
    extra='<div class="warn"><b>Pregunta discutible:</b> con el criterio del curso, el pronto pago <b>obtenido</b> resta en el costo de ventas. Como el enunciado no lo aclara y 166&nbsp;000 no está, se elige la b). En el examen, lee bien si dice «recibido» u «otorgado» (en 2026-0, preg. 9, sí lo decía).</div>', sim='sl-fin-25', simlabel='Parecido a EF 2026-0 · Preg. 9 →'))

ERR_SEM = tbl(['Ejercicio', 'El seminario dice', 'Lo correcto'], [
    ['1', 'Las alternativas c) y e) son iguales', 'Se toma solo una vez; la correcta es la a)'],
    ['2', '«Las unidades producidas fueron S/ 40,000»', '40 000 unidades'],
    ['3, 8 y 23', 'Enunciados que admiten dos lecturas', 'Se explica la lectura elegida en cada uno'],
    ['18', '«Inventario final de costo de ventas»', 'Saldo de costo de ventas'],
    ['20', 'Columna «tasa anual» con 30 %, 10 % y 12 %', 'Son años de vida útil (30, 10 y 12)'],
    ['21', 'Alternativa c): impuesto de S/ 51,265', 'S/ 51 625 (cifras invertidas)'],
    ['—', 'El seminario 2 salta de la pregunta 11 a la 13', 'No hay pregunta 12'],
], k=False)

# ---------------------------------------------------------------- EJEMPLOS
EXT = []


def ext(id, num, title, d, teo, enun, sol, resp):
    EXT.append(article('ext', id, head(num, title, d, '', teo, goto(teo.split()[0], 'Ver la teoría ↑')), enun, sol, resp))


ext('ex-t-fin-mapa', 'T1', 'Clasificar preguntas por bloque', 1, 't-fin-mapa', '¿A qué bloque del final pertenece cada pregunta? (a) «¿Qué cuenta queda abierta después del cierre?» (b) «Calcule el costo de conversión.» (c) «¿Qué empresa tiene mejor periodo de cobro?» (d) «¿Qué principio se incumple si se registra un adelanto como venta?»',
    paso(1, 'Clasificar') + '<ul><li>(a) Cierre.</li><li>(b) Costos de producción.</li><li>(c) Análisis financiero (ratios de gestión).</li><li>(d) PCGA (realización).</li></ul>', '(a) cierre · (b) costos · (c) ratios · (d) PCGA.')
ext('ex-t-fin-estrategia', 'T2', '¿Arriesgar o dejar en blanco?', 2, 't-fin-estrategia', 'En un final de 4 alternativas con +1.25 y −0.25, una alumna está segura de 11 preguntas, puede descartar 2 alternativas en 3 preguntas y no sabe nada de 2. ¿Cuál es su puntaje esperado si responde todo?',
    paso(1, 'Valor esperado de cada grupo') + M('11\\times1.25=13.75') + M('3\\times\\left(\\tfrac12\\cdot1.25-\\tfrac12\\cdot0.25\\right)=3\\times0.50=1.50') + M('2\\times\\left(\\tfrac14\\cdot1.25-\\tfrac34\\cdot0.25\\right)=2\\times0.125=0.25') + paso(2, 'Total') + M('13.75+1.50+0.25=\\am{15.50}') + '<p>Si dejara en blanco las 5 dudosas, esperaría 13.75: responder todo le da, en promedio, 1.75 puntos más.</p>', '15.50 puntos esperados (contra 13.75 si deja 5 en blanco).')
ext('ex-t-fin-costos', 'T3', 'Del costo de producción al costo de ventas', 2, 't-fin-costos', 'MPD S/ 40_000, MOD S/ 25_000, CIF S/ 15_000. Productos en proceso: inicial 6_000, final 9_000. Productos terminados: inicial 12_000, final 10_000. Halle el costo primo, el de conversión, el COPT y el costo de ventas.',
    paso(1, 'Primo y conversión') + M('40\\,000+25\\,000=65\\,000\\qquad 25\\,000+15\\,000=40\\,000') + paso(2, 'CPP, COPT y CV') + M('\\text{CPP}=80\\,000\\qquad\\text{COPT}=6\\,000+80\\,000-9\\,000=77\\,000') + M('\\text{CV}=12\\,000+77\\,000-10\\,000=\\am{79\\,000}'), 'Primo 65 000; conversión 40 000; COPT 77 000; CV 79 000.')
ext('ex-t-fin-cvu', 'T4', 'Punto de equilibrio y utilidad neta meta', 2, 't-fin-cvu', 'Precio S/ 80, costo variable S/ 50, costos fijos S/ 60_000, impuesto 30 %. (a) Punto de equilibrio en unidades y en soles. (b) Unidades para una utilidad neta de S/ 14_000.',
    paso(1, 'Punto de equilibrio') + M('\\text{MCu}=30\\qquad\\frac{60\\,000}{30}=2\\,000\\text{ u}\\qquad\\text{RMC}=\\frac{30}{80}=0.375\\qquad\\frac{60\\,000}{0.375}=160\\,000') + paso(2, 'Utilidad neta meta') + M('\\text{UAI}=\\frac{14\\,000}{0.70}=20\\,000\\qquad\\frac{60\\,000+20\\,000}{30}=\\am{2\\,667}\\text{ u}') + '<p>80&nbsp;000 ÷ 30 = 2&nbsp;666.67: se redondea hacia arriba para alcanzar la meta.</p>', '(a) 2 000 u y S/ 160 000 · (b) 2 667 unidades.')
ext('ex-t-fin-ratios', 'T5', 'Decidir con dos ratios', 2, 't-fin-ratios', 'Empresa A: activo corriente 300_000, pasivo corriente 200_000, utilidad neta 45_000, patrimonio 300_000. Empresa B: activo corriente 260_000, pasivo corriente 130_000, utilidad neta 40_000, patrimonio 200_000. ¿Quién tiene mejor liquidez corriente y quién mejor ROE?',
    paso(1, 'Liquidez corriente') + M('A:\\ \\frac{300\\,000}{200\\,000}=1.50\\qquad B:\\ \\frac{260\\,000}{130\\,000}=2.00') + paso(2, 'ROE') + M('A:\\ \\frac{45\\,000}{300\\,000}=15\\,\\%\\qquad B:\\ \\frac{40\\,000}{200\\,000}=20\\,\\%') + '<p>B gana en las dos, aunque A tenga más utilidad en soles: los ratios comparan en proporción.</p>', 'B tiene mejor liquidez (2.00) y mejor ROE (20 %).')
ext('ex-t-fin-cierre', 'T6', 'Cierre completo en tres asientos', 2, 't-fin-cierre', 'Al cierre hay: Ventas S/ 90_000; Devoluciones sobre ventas S/ 5_000; Costo de ventas S/ 50_000; Gastos operativos S/ 20_000 (el impuesto ya está incluido en los gastos para simplificar). Registre el cierre de ingresos, de gastos y del resultado.',
    paso(1, 'Asientos') + asiento([
        (1, [('Ventas', 'Ing', 90000, 0), ('Devoluciones y rebajas sobre ventas', 'Ing-', 0, 5000), ('Resultado del ejercicio', 'Pn', 0, 85000)], 'Por el cierre de las cuentas de ingresos.'),
        (2, [('Resultado del ejercicio', 'Pn', 70000, 0), ('Costo de ventas', 'Gas', 0, 50000), ('Gastos operativos', 'Gas', 0, 20000)], 'Por el cierre del costo de ventas y los gastos.'),
        (3, [('Resultado del ejercicio', 'Pn', 15000, 0), ('Resultados acumulados', 'Pn', 0, 15000)], 'Por trasladar la utilidad a resultados acumulados.')]) + '<p>Resultado del ejercicio: 85&nbsp;000 − 70&nbsp;000 = 15&nbsp;000 de utilidad; con el asiento 3 queda en cero.</p>', 'Utilidad de S/ 15 000; Resultado del ejercicio queda en cero.')

EXP = []


def exq(id, num, title, d, teo, stem, opts, ok, why, pre, back, blk):
    EXP.append(Q('ex', id, num, title, d, teo, '', stem, opts, ok, why, pre, blk=blk, sim=back, simlabel='Parecido a una pregunta del final ↑'))



exq('ex-fin1-1', '1.1', 'Dos productos y utilidad neta meta', 3, 't-fin-cvu', 'Una empresa vende mochilas (precio S/ 120; costo variable S/ 70) y loncheras (precio S/ 60; costo variable S/ 30). La mezcla es 25 % mochilas y 75 % loncheras. Los costos fijos son S/ 70_000 y se quiere una utilidad neta de S/ 24_500 con impuesto de 30 %. ¿Cuántas loncheras debe vender?',
    ['2_250 loncheras', '3_000 loncheras', '2_025 loncheras', '750 loncheras'], 0,
    ['Total 3&nbsp;000 × 75 % = 2&nbsp;250.', 'Es el total de unidades (mochilas y loncheras).', 'Usa la utilidad neta sin quitarle el impuesto: (70&nbsp;000 + 24&nbsp;500) ÷ 35 = 2&nbsp;700 y 75 % = 2&nbsp;025.', 'Son las mochilas (25 %).'],
    paso(1, 'Margen ponderado') + M('0.25(120-70)+0.75(60-30)=12.5+22.5=35') + paso(2, 'Utilidad antes de impuestos') + M('\\frac{24\\,500}{0.70}=35\\,000') + paso(3, 'Unidades') + M('\\frac{70\\,000+35\\,000}{35}=3\\,000\\ (\\text{total})\\qquad 0.75\\times3\\,000=\\am{2\\,250}'),
    'sl-fin-1', 'cos')

exq('ex-fin2-1', '2.1', 'Utilidad bruta con CIF subaplicado', 2, 't-fin-costos', 'El costo de los productos vendidos es S/ 300_000 y falta incluir CIF subaplicado por S/ 8_000 (no significativo). Las ventas son S/ 450_000 y los gastos operativos S/ 60_000. ¿Cuál es la utilidad bruta?',
    ['S/ 158_000', 'S/ 142_000', 'S/ 82_000', 'S/ 150_000'], 1,
    ['Resta el subaplicado en vez de sumarlo.', 'CV = 300&nbsp;000 + 8&nbsp;000 = 308&nbsp;000; UB = 450&nbsp;000 − 308&nbsp;000 = 142&nbsp;000.', 'Le resta los gastos operativos: es la utilidad operativa.', 'Olvida el ajuste del CIF.'],
    paso(1, 'Corregir el costo de ventas') + '<p>Subaplicado: se cargó de menos al producto; el costo de ventas sube.</p>' + M('300\\,000+8\\,000=308\\,000\\qquad 450\\,000-308\\,000=\\am{142\\,000}'),
    'sl-fin-4', 'cos')

exq('ex-fin3-1', '3.1', 'Rotación de activos con datos escondidos', 2, 't-fin-ratios', 'Empresa P: utilidad bruta 60_000, costo de ventas 90_000, pasivo 40_000, patrimonio 60_000. Empresa Q: utilidad bruta 50_000, costo de ventas 70_000, pasivo 30_000, patrimonio 50_000. ¿Cuál rota más sus activos?',
    ['P, con 1.50', 'Q, con 1.50', 'Iguales, con 1.50', 'P, con 0.60'], 2,
    ['P rota 1.50, pero Q también.', 'Q rota 1.50, pero P también.', 'P: 150&nbsp;000 ÷ 100&nbsp;000 = 1.50; Q: 120&nbsp;000 ÷ 80&nbsp;000 = 1.50.', 'Usa la utilidad bruta en vez de las ventas.'],
    paso(1, 'Ventas netas y activos') + M('P:\\ \\frac{60\\,000+90\\,000}{40\\,000+60\\,000}=1.50\\qquad Q:\\ \\frac{50\\,000+70\\,000}{30\\,000+50\\,000}=1.50'),
    'sl-fin-31', 'rat')

exq('ex-fin4-1', '4.1', 'Reserva legal que ya llegó al tope', 1, 't-fin-cierre', 'Capital social S/ 500_000; reserva legal acumulada S/ 100_000; utilidad neta del año S/ 300_000. ¿Cuánto aumenta la reserva legal?',
    ['S/ 30_000', 'S/ 0', 'S/ 100_000', 'S/ 60_000'], 1,
    ['Es el 10 %, pero la reserva ya está en el tope.', 'Tope = 20 % × 500&nbsp;000 = 100&nbsp;000, y ya se tiene: no aumenta.', 'Es el tope, no el aumento.', 'No sale de las reglas.'],
    paso(1, 'Tope') + M('20\\,\\%\\times500\\,000=100\\,000=\\text{reserva actual}\\Rightarrow\\am{0}'),
    'sl-fin-24', 'cie')

exq('ex-fin5-1', '5.1', 'Liquidez ácida y absoluta', 2, 't-fin-ratios', 'Pasivo corriente 200_000. Efectivo 20_000, inversiones de corto plazo 10_000, cuentas por cobrar netas 130_000, inventarios 120_000, seguros pagados por adelantado 10_000. Marque la correcta.',
    ['Liquidez corriente 1.45, ácida 0.80 y absoluta 0.15.', 'Liquidez corriente 1.40, ácida 0.80 y absoluta 0.15.', 'Liquidez corriente 1.45, ácida 1.40 y absoluta 0.10.', 'Liquidez corriente 1.45, ácida 0.85 y absoluta 0.15.'], 0,
    ['AC = 290&nbsp;000 → 1.45; ácida = 160&nbsp;000 ÷ 200&nbsp;000 = 0.80; absoluta = 30&nbsp;000 ÷ 200&nbsp;000 = 0.15.', 'Olvida los seguros pagados por adelantado en el activo corriente.', 'La ácida no incluye inventarios; la absoluta incluye las inversiones.', 'La ácida no incluye los seguros pagados por adelantado.'],
    paso(1, 'Cálculos') + M('\\frac{290\\,000}{200\\,000}=1.45\\qquad\\frac{20\\,000+10\\,000+130\\,000}{200\\,000}=0.80\\qquad\\frac{30\\,000}{200\\,000}=0.15'),
    'sl-fin-13', 'rat')

exq('ex-fin6-1', '6.1', '¿Qué cuenta se cierra?', 1, 't-fin-cierre', '¿Cuál de estas cuentas queda con saldo cero después del cierre?',
    ['Estimación de cobranza dudosa', 'Dividendos por pagar', 'Gasto por depreciación', 'Ventas diferidas'], 2,
    ['Es Act-: real, queda abierta.', 'Es pasivo: queda abierta.', 'Es gasto (nominal): se cierra contra Resultado del ejercicio.', 'Es pasivo: queda abierta.'],
    paso(1, 'Idea') + '<p>Ojo con los nombres: «Gasto por depreciación» (nominal) se cierra; «Depreciación acumulada» (real) no.</p>',
    'sl-fin-15', 'cie')

exq('ex-fin7-1', '7.1', 'Ingreso devengado no registrado', 2, 't-pc-casos', 'Al cierre no se registraron S/ 6_000 de intereses ganados en diciembre que se cobrarán en enero. ¿Cuál es el efecto?',
    ['Activo subestimado y utilidad subestimada.', 'Pasivo subestimado y utilidad sobreestimada.', 'Activo sobreestimado y utilidad sobreestimada.', 'No hay efecto porque no se cobró.'], 0,
    ['Faltan los intereses por cobrar (activo) y el ingreso: ambos quedan bajos.', 'Eso pasa cuando falta un gasto devengado.', 'Es al revés.', 'Por devengado, el ingreso de diciembre va en diciembre aunque se cobre en enero.'],
    paso(1, 'El asiento que faltó') + asiento([(1, [('Intereses por cobrar', 'Act', 6000, 0), ('Ingresos financieros', 'Ing', 0, 6000)], 'Por los intereses ganados en diciembre.')]),
    'sl-fin-10', 'pc')

exq('ex-fin8-1', '8.1', 'Inventario inicial de productos en proceso', 2, 't-fin-costos', 'MPD utilizada 50_000; MOD 30_000; CIF 20_000; costo de productos en proceso disponibles 112_000; inventario final de productos en proceso 15_000. ¿Cuál es el inventario inicial de productos en proceso y el COPT?',
    ['II 12_000 y COPT 97_000', 'II 12_000 y COPT 85_000', 'II 15_000 y COPT 97_000', 'II 27_000 y COPT 112_000'], 0,
    ['CPP = 100&nbsp;000; II = 112&nbsp;000 − 100&nbsp;000 = 12&nbsp;000; COPT = 112&nbsp;000 − 15&nbsp;000 = 97&nbsp;000.', 'El COPT resta solo el inventario final a lo disponible.', 'Confunde el inventario inicial con el final.', 'No sale de las ecuaciones.'],
    paso(1, 'Ecuaciones') + M('\\text{CPP}=100\\,000\\qquad\\text{II}=112\\,000-100\\,000=12\\,000\\qquad\\text{COPT}=112\\,000-15\\,000=97\\,000'),
    'sl-fin-30', 'cos')

# ---------------------------------------------------------------- ensamblar paneles
PCLINK = '<p>Las preguntas de PCGA de estos exámenes también se explican en el tema «Principios contables».</p>'

EJERCICIOS = legend() + DIFLEG + '''
  <div class="box"><p>Las preguntas de costos, cierre y ratios de los seminarios «pre final» (Seminario 1 de 2021-1 y Seminario 2 de 2022-0). Las de PCGA del Seminario 1 están en el tema «Principios contables» (ejercicios 11 a 18). Los seminarios no traen clave de respuestas: cada alternativa se comprobó y se explica por qué es o no es la correcta.</p></div>
  <div class="box"><h3>Errores encontrados en los seminarios</h3>''' + ERR_SEM + '''</div>
  <div class="jump" aria-label="Ir al ejercicio">''' + ''.join(f'<button class="warnc" data-go="fin{i}">{i}</button>' for i in range(1, 24)) + '</div>\n' + ''.join(EJ)

EJEMPLOS = legend() + DIFLEG + '''
  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero, los ejemplos de la teoría. Después, preguntas nuevas al estilo del final, con su solución y la razón de cada alternativa.</p></div>
  <div class="jump" aria-label="Ir a los ejemplos"><button data-go="grp-final-teo">Teoría</button>''' + ''.join(f'<button data-go="ex-fin{i}-1">{i}.1</button>' for i in range(1, 9)) + '''</div>
  <h2 class="ex-group" id="grp-final-teo">Ejemplos de la teoría</h2>''' + ''.join(EXT) + '''
  <h2 class="ex-group" id="grp-final-prac">Preguntas de práctica al estilo del final</h2>''' + ''.join(EXP)

from s251 import S251, ERR_251

SOLUCIONARIOS = legend() + '''
  <div class="box"><h3>Exámenes finales completos</h3><p>El final 2026-1 (el más reciente), el final 2026-0 (verano) y el final 2025-1, pregunta por pregunta. El de 2026-1 <b>no tiene solucionario oficial</b>: está resuelto aquí con cuidado y se explica por qué cada alternativa incorrecta no lo es. El de 2026-0 trae solucionario oficial (respuestas marcadas en el Word y cálculos en un Excel); se comprobó cada respuesta. El de 2025-1 tampoco tiene solucionario.</p>''' + DIFLEG + '''</div>
  <div class="box"><h3>Clave de respuestas</h3>''' + tbl(['Examen', 'Respuestas'], [
    ['EF 2026-1', '1 a · 2 d · 3 b · 4 a · 5 a · 6 b · 7 b · 8 a · 9 c · 10 b · 11 c · 12 a · 13 c · 14 b · 15 a · 16 b'],
    ['EF 2026-0', '1 a · 2 c · 3 b · 4 a · 5 d · 6 d · 7 c · 8 b · 9 c · 10 d · 11 b · 12 b · 13 a · 14 a · 15 b · 16 d'],
    ['EF 2025-1', '1 e · 2 b · 3 e · 4 e · 5 a · 6 a · 7 c · 8 d · 9 d · 10 c · 11 c · 12 b · 13 c · 14 c · 15 d · 16 d']]) + '''</div>
  <div class="box"><h3>Errores encontrados en el material de 2026-0</h3>''' + ERR_260 + '''</div>
  <div class="box"><h3>Detalles del examen 2025-1</h3>''' + ERR_251 + '''</div>
  <div class="jump" aria-label="Ir a la pregunta"><button class="jump-g" data-go="grp-final-261">EF 2026-1</button><button class="jump-g" data-go="grp-final-260">EF 2026-0</button><button class="jump-g" data-go="grp-final-251">EF 2025-1</button>''' + ''.join(f'<button class="warnc" data-go="sl-fin-{i}">{i}</button>' for i in range(1, 17)) + ''.join(f'<button{" class=\"bad\"" if i == 31 else ""} data-go="sl-fin-{i}">{i - 16}</button>' for i in range(17, 33)) + ''.join(f'<button class="warnc" data-go="sl-fin-{i}">{i - 32}</button>' for i in range(33, 49)) + '''</div>
  <h2 class="ex-group" id="grp-final-261">Examen final 2026-1</h2>
  <p class="grp-note">16 preguntas de 4 alternativas; 1.25 puntos por correcta y −0.25 por incorrecta; 120 minutos; «redondear a la unidad más cercana» y «considerar dos decimales». Sin solucionario oficial.</p>''' + ''.join(S261) + '''
  <h2 class="ex-group" id="grp-final-260">Examen final 2026-0 (verano)</h2>
  <p class="grp-note">16 preguntas de 5 alternativas; 1.25 puntos por correcta y sin puntos en contra; 120 minutos. Con solucionario oficial.</p>''' + ''.join(S260) + '''
  <h2 class="ex-group" id="grp-final-251">Examen final 2025-1</h2>
  <p class="grp-note">16 preguntas de 5 alternativas; 1.25 puntos por correcta y −0.25 por incorrecta; 120 minutos; «redondear al entero más próximo». Sin solucionario oficial.</p>''' + ''.join(S251)

INTERACTIVO = legend() + '''
  <div class="box"><h3>Para practicar</h3><p>Un simulacro con el formato de 2026-1 y una práctica rápida de cálculos. Las preguntas cambian cada vez.</p></div>
  <section class="iw" data-iw="fin-sim" id="iw-fin-sim">
    <h2 class="t-mo">1. Simulacro del examen final</h2>
    <p class="iw-lead">16 preguntas como en 2026-1: 6 de costos y CVU, 4 de PCGA y ajustes, 3 de ratios y 3 de cierre. Cada correcta suma 1.25 y cada incorrecta resta 0.25; en blanco vale 0. Responde y pulsa «Calificar».</p>
    <div class="iw-body"></div>
  </section>
  <section class="iw" data-iw="fin-calc" id="iw-fin-calc">
    <h2 class="t-ve">2. Práctica rápida de cálculos</h2>
    <p class="iw-lead">Punto de equilibrio, utilidad meta con impuesto, costo de ventas, reserva legal con tope, costo de conversión y liquidez, con números nuevos cada vez. Las alternativas incorrectas salen de los errores típicos.</p>
    <div class="iw-body"></div>
  </section>
'''

PANELS = {'teoria': TEORIA, 'ejercicios': EJERCICIOS, 'ejemplos': EJEMPLOS, 'solucionarios': SOLUCIONARIOS, 'interactivo': INTERACTIVO}
COUNT = len(EJ)
