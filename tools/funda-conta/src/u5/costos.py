"""Tema 1 de la Unidad 5: costos de producción (abreviatura co)."""
import re
from lib import *

SUB = 'Clasificación, costo primo, estado de costo, CIF aplicados y empresa industrial'
T = 'costos'
LEG = legend('En «Leer el enunciado», cada color une una frase con el elemento que afecta. Los inventarios de materia prima, productos en proceso y terminados son activos (azul).')


def r2(x):
    return round(x + 1e-9, 2)


# ---------------------------------------------------------------- estado de costo
def estado_costo(caption, small, d, cif_rows=None, check=None, ajuste=None, nota_cif='Costos indirectos de fabricación aplicados (CIF aplicados)', cmp=None):
    """d: iimp, compras, fletes, dev, dpp, ifmp, mod, cif, iipp, ifpp, iipt, ifpt. Devuelve (html, resultados).
    cif_rows: lista (etiqueta, monto) para detallar los CIF reales. ajuste: +sub / −sobre (se suma al CPTV)."""
    g = lambda k: d.get(k, 0)
    netas = g('compras') + g('fletes') - g('dev') - g('dpp')
    disp = g('iimp') + netas
    mpu = disp - g('ifmp')
    cif = g('cif')
    if cif_rows:
        assert abs(sum(m for _, m in cif_rows) - cif) < 0.005
    cprod = mpu + g('mod') + cif
    cproc = g('iipp') + cprod
    cpt = cproc - g('ifpp')
    dispv = g('iipt') + cpt
    cptv = dispv - g('ifpt')
    rows = [('grp', 'Materia prima directa utilizada')]
    rows.append(('row', 'Inventario inicial de materia prima', g('iimp'), 'i1 c-act'))
    if g('fletes') or g('dev') or g('dpp'):
        rows.append(('row', 'Compras de materia prima', g('compras'), 'i1'))
        if g('fletes'):
            rows.append(('row', '(+) Fletes sobre compras', g('fletes'), 'i1'))
        if g('dev'):
            rows.append(('row', '(−) Devoluciones sobre compras', -g('dev'), 'i1'))
        if g('dpp'):
            rows.append(('row', '(−) Descuento por pronto pago obtenido', -g('dpp'), 'i1'))
        rows.append(('row', 'Compras netas', netas, 'i1'))
    else:
        rows.append(('row', 'Compras de materia prima', netas, 'i1'))
    rows.append(('sub', 'Materia prima disponible', disp))
    rows.append(('row', '(−) Inventario final de materia prima', -g('ifmp'), 'i1 c-act'))
    rows.append(('sub', 'Materia prima directa utilizada (MPD)', mpu))
    rows.append(('row', 'Mano de obra directa (MOD)', g('mod')))
    if cif_rows:
        rows.append(('grp', 'Costos indirectos de fabricación reales'))
        for lab, m in cif_rows:
            rows.append(('row', lab, m, 'i1'))
        rows.append(('sub', 'Total CIF', cif))
    else:
        rows.append(('row', nota_cif, cif))
    rows.append(('sub', 'Costo de producción del periodo', cprod))
    rows.append(('row', '(+) Inventario inicial de productos en proceso', g('iipp'), 'c-act'))
    rows.append(('sub', 'Costo de los productos procesados', cproc))
    rows.append(('row', '(−) Inventario final de productos en proceso', -g('ifpp'), 'c-act'))
    rows.append(('sub', 'Costo de los productos terminados (CPT)', cpt, None, 'cpt'))
    rows.append(('row', '(+) Inventario inicial de productos terminados', g('iipt'), 'c-act'))
    rows.append(('sub', 'Productos terminados disponibles para la venta', dispv))
    rows.append(('row', '(−) Inventario final de productos terminados', -g('ifpt'), 'c-act'))
    res = dict(netas=netas, disp=disp, mpu=mpu, cprod=cprod, cproc=cproc, cpt=cpt, dispv=dispv, cptv=cptv, primo=mpu + g('mod'), conv=g('mod') + cif)
    if ajuste is None:
        rows.append(('tot', 'Costo de los productos terminados y vendidos (CPTV)', cptv, 'c-ccv', 'cptv'))
    else:
        rows.append(('sub', 'Costo de los productos terminados y vendidos (antes del ajuste)', cptv, 'c-ccv'))
        rows.append(('row', '(+) CIF subaplicado' if ajuste > 0 else '(−) CIF sobreaplicado', ajuste, 'i1'))
        rows.append(('tot', 'Costo de ventas ajustado', cptv + ajuste, 'c-ccv', 'cva'))
        res['cva'] = cptv + ajuste
    if cmp:
        rows.append(('hl', cmp[0], cmp[1], 'c-ccv', 'cmp'))
        check = (check + ',' if check else '') + ('cptv' if ajuste is None else 'cva') + '=cmp'
    return eeff(caption, small, rows, check=check), res


def er_ind(caption, small, ventas, cv, gop, gfin, tasa, extra=None, k_cv=None, ajuste=None, cv0=None):
    """Estado de resultados de la empresa industrial. Devuelve (html, dict)."""
    ub = ventas - cv
    uo = ub - gop
    uai = uo - gfin
    ir = r2(uai * tasa)
    un = uai - ir
    rows = [('row', 'Ventas netas', ventas, 'c-ing')]
    if ajuste is not None:
        rows.append(('row', 'Costo de ventas antes del ajuste', cv0, 'i1 c-ccv'))
        rows.append(('row', '(+) CIF subaplicado' if ajuste > 0 else '(−) CIF sobreaplicado', ajuste, 'i1 c-ccv'))
    rows.append(('row', '(−) Costo de ventas' + (' ajustado' if ajuste is not None else ''), -cv, 'c-ccv', k_cv))
    rows.append(('sub', 'Utilidad bruta', ub))
    rows.append(('row', '(−) Gastos operativos (administración y ventas)', -gop, 'c-gas'))
    rows.append(('sub', 'Utilidad operativa', uo))
    rows.append(('row', '(−) Gastos financieros', -gfin, 'c-gas'))
    rows.append(('sub', 'Utilidad antes de impuestos', uai))
    rows.append(('row', '(−) Impuesto a la renta (%s %%)' % ('%g' % round(tasa * 100, 2)), -ir, 'c-gas'))
    rows.append(('tot', 'Utilidad neta', un))
    ck = 'cv=%s' % k_cv if k_cv else None
    return eeff(caption, small, rows), dict(ub=ub, uo=uo, uai=uai, ir=ir, un=un)


def cta_t(nom, cls, deb, hab):
    """Cuenta T: deb/hab listas de (ref, monto)."""
    sd, sh = sum(m for _, m in deb), sum(m for _, m in hab)
    s = sd - sh
    sp = lambda L: ''.join('<span><small>%s</small>%s</span>' % (r, f(m)) for r, m in L)
    return ('<div class="cta-t"><div class="t-nom %s">%s</div><div class="t-dh"><span>Debe</span><span>Haber</span></div>'
            '<div class="t-cuerpo"><div class="t-d">%s</div><div class="t-h">%s</div></div>'
            '<div class="t-saldo"><span>%s</span><span>%s</span></div></div>' % (cls, nom, sp(deb), sp(hab), f(s) if s > 0.004 else '', f(-s) if s < -0.004 else '')), s


def ctas(*items):
    return '      <div class="ctas-t">' + ''.join(items) + '</div>'


def ops(alts, ok, why):
    """Alternativas de opción múltiple: alts lista de textos; ok índice; why lista de explicaciones (una por alternativa)."""
    lis = []
    for i, (a, w) in enumerate(zip(alts, why)):
        mark = '<b>%s) %s</b> ✔ ' % ('abcde'[i], a) if i == ok else '%s) %s ✘ ' % ('abcde'[i], a)
        lis.append('<li>%s<br><span class="k-muted">%s</span></li>' % (mark, w))
    return '      <ul class="alts">' + ''.join(lis) + '</ul>'


def enun_ops(txt, alts):
    return txt + '<br>' + '<br>'.join('%s) %s' % ('abcde'[i], a) for i, a in enumerate(alts))


