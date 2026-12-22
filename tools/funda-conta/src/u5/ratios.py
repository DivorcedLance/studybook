"""Tema 3 de la Unidad 5: Análisis de estados financieros (ratios). Abreviatura de ids: ra.

Las cifras se calculan aquí y se formatean con f()/fx()/pct(); los asserts comprueban lo que dicen los solucionarios.
Los solucionarios están en ratios_sl.py y los ejemplos en ratios_ex.py.
"""
from lib import *  # noqa: F401,F403
import re


def nb(s):
    """Pone espacio duro en los separadores de miles escritos a mano en un texto (1 800 000 → 1&nbsp;800&nbsp;000)."""
    return re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '&nbsp;', s)

SUB = 'Vertical y horizontal, liquidez, gestión, solvencia, rentabilidad y Dupont'

NOTE = 'En «Leer el enunciado», cada color une una frase con el elemento que afecta. En las fórmulas, lo que se pide va resaltado.'


# ---------------------------------------------------------------- helpers
def r2(v):
    """Ratio con dos decimales (criterio del curso: «trabaje con dos decimales»)."""
    return f(v, 2)


def ok_no(b):
    return '<b class="c-ing">✔ Correcta</b>' if b else '<b class="c-gas">✘ Incorrecta</b>'


def alts(rows, head='Alternativa'):
    """rows: [(letra, texto, es_correcta, por qué)] → tabla de alternativas con el porqué de cada una."""
    body = ''.join('<tr><td><b>%s)</b> %s</td><td>%s</td><td>%s</td></tr>' % (l, t, ok_no(b), w) for l, t, b, w in rows)
    assert sum(1 for r in rows if r[2]) == 1, 'debe haber una sola alternativa correcta'
    return ('      <div class="ctab-wrap"><table class="ctab">\n<thead><tr><th>%s</th><th>¿Es la correcta?</th><th>Por qué</th></tr></thead>\n<tbody>\n%s\n</tbody></table></div>'
            % (head, body))


def frac(num, den, res, pedir=False):
    """\\dfrac{num}{den}=res (cadenas TeX ya formateadas)."""
    r = '\\am{%s}' % res if pedir else res
    return '\\dfrac{%s}{%s}=%s' % (num, den, r)


def datos(headers, rows, num_cols=None):
    if num_cols is None:
        num_cols = tuple(range(1, len(headers)))
    return tabla(headers, rows, num_cols=num_cols)


def sl(id, num, title, d, src, teo, enun, sol, resp, err=None, goto=None, goto_label=None, chip=None):
    return article('sl', id, num, title, d, nb(enun), nb(sol), nb(resp), chip=chip, src=src, teo=teo, goto=goto, goto_label=goto_label, err=nb(err) if err else None)


def ej(id, num, title, d, chip, teo, enun, sol, resp, err=None):
    return article('', id, num, title, d, nb(enun), nb(sol), nb(resp), chip=chip, teo=teo, goto='ex-%s-1' % id, err=nb(err) if err else None)


