"""Tema 2 de la Unidad 5: costo-volumen-utilidad (ids con la abreviatura «cvu»).

Todas las cifras se calculan aquí y se comprueban con assert; el HTML solo recibe cifras formateadas con f()/fx()/pct().
"""
import math as _m
from lib import *  # noqa: F401,F403

SUB = 'Margen de contribución, punto de equilibrio, utilidad meta, mezcla y margen de seguridad'

NOTE = ('En este tema: <b class="c-ing">verde</b> = precio y ventas (ingresos); <b class="c-gas">magenta</b> = costos variables y fijos; '
        '<b class="c-pn">morado</b> = utilidad; <b class="c-act">azul</b> = unidades; <b class="c-pas">naranja</b> = impuesto a la renta; '
        'resaltado amarillo = lo que se pide.')


def S(v, dec=None):
    return f(v, dec, sol=True)


def r2(v):
    return round(v + 1e-12, 2)


# ---------------------------------------------------------------- piezas propias del tema

def opciones_enun(ops):
    """ops: lista de textos de las alternativas → «a) …<br>b) …»."""
    return ''.join('<br><b>%s)</b> %s' % (chr(97 + i), t) for i, t in enumerate(ops))


def revisar(items):
    """items: [(letra_o_texto, correcta: bool, por_qué)] → lista con ✔/✘."""
    li = []
    for i, (t, ok, why) in enumerate(items):
        mark = '<b class="c-ing">✔ Correcta.</b>' if ok else '<b class="c-gas">✘ Incorrecta.</b>'
        li.append('<li><b>%s)</b> %s %s %s</li>' % (chr(97 + i), t, mark, why))
    return '      <ul>' + ''.join(li) + '</ul>'


def er_cvu(caption, small, P, CVu, CF, q, extra=None):
    """Estado de resultados por costeo variable para q unidades (comprueba MC − CF = UO)."""
    V, CV = P * q, CVu * q
    MC = V - CV
    UO = MC - CF
    rows = [('row', 'Ventas (%s × %s)' % (f(q), S(P)), V, 'c-ing'),
            ('row', '(−) Costos variables (%s × %s)' % (f(q), S(CVu)), -CV, 'c-gas'),
            ('sub', 'Margen de contribución', MC, None, 'mc'),
            ('row', '(−) Costos fijos', -CF, 'c-gas'),
            ('tot', 'Utilidad operativa', UO, 'c-pn', 'uo')]
    if extra:
        rows += extra
    return eeff(caption, small, rows), UO


def pe(CF, MCu):
    return CF / MCu


SL_TEO = 't-cvu-mc t-cvu-pe'


# ================================================================== TEORÍA

def teoria():
    out = [legend(NOTE)]
    out.append('  <div class="box"><p>El modelo costo-volumen-utilidad (CVU) responde una sola pregunta con varias caras: <b>¿cuánto hay que vender para cubrir los costos y ganar lo que se quiere?</b> '
               'Todo sale de separar los costos en <span class="c-gas">fijos</span> y <span class="c-gas">variables</span> y de una idea: cada unidad vendida deja un <b>margen de contribución</b> que primero paga los costos fijos y, después, es utilidad.</p></div>')
    # 1. comportamiento
    out.append(teo_box('t-cvu-comport', 'ma', '1. Costos fijos y variables: los supuestos del modelo',
        '    <p>Un <b>costo variable</b> cambia en total con el número de unidades (materia prima, comisión por unidad, empaque): <b>por unidad es constante</b>. '
        'Un <b>costo fijo</b> no cambia en total aunque cambien las unidades (alquiler de planta, sueldos fijos, depreciación lineal): <b>por unidad baja</b> cuando se producen más.</p>'
        '\n    <div class="math">\\[\\ma{CV_{\\text{total}}}=\\ma{CV_u}\\times\\az q\\qquad \\ma{CF}=\\text{constante}\\qquad \\text{Costo total}=\\ma{CF}+\\ma{CV_u}\\,\\az q\\]</div>'
        '\n    <p>Supuestos del modelo CVU (salen en preguntas de «marque la correcta»): todos los costos se dividen en fijos y variables (los <b>mixtos</b> se separan en su parte fija y su parte variable); '
        'el precio, el costo variable unitario y el costo fijo total no cambian dentro del <b>rango relevante</b>; lo que se produce se vende; y, si hay varios productos, la <b>mezcla de ventas se mantiene constante</b>.</p>',
        steps=['Para cada costo pregúntate: si vendo el doble, ¿el total se duplica (variable) o queda igual (fijo)?',
               'Si un costo tiene una parte fija y otra por unidad (mixto), sepáralo y lleva cada parte a su grupo.',
               'Con eso, el costo total es una recta: parte en \\(\\ma{CF}\\) y sube \\(\\ma{CV_u}\\) por cada unidad.'],
        plan=['En el rango relevante: el <b>costo fijo total</b> se mantiene y el <b>costo variable total</b> cambia (EF 2024-1, Preg. 13). No al revés.',
              '«El costo fijo total y el costo variable <b>unitario</b> tienen un comportamiento lineal (constante)» es la afirmación correcta que se repite en PC5 2024-2 y PC5 2026-0.',
              'Trampa: «los costos fijos varían según el nivel de producción» es falso. Lo que varía con la producción es el costo fijo <b>por unidad</b>, no el total.',
              'Que el precio de un insumo suba en el mercado no lo vuelve fijo ni variable: la clasificación depende de si el total cambia con las unidades.',
              'Supuesto de la mezcla: en CVU la mezcla de ventas se supone <b>constante</b>. «La mezcla varía porque el volumen varía» es falso (EF 2025-1, Preg. 3).'],
        goto='ex-t-cvu-comport'))
    # 2. margen de contribución
    out.append(teo_box('t-cvu-mc', 've', '2. Margen de contribución y su razón',
        '    <p>Cada unidad vendida trae su precio \\(\\ve P\\) y se lleva su costo variable \\(\\ma{CV_u}\\). Lo que queda es el <b>margen de contribución unitario</b>: lo que esa unidad aporta para pagar los costos fijos y, cuando ya están pagados, para la utilidad.</p>'
        '\n    <div class="math">\\[MC_u=\\ve P-\\ma{CV_u}\\qquad \\text{Razón de MC}=\\frac{MC_u}{\\ve P}=\\frac{MC_{\\text{total}}}{\\ve{\\text{Ventas}}}\\]</div>'
        '\n    <p>El estado de resultados <b>por costeo variable</b> ordena las cifras así: ventas − costos variables = margen de contribución; margen de contribución − costos fijos = utilidad operativa.</p>'
        '\n    <div class="math">\\[\\mo{UO}=MC_u\\,\\az q-\\ma{CF}\\]</div>',
        steps=['Resta al precio el costo variable unitario: \\(MC_u=\\ve P-\\ma{CV_u}\\).',
               'Divide entre el precio para la razón: \\(MC_u/\\ve P\\) (en porcentaje).',
               'Interpreta como en el solucionario: «Por cada unidad, la empresa cuenta con S/ \\(MC_u\\) para cubrir costos fijos y generar utilidad operativa»; «el X % de cada sol vendido queda para cubrir costos fijos y generar utilidad».'],
        plan=['Se pide <b>interpretar</b> casi siempre (0.25 a 1 punto por inciso en PC4 2023-2, PC5 2024-1 y PC5 2025-1). Una cifra sin interpretación pierde puntos.',
              'Si solo te dan un estado de resultados por costeo variable, la razón sale de los totales: \\(MC_{\\text{total}}/\\text{Ventas}\\). No hace falta el precio.',
              'Trampa: «la razón del MC es el excedente de las ventas sobre los costos variables» describe el <b>margen de contribución</b> (en soles), no la razón (que es un cociente).',
              'Trampa: «el MCu se calcula dividiendo CF entre el PE en unidades» da el número correcto solo después de tener el PE, que a su vez necesita el MCu: el MCu se <b>calcula</b> como \\(P-CV_u\\).',
              'Los costos variables incluyen los de producción y los de venta por unidad (comisiones). Los fijos incluyen los de producción y los de administración y ventas.'],
        goto='ex-t-cvu-mc'))
    # 3. punto de equilibrio
    out.append(teo_box('t-cvu-pe', 'az', '3. Punto de equilibrio en unidades y en soles',
        '    <p>El <b>punto de equilibrio</b> (PE) es el nivel de ventas en el que la utilidad operativa es cero: el margen de contribución alcanza justo para pagar los costos fijos. Ni se gana ni se pierde.</p>'
        '\n    <div class="math">\\[\\az{PE_u}=\\frac{\\ma{CF}}{MC_u}\\qquad \\ve{PE_{S/}}=\\frac{\\ma{CF}}{\\text{Razón de MC}}=\\az{PE_u}\\times\\ve P\\]</div>',
        steps=['Calcula \\(MC_u\\) (y la razón si piden soles).',
               'Divide los costos fijos entre \\(MC_u\\): unidades. Divide los costos fijos entre la razón: soles.',
               'Redondea como diga el examen (abajo) y comprueba con un estado de resultados: en el PE la utilidad operativa debe dar 0.',
               'Interpreta: «La empresa debe vender como mínimo N unidades (S/ X) para no incurrir en pérdidas».'],
        plan=['Redondeo: las unidades no se venden en fracciones. Si el examen no dice nada, se redondea <b>hacia arriba</b> (PC4 2023-2: 7 391.30 → 7 392; EF 2023-2: 153 846.15 → 153 847). Si dice «redondee a la unidad más cercana» (finales 2026), se redondea al entero más próximo.',
              'Para el PE en soles usa la razón <b>sin redondear</b> o \\(PE_u\\times P\\): si redondeas la razón a 0.56 antes de dividir, la respuesta cambia (errata de PC4 2024-0, Preg. 4).',
              'Al MC de las unidades de equilibrio siempre le corresponde exactamente el costo fijo (PC5 2025-1, inciso e).',
              'Trampa: dividir el costo fijo entre el <b>precio</b> (y no entre el MCu) da un número mucho menor y es un error típico.',
              'Solo entran los costos fijos que la empresa paga en el periodo: si te dan alquiler de oficina, sueldos fijos y alquiler de planta, se suman todos (EF 2025-0, Preg. 10).'],
        goto='ex-t-cvu-pe'))
    # 4. utilidad meta
    out.append(teo_box('t-cvu-meta', 'mo', '4. Ventas para una utilidad meta (antes y después de impuestos)',
        '    <p>Si además de cubrir los costos fijos se quiere ganar una utilidad operativa (antes de impuestos) \\(\\mo{UAI}\\), el margen de contribución tiene que pagar las dos cosas:</p>'
        '\n    <div class="math">\\[\\az q=\\frac{\\ma{CF}+\\mo{UAI}}{MC_u}\\qquad \\ve{\\text{Ventas}}=\\frac{\\ma{CF}+\\mo{UAI}}{\\text{Razón de MC}}\\]</div>'
        '\n    <p>Si la meta es una <b>utilidad neta</b> (después del impuesto a la renta con tasa \\(\\na t\\)), primero se pasa a utilidad antes de impuestos:</p>'
        '\n    <div class="math">\\[\\mo{UAI}=\\frac{\\mo{UN}}{1-\\na t}\\]</div>',
        steps=['Identifica si la utilidad meta es <b>antes</b> de impuestos (utilidad operativa) o <b>después</b> (utilidad neta).',
               'Si es neta, divídela entre \\(1-t\\) para obtener la UAI.',
               'Suma CF + UAI y divide entre \\(MC_u\\) (unidades) o entre la razón (soles).',
               'Comprueba con el estado de resultados: MC − CF = UAI; UAI − impuesto = UN.'],
        plan=['Trampa más frecuente: si la meta ya está «antes de impuestos», <b>no</b> se divide entre \\(1-t\\) (PC5 2026-1, Preg. 3.1). El dato de la tasa está para distraer.',
              'Otra trampa: sumar al CF la utilidad neta sin convertirla a UAI (da menos unidades de las necesarias). Con IR de 30 %, S/ 21 000 netos son S/ 30 000 antes de impuestos.',
              'No sumes la UN y la UAI a la vez: la UAI ya incluye la UN más el impuesto.',
              '«Utilidad adicional a la cobertura de costos fijos» significa UAI: el «nuevo punto de equilibrio en soles» de PC5 2025-1 es \\((CF+UAI)/\\text{razón}\\).',
              'La tasa del IR es la del enunciado (29.5 % o 30 %).'],
        goto='ex-t-cvu-meta'))
    # 5. cambios
    out.append(teo_box('t-cvu-cambios', 'na', '5. Qué pasa si cambian el precio, el costo variable o el costo fijo',
        '    <p>Como \\(PE_u=CF/MC_u\\), basta mirar qué le pasa al numerador y al denominador:</p>'
        '\n' + tabla(['Cambio (lo demás igual)', 'MCu', 'Punto de equilibrio'],
                     [['Sube el precio', 'sube', 'baja'], ['Baja el precio', 'baja', 'sube'],
                      ['Sube el costo variable unitario', 'baja', 'sube'], ['Baja el costo variable unitario', 'sube', 'baja'],
                      ['Sube el costo fijo', 'no cambia', 'sube en la misma proporción'], ['Baja el costo fijo', 'no cambia', 'baja en la misma proporción'],
                      ['Precio y CVu suben el mismo %', 'sube ese %', 'baja (se divide entre 1 + %)']]),
        steps=['Escribe el PE de antes: \\(CF/MC_u\\).',
               'Recalcula el dato que cambia (precio nuevo, CVu nuevo o CF nuevo) y el nuevo \\(MC_u\\).',
               'Calcula el PE nuevo y compáralo: ¿sube o baja?, ¿en qué porcentaje?'],
        plan=['El PE es <b>proporcional al costo fijo</b>: si el CF sube 10 %, el PE sube 10 % (PC5 2026-1, Preg. 3.2).',
              'El PE <b>no</b> es proporcional al precio: si el precio baja 10 %, el MCu baja más de 10 % (porque el CVu no baja) y el PE sube más de 10 % (PC5 2026-0, Preg. 6: de 10 000 a 12 000 pares, +20 %).',
              'Si precio y CVu suben el mismo porcentaje, el MCu sube ese porcentaje y el PE baja: \\(PE_{\\text{nuevo}}=PE/(1+\\%)\\). Baja, pero no un 10 % exacto: un 9.09 % (PC5 2026-0, Preg. 4).',
              'Reducir el CVu hace dos cosas a la vez: sube el MCu y baja el PE. Si las alternativas las separan, la correcta es «más de una es correcta» (PC5 2024-2, Preg. 9).'],
        goto='ex-t-cvu-cambios'))
    # 6. mezcla
    out.append(teo_box('t-cvu-mezcla', 've', '6. Varios productos: la mezcla de ventas',
        '    <p>Con dos o más productos, se arma un «producto promedio» con la <b>mezcla de ventas</b> (el porcentaje de unidades de cada uno). Su margen es el <b>MC unitario ponderado</b>:</p>'
        '\n    <div class="math">\\[\\overline{MC}=w_A\\,MC_A+w_B\\,MC_B\\qquad \\az{q_{\\text{total}}}=\\frac{\\ma{CF}+\\mo{UAI}}{\\overline{MC}}\\qquad \\az{q_A}=w_A\\,\\az{q_{\\text{total}}}\\]</div>',
        steps=['Calcula el \\(MC_u\\) de cada producto.',
               'Pondera con la mezcla en unidades: \\(\\overline{MC}=\\sum w_i\\,MC_i\\).',
               'Unidades totales: \\((CF+UAI)/\\overline{MC}\\) (sin UAI si es el PE).',
               'Reparte con la mezcla: \\(q_i=w_i\\,q_{\\text{total}}\\). Comprueba que el MC total menos el CF dé la utilidad pedida.'],
        plan=['No se calcula un PE por producto con todo el costo fijo: el CF es uno solo y lo pagan todos los productos juntos.',
              'Trampa de EF 2026-1, Preg. 1: preguntan por un solo producto. Primero las unidades totales y después la parte de ese producto; dividir el CF + utilidad entre el MC de un solo producto es un error.',
              'Si la mezcla está en porcentaje de <b>ventas en soles</b> (no de unidades), se pondera la razón de MC de cada producto y se trabaja en soles.',
              'Si cambia la mezcla hacia el producto con mayor MCu, el PE total baja.'],
        goto='ex-t-cvu-mezcla'))
    # 7. margen de seguridad
    out.append(teo_box('t-cvu-ms', 'mo', '7. Margen de seguridad',
        '    <p>El <b>margen de seguridad</b> mide cuánto pueden caer las ventas esperadas antes de llegar al punto de equilibrio (y empezar a perder).</p>'
        '\n    <div class="math">\\[MS=\\ve{\\text{Ventas esperadas}}-\\ve{PE}\\qquad MS\\%=\\frac{MS}{\\ve{\\text{Ventas esperadas}}}\\]</div>',
        steps=['Calcula el PE (en unidades o en soles).',
               'Réstalo de las ventas esperadas (en la misma medida).',
               'Divide entre las ventas esperadas para el porcentaje e interpreta: «las ventas pueden caer hasta X % sin generar pérdidas».'],
        plan=['Se puede calcular en unidades o en soles; el porcentaje sale igual.',
              'Si el margen de seguridad es negativo, las ventas esperadas están por debajo del PE: la empresa espera pérdidas.',
              'Utilidad operativa = MS en unidades × MCu. Es una forma rápida de comprobar.'],
        goto='ex-t-cvu-ms'))
    return '\n\n'.join(out)