# ================================================================ TEORÍA
def teoria():
    out = [LEG]
    out.append('  <div class="box"><p>En una empresa <b>comercial</b> el costo de ventas sale de comprar y revender mercadería. En una empresa <b>industrial</b> primero hay que <b>fabricar</b>: la materia prima se transforma con mano de obra y con los costos de la planta. Este tema enseña a separar lo que es costo del producto de lo que es gasto, a armar el estado de costo de productos terminados y vendidos, a manejar los CIF aplicados y a registrar todo en el diario.</p></div>')
    out.append(teo_box('t-co-clasif', 'az', '1. Clasificar costos: directo o indirecto, fijo o variable, del producto o del periodo',
        '    <p>Un mismo costo se mira desde tres preguntas distintas. Cada pregunta tiene su propia respuesta; no se mezclan.</p>\n'
        + tabla(['Pregunta', 'Si la respuesta es sí', 'Si es no'], [
            ['¿Se puede identificar con <b>una unidad</b> de producto de forma económica?', '<b>Directo</b> (la tela de una camisa, el sueldo del operario que la cose)', '<b>Indirecto</b> (la luz de la planta, el sueldo del supervisor)'],
            ['¿El total <b>cambia con el volumen</b> producido o vendido?', '<b>Variable</b> (materia prima, comisiones por unidad)', '<b>Fijo</b> (alquiler, depreciación lineal, sueldo fijo)'],
            ['¿Se incurre <b>para fabricar</b> (en la planta)?', '<b>Costo del producto</b> o inventariable: se acumula en los inventarios y se vuelve costo de ventas cuando se vende', '<b>Costo del periodo</b> o gasto: administración y ventas; va directo al estado de resultados']]),
        steps=['Pregunta primero <b>dónde</b> se usa: planta (costo del producto) u oficina y ventas (gasto del periodo).',
               'Si es de planta, pregunta si se identifica con la unidad: directo (MPD o MOD) o indirecto (CIF).',
               'Aparte, pregunta si el total sube cuando se produce más: variable o fijo. Esto se usa en costo-volumen-utilidad.',
               'Si un gasto se reparte (por ejemplo, luz 90 % planta y 10 % oficina), cada parte va a su lugar: 90 % a CIF y 10 % a gastos operativos.'],
        plan=['<b>Costo no es lo mismo que gasto.</b> El costo del producto «espera» en el inventario; solo pasa al estado de resultados como <span class="c-ccv">costo de ventas</span> cuando el producto se vende.',
              'Trampa clásica: la <b>depreciación de la maquinaria de planta</b> es CIF; la de los <b>muebles de oficina</b> es gasto. El sueldo del <b>gerente de producción o del supervisor</b> es MOI (CIF); el del <b>gerente general</b> o la secretaria, gasto administrativo. El sueldo de los <b>vendedores</b>, gasto de ventas.',
              'Las tres clasificaciones son independientes: la materia prima directa es a la vez <b>directa, variable y parte del costo primo</b>. En el EF 2026-0 marcaron como falsa la frase «un costo directo no puede ser variable y primo en simultáneo».',
              'Fijo o variable se refiere al <b>total</b>. El costo fijo <b>por unidad</b> baja cuando se produce más; el variable por unidad se mantiene.',
              'Ejemplo del EF 2026-1: si cada funda de celular necesita S/ 3 de plástico, ese costo es variable; la suscripción de S/ 10 al mes a la aplicación es fija (se paga igual con 0 o con 100 fundas).'],
        goto='ex-t-co-clasif'))
    out.append(teo_box('t-co-primo', 'mo', '2. Los tres elementos del costo, costo primo y costo de conversión',
        '    <p>Todo lo que cuesta fabricar se agrupa en tres elementos:</p>\n'
        '    <ul><li><b>Materia prima directa (MPD)</b>: lo que forma el producto y se identifica con él (la harina del pan, el algodón de la camisa).</li>'
        '<li><b>Mano de obra directa (MOD)</b>: el sueldo de quienes transforman la materia prima (operarios, técnicos de línea).</li>'
        '<li><b>Costos indirectos de fabricación (CIF)</b>: todo lo demás de la planta: materia prima indirecta (MPI: pegamento, hilo, lubricantes), mano de obra indirecta (MOI: supervisor, vigilante y limpieza de la fábrica, mantenimiento), luz, agua y alquiler de la planta, depreciación de la maquinaria, seguros de la fábrica.</li></ul>\n'
        + math('\\text{Costo primo}=\\az{\\text{MPD}}+\\mo{\\text{MOD}}\\qquad\\text{Costo de conversión}=\\mo{\\text{MOD}}+\\ve{\\text{CIF}}')
        + '\n' + math('\\text{Costo de producción}=\\az{\\text{MPD}}+\\mo{\\text{MOD}}+\\ve{\\text{CIF}}'),
        steps=['Separa cada dato en MPD, MOD o CIF (o gasto, si no es de planta).',
               'Costo primo: suma MPD y MOD. Costo de conversión: suma MOD y CIF.',
               'Si te dan el costo primo o el de conversión y falta un elemento, despeja: por ejemplo, MOD = costo primo − MPD.'],
        plan=['La <b>MOD está en los dos</b>: es «primaria» porque se identifica con el producto y es «de conversión» porque transforma la materia prima. Por eso costo primo + costo de conversión <b>no</b> es el costo de producción: la MOD se contaría dos veces.',
              'La MPD que entra al costo primo es la <b>utilizada</b> (la que se envió a producción), no la comprada: MPD utilizada = inventario inicial de MP + compras netas − inventario final de MP.',
              'La materia prima <b>indirecta</b> y la mano de obra <b>indirecta</b> no entran al costo primo: son CIF.',
              'Si el dato está por horas: costo de MOD por unidad = (sueldo ÷ horas del mes) × horas por unidad. En la PC5 2026-0: 1 596 ÷ 190 = 8.40 por hora; × 2 horas = S/ 16.80 por unidad.'],
        goto='ex-t-co-primo'))
    out.append(teo_box('t-co-estado', 'na', '3. Estado de costo de productos terminados y vendidos',
        '    <p>Los costos viajan por tres «almacenes» (tres cuentas de inventario, todas de activo) hasta llegar al costo de ventas:</p>\n'
        '    <p class="flujo"><b class="c-act">Materia prima</b> → <b class="c-act">Productos en proceso</b> → <b class="c-act">Productos terminados</b> → <b class="c-ccv">Costo de ventas</b></p>\n'
        '    <p>En cada almacén se repite la misma cuenta: <b>lo que había + lo que entró − lo que quedó = lo que salió</b>. El estado de costo es ese cálculo tres veces seguidas:</p>\n'
        + math('\\text{MPD utilizada}=\\text{II MP}+\\text{compras netas}-\\text{IF MP}')
        + '\n' + math('\\text{CPT}=\\text{II PP}+\\underbrace{\\text{MPD}+\\text{MOD}+\\text{CIF}}_{\\text{costo de producción}}-\\text{IF PP}')
        + '\n' + math('\\text{CPTV}=\\text{II PT}+\\text{CPT}-\\text{IF PT}')
        + '\n    <p>Compras netas = compras + fletes sobre compras − devoluciones y rebajas sobre compras − descuentos por pronto pago obtenidos. (II = inventario inicial, IF = inventario final, PP = productos en proceso, PT = productos terminados, CPT = costo de productos terminados, CPTV = costo de productos terminados y vendidos.)</p>',
        steps=['Materia prima utilizada: II MP + compras netas = MP disponible; − IF MP.',
               'Costo de producción del periodo: MPD utilizada + MOD + CIF (aplicados o reales, según pida el formato).',
               '+ II PP = costo de los productos procesados; − IF PP = costo de productos terminados (CPT).',
               '+ II PT = productos terminados disponibles para la venta; − IF PT = costo de productos terminados y vendidos (CPTV).',
               'Si hay diferencia entre CIF reales y aplicados y se lleva al costo de ventas: CV ajustado = CPTV + subaplicación (o − sobreaplicación).'],
        plan=['El <b>inventario final siempre resta</b> y el inicial siempre suma. Es lo que quedó en el almacén: todavía no avanzó al siguiente paso.',
              'El CPTV es el <b>costo de ventas</b> de la empresa industrial: es lo que aparece en el estado de resultados.',
              'Preguntas de examen que despejan: «¿cuál es el inventario final de PP?» (EF 2026-1: 20 000 + 120 000 − 115 000 = 25 000); «¿cuál es el inventario inicial de PP?» (EF 2026-0: costo de productos en proceso disponibles − costo de producción); «¿cuánto fue el CIF?» (PC5 2026-0: costo de productos procesados − II PP − MPD − MOD). Escribe la cascada completa y despeja la casilla que falta.',
              'El estado de costo usa la MPD <b>utilizada</b>, no la comprada, y no incluye gastos de oficina ni de ventas.',
              '<b>Dos formatos que dan el mismo costo de ventas final</b> cuando la diferencia de CIF se lleva al costo de ventas: (A) con <b>CIF aplicados</b> y luego se suma la subaplicación (o se resta la sobreaplicación); (B) con <b>CIF reales</b> directamente (los solucionarios de la PC5 2025-1 y 2026-1 lo hacen así). En (B) el CPT del estado no coincide con el asiento de traslado a PT, porque ese asiento se hizo con CIF aplicados; por eso conviene (A) cuando el formato trae una línea de «ajuste». Usa el que pida la plantilla del examen.'],
        goto='ex-t-co-estado'))
    out.append(teo_box('t-co-cif', 've', '4. CIF reales y CIF aplicados: subaplicación y sobreaplicación',
        '    <p>Muchos CIF reales se conocen recién a fin de mes (el recibo de luz llega después, la depreciación se calcula al cierre). Para no esperar, la empresa <b>estima</b> los CIF con una tasa fijada al inicio y los <b>aplica</b> a la producción a medida que produce.</p>\n'
        + math('\\text{Tasa de aplicación}=\\frac{\\text{CIF presupuestados}}{\\text{base presupuestada}}\\qquad\\ve{\\text{CIF aplicados}}=\\text{tasa}\\times\\text{base real}')
        + '\n    <p>La base puede ser horas de MOD, horas-máquina, unidades o un porcentaje de la MPD utilizada («el CIF aplicado es el 80 % del material directo consumido»). Al cierre se comparan:</p>\n'
        + tabla(['Caso', 'Qué pasó', 'Efecto en el costo de ventas'], [
            ['CIF reales &gt; CIF aplicados', '<b>Subaplicación</b>: se aplicó de menos; el producto quedó «barato»', 'Se <b>suma</b> la diferencia al costo de ventas (la utilidad baja)'],
            ['CIF aplicados &gt; CIF reales', '<b>Sobreaplicación</b>: se aplicó de más', 'Se <b>resta</b> la diferencia del costo de ventas (la utilidad sube)']]),
        steps=['Calcula los CIF aplicados: tasa × base real (o el porcentaje de la MPD utilizada).',
               'Suma los CIF reales: MPI consumida + MOI + luz, agua, alquiler y depreciación de la planta (solo la parte de planta).',
               'Compara: real − aplicado. Positivo: subaplicado; negativo: sobreaplicado.',
               'Cierra las dos cuentas: se carga CIF aplicados y se abona CIF reales por sus saldos; la diferencia va a CIF subaplicado (cargo) o CIF sobreaplicado (abono).',
               'Si la diferencia <b>no es significativa</b>, se lleva toda al costo de ventas. Si <b>es significativa</b>, se prorratea entre PP, PT y costo de ventas según sus saldos.'],
        plan=['Memoriza la dirección con una idea: «sub» = me faltó aplicar → al costo de ventas le falta → se le <b>suma</b>. «Sobre» = apliqué de más → se le <b>resta</b>.',
              'El asiento de una subaplicación no significativa es <b>cargo a Costo de ventas y abono a CIF subaplicado</b> (PC5 2026-0, preg. 3: reales 150 000, aplicados 140 000 → 10 000). El de una sobreaplicación es al revés: cargo a CIF sobreaplicado y abono a Costo de ventas.',
              '<b>Prorrateo</b> (diferencia significativa): cada cuenta recibe la diferencia × (su saldo ÷ suma de saldos de PP, PT y CV). En una sobreaplicación se <b>abonan</b> PP, PT y CV y se carga CIF sobreaplicado (EF 2026-0, preg. 12 y 13).',
              'La tasa no «siempre» se calcula sobre unidades producidas: la base la elige la empresa (horas de MOD, horas-máquina, % de MPD). La PC5 2026-0 marcó esa frase como falsa.',
              'Si el enunciado dice que la diferencia es «no significativa» o «se ajusta contra el costo de ventas», no prorratees.'],
        goto='ex-t-co-cif'))
    out.append(teo_box('t-co-asientos', 'ma', '5. Asientos de la empresa industrial',
        '    <p>Cada paso del flujo es un asiento. Las cuentas de inventario (<span class="c-act">MP, PP, PT</span>) son activos: aumentan por el debe y disminuyen por el haber.</p>\n'
        + tabla(['Operación', 'Debe', 'Haber'], [
            ['Compra de MP', 'Inventario de materia prima', 'Efectivo o Cuentas por pagar comerciales'],
            ['Devolución de MP al proveedor', 'Cuentas por pagar comerciales (o Efectivo)', 'Inventario de materia prima'],
            ['Pago con descuento por pronto pago obtenido', 'Cuentas por pagar comerciales', 'Efectivo y Inventario de materia prima (el descuento)'],
            ['Consumo de MPD', 'Inventario de productos en proceso', 'Inventario de materia prima'],
            ['MOD devengada', 'Inventario de productos en proceso', 'Remuneraciones por pagar (o Efectivo)'],
            ['CIF reales incurridos', 'CIF reales', 'Depreciación acumulada, Remuneraciones por pagar, Cuentas por pagar, MPI…'],
            ['Aplicación de CIF', 'Inventario de productos en proceso', 'CIF aplicados'],
            ['Productos terminados', 'Inventario de productos terminados', 'Inventario de productos en proceso'],
            ['Venta', 'Cuentas por cobrar comerciales', 'Ventas'],
            ['Costo de la venta', 'Costo de ventas', 'Inventario de productos terminados'],
            ['Cierre de CIF (subaplicado)', 'CIF aplicados y CIF subaplicado', 'CIF reales'],
            ['Ajuste no significativo (subaplicado)', 'Costo de ventas', 'CIF subaplicado']]),
        steps=['Sigue el orden del flujo: compra de MP → consumo → MOD → CIF reales → CIF aplicados → traslado a PT → venta y su costo → cierre de CIF → ajuste.',
               'Si un desembolso es mixto (planta y oficina), parte el monto: la parte de planta va a CIF reales y la de oficina a un gasto.',
               'Escribe el elemento de cada cuenta: inventarios <span class="el act">Act</span>, depreciación acumulada <span class="el act">Act-</span>, remuneraciones y cuentas por pagar <span class="el pas">Pas</span>, ventas <span class="el ing">Ing</span>, gastos de oficina y costo de ventas <span class="el gas">Gas</span> (en el curso, CCV queda para las cuentas de compras del sistema periódico).'],
        plan=['<b>Elemento de las cuentas de fabricación</b> (los solucionarios no lo indican; este es el criterio de la página): CIF reales, MOD y CIF subaplicado se marcan <span class="el act">Act</span> porque son costos que se acumulan para volverse inventario; CIF aplicados y CIF sobreaplicado, de saldo acreedor, se marcan <span class="el act">Act-</span>.',
              'En la empresa industrial el <b>descuento por pronto pago obtenido</b> rebaja la materia prima: se abona Inventario de materia prima (solucionario PC5 2026-1). En la empresa comercial del curso se usaba una cuenta CCV.',
              'Los inventarios de la empresa industrial se manejan con <b>sistema permanente</b>: cada movimiento entra y sale de su cuenta de inventario (las PC lo dicen en el enunciado).',
              'Algunos ejercicios «para practicar» registran primero el gasto por naturaleza (Gasto de luz) y luego trasladan la parte de planta a CIF reales en un segundo asiento. Es otra forma válida; el resultado es el mismo. En las PC 2025-1 y 2026-1 se carga CIF reales directamente.',
              'Venta al contado: el criterio del curso es pasar primero por cuentas por cobrar y luego registrar el cobro.'],
        goto='ex-t-co-asientos'))
    out.append(teo_box('t-co-er', 'az', '6. Estado de resultados de la empresa industrial',
        '    <p>Es igual al de una empresa comercial; solo cambia de dónde sale el costo de ventas: es el <span class="c-ccv">costo de productos terminados y vendidos</span>, ajustado por la diferencia de CIF.</p>\n'
        + math('\\text{Utilidad bruta}=\\ve{\\text{Ventas netas}}-\\text{Costo de ventas ajustado}')
        + '\n' + math('\\text{U. operativa}=\\text{U. bruta}-\\ma{\\text{gastos de administración y ventas}}'),
        steps=['Ventas netas − costo de ventas (ajustado) = utilidad bruta.',
               '− gastos operativos (la parte de oficina de luz, alquiler y depreciación, sueldos administrativos y de ventas) = utilidad operativa.',
               '− gastos financieros (intereses) = utilidad antes de impuestos; − impuesto a la renta (la tasa del enunciado) = utilidad neta.'],
        plan=['Los costos de planta <b>no</b> aparecen como gasto: ya están dentro del costo de ventas (o siguen en los inventarios finales).',
              'Sobreaplicación: el costo de ventas baja y la utilidad bruta sube. En el EF 2026-1: 750 000 − (526 600 − 10 200) = 233 600.',
              'Usa la tasa de impuesto del enunciado. En la PC5 2026-1 el enunciado dice 29.5 % aunque la plantilla decía 30 %.'],
        goto='ex-t-co-er'))
    return '\n'.join(out)


# ================================================================ PC5 2026-1, pregunta 2 (datos)
P26 = dict(iimp=40000, compras=280000, dev=15000, dpp=8000, ifmp=35000, horas=9800, tarifa=15, tasa=12,
           cifr=[('Depreciación de maquinaria', 45000), ('Mantenimiento de planta (sueldos indirectos)', 20000), ('Servicios (energía, agua) de fábrica', 35000),
                 ('Materiales indirectos', 15000), ('Supervisión de planta (sueldos indirectos)', 15000)],
           iipp=35000, ifpp=50000, iipt=70000, ifpt=55000, ventas=750000, gop=95000, gfin=8000, tir=0.295)


def sl_pc5_2026_1():
    d = P26
    mod = d['horas'] * d['tarifa']
    cifa = d['horas'] * d['tasa']
    cifr = sum(m for _, m in d['cifr'])
    assert (mod, cifa, cifr) == (147000, 117600, 130000)
    est, r = estado_costo('Manufacturas del Sur S.A.C.', 'Estado de costo de productos terminados y vendidos · del 1 de enero al 31 de diciembre de 2025 · en soles',
                          dict(iimp=d['iimp'], compras=d['compras'], dev=d['dev'], dpp=d['dpp'], ifmp=d['ifmp'], mod=mod, cif=cifa,
                               iipp=d['iipp'], ifpp=d['ifpp'], iipt=d['iipt'], ifpt=d['ifpt']), ajuste=cifr - cifa,
                          cmp=('Comprobación: saldo de la cuenta Costo de ventas en el mayor (asientos 10 y 12)', 526600 + cifr - cifa))
    assert r['mpu'] == 262000 and r['cpt'] == 511600 and r['cptv'] == 526600 and r['cva'] == 539000
    sub = cifr - cifa
    er, e = er_ind('Manufacturas del Sur S.A.C.', 'Estado de resultados · del 1 de enero al 31 de diciembre de 2025 · en soles',
                   d['ventas'], r['cva'], d['gop'], d['gfin'], d['tir'], ajuste=sub, cv0=r['cptv'])
    assert abs(e['un'] - 76140) < 0.01
    pago = d['compras'] - d['dev']
    A = asiento([
        (1, [('Inventario de materia prima', 'act', d['compras'])], [('Cuentas por pagar comerciales', 'pas', d['compras'])], 'Por la compra de MPD al crédito.'),
        (2, [('Cuentas por pagar comerciales', 'pas', d['dev'])], [('Inventario de materia prima', 'act', d['dev'])], 'Por la devolución de materia prima al proveedor.'),
        (3, [('Cuentas por pagar comerciales', 'pas', pago)], [('Efectivo y equivalentes de efectivo', 'act', pago - d['dpp']), ('Inventario de materia prima', 'act', d['dpp'])], 'Por el pago al proveedor con descuento por pronto pago obtenido (rebaja la materia prima).'),
        (4, [('Inventario de productos en proceso', 'act', r['mpu'])], [('Inventario de materia prima', 'act', r['mpu'])], 'Por el consumo de MPD en la producción.'),
        (5, [('Inventario de productos en proceso', 'act', mod)], [('Remuneraciones por pagar', 'pas', mod)], 'Por el devengo de la MOD: %s horas × S/ %s.' % (f(d['horas']), d['tarifa'])),
        (6, [('CIF reales', 'act', cifr)], [('Depreciación acumulada de maquinaria', 'act-', 45000), ('Remuneraciones por pagar', 'pas', 35000), ('Otras cuentas por pagar (servicios)', 'pas', 35000), ('Cuentas por pagar comerciales (materiales indirectos)', 'pas', 15000)], 'Por los CIF reales del periodo.'),
        (7, [('Inventario de productos en proceso', 'act', cifa)], [('CIF aplicados', 'act-', cifa)], 'Por la aplicación de CIF: %s horas de MOD × S/ %s.' % (f(d['horas']), d['tasa'])),
        (8, [('Inventario de productos terminados', 'act', r['cpt'])], [('Inventario de productos en proceso', 'act', r['cpt'])], 'Por la transferencia de la producción terminada al almacén.'),
        (9, [('Cuentas por cobrar comerciales', 'act', d['ventas'])], [('Ventas', 'ing', d['ventas'])], 'Por la venta al crédito.'),
        (10, [('Costo de ventas', 'gas', r['cptv'])], [('Inventario de productos terminados', 'act', r['cptv'])], 'Por el costo de los productos vendidos.'),
        (11, [('CIF aplicados', 'act-', cifa), ('CIF subaplicado', 'act', sub)], [('CIF reales', 'act', cifr)], 'Por el cierre de CIF aplicados contra CIF reales.'),
        (12, [('Costo de ventas', 'gas', sub)], [('CIF subaplicado', 'act', sub)], 'Por el ajuste de la subaplicación (no significativa) contra el costo de ventas.')])
    tpp, spp = cta_t('Productos en proceso', 'c-act', [('II', d['iipp']), ('4', r['mpu']), ('5', mod), ('7', cifa)], [('8', r['cpt'])])
    tpt, spt = cta_t('Productos terminados', 'c-act', [('II', d['iipt']), ('8', r['cpt'])], [('10', r['cptv'])])
    tmp, smp = cta_t('Materia prima', 'c-act', [('II', d['iimp']), ('1', d['compras'])], [('2', d['dev']), ('3', d['dpp']), ('4', r['mpu'])])
    tcv, scv = cta_t('Costo de ventas', 'c-ccv', [('10', r['cptv']), ('12', sub)], [])
    assert (spp, spt, smp, scv) == (d['ifpp'], d['ifpt'], d['ifmp'], r['cva'])
    enun = ('<b>Manufacturas del Sur S.A.C.</b> fabrica un solo producto. Para el periodo terminado el 31 de diciembre de 2025:'
            + tabla(['Dato', 'Monto (S/)'], [['Inventario inicial de materia prima', d['iimp']], ['Compras de materia prima al crédito', d['compras']],
                ['Devoluciones sobre compras de materia prima', d['dev']], ['Descuentos por pronto pago obtenidos sobre las compras de MP', d['dpp']],
                ['Inventario final de materia prima', d['ifmp']], ['Horas de MOD trabajadas', f(d['horas']) + ' horas'], ['Costo por hora de MOD', d['tarifa']],
                ['Tasa predeterminada de CIF', 'S/ %d por hora de MOD' % d['tasa']]] + [[a, m] for a, m in d['cifr']] +
                [['Productos en proceso: inicial / final', '%s / %s' % (f(d['iipp']), f(d['ifpp']))], ['Productos terminados: inicial / final', '%s / %s' % (f(d['iipt']), f(d['ifpt']))]], num_cols=(1,))
            + 'Ventas del periodo: S/ 750 000 (al crédito). Gastos operativos (administrativos y de ventas): S/ 95 000. Gastos financieros: S/ 8 000. Tasa del impuesto a la renta: 29.5 %. '
              'El pago a proveedores que originó el descuento por pronto pago se realizó dentro del periodo (afecta directamente la cuenta de materia prima). '
              'La diferencia entre CIF reales y CIF aplicados se ajusta directamente contra el costo de ventas (monto no significativo).<br>'
              '<b>a)</b> (9 pts) Elabore el estado de costo de productos terminados y vendidos y el estado de resultados. <b>b)</b> (3 pts) Elabore los asientos del periodo: compra de MPD, devolución, descuento por pronto pago obtenido, consumo de MP, devengo de la MOD, CIF reales, aplicación de CIF, transferencia a productos terminados, venta, costo de ventas, cierre de CIF aplicados y ajuste contra el costo de ventas.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Compras de ' + u('az', 'materia prima') + ' al crédito; ' + u('az', 'devoluciones') + ' y ' + u('az', 'descuento por pronto pago') + ' que «afecta directamente la cuenta de materia prima»; '
             + u('mo', '9 800 horas de MOD a S/ 15') + '; ' + u('ve', 'tasa de CIF de S/ 12 por hora de MOD') + '; CIF reales por S/ 130 000; ventas ' + u('ve', 'al crédito') + '; '
             + u('ma', 'gastos operativos y financieros') + '; la diferencia de CIF «se ajusta directamente contra el costo de ventas».'),
        p('Hay que darse cuenta de dos cosas: los CIF que entran a productos en proceso son los <b>aplicados</b> (horas reales × tasa), y la diferencia con los reales se lleva al costo de ventas.'),
        paso(2, 'MOD y CIF aplicados'),
        math('\\text{MOD}=%s\\times%s=\\mo{%s}\\qquad\\text{CIF aplicados}=%s\\times%s=\\ve{%s}' % (fx(d['horas']), d['tarifa'], fx(mod), fx(d['horas']), d['tasa'], fx(cifa))),
        math('\\text{CIF reales}=45\\,000+20\\,000+35\\,000+15\\,000+15\\,000=%s' % fx(cifr)),
        math('\\text{CIF reales}-\\text{CIF aplicados}=%s-%s=%s\\ \\text{(subaplicado)}' % (fx(cifr), fx(cifa), fx(sub))),
        p('Los reales superan a los aplicados: se aplicó de menos. Al costo de ventas le faltan S/ %s y se le suman.' % f(sub)),
        paso(3, 'Estado de costo de productos terminados y vendidos'),
        est,
        p('Compras netas = 280 000 − 15 000 − 8 000 = %s. El descuento por pronto pago rebaja el costo de la materia prima, igual que la devolución.' % f(r['netas'])),
        paso(4, 'Estado de resultados'),
        er,
        paso(5, 'Asientos del periodo'),
        A,
        paso(6, 'Comprobar con las cuentas T'),
        p('Los saldos de las cuentas T deben ser los inventarios finales del enunciado y el costo de ventas ajustado:'),
        ctas(tmp, tpp, tpt, tcv),
    ])
    err = ('<b>En el solucionario:</b> el estado de costo pone en la línea «CIFa» los CIF <b>reales</b> (130 000) y obtiene un costo de producción de 539 000 y un costo de productos terminados de 524 000, '
           'pero su propio asiento 8 traslada 511 600 a productos terminados y su asiento 10 registra un costo de ventas de 526 600. Además, el estado de resultados no usa la línea de ajuste de la plantilla. '
           'El resultado final sí es correcto (costo de ventas ajustado 539 000, utilidad neta 76 140), porque con CIF reales el CPTV ya sale ajustado; pero el estado no cuadra con los asientos. '
           'Lo coherente con la plantilla es usar CIF aplicados (117 600) y luego sumar la subaplicación (12 400), como arriba. La plantilla del enunciado decía «Impuesto a la renta 30 %»; vale el 29.5 % del enunciado, que es el que usa el solucionario.')
    return article('sl', 'sl-co-1', 1, 'Estado de costo, resultados y asientos de una empresa industrial', 3, enun, sol,
                   'MPD utilizada S/ %s; costo de productos terminados S/ %s; CPTV antes del ajuste S/ %s; costo de ventas ajustado S/ %s; utilidad bruta S/ %s; utilidad neta S/ %s.'
                   % (f(r['mpu']), f(r['cpt']), f(r['cptv']), f(r['cva']), f(e['ub']), f(e['un'], 2)),
                   chip='bad', src='PC5 2026-1 · Preg. 2', teo='t-co-estado t-co-cif t-co-asientos t-co-er', goto='co1', goto_label='Parecido al ejercicio 1 →', err=err)