# ---------------------------------------------------------------- teoría
def teoria():
    out = [legend(NOTE)]
    out.append('  <div class="box"><p>El análisis de estados financieros responde preguntas de examen del tipo «¿qué empresa es más líquida?», «¿mejoró o empeoró?» o «¿en cuál invertiría?». Primero se calcula con la fórmula del <b>formulario del curso</b> (viene como anexo en la PC5 y en el final) y después se <b>interpreta</b>: casi todas las preguntas son de alternativas y la nota está en saber qué significa el número.</p>'
               '<p>Criterios del curso, que salen del formulario y de los solucionarios: los ratios de gestión usan el <b>promedio</b> \\(\\frac{\\text{inicial}+\\text{final}}{2}\\) y un año de <b>360 días</b> (30 si el dato es de un mes); se trabaja con <b>dos decimales</b> y los días se redondean como diga el enunciado (casi siempre «al entero superior inmediato»).</p></div>')

    # 1. vertical
    out.append(teo_box('t-ra-vertical', 'mo', '1. Análisis vertical',
        '    <p>Cada partida se expresa como <b>porcentaje de una base del mismo estado y del mismo periodo</b>. Sirve para ver la <b>estructura</b>: cuánto de cada sol vendido se va en costo, en gastos o queda como utilidad; qué parte del activo es corriente.</p>'
        '\n    <div class="math">\\[\\%\\ \\text{vertical}=\\frac{\\text{partida}}{\\text{base}}\\times100\\]</div>'
        '\n    <p>Base del <b>estado de resultados</b>: las <span class="c-ing">ventas netas</span> (= 100 %). Base del <b>estado de situación financiera</b>: el <span class="c-act">total activo</span> (y el total pasivo y patrimonio, que es la misma cifra).</p>',
        steps=['Ubicar la base: ventas netas (ER) o total activo (ESF).', 'Dividir cada partida entre la base y multiplicar por 100.', 'Revisar que las partidas de un mismo bloque sumen el subtotal (por ejemplo, activo corriente + no corriente = 100 %).', 'Interpretar: qué partida pesa más y qué significa.'],
        plan=['El análisis vertical compara partidas <b>dentro de un mismo periodo</b>. Si la alternativa dice «en diferentes periodos», está describiendo el horizontal: es la trampa de la PC5 2024-2 y 2026-0.',
              'En el ER, el porcentaje de la utilidad bruta, operativa y neta sobre ventas netas es exactamente el <b>margen</b> bruto, operativo y neto.',
              'La base son las ventas <b>netas</b>, no las brutas: primero resta devoluciones, rebajas y descuentos.'],
        goto='ex-t-ra-vertical'))
    # 2. horizontal
    out.append(teo_box('t-ra-horizontal', 'mo', '2. Análisis horizontal y de tendencias',
        '    <p>Compara <b>la misma partida en dos o más periodos</b>. Se calcula la variación en soles y en porcentaje respecto del <b>año base</b> (el más antiguo).</p>'
        '\n    <div class="math">\\[\\text{variación}=\\text{año actual}-\\text{año base}\\qquad \\%\\ \\text{variación}=\\frac{\\text{año actual}-\\text{año base}}{\\text{año base}}\\times100\\]</div>'
        '\n    <p>El <b>análisis de tendencias</b> es el horizontal con varios años: cada año se divide entre el año base y se lee como índice (año base = 100). También se puede ver la variación de un año al siguiente.</p>'
        '\n    <div class="math">\\[\\text{índice}_t=\\frac{\\text{valor}_t}{\\text{valor del año base}}\\times100\\]</div>',
        steps=['Ordenar los años y elegir el año base (el primero).', 'Variación absoluta: año actual menos año base.', 'Variación porcentual: la absoluta entre el año base.', 'Interpretar comparando: ¿crecieron más las ventas o los costos?'],
        plan=['Se divide entre el año <b>base</b> (el anterior), no entre el actual: de 100 a 125 es +25 %, pero de 125 a 100 es −20 %.',
              'También se aplica a los ratios: «la liquidez corriente se incrementó en 38 %» (EF 2025-1) es una variación horizontal <b>del ratio</b>.',
              'Un porcentaje aislado dice poco: si las ventas crecen 30 % y el costo de ventas 50 %, el margen bruto empeora aunque «todo crezca».',
              'Si una cifra salta de forma rara (un costo que cae 75 % mientras las ventas suben), sospecha de un error en los datos y dilo.'],
        goto='ex-t-ra-horizontal'))
    # 3. liquidez
    out.append(teo_box('t-ra-liquidez', 'az', '3. Ratios de liquidez',
        '    <p>Miden la capacidad de pagar las <b>obligaciones de corto plazo</b> (<span class="c-pas">pasivo corriente</span>) con <b>recursos de corto plazo</b> (<span class="c-act">activo corriente</span>). Se expresan en <b>veces</b>.</p>'
        '\n    <div class="math">\\[\\text{Liquidez corriente}=\\frac{\\az{\\text{Activo corriente}}}{\\na{\\text{Pasivo corriente}}}\\]</div>'
        '\n    <div class="math">\\[\\text{Liquidez ácida}=\\frac{\\az{\\text{Efectivo}+\\text{Inversiones CP}+\\text{CxC comerciales netas}}}{\\na{\\text{Pasivo corriente}}}\\]</div>'
        '\n    <div class="math">\\[\\text{Liquidez absoluta}=\\frac{\\az{\\text{Efectivo}+\\text{Inversiones CP}}}{\\na{\\text{Pasivo corriente}}}\\]</div>'
        '\n    <p>CxC netas = cuentas por cobrar comerciales brutas − estimación de cobranza dudosa.</p>',
        steps=['Separar del activo corriente lo que es efectivo, inversiones de corto plazo y cuentas por cobrar comerciales (netas).', 'Calcular las tres: corriente (todo el AC), ácida (sin inventarios ni gastos pagados por anticipado) y absoluta (solo efectivo e inversiones).', 'Comparar con 1: mayor a 1 quiere decir que esos activos alcanzan para cubrir el pasivo corriente.', 'Interpretar la diferencia entre las tres.'],
        plan=['<b>Criterio del curso para la ácida:</b> se suman efectivo, inversiones CP y CxC netas. No es «AC − inventarios»: también quedan fuera los gastos pagados por anticipado (seguros, publicidad), los anticipos y las entregas a rendir. Con «AC − inventarios» sale otra cifra y el examen marca la alternativa con la fórmula del formulario.',
              'Las tres van siempre de mayor a menor: corriente ≥ ácida ≥ absoluta. La diferencia corriente − ácida es lo que la empresa tiene en inventarios y prepagos; ácida − absoluta, lo que tiene en cuentas por cobrar.',
              'Una liquidez muy alta no siempre es buena: mucho efectivo ocioso podría invertirse. Una absoluta muy baja (0.05) significa que casi no hay caja.',
              'Un aporte de capital en efectivo sube el AC sin cambiar el PC: suben las tres liquideces (EF 2025-0). Pagar una deuda corriente con efectivo cambia numerador y denominador a la vez.',
              'Una frase como «los ratios de liquidez muestran la capacidad de pagar obligaciones de <b>largo</b> plazo» es falsa: liquidez es corto plazo.'],
        goto='ex-t-ra-liquidez'))
    # 4. gestión
    out.append(teo_box('t-ra-gestion', 've', '4. Ratios de gestión (rotaciones y días)',
        '    <p>Miden qué tan rápido la empresa <b>cobra</b>, <b>paga</b> y <b>vende su inventario</b>. La rotación dice cuántas veces «da la vuelta» la cuenta en el periodo; el periodo promedio la pasa a días.</p>'
        '\n    <div class="math">\\[\\text{Rotación CxC}=\\frac{\\ve{\\text{Ventas al crédito}}}{\\az{\\text{Promedio de CxC comerciales}}}\\qquad\\text{Periodo promedio de cobro}=\\frac{360}{\\text{Rotación CxC}}\\]</div>'
        '\n    <div class="math">\\[\\text{Rotación CxP}=\\frac{\\text{Compras al crédito}}{\\na{\\text{Promedio de CxP comerciales}}}\\qquad\\text{Periodo promedio de pago}=\\frac{360}{\\text{Rotación CxP}}\\]</div>'
        '\n    <div class="math">\\[\\text{Rotación de inventarios}=\\frac{\\text{Costo de ventas}}{\\az{\\text{Promedio de inventarios}}}\\qquad\\text{Periodo promedio de inventario}=\\frac{360}{\\text{Rotación}}\\]</div>'
        '\n    <div class="math">\\[\\text{Rotación de activos totales}=\\frac{\\ve{\\text{Ventas netas}}}{\\az{\\text{Activos totales}}}\\]</div>'
        '\n    <p>Promedio = (saldo inicial + saldo final) ÷ 2. Las cuentas por cobrar y por pagar son las <b>comerciales</b>.</p>',
        steps=['Elegir el numerador correcto: ventas <b>al crédito</b> (CxC), compras <b>al crédito</b> (CxP), <b>costo de ventas</b> (inventarios), ventas netas (activos).', 'Sacar el promedio del saldo inicial y el final.', 'Rotación = numerador ÷ promedio (veces).', 'Días = 360 ÷ rotación (30 si los datos son de un mes). Redondear como pida el enunciado.'],
        plan=['La trampa más común: usar ventas <b>totales</b> en la rotación de CxC. Las ventas al contado nunca generan cuentas por cobrar (PC5 2026-0: con ventas totales salen 76 días; lo correcto son 87).',
              'Si el enunciado da la estimación de cobranza dudosa, los solucionarios usan las CxC <b>netas</b> en el promedio (PC5 2025-1, EF 2025-1).',
              'Más rotación = menos días. Cobrar en menos días es mejor; pagar en <b>más</b> días (sin atrasarse) también es favorable, porque los proveedores financian a la empresa. «Mejor gestión de pagos» en los solucionarios = paga después.',
              'Lo ideal es cobrar antes de pagar: si el periodo de cobro es mayor que el de pago, la empresa necesita financiar la diferencia.',
              'El periodo promedio de pago depende de la política de crédito de los <b>proveedores</b>, no de la política de cobranzas (PC5 2026-0, pregunta 2).',
              'Si el dato es mensual, se usan 30 días (PC5 2024-1, PC4 2023-2).'],
        goto='ex-t-ra-gestion'))
    # 5. solvencia
    out.append(teo_box('t-ra-solvencia', 'na', '5. Endeudamiento, solvencia y cobertura',
        '    <p>Miden <b>cuánto financian los terceros</b> frente a los dueños y si la empresa puede sostener esa deuda en el <b>largo plazo</b>.</p>'
        '\n    <div class="math">\\[\\text{Endeudamiento patrimonial}=\\frac{\\na{\\text{Pasivo total}}}{\\mo{\\text{Patrimonio neto}}}\\qquad\\text{Endeudamiento total}=\\frac{\\na{\\text{Pasivo total}}}{\\az{\\text{Activo total}}}\\]</div>'
        '\n    <div class="math">\\[\\text{Cobertura de intereses}=\\frac{\\text{Utilidad operativa (EBIT)}}{\\ma{\\text{Gastos financieros}}}\\]</div>'
        '\n    <p>El formulario del curso trae el <b>endeudamiento patrimonial</b> (pasivo ÷ patrimonio, también llamado deuda/patrimonio). La PC5 2026-1 pidió además el endeudamiento total y la cobertura de intereses; algunos ejercicios usan su complemento, patrimonio ÷ (pasivo + patrimonio).</p>',
        steps=['Tomar el pasivo total (corriente + no corriente) y el patrimonio total.', 'Calcular pasivo ÷ patrimonio (y pasivo ÷ activo si lo piden).', 'Cobertura: utilidad operativa ÷ gastos por intereses (veces).', 'Interpretar: más endeudamiento y menos cobertura = más riesgo.'],
        plan=['A <b>mayor</b> endeudamiento, <b>menor</b> solvencia. «Más solvente» es la que tiene el menor pasivo por cada sol de patrimonio.',
              'Endeudamiento patrimonial 1.0 quiere decir que hay un sol de deuda por cada sol de patrimonio: la empresa está financiada mitad y mitad, no «totalmente con recursos propios».',
              'Una <b>capitalización de utilidades</b> pasa saldo de resultados acumulados a capital: el patrimonio total no cambia. Un préstamo sí sube el pasivo (PC5 2024-1).',
              'Un aporte de capital sube el patrimonio y baja el endeudamiento patrimonial.',
              'Que la utilidad operativa crezca en soles no compensa una cobertura que baja: lo que mide el riesgo es la proporción.',
              'Para pedir un préstamo al banco conviene un endeudamiento patrimonial bajo (PC5 2024-2).'],
        goto='ex-t-ra-solvencia'))
    # 6. rentabilidad
    out.append(teo_box('t-ra-rentab', 'ma', '6. Ratios de rentabilidad',
        '    <p>Miden cuánta utilidad genera la empresa por cada sol vendido (márgenes), por cada sol invertido por los dueños (ROE) o por cada sol de activo (ROA). Se expresan en <b>porcentaje</b>.</p>'
        '\n    <div class="math">\\[\\text{Margen bruto}=\\frac{\\text{Utilidad bruta}}{\\ve{\\text{Ventas netas}}}\\qquad\\text{Margen operativo}=\\frac{\\text{Utilidad operativa}}{\\ve{\\text{Ventas netas}}}\\qquad\\text{Margen neto}=\\frac{\\text{Utilidad neta}}{\\ve{\\text{Ventas netas}}}\\]</div>'
        '\n    <div class="math">\\[\\text{ROE}=\\frac{\\text{Utilidad neta}}{\\mo{\\text{Patrimonio neto}}}\\qquad\\text{ROE específico}=\\frac{\\text{Utilidad neta}}{\\mo{\\text{Capital social}}}\\qquad\\text{ROA}=\\frac{\\text{Utilidad neta}}{\\az{\\text{Total de activos}}}\\]</div>'
        '\n    <div class="math">\\[\\text{Costo de ventas sobre ventas netas}=\\frac{\\text{Costo de ventas}}{\\ve{\\text{Ventas netas}}}=1-\\text{margen bruto}\\]</div>',
        steps=['Armar el ER en orden si faltan utilidades: ventas netas − costo de ventas = UB; UB ± partidas operativas = UO; UO ± financieras = UAI; UAI − IR = UN.', 'Dividir cada utilidad entre las ventas netas (márgenes).', 'Dividir la utilidad neta entre el patrimonio (ROE), el capital social (ROE específico) o el activo total (ROA).', 'Comparar con la otra empresa o el otro año.'],
        plan=['Margen bruto ≥ margen operativo ≥ margen neto (salvo ingresos extraordinarios). Las preguntas de «la diferencia entre el margen bruto y el neto es mayor a 23 %» se resuelven restando porcentajes.',
              'Si el enunciado no da las ventas, se reconstruyen hacia arriba: con el IR y la tasa se saca la UAI (IR ÷ tasa), y se suman gastos financieros, operativos y costo de ventas (PC5 2026-0).',
              'ROE ≠ ROE específico: el primero divide entre <b>todo</b> el patrimonio; el segundo solo entre el capital social. Lee cuál pide la pregunta.',
              'Si hay deuda, el activo es mayor que el patrimonio y por eso el ROA es menor que el ROE (EF 2026-0).',
              'Los ingresos operativos (por ejemplo, alquileres cobrados) se suman en la parte operativa; los gastos financieros (intereses) van después de la utilidad operativa.'],
        goto='ex-t-ra-rentab'))
    # 7. Dupont
    out.append(teo_box('t-ra-dupont', 'mo', '7. Modelo Dupont',
        '    <p>Descompone el ROE en tres palancas: qué tanto se gana por venta (<b>margen neto</b>), qué tanto se vende con los activos (<b>rotación de activos</b>) y qué tanto se apalanca con deuda (<b>multiplicador de patrimonio</b>).</p>'
        '\n    <div class="math">\\[\\text{ROE}=\\underbrace{\\frac{\\text{UN}}{\\text{Ventas}}}_{\\text{margen neto}}\\times\\underbrace{\\frac{\\text{Ventas}}{\\text{Activo total}}}_{\\text{rotación de activos}}\\times\\underbrace{\\frac{\\text{Activo total}}{\\text{Patrimonio}}}_{\\text{multiplicador}}=\\frac{\\text{UN}}{\\text{Patrimonio}}\\]</div>',
        steps=['Calcular los tres factores con los saldos que diga el enunciado (en la PC5 2026-1, los de cierre).', 'Multiplicarlos sin redondear: las ventas y el activo se cancelan y queda UN ÷ patrimonio.', 'Verificar con el ROE directo (UN ÷ patrimonio): deben coincidir.', 'Explicar qué factor movió el ROE de un año a otro.'],
        plan=['ROA × multiplicador = ROE, porque margen × rotación = UN ÷ activo = ROA.',
              'Un multiplicador más alto significa más deuda: sube el ROE, pero también el riesgo.',
              'Multiplicar factores redondeados (0.06 × 1.33 × 2) no da exactamente el ROE; para comparar alternativas, calcula con todos los decimales y verifica con UN ÷ patrimonio.',
              'En la pregunta típica, el ROE baja aunque suban la rotación y el apalancamiento: el que manda es el factor que más cae.'],
        goto='ex-t-ra-dupont'))
    # 8. interpretar
    filas = [
        ('Liquidez corriente, ácida, absoluta', 'Mayor (más de 1)', 'Demasiado alta puede ser dinero ocioso.'),
        ('Rotación de CxC', 'Mayor (menos días de cobro)', 'Usa solo ventas al crédito.'),
        ('Rotación de CxP', 'Menor (más días de pago)', 'Pagar después, sin atrasarse, financia a la empresa.'),
        ('Rotación de inventarios', 'Mayor (menos días en almacén)', 'Numerador: costo de ventas, no ventas.'),
        ('Rotación de activos', 'Mayor', 'Más ventas por cada sol de activo: más eficiencia.'),
        ('Endeudamiento patrimonial o total', 'Menor', 'Más deuda = más riesgo = menos solvencia.'),
        ('Cobertura de intereses', 'Mayor', 'Cuántas veces la UO paga los intereses.'),
        ('Márgenes, ROE, ROA', 'Mayor', 'Compara la misma medida: ROE con ROE.'),
    ]
    out.append(teo_box('t-ra-interpretar', 'az', '8. Cómo interpretar (lo que se pide en el examen)',
        '    <p>Un ratio solo dice algo cuando se <b>compara</b>: con otra empresa del mismo rubro, con el año anterior o con una referencia (por ejemplo, 1 en liquidez). La respuesta completa tiene tres partes: <b>cifra</b>, <b>comparación</b> y <b>significado</b>. Por ejemplo: «La liquidez corriente de A es 2.25 y la de B 1.43: por cada sol de deuda de corto plazo, A tiene 2.25 soles de activo corriente; A está en mejor posición para pagar sus obligaciones de corto plazo».</p>\n'
        + tabla(['Ratio', 'Es mejor si es…', 'Cuidado'], [list(x) for x in filas]),
        steps=['Calcular el ratio para cada empresa o año con la misma fórmula.', 'Decir cuál es mayor o menor y si eso es bueno o malo (tabla).', 'Explicar qué significa en palabras del negocio.', 'En alternativas: revisar <b>cada parte</b> de la frase; basta una parte falsa para descartarla.'],
        plan=['Las alternativas largas mezclan una parte verdadera con una falsa («Bica es superior en liquidez <b>y</b> en cobranza»): verifica las dos.',
              'Fíjate en la unidad: los márgenes y el ROE son porcentajes; las liquideces y rotaciones, veces; los periodos, días.',
              'Los ratios de un solo año no dicen si algo «mejoró»: para eso hacen falta dos periodos.',
              'Si piden «capital de trabajo», es AC − PC (en soles), no la división.'],
        goto='ex-t-ra-interpretar'))
    return '\n'.join(out)