# ================================================================== EJERCICIOS (para practicar)

def ej_basico(id, num, title, empresa, prod, P, CVu, CF, enun_txt, kind, src=None, goto=None, goto_label=None, chip=None, teo=SL_TEO,
              lect_txt=None, extra_note=None):
    """MCu, razón y PE en unidades y soles con estado de comprobación."""
    MCu = P - CVu
    raz = MCu / P
    peu = CF / MCu
    peu_up = _m.ceil(peu - 1e-9)
    pes = CF / raz
    assert abs(pes - peu * P) < 1e-6
    sol = []
    if lect_txt:
        sol += [paso(1, 'Leer el enunciado'), lect(lect_txt)]
    n = 2 if lect_txt else 1
    sol += [paso(n, 'Margen de contribución unitario'),
            math('MC_u=\\ve P-\\ma{CV_u}=%s-%s=\\am{%s}' % (fx(P), fx(CVu), fx(MCu))),
            p('Interpretación: por cada %s vendido, la empresa cuenta con %s para cubrir sus costos fijos y generar utilidad operativa.' % (prod, S(MCu))),
            paso(n + 1, 'Razón del margen de contribución'),
            math('\\text{Razón}=\\frac{MC_u}{\\ve P}=\\frac{%s}{%s}=\\am{%s\\,\\%%}' % (fx(MCu), fx(P), fx(raz * 100, 2))),
            p('Interpretación: el %s de cada sol vendido queda para cubrir los costos fijos y generar utilidad.' % pct(raz)),
            paso(n + 2, 'Punto de equilibrio'),
            math('\\az{PE_u}=\\frac{\\ma{CF}}{MC_u}=\\frac{%s}{%s}=%s' % (fx(CF), fx(MCu), fx(peu, 2 if abs(peu - round(peu)) > 1e-9 else 0)))]
    if abs(peu - round(peu)) > 1e-9:
        sol.append(p('No se venden fracciones: hacen falta <b>%s</b> unidades para no perder (se redondea hacia arriba).' % f(peu_up)))
    sol.append(math('\\ve{PE_{S/}}=\\frac{\\ma{CF}}{\\text{Razón}}=\\frac{%s}{%s}=%s' % (fx(CF), fx(r2(raz)) if abs(raz - r2(raz)) < 1e-12 else '%s/%s' % (fx(MCu), fx(P)), fx(pes, 2 if abs(pes - round(pes)) > 1e-9 else 0))))
    tb, uo = er_cvu(empresa, 'Comprobación: estado de resultados en el punto de equilibrio · en soles', P, CVu, CF, peu)
    sol += [paso(n + 3, 'Comprobar'), tb, p('En el punto de equilibrio la utilidad operativa es cero: el margen de contribución alcanza justo para los costos fijos.')]
    assert abs(uo) < 1e-6
    if extra_note:
        sol.append(p(extra_note))
    resp = ('MCu = %s; razón de MC = %s; PE = %s unidades%s y %s en ventas. Hay que vender como mínimo esa cantidad para no incurrir en pérdidas.'
            % (S(MCu), pct(raz), f(peu, 2) if abs(peu - round(peu)) > 1e-9 else f(peu), (' (%s, redondeando hacia arriba)' % f(peu_up)) if abs(peu - round(peu)) > 1e-9 else '', S(pes, 2 if abs(pes - round(pes)) > 1e-9 else 0)))
    return article(kind, id, num, title, 1, enun_txt, '\n'.join(sol), resp, chip=chip, src=src, teo=teo, goto=goto, goto_label=goto_label)


def ejercicios():
    out = [legend(NOTE), DIF_LEG,
           '  <div class="box"><p>Los ejercicios de CVU del material «para practicar» (Ejercicio Costos 3, semana 13, adicional de la PD8). Vienen sin solucionario: la solución es propia y se comprobó con un estado de resultados en el punto de equilibrio. '
           'En los problemas de texto, el primer paso es leer el enunciado marcando cada dato con un color.</p></div>',
           errtable([], 'Errores encontrados'),
           jump([('cvu1', '1', 'warnc'), ('cvu2', '2', 'warnc')])]
    # 1 Esteyco
    P, CVu, CF = 150, 70, 500000
    out.append(ej_basico('cvu1', '1', 'Esteyco Textiles: camisas Robustess', 'Esteyco Textiles S.A.C.', 'camisa', P, CVu, CF,
        'ESTEYCO TEXTILES S.A.C. fabrica camisas de algodón; el modelo Robustess es el más solicitado. El gerente general solicita un análisis costo-volumen-utilidad. '
        'El precio de venta unitario de Robustess es de S/ %s (no incluye IGV). El costo variable por unidad es de S/ %s (no incluye IGV). Los costos fijos ascienden a S/ %s (no incluye IGV). '
        'Se requiere calcular: <b>a)</b> el margen de contribución unitario; <b>b)</b> la razón del margen de contribución; <b>c)</b> el punto de equilibrio (en unidades y en soles).' % (f(P), f(CVu), f(CF)),
        '', src=None, goto='ex-cvu1-1', chip='warnc',
        lect_txt='El ' + u('ve', 'precio de venta unitario') + ' de Robustess es de <span class="n u-ve">S/ %s</span>. El ' % f(P) + u('ma', 'costo variable por unidad') +
                 ' es de <span class="n u-ma">S/ %s</span>. Los ' % f(CVu) + u('ma', 'costos fijos') + ' ascienden a <span class="n u-ma">S/ %s</span>. Se requiere: ' % f(CF) +
                 '<b>margen de contribución unitario, razón del margen y punto de equilibrio</b>.'
                 + '<br>«No incluye IGV»: el IGV no es ingreso ni costo de la empresa, así que las cifras se usan tal cual.',
        extra_note='Con %s camisas el MC total es %s × %s = %s, igual al costo fijo.' % (f(CF / (P - CVu)), f(CF / (P - CVu)), S(P - CVu), S(CF))))
    # 2 Pizzas
    P, CVu, CF = 35, 5, 15000
    out.append(ej_basico('cvu2', '2', 'Pizzas Listas', 'Pizzas Listas S.A.C.', 'pizza', P, CVu, CF,
        'Pizzas Listas S.A.C. vende pizzas listas para comer. El gerente general le solicita un análisis C.V.U. El precio de venta de cada pizza es de S/ %s, el costo variable de cada pizza es de S/ %s y los costos fijos ascienden a S/ %s. '
        'Se requiere calcular: <b>a)</b> el margen de contribución unitario; <b>b)</b> la razón del margen de contribución; <b>c)</b> el punto de equilibrio (en unidades y en soles).' % (f(P), f(CVu), f(CF)),
        '', goto='ex-cvu2-1', chip='warnc',
        lect_txt='El ' + u('ve', 'precio de venta de cada pizza') + ' es de <span class="n u-ve">S/ %s</span>, el ' % f(P) + u('ma', 'costo variable de cada pizza') +
                 ' es de <span class="n u-ma">S/ %s</span> y los ' % f(CVu) + u('ma', 'costos fijos') + ' ascienden a <span class="n u-ma">S/ %s</span>.' % f(CF),
        extra_note='La razón es alta (85.71 %%): casi todo el precio queda como margen. Por eso el PE en soles (%s) es apenas un poco mayor que el costo fijo.' % S(CF / ((P - CVu) / P))))
    return '\n\n'.join(out)


# ================================================================== EJEMPLOS