# ================================================================ PC5 2025-1, pregunta 1
def sl_pc5_2025_1():
    ii = dict(mp=50000, pp=120000, pt=360000)
    iff = dict(mp=40000, pp=85000, pt=280000)
    compra, uso = 600000, 610000
    cifa = r2(0.8 * uso)
    mpi, mod, moi, adm = 85000, 225000, 145000, 90000
    luz, dep_p, dep_o, at, arb = 135000, 65000, 5000, 25000, 5000
    luz_p, at_p, arb_p = r2(luz * .9), r2(at * .85), r2(arb * .95)
    trasl, ventas = 1358000, 2500000
    cifr = mpi + moi + luz_p + dep_p + at_p + arb_p
    assert (cifa, cifr) == (488000, 442500)
    assert ii['mp'] + compra - uso == iff['mp']
    assert ii['pp'] + uso + cifa + mod - trasl == iff['pp']
    cv = ii['pt'] + trasl - iff['pt']
    sobre = cifa - cifr
    cva = cv - sobre
    assert (cv, sobre, cva) == (1438000, 45500, 1392500)
    A = asiento([
        ('a', [('Inventario de materia prima', 'act', compra)], [('Efectivo y equivalentes de efectivo', 'act', r2(compra * .3)), ('Cuentas por pagar comerciales', 'pas', r2(compra * .7))], 'Por la compra de MPD: 30 % al contado y 70 % al crédito.'),
        ('b', [('Inventario de productos en proceso', 'act', uso)], [('Inventario de materia prima', 'act', uso)], 'Por el envío de MPD a producción.'),
        ('c', [('Inventario de productos en proceso', 'act', cifa)], [('CIF aplicados', 'act-', cifa)], 'Por la aplicación de CIF: 80 % de la MPD consumida.'),
        ('d1', [('Inventario de materia prima indirecta', 'act', mpi)], [('Cuentas por pagar comerciales', 'pas', mpi)], 'Por la compra de MPI al crédito.'),
        ('d2', [('CIF reales', 'act', mpi)], [('Inventario de materia prima indirecta', 'act', mpi)], 'Por el consumo de la MPI.'),
        ('e', [('Inventario de productos en proceso', 'act', mod), ('CIF reales', 'act', moi), ('Gasto de personal administrativo', 'gas', adm)], [('Remuneraciones por pagar', 'pas', mod + moi + adm)], 'Por la planilla: MOD a producción, MOI a CIF y personal administrativo a gasto.'),
        ('f', [('CIF reales', 'act', luz_p), ('Gasto de energía eléctrica', 'gas', luz - luz_p)], [('Efectivo y equivalentes de efectivo', 'act', luz)], 'Por la energía eléctrica: 90 % planta y 10 % oficinas.'),
        ('g', [('CIF reales', 'act', dep_p), ('Gasto de depreciación', 'gas', dep_o)], [('Depreciación acumulada', 'act-', dep_p + dep_o)], 'Por la depreciación de equipos de laboratorio (CIF) y muebles de oficina (gasto).'),
        ('h', [('Inventario de productos terminados', 'act', trasl)], [('Inventario de productos en proceso', 'act', trasl)], 'Por la transferencia de productos terminados al almacén.'),
        ('i', [('CIF reales', 'act', at_p), ('Gasto de agua y teléfono', 'gas', at - at_p)], [('Otras cuentas por pagar', 'pas', at)], 'Por agua y teléfono: 85 % laboratorio y 15 % oficinas, por pagar.'),
        ('j', [('CIF reales', 'act', arb_p), ('Gasto de tributos (arbitrios)', 'gas', arb - arb_p)], [('Efectivo y equivalentes de efectivo', 'act', arb)], 'Por los arbitrios: 95 % laboratorio y 5 % administración.'),
        ('k1', [('Cuentas por cobrar comerciales', 'act', ventas)], [('Ventas', 'ing', ventas)], 'Por la venta de productos farmacéuticos.'),
        ('k2', [('Efectivo y equivalentes de efectivo', 'act', r2(ventas * .3))], [('Cuentas por cobrar comerciales', 'act', r2(ventas * .3))], 'Por el cobro del 30 % al contado.'),
        ('k3', [('Costo de ventas', 'gas', cv)], [('Inventario de productos terminados', 'act', cv)], 'Por el costo de lo vendido: II PT + transferido − IF PT.'),
        ('l', [('CIF aplicados', 'act-', cifa)], [('CIF reales', 'act', cifr), ('CIF sobreaplicado', 'act-', sobre)], 'Por el cierre de CIF aplicados contra CIF reales.'),
        ('m', [('CIF sobreaplicado', 'act-', sobre)], [('Costo de ventas', 'gas', sobre)], 'Por el ajuste de la sobreaplicación contra el costo de ventas.')])
    cifrows = [('MPI consumida', mpi), ('Mano de obra indirecta', moi), ('Luz (90 %)', luz_p), ('Depreciación de equipos de laboratorio', dep_p), ('Agua y teléfono (85 %)', at_p), ('Arbitrios (95 %)', arb_p)]
    estA, rA = estado_costo('UP Farmacéuticos S.A.C.', 'Estado de costo de productos terminados y vendidos (formato A, con CIF aplicados) · mayo de 2025 · en soles',
                            dict(iimp=ii['mp'], compras=compra, ifmp=iff['mp'], mod=mod, cif=cifa, iipp=ii['pp'], ifpp=iff['pp'], iipt=ii['pt'], ifpt=iff['pt']), ajuste=-sobre)
    assert rA['cpt'] == trasl and rA['cva'] == cva
    estB, rB = estado_costo('UP Farmacéuticos S.A.C.', 'Estado de costo de productos terminados y vendidos (formato B, con CIF reales, el de la plantilla) · mayo de 2025 · en soles',
                            dict(iimp=ii['mp'], compras=compra, ifmp=iff['mp'], mod=mod, cif=cifr, iipp=ii['pp'], ifpp=iff['pp'], iipt=ii['pt'], ifpt=iff['pt']), cif_rows=cifrows,
                            cmp=('Comprobación: costo de ventas ajustado del formato A', rA['cva']))
    assert rB['cptv'] == cva and rB['cpt'] == 1312500
    enun = ('<b>UP Farmacéuticos S.A.C.</b> pide el estado de costo de productos terminados y vendidos de mayo de 2025 y los asientos de costos. Inventarios iniciales al 01/05: MPD 50 000, PP 120 000, PT 360 000; finales al 31/05: MPD 40 000, PP 85 000, PT 280 000. Transacciones:'
            '<br>a) Compra de MPD por S/ 600 000, 30 % contado y 70 % crédito. b) Se envía a producción S/ 610 000 de MPD. c) El CIF aplicado es el 80 % del material directo consumido. d) Se compra al crédito y se utiliza MPI por S/ 85 000. '
            'e) Planilla: MOD S/ 225 000, MOI S/ 145 000, personal administrativo S/ 90 000. f) Se paga la energía eléctrica, S/ 135 000 (90 % planta, 10 % oficinas). g) Depreciación mensual: equipos de laboratorio S/ 65 000, muebles de oficina S/ 5 000. '
            'h) Se transfieren productos terminados por S/ 1 358 000. i) Agua y teléfono S/ 25 000 (85 % laboratorio, 15 % oficinas), se pagan en junio. j) Arbitrios S/ 5 000 (95 % laboratorio, 5 % administración). k) Ventas por S/ 2 500 000, 30 % contado y 70 % crédito.'
            '<br>Se pide: 1) asientos de diario y ajustes (7.5 pts); 2) estado de costo de productos terminados y vendidos (3 pts). Ajustar el CIF sub o sobreaplicado contra el costo de ventas.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('az', 'Compra de MPD') + ' 30 % contado; ' + u('ve', 'CIF aplicado = 80 % del material directo consumido') + '; MPI, MOI, ' + u('ve', 'luz 90 % planta') + ', '
             + u('ve', 'depreciación de laboratorio') + ', ' + u('ve', 'agua y teléfono 85 %') + ' y ' + u('ve', 'arbitrios 95 %') + ' son CIF reales; '
             + u('ma', 'personal administrativo, 10 % de luz, depreciación de muebles de oficina, 15 % de agua y teléfono y 5 % de arbitrios') + ' son gastos; '
             + u('ve', 'ventas') + ' 30 % contado.'),
        paso(2, 'CIF aplicados y CIF reales'),
        math('\\text{CIF aplicados}=0.80\\times%s=\\ve{%s}' % (fx(uso), fx(cifa))),
        math('\\text{CIF reales}=85\\,000+145\\,000+121\\,500+65\\,000+21\\,250+4\\,750=%s' % fx(cifr)),
        math('\\text{CIF aplicados}-\\text{CIF reales}=%s\\ \\text{(sobreaplicado)}' % fx(sobre)),
        paso(3, 'Asientos'),
        A,
        p('El costo de ventas sale de la cuenta de productos terminados: 360 000 + 1 358 000 − 280 000 = %s. Después del ajuste: %s − %s = %s.' % (f(cv), f(cv), f(sobre), f(cva))),
        paso(4, 'Estado de costo'),
        p('La plantilla del examen detalla los CIF reales, así que el estado se arma con ellos (formato B). El costo de productos terminados y vendidos que sale ya es el costo de ventas ajustado:'),
        estB,
        p('Con CIF aplicados (formato A) el CPT coincide con la transferencia del asiento h y se llega al mismo costo de ventas:'),
        estA,
    ])
    err = ('<b>En el solucionario:</b> está bien resuelto. Detalles: la venta al contado se registra directo en Efectivo (el criterio del curso es pasar por cuentas por cobrar, como arriba); el enunciado dice «planilla de junio 2025» y «arbitrios del mes de junio» en un ejercicio de mayo (se toman como de mayo); '
           'y en el formato con CIF reales el costo de productos terminados (1 312 500) no coincide con la transferencia de 1 358 000, porque esa transferencia se valorizó con CIF aplicados.')
    return article('sl', 'sl-co-17', 17, 'Asientos de costos y estado de costo con CIF sobreaplicado', 3, enun, sol,
                   'CIF aplicados S/ %s, CIF reales S/ %s: sobreaplicación de S/ %s. Costo de ventas antes del ajuste S/ %s; ajustado S/ %s.' % (f(cifa), f(cifr), f(sobre), f(cv), f(cva)),
                   chip='ok', src='PC5 2025-1 · Preg. 1', teo='t-co-asientos t-co-cif t-co-estado', goto='co2', goto_label='Parecido al ejercicio 2 →', err=err)


# ================================================================ opción múltiple
def mc(id, num, title, d, src, enun_txt, alts, ok, why, steps, resp, chip=None, teo='t-co-estado', err=None, goto=None, gl=None):
    sol = '\n'.join(steps + [paso('final', 'Revisar cada alternativa'), ops(alts, ok, why)])
    return article('sl', id, num, title, d, enun_ops(enun_txt, alts), sol, resp, chip=chip, src=src, teo=teo, err=err, goto=goto, goto_label=gl)