# ---------------------------------------------------------------- ejercicios (material para practicar)
# Organic SAC (Semana 11, «Ejercicio 1 análisis de estados financieros»). El archivo no trae la solución: es propia.
ORG_ER = [  # (partida, 2019, 2020)
    ('Ventas brutas', 1800000, 2911300),
    ('Devoluciones y rebajas sobre ventas', -72000, -90425),
]
ORG = dict(
    vb=(1800000, 2911300), dev=(-72000, -90425), cv=(-654900, -1070588),
    alq=(-295000, -325000), sue=(-199800, -251890), pub=(-397000, -458000), inc=(-9800, -11028),
    dmq=(-7500, -7500), dmu=(-4800, -4800), amo=(-15000, -15000), rob=(0, -8900), lat=(-18000, -25800), seg=(-2000, -4000),
    gint=(-4900, -13652), iint=(7500, 11653), dpp=(0, -15800), flu=(12000, 28900), ir=(-40946, -191593.65))


def organic():
    o = ORG
    y = {}
    for i in (0, 1):
        vn = o['vb'][i] + o['dev'][i]
        ub = vn + o['cv'][i]
        po = sum(o[k][i] for k in ('alq', 'sue', 'pub', 'inc', 'dmq', 'dmu', 'amo', 'rob', 'lat', 'seg'))
        uo = ub + po
        pf = sum(o[k][i] for k in ('gint', 'iint', 'dpp', 'flu'))
        uai = uo + pf
        un = uai + o['ir'][i]
        y[i] = dict(vn=vn, ub=ub, po=po, uo=uo, pf=pf, uai=uai, un=un)
    assert y[1]['vn'] == 2820875 and y[1]['ub'] == 1750287 and y[1]['po'] == -1111918 and y[1]['uo'] == 638369
    assert y[1]['pf'] == 11101 and y[1]['uai'] == 649470 and abs(y[1]['un'] - 457876.35) < 0.005
    assert y[0]['vn'] == 1728000 and y[0]['ub'] == 1073100 and y[0]['uo'] == 124200 and y[0]['uai'] == 138800 and y[0]['un'] == 97854
    return y