def ejemplos():
    out = [legend(NOTE), DIF_LEG,
           '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría, uno por cada parte. Después hay dos ejemplos por cada ejercicio (por ejemplo, 1.1 y 1.2 se parecen al ejercicio 1), con cifras nuevas que cuadran.</p></div>',
           jump([('grp-cvu-teo', 'Teoría', 'jump-g'), ('ex-cvu1-1', '1', ''), ('ex-cvu2-1', '2', '')], 'Ir a los ejemplos del ejercicio'),
           '  <h2 class="ex-group" id="grp-cvu-teo">Ejemplos de la teoría</h2>']
    # T1 comportamiento
    CF, CVu = 12000, 8
    rows = []
    for q in (1000, 2000, 4000):
        rows.append([f(q), S(CVu * q), S(CF), S(CF + CVu * q), S(CF / q, 2), S((CF + CVu * q) / q, 2)])
    assert abs(CF / 4000 - 3) < 1e-9
    sol = '\n'.join([paso(1, 'Clasificar'),
        p('La tela y los botones (S/ %s por polo) cambian en total con las unidades: costo <b>variable</b>. El alquiler del taller (S/ %s al mes) se paga igual con 1 000 o con 4 000 polos: costo <b>fijo</b>.' % (f(CVu), f(CF))),
        paso(2, 'Tabla para tres niveles de producción'),
        tabla(['Polos', 'CV total', 'CF total', 'Costo total', 'CF por polo', 'Costo por polo'], rows, num_cols=(0, 1, 2, 3, 4, 5)),
        p('El CV total crece con las unidades y el CF total no se mueve. Por polo pasa lo contrario: el CV por polo es siempre S/ %s y el CF por polo baja de %s a %s.' % (f(CVu), S(CF / 1000), S(CF / 4000)))])
    out.append(article('ex ex-teo', 'ex-t-cvu-comport', 'T1', 'Fijo o variable, en total y por unidad', 1,
        'Un taller de polos paga S/ %s mensuales de alquiler y gasta S/ %s de tela y botones por polo. Clasifique los costos y muestre qué pasa con el costo total y el costo por polo al producir 1 000, 2 000 y 4 000 polos.' % (f(CF), f(CVu)),
        sol, 'Tela y botones: variable (S/ %s por polo). Alquiler: fijo (S/ %s). El costo fijo por polo baja al producir más; el costo variable por polo no cambia.' % (f(CVu), f(CF)),
        teo='t-cvu-comport', goto='t-cvu-comport', goto_label='Ver la teoría ↑'))
    # T2 MC
    P, CVu = 60, 36
    MCu = P - CVu; raz = MCu / P
    assert MCu == 24 and abs(raz - 0.4) < 1e-12
    sol = '\n'.join([paso(1, 'Margen unitario'), math('MC_u=\\ve{%s}-\\ma{%s}=%s' % (fx(P), fx(CVu), fx(MCu))),
        paso(2, 'Razón'), math('\\frac{%s}{%s}=%s\\,\\%%' % (fx(MCu), fx(P), fx(raz * 100))),
        p('Por cada mochila quedan %s para los costos fijos y la utilidad; el %s de cada sol vendido es margen de contribución.' % (S(MCu), pct(raz, 0)))])
    out.append(article('ex ex-teo', 'ex-t-cvu-mc', 'T2', 'Margen de una mochila', 1,
        'Una mochila se vende a S/ %s y su costo variable es S/ %s. Halle el margen de contribución unitario y la razón del margen, e interprételos.' % (f(P), f(CVu)),
        sol, 'MCu = %s; razón = %s.' % (S(MCu), pct(raz, 0)), teo='t-cvu-mc', goto='t-cvu-mc', goto_label='Ver la teoría ↑'))
    # T3 PE
    P, CVu, CF = 60, 36, 48000
    MCu = P - CVu; peu = CF / MCu; pes = peu * P
    assert peu == 2000 and pes == 120000
    tb, uo = er_cvu('Mochilas Andinas', 'Comprobación en el punto de equilibrio · en soles', P, CVu, CF, peu)
    sol = '\n'.join([paso(1, 'Unidades'), math('PE_u=\\frac{%s}{%s}=%s' % (fx(CF), fx(MCu), fx(peu))),
        paso(2, 'Soles'), math('PE_{S/}=\\frac{%s}{0.40}=%s=%s\\times%s' % (fx(CF), fx(pes), fx(peu), fx(P))), paso(3, 'Comprobar'), tb])
    out.append(article('ex ex-teo', 'ex-t-cvu-pe', 'T3', 'Punto de equilibrio de las mochilas', 1,
        'Con los datos del ejemplo T2 (precio S/ %s, costo variable S/ %s) y costos fijos de S/ %s al mes, halle el punto de equilibrio en unidades y en soles.' % (f(P), f(CVu), f(CF)),
        sol, '%s mochilas, es decir, %s en ventas.' % (f(peu), S(pes)), teo='t-cvu-pe', goto='t-cvu-pe', goto_label='Ver la teoría ↑'))
    # T4 meta
    t = 0.295; UN = 28200
    UAI = UN / (1 - t)
    assert abs(UAI - 40000) < 1e-6
    q = (CF + UAI) / MCu
    assert abs(q - 3666.6667) < 1e-3
    qu = _m.ceil(q)
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect('Se quiere una ' + u('mo', 'utilidad neta de S/ %s' % f(UN)) + ' con un ' + u('na', 'impuesto a la renta de 29.5 %') + '.'),
        p('La meta es <b>después</b> de impuestos: hay que pasarla a utilidad antes de impuestos.'),
        paso(2, 'De utilidad neta a UAI'), math('\\mo{UAI}=\\frac{%s}{1-0.295}=\\frac{%s}{0.705}=%s' % (fx(UN), fx(UN), fx(UAI))),
        paso(3, 'Unidades'), math('\\az q=\\frac{%s+%s}{%s}=%s' % (fx(CF), fx(UAI), fx(MCu), fx(q, 2))),
        p('Se redondea hacia arriba: %s mochilas. Comprobación: %s × %s − %s = %s de UAI (un poco más que la meta, por el redondeo); menos 29.5 %% de IR = %s de utilidad neta.' %
          (f(qu), f(qu), S(MCu), S(CF), S(qu * MCu - CF), S((qu * MCu - CF) * (1 - t), 2)))])
    out.append(article('ex ex-teo', 'ex-t-cvu-meta', 'T4', 'Utilidad neta meta', 2,
        'Con los datos de las mochilas (MCu S/ %s, costos fijos S/ %s), ¿cuántas unidades hay que vender para una utilidad neta de S/ %s si la tasa del impuesto a la renta es 29.5 %%?' % (f(MCu), f(CF), f(UN)),
        sol, '%s mochilas (%s exactas).' % (f(qu), f(q, 2)), teo='t-cvu-meta', goto='t-cvu-meta', goto_label='Ver la teoría ↑'))
    # T5 cambios
    base = CF / MCu
    casos = [('Precio sube a S/ 66', CF / (66 - CVu)), ('CVu baja a S/ 32', CF / (P - 32)), ('Costo fijo sube a S/ 52 800', 52800 / MCu)]
    assert [round(x[1], 2) for x in casos] == [1600, 1714.29, 2200]
    rows = [[c, f(v, 2) if abs(v - round(v)) > 1e-9 else f(v), pct(v / base - 1)] for c, v in casos]
    sol = '\n'.join([paso(1, 'PE de partida'), math('PE_u=\\frac{48\\,000}{24}=2\\,000'),
        paso(2, 'Cada cambio por separado'), tabla(['Cambio', 'PE nuevo (u)', 'Variación'], rows, num_cols=(1, 2)),
        p('El costo fijo sube 10 % y el PE sube 10 %. El precio sube 10 % pero el MCu sube de 24 a 30 (25 %): el PE baja 20 %.')])
    out.append(article('ex ex-teo', 'ex-t-cvu-cambios', 'T5', 'Tres cambios, tres puntos de equilibrio', 2,
        'Para las mochilas (precio S/ 60, CVu S/ 36, CF S/ 48 000), calcule el nuevo PE en unidades si, por separado: el precio sube a S/ 66; el CVu baja a S/ 32; el costo fijo sube a S/ 52 800.',
        sol, 'Precio S/ 66: 1 600; CVu S/ 32: 1 714.29 (1 715); CF S/ 52 800: 2 200.', teo='t-cvu-cambios', goto='t-cvu-cambios', goto_label='Ver la teoría ↑'))
    # T6 mezcla
    PA, CA, PB, CB, wA, wB, CFm = 80, 50, 120, 60, 0.75, 0.25, 90000
    MA, MB = PA - CA, PB - CB
    MCp = wA * MA + wB * MB
    qt = CFm / MCp
    assert MCp == 37.5 and qt == 2400
    qA, qB = wA * qt, wB * qt
    assert qA * MA + qB * MB - CFm == 0
    sol = '\n'.join([paso(1, 'MC de cada producto'), math('MC_A=%s-%s=%s\\qquad MC_B=%s-%s=%s' % (PA, CA, MA, PB, CB, MB)),
        paso(2, 'MC ponderado'), math('\\overline{MC}=0.75(%s)+0.25(%s)=%s' % (MA, MB, fx(MCp))),
        paso(3, 'Unidades totales y por producto'), math('q=\\frac{%s}{%s}=%s\\qquad q_A=0.75(%s)=%s\\qquad q_B=0.25(%s)=%s' % (fx(CFm), fx(MCp), fx(qt), fx(qt), fx(qA), fx(qt), fx(qB))),
        paso(4, 'Comprobar'), p('MC total = %s × %s + %s × %s = %s = costo fijo. Utilidad operativa: 0.' % (f(qA), f(MA), f(qB), f(MB), S(qA * MA + qB * MB)))])
    out.append(article('ex ex-teo', 'ex-t-cvu-mezcla', 'T6', 'Dos productos, un solo costo fijo', 2,
        'Una tienda vende lámparas A (precio S/ %s, CV S/ %s) y B (precio S/ %s, CV S/ %s) con una mezcla de 75 %% de A y 25 %% de B en unidades. Los costos fijos son S/ %s. Halle el punto de equilibrio de cada producto.' % (PA, CA, PB, CB, f(CFm)),
        sol, '%s lámparas en total: %s de A y %s de B.' % (f(qt), f(qA), f(qB)), teo='t-cvu-mezcla', goto='t-cvu-mezcla', goto_label='Ver la teoría ↑'))
    # T7 MS
    esp = 2600
    ms = esp - peu; msp = ms / esp
    sol = '\n'.join([paso(1, 'Punto de equilibrio'), p('Del ejemplo T3: 2 000 mochilas.'),
        paso(2, 'Margen de seguridad'), math('MS=%s-%s=%s\\text{ mochilas}\\qquad MS\\%%=\\frac{%s}{%s}=%s\\,\\%%' % (fx(esp), fx(peu), fx(ms), fx(ms), fx(esp), fx(msp * 100, 2))),
        p('En soles: %s − %s = %s. Utilidad esperada: %s × %s = %s.' % (S(esp * P), S(pes), S(ms * P), f(ms), S(MCu), S(ms * MCu)))])
    assert ms * MCu == esp * MCu - CF
    out.append(article('ex ex-teo', 'ex-t-cvu-ms', 'T7', 'Cuánto pueden caer las ventas', 1,
        'Se esperan vender 2 600 mochilas (PE: 2 000 mochilas, precio S/ 60, MCu S/ 24). Halle el margen de seguridad en unidades, en soles y en porcentaje.',
        sol, '%s mochilas (%s), es decir, %s de las ventas esperadas.' % (f(ms), S(ms * P), pct(msp)), teo='t-cvu-ms', goto='t-cvu-ms', goto_label='Ver la teoría ↑'))

    out.append('  <h2 class="ex-group" id="grp-cvu-unidad">Ejemplos parecidos a los ejercicios</h2>')
    # ejemplos de cvu1
    out.append(ej_basico('ex-cvu1-1', '1.1', 'Chompas de alpaca', 'Tejidos del Sur S.A.C.', 'chompa', 240, 140, 350000,
        'Tejidos del Sur S.A.C. vende chompas de alpaca a S/ 240 (sin IGV). El costo variable por chompa es S/ 140 y los costos fijos son S/ 350 000. Calcule el margen de contribución unitario, la razón del margen y el punto de equilibrio en unidades y en soles.',
        'ex', goto='cvu1', goto_label='Parecido al ejercicio 1 ↑'))
    out.append(ej_basico('ex-cvu1-2', '1.2', 'Zapatillas con decimales', 'Pasos Firmes S.A.C.', 'par', 180, 105, 420000,
        'Pasos Firmes S.A.C. vende zapatillas a S/ 180 el par; el costo variable es S/ 105 por par y los costos fijos, S/ 420 000. Calcule el margen de contribución unitario, la razón del margen y el punto de equilibrio en unidades y en soles.',
        'ex', goto='cvu1', goto_label='Parecido al ejercicio 1 ↑', extra_note='Aquí el PE no es entero: con 5 600 pares exactos la utilidad es cero; si el examen no dice otra cosa, se responde 5 600 (es entero). Compara con el ejemplo 2.2, donde sí hay que redondear.'))
    out.append(ej_basico('ex-cvu2-1', '2.1', 'Hamburguesas', 'Burger Lima S.A.C.', 'hamburguesa', 18, 6, 9000,
        'Burger Lima S.A.C. vende hamburguesas a S/ 18; cada una tiene un costo variable de S/ 6. Los costos fijos son S/ 9 000 al mes. Calcule el margen de contribución unitario, la razón del margen y el punto de equilibrio en unidades y en soles.',
        'ex', goto='cvu2', goto_label='Parecido al ejercicio 2 ↑'))
    out.append(ej_basico('ex-cvu2-2', '2.2', 'Cafés con redondeo', 'Café Miraflores S.A.C.', 'café', 12, 4.5, 10000,
        'Café Miraflores S.A.C. vende cafés a S/ 12; el costo variable es S/ 4.50 por café y los costos fijos, S/ 10 000 al mes. Calcule el margen de contribución unitario, la razón del margen y el punto de equilibrio en unidades y en soles.',
        'ex', goto='cvu2', goto_label='Parecido al ejercicio 2 ↑',
        extra_note='Con 1 333 cafés todavía se pierde un poco; con 1 334 ya no. Por eso, si no piden redondear «a la unidad más cercana», se responde 1 334.'))
    return '\n\n'.join(out)