def solucionarios():
    out = [LEG]
    out.append('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de costos que salieron en la PC5 y en los exámenes finales (EF). La etiqueta dice de qué evaluación y pregunta salió. En la PC5 2026-1 esta pregunta valía 12 de 20 puntos: es la más importante de la unidad.</p>' + DIF_LEG + '</div>')
    items = []
    arts = []
    # ---------- 2026-1
    arts.append(('g261', 'Ciclo 2026-1', 'PC5 2026-1 (con solucionario) y examen final 2026-1 (sin solucionario: la solución es propia).'))
    arts.append(sl_pc5_2026_1())
    # EF 2026-1 P2
    cp, md, cif = 100000, 60000, 50000
    mod = cp - md
    conv = mod + cif
    assert conv == 90000
    arts.append(mc('sl-co-2', 2, 'Costo de conversión a partir del costo primo', 1, 'EF 2026-1 · Preg. 2',
        'Un analista de costos sabe que el costo primo de una línea de producción es de S/ 100 000. Si el costo de los materiales directos es de S/ 60 000 y los CIF son de S/ 50 000, ¿cuál es el costo de conversión?',
        ['S/ 110 000', 'S/ 150 000', 'S/ 40 000', 'S/ 90 000'], 3,
        ['Es MPD + CIF: suma materiales con CIF, pero el costo de conversión no lleva materiales.', 'Es costo primo + CIF: cuenta la MPD dentro de la conversión.', 'Es solo la MOD; falta sumarle los CIF.', 'MOD 40 000 + CIF 50 000 = 90 000.'],
        [paso(1, 'Despejar la MOD del costo primo'), math('\\text{MOD}=\\text{costo primo}-\\text{MPD}=%s-%s=\\mo{%s}' % (fx(cp), fx(md), fx(mod))),
         paso(2, 'Costo de conversión'), math('\\text{Conversión}=\\mo{%s}+\\ve{%s}=%s' % (fx(mod), fx(cif), fx(conv)))],
        'd) S/ 90 000.', chip='warnc', teo='t-co-primo'))
    cpv, sob, vts, gop = 526600, 10200, 750000, 24000
    ub = vts - (cpv - sob)
    assert ub == 233600
    arts.append(mc('sl-co-3', 3, 'Utilidad bruta con CIF sobreaplicado', 2, 'EF 2026-1 · Preg. 4',
        'La empresa vende productos cuyo costo de inventario PT y vendidos era S/ 526 600 y aún no se ha incluido una variación de CIF sobreaplicados por S/ 10 200 al costo de ventas. Las ventas totalizan S/ 750 000 y unos gastos operativos de S/ 24 000. ¿Cuál es la utilidad bruta correcta?',
        ['S/ 233 600', 'S/ 209 600', 'S/ 213 200', 'S/ 237 200'], 0,
        ['750 000 − (526 600 − 10 200) = 233 600.', 'Resta también los gastos operativos: eso es la utilidad operativa, no la bruta.', 'Suma la sobreaplicación al costo (750 000 − 536 800): sería el caso de una subaplicación.', 'Suma la sobreaplicación al costo y además suma los gastos operativos: no tiene sentido.'],
        [paso(1, 'Ajustar el costo de ventas'), p('Sobreaplicado: se aplicó de más, así que el costo de ventas <b>baja</b>.'), math('\\text{CV ajustado}=%s-%s=%s' % (fx(cpv), fx(sob), fx(cpv - sob))),
         paso(2, 'Utilidad bruta'), math('\\text{UB}=%s-%s=%s' % (fx(vts), fx(cpv - sob), fx(ub))), p('Los gastos operativos (24 000) no entran en la utilidad bruta: son un distractor.')],
        'a) S/ 233 600.', chip='warnc', teo='t-co-cif t-co-er'))
    ctp, iipp, cpt = 120000, 20000, 115000
    ifpp = iipp + ctp - cpt
    assert ifpp == 25000
    arts.append(mc('sl-co-4', 4, 'Inventario final de productos en proceso', 1, 'EF 2026-1 · Preg. 5',
        'Durante un periodo, una planta registró costos totales de producción por S/ 120 000. El inventario inicial de productos en proceso era de S/ 20 000 y el costo de los productos terminados fue de S/ 115 000. ¿Cuál es el saldo del inventario final de productos en proceso?',
        ['S/ 25 000', 'S/ 140 000', 'S/ 15 000', 'S/ 5 000'], 0,
        ['20 000 + 120 000 − 115 000 = 25 000.', 'Es el costo de los productos procesados (II PP + costo de producción); falta restar lo que se terminó.', 'Resta el inventario inicial en vez de sumarlo: 120 000 − 20 000 − … no corresponde.', 'Es 120 000 − 115 000: olvida el inventario inicial.'],
        [paso(1, 'La cuenta de productos en proceso'), p('Lo que había + lo que entró − lo que salió = lo que quedó.'),
         math('\\text{IF PP}=\\text{II PP}+\\text{costo de producción}-\\text{CPT}=%s+%s-%s=%s' % (fx(iipp), fx(ctp), fx(cpt), fx(ifpp)))],
        'a) S/ 25 000.', chip='warnc'))
    # (EF 2026-1, preg. 6, clasificación fijo/variable: está en el tema CVU, sl-cvu-5)
    # ---------- 2026-0
    arts.append(('g260', 'Ciclo 2026-0', 'PC5 2026-0 (16 preguntas de opción múltiple de 1.25 puntos, con solucionario) y examen final 2026-0 (con solucionario).'))
    arts.append(mc('sl-co-6', 6, 'Asiento de cierre de una subaplicación inmaterial', 1, 'PC5 2026-0 · Preg. 3',
        'Una empresa distribuye su CIF basándose en horas-máquina. Al cierre, los CIF reales son $150 000 y los CIF aplicados son $140 000. ¿Cuál es el asiento de cierre de la variación si es inmaterial?',
        ['Débito a Inventario de materia prima $10 000; crédito a Efectivo $10 000.', 'Débito a CIF subaplicado $10 000; crédito a Costo de ventas $10 000.', 'Débito a Gastos de administración $10 000; crédito a CIF aplicado $10 000.', 'Débito a Costo de ventas $10 000; crédito a CIF subaplicado $10 000.'], 3,
        ['La variación de CIF no tiene nada que ver con comprar materia prima ni con pagar.', 'Es el asiento al revés: así se cierra una <b>sobre</b>aplicación.', 'Los CIF son costos de planta, no gastos de administración.', 'Reales 150 000 &gt; aplicados 140 000: subaplicado 10 000, que se suma al costo de ventas.'],
        [paso(1, 'Sub o sobre'), math('150\\,000-140\\,000=10\\,000>0\\ \\Rightarrow\\ \\text{subaplicado}'),
         p('Primero se cierran CIF aplicados (cargo 140 000) y CIF reales (abono 150 000) y la diferencia queda en CIF subaplicado (cargo 10 000). Luego, por ser inmaterial, se lleva al costo de ventas:'),
         asiento([(1, [('Costo de ventas', 'gas', 10000)], [('CIF subaplicado', 'act', 10000)], 'Por el ajuste de la subaplicación inmaterial.')])],
        'd).', chip='ok', teo='t-co-cif'))
    iimp, cn, ifmp, mod5 = 90000, 45000, 30000, 80000
    mpu = iimp + cn - ifmp
    primo = mpu + mod5
    assert primo == 185000
    arts.append(mc('sl-co-7', 7, 'Costo primo de Chocolatera S.A.C.', 2, 'PC5 2026-0 · Preg. 5',
        'Con los siguientes datos, determine el costo primo de Chocolatera S.A.C.: mano de obra directa 80 000; inventario inicial de MPD 90 000; mano de obra indirecta 10 000; inventario final de MPD 30 000; depreciación de activos fijos 5 000; compras netas 45 000; inventario final de productos en proceso 98 000.',
        ['185 000', '105 000', '98 000', '54 000'], 0,
        ['MPD utilizada 105 000 + MOD 80 000 = 185 000.', 'Es solo la MPD utilizada: falta la MOD.', 'Es el inventario final de productos en proceso: no forma parte del costo primo.', 'No sale de ninguna combinación correcta de los datos.'],
        [paso(1, 'MPD utilizada'), math('\\text{MPD}=%s+%s-%s=\\az{%s}' % (fx(iimp), fx(cn), fx(ifmp), fx(mpu))),
         paso(2, 'Costo primo'), math('\\text{Costo primo}=\\az{%s}+\\mo{%s}=%s' % (fx(mpu), fx(mod5), fx(primo))),
         p('La MOI y la depreciación son CIF (van al costo de conversión, no al primo); el inventario final de PP no se usa.')],
        'a) S/ 185 000.', chip='ok', teo='t-co-primo',
        err='<b>En el solucionario:</b> la respuesta es correcta, pero en la hoja auxiliar hay un cálculo descartado que suma la MOI (10 000) como si fuera MOD y obtiene 115 000. No lo copies: la MOI es CIF.'))
    tarifa = r2(1596 / 190)
    cu = r2(tarifa * 2)
    assert (tarifa, cu) == (8.4, 16.8)
    arts.append(mc('sl-co-8', 8, 'Costo unitario de mano de obra', 1, 'PC5 2026-0 · Preg. 8',
        'Un trabajador de producción labora 190 horas mensuales y cuesta a la empresa S/ 1 596. Fabrica el producto A10 y emplea 2 horas por unidad. En noviembre se fabricaron 80 unidades. Calcule el costo unitario por mano de obra.',
        ['15', '17', '16', '16.8'], 3,
        ['No sale de los datos: 1 596 ÷ 190 no es 7.5.', 'Redondea la tarifa por hora a 8.5.', 'Redondea la tarifa por hora a 8.', '8.40 por hora × 2 horas = 16.80.'],
        [paso(1, 'Tarifa por hora'), math('\\frac{1\\,596}{190}=8.40\\ \\text{por hora}'), paso(2, 'Por unidad'), math('8.40\\times2=16.80'),
         p('Las 80 unidades son un distractor: el costo <b>unitario</b> no depende de cuántas se hicieron (servirían para el costo total: 80 × 16.80 = 1 344).')],
        'd) S/ 16.80.', chip='ok', teo='t-co-primo'))
    arts.append(mc('sl-co-9', 9, 'Cerrar CIF aplicado con una diferencia no significativa', 2, 'PC5 2026-0 · Preg. 9',
        'Para cerrar la cuenta CIF aplicado: CIF aplicado 50 000; CIF real 40 000. Las diferencias menores a S/ 25 000 son «no significativas». Marque la afirmación correcta.',
        ['Cargo a CIF aplicado por S/ 50 000 y abono a Costo de ventas por S/ 50 000.', 'Cargo a Costo de ventas por S/ 40 000 y abono a CIF aplicado por S/ 40 000.', 'Cargo a CIF sobreaplicado por S/ 10 000 y abono a Costo de ventas por S/ 10 000.', 'Cargo a Costo de ventas por S/ 10 000 y abono a CIF sobreaplicado por S/ 10 000.'], 2,
        ['Llevaría todo el CIF aplicado al costo de ventas: solo se ajusta la diferencia.', 'Mezcla el CIF real con el aplicado: no es un asiento de cierre.', 'Aplicado 50 000 &gt; real 40 000: sobreaplicado 10 000, no significativo; baja el costo de ventas.', 'Es el sentido contrario: subiría el costo de ventas, como si fuera subaplicado.'],
        [paso(1, 'Sub o sobre'), math('50\\,000-40\\,000=10\\,000\\ \\text{(aplicado mayor: sobreaplicado)}'), p('10 000 &lt; 25 000: no significativo, va todo al costo de ventas.'),
         asiento([(1, [('CIF aplicados', 'act-', 50000)], [('CIF reales', 'act', 40000), ('CIF sobreaplicado', 'act-', 10000)], 'Por el cierre de los CIF.'),
                  (2, [('CIF sobreaplicado', 'act-', 10000)], [('Costo de ventas', 'gas', 10000)], 'Por el ajuste de la sobreaplicación contra el costo de ventas.')])],
        'c).', chip='ok', teo='t-co-cif'))
    md10, mi10, mo10, moi10, dep10 = 78000, 4000, 12000, 3000, 15000
    mod10 = mo10 - moi10
    pr10, cv10 = md10 + mod10, mod10 + mi10 + moi10 + dep10
    assert (pr10, cv10) == (87000, 31000)
    arts.append(mc('sl-co-10', 10, 'Costo primo y de conversión de una fábrica de zapatos', 2, 'PC5 2026-0 · Preg. 10',
        'La empresa ABC fabrica zapatos. Los materiales empleados fueron S/ 82 000, de los cuales S/ 78 000 son directos. La mano de obra fue S/ 12 000, de la cual S/ 3 000 es indirecta. Depreciación del equipo de planta S/ 15 000; gastos de administración y ventas S/ 62 700; unidades terminadas en 2025 por S/ 18 000. Marque la correcta.',
        ['El costo de conversión es S/ 28 000 y el costo primo es S/ 86 000.', 'El costo de conversión es S/ 31 000 y el costo primo es S/ 78 000.', 'El costo de conversión es S/ 27 000 y el costo primo es S/ 87 000.', 'El costo de conversión es S/ 31 000 y el costo primo es S/ 87 000.'], 3,
        ['Ninguna de las dos cifras sale de los datos: 86 000 suma la MOI al primo en vez de la MOD.', 'El primo de 78 000 olvida la MOD.', 'La conversión de 27 000 olvida los materiales indirectos (4 000).', 'Primo 78 000 + 9 000 = 87 000; conversión 9 000 + (4 000 + 3 000 + 15 000) = 31 000.'],
        [paso(1, 'Separar directos e indirectos'), p('MPD 78 000 y MPI 4 000; MOD 12 000 − 3 000 = 9 000 y MOI 3 000; la depreciación de planta es CIF. Los gastos de administración y ventas y las «unidades terminadas en 2025» no se usan.'),
         math('\\text{Primo}=78\\,000+9\\,000=%s\\qquad\\text{Conversión}=9\\,000+\\underbrace{4\\,000+3\\,000+15\\,000}_{\\text{CIF}=22\\,000}=%s' % (fx(pr10), fx(cv10)))],
        'd).', chip='ok', teo='t-co-primo'))
    mpd11 = 80000
    mod11 = mpd11 / 2
    cif11 = 148000 - 5000 - mpd11 - mod11
    assert cif11 == 23000
    arts.append(mc('sl-co-11', 11, 'Despejar el CIF real', 2, 'PC5 2026-0 · Preg. 11',
        'NAMC S.A.C., 2026: la MPD consumida es S/ 80 000 y representa el doble de la MOD; el costo de productos procesados es S/ 148 000; IF de PP S/ 30 000; IF de PT S/ 28 000; no hay II de PT y el II de PP es S/ 5 000. ¿Cuál es el CIF real?',
        ['S/ 28 000', 'S/ 23 000', 'S/ 20 000', 'S/ 10 000'], 1,
        ['Olvida el inventario inicial de PP: 148 000 − 120 000.', '148 000 − 5 000 − 80 000 − 40 000 = 23 000.', 'Usa el IF de PT o mezcla datos que no van en el costo de productos procesados.', 'No sale de los datos.'],
        [paso(1, 'MOD'), math('\\text{MOD}=\\frac{80\\,000}{2}=40\\,000'),
         paso(2, 'Despejar en el costo de productos procesados'), math('148\\,000=\\underbrace{5\\,000}_{\\text{II PP}}+80\\,000+40\\,000+\\text{CIF}\\ \\Rightarrow\\ \\text{CIF}=%s' % fx(cif11)),
         p('El costo de productos <b>procesados</b> es antes de restar el IF de PP; por eso los inventarios finales no se usan.')],
        'b) S/ 23 000.', chip='ok'))
    cifa13 = r2(0.25 * 120000)
    cifr13 = 15000
    assert cifa13 - cifr13 == 15000
    arts.append(mc('sl-co-12', 12, 'CIF aplicado, CIF real y gastos', 2, 'PC5 2026-0 · Preg. 13',
        'La MPD asciende a S/ 200 000; se ingresa a producción MP por S/ 120 000; el CIF aplicado es el 25 % de la MPD utilizada; se compra y consume MPI por S/ 15 000; se paga a vendedores S/ 2 000; se paga alquiler de oficinas administrativas S/ 8 000. Marque la correcta.',
        ['El CIF aplicado asciende a 25 000.', 'El CIF real asciende a 16 000.', 'El CIF sobreaplicado asciende a 15 000.', 'Los gastos de ventas ascienden a 10 000.'], 2,
        ['El 25 % se toma sobre la MPD <b>utilizada</b> (120 000), no sobre la disponible ni sobre 100 000: es 30 000.', 'El CIF real es solo la MPI: 15 000. Ni los vendedores ni el alquiler de oficinas son de planta.', 'Aplicado 30 000 − real 15 000 = 15 000 sobreaplicado.', 'Los gastos de ventas son 2 000 (vendedores); el alquiler de oficinas administrativas es gasto de administración.'],
        [paso(1, 'CIF aplicado'), math('0.25\\times120\\,000=\\ve{%s}' % fx(cifa13)), paso(2, 'CIF real'), p('Solo la MPI consumida es de planta: 15 000.'),
         math('30\\,000-15\\,000=15\\,000\\ \\text{(sobreaplicado)}')],
        'c).', chip='ok', teo='t-co-cif t-co-clasif'))
    arts.append(mc('sl-co-13', 13, 'Prorrateo: qué cuentas se cargan y cuáles se abonan', 2, 'EF 2026-0 · Preg. 12',
        'Una empresa usa una tasa predeterminada de CIF basada en horas-máquina. Al cierre, los CIF reales fueron $120 000 y los aplicados $125 000. Si la variación es significativa y debe prorratearse, ¿cuál es el efecto del asiento de cierre en la cuenta CIF sobreaplicado?',
        ['Se carga a Inventario de materias primas y se abona a CIF aplicados.', 'Se abonan las cuentas de Inventario de producción en proceso, Producto terminado y Costo de ventas.', 'Se cargan las cuentas de Inventario de producción en proceso, Producto terminado y Costo de ventas.', 'Se carga el Costo de ventas y se abona a CIF control.', 'Ninguna de las anteriores.'], 1,
        ['La materia prima no participa: el prorrateo es entre PP, PT y costo de ventas.', 'Sobreaplicado: se aplicó de más; se carga CIF sobreaplicado y se <b>abonan</b> (rebajan) PP, PT y CV.', 'Cargar las tres cuentas sería subir su costo: eso corresponde a una subaplicación.', 'Eso sería llevar todo al costo de ventas (y al revés): no es prorrateo.', 'La b) es correcta.'],
        [paso(1, 'Sub o sobre'), math('125\\,000-120\\,000=5\\,000\\ \\text{sobreaplicado}'), p('Se aplicó de más: las tres cuentas que recibieron CIF aplicado quedaron infladas y hay que <b>rebajarlas</b> (abonarlas). La contrapartida es un cargo a CIF sobreaplicado, que así queda en cero.')],
        'b).', chip='ok', teo='t-co-cif'))
    sal = dict(pp=200000, pt=300000, cv=500000)
    dif = 1020000 - 980000
    tot = sum(sal.values())
    pr = {k: r2(dif * v / tot) for k, v in sal.items()}
    assert pr == dict(pp=8000, pt=12000, cv=20000)
    arts.append(mc('sl-co-14', 14, 'Prorratear una sobreaplicación significativa', 2, 'EF 2026-0 · Preg. 13',
        'CIF reales S/ 980 000; CIF aplicados S/ 1 020 000. Saldos antes del ajuste: producción en proceso S/ 200 000, productos terminados S/ 300 000, costo de ventas S/ 500 000. La empresa prorratea la diferencia (significativa) según estos saldos. ¿Cuál es el ajuste correcto?',
        ['Débito: CIF sobreaplicado S/ 40 000; crédito: producción en proceso S/ 8 000, productos terminados S/ 12 000, costo de ventas S/ 20 000.', 'Débito: producción en proceso S/ 8 000, productos terminados S/ 12 000, costo de ventas S/ 20 000; crédito: CIF sobreaplicado S/ 40 000.', 'Débito: CIF sobreaplicado S/ 40 000; crédito: costo de ventas S/ 40 000.', 'Faltan más datos.', 'Ninguna de las anteriores.'], 0,
        ['Correcto: sobreaplicado, se rebajan las tres cuentas en proporción a sus saldos.', 'Montos bien, sentido al revés: así se ajusta una subaplicación.', 'Sería el ajuste si la diferencia no fuera significativa.', 'Están todos los datos.', 'La a) es correcta.'],
        [paso(1, 'Diferencia'), math('1\\,020\\,000-980\\,000=%s\\ \\text{(sobreaplicado)}' % fx(dif)),
         paso(2, 'Prorrateo según saldos'), tabla(['Cuenta', 'Saldo', '%', 'Parte'], [['Productos en proceso', sal['pp'], pct(sal['pp'] / tot, 0), pr['pp']], ['Productos terminados', sal['pt'], pct(sal['pt'] / tot, 0), pr['pt']], ['Costo de ventas', sal['cv'], pct(sal['cv'] / tot, 0), pr['cv']], ['Total', tot, '100 %', dif]], num_cols=(1, 2, 3)),
         asiento([(1, [('CIF sobreaplicado', 'act-', dif)], [('Inventario de productos en proceso', 'act', pr['pp']), ('Inventario de productos terminados', 'act', pr['pt']), ('Costo de ventas', 'gas', pr['cv'])], 'Por el prorrateo de la sobreaplicación significativa.')])],
        'a).', chip='ok', teo='t-co-cif'))
    mpu14 = 3600 + 160000 - 4800
    cif14 = 68000 + 20000 + 40000 + 40000
    cprod14 = mpu14 + 76000 + cif14
    iipp14 = 412000 - cprod14
    cpt14 = 420000 + 28000 - 100000
    assert (mpu14, cif14, cprod14, iipp14, cpt14) == (158800, 168000, 402800, 9200, 348000)
    est14, r14 = estado_costo('El Bosque S.A.', 'Estado de costo de productos terminados y vendidos · primer semestre de 2025 · en soles',
                              dict(iimp=3600, compras=160000, ifmp=4800, mod=76000, cif=cif14, iipp=iipp14, ifpp=412000 - cpt14, iipt=100000, ifpt=28000),
                              cif_rows=[('Mano de obra indirecta', 68000), ('Servicios de luz y agua', 20000), ('Costos diversos de fabricación', 40000), ('Depreciación de maquinaria', 40000)])
    assert r14['cptv'] == 420000 and r14['cproc'] == 412000
    arts.append(mc('sl-co-15', 15, 'Inventario inicial de productos en proceso', 2, 'EF 2026-0 · Preg. 14',
        'El Bosque S.A. fabrica sillas. Primer semestre de 2025: MPD inventario inicial 3 600, inventario final 4 800, compras 160 000; MOD 76 000; MOI 68 000; luz y agua 20 000; costos diversos de fabricación 40 000; depreciación de maquinaria 40 000; costo de productos en proceso disponibles 412 000; costo de productos vendidos 420 000; gastos de venta 20 000; gastos de administración 24 000; II PT 100 000; IF PT 28 000; ventas 500 000. Indique el valor del inventario inicial de productos en proceso.',
        ['S/ 9 200', 'S/ 20 000', 'S/ 24 000', 'S/ 3 600', 'Ninguna de las anteriores'], 0,
        ['412 000 − 402 800 = 9 200.', 'Es el dato de luz y agua: no es un inventario.', 'Es el gasto de administración: no entra al costo.', 'Es el inventario inicial de materia prima, no de productos en proceso.', 'La a) es correcta.'],
        [paso(1, 'Costo de producción del periodo'), math('\\text{MPD}=3\\,600+160\\,000-4\\,800=%s' % fx(mpu14)), math('\\text{CIF}=68\\,000+20\\,000+40\\,000+40\\,000=%s' % fx(cif14)),
         math('\\text{Costo de producción}=%s+76\\,000+%s=%s' % (fx(mpu14), fx(cif14), fx(cprod14))),
         paso(2, 'Despejar'), math('\\text{II PP}=\\underbrace{412\\,000}_{\\text{PP disponibles}}-%s=%s' % (fx(cprod14), fx(iipp14))),
         paso(3, 'Comprobar con el estado completo'), p('Del costo de ventas sale el CPT: 420 000 + 28 000 − 100 000 = %s, y el IF de PP = 412 000 − %s = %s.' % (f(cpt14), f(cpt14), f(412000 - cpt14))), est14],
        'a) S/ 9 200.', chip='ok',
        err='<b>En el enunciado:</b> dice «inventario final al 31/01/25» para la materia prima en un ejercicio del semestre; el solucionario lo toma (bien) como 31/12 o cierre del periodo. No cambia la respuesta.'))
    arts.append(mc('sl-co-16', 16, 'Afirmaciones de costos y de cuentas', 1, 'EF 2026-0 · Preg. 5',
        'Marque la alternativa correcta.',
        ['Un costo directo no puede ser variable y primo en simultáneo.', 'La distribución de dividendos implica un movimiento en la partida de resultado del ejercicio.', 'La reserva legal siempre debe incrementarse porque así lo exige la Ley General de Sociedades.', 'La cuenta de estimación de cobranza dudosa es una cuenta de activo con saldo negativo.', 'Ninguna de las anteriores.'], 3,
        ['La MPD es directa, variable y parte del costo primo a la vez: las clasificaciones son independientes.', 'Los dividendos se cargan a resultados acumulados, no a resultado del ejercicio.', 'La reserva legal deja de aumentar cuando llega al 20 % del capital.', 'Es una cuenta de activo negativo (Act-): resta de las cuentas por cobrar.', 'La d) es correcta.'],
        [paso(1, 'La idea de costos'), p('Directo/indirecto, fijo/variable y primo/conversión responden preguntas distintas; un mismo costo tiene una respuesta para cada una.')],
        'd).', chip='ok', teo='t-co-clasif'))
    # ---------- 2025-1
    arts.append(('g251', 'Ciclo 2025-1', 'PC5 2025-1 (con solucionario).'))
    arts.append(sl_pc5_2025_1())
    # ---------- 2024-2
    arts.append(('g242', 'Ciclo 2024-2', 'PC5 2024-2: 16 preguntas de opción múltiple de 1.25 puntos (con −0.50 por respuesta incorrecta), con solucionario.'))
    arts.append(mc('sl-co-0', 0, 'Cerrar CIF con una sobreaplicación no significativa', 2, 'PC5 2024-2 · Preg. 4',
        'Para cerrar la cuenta CIF aplicado: CIF aplicado S/ 50 000; CIF real S/ 30 000. Las diferencias menores a S/ 25 000 son «no significativas». Marque la correcta.',
        ['Cargo a CIF aplicado por S/ 50 000 y abono a Costo de ventas por S/ 50 000.', 'Cargo a Costo de ventas por S/ 30 000 y abono a CIF aplicado por S/ 30 000.', 'Cargo a CIF aplicado por S/ 50 000 y abono a Costo de venta por S/ 20 000 y abono a CIF real por S/ 30 000.', 'Cargo a Costo de ventas en S/ 20 000, cargo a CIF real en S/ 30 000 y abono a CIF aplicado por S/ 50 000.'], 2,
        ['Llevaría todo el CIF aplicado al costo de ventas: solo se ajusta la diferencia.', 'No cierra ninguna de las dos cuentas por su saldo.', 'Es el cierre y el ajuste en un solo asiento: se cancela CIF aplicado (cargo 50 000), CIF real (abono 30 000) y la sobreaplicación de 20 000 rebaja el costo de ventas.', 'Todo al revés: subiría el costo de ventas y dejaría CIF real con saldo deudor doble.'],
        [paso(1, 'Sub o sobre'), math('50\\,000-30\\,000=20\\,000\\ \\text{sobreaplicado, no significativo}'),
         p('En dos asientos sería: CIF aplicados 50 000 / CIF reales 30 000 y CIF sobreaplicado 20 000; luego CIF sobreaplicado 20 000 / Costo de ventas 20 000. Juntando los dos, CIF sobreaplicado se cancela y queda el asiento de la alternativa c):'),
         asiento([(1, [('CIF aplicados', 'act-', 50000)], [('CIF reales', 'act', 30000), ('Costo de ventas', 'gas', 20000)], 'Por el cierre de los CIF y el ajuste de la sobreaplicación contra el costo de ventas.')])],
        'c).', chip='ok', teo='t-co-cif'))
    cp7, iipp7, ifpp7, iipt7 = 17800, 700, 1000, 2300
    cpt7 = cp7 + iipp7 - ifpp7
    disp7 = cpt7 + iipt7
    assert disp7 == 19800
    arts.append(mc('sl-co-0', 0, 'Productos disponibles para la venta', 1, 'PC5 2024-2 · Preg. 7',
        '¿A cuánto asciende el costo de los productos disponibles para la venta? Costo de producción 17 800; inventario inicial de productos en proceso 700; inventario final de productos en proceso 1 000; inventario inicial de productos terminados 2 300.',
        ['19 800', '22 100', '20 800', '18 500'], 0,
        ['17 800 + 700 − 1 000 = 17 500 de CPT; + 2 300 = 19 800.', 'Suma el IF de PP en vez de restarlo (17 800 + 700 + 1 000 + 2 300 + 300…): no corresponde.', 'Olvida restar el IF de PP: 17 800 + 700 + 2 300.', 'Es 17 800 + 700: se queda en el costo de productos procesados.'],
        [paso(1, 'CPT'), math('%s+%s-%s=%s' % (fx(cp7), fx(iipp7), fx(ifpp7), fx(cpt7))), paso(2, 'Disponibles para la venta'), math('%s+%s=%s' % (fx(cpt7), fx(iipt7), fx(disp7)))],
        'a) 19 800.', chip='ok'))
    cifa8 = r2(0.5 * (10000 + 6000))
    d8 = cifa8 - 5800
    s8 = dict(pp=35000, pt=49000, cv=56000)
    t8 = sum(s8.values())
    pr8 = {k: r2(d8 * v / t8) for k, v in s8.items()}
    assert d8 == 2200 and pr8 == dict(pp=550, pt=770, cv=880)
    arts.append(mc('sl-co-0', 0, 'Prorrateo de la sobreaplicación entre PP, PT y costo de ventas', 2, 'PC5 2024-2 · Preg. 8',
        'La Empresa Industrial S.A.C. envió a producción MPD por S/ 10 000, incurrió en MOD por S/ 6 000 y en CIF real por S/ 5 800. El CIF aplicado es el 50 % de los costos directos. Saldos finales: MPD 35 000, PP 35 000, PT 49 000 y costo de ventas 56 000. Con el método del prorrateo (entre IF de PP, IF de PT y CV), marque la correcta.',
        ['Existe una sobreaplicación y al producto terminado le correspondería S/ 616.', 'Existe una subaplicación y al producto en proceso le correspondería S/ 550.', 'Existe una sobreaplicación y al costo de venta le corresponde S/ 880.', 'Existe una subaplicación de S/ 2 200.'], 2,
        ['Sí es sobreaplicación, pero a PT le toca 2 200 × 35 % = 770; 616 saldría prorrateando también sobre la MPD.', 'Es sobreaplicación (aplicado 8 000 &gt; real 5 800), no sub.', 'CV: 2 200 × 56 000 ÷ 140 000 = 880.', 'El monto es 2 200, pero es sobreaplicación.'],
        [paso(1, 'CIF aplicado'), p('Costos directos = MPD + MOD = 16 000.'), math('\\text{CIF aplicado}=0.50\\times16\\,000=%s\\qquad %s-5\\,800=%s\\ \\text{(sobreaplicado)}' % (fx(cifa8), fx(cifa8), fx(d8))),
         paso(2, 'Prorrateo (sin la materia prima)'), tabla(['Cuenta', 'Saldo', '%', 'Parte'], [['Productos en proceso', s8['pp'], pct(s8['pp'] / t8, 0), pr8['pp']], ['Productos terminados', s8['pt'], pct(s8['pt'] / t8, 0), pr8['pt']], ['Costo de ventas', s8['cv'], pct(s8['cv'] / t8, 0), pr8['cv']], ['Total', t8, '100 %', d8]], num_cols=(1, 2, 3)),
         p('El saldo de MPD es un distractor: la materia prima todavía no recibió CIF aplicado, así que no participa del prorrateo.')],
        'c).', chip='ok', teo='t-co-cif'))
    cpt10 = 100000 + 25125 - 38750
    if10 = 125460 + cpt10 - 99450
    assert (cpt10, if10) == (86375, 112385)
    arts.append(mc('sl-co-0', 0, 'Inventario final de productos terminados', 2, 'PC5 2024-2 · Preg. 10',
        '¿A cuánto asciende el inventario final de productos terminados? Costo de producción 100 000; II de PP 25 125; IF de PP 38 750; II de PT 125 460; costo de productos terminados y vendidos 99 450.',
        ['115 115', '225 450', '112 385', '99 450'], 2,
        ['Sale de usar mal los signos de los inventarios de PP.', 'Es II PT + costo de producción: se salta el paso de productos en proceso.', 'CPT 86 375; disponibles 211 835; − 99 450 = 112 385.', 'Es el costo de ventas, no el inventario.'],
        [paso(1, 'CPT'), math('100\\,000+25\\,125-38\\,750=%s' % fx(cpt10)), paso(2, 'Despejar el IF de PT'), math('\\text{IF PT}=125\\,460+%s-99\\,450=%s' % (fx(cpt10), fx(if10)))],
        'c) 112 385.', chip='ok'))
    arts.append(mc('sl-co-0', 0, 'Qué forma el costo primo', 1, 'PC5 2024-2 · Preg. 11',
        'La empresa minera Golden Peaks S.A.C. logró identificar los «costos primos» de su proceso productivo. ¿Qué costos desglosó?',
        ['Mano de obra indirecta y materia prima indirecta', 'Materiales directos y CIF sobreaplicado', 'Mano de obra directa y CIF subaplicados', 'Mano de obra directa y materiales directos'], 3,
        ['Son CIF: forman parte del costo de conversión.', 'La sobreaplicación es un ajuste de CIF, no parte del costo primo.', 'La subaplicación también es un ajuste de CIF.', 'Costo primo = MPD + MOD.'],
        [paso(1, 'Definición'), p('Primo = lo «primario» del producto: los materiales directos y la mano de obra directa.')], 'd).', chip='ok', teo='t-co-primo'))
    arts.append(mc('sl-co-0', 0, 'Sub, sobre y otras afirmaciones', 1, 'PC5 2024-2 · Preg. 12',
        'Marque la afirmación correcta.',
        ['Si el CIF real es mayor al CIF aplicado, entonces tendremos un CIF sobreaplicado.', 'Si el CIF real es menor al CIF aplicado, entonces tendremos un CIF subaplicado.', 'La rotación de cuentas por pagar indica cuántas veces en un periodo los inventarios logran rotar del almacén.', 'En el marco de solicitud de un préstamo corporativo al banco, conviene que el nivel de endeudamiento patrimonial de la empresa sea el menor posible.'], 3,
        ['Real mayor que aplicado es <b>sub</b>aplicado: se aplicó de menos.', 'Real menor que aplicado es <b>sobre</b>aplicado.', 'Eso describe la rotación de inventarios, no la de cuentas por pagar.', 'Un banco presta con menos riesgo a una empresa poco endeudada (ver el tema de análisis de estados financieros).'],
        [paso(1, 'La regla'), p('Real &gt; aplicado: subaplicado. Aplicado &gt; real: sobreaplicado. Las alternativas a) y b) la invierten.')], 'd).', chip='ok', teo='t-co-cif'))
    cpt13 = 120000 + 125460 - 95000
    cp13 = cpt13 + 40120 - 25125
    assert (cpt13, cp13, cpt13 + cp13) == (150460, 165455, 315915)
    arts.append(mc('sl-co-0', 0, 'Costo de producción más costo de productos terminados', 3, 'PC5 2024-2 · Preg. 13',
        '¿A cuánto asciende la suma del costo de producción y el costo de productos terminados? II de PP 25 125; IF de PP 40 120; II de PT 95 000; IF de PT 125 460; costo de productos terminados y vendidos 120 000.',
        ['150 460', '165 455', '315 915', '305 910'], 2,
        ['Es solo el CPT.', 'Es solo el costo de producción.', '150 460 + 165 455 = 315 915.', 'Sale de invertir algún inventario.'],
        [paso(1, 'Ir hacia atrás desde el costo de ventas'), math('\\text{CPT}=\\text{CPTV}+\\text{IF PT}-\\text{II PT}=120\\,000+125\\,460-95\\,000=%s' % fx(cpt13)),
         math('\\text{Costo de producción}=\\text{CPT}+\\text{IF PP}-\\text{II PP}=%s+40\\,120-25\\,125=%s' % (fx(cpt13), fx(cp13))),
         paso(2, 'Sumar'), math('%s+%s=%s' % (fx(cpt13), fx(cp13), fx(cpt13 + cp13)))],
        'c) 315 915.', chip='ok'))
    import costos_extra
    arts.append(('g241', 'Ciclo 2024-1', 'PC5 2024-1 (con solucionario).'))
    arts.append(costos_extra.sl_pc5_2024_1())
    arts.append(('g232', 'Ciclo 2023-2', 'PC4 2023-2 (con solucionario). En 2023-2 los costos se evaluaban en la PC4.'))
    arts.append(costos_extra.sl_pc4_2023_2())
    # armar con grupos
    jumpi, body = [], []
    for a in arts:
        if isinstance(a, tuple):
            gid, gt, gn = a
            jumpi.append(('grp-costos-' + gid, gt, 'jump-g'))
            body.append('  <h2 class="ex-group" id="grp-costos-%s">%s</h2>\n  <p class="grp-note">%s</p>' % (gid, gt, gn))
        else:
            import re
            k = sum(1 for x in body if x.startswith('  <article')) + 1
            a = re.sub(r'id="sl-co-\d+"', 'id="sl-co-%d"' % k, a, count=1)
            a = re.sub(r'<span class="num">[^<]*</span>', '<span class="num">%d</span>' % k, a, count=1)
            jumpi.append(('sl-co-%d' % k, str(k), ''))
            body.append(a)
    out.append(jump(jumpi, 'Ir al problema'))
    out.extend(body)
    return '\n'.join(out)