ORG_ESF20 = dict(ef=620293, inv=90800, cxc=220560, prov=-11028, antp=28900, merc=345000, mtr=315400, segcp=12000,
                 mq=75000, dmq=-11875, mu=24000, dmu=-4800, marca=180000, amo=-15000, seglp=30000,
                 trib=191593.65, sue=7500, cxp=29380, antc=45500, pcp=60000, plp=120000,
                 cap=858900, rl=69287.64, ua=517088.71)
ORG_ESF19 = dict(ef=190294, inv=25700, cxc=130930, prov=-4390, antp=8900, merc=221000, mtr=11500, segcp=12000,
                 trib=40946, sue=15500, cxp=31200, antc=12100, cap=580000, rl=23500, ua=235000)


def ejercicios():
    y = organic()
    o = ORG
    out = [legend(NOTE), DIF_LEG]
    out.append('  <div class="box"><p>Los ejercicios del material «para practicar» de análisis de estados financieros (semanas 11 y 13). El de Organic SAC no trae solución: está resuelto aquí con el formulario del curso. El de New York y Los Angeles sí trae solucionario, y tiene errores.</p></div>')
    errs = [('4', 'Liquidez ácida de New York: 0.78; liquidez absoluta: 0.58', 'Ácida 1.14 y absoluta 0.85 (con el formulario del curso)'),
            ('4', 'ROE específico de Los Angeles (UN ÷ capital social): 0.85', '1.55 (465 928.86 ÷ 299 862)'),
            ('4', 'Los estados dicen 2017 y 2018 en el ER y 2019 en el ESF, y los saldos adicionales «al 31-12-21»', 'Se toman como un mismo año (2019) y los saldos adicionales como los del otro extremo del promedio'),
            ('2', 'Análisis de tendencias: costo de ventas 2020 = 21 000 (cae 75 %)', 'Dato sospechoso: con ventas de 190 000 no tiene sentido; hay que señalarlo al interpretar')]
    out.append(errtable([tuple(nb(x) for x in r) for r in errs]))
    out.append(jump([('ra1', '1', 'warnc'), ('ra2', '2', 'warnc'), ('ra3', '3', 'warnc'), ('ra4', '4', 'bad')]))

    # ---- ra1: vertical y horizontal del ER de Organic
    rows_v = []
    labels = [('Ventas netas', 'vn'), ('Costo de ventas', None), ('Utilidad bruta', 'ub'), ('Total partidas operativas', 'po'), ('Utilidad operativa', 'uo'),
              ('Total partidas financieras', 'pf'), ('Utilidad antes de impuesto a la renta', 'uai'), ('Impuesto a la renta', None), ('Utilidad neta', 'un')]
    vals = {}
    for i in (0, 1):
        vals[i] = dict(y[i]); vals[i]['cv'] = o['cv'][i]; vals[i]['ir'] = o['ir'][i]
    keys = ['vn', 'cv', 'ub', 'po', 'uo', 'pf', 'uai', 'ir', 'un']
    names = ['Ventas netas', 'Costo de ventas', 'Utilidad bruta', 'Total partidas operativas', 'Utilidad operativa', 'Total partidas financieras', 'Utilidad antes de impuesto a la renta', 'Impuesto a la renta', 'Utilidad neta']
    for k, n in zip(keys, names):
        a, b = vals[0][k], vals[1][k]
        var = b - a
        vp = var / abs(a)
        rows_v.append([n, f(b, par=True), pct(b / vals[1]['vn']), f(a, par=True), f(var, par=True), pct(vp)])
    tab = tabla(['Partida', '2020', '% vertical 2020', '2019', 'Variación', '% variación'], rows_v, num_cols=(1, 2, 3, 4, 5))
    mb, mo_, mn = y[1]['ub'] / y[1]['vn'], y[1]['uo'] / y[1]['vn'], y[1]['un'] / y[1]['vn']
    vn_g = y[1]['vn'] / y[0]['vn'] - 1
    cv_g = o['cv'][1] / o['cv'][0] - 1
    po_g = y[1]['po'] / y[0]['po'] - 1
    uo_g = y[1]['uo'] / y[0]['uo'] - 1
    un_g = y[1]['un'] / y[0]['un'] - 1
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Con el estado de resultados de Organic SAC de 2019 y 2020, haga el ' + u('ve', 'análisis vertical') + ' de 2020 (base: ' + u('ve', 'ventas netas') + ') y el ' + u('mo', 'análisis horizontal') + ' 2019-2020 (año base: 2019).'),
        p('Vertical: cada partida de 2020 entre las ventas netas de 2020 (' + f(y[1]['vn'], sol=True) + '). Horizontal: (2020 − 2019) ÷ 2019 para cada partida. Las cifras de ventas netas y utilidades se arman sumando las líneas del ER del archivo.'),
        paso(2, 'Armar las utilidades de los dos años'),
        math('\\text{VN}_{2020}=%s-%s=%s\\qquad\\text{VN}_{2019}=%s-%s=%s' % (fx(o['vb'][1]), fx(-o['dev'][1]), fx(y[1]['vn']), fx(o['vb'][0]), fx(-o['dev'][0]), fx(y[0]['vn']))),
        p('Con el mismo orden se obtienen la utilidad bruta, operativa, antes de impuestos y neta de cada año (en la tabla).'),
        paso(3, 'Tabla de análisis vertical y horizontal'),
        tab,
        paso(4, 'Interpretar'),
        p('<b>Vertical 2020:</b> de cada sol vendido, el costo de ventas se lleva %s y los gastos operativos %s; quedan %s de utilidad operativa y %s de utilidad neta. Los márgenes son: bruto %s, operativo %s, neto %s.' % (pct(-o['cv'][1] / y[1]['vn']), pct(-y[1]['po'] / y[1]['vn']), pct(mo_), pct(mn), pct(mb), pct(mo_), pct(mn))),
        p('<b>Horizontal:</b> las ventas netas crecieron %s, más que el costo de ventas (%s) y mucho más que los gastos operativos (%s). Por eso la utilidad operativa creció %s y la neta %s: los gastos operativos son en buena parte fijos (alquiler, depreciación, amortización) y no crecen al ritmo de las ventas.' % (pct(vn_g), pct(cv_g), pct(po_g), pct(uo_g), pct(un_g))),
    ])
    out.append(ej('ra1', '1', 'Organic SAC: análisis vertical y horizontal del estado de resultados', 2, 'warnc', 't-ra-vertical t-ra-horizontal',
                  'Con el estado de resultados de Organic SAC (2019 y 2020, en soles) del archivo «Ejercicio 1 análisis de estados financieros», realice el análisis vertical de 2020 y el análisis horizontal 2019-2020. Ventas brutas: 1 800 000 y 2 911 300; devoluciones y rebajas: 72 000 y 90 425; costo de ventas: 654 900 y 1 070 588; total partidas operativas: (948 900) y (1 111 918); total partidas financieras: 14 600 y 11 101; impuesto a la renta: 40 946 y 191 593.65.',
                  sol, 'Margen bruto 2020: %s, operativo %s, neto %s. Ventas netas +%s; utilidad operativa +%s; utilidad neta +%s.' % (pct(mb), pct(mo_), pct(mn), pct(vn_g), pct(uo_g), pct(un_g)),
                  err='<b>Sin solucionario:</b> el archivo trae los estados y las hojas «análisis vertical» y «análisis horizontal» con los datos, pero sin los porcentajes. La solución es propia.'))

    # ---- ra2: tendencias
    yrs = [2016, 2017, 2018, 2019, 2020]
    ven = [89000, 95000, 124000, 145000, 190000]
    cvt = [57000, 63000, 75000, 85000, 21000]
    idx_v = [v / ven[0] * 100 for v in ven]
    idx_c = [v / cvt[0] * 100 for v in cvt]
    yoy_v = [None] + [ven[i] / ven[i - 1] - 1 for i in range(1, 5)]
    yoy_c = [None] + [cvt[i] / cvt[i - 1] - 1 for i in range(1, 5)]
    assert round(yoy_v[1], 2) == 0.07 and round(yoy_v[2], 2) == 0.31 and round(yoy_c[4], 2) == -0.75
    trows = [['Ventas'] + [f(v) for v in ven], ['Índice ventas (2016 = 100)'] + [f(v, 1) for v in idx_v], ['Variación anual ventas', '—'] + [pct(v) for v in yoy_v[1:]],
             ['Costo de ventas'] + [f(v) for v in cvt], ['Índice costo (2016 = 100)'] + [f(v, 1) for v in idx_c], ['Variación anual costo', '—'] + [pct(v) for v in yoy_c[1:]],
             ['Costo ÷ ventas'] + [pct(c / v) for c, v in zip(cvt, ven)]]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Haga el ' + u('mo', 'análisis de tendencias') + ' de las ' + u('ve', 'ventas') + ' y del ' + u('ma', 'costo de ventas') + ' de 2016 a 2020.'),
        p('Año base: 2016 (índice 100). Para cada año, índice = valor ÷ valor de 2016 × 100. La variación anual compara cada año con el anterior.'),
        paso(2, 'Índices y variaciones'),
        datos(['', '2016', '2017', '2018', '2019', '2020'], trows),
        paso(3, 'Interpretar'),
        p('Las ventas crecen todos los años: en 2020 son %s veces las de 2016 (índice %s). Hasta 2019 el costo crece más despacio que las ventas (índice %s frente a %s), así que el costo por cada sol vendido baja de %s a %s: buena señal.' % (f(ven[4] / ven[0], 2), f(idx_v[4], 1), f(idx_c[3], 1), f(idx_v[3], 1), pct(cvt[0] / ven[0]), pct(cvt[3] / ven[3]))),
        p('En 2020 el costo de ventas cae a %s (%s) mientras las ventas suben %s. Eso no es creíble en una empresa comercial: casi seguro es un error de digitación del dato (¿210 000?). En un examen, se dice que la cifra es atípica y que hay que revisarla antes de concluir.' % (f(cvt[4]), pct(yoy_c[4]), pct(yoy_v[4]))),
    ])
    out.append(ej('ra2', '2', 'Organic SAC: análisis de tendencias 2016-2020', 1, 'warnc', 't-ra-horizontal', 'Con las ventas (89 000, 95 000, 124 000, 145 000 y 190 000) y el costo de ventas (57 000, 63 000, 75 000, 85 000 y 21 000) de 2016 a 2020, realice el análisis de tendencias e interprete.',
                  sol, 'Índice de ventas 2020: %s; el costo baja de %s a %s de las ventas hasta 2019. El costo de 2020 (−75 %%) es un dato atípico.' % (f(idx_v[4], 1), pct(cvt[0] / ven[0]), pct(cvt[3] / ven[3])),
                  err='<b>Sin solucionario:</b> el archivo calcula solo las variaciones anuales (0.07, 0.31, 0.17, 0.31 en ventas; 0.11, 0.19, 0.13, −0.75 en costo) y no comenta el dato de 2020.'))

    # ---- ra3: ratios de Organic 2020
    e, e19 = ORG_ESF20, ORG_ESF19
    ac = e['ef'] + e['inv'] + e['cxc'] + e['prov'] + e['antp'] + e['merc'] + e['mtr'] + e['segcp']
    anc = e['mq'] + e['dmq'] + e['mu'] + e['dmu'] + e['marca'] + e['amo'] + e['seglp']
    pc = e['trib'] + e['sue'] + e['cxp'] + e['antc'] + e['pcp']
    pt = pc + e['plp']
    pn = e['cap'] + e['rl'] + e['ua']
    at = ac + anc
    assert ac == 1621925 and anc == 277325 and abs(pc - 333973.65) < 0.005 and abs(pn - 1445276.35) < 0.005 and at == 1899250 and abs(pt + pn - at) < 0.005
    lc = ac / pc
    acida = (e['ef'] + e['inv'] + e['cxc'] + e['prov']) / pc
    absl = (e['ef'] + e['inv']) / pc
    vn, un, cv = y[1]['vn'], y[1]['un'], -ORG['cv'][1]
    vcred = 0.6 * o['vb'][1]
    cxc_prom = ((e19['cxc'] + e19['prov']) + (e['cxc'] + e['prov'])) / 2
    rcxc = vcred / cxc_prom
    ccred = 587600
    cxp_prom = (e19['cxp'] + e['cxp']) / 2
    rcxp = ccred / cxp_prom
    inv_prom = ((e19['merc'] + e19['mtr']) + (e['merc'] + e['mtr'])) / 2
    rinv = cv / inv_prom
    rat = vn / at
    rows = [
        ['Liquidez corriente', '%s ÷ %s' % (f(ac), f(pc, 2)), r2(lc) + ' veces'],
        ['Liquidez ácida', '(%s + %s + %s) ÷ %s' % (f(e['ef']), f(e['inv']), f(e['cxc'] + e['prov']), f(pc, 2)), r2(acida) + ' veces'],
        ['Liquidez absoluta', '(%s + %s) ÷ %s' % (f(e['ef']), f(e['inv']), f(pc, 2)), r2(absl) + ' veces'],
        ['Margen bruto', '%s ÷ %s' % (f(y[1]['ub']), f(vn)), pct(y[1]['ub'] / vn)],
        ['Gastos operativos ÷ ventas netas', '%s ÷ %s' % (f(-y[1]['po']), f(vn)), pct(-y[1]['po'] / vn)],
        ['Margen neto', '%s ÷ %s' % (f(un, 2), f(vn)), pct(un / vn)],
        ['ROE (UN ÷ patrimonio)', '%s ÷ %s' % (f(un, 2), f(pn, 2)), pct(un / pn)],
        ['ROE específico (UN ÷ capital social)', '%s ÷ %s' % (f(un, 2), f(e['cap'])), pct(un / e['cap'])],
        ['ROA (UN ÷ activo total)', '%s ÷ %s' % (f(un, 2), f(at)), pct(un / at)],
        ['Patrimonio ÷ (pasivo + patrimonio)', '%s ÷ %s' % (f(pn, 2), f(at)), pct(pn / at)],
        ['Endeudamiento patrimonial', '%s ÷ %s' % (f(pt, 2), f(pn, 2)), r2(pt / pn) + ' veces'],
        ['Rotación de CxC', '%s ÷ %s' % (f(vcred), f(cxc_prom)), r2(rcxc) + ' veces → ' + f(360 / rcxc, 2) + ' días'],
        ['Rotación de CxP', '%s ÷ %s' % (f(ccred), f(cxp_prom)), r2(rcxp) + ' veces → ' + f(360 / rcxp, 2) + ' días'],
        ['Rotación de inventarios', '%s ÷ %s' % (f(cv), f(inv_prom)), r2(rinv) + ' veces → ' + f(360 / rinv, 2) + ' días'],
        ['Rotación de activos totales', '%s ÷ %s' % (f(vn), f(at)), r2(rat) + ' veces'],
    ]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Calcule los ratios de ' + u('az', 'liquidez') + ', ' + u('ma', 'rentabilidad') + ', ' + u('na', 'solvencia') + ' y ' + u('ve', 'gestión') + ' de Organic SAC para 2020. ' + u('ve', 'El 60 % de las ventas fueron al crédito') + '; ' + u('na', 'compras al crédito = S/ 587 600') + '.'),
        p('Ventas al crédito = 60 %% de las ventas brutas = %s. Para los promedios se usan los saldos de 2019 y 2020: CxC netas %s y %s; CxP %s y %s; inventarios (mercadería + mercadería en tránsito) %s y %s.' % (f(vcred, sol=True), f(e19['cxc'] + e19['prov']), f(e['cxc'] + e['prov']), f(e19['cxp']), f(e['cxp']), f(e19['merc'] + e19['mtr']), f(e['merc'] + e['mtr']))),
        paso(2, 'Totales del estado de situación financiera 2020'),
        p('Activo corriente %s; activo total %s; pasivo corriente %s; pasivo total %s; patrimonio %s. Comprobación: %s + %s = %s.' % (f(ac), f(at), f(pc, 2), f(pt, 2), f(pn, 2), f(pt, 2), f(pn, 2), f(at))),
        paso(3, 'Ratios'),
        datos(['Ratio', 'Cálculo', 'Resultado'], rows, num_cols=(2,)),
        paso(4, 'Interpretar'),
        p('<b>Liquidez:</b> muy holgada (corriente %s; incluso la absoluta, %s, supera 1): podría estar acumulando efectivo ocioso. <b>Rentabilidad:</b> margen neto de %s y ROE de %s. <b>Solvencia:</b> el %s del activo lo financian los dueños; el endeudamiento patrimonial es solo %s. <b>Gestión:</b> cobra en unos %s días pero paga en unos %s días: paga mucho antes de lo que cobra.' % (r2(lc), r2(absl), pct(un / vn), pct(un / pn), pct(pn / at), r2(pt / pn), f(360 / rcxc, 0), f(360 / rcxp, 0))),
    ])
    out.append(ej('ra3', '3', 'Organic SAC: ratios financieros 2020', 3, 'warnc', 't-ra-liquidez t-ra-gestion t-ra-solvencia t-ra-rentab',
                  'Con los estados financieros de Organic SAC (2019 y 2020) del mismo archivo, calcule los ratios de liquidez, rentabilidad (costo de ventas, margen bruto, gastos operativos, ROE y ROA), solvencia (patrimonio ÷ pasivo + patrimonio) y gestión (rotación de inventarios, de CxC, de CxP y de activos totales). El 60 % de las ventas fueron al crédito y las compras al crédito suman S/ 587 600.',
                  sol, 'Liquidez corriente %s, ácida %s, absoluta %s; margen neto %s; ROE %s; días de cobro %s, de pago %s y de inventario %s.' % (r2(lc), r2(acida), r2(absl), pct(un / vn), pct(un / pn), f(360 / rcxc, 2), f(360 / rcxp, 2), f(360 / rinv, 2)),
                  err='<b>Sin solucionario:</b> la hoja «ratios» del archivo solo trae las fórmulas. Ojo: ahí el ROE está definido como UN ÷ capital social, que en el formulario del curso es el <b>ROE específico</b>; aquí se calculan los dos.'))

    # ---- ra4: New York vs Los Angeles (semana 13, con solucionario)
    NY = dict(ef=604959, inv=150000, cxc=268533.4, prov=-10681.3, ac=1305055.1, pc=891244.67, pnc=143333, pn=1010800, cap=545500, un=368381.8, vn=3470732, ub=2057532, uo=526750.7, at=2045377.67, cv=1413200,
              vcred=2900000, cxc2=563500, ccred=1200000, cxp=330386, cxp2=500000, merc=285244, merc2=145200)
    LA = dict(ef=2291886, inv=35000, cxc=732578, prov=-172450, ac=2991194, pc=1063422, pnc=1354500, pn=875272, cap=299862, un=465928.86, vn=3704400, ub=2053080, uo=679280, at=3293194, cv=1651320,
              vcred=3500000, cxc2=321000, ccred=1500000, cxp=543000, cxp2=410000, merc=90680, merc2=300450)
    res = {}
    for n, d in (('NY', NY), ('LA', LA)):
        r = {}
        r['lc'] = d['ac'] / d['pc']; r['ac'] = (d['ef'] + d['inv'] + d['cxc'] + d['prov']) / d['pc']; r['ab'] = (d['ef'] + d['inv']) / d['pc']
        r['mb'] = d['ub'] / d['vn']; r['mo'] = d['uo'] / d['vn']; r['mn'] = d['un'] / d['vn']; r['roec'] = d['un'] / d['cap']; r['roe'] = d['un'] / d['pn']
        r['sol'] = d['pn'] / d['at']; r['end'] = (d['pc'] + d['pnc']) / d['pn']
        r['pcxc'] = (d['cxc'] + d['cxc2']) / 2; r['rcxc'] = d['vcred'] / r['pcxc']
        r['pcxp'] = (d['cxp'] + d['cxp2']) / 2; r['rcxp'] = d['ccred'] / r['pcxp']
        r['pinv'] = (d['merc'] + d['merc2']) / 2; r['rinv'] = d['cv'] / r['pinv']
        res[n] = r
    N, L = res['NY'], res['LA']
    # lo que coincide con el solucionario
    assert round(N['lc'], 2) == 1.46 and round(L['lc'], 2) == 2.81 and round(L['ac'], 2) == 2.71 and round(L['ab'], 2) == 2.19
    assert round(N['roec'], 2) == 0.68 and round(N['roe'], 2) == 0.36 and round(L['roe'], 2) == 0.53 and round(N['sol'], 2) == 0.49 and round(L['sol'], 2) == 0.27
    assert round(N['rcxc'], 2) == 6.97 and round(L['rcxc'], 2) == 6.64 and round(N['rcxp'], 2) == 2.89 and round(L['rcxp'], 2) == 3.15 and round(N['rinv'], 2) == 6.57 and round(L['rinv'], 2) == 8.44
    # errores del solucionario
    assert round(N['ac'], 2) == 1.14 and round(N['ab'], 2) == 0.85 and round(L['roec'], 2) == 1.55
    D = lambda r: f(360 / r, 2)
    rows = [
        ['Liquidez corriente', r2(N['lc']), r2(L['lc']), 'LA'],
        ['Liquidez ácida', r2(N['ac']), r2(L['ac']), 'LA'],
        ['Liquidez absoluta', r2(N['ab']), r2(L['ab']), 'LA'],
        ['Margen bruto', pct(N['mb']), pct(L['mb']), 'NY'],
        ['Margen operativo', pct(N['mo']), pct(L['mo']), 'LA'],
        ['Margen neto', pct(N['mn']), pct(L['mn']), 'LA'],
        ['ROE (UN ÷ patrimonio)', pct(N['roe']), pct(L['roe']), 'LA'],
        ['ROE específico (UN ÷ capital)', pct(N['roec']), pct(L['roec']), 'LA'],
        ['Patrimonio ÷ (pasivo + patrimonio)', pct(N['sol']), pct(L['sol']), 'NY'],
        ['Endeudamiento patrimonial', r2(N['end']), r2(L['end']), 'NY'],
        ['Rotación CxC (días)', '%s (%s d)' % (r2(N['rcxc']), D(N['rcxc'])), '%s (%s d)' % (r2(L['rcxc']), D(L['rcxc'])), 'NY'],
        ['Rotación CxP (días)', '%s (%s d)' % (r2(N['rcxp']), D(N['rcxp'])), '%s (%s d)' % (r2(L['rcxp']), D(L['rcxp'])), 'NY'],
        ['Rotación inventarios (días)', '%s (%s d)' % (r2(N['rinv']), D(N['rinv'])), '%s (%s d)' % (r2(L['rinv']), D(L['rinv'])), 'LA'],
    ]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Se comparan dos empresas, New York y Los Angeles. Preguntas: ¿cuál tiene mejor ' + u('az', 'liquidez') + '?, ¿mejores ratios de ' + u('ma', 'rentabilidad') + '?, ¿mejor ' + u('na', 'solvencia') + '?, ¿mejor ' + u('ve', 'gestión') + '? Datos adicionales: ventas y compras al crédito, y el otro saldo de CxC, CxP y mercadería para los promedios.'),
        p('Datos de New York: AC %s, PC %s, efectivo %s, inversiones CP %s, CxC %s, estimación (%s); ventas netas %s, UN %s, patrimonio %s, capital %s. Datos de Los Angeles: AC %s, PC %s, efectivo %s, inversiones CP %s, CxC %s, estimación (%s); ventas netas %s, UN %s, patrimonio %s, capital %s.' % (
            f(NY['ac'], 2), f(NY['pc'], 2), f(NY['ef']), f(NY['inv']), f(NY['cxc'], 2), f(-NY['prov'], 2), f(NY['vn']), f(NY['un'], 2), f(NY['pn']), f(NY['cap']),
            f(LA['ac']), f(LA['pc']), f(LA['ef']), f(LA['inv']), f(LA['cxc']), f(-LA['prov']), f(LA['vn']), f(LA['un'], 2), f(LA['pn']), f(LA['cap']))),
        paso(2, 'Liquidez ácida y absoluta de New York (donde falla el solucionario)'),
        math('\\text{Ácida}_{NY}=\\dfrac{%s+%s+(%s-%s)}{%s}=\\dfrac{%s}{%s}=\\am{%s}' % (fx(NY['ef']), fx(NY['inv']), fx(NY['cxc'], 2), fx(-NY['prov'], 2), fx(NY['pc'], 2), fx(NY['ef'] + NY['inv'] + NY['cxc'] + NY['prov'], 2), fx(NY['pc'], 2), r2(N['ac']))),
        math('\\text{Absoluta}_{NY}=\\dfrac{%s+%s}{%s}=\\am{%s}' % (fx(NY['ef']), fx(NY['inv']), fx(NY['pc'], 2), r2(N['ab']))),
        paso(3, 'Todos los ratios'),
        datos(['Ratio', 'New York', 'Los Angeles', 'Mejor'], rows, num_cols=(1, 2)),
        paso(4, 'Interpretar'),
        p('<b>Liquidez:</b> Los Angeles, con las tres liquideces mayores (su absoluta, %s, ya cubre dos veces el pasivo corriente). <b>Rentabilidad:</b> Los Angeles tiene mejor margen operativo, neto y ROE; New York solo gana en margen bruto. <b>Solvencia:</b> New York, porque los dueños financian el %s de sus activos frente al %s de Los Angeles. <b>Gestión:</b> New York cobra más rápido (%s frente a %s días) y además paga más tarde (%s frente a %s días); Los Angeles rota mejor su inventario (%s frente a %s días).' % (
            r2(L['ab']), pct(N['sol']), pct(L['sol']), D(N['rcxc']), D(L['rcxc']), D(N['rcxp']), D(L['rcxp']), D(L['rinv']), D(N['rinv']))),
    ])
    out.append(ej('ra4', '4', 'New York y Los Angeles: ¿cuál es mejor?', 3, 'bad', 't-ra-liquidez t-ra-rentab t-ra-solvencia t-ra-gestion t-ra-interpretar',
                  'Archivo «pregunta de análisis de EF» (semana 13). Con el estado de situación financiera, el estado de resultados y los datos adicionales de New York y Los Angeles, responda: ¿qué empresa presenta mejor liquidez?, ¿cuál tiene mejores ratios de rentabilidad?, ¿cuál presenta mejores ratios de solvencia?, ¿quién tiene mejores ratios de gestión? Justifique con los ratios.',
                  sol, 'Liquidez y rentabilidad: Los Angeles. Solvencia: New York. Gestión: New York cobra antes y paga después; Los Angeles rota más rápido su inventario.',
                  err='<b>En el solucionario:</b> la liquidez ácida de New York aparece como 0.78 y la absoluta como 0.58; con el formulario son %s y %s. El ROE específico de Los Angeles aparece como 0.85; es %s ÷ %s = %s. Las conclusiones no cambian.' % (r2(N['ac']), r2(N['ab']), f(LA['un'], 2), f(LA['cap']), r2(L['roec']))))
    return '\n'.join(out)