# ================================================================== SOLUCIONARIOS

def opcion_utilidad(q, MCu, CF):
    return q * MCu - CF


def solucionarios():
    out = [legend(NOTE),
           '  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de CVU que salieron en prácticas calificadas (PC) y exámenes finales (EF), resueltas paso a paso. La etiqueta dice de qué evaluación y pregunta salió. '
           'En las de opción múltiple se explica por qué cada alternativa incorrecta no lo es. El final de 2026-1 no tiene solucionario oficial: su solución es propia.</p>' + DIF_LEG + '</div>']
    arts = []   # (grupo, html)
    G = {}

    def add(g, html):
        arts.append((g, html))

    # ---------- 2026-1
    # PC5 2026-1 Preg 3.1
    P, CVu, CF, est, t = 50, 30, 120000, 9000, 0.30
    MCu = P - CVu; UAI = 40000
    q = (CF + UAI) / MCu
    assert q == 8000
    ops = ['6,000 unidades', '7,000 unidades', '8,000 unidades', '8,500 unidades', '9,000 unidades']
    vals = [6000, 7000, 8000, 8500, 9000]
    uts = [opcion_utilidad(v, MCu, CF) for v in vals]
    assert uts == [0, 20000, 40000, 50000, 60000]
    trap = (CF + UAI / (1 - t)) / MCu
    enun = ('Textiles Rímac S.A.C. fabrica y comercializa un único modelo de camisa. Para el próximo periodo: valor de venta unitario S/ %s, costo variable unitario S/ %s, costos fijos totales mensuales S/ %s, ventas estimadas del mes %s unidades, tasa del impuesto a la renta 30 %%. '
            '<b>3.1</b> Si la empresa desea obtener una utilidad operativa (antes de impuestos) de S/ 40,000, ¿cuántas unidades debe vender? (2 puntos)' % (f(P), f(CVu), f(CF), f(est))) + opciones_enun(ops)
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Valor de venta unitario S/ %s' % f(P)) + ', ' + u('ma', 'costo variable unitario S/ %s' % f(CVu)) + ', ' + u('ma', 'costos fijos S/ %s' % f(CF)) + ', ' +
             u('na', 'impuesto a la renta 30 %') + '. Desea una ' + u('mo', 'utilidad operativa (antes de impuestos) de S/ 40,000') + '.'),
        p('La meta ya está <b>antes de impuestos</b>: la tasa de 30 % no se usa en esta pregunta.'),
        paso(2, 'Margen de contribución unitario'), math('MC_u=%s-%s=%s' % (P, CVu, MCu)),
        paso(3, 'Unidades para la utilidad meta'), math('\\az q=\\frac{\\ma{%s}+\\mo{%s}}{%s}=\\frac{%s}{%s}=\\am{%s}' % (fx(CF), fx(UAI), MCu, fx(CF + UAI), MCu, fx(q))),
        paso(4, 'Revisar cada alternativa (utilidad operativa que daría cada una: q × 20 − 120 000)'),
        revisar([(ops[0], False, 'Es el punto de equilibrio (%s ÷ 20): utilidad 0, no S/ 40 000.' % f(CF)),
                 (ops[1], False, 'Daría una utilidad operativa de %s.' % S(uts[1])),
                 (ops[2], True, 'MC total %s − CF %s = %s.' % (S(8000 * MCu), S(CF), S(uts[2]))),
                 (ops[3], False, 'Daría %s: sobra. Tampoco sale de tratar la meta como si fuera neta: (120 000 + 40 000 ÷ 0.7) ÷ 20 = %s.' % (S(uts[3]), f(trap, 2))),
                 (ops[4], False, 'Son las ventas estimadas del mes (utilidad %s), no las necesarias para la meta.' % S(uts[4]))])])
    add('g261', article('sl', 'sl-cvu-1', '1', 'Unidades para una utilidad antes de impuestos', 1, enun, sol, 'c) 8 000 unidades.', src='PC5 2026-1 · Preg. 3.1', teo='t-cvu-meta', chip='ok'))
    # 3.2
    CF2 = 132000
    pe1, pe2 = CF / MCu, CF2 / MCu
    assert pe1 == 6000 and pe2 == 6600
    ms1 = est - pe1
    ops = ['El punto de equilibrio disminuye a 5,400 unidades',
           'El punto de equilibrio aumenta a 6,600 unidades, es decir, se incrementa en la misma proporción (10%) que el aumento de los costos fijos',
           'El punto de equilibrio se mantiene en 6,000 unidades porque el margen de contribución no cambió',
           'El punto de equilibrio aumenta a 7,200 unidades, un incremento del 20%',
           'No es posible determinar el nuevo punto de equilibrio sin conocer el nuevo precio de venta']
    enun = ('Con los datos de Textiles Rímac S.A.C. (valor de venta S/ 50, costo variable unitario S/ 30, costos fijos S/ 120,000). <b>3.2</b> Si los costos fijos aumentan en 10% (de S/ 120,000 a S/ 132,000), manteniendo el precio de venta y el costo variable unitario sin cambios, ¿cuál es el efecto sobre el punto de equilibrio en unidades? (2 puntos)') + opciones_enun(ops)
    sol = '\n'.join([paso(1, 'PE antes y después'),
        math('PE_{\\text{antes}}=\\frac{120\\,000}{20}=%s\\qquad PE_{\\text{después}}=\\frac{132\\,000}{20}=\\am{%s}' % (fx(pe1), fx(pe2))),
        math('\\frac{%s}{%s}-1=%s\\,\\%%' % (fx(pe2), fx(pe1), fx((pe2 / pe1 - 1) * 100))),
        p('El MCu no cambió, así que el PE cambia en la misma proporción que el costo fijo.'),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', False, 'Más costo fijo no puede bajar el PE: 5 400 es 6 000 × 0.9 (el signo al revés).'),
                 ('', True, '6 600 = 6 000 × 1.10.'),
                 ('', False, 'Es cierto que el MCu no cambió, pero el costo fijo que hay que cubrir sí: el PE sube.'),
                 ('', False, '7 200 sería un aumento de 20 %; con MCu igual, el PE sube lo mismo que el CF (10 %).'),
                 ('', False, 'El enunciado dice que el precio se mantiene: hay todos los datos.')]),
        p('Dato extra (no se pide): con ventas estimadas de %s camisas, el margen de seguridad antes del cambio era %s unidades (%s) y después, %s (%s).' % (f(est), f(ms1), pct(ms1 / est), f(est - pe2), pct((est - pe2) / est)))])
    add('g261', article('sl', 'sl-cvu-2', '2', 'El costo fijo sube 10 %', 1, enun, sol, 'b) Aumenta a 6 600 unidades, en la misma proporción que el costo fijo.', src='PC5 2026-1 · Preg. 3.2', teo='t-cvu-cambios', chip='ok'))
    # EF 2026-1 Preg 1 mezcla
    CFm, UAIm, PA, CA, PB, CB, wA, wB = 200000, 100000, 2000, 800, 3500, 1500, 0.4, 0.6
    MA, MB = PA - CA, PB - CB
    MCp = wA * MA + wB * MB
    qt = (CFm + UAIm) / MCp
    qB, qA = wB * qt, wA * qt
    assert MCp == 1680 and round(qB, 2) == 107.14 and round(qA, 2) == 71.43
    ops = ['107 servicios', '150 servicios', '101 servicios', '71 servicios']
    enun = ('Una firma de consultoría tiene costos fijos de $200,000 anuales. Ofrece servicios de Auditoría (Precio: $2,000, Costo Variable: $800) y Asesoría Fiscal (Precio: $3,500, Costo Variable: $1,500). '
            'La gerencia quiere obtener una utilidad antes de impuestos de $100,000. Si la mezcla histórica de ventas es de 40% Auditoría y 60% Asesoría Fiscal, ¿cuántos servicios de Asesoría Fiscal debe vender para alcanzar la meta financiera planteada? (1.25 puntos; redondear a la unidad más cercana)') + opciones_enun(ops)
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ma', 'Costos fijos de $200,000') + '. Auditoría: ' + u('ve', 'precio $2,000') + ', ' + u('ma', 'costo variable $800') + '. Asesoría Fiscal: ' + u('ve', 'precio $3,500') + ', ' + u('ma', 'costo variable $1,500') +
             '. ' + u('mo', 'Utilidad antes de impuestos de $100,000') + '. ' + u('az', 'Mezcla 40 % y 60 %') + '. ¿Cuántos servicios de <span class="u u-am">Asesoría Fiscal</span>?'),
        paso(2, 'MC de cada servicio y MC ponderado'), math('MC_A=2\\,000-800=1\\,200\\qquad MC_F=3\\,500-1\\,500=2\\,000'),
        math('\\overline{MC}=0.40(1\\,200)+0.60(2\\,000)=%s' % fx(MCp)),
        paso(3, 'Servicios totales y de Asesoría Fiscal'),
        math('q=\\frac{200\\,000+100\\,000}{%s}=%s\\qquad q_F=0.60(%s)=\\am{%s}' % (fx(MCp), fx(qt, 2), fx(qt, 2), fx(qB, 2))),
        p('Redondeando a la unidad más cercana, como pide el examen: 107. (Auditoría: 0.40 × %s = %s ≈ 71.)' % (f(qt, 2), f(qA, 2))),
        paso(4, 'Revisar cada alternativa'),
        revisar([(ops[0], True, 'Es 60 %% de las %s unidades totales.' % f(qt, 2)),
                 (ops[1], False, '150 = 300 000 ÷ 2 000: usa solo el MC de Asesoría, como si no se vendiera Auditoría. Ignora la mezcla.'),
                 (ops[2], False, 'Con 101 de Asesoría, la mezcla exige %s servicios en total y el MC sería %s: la utilidad llega solo a %s.' % (f(101 / wB, 2), S(101 / wB * MCp, 2), S(101 / wB * MCp - CFm, 2))),
                 (ops[3], False, 'Son los servicios de <b>Auditoría</b> (40 %%), no los de Asesoría Fiscal. También coincide con la Asesoría en el punto de equilibrio sin utilidad: 0.6 × 200 000 ÷ 1 680 = %s.' % f(0.6 * CFm / MCp, 2))])])
    add('g261', article('sl', 'sl-cvu-3', '3', 'Mezcla de dos servicios con utilidad meta', 3, enun, sol, 'a) 107 servicios de Asesoría Fiscal.', src='EF 2026-1 · Preg. 1', teo='t-cvu-mezcla t-cvu-meta', chip='warnc'))
    # EF 2026-1 Preg 3
    P, CVu, CF, t, UN = 50, 20, 90000, 0.30, 21000
    UAI = UN / (1 - t); q = (CF + UAI) / (P - CVu)
    assert abs(UAI - 30000) < 1e-9 and abs(q - 4000) < 1e-9
    ops = ['4,700 unidades', '4,000 unidades', '3,700 unidades', '3,000 unidades']
    enun = ('Una fábrica produce un artículo industrial con un precio de S/ 50, costos variables de S/ 20 y costos fijos de S/ 90,000. Si el gobierno introduce un impuesto corporativo del 30% sobre las utilidades operativas y la empresa desea obtener una utilidad neta después de impuestos de S/ 21,000, ¿cuántas unidades debe comercializar? (1.25 puntos)') + opciones_enun(ops)
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Precio S/ 50') + ', ' + u('ma', 'costos variables de S/ 20') + ', ' + u('ma', 'costos fijos de S/ 90,000') + ', ' + u('na', 'impuesto del 30%') + '. Desea una ' + u('mo', 'utilidad neta después de impuestos de S/ 21,000') + '.'),
        paso(2, 'De utilidad neta a utilidad antes de impuestos'), math('\\mo{UAI}=\\frac{21\\,000}{1-0.30}=%s' % fx(UAI)),
        paso(3, 'Unidades'), math('\\az q=\\frac{90\\,000+30\\,000}{50-20}=\\frac{120\\,000}{30}=\\am{%s}' % fx(q)),
        p('Comprobación: 4 000 × 30 − 90 000 = 30 000 de UAI; 30 % de impuesto = 9 000; utilidad neta 21 000.'),
        paso(4, 'Revisar cada alternativa'),
        revisar([(ops[0], False, '4 700 = (90 000 + 30 000 + 21 000) ÷ 30: suma la UAI y además la UN, contando la utilidad dos veces.'),
                 (ops[1], True, 'Es (CF + UAI) ÷ MCu con la UAI que deja S/ 21 000 netos.'),
                 (ops[2], False, '3 700 = (90 000 + 21 000) ÷ 30: suma la utilidad neta sin convertirla a antes de impuestos. Con 3 700 la UN sería 14 700.'),
                 (ops[3], False, '3 000 es el punto de equilibrio (90 000 ÷ 30): utilidad cero.')])])
    add('g261', article('sl', 'sl-cvu-4', '4', 'Utilidad neta meta con impuesto de 30 %', 2, enun, sol, 'b) 4 000 unidades.', src='EF 2026-1 · Preg. 3', teo='t-cvu-meta', chip='warnc'))
    # EF 2026-1 Preg 6
    ops = ['Los $3 dólares de la funda son un Costo Fijo y los $10 dólares de la aplicación son un Costo Variable.',
           'Los $3 dólares de la funda son un Costo Variable (cambia según cuántas fundas hagas) y los $10 dólares de la aplicación son un Costo Fijo (pagas lo mismo hagas 0 o 100 fundas).',
           'Ambos son Costos Fijos porque la tecnología no cambia los costos.',
           'Ambos son Costos Variables porque los precios de los celulares siempre cambian.']
    enun = ('Imagina que decides emprender un negocio en casa: vas a fabricar y vender fundas personalizadas para teléfonos celulares. Para hacer una funda, necesitas comprar el plástico transparente y las calcomanías que le vas a pegar. '
            'Además, usas una aplicación en tu celular que te cobra una suscripción mensual fija de $10 dólares al mes para ayudarte a diseñar los dibujos. Si el plástico y las calcomanías de cada funda te cuestan $3 dólares en total, ¿cómo se clasifican estos costos en tu negocio? (1.25 puntos)') + opciones_enun(ops)
    sol = '\n'.join([paso(1, 'La pregunta clave'), p('Si hago el doble de fundas, ¿el total se duplica? El plástico y las calcomanías sí ($3 por funda: con 100 fundas, $300): <b>variable</b>. La suscripción no ($10 al mes con 0 o con 100 fundas): <b>fijo</b>.'),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', False, 'Está al revés.'), ('', True, 'Es la definición de cada uno.'),
                 ('', False, 'La tecnología no decide la clasificación; los $3 cambian en total con las fundas.'),
                 ('', False, 'El precio de los celulares no tiene que ver con los costos del negocio; la suscripción es la misma cada mes.')])])
    add('g261', article('sl', 'sl-cvu-5', '5', 'Fundas para celular: fijo o variable', 1, enun, sol, 'b) $3 por funda, variable; $10 de la aplicación, fijo.', src='EF 2026-1 · Preg. 6', teo='t-cvu-comport', chip='warnc'))

    # ---------- 2026-0
    P, CVu, CF, UAI = 5000, 3800, 1000000, 500000
    MCu = P - CVu; q = (CF + UAI) / MCu
    assert q == 1250
    ops_v = [2500, 750, 1250, 1000]
    ops = [f(x) for x in ops_v]
    enun = ('Si una empresa vende un único producto en S/ 5,000 y el costo de fabricación de dicho producto es de S/ 3.800, con costos fijos de S/ 1,000,000. ¿Cuál es su punto de equilibrio en unidades para obtener una utilidad de S/ 500,000? (1.25 puntos)') + opciones_enun(ops)
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'vende un único producto en S/ 5,000') + ', ' + u('ma', 'costo de fabricación S/ 3.800') + ' (variable, por unidad), ' + u('ma', 'costos fijos de S/ 1,000,000') + ', ' + u('mo', 'utilidad de S/ 500,000') + '.'),
        p('«S/ 3.800» es S/ 3 800 (el punto es separador de miles en el enunciado). La utilidad no dice «neta»: se toma como utilidad operativa.'),
        paso(2, 'Unidades'), math('MC_u=5\\,000-3\\,800=1\\,200\\qquad \\az q=\\frac{1\\,000\\,000+500\\,000}{1\\,200}=\\am{%s}' % fx(q)),
        paso(3, 'Revisar cada alternativa (utilidad = q × 1 200 − 1 000 000)'),
        revisar([(ops[0], False, 'Daría %s, el doble de la utilidad pedida.' % S(opcion_utilidad(2500, MCu, CF))),
                 (ops[1], False, 'Daría %s: ni siquiera cubre el costo fijo.' % S(opcion_utilidad(750, MCu, CF))),
                 (ops[2], True, '1 250 × 1 200 − 1 000 000 = 500 000.'),
                 (ops[3], False, 'Daría %s.' % S(opcion_utilidad(1000, MCu, CF)))])])
    add('g260', article('sl', 'sl-cvu-6', '6', 'Unidades para una utilidad de S/ 500 000', 1, enun, sol, 'c) 1 250 unidades.', src='PC5 2026-0 · Preg. 1', teo='t-cvu-meta', chip='ok'))
    ops = ['Si es CIF aplicado es mayor que el CIF real nos encontramos en un escenario de subaplicación.',
           'El modelo costo volumen utilidad tiene como uno de sus supuestos que la totalidad de costos se divide en fijos y variables.',
           'El periodo promedio de pagos está estrechamente relacionado a la política de cobranzas en una compañía.',
           'La tasa de aplicación CIF siempre se calcula distribuyendo el CIF predeterminado sobre el número de unidades producidas.']
    sol = '\n'.join([paso(1, 'Revisar cada alternativa'),
        revisar([('', False, 'Si el CIF aplicado es mayor que el real, se aplicó de más: es <b>sobre</b>aplicación.'),
                 ('', True, 'Es el primer supuesto del modelo CVU; los costos mixtos se separan en fijo y variable.'),
                 ('', False, 'El periodo de pagos depende de la política de <b>pagos</b> a proveedores; el de cobro, de la política de cobranzas.'),
                 ('', False, 'La base puede ser horas de MOD, horas máquina, costo de MOD, etc.; no «siempre» las unidades.')])])
    add('g260', article('sl', 'sl-cvu-7', '7', 'Supuesto del modelo CVU', 1, 'Marque la alternativa correcta. (1.25 puntos)' + opciones_enun(ops), sol, 'b) El modelo CVU supone que todos los costos se dividen en fijos y variables.', src='PC5 2026-0 · Preg. 2', teo='t-cvu-comport', chip='ok'))
    # Preg 4
    P, V, CF = 100, 60, 1000  # ilustración
    pe_a, pe_b = CF / (P - V), CF / (P * 1.1 - V * 1.1)
    assert abs(pe_b - pe_a / 1.1) < 1e-9
    ops = ['Se duplica.', 'Permanece igual.', 'Aumenta un 10%.', 'Disminuye.']
    sol = '\n'.join([paso(1, 'Qué pasa con el MCu'), math('MC_u^{\\text{nuevo}}=1.1P-1.1\\,CV_u=1.1\\,(P-CV_u)=1.1\\,MC_u'),
        p('El MCu sube 10 %. Con el mismo costo fijo, se necesitan menos unidades:'),
        math('PE^{\\text{nuevo}}=\\frac{CF}{1.1\\,MC_u}=\\frac{PE}{1.1}\\approx0.909\\,PE'),
        p('Con cifras (las del solucionario): P = 100, CVu = 60, MCu = 40 → 44. Con un CF de S/ 1 000, el PE pasa de %s a %s unidades.' % (f(pe_a), f(pe_b, 2))),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', False, 'Para duplicarse, el MCu tendría que caer a la mitad; aquí sube.'),
                 ('', False, 'Cambia, porque el MCu (en soles) cambia; lo que se mantiene es la <b>razón</b> del MC.'),
                 ('', False, 'Es al revés: el MCu sube 10 % y el PE baja (alrededor de 9.09 %).'),
                 ('', True, 'MCu mayor y mismo costo fijo: menos unidades.')])])
    add('g260', article('sl', 'sl-cvu-8', '8', 'Precio y costo variable suben 10 %', 2,
        'Marque la alternativa correcta. Si el precio de venta unitario aumenta un 10% y el costo variable unitario también aumenta un 10%, ¿qué sucede con el punto de equilibrio en unidades (asumiendo costos fijos constantes)? (1.25 puntos)' + opciones_enun(ops),
        sol, 'd) Disminuye.', src='PC5 2026-0 · Preg. 4', teo='t-cvu-cambios', chip='ok'))
    # Preg 6
    P, CVu, CF = 10000, 4000, 60000000
    pe1 = CF / (P - CVu); pe2 = CF / (P * 0.9 - CVu)
    assert pe1 == 10000 and pe2 == 12000
    ops = ['Pasa de 10,000 pares a 12,000 pares', 'Pasa de 10,000 pares a 15,000 pares', 'Pasa de 8,000 pares a 9,000 pares', 'Pasa de 9,000 pares a10,500 pares']
    sol = '\n'.join([paso(1, 'PE antes'), math('PE=\\frac{60\\,000\\,000}{10\\,000-4\\,000}=%s' % fx(pe1)),
        paso(2, 'PE después de bajar el precio 10 %'), math('P^{\\text{nuevo}}=10\\,000(0.9)=9\\,000\\qquad MC_u=9\\,000-4\\,000=5\\,000\\qquad PE=\\frac{60\\,000\\,000}{5\\,000}=\\am{%s}' % fx(pe2)),
        p('El precio baja 10 %, pero el MCu baja de 6 000 a 5 000 (16.67 %) porque el costo variable no cambia: el PE sube 20 %.'),
        paso(3, 'Revisar cada alternativa'),
        revisar([('', True, 'De 10 000 a 12 000 pares.'),
                 ('', False, '15 000 sería con un MCu de 4 000 (precio de 8 000, una caída de 20 %).'),
                 ('', False, 'El PE inicial no es 8 000: es 10 000.'),
                 ('', False, 'El PE inicial no es 9 000; 9 000 es el precio nuevo, no un número de pares.')])])
    add('g260', article('sl', 'sl-cvu-9', '9', 'Zapatos: el precio cae 10 %', 2,
        'Una fábrica de zapatos tiene los siguientes antecedentes: precio de venta por par S/ 10,000; costo variable de producción por par S/ 4,000; costo fijo de producción S/ 60,000,000. ¿Qué pasa con el punto de equilibrio en unidades si el precio cae un 10%? (1.25 puntos)' + opciones_enun(ops),
        sol, 'a) Pasa de 10 000 pares a 12 000 pares.', src='PC5 2026-0 · Preg. 6', teo='t-cvu-cambios', chip='ok'))
    # Preg 14 (= PC5 2024-2 Preg 1)
    ops = ['El margen de contribución unitario se calcula dividiendo los costos fijos totales sobre el punto de equilibrio en unidades.',
           'La razón del margen de contribución es el excedente de ingresos por ventas sobre los costos variables, que sirve para generar utilidad operativa luego de haber cubierto costos fijos.',
           'Los costos primos están constituidos por la materia prima directa y los costos de conversión.',
           'En el modelo CVU, el costo fijo total y el costo variable unitario presentan un comportamiento lineal.']
    sol = '\n'.join([paso(1, 'Revisar cada alternativa'),
        revisar([('', False, 'El MCu se <b>calcula</b> como precio − CVu. CF ÷ PE da el mismo número, pero solo porque el PE se halló antes con el MCu: no es la forma de calcularlo.'),
                 ('', False, 'Eso describe el <b>margen de contribución</b> (en soles). La razón es ese margen dividido entre las ventas.'),
                 ('', False, 'Costo primo = materia prima directa + mano de obra directa. Los costos de conversión son MOD + CIF.'),
                 ('', True, 'Dentro del rango relevante, el CF total y el CVu se mantienen constantes, y por eso el costo total es una recta.')]),
        p('La misma pregunta salió en la PC5 2024-2 (Preg. 1), con la misma respuesta.')])
    add('g260', article('sl', 'sl-cvu-10', '10', 'Afirmaciones sobre el margen de contribución', 1, 'Marque la afirmación correcta según corresponda. (1.25 puntos)' + opciones_enun(ops),
        sol, 'd) El CF total y el CVu tienen un comportamiento lineal.', src='PC5 2026-0 · Preg. 14', teo='t-cvu-mc t-cvu-comport', chip='ok'))
    # EF 2026-0 Preg 1
    P, CVu, CF = 180, 70, 330000
    pe1 = CF / (P - CVu)
    assert pe1 == 3000
    ops_v = [3000, 2100, 3500, 4000]
    ops = [f(x) + ' blusas.' for x in ops_v] + ['Ninguna de las anteriores.']
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'precio de venta de cada blusa es de S/ 180.00') + '. El ' + u('ma', 'costo variable de cada blusa es S/ 70') + '. Los ' + u('ma', 'costos fijos de producción ascienden a S/ 330,000') + '.'),
        paso(2, 'Punto de equilibrio'), math('MC_u=180-70=110\\qquad PE_u=\\frac{330\\,000}{110}=\\am{%s}' % fx(pe1)),
        paso(3, 'Revisar cada alternativa (utilidad = q × 110 − 330 000)'),
        revisar([(ops[0], True, 'Utilidad 0.'),
                 (ops[1], False, 'Daría %s (pérdida).' % S(opcion_utilidad(2100, 110, CF))),
                 (ops[2], False, 'Daría %s: ya hay ganancia, no es el equilibrio.' % S(opcion_utilidad(3500, 110, CF))),
                 (ops[3], False, 'Daría %s.' % S(opcion_utilidad(4000, 110, CF))),
                 (ops[4], False, 'La a) es correcta.')])])
    add('g260', article('sl', 'sl-cvu-11', '11', 'Blusas: punto de equilibrio', 1,
        'Rommel Confecciones S.A.C. confecciona y comercializa blusas de vestir para damas. El precio de venta de cada blusa es de S/ 180.00. El costo variable de cada blusa es S/ 70. Los costos fijos de producción ascienden a S/ 330,000. El punto de equilibrio en unidades es el siguiente: (1.25 puntos)' + opciones_enun(ops),
        sol, 'a) 3 000 blusas.', src='EF 2026-0 · Preg. 1', teo='t-cvu-pe', chip='ok'))

    # ---------- 2025-1
    P, CVu, CF, UAI = 50, 18, 400000, 100000
    MCu = P - CVu; raz = MCu / P; peu = CF / MCu; pes = CF / raz; pe_meta = (CF + UAI) / raz
    assert MCu == 32 and raz == 0.64 and peu == 12500 and pes == 625000 and pe_meta == 781250
    tb, uo = er_cvu('Andina S.A.C.', 'Comprobación con la utilidad meta · en soles', P, CVu, CF, pe_meta / P)
    assert abs(uo - UAI) < 1e-6
    enun = ('Andina S.A.C. se dedica a la fabricación y comercialización de bolsas de cemento de 50 kg. El precio de venta unitario asciende S/ 50 y el costo variable unitario asciende a S/ 18. Los costos fijos de producción ascienden a S/ 400,000. Se le solicita: '
            '<b>a)</b> Calcular el margen de contribución unitario. Interpretar. (1 punto) <b>b)</b> Calcular la razón del margen de contribución. Interpretar. (1 punto) <b>c)</b> Calcular el punto de equilibrio en unidades. Interpretar. (1 punto) '
            '<b>d)</b> Calcular el punto de equilibrio en soles. Interpretar. (1 punto) <b>e)</b> ¿Cuál será el margen de contribución de las unidades en equilibrio (PE en unidades)? (1 punto) '
            '<b>f)</b> Si se desea alcanzar un nivel de utilidad operativa de S/100,000 adicionales a la cobertura de costos fijos, ¿cuál debería ser el nuevo punto de equilibrio en soles? (1.5 puntos)')
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'precio de venta unitario asciende S/ 50') + ', ' + u('ma', 'costo variable unitario S/ 18') + ', ' + u('ma', 'costos fijos de producción S/ 400,000') + '; ' + u('mo', 'utilidad operativa de S/100,000 adicionales') + '.'),
        paso(2, 'a) Margen de contribución unitario'), math('MC_u=50-18=\\am{32}'),
        p('Por cada bolsa de cemento, la empresa cuenta con S/ 32 para cubrir costos fijos y generar utilidad operativa.'),
        paso(3, 'b) Razón del margen'), math('\\frac{32}{50}=\\am{64\\,\\%}'),
        p('El 64 % de cada sol vendido queda para cubrir costos fijos y generar utilidad operativa.'),
        paso(4, 'c) y d) Punto de equilibrio'), math('PE_u=\\frac{400\\,000}{32}=\\am{12\\,500}\\qquad PE_{S/}=\\frac{400\\,000}{0.64}=\\am{625\\,000}'),
        p('La empresa debe vender como mínimo 12 500 bolsas (S/ 625 000) para no incurrir en pérdidas.'),
        paso(5, 'e) MC de las unidades en equilibrio'), math('12\\,500\\times32=\\am{400\\,000}'),
        p('Es igual al costo fijo: en el equilibrio, todo el margen se va en cubrir los costos fijos.'),
        paso(6, 'f) Ventas para S/ 100 000 de utilidad operativa'), math('\\frac{400\\,000+100\\,000}{0.64}=\\am{781\\,250}'),
        p('Son %s bolsas. Comprobación:' % f(pe_meta / P)), tb])
    add('g251', article('sl', 'sl-cvu-12', '12', 'Bolsas de cemento: el CVU completo', 2, enun, sol,
        'a) S/ 32; b) 64 %; c) 12 500 bolsas; d) S/ 625 000; e) S/ 400 000; f) S/ 781 250.', src='PC5 2025-1 · Preg. 4', teo='t-cvu-mc t-cvu-pe t-cvu-meta', chip='ok'))
    ops = ['Uno de los supuestos del modelo Costo volumen utilidad es que la mezcla de ventas varía porque el volumen de ventas también lo hace.',
           'El ratio corriente mide la capacidad de una empresa para poder hacer frente a sus obligaciones de largo plazo.',
           'El balance de sumas es un libro contable principal que se debe presentar a todas las entidades al término del ciclo contable en conjunto con los estados financieros finales de un periodo.',
           'Los asientos que se elaboran para distribuir dividendos necesariamente implica que se hayan capitalizado las utilidades del ejercicio inmediato anterior.',
           'Ninguna alternativa es correcta.']
    sol = '\n'.join([paso(1, 'Revisar cada alternativa'),
        revisar([('', False, 'El supuesto es el contrario: la mezcla de ventas se mantiene <b>constante</b>.'),
                 ('', False, 'El ratio corriente (activo corriente ÷ pasivo corriente) mide la capacidad de pagar obligaciones de <b>corto</b> plazo.'),
                 ('', False, 'El balance de comprobación (de sumas y saldos) es una herramienta de control interno, no un libro principal que se presente con los estados financieros.'),
                 ('', False, 'Distribuir dividendos no requiere capitalizar utilidades; son decisiones distintas sobre los resultados acumulados.'),
                 ('', True, 'Ninguna de las cuatro es correcta.')])])
    add('g251', article('sl', 'sl-cvu-13', '13', 'Supuesto de la mezcla de ventas', 1, 'Marque la alternativa correcta.' + opciones_enun(ops), sol, 'e) Ninguna alternativa es correcta.', src='EF 2025-1 · Preg. 3', teo='t-cvu-comport', chip='ok'))
    P, CVu, CF = 180, 70, 220000
    MCu = P - CVu; raz = MCu / P; peu = CF / MCu; pes = CF / raz
    assert MCu == 110 and peu == 2000 and abs(pes - 360000) < 1e-6
    ops = ['El margen de contribución unitario asciende a S/ 120.', 'El punto de equilibrio en unidades asciende a 4,000 pantalones.', 'El punto de equilibrio en soles asciende a S/ 720,000.',
           'La razón del margen de contribución asciende a 50%.', 'Ninguna de las alternativas es correcta.']
    sol = '\n'.join([paso(1, 'Calcular todo'),
        math('MC_u=180-70=110\\qquad \\text{Razón}=\\frac{110}{180}=%s\\,\\%%' % fx(raz * 100, 2)),
        math('PE_u=\\frac{220\\,000}{110}=2\\,000\\qquad PE_{S/}=2\\,000\\times180=360\\,000'),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', False, 'El MCu es 110.'), ('', False, 'El PE es 2 000; 4 000 sería el doble.'), ('', False, 'Son S/ 360 000; 720 000 = 4 000 × 180.'),
                 ('', False, 'La razón es %s.' % pct(raz)), ('', True, 'Todas las anteriores fallan.')])])
    add('g251', article('sl', 'sl-cvu-14', '14', 'Pantalones de vestir', 1,
        'PRECISA S.A.C. fabrica y vende pantalones de vestir para caballeros. Cada pantalón de vestir tiene un precio de venta de S/ 180. Además, cada pantalón tiene un costo variable unitario de S/ 70. Los costos fijos ascienden a S/ 220,000. Marque la alternativa correcta.' + opciones_enun(ops),
        sol, 'e) Ninguna de las alternativas es correcta.', src='EF 2025-1 · Preg. 4', teo='t-cvu-mc t-cvu-pe', chip='ok'))

    # ---------- 2025-0
    CF = 10000 + 55000 + 12004
    V, CVt = 100000, 8000
    raz = (V - CVt) / V; pes = CF / raz
    assert CF == 77004 and abs(pes - 83700) < 1e-6
    ops = ['El punto de equibrio en soles es S/ 837,000', 'El punto de equilibrio en soles es S/ 72,800', 'El punto de equilibrio en soles es S/ 83,700', 'Ninguna respuesta es correcta.']
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ma', 'Alquiler de la oficina S/ 10,000') + ', ' + u('ma', 'costos variables totales S/ 8,000') + ', ' + u('ma', 'sueldos del personal fijo S/ 55,000') + ', ' + u('ma', 'alquiler de la planta S/12,004') + ', ' + u('ve', 'ventas totales del mes S/100,000') + '.'),
        p('Los fijos son los dos alquileres y los sueldos fijos. Los variables vienen en total, así que se trabaja con la razón del MC (no hace falta el precio).'),
        paso(2, 'Costo fijo y razón'), math('CF=10\\,000+55\\,000+12\\,004=77\\,004\\qquad \\text{Razón}=\\frac{100\\,000-8\\,000}{100\\,000}=0.92'),
        paso(3, 'Punto de equilibrio en soles'), math('PE_{S/}=\\frac{77\\,004}{0.92}=\\am{%s}' % fx(pes)),
        paso(4, 'Revisar cada alternativa'),
        revisar([('', False, 'Tiene un cero de más: con S/ 837 000 de ventas el MC sería %s y habría una utilidad de %s.' % (S(0.92 * 837000), S(0.92 * 837000 - CF))), ('', False, 'Con S/ 72 800 de ventas el MC sería %s: no cubre los %s de costos fijos.' % (S(0.92 * 72800), S(CF))), ('', True, '77 004 ÷ 0.92.'), ('', False, 'La c) es correcta.')])])
    add('g250', article('sl', 'sl-cvu-15', '15', 'Punto de equilibrio en soles sin precio', 2,
        'La empresa «Facilito» está evaluando la estructura de costos que mantiene. Se pide hallar el punto de equilibrio en soles en base a la siguiente información del mes de enero 2025. Se sabe que en enero se vendió 1,000 unidades. Alquiler de la oficina de la empresa S/ 10,000; costos variables totales S/ 8,000; sueldos del personal fijo S/ 55,000; alquiler de la planta S/ 12,004; ventas totales del mes de enero S/ 100,000.' + opciones_enun(ops),
        sol, 'c) S/ 83 700.', src='EF 2025-0 · Preg. 10', teo='t-cvu-pe', chip='ok'))
    CF, P, CVu, UN, t = 500000, 80, 30, 250000, 0.295
    UAI = UN / (1 - t); q = (CF + UAI) / (P - CVu)
    assert round(q, 2) == 17092.2
    ops = ['19,400 unidades', '16,300 unidades', '17,092 unidades', '15,000 unidades']
    sol = '\n'.join([paso(1, 'De utilidad neta a UAI'), math('UAI=\\frac{250\\,000}{1-0.295}=%s' % fx(UAI, 2)),
        paso(2, 'Unidades'), math('q=\\frac{500\\,000+%s}{80-30}=%s' % (fx(UAI, 2), fx(q, 2))),
        p('El solucionario redondea a 17 092. Estrictamente, con 17 092 unidades la utilidad neta queda unos soles por debajo de 250 000 (17 093 la alcanzan); la alternativa que corresponde es la c).'),
        paso(3, 'Revisar cada alternativa'),
        revisar([('', False, 'Daría una UAI de %s y una UN de %s: bastante más que la meta.' % (S(19400 * 50 - CF), S((19400 * 50 - CF) * (1 - t), 2))),
                 ('', False, 'Daría una UAI de %s y una UN de %s: no llega a la meta.' % (S(16300 * 50 - CF), S((16300 * 50 - CF) * (1 - t), 2))),
                 ('', True, '(CF + UN/(1 − t)) ÷ MCu.'),
                 ('', False, '15 000 = (500 000 + 250 000) ÷ 50: suma la utilidad neta sin convertirla a antes de impuestos.')])])
    add('g250', article('sl', 'sl-cvu-16', '16', 'Utilidad neta meta con IR de 29.5 %', 2,
        'La empresa Robles SAC le presenta los siguientes datos: costos fijos totales S/ 500,000; valor de venta unitario S/ 80; costo variable unitario S/ 30; utilidad neta deseada S/ 250,000. Considerando una tasa de impuesto a la renta de 29.5%, halle las unidades que debe vender la empresa para obtener una utilidad neta de S/ 250,000.' + opciones_enun(ops),
        sol, 'c) 17 092 unidades.', src='EF 2025-0 · Preg. 12', teo='t-cvu-meta', chip='ok'))

    # ---------- 2024-2
    P, CVu, CF = 200, 80, 300000
    peu = CF / (P - CVu)
    assert peu == 2500
    ops = ['2,600 camisas', '2,500 camisas', '1,500 camisas', '4,000 camisas']
    sol = '\n'.join([paso(1, 'Punto de equilibrio'), math('PE_u=\\frac{300\\,000}{200-80}=\\frac{300\\,000}{120}=\\am{2\\,500}'),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', False, 'Daría %s.' % S(opcion_utilidad(2600, 120, CF))), ('', True, 'Utilidad 0.'),
                 ('', False, '1 500 = 300 000 ÷ 200: divide entre el precio, no entre el MCu.'), ('', False, 'Daría %s.' % S(opcion_utilidad(4000, 120, CF)))])])
    add('g242', article('sl', 'sl-cvu-17', '17', 'Camisas Romario', 1,
        'Romario S.A.C. fabrica y comercializa camisas. El precio de venta de cada camisa es de S/ 200, el costo variable de cada camisa es de S/ 80 y los costos fijos totales ascienden a S/ 300,000. El punto de equilibrio (en unidades) es el siguiente:' + opciones_enun(ops),
        sol, 'b) 2 500 camisas.', src='PC5 2024-2 · Preg. 2', teo='t-cvu-pe', chip='ok'))
    ops = ['El margen de contribución unitario se incrementa.', 'El punto de equilibrio se incrementa.', 'El punto de equilibrio no varía.', 'El punto de equilibrio se reduce.', 'Existe más de una alternativa correcta.']
    sol = '\n'.join([paso(1, 'Razonar con la fórmula'), p('Baja el CVu y lo demás queda igual: \\(MC_u=P-CV_u\\) sube y \\(PE=CF/MC_u\\) baja.'),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', True, 'Pero no es la única correcta.'), ('', False, 'Con MCu mayor, el PE baja.'), ('', False, 'Sí varía.'), ('', True, 'Pero no es la única correcta.'),
                 ('', True, 'a) y d) son verdaderas a la vez: esta es la que se marca.')])])
    add('g242', article('sl', 'sl-cvu-18', '18', 'Baja el costo variable unitario', 1,
        'Marque la afirmación correcta según corresponda. La empresa minera UP Silver S.A.C. ha logrado implementar controles de producción que han permitido reducir el costo variable unitario y las otras variables del punto de equilibrio se mantienen sin cambios. Ante esta situación, ¿qué sucede?' + opciones_enun(ops),
        sol, 'e) Existe más de una alternativa correcta (a y d).', src='PC5 2024-2 · Preg. 9', teo='t-cvu-cambios', chip='ok'))

    # ---------- 2024-1
    P, CVu, CF = 50, 30, 10000
    MCu = P - CVu; raz = MCu / P; peu = CF / MCu; pes = CF / raz
    assert MCu == 20 and raz == 0.4 and peu == 500 and pes == 25000
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Precio de venta por unidad: S/ 50') + '; ' + u('ma', 'costo variable por unidad: S/ 30') + '; ' + u('ma', 'costos fijos totales: S/ 10,000') + '.'),
        paso(2, 'a) MCu'), math('MC_u=50-30=\\am{20}'), p('Cada manta vendida aporta S/ 20 para cubrir los costos fijos y generar utilidad.'),
        paso(3, 'b) Razón'), math('\\frac{20}{50}=\\am{40\\,\\%}'), p('Por cada sol de venta, S/ 0.40 queda para cubrir los costos fijos y generar utilidad.'),
        paso(4, 'c) Punto de equilibrio'), math('PE_u=\\frac{10\\,000}{20}=\\am{500}\\qquad PE_{S/}=\\frac{10\\,000}{0.40}=\\am{25\\,000}'),
        p('Hay que vender 500 mantas (S/ 25 000) para cubrir todos los costos; cada venta adicional genera ganancia.')])
    add('g241', article('sl', 'sl-cvu-19', '19', 'Mantas de alpaca', 1,
        'Una pequeña empresa fabrica y vende mantas artesanales de alpaca. Precio de venta por unidad: S/ 50. Costo variable por unidad: S/ 30 (incluye la lana de alpaca y otros materiales). Costos fijos totales: S/ 10,000 (alquiler del local, salarios administrativos y otros gastos generales). '
        'Se solicita: <b>a)</b> el margen de contribución unitario y su interpretación (1.5 puntos); <b>b)</b> la razón del margen de contribución y su interpretación (1.5 puntos); <b>c)</b> el punto de equilibrio en soles y unidades y su interpretación (2 puntos).',
        sol, 'a) S/ 20; b) 40 %; c) 500 mantas y S/ 25 000.', src='PC5 2024-1 · Preg. 3', teo='t-cvu-mc t-cvu-pe', chip='ok'))
    P, CVu, CF = 200, 120, 80000
    peu = CF / (P - CVu)
    assert peu == 1000
    ops = ['800', '900', '1,000', '1,200']
    sol = '\n'.join([paso(1, 'Punto de equilibrio'), math('PE_u=\\frac{80\\,000}{200-120}=\\am{1\\,000}'),
        paso(2, 'Revisar cada alternativa (utilidad = q × 80 − 80 000)'),
        revisar([('', False, 'Pérdida de %s.' % S(-opcion_utilidad(800, 80, CF))), ('', False, 'Pérdida de %s.' % S(-opcion_utilidad(900, 80, CF))), ('', True, 'Utilidad 0.'), ('', False, 'Ganancia de %s.' % S(opcion_utilidad(1200, 80, CF)))])])
    add('g241', article('sl', 'sl-cvu-20', '20', 'Relojes inteligentes', 1,
        'TECHGADGETS S.A.C. lanzó un reloj inteligente: precio de venta por unidad (sin IGV) S/ 200; costo variable por unidad (sin IGV) S/ 120; costos fijos totales (sin IGV) S/ 80,000. ¿Cuántos relojes debe vender para alcanzar el punto de equilibrio en unidades? (1 punto)' + opciones_enun(ops),
        sol, 'c) 1 000.', src='EF 2024-1 · Preg. 10', teo='t-cvu-pe', chip='ok'))
    ops = ['El costo fijo total y el costo variable total permanecerá constante.', 'El costo fijo total cambiará y el costo variable total permanecerá constante.',
           'El costo fijo total permanecerá constante y el costo total variable cambiará.', 'El costo fijo total y el costo variable total cambiarán.']
    sol = '\n'.join([paso(1, 'Revisar cada alternativa'),
        revisar([('', False, 'El CV total cambia con la producción.'), ('', False, 'Está al revés.'), ('', True, 'Es la definición de fijo y variable dentro del rango relevante.'), ('', False, 'El CF total no cambia dentro del rango relevante.')])])
    add('g241', article('sl', 'sl-cvu-21', '21', 'Rango relevante', 1, 'En un mismo rango relevante, si hay un cambio en el nivel de producción: (1 punto)' + opciones_enun(ops), sol,
        'c) El costo fijo total permanece constante y el costo variable total cambia.', src='EF 2024-1 · Preg. 13', teo='t-cvu-comport', chip='ok'))

    # ---------- 2024-0
    peu = 300 / (0.8 - 0.4)
    assert abs(peu - 750) < 1e-9
    ops = ['750 unidades.', '500 unidades.', '44 unidades.', '0.4 unidades.']
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect('Puede ' + u('ma', 'comprarlos en S/ 0.40 cada uno') + ' (con devolución de lo no vendido: variable). El ' + u('ma', 'alquiler del puesto es de S/ 300') + ' (fijo). Venderá los distintivos a ' + u('ve', 'S/ 0.80 cada uno') + '. ¿Cuántos para <b>no ganar ni perder</b>?'),
        p('Como se pueden devolver los que no se venden, el costo de cada distintivo es variable: solo se paga lo que se vende.'),
        paso(2, 'Punto de equilibrio'), math('MC_u=0.80-0.40=0.40\\qquad PE_u=\\frac{300}{0.40}=\\am{750}'),
        paso(3, 'Revisar cada alternativa'),
        revisar([('', True, 'Utilidad 0.'), ('', False, '500 × 0.40 = 200: no cubre los 300.'), ('', False, 'No sale de ninguna fórmula del modelo.'), ('', False, '0.40 es el margen unitario, no un número de unidades.')])])
    add('g240', article('sl', 'sl-cvu-22', '22', 'Distintivos en la feria', 1,
        'GRIGOR S.A. se propone vender en la feria de su escuela distintivos de recuerdo. Puede comprarlos en S/ 0.40 cada uno con la posibilidad de devolver todos los que no venda. El alquiler del puesto para vender es de S/ 300, pagados por anticipado. Venderá los distintivos a S/ 0.80 cada uno. ¿Cuántos distintivos tiene que vender para no ganar ni perder?' + opciones_enun(ops),
        sol, 'a) 750 unidades.', src='PC4 2024-0 · Preg. 1', teo='t-cvu-pe t-cvu-comport', chip='ok'))
    P, CVu, CF = 500, 270, 1700000
    MCu = P - CVu; raz = MCu / P; peu = CF / MCu
    assert MCu == 230 and raz == 0.46
    ops2 = ['S/7,392.', 'S/270.', 'S/230.', 'Ninguna de las anteriores.']
    ops3 = ['40%', '70%', '46%', '49%']
    sol = '\n'.join([paso(1, 'Preg. 2: margen de contribución unitario'), math('MC_u=500-270=\\am{230}'),
        revisar([('', False, '7 392 es el punto de equilibrio en unidades (1 700 000 ÷ 230, redondeado hacia arriba), no un margen en soles.'), ('', False, '270 es el costo variable.'), ('', True, '500 − 270.'), ('', False, 'La c) es correcta.')]),
        paso(2, 'Preg. 3: razón del margen'), math('\\frac{230}{500}=\\am{46\\,\\%}'),
        revisar([('', False, 'No sale de los datos.'), ('', False, 'No sale de los datos.'), ('', True, '230 ÷ 500.'), ('', False, 'No sale de los datos.')])])
    add('g240', article('sl', 'sl-cvu-23', '23', 'Carpetas Rotterdam: margen y razón', 1,
        'HOME SAC fabrica carpetas para universidades (modelo Rotterdam). Precio de venta unitario S/ 500 (no incluye IGV); costo variable por carpeta S/ 270; costos fijos de producción S/ 1,700,000. <b>Pregunta 2.</b> El margen de contribución unitario es:' + opciones_enun(ops2) +
        '<br><b>Pregunta 3.</b> La razón del margen de contribución es:' + opciones_enun(ops3),
        sol, 'Preg. 2: c) S/ 230. Preg. 3: c) 46 %.', src='PC4 2024-0 · Preg. 2 y 3', teo='t-cvu-mc', chip='ok'))
    V, MC, CF, UOdado = 360000, 200000, 35000, 75000
    raz = MC / V; pes = CF / raz; pes_mal = CF / round(raz, 2)
    assert abs(pes - 63000) < 1e-6 and abs(pes_mal - 62500) < 1e-6 and MC - CF != UOdado
    ops = ['S/95,000.', 'S/65,200.', 'S/62,500.', 'Ninguna de las anteriores.']
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas S/ 360,000') + ', ' + u('ve', 'margen de contribución total S/ 200,000') + ', ' + u('ma', 'costos fijos S/ 35,000') + ', ' + u('mo', 'utilidad operativa S/ 75,000') + '. «La relación entre las ventas y los costos variables es siempre constante»: la razón del MC sirve para cualquier nivel de ventas.'),
        p('Ojo: el estado no cuadra. 200 000 − 35 000 = 165 000, no 75 000. Se usan el MC y el CF, que son los datos que pide la fórmula.'),
        paso(2, 'Razón del MC sin redondear'), math('\\text{Razón}=\\frac{200\\,000}{360\\,000}=0.5\\overline{5}'),
        paso(3, 'Punto de equilibrio en soles'), math('PE_{S/}=\\frac{35\\,000}{0.5\\overline{5}}=35\\,000\\times\\frac{360\\,000}{200\\,000}=\\am{%s}' % fx(pes)),
        p('El solucionario redondea la razón a 0.56 <b>antes</b> de dividir: 35 000 ÷ 0.56 = %s. «Redondear a dos decimales» se aplica al resultado, no a la razón intermedia.' % f(pes_mal)),
        paso(4, 'Revisar cada alternativa'),
        revisar([('', False, 'Con S/ 95 000 de ventas, el MC sería %s y habría utilidad de %s: no es el equilibrio.' % (S(95000 * raz, 2), S(95000 * raz - CF, 2))), ('', False, 'Con S/ 65 200, el MC sería %s y la utilidad %s: tampoco es cero.' % (S(65200 * raz, 2), S(65200 * raz - CF, 2))), ('', False, 'Solo sale redondeando la razón a 0.56; el PE exacto es 63 000.'), ('', True, 'Con la razón exacta el PE es S/ 63 000, que no está entre las alternativas.')])])
    add('g240', article('sl', 'sl-cvu-24', '24', 'PE en soles desde un estado por costeo variable', 2,
        'El siguiente estado de resultados corresponde al último año de funcionamiento de la empresa MKT SAC y se ha elaborado por el método del costeo variable: patrimonio neto S/ 656,000.00; ventas S/ 360,000.00; margen de contribución total S/ 200,000.00; costos fijos (S/ 35,000.00); utilidad operativa S/ 75,000.00. '
        'Se sabe que la relación entre las ventas y los costos variables de la empresa es siempre constante, y los costos fijos no tienen cambios durante el año. ¿Cuáles son las ventas en soles necesarias para estar en el punto de equilibrio? Redondear a dos decimales.' + opciones_enun(ops),
        sol, 'd) Ninguna de las anteriores: S/ 63 000 (el solucionario marca c) S/ 62 500).', src='PC4 2024-0 · Preg. 4', teo='t-cvu-pe', chip='bad',
        err='<b>En el solucionario:</b> marca c) S/ 62 500, que sale de redondear la razón del MC a 0.56 antes de dividir. Con la razón exacta (200 000 / 360 000) el PE es S/ 63 000. Además, el estado del enunciado no cuadra: 200 000 − 35 000 = 165 000, no la utilidad operativa de 75 000 que muestra.'))
    ops = ['El modelo costo-volumen-utilidad (C.V.U.) toma como uno de los supuestos el hecho de que los costos se dividen en fijos y en variables.',
           'Un asiento de ajuste habitual es el devengamiento de la depreciación de los activos fijos.',
           'En referencia al modelo C.V.U., si existen costos mixtos (costos que tienen un componente fijo y uno variable), lo que se debería realizar es discriminar la parte fija de la parte variable y así clasificarlos a efectos de calcular el punto de equilibrio en unidades.',
           'Existe más de un enunciado correcto.']
    sol = '\n'.join([paso(1, 'Revisar cada alternativa'),
        revisar([('', True, 'Es el supuesto básico del modelo.'), ('', True, 'La depreciación se registra con un asiento de ajuste al cierre.'), ('', True, 'Los costos mixtos se separan en su parte fija y su parte variable.'),
                 ('', True, 'a), b) y c) son correctas: se marca esta.')]),
        p('En la EF 2023-2 (Preg. 6) salió casi igual, con «devengamiento de seguros pagados por adelantado» en lugar de la depreciación; la respuesta también es «más de un enunciado correcto».')])
    add('g240', article('sl', 'sl-cvu-25', '25', 'Supuestos del CVU y costos mixtos', 1, 'Marque el enunciado correcto:' + opciones_enun(ops), sol, 'd) Existe más de un enunciado correcto.', src='PC4 2024-0 · Preg. 5', teo='t-cvu-comport', chip='ok'))
    V, CVt, CF = 160000, 60000, 25000
    raz = (V - CVt) / V; pes = CF / raz
    assert raz == 0.625 and pes == 40000
    ops = ['S/85,000', 'S/40,000', 'S/60,000', 'Ninguna de las anteriores']
    tb = eeff('Ojitos Chinitos E.I.R.L.', 'Estado de resultados por costeo variable · en soles',
              [('row', 'Ventas', V, 'c-ing'), ('row', '(−) Costos variables', -CVt, 'c-gas'), ('sub', 'Margen de contribución total', V - CVt, None, 'mc'),
               ('row', '(−) Costos fijos', -CF, 'c-gas'), ('tot', 'Utilidad operativa', V - CVt - CF, 'c-pn', 'uo')])
    sol = '\n'.join([paso(1, 'Razón del MC desde el estado'), tb, math('\\text{Razón}=\\frac{100\\,000}{160\\,000}=0.625'),
        paso(2, 'PE en soles'), math('PE_{S/}=\\frac{25\\,000}{0.625}=\\am{40\\,000}'),
        paso(3, 'Revisar cada alternativa'),
        revisar([('', False, '85 000 = 60 000 + 25 000: suma CV y CF de este nivel de ventas; no es el PE.'), ('', True, 'MC = 0.625 × 40 000 = 25 000 = CF.'),
                 ('', False, '60 000 son los costos variables actuales.'), ('', False, 'La b) es correcta.')])])
    add('g240', article('sl', 'sl-cvu-26', '26', 'PE en soles con estado por costeo variable', 1,
        'El siguiente estado de resultados corresponde al último año de funcionamiento de la empresa «OJITOS CHINITOS E.I.R.L.» y se ha elaborado por el método del costeo variable: ventas S/ 160,000; costos variables S/ 60,000; margen de contribución total S/ 100,000; costos fijos S/ 25,000; utilidad operativa S/ 75,000. '
        'Se sabe que la relación entre las ventas y los costos variables es siempre constante, y los costos fijos no tienen cambios durante el año. ¿Cuáles son las ventas en soles necesarias para estar en el punto de equilibrio? (1.5 puntos)' + opciones_enun(ops),
        sol, 'b) S/ 40 000.', src='EF 2024-0 · Preg. 13', teo='t-cvu-pe', chip='ok'))

    # ---------- 2023-2
    P, CVu, CF = 500, 270, 1700000
    MCu = P - CVu; raz = MCu / P; peu = CF / MCu; pes = CF / raz
    peu_up = _m.ceil(peu)
    assert round(peu, 2) == 7391.30 and peu_up == 7392 and round(pes, 2) == 3695652.17
    tb, uo = er_cvu('Carpetas Von Kaulitz S.A.C.', 'Comprobación con 7 392 carpetas · en soles', P, CVu, CF, peu_up)
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        lect(u('ve', 'precio de venta unitario de Rotterdam es de S/ 500') + '; ' + u('ma', 'costo variable por carpeta es de S/ 270') + '; ' + u('ma', 'costos fijos de producción S/ 1,700,000') + '.'),
        paso(2, 'a) MCu'), math('MC_u=500-270=\\am{230}'), p('La empresa cuenta con S/ 230 por carpeta para cubrir costos fijos y generar utilidad.'),
        paso(3, 'b) Razón'), math('\\frac{230}{500}=\\am{46\\,\\%}'), p('El 46 % de los ingresos por ventas queda para cubrir los costos fijos y generar utilidad.'),
        paso(4, 'c) Punto de equilibrio'), math('PE_u=\\frac{1\\,700\\,000}{230}=7\\,391.30\\;\\Rightarrow\\;\\am{7\\,392}\\text{ carpetas}'),
        math('PE_{S/}=\\frac{1\\,700\\,000}{0.46}=\\am{%s}' % fx(pes, 2)),
        p('Con 7 391 carpetas todavía se pierde; con 7 392 ya no:'), tb,
        p('Interpretación: la empresa debe vender por lo menos 7 392 carpetas (S/ %s; S/ %s si se valoriza con las 7 392 unidades) para no incurrir en pérdidas.' % (f(pes, 2), f(peu_up * P)))])
    assert uo > 0
    add('g232', article('sl', 'sl-cvu-27', '27', 'Carpetas Rotterdam: el CVU con interpretación', 2,
        'Carpetas Von Kaulitz S.A.C. fabrica carpetas para universidades; el modelo Rotterdam es el más comercializado. El Gerente de Finanzas solicita un análisis Costo – Volumen – Utilidad: el precio de venta unitario de Rotterdam es de S/ 500 (no incluye IGV); el costo variable por carpeta es de S/ 270 (no incluye IGV); los costos fijos de producción ascienden a S/ 1,700,000 (no incluye IGV). '
        'Se pide: <b>a)</b> el margen de contribución unitario (0.75 puntos); interprete (0.25 puntos). <b>b)</b> La razón del margen de contribución (0.75 puntos); interprete (0.25 puntos). <b>c)</b> El punto de equilibrio en unidades y en soles (2 puntos); interprete (1 punto).',
        sol, 'a) S/ 230; b) 46 %; c) 7 392 carpetas (7 391.30 exactas) y S/ 3 695 652.17.', src='PC4 2023-2 · Preg. 2', teo='t-cvu-mc t-cvu-pe', chip='bad',
        err='<b>En el solucionario:</b> el PE en unidades es 7 392, pero la interpretación dice «por lo menos 7,391 carpetas» (con 7 391 todavía hay pérdida). El PE en soles figura como S/ 3 696 000, que es 7 392 × 500; el cálculo que muestra (CF ÷ razón = 1 700 000 ÷ 0.46) da S/ 3 695 652.17.'))
    P, CVu, CF = 2.5, 1.2, 200000
    MCu = P - CVu; peu = CF / MCu; pes = CF / (MCu / P)
    assert round(peu, 2) == 153846.15 and _m.ceil(peu) == 153847 and round(pes, 2) == 384615.38
    ops = ['El margen de contribución unitario asciende a S/ 1.20.', 'El punto de equilibrio en unidades asciende a 153,847 paquete de galletas.', 'El punto de equilibrio en soles asciende a S/ 385,000.', 'Ninguna alternativa es correcta.']
    sol = '\n'.join([paso(1, 'Calcular'), math('MC_u=2.50-1.20=1.30\\qquad PE_u=\\frac{200\\,000}{1.30}=153\\,846.15\\;\\Rightarrow\\;153\\,847'),
        math('PE_{S/}=\\frac{200\\,000}{0.52}=%s' % fx(pes, 2)),
        paso(2, 'Revisar cada alternativa'),
        revisar([('', False, 'S/ 1.20 es el costo variable; el MCu es S/ 1.30.'), ('', True, 'Redondeado hacia arriba, porque con 153 846 paquetes todavía se pierde.'),
                 ('', False, 'El PE en soles es S/ %s (o %s con 153 847 paquetes), no 385 000.' % (f(pes, 2), f(_m.ceil(peu) * P, 2))), ('', False, 'La b) es correcta.')])])
    add('g232', article('sl', 'sl-cvu-28', '28', 'Paquetes de galletas', 1,
        'La empresa ROMEL SA produce y comercializa paquetes de galleta. Cada paquete tiene un precio de venta de S/ 2.50 (no incluye IGV) y un costo variable unitario de S/ 1.20 (no incluye IGV). Los costos fijos ascienden a S/ 200,000. Marque la alternativa correcta.' + opciones_enun(ops),
        sol, 'b) 153 847 paquetes.', src='EF 2023-2 · Preg. 5', teo='t-cvu-pe', chip='ok'))

    groups = [('g261', 'Ciclo 2026-1', 'PC5 (Preg. 3, 4 de 20 puntos) y examen final (preguntas de CVU; el final no tiene solucionario: la solución es propia).'),
              ('g260', 'Ciclo 2026-0', 'PC5 de 16 preguntas de opción múltiple (1.25 puntos cada una) y examen final, con solucionario.'),
              ('g251', 'Ciclo 2025-1', 'PC5 (Preg. 4, 6.5 puntos) y examen final.'),
              ('g250', 'Ciclo 2025-0', 'Examen final (la PC5 de esa carpeta corresponde a otro curso y no se usa).'),
              ('g242', 'Ciclo 2024-2', 'PC5 de opción múltiple (solo hay solucionario).'),
              ('g241', 'Ciclo 2024-1', 'PC5 y examen final.'),
              ('g240', 'Ciclo 2024-0', 'PC4 y examen final.'),
              ('g232', 'Ciclo 2023-2', 'PC4 y examen final.')]
    items = [('grp-cvu-%s' % g, t.replace('Ciclo ', ''), 'jump-g') for g, t, _ in groups]
    items += [('sl-cvu-%d' % i, str(i), 'bad' if i in (24, 27) else '') for i in range(1, len(arts) + 1)]
    out.append(jump(items, 'Ir al problema'))
    for g, t, note in groups:
        out.append('  <h2 class="ex-group" id="grp-cvu-%s">%s</h2>\n  <p class="grp-note">%s</p>' % (g, t, note))
        out += [h for gg, h in arts if gg == g]
    return '\n\n'.join(out)