# ================================================================ EJERCICIOS
def co1(kind='', id='co1', num=1, d=None, title='Casio S.A.C.: asientos de una empresa industrial y prorrateo del CIF', src_note=True):
    """Ejercicio 1 de costos (semana 12). d permite cambiar cifras para el ejemplo."""
    D = dict(c1=50000, c2=80000, reb=5000, flete=3000, uso=35000, mod=8000, cifa=40000, term=22000, devpt=2000, vend=15000, gan=0.6,
             lat=12000, latp=0.4, sup=1200, gg=5000, depm=2300, depo=600, mpi=30000, mpiu=4000)
    if d:
        D.update(d)
    c2n = D['c2'] - D['reb'] + D['flete']
    precio = r2(D['vend'] * (1 + D['gan']))
    latc = r2(D['lat'] * D['latp'])
    cifr = latc + D['sup'] + D['depm'] + D['mpiu']
    dif = D['cifa'] - cifr
    pp = D['uso'] + D['mod'] + D['cifa'] - D['term'] + D['devpt']
    pt = D['term'] - D['devpt'] - D['vend']
    cv = D['vend']
    assert pt >= 0
    tot = pp + pt + cv
    ppr = r2(abs(dif) * pp / tot)
    ptr = r2(abs(dif) * pt / tot)
    cvr = r2(abs(dif) - ppr - ptr)
    sobre = dif > 0
    nm = 'CIF sobreaplicado' if sobre else 'CIF subaplicado'
    ne = 'act-' if sobre else 'act'
    E = [
        (1, [('Inventario de materia prima', 'act', D['c1'])], [('Efectivo y equivalentes de efectivo', 'act', D['c1'] / 2), ('Cuentas por pagar comerciales', 'pas', D['c1'] / 2)], 'Por la compra de MPD: mitad al contado y mitad al crédito.'),
        (2, [('Inventario de materia prima', 'act', c2n)], [('Efectivo y equivalentes de efectivo', 'act', c2n)], 'Por la compra al contado: %s − rebaja %s + flete %s.' % (f(D['c2']), f(D['reb']), f(D['flete']))),
        (3, [('Inventario de productos en proceso', 'act', D['uso'])], [('Inventario de materia prima', 'act', D['uso'])], 'Por el envío de MPD a producción.'),
        (4, [('Inventario de productos en proceso', 'act', D['mod'])], [('Remuneraciones por pagar', 'pas', D['mod'])], 'Por los sueldos de los obreros (MOD), aún no pagados.'),
        (5, [('Inventario de productos en proceso', 'act', D['cifa'])], [('CIF aplicados', 'act-', D['cifa'])], 'Por la aplicación de CIF.'),
        (6, [('Inventario de productos terminados', 'act', D['term'])], [('Inventario de productos en proceso', 'act', D['term'])], 'Por los productos terminados.'),
        (7, [('Inventario de productos en proceso', 'act', D['devpt'])], [('Inventario de productos terminados', 'act', D['devpt'])], 'Por la devolución de productos defectuosos a producción.'),
        (8, [('Cuentas por cobrar comerciales', 'act', precio)], [('Ventas', 'ing', precio)], 'Por la venta: costo %s × 1.%s.' % (f(D['vend']), f(D['gan'] * 100))),
        (9, [('Efectivo y equivalentes de efectivo', 'act', precio)], [('Cuentas por cobrar comerciales', 'act', precio)], 'Por el cobro al contado.'),
        (10, [('Costo de ventas', 'gas', D['vend'])], [('Inventario de productos terminados', 'act', D['vend'])], 'Por el costo de lo vendido.'),
        (11, [('CIF reales', 'act', latc), ('Gasto de luz, agua y teléfono', 'gas', D['lat'] - latc)], [('Efectivo y equivalentes de efectivo', 'act', D['lat'])], 'Por la luz, agua y teléfono pagados: %s %% a producción.' % f(D['latp'] * 100)),
        (12, [('CIF reales', 'act', D['sup']), ('Gasto de personal administrativo', 'gas', D['gg'])], [('Efectivo y equivalentes de efectivo', 'act', D['sup'] + D['gg'])], 'Por los sueldos del supervisor de producción (MOI) y del gerente general, pagados.'),
        (13, [('CIF reales', 'act', D['depm']), ('Gasto de depreciación', 'gas', D['depo'])], [('Depreciación acumulada', 'act-', D['depm'] + D['depo'])], 'Por la depreciación de las máquinas de producción (CIF) y de los muebles de oficina (gasto).'),
        (14, [('Inventario de materia prima indirecta', 'act', D['mpi'])], [('Cuentas por pagar comerciales', 'pas', D['mpi'])], 'Por la compra de MPI al crédito.'),
        (15, [('CIF reales', 'act', D['mpiu'])], [('Inventario de materia prima indirecta', 'act', D['mpiu'])], 'Por el envío de MPI a producción.')]
    if sobre:
        E.append((16, [('CIF aplicados', 'act-', D['cifa'])], [('CIF reales', 'act', cifr), (nm, ne, dif)], 'Por el cierre de CIF aplicados contra CIF reales.'))
        E.append((17, [(nm, ne, -(-dif))], [('Inventario de productos en proceso', 'act', ppr), ('Inventario de productos terminados', 'act', ptr), ('Costo de ventas', 'gas', cvr)], 'Por el prorrateo de la sobreaplicación según los saldos.'))
    else:
        E.append((16, [('CIF aplicados', 'act-', D['cifa']), (nm, ne, -dif)], [('CIF reales', 'act', cifr)], 'Por el cierre de CIF aplicados contra CIF reales.'))
        E.append((17, [('Inventario de productos en proceso', 'act', ppr), ('Inventario de productos terminados', 'act', ptr), ('Costo de ventas', 'gas', cvr)], [(nm, ne, -dif)], 'Por el prorrateo de la subaplicación según los saldos.'))
    A = asiento(E)
    s = -1 if sobre else 1
    tpp, spp = cta_t('Productos en proceso', 'c-act', [('3', D['uso']), ('4', D['mod']), ('5', D['cifa']), ('7', D['devpt'])], [('6', D['term'])])
    tpt, spt = cta_t('Productos terminados', 'c-act', [('6', D['term'])], [('7', D['devpt']), ('10', D['vend'])])
    tcr, scr = cta_t('CIF reales', 'c-act', [('11', latc), ('12', D['sup']), ('13', D['depm']), ('15', D['mpiu'])], [])
    assert (spp, spt, scr) == (pp, pt, cifr)
    enun = ('Registre las operaciones de una empresa industrial (sin inventarios iniciales) y ajuste los CIF prorrateando la diferencia entre productos en proceso, productos terminados y costo de ventas.<br>'
            '1) Se adquiere S/ %s de MPD, mitad al contado y mitad al crédito. Se adquiere MPD al contado por S/ %s; se recibe una rebaja de S/ %s y se pagan fletes por S/ %s. '
            '2) Se envía a producción MPD por S/ %s. 3) Los sueldos de los obreros ascienden a S/ %s y no han sido cancelados. 4) El CIF aplicado es S/ %s. '
            '5) Se terminan productos por S/ %s. 6) El jefe de almacén devuelve a producción productos terminados por S/ %s por estar defectuosos. '
            '7) Se venden al contado productos terminados valorizados en S/ %s, con un %s %% de ganancia sobre el costo. '
            '8) CIF reales: a) la luz, agua y teléfono (ya pagados) suman S/ %s; el %s %% es de producción. b) Sueldo del supervisor de producción S/ %s y del gerente general S/ %s, pagados. '
            'c) Depreciación de las máquinas de producción S/ %s y de los muebles de oficina S/ %s. d) Se adquiere MPI al crédito por S/ %s. e) Se envía a producción MPI por S/ %s. '
            '9) Ajuste el CIF aplicado contra el CIF real y prorratee la diferencia.'
            % (f(D['c1']), f(D['c2']), f(D['reb']), f(D['flete']), f(D['uso']), f(D['mod']), f(D['cifa']), f(D['term']), f(D['devpt']), f(D['vend']), f(D['gan'] * 100),
               f(D['lat']), f(D['latp'] * 100), f(D['sup']), f(D['gg']), f(D['depm']), f(D['depo']), f(D['mpi']), f(D['mpiu'])))
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('az', 'MPD') + ' que entra a almacén (con ' + u('az', 'rebaja') + ' y ' + u('az', 'flete') + '); ' + u('mo', 'sueldos de los obreros') + ' = MOD; '
             + u('ve', 'luz de producción, supervisor, depreciación de máquinas y MPI enviada') + ' = CIF reales; ' + u('ma', 'parte de oficina de la luz, gerente general y muebles de oficina') + ' = gastos; '
             + u('ve', 'venta con ' + f(D['gan'] * 100) + ' % de ganancia') + '.'),
        p('El flete es parte del costo de la materia prima (se suma) y la rebaja lo reduce: %s − %s + %s = %s.' % (f(D['c2']), f(D['reb']), f(D['flete']), f(c2n))),
        p('«Valorizados en %s» es el <b>costo</b>; el precio es el costo más el %s %%: %s × %s = %s.' % (f(D['vend']), f(D['gan'] * 100), f(D['vend']), f(1 + D['gan']), f(precio))),
        paso(2, 'Asientos'),
        A,
        paso(3, 'Saldos antes del ajuste'),
        ctas(tpp, tpt, tcr),
        math('\\text{CIF aplicados}-\\text{CIF reales}=%s-%s=%s\\ \\text{(%s)}' % (fx(D['cifa']), fx(cifr), fx(abs(dif)), 'sobreaplicado' if sobre else 'subaplicado')),
        paso(4, 'Prorrateo'),
        tabla(['Cuenta', 'Saldo', '%', 'Ajuste', 'Saldo ajustado'], [
            ['Productos en proceso', pp, pct(pp / tot), ppr, pp + s * ppr], ['Productos terminados', pt, pct(pt / tot), ptr, pt + s * ptr],
            ['Costo de ventas', cv, pct(cv / tot), cvr, cv + s * cvr], ['Total', tot, '100 %', abs(dif), tot + s * abs(dif)]], num_cols=(1, 2, 3, 4)),
        p('Cada cuenta recibe la diferencia × su saldo ÷ %s. El último monto se calcula por diferencia para que el total sea exacto.' % f(tot)),
    ])
    resp = 'CIF reales S/ %s y aplicados S/ %s: %s de S/ %s. Prorrateo: PP %s, PT %s y costo de ventas %s; costo de ventas ajustado S/ %s.' % (
        f(cifr), f(D['cifa']), 'sobreaplicación' if sobre else 'subaplicación', f(abs(dif)), f(ppr), f(ptr), f(cvr), f(cv + s * cvr))
    err = None
    chip = None
    goto, gl = 'ex-co1-1', None
    if kind == '':
        chip = 'bad'
        err = ('<b>En el solucionario:</b> (1) el estado de costo de la hoja «ECPTyV» está mal: pone MOD 0 y termina con un costo de ventas negativo (−4 668.67); (2) usa otros datos para la venta («se venden PT por 15 000 y su costo fue 5 000») '
               'en lugar de los del enunciado (productos valorizados en 15 000 con 60 % de ganancia), por eso su prorrateo da PT 5 006.02 y CV 1 668.67; (3) registra la venta al contado directo en Efectivo. '
               'Con los datos del enunciado, el saldo de productos terminados es 22 000 − 2 000 − 15 000 = 5 000 y el costo de ventas 15 000. El enunciado mezcla «$» y «S/»: todo se toma en soles.')
    else:
        goto, gl = 'co1', 'Parecido al ejercicio 1 ↑'
    return article(kind, id, num, title, 3, enun, sol, resp, chip=chip, teo='t-co-asientos t-co-cif', goto=goto, goto_label=gl, err=err)