# ---------------------------------------------------------------- interactivo
def interactivo():
    out = [legend(NOTE)]
    out.append('  <div class="box"><h3>Para explorar</h3><p>Mueve los deslizadores y mira cómo cambian los ratios y su interpretación. Puedes probar cuanto quieras; aquí nada se califica.</p></div>')
    out.append(iw('ra-liquidez', 'az', '1. Las tres liquideces, en bloques', 'Cambia el efectivo, las cuentas por cobrar, los inventarios y el pasivo corriente. Cada liquidez suma un bloque más del activo corriente y lo divide entre el mismo pasivo corriente.'))
    out.append(iw('ra-dupont', 'mo', '2. Dupont: las tres palancas del ROE', 'El ROE es margen neto × rotación de activos × multiplicador de patrimonio. Sube una palanca y baja otra: el ROE solo se mantiene si el producto se mantiene.'))
    out.append(iw('ra-dias', 've', '3. Días de cobro y de pago', 'Cambia las ventas al crédito, las compras al crédito y los saldos de cuentas por cobrar y por pagar. Si la empresa cobra después de pagar, necesita financiar la diferencia.'))
    out.append(iw('ra-quiz', '', '4. Práctica: calcula e interpreta', 'Cada vez salen datos nuevos de una empresa. Elige el resultado correcto; después de responder verás el cálculo y qué significa.'))
    return '\n'.join(out)


def panels():
    try:
        import ratios_ex
        ejemplos = ratios_ex.ejemplos()
    except ModuleNotFoundError:
        ejemplos = legend(NOTE) + '\n  <div class="box"><p>Esta sección se está preparando.</p></div>'
    try:
        import ratios_sl
        sols = ratios_sl.solucionarios()
    except ModuleNotFoundError:
        sols = legend(NOTE) + '\n  <div class="box"><p>Esta sección se está preparando.</p></div>'
    return {'teoria': teoria(), 'ejercicios': ejercicios(), 'ejemplos': ejemplos, 'solucionarios': sols, 'interactivo': interactivo()}