# ================================================================== INTERACTIVO

def interactivo():
    out = [legend(NOTE),
           '  <div class="box"><h3>Para explorar</h3><p>Mueve los controles y mira cómo se mueve el punto de equilibrio. Puedes probar cuanto quieras; aquí nada se califica. Al final hay una práctica con datos que cambian.</p></div>',
           iw('cvu-grafico', 'az', '1. El gráfico costo-volumen-utilidad',
              'Las ventas (verde) y el costo total (magenta) se cruzan en el punto de equilibrio. A la izquierda se pierde; a la derecha se gana. Cambia el precio, el costo variable, el costo fijo y las ventas esperadas.'),
           iw('cvu-mezcla', 've', '2. Mezcla de ventas con dos productos',
              'Cambia la mezcla y mira cómo cambian el margen ponderado y las unidades de equilibrio de cada producto. Si la mezcla se inclina hacia el producto con más margen, el PE total baja.'),
           iw('cvu-quiz', None, '3. Práctica: punto de equilibrio y utilidad meta',
              'Cada vez salen datos distintos: punto de equilibrio en unidades o en soles, unidades para una utilidad antes o después de impuestos, efecto de un cambio. Después de responder verás la cuenta.')]
    return '\n\n'.join(out)


def panels():
    return {'teoria': teoria(), 'ejercicios': ejercicios(), 'ejemplos': ejemplos(), 'solucionarios': solucionarios(), 'interactivo': interactivo()}