def co2(kind='', id='co2', num=2, d=None, title='Bazinga S.A.C.: transacciones del mes y estado de costo con prorrateo'):
    D = dict(mpd=90000, mpi=80000, u1d=60000, u1i=15000, devp=10000, devprov=5000, u2d=15000, u2i=10000, term=50000, devpt=2500, mod=8000, gg=5000, gp=3000,
             la=9000, lap=.5, alq=6000, alqp=.6, mueb=25000, tm=.2, maq=50000, tq=.1, vta=40000, cvta=20000, tasa=.2, iipp=10000, iipt=15000)
    if d:
        D.update(d)
    depm, depq = r2(D['mueb'] * D['tm'] / 12), r2(D['maq'] * D['tq'] / 12)
    lac, alqc = r2(D['la'] * D['lap']), r2(D['alq'] * D['alqp'])
    mpu = D['u1d'] - D['devp'] + D['u2d']
    cifa = r2(D['tasa'] * mpu)
    cifr = r2(D['u1i'] + D['u2i'] + D['gp'] + lac + alqc + depq)
    pp = D['iipp'] + D['u1d'] - D['devp'] + D['u2d'] + D['devpt'] + D['mod'] + cifa - D['term']
    pt = D['iipt'] + D['term'] - D['devpt'] - D['cvta']
    cv = D['cvta']
    dif = r2(cifr - cifa)
    tot = pp + pt + cv
    ppr = r2(abs(dif) * pp / tot)
    ptr = r2(abs(dif) * pt / tot)
    cvr = r2(abs(dif) - ppr - ptr)
    sub = dif > 0
    s = 1 if sub else -1
    nm, ne = ('CIF subaplicado', 'act') if sub else ('CIF sobreaplicado', 'act-')
    E = [
        (1, [('Inventario de materia prima directa', 'act', D['mpd'])], [('Efectivo y equivalentes de efectivo', 'act', D['mpd'] / 2), ('Anticipos a proveedores', 'act', D['mpd'] / 2)], 'Por la compra de MPD: mitad al contado y mitad con el saldo a favor que se tenía con el proveedor.'),
        (2, [('Inventario de materia prima indirecta', 'act', D['mpi'])], [('Cuentas por pagar comerciales', 'pas', D['mpi'])], 'Por la compra de MPI al crédito.'),
        (3, [('Inventario de productos en proceso', 'act', D['u1d']), ('CIF reales', 'act', D['u1i'])], [('Inventario de materia prima directa', 'act', D['u1d']), ('Inventario de materia prima indirecta', 'act', D['u1i'])], 'Por la MPD y la MPI enviadas a producción.'),
        (4, [('Inventario de materia prima directa', 'act', D['devp'])], [('Inventario de productos en proceso', 'act', D['devp'])], 'Por la MPD que producción devuelve al almacén.'),
        (5, [('Efectivo y equivalentes de efectivo', 'act', D['devprov'])], [('Inventario de materia prima directa', 'act', D['devprov'])], 'Por la devolución de MPD al proveedor, que reembolsa el dinero.'),
        (6, [('Inventario de productos en proceso', 'act', D['u2d']), ('CIF reales', 'act', D['u2i'])], [('Inventario de materia prima directa', 'act', D['u2d']), ('Inventario de materia prima indirecta', 'act', D['u2i'])], 'Por el segundo envío de MPD y MPI a producción.'),
        (7, [('Inventario de productos terminados', 'act', D['term'])], [('Inventario de productos en proceso', 'act', D['term'])], 'Por los productos terminados.'),
        (8, [('Inventario de productos en proceso', 'act', D['devpt'])], [('Inventario de productos terminados', 'act', D['devpt'])], 'Por los productos devueltos a producción por no estar acabados.'),
        (9, [('Inventario de productos en proceso', 'act', D['mod']), ('CIF reales', 'act', D['gp']), ('Gasto de personal administrativo', 'gas', D['gg'])], [('Efectivo y equivalentes de efectivo', 'act', D['mod'] + D['gp'] + D['gg'])], 'Por los sueldos pagados: obreros (MOD), gerente de producción (MOI) y gerente general (gasto).'),
        (10, [('CIF reales', 'act', lac), ('Gasto de luz y agua', 'gas', D['la'] - lac)], [('Otras cuentas por pagar', 'pas', D['la'])], 'Por el recibo de luz y agua, aún no pagado: %s %% producción.' % f(D['lap'] * 100)),
        (11, [('CIF reales', 'act', alqc), ('Gasto de alquiler', 'gas', D['alq'] - alqc)], [('Efectivo y equivalentes de efectivo', 'act', D['alq'])], 'Por el alquiler pagado: %s %% producción.' % f(D['alqp'] * 100)),
        (12, [('CIF reales', 'act', depq), ('Gasto de depreciación', 'gas', depm)], [('Depreciación acumulada', 'act-', depq + depm)], 'Por la depreciación del mes: máquinas (CIF) y muebles de oficina (gasto).'),
        (13, [('Cuentas por cobrar comerciales', 'act', D['vta'])], [('Ventas', 'ing', D['vta'])], 'Por la venta.'),
        (14, [('Efectivo y equivalentes de efectivo', 'act', D['vta'])], [('Cuentas por cobrar comerciales', 'act', D['vta'])], 'Por el cobro al contado.'),
        (15, [('Costo de ventas', 'gas', cv)], [('Inventario de productos terminados', 'act', cv)], 'Por el costo de lo vendido.'),
        (16, [('Inventario de productos en proceso', 'act', cifa)], [('CIF aplicados', 'act-', cifa)], 'Por la aplicación de CIF: %s %% de la MPD utilizada (%s).' % (f(D['tasa'] * 100), f(mpu)))]
    if sub:
        E.append((17, [('CIF aplicados', 'act-', cifa), (nm, ne, dif)], [('CIF reales', 'act', cifr)], 'Por el cierre de CIF.'))
        E.append((18, [('Inventario de productos en proceso', 'act', ppr), ('Inventario de productos terminados', 'act', ptr), ('Costo de ventas', 'gas', cvr)], [(nm, ne, dif)], 'Por el prorrateo de la subaplicación.'))
    else:
        E.append((17, [('CIF aplicados', 'act-', cifa)], [('CIF reales', 'act', cifr), (nm, ne, -dif)], 'Por el cierre de CIF.'))
        E.append((18, [(nm, ne, -dif)], [('Inventario de productos en proceso', 'act', ppr), ('Inventario de productos terminados', 'act', ptr), ('Costo de ventas', 'gas', cvr)], 'Por el prorrateo de la sobreaplicación.'))
    A = asiento(E)
    ifpp, ifpt = r2(pp + s * ppr), r2(pt + s * ptr)
    est, r = estado_costo('Bazinga S.A.C.', 'Estado de costo de productos terminados y vendidos · marzo de 2019 · en soles (CIF reales, inventarios finales ajustados)',
                          dict(iimp=0, compras=D['mpd'], dev=D['devprov'], ifmp=D['mpd'] - D['devprov'] - mpu, mod=D['mod'], cif=cifr, iipp=D['iipp'], ifpp=ifpp, iipt=D['iipt'], ifpt=ifpt))
    cva = r2(cv + s * cvr)
    assert abs(r['cptv'] - cva) < 0.02, (r['cptv'], cva)
    enun = ('Bazinga S.A.C. fabrica tazas. Cada vez que se utiliza MPD, la empresa aplica un CIF equivalente al %s %% de la MPD utilizada. Inventarios iniciales: PP S/ %s y PT S/ %s. Transacciones de marzo de 2019:<br>'
            '1) Compra de MPD por S/ %s: mitad al contado y mitad con un saldo a favor que se tenía con el proveedor. 2) Compra de MPI al crédito por S/ %s. 3) Producción solicita MPD por S/ %s y MPI por S/ %s. '
            '4) Producción devuelve al almacén S/ %s de MPD. 5) Se devuelve MPD al proveedor por S/ %s y se recibe el dinero. 6) Producción solicita MPD por S/ %s e indirecta por S/ %s. 7) Se terminan productos por S/ %s. '
            '8) El almacén devuelve a producción S/ %s de productos no acabados. 9) Sueldos pagados: obreros S/ %s, gerente general S/ %s, gerente de producción S/ %s. 10) Luz y agua S/ %s, por pagar; %s %% es de producción. '
            '11) Se paga alquiler por S/ %s; %s %% es de producción. 12) Activos fijos: muebles de oficina S/ %s (depreciación %s %% anual) y máquinas de producción S/ %s (%s %% anual); registre la depreciación del mes. '
            '13) Se vende al contado por S/ %s productos que costaron S/ %s. Registre las transacciones, aplique los CIF, prorratee la diferencia según los saldos finales de PP, PT y costo de ventas, y elabore el estado de costo.'
            % (f(D['tasa'] * 100), f(D['iipp']), f(D['iipt']), f(D['mpd']), f(D['mpi']), f(D['u1d']), f(D['u1i']), f(D['devp']), f(D['devprov']), f(D['u2d']), f(D['u2i']), f(D['term']), f(D['devpt']),
               f(D['mod']), f(D['gg']), f(D['gp']), f(D['la']), f(D['lap'] * 100), f(D['alq']), f(D['alqp'] * 100), f(D['mueb']), f(D['tm'] * 100), f(D['maq']), f(D['tq'] * 100), f(D['vta']), f(D['cvta'])))
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'CIF aplicado = ' + f(D['tasa'] * 100) + ' % de la MPD utilizada') + '; ' + u('az', 'MPD y MPI') + ' se compran a sus almacenes; lo que producción ' + u('az', 'devuelve') + ' vuelve al almacén; '
             + u('mo', 'obreros') + ' = MOD; ' + u('ve', 'gerente de producción, MPI usada, parte de planta de luz y alquiler, depreciación de máquinas') + ' = CIF reales; '
             + u('ma', 'gerente general, parte de oficina, depreciación de muebles') + ' = gastos.'),
        paso(2, 'Cálculos previos'),
        math('\\text{MPD utilizada}=%s-%s+%s=%s\\qquad\\text{CIF aplicados}=%s\\times%s=\\ve{%s}' % (fx(D['u1d']), fx(D['devp']), fx(D['u2d']), fx(mpu), f(D['tasa']), fx(mpu), fx(cifa))),
        math('\\text{Depreciación mensual: muebles}=\\frac{%s\\times%s}{12}=%s\\qquad\\text{máquinas}=\\frac{%s\\times%s}{12}=%s' % (fx(D['mueb']), f(D['tm']), fx(depm), fx(D['maq']), f(D['tq']), fx(depq))),
        paso(3, 'Asientos'),
        A,
        paso(4, 'Diferencia y prorrateo'),
        math('\\text{CIF reales}=%s+%s+%s+%s+%s+%s=%s' % (fx(D['u1i']), fx(D['u2i']), fx(D['gp']), fx(lac), fx(alqc), fx(depq), fx(cifr))),
        math('\\text{CIF reales}-\\text{CIF aplicados}=%s-%s=%s\\ \\text{(%s)}' % (fx(cifr), fx(cifa), fx(abs(dif)), 'subaplicado' if sub else 'sobreaplicado')),
        tabla(['Cuenta', 'Saldo', '%', 'Ajuste', 'Saldo ajustado'], [
            ['Productos en proceso', pp, pct(pp / tot), ppr, ifpp], ['Productos terminados', pt, pct(pt / tot), ptr, ifpt],
            ['Costo de ventas', cv, pct(cv / tot), cvr, cva], ['Total', tot, '100 %', abs(dif), r2(tot + s * abs(dif))]], num_cols=(1, 2, 3, 4)),
        paso(5, 'Estado de costo'),
        p('Como la diferencia se prorrateó, el estado se arma con los <b>CIF reales</b> y con los inventarios finales ya ajustados; así el costo de ventas que sale es el ajustado.'),
        est,
    ])
    resp = 'CIF aplicados S/ %s, reales S/ %s: %s S/ %s. Inventarios ajustados: PP S/ %s y PT S/ %s; costo de ventas ajustado S/ %s.' % (
        f(cifa), f(cifr), 'subaplicación de' if sub else 'sobreaplicación de', f(abs(dif)), f(ifpp), f(ifpt), f(cva))
    if kind == '':
        return article('', id, num, title, 3, enun, sol, resp, chip='ok', teo='t-co-asientos t-co-cif t-co-estado', goto='ex-co2-1',
                       err='<b>En el solucionario:</b> los cálculos son correctos (CIF reales 36 516.67, aplicados 13 000, subaplicación 23 516.67 prorrateada sobre 48 500, 42 500 y 20 000). Solo registra la venta al contado directo en Efectivo y registra primero el gasto por naturaleza para pasarlo después a CIF reales; aquí se carga CIF reales directamente, que da lo mismo.')
    return article(kind, id, num, title, 3, enun, sol, resp, teo='t-co-asientos t-co-cif t-co-estado', goto='co2', goto_label='Parecido al ejercicio 2 ↑')


def co3(kind='', id='co3', num=3, d=None, title='Pastelería: costo del producto o gasto del periodo'):
    """Registro de empresa industrial (semana 12): clasificar y armar el estado de resultados."""
    D = d or dict(vb=350000, dev=25000, sadm=15000, sven=8000, spast=9800, ssup=3400, alqt=21000, alqf=17000, latt=2500, lato=800, latf=900, depp=1230, depv=898, ins=78000, dpp=500, int=1490)
    prod = [('Insumos para producir pasteles (MPD)', D['ins']), ('Sueldos de pasteleros (MOD)', D['spast']), ('Sueldo del supervisor de pasteleros (MOI)', D['ssup']),
            ('Alquiler del taller de producción', D['alqf']), ('Luz, agua y teléfono del taller', D['latf']), ('Depreciación de maquinaria de producción', D['depp'])]
    per = [('Sueldos del personal administrativo', D['sadm']), ('Sueldos del personal de ventas', D['sven']), ('Alquiler de la tienda', D['alqt']),
           ('Luz, agua y teléfono de la tienda', D['latt']), ('Luz, agua y teléfono de la oficina', D['lato']), ('Depreciación de equipos para la venta', D['depv'])]
    costo = sum(m for _, m in prod)
    gop = sum(m for _, m in per)
    vn = D['vb'] - D['dev'] - D['dpp']
    ub = vn - costo
    uo = ub - gop
    uai = uo + D['int']
    primo = D['ins'] + D['spast']
    conv = D['spast'] + D['ssup'] + D['alqf'] + D['latf'] + D['depp']
    rows = [('row', 'Ventas brutas', D['vb'], 'c-ing'), ('row', '(−) Devoluciones y rebajas sobre ventas', -D['dev'], 'i1'), ('row', '(−) Descuentos por pronto pago concedidos', -D['dpp'], 'i1'),
            ('sub', 'Ventas netas', vn), ('row', '(−) Costo de ventas', -costo, 'c-ccv'), ('sub', 'Utilidad bruta', ub)]
    rows += [('row', '(−) ' + a, -m, 'i1 c-gas') for a, m in per]
    rows += [('sub', 'Utilidad operativa', uo), ('row', '(+) Ingresos por intereses', D['int'], 'c-ing'), ('tot', 'Utilidad antes de impuestos', uai)]
    er = eeff('Pastelería', 'Estado de resultados del año · en soles (se vendió todo lo producido)', rows)
    enun = ('Una pastelería produce pasteles y quiere su estado de resultados. Todo lo producido en el año se vendió (no hay inventarios). Datos en soles: ventas brutas %s; devoluciones y rebajas sobre ventas %s; sueldos del personal administrativo %s; '
            'sueldos del personal de ventas %s; sueldos de los pasteleros %s; sueldo del supervisor de pasteleros %s; alquiler de la tienda %s; alquiler del taller de producción %s; luz, agua y teléfono de la tienda %s, '
            'de la oficina %s y del taller %s; depreciación de maquinaria de producción %s; depreciación de equipos para la venta %s; insumos para producir pasteles %s; descuento por pronto pago concedido %s; ingreso por intereses %s. '
            'Clasifique cada partida como costo del producto o gasto del periodo, calcule el costo primo y el de conversión y elabore el estado de resultados hasta la utilidad antes de impuestos.'
            % tuple(f(D[k]) for k in ['vb', 'dev', 'sadm', 'sven', 'spast', 'ssup', 'alqt', 'alqf', 'latt', 'lato', 'latf', 'depp', 'depv', 'ins', 'dpp', 'int']))
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Todo lo que dice ' + u('ve', '«taller», «producción», «pasteleros» o «supervisor de pasteleros»') + ' es costo del producto; lo que dice ' + u('ma', '«tienda», «oficina», «administrativo» o «ventas»') + ' es gasto del periodo.'),
        paso(2, 'Clasificar'),
        tabla(['Costo del producto', 'Monto'], [[a, m] for a, m in prod] + [['Total costo de producción', costo]], num_cols=(1,)),
        tabla(['Gasto del periodo (operativo)', 'Monto'], [[a, m] for a, m in per] + [['Total gastos operativos', gop]], num_cols=(1,)),
        p('El descuento por pronto pago concedido resta de las ventas (criterio del curso) y el ingreso por intereses va después de la utilidad operativa.'),
        paso(3, 'Costo primo y de conversión'),
        math('\\text{Primo}=\\az{%s}+\\mo{%s}=%s\\qquad\\text{Conversión}=\\mo{%s}+\\ve{%s}=%s' % (fx(D['ins']), fx(D['spast']), fx(primo), fx(D['spast']), fx(conv - D['spast']), fx(conv))),
        paso(4, 'Estado de resultados'),
        er,
        p('Como no hay inventarios, todo el costo de producción se vendió y es el costo de ventas.'),
    ])
    resp = 'Costo de producción (= costo de ventas) S/ %s; gastos operativos S/ %s; costo primo S/ %s; costo de conversión S/ %s; utilidad antes de impuestos S/ %s.' % (f(costo), f(gop), f(primo), f(conv), f(uai))
    if kind == '':
        return article('', id, num, title, 2, enun, sol, resp, chip='warnc', teo='t-co-clasif t-co-primo t-co-er', goto='ex-co3-1')
    return article(kind, id, num, title, 2, enun, sol, resp, teo='t-co-clasif t-co-primo t-co-er', goto='co3', goto_label='Parecido al ejercicio 3 ↑')


def ejercicios():
    out = [LEG, DIF_LEG]
    out.append('  <div class="box"><p>Ejercicios de costos del material «para practicar» del curso (semana 12): asientos de una empresa industrial, prorrateo de la diferencia de CIF, estado de costo y clasificación de costos. En los problemas de texto, el primer paso es leer el enunciado marcando cada dato con un color.</p></div>')
    out.append(errtable([
        ('1', 'Estado de costo con MOD 0 y costo de ventas −4 668.67; usa otros datos para la venta (precio 15 000, costo 5 000)', 'Con los datos del enunciado: costo de lo vendido 15 000 y precio 24 000; prorrateo PP 21 025.30, PT 1 668.67 y CV 5 006.03'),
        ('4', 'Depreciación con otros datos (maquinaria 50 000, máquina nueva al 20 % por el mes completo, muebles 45 000): CIF reales 12 633.33', 'Con los datos del enunciado: depreciación 1 000 + 125 y muebles 175; CIF reales 12 425, sobreaplicación 2 575'),
        ('1, 2 y 4', 'Venta al contado directo en Efectivo', 'Criterio del curso: cuentas por cobrar y luego el cobro')]))
    import costos_extra
    out.append(jump([('co1', '1', 'bad'), ('co2', '2', ''), ('co3', '3', 'warnc'), ('co4', '4', 'bad')]))
    out.append(co1())
    out.append(co2())
    out.append(co3())
    out.append(costos_extra.co4())
    return '\n'.join(out)


# ================================================================ EJEMPLOS
def ejemplos():
    out = [LEG, DIF_LEG]
    out.append('  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay un ejemplo por cada ejercicio (por ejemplo, 1.1 se parece al ejercicio 1), con cifras nuevas que cuadran.</p></div>')
    out.append(jump([('grp-costos-teo', 'Teoría', ''), ('ex-co1-1', '1', ''), ('ex-co2-1', '2', ''), ('ex-co3-1', '3', ''), ('ex-co4-1', '4', '')], 'Ir a los ejemplos del ejercicio'))
    out.append('  <h2 class="ex-group" id="grp-costos-teo">Ejemplos de la teoría</h2>')
    # T1 clasificación
    items = [('Tela para las camisas', 'Directo', 'Variable', 'Producto (MPD)'), ('Sueldo de las costureras (por destajo)', 'Directo', 'Variable', 'Producto (MOD)'),
             ('Sueldo del supervisor de planta', 'Indirecto', 'Fijo', 'Producto (CIF)'), ('Hilo y botones', 'Indirecto', 'Variable', 'Producto (CIF: MPI)'),
             ('Depreciación lineal de las máquinas de coser', 'Indirecto', 'Fijo', 'Producto (CIF)'), ('Alquiler de la oficina administrativa', '—', 'Fijo', 'Periodo (gasto de administración)'),
             ('Comisión de 5 % a los vendedores', '—', 'Variable', 'Periodo (gasto de ventas)'), ('Luz: 80 % planta y 20 % tienda', 'Indirecto', 'Mixto', '80 % producto (CIF), 20 % periodo')]
    out.append(article('ex ex-teo', 'ex-t-co-clasif', 'T1', 'Clasificar los costos de una fábrica de camisas', 1,
        'Una fábrica de camisas tiene estos costos. Clasifique cada uno: directo o indirecto, fijo o variable, del producto o del periodo.<br>' + '; '.join(i[0] for i in items) + '.',
        '\n'.join([paso(1, 'Las tres preguntas para cada costo'), tabla(['Costo', '¿Directo?', '¿Fijo o variable?', '¿Producto o periodo?'], [list(i) for i in items]),
                   p('Lo de oficina y ventas no se pregunta si es directo al producto: es gasto del periodo.')]),
        'Ver la tabla: lo de planta es costo del producto (MPD, MOD o CIF); lo de oficina y ventas es gasto del periodo.', teo='t-co-clasif', goto='t-co-clasif', goto_label='Ver la teoría ↑'))
    # T2 primo
    mpd, mod, cif = 120000, 45000, 38000
    out.append(article('ex ex-teo', 'ex-t-co-primo', 'T2', 'Costo primo, de conversión y de producción', 1,
        'MPD utilizada S/ 120 000; MOD S/ 45 000; CIF S/ 38 000. Calcule el costo primo, el de conversión y el costo de producción. ¿Por qué primo + conversión no es el costo de producción?',
        '\n'.join([paso(1, 'Las tres fórmulas'), math('\\text{Primo}=%s+%s=%s' % (fx(mpd), fx(mod), fx(mpd + mod))), math('\\text{Conversión}=%s+%s=%s' % (fx(mod), fx(cif), fx(mod + cif))),
                   math('\\text{Producción}=%s+%s+%s=%s' % (fx(mpd), fx(mod), fx(cif), fx(mpd + mod + cif))),
                   p('Primo + conversión = %s, que es %s más que el costo de producción: es la MOD, que está en los dos.' % (f(mpd + 2 * mod + cif), f(mod)))]),
        'Primo S/ %s; conversión S/ %s; costo de producción S/ %s.' % (f(mpd + mod), f(mod + cif), f(mpd + mod + cif)), teo='t-co-primo', goto='t-co-primo', goto_label='Ver la teoría ↑'))
    # T3 estado
    dd = dict(iimp=18000, compras=96000, fletes=2000, dev=4000, ifmp=22000, mod=54000, cif=41000, iipp=15000, ifpp=19000, iipt=26000, ifpt=31000)
    est, r = estado_costo('Textil Andina S.A.C.', 'Estado de costo de productos terminados y vendidos · en soles', dd)
    out.append(article('ex ex-teo', 'ex-t-co-estado', 'T3', 'Estado de costo completo', 2,
        'II MP 18 000; compras de MP 96 000; fletes sobre compras 2 000; devoluciones sobre compras 4 000; IF MP 22 000; MOD 54 000; CIF 41 000; II PP 15 000; IF PP 19 000; II PT 26 000; IF PT 31 000. Elabore el estado de costo de productos terminados y vendidos.',
        '\n'.join([paso(1, 'Materia prima utilizada'), math('18\\,000+(96\\,000+2\\,000-4\\,000)-22\\,000=%s' % fx(r['mpu'])),
                   paso(2, 'Las tres cascadas'), est]),
        'MPD utilizada S/ %s; CPT S/ %s; CPTV S/ %s.' % (f(r['mpu']), f(r['cpt']), f(r['cptv'])), teo='t-co-estado', goto='t-co-estado', goto_label='Ver la teoría ↑'))
    # T4 CIF
    tasa = 250000 / 20000
    hr = 21000
    cifa = tasa * hr
    cifr = 255000
    out.append(article('ex ex-teo', 'ex-t-co-cif', 'T4', 'Tasa de aplicación y subaplicación', 2,
        'Al inicio del año se presupuestaron CIF por S/ 250 000 y 20 000 horas-máquina. En el año se trabajaron 21 000 horas-máquina y los CIF reales fueron S/ 255 000. Calcule la tasa, los CIF aplicados y la diferencia. ¿Cómo se ajusta si no es significativa?',
        '\n'.join([paso(1, 'Tasa'), math('\\text{tasa}=\\frac{250\\,000}{20\\,000}=%s\\ \\text{por hora-máquina}' % f(tasa, 2)),
                   paso(2, 'CIF aplicados con las horas reales'), math('%s\\times%s=\\ve{%s}' % (f(tasa, 2), fx(hr), fx(cifa))),
                   paso(3, 'Comparar'), math('%s-%s=%s' % (fx(cifr), fx(cifa), fx(cifr - cifa))), p('Los aplicados (%s) superan a los reales (%s): es una <b>sobreaplicación</b> de %s. Cuidado: las horas reales fueron más que las presupuestadas y por eso se aplicó más.' % (f(cifa), f(cifr), f(cifa - cifr))),
                   asiento([(1, [('CIF aplicados', 'act-', cifa)], [('CIF reales', 'act', cifr), ('CIF sobreaplicado', 'act-', cifa - cifr)], 'Por el cierre de los CIF.'),
                            (2, [('CIF sobreaplicado', 'act-', cifa - cifr)], [('Costo de ventas', 'gas', cifa - cifr)], 'Por el ajuste no significativo: baja el costo de ventas.')])]),
        'Tasa S/ %s por hora; CIF aplicados S/ %s; sobreaplicación de S/ %s que reduce el costo de ventas.' % (f(tasa, 2), f(cifa), f(cifa - cifr)), teo='t-co-cif', goto='t-co-cif', goto_label='Ver la teoría ↑'))
    # T5 asientos
    out.append(article('ex ex-teo', 'ex-t-co-asientos', 'T5', 'El recorrido completo en asientos', 2,
        'Una fábrica compra MP al crédito por S/ 30 000; envía a producción S/ 24 000; devenga MOD por S/ 10 000; aplica CIF al 50 % de la MOD; termina productos por S/ 36 000; vende al crédito por S/ 50 000 productos que costaron S/ 30 000.',
        '\n'.join([paso(1, 'Un asiento por cada paso del flujo'), asiento([
            (1, [('Inventario de materia prima', 'act', 30000)], [('Cuentas por pagar comerciales', 'pas', 30000)], 'Compra de MP al crédito.'),
            (2, [('Inventario de productos en proceso', 'act', 24000)], [('Inventario de materia prima', 'act', 24000)], 'Consumo de MPD.'),
            (3, [('Inventario de productos en proceso', 'act', 10000)], [('Remuneraciones por pagar', 'pas', 10000)], 'MOD devengada.'),
            (4, [('Inventario de productos en proceso', 'act', 5000)], [('CIF aplicados', 'act-', 5000)], 'CIF aplicados: 50 % × 10 000.'),
            (5, [('Inventario de productos terminados', 'act', 36000)], [('Inventario de productos en proceso', 'act', 36000)], 'Productos terminados.'),
            (6, [('Cuentas por cobrar comerciales', 'act', 50000)], [('Ventas', 'ing', 50000)], 'Venta al crédito.'),
            (7, [('Costo de ventas', 'gas', 30000)], [('Inventario de productos terminados', 'act', 30000)], 'Costo de la venta.')]),
            p('Quedan: MP 6 000, PP 24 000 + 10 000 + 5 000 − 36 000 = 3 000 y PT 6 000.')]),
        'Siete asientos; saldos finales MP S/ 6 000, PP S/ 3 000 y PT S/ 6 000.', teo='t-co-asientos', goto='t-co-asientos', goto_label='Ver la teoría ↑'))
    # T6 ER
    erh, e = er_ind('Metalúrgica Sur S.A.C.', 'Estado de resultados · en soles', 900000, 612000 + 8000, 150000, 20000, 0.295, ajuste=8000, cv0=612000)
    out.append(article('ex ex-teo', 'ex-t-co-er', 'T6', 'Estado de resultados con CIF subaplicado', 2,
        'Ventas netas S/ 900 000; CPTV antes del ajuste S/ 612 000; CIF subaplicado no significativo S/ 8 000; gastos de administración y ventas S/ 150 000; gastos financieros S/ 20 000; impuesto a la renta 29.5 %.',
        '\n'.join([paso(1, 'Costo de ventas ajustado'), math('612\\,000+8\\,000=620\\,000'), paso(2, 'Estado de resultados'), erh]),
        'Utilidad bruta S/ %s; utilidad neta S/ %s.' % (f(e['ub']), f(e['un'], 2)), teo='t-co-er', goto='t-co-er', goto_label='Ver la teoría ↑'))
    out.append('  <h2 class="ex-group" id="grp-costos-unidad">Ejemplos parecidos a los ejercicios</h2>')
    out.append(co1(kind='ex', id='ex-co1-1', num='1.1', title='Fábrica de muebles: asientos y prorrateo de una subaplicación',
                   d=dict(c1=40000, c2=60000, reb=4000, flete=2000, uso=50000, mod=12000, cifa=9000, term=48000, devpt=3000, vend=30000, gan=0.5,
                          lat=10000, latp=0.7, sup=2500, gg=6000, depm=3000, depo=800, mpi=8000, mpiu=5000)))
    out.append(co2(kind='ex', id='ex-co2-1', num='2.1', title='Fábrica de vasos: transacciones del mes con sobreaplicación',
                   d=dict(mpd=70000, mpi=30000, u1d=40000, u1i=6000, devp=4000, devprov=3000, u2d=20000, u2i=4000, term=60000, devpt=2000, mod=15000, gg=6000, gp=2500,
                          la=6000, lap=.5, alq=8000, alqp=.75, mueb=36000, tm=.1, maq=60000, tq=.1, vta=70000, cvta=45000, tasa=.4, iipp=12000, iipt=20000)))
    out.append(co3(kind='ex', id='ex-co3-1', num='3.1', title='Panadería: costo del producto o gasto del periodo',
                   d=dict(vb=280000, dev=12000, sadm=18000, sven=9000, spast=24000, ssup=6000, alqt=12000, alqf=15000, latt=1800, lato=700, latf=2600, depp=2400, depv=600, ins=64000, dpp=1000, int=900)))
    import costos_extra
    out.append(costos_extra.co4(kind='ex', id='ex-co4-1', num='4.1', title='Fábrica de mermeladas: un mes completo con subaplicación',
                                d=dict(ii_carne=40000, ii_esp=8000, ii_mpi=3000, iipp=6000, iipt=9000, c_carne=20000, c_mpi=4000, seg=9600, segp=.75, dev=2000,
                                       u_carne=24000, u_esp=6000, tasa=.25, u_mpi=900, alq=6000, alqp=.8, maq_n=24000, vida=8, c_esp=10000, lat=4000, latp=.75, term=30000,
                                       vta=60000, ifpt=5000, gg=3000, sec=1400, sup=1800, obr=4, sobr=900, vig=600, lim=500, maq=48000, tmaq=.1, mueb=12000, tmueb=.1)))
    return '\n'.join(out)


# ================================================================ INTERACTIVO
def interactivo():
    out = [LEG]
    out.append('  <div class="box"><h3>Para explorar</h3><p>Mueve los controles y mira cómo viajan los costos por los inventarios hasta el costo de ventas. Aquí nada se califica; la práctica del final sí lleva la cuenta de aciertos.</p></div>')
    out.append(iw('co-flujo', 'az', '1. El viaje del costo: MP → PP → PT → costo de ventas', 'Cambia los inventarios y los costos del periodo. En cada almacén: lo que había + lo que entró − lo que quedó = lo que pasa al siguiente.'))
    out.append(iw('co-cif', 've', '2. CIF aplicados contra CIF reales', 'Elige la tasa, las horas reales y los CIF reales. Mira si hay sub o sobreaplicación, el asiento de cierre y cómo cambia el costo de ventas.'))
    out.append(iw('co-quiz', None, '3. Práctica: estado de costo y clasificación', 'Cada vez salen datos nuevos: calcula una línea del estado de costo, el costo primo o de conversión, o clasifica un costo. Después de responder verás la cuenta.'))
    return '\n'.join(out)


def panels():
    return dict(teoria=teoria(), ejercicios=ejercicios(), ejemplos=ejemplos(), solucionarios=solucionarios(), interactivo=interactivo())
