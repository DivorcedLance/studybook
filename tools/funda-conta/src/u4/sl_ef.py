"""Unidad 4 · Solucionarios: preguntas de exámenes finales sobre ajustes, balance constructivo y cierre.

Expone AJ, BK y CI (cadenas HTML) para build.py. Todos los finales del material (2026-1, 2026-0, 2025-1, 2025-0,
2024-1, 2024-0, 2023-2) son de opción múltiple: cada artículo resuelve una pregunta (o dos cortas) armando el
asiento o el cálculo y luego descarta las alternativas. No hay finales 2025-2 ni 2024-2 en el material.
"""
import re

from lib import *

__all__ = ['AJ', 'BK', 'CI']

SRC = 'sl'


def alts(items):
    """Alternativas a), b), c)... del enunciado."""
    return '<p>' + '<br>'.join('%s) %s' % ('abcdefgh'[i], t) for i, t in enumerate(items)) + '</p>'


def cta_t(nom, cls, debe, haber, sd='', sa=''):
    """Cuenta T. debe/haber: listas de (etiqueta, monto)."""
    def lado(xs):
        return ''.join('<span>%s%s</span>' % ('<small>%s</small>' % k if k else '', fmt(v)) for k, v in xs)
    return ('<div class="cta-t"><div class="t-nom %s">%s</div><div class="t-dh"><span>Debe</span><span>Haber</span></div>'
            '<div class="t-cuerpo"><div class="t-d">%s</div><div class="t-h">%s</div></div>'
            '<div class="t-saldo"><span>%s</span><span>%s</span></div></div>') % (
        cls, nom, lado(debe), lado(haber), fmt(sd) if sd else '', fmt(sa) if sa else '')


def ctas(*ts):
    return '<div class="ctas-t">%s</div>' % ''.join(ts)


def nb(t):
    """Espacio duro en «S/ 1 000» y entre grupos de miles escritos a mano."""
    t = t.replace('S/ ', 'S/' + NB)
    return re.sub(r'(?<=\d) (?=\d{3}(?!\d))', NB, t)


def descarte(rows):
    """Tabla de descarte de alternativas: (letra, veredicto, por qué)."""
    return tabla(['Alternativa', '¿Correcta?', 'Por qué'], [[a, b, nb(c)] for a, b, c in rows], num_cols=[], sticky=False)


_calc, _nota, _art = calc, nota, art


def fig(t):
    """Cifras del enunciado con el formato del curso: «S/ 36,000» -> «S/&nbsp;36&nbsp;000»."""
    t = re.sub(r'(?<=\d)[.,](?=\d{3}(?!\d))', NB, t)
    return t.replace('S/ ', 'S/' + NB).replace('S/.', 'S/' + NB)


def art(*a, **k):
    k['enun'] = fig(k['enun'])
    return _art(*a, **k)


def nota(h):
    return _nota(nb(h))




def calc(rows, caption=None):
    return _calc([(nb(r[0]),) + tuple(r[1:]) for r in rows], caption)


SI, NO = '<b>Sí</b>', 'No'

# =====================================================================================================  AJUSTES
AJ = ''

AJ += group('grp-ajustes-ef261', 'Exámenes finales 2026-1',
            'Examen final 2026-1: 16 preguntas de opción múltiple de 1.25 puntos (−0.25 por respuesta incorrecta). '
            'La versión final del examen trae la alternativa correcta resaltada; el desarrollo es nuestro.')

AJ += art('sl-aj-60', '60', 'Un gasto acumulado que no se registró', 1, kind=SRC, chip='EF 2026-1 · Preg. 10',
          teo='t-aj-acum',
          enun='<p>Si al cierre del ejercicio contable se omite por completo registrar el ajuste de un gasto acumulado '
               'por pagar (como los servicios públicos consumidos, pero no facturados todavía), ¿cuál es el impacto '
               'neto en los estados financieros del periodo?</p>' + alts([
                   'Los activos se muestran sobreestimados y los pasivos sobreestimados.',
                   'Los pasivos se muestran subestimados y la utilidad neta se muestra sobreestimada.',
                   'No produce ningún impacto porque el balance general permanece cuadrado.',
                   'Los pasivos se muestran sobreestimados y el patrimonio neto subestimado.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Se omite el ajuste de un <span class="u u-ma">gasto acumulado</span> <span class="u u-na">por pagar</span>: '
                   'servicios que la empresa <span class="u u-ma">ya consumió</span> en el año, pero que todavía '
                   '<span class="u u-na">no le facturaron ni pagó</span>.') +
              paso(2, 'El asiento que faltó') +
              '<p>Por devengado, el consumo de diciembre es gasto de este año aunque se pague el próximo. El ajuste '
              'carga un gasto y abona un pasivo. Con un monto de ejemplo de S/&nbsp;1&nbsp;000:</p>' +
              asiento([('1', [('Gasto por servicios públicos', 'Gas', 1000, 0),
                              ('Servicios públicos por pagar', 'Pas', 0, 1000)],
                        'Por los servicios consumidos en diciembre y no facturados (monto de ejemplo).')]) +
              paso(3, 'Qué pasa si no se registra') +
              tabla(['Partida', 'Efecto de omitir el ajuste'], [
                  ['Gastos', 'Quedan más bajos de lo real (subestimados).'],
                  ['Utilidad neta', 'Queda más alta de lo real (<b>sobreestimada</b>): faltó restar el gasto.'],
                  ['Pasivo', 'Falta la deuda por el servicio (<b>subestimado</b>).'],
                  ['Patrimonio', 'Sobreestimado, porque la utilidad del año pasa a resultados acumulados.'],
                  ['Activo', 'No cambia: el ajuste no toca ninguna cuenta de activo.']], num_cols=[], sticky=False) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'El activo no se afecta, y el pasivo queda por debajo, no por encima.'),
                        ('b', SI, 'Falta el pasivo y falta el gasto: pasivo subestimado y utilidad sobreestimada.'),
                        ('c', NO, 'Que el balance cuadre no significa que esté bien: faltan S/ 1 000 en el pasivo '
                                  'y sobran S/ 1 000 en el patrimonio.'),
                        ('d', NO, 'Es al revés: pasivo subestimado y patrimonio sobreestimado.')]) +
              nota('Trampa de examen: un ajuste omitido no descuadra el balance (falta el mismo monto en el debe y en el '
                   'haber), pero deja mal dos estados a la vez. Gasto acumulado omitido → pasivo abajo y utilidad arriba.'),
          resp='b) Los pasivos se muestran subestimados y la utilidad neta, sobreestimada.')

# ---------------------------------------------------------------- 2026-0
AJ += group('grp-ajustes-ef260', 'Exámenes finales 2026-0',
            'Examen final del verano 2026-0: 16 preguntas de opción múltiple de 1.25 puntos, sin puntos en contra. '
            'El solucionario oficial marca la alternativa y trae un Excel con los cálculos.')

II, CO, FL, DC, DPP, IF = 20000, 100000, 1000, 3000, 2000, 28000
DISP = II + CO + FL - DC - DPP
CV = DISP - IF
assert (DISP, CV) == (116000, 88000)
AJ += art('sl-aj-61', '61', 'Costo de ventas entre cuentas que no entran', 2, kind=SRC, chip='EF 2026-0 · Preg. 9',
          teo='t-aj-cv',
          enun='<p>Se tienen las siguientes cuentas de la empresa Marquis S.A.C.:</p>' +
               tabla(['Cuenta', 'Saldo (S/)'], [
                   ['Descuento por pronto pago recibido', 2000], ['Compras', 100000],
                   ['Devoluciones y rebajas sobre ventas', 8000], ['Ventas diferidas', 40000],
                   ['Inventario inicial de mercadería', 20000], ['Seguros por incendio del local', 4000],
                   ['Fletes sobre compras', 1000], ['Inventario final de mercadería', 28000],
                   ['Devoluciones y rebajas sobre compras', 3000], ['Descuento por pronto pago otorgado', 5000]]) +
               '<p>Respecto a la cifra del costo de ventas, marque la alternativa correcta:</p>' + alts([
                   'El costo de ventas es S/ 116,000.', 'El costo de ventas es S/ 118,000.',
                   'El costo de ventas es S/ 88,000.', 'El costo de ventas es S/ 90,000.', 'Ninguna de las anteriores.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Entran al costo de ventas solo las cuentas de la mercadería que se compró: '
                   '<span class="u u-az">inventario inicial</span> y <span class="u u-az">final de mercadería</span>, '
                   'compras, fletes sobre compras, devoluciones y rebajas sobre compras y el descuento por pronto pago '
                   '<b>recibido</b>. Las demás son distractores: <span class="u u-ve">devoluciones y rebajas sobre ventas</span> '
                   'y el descuento <b>otorgado</b> restan de las ventas, las <span class="u u-na">ventas diferidas</span> son un '
                   'pasivo y el <span class="u u-ma">seguro del local</span> es un gasto operativo.') +
              paso(2, 'Calcular el costo de ventas') +
              '<p>CV = II + Compras + Fletes − Devoluciones s/compras − Descuentos obtenidos − IF.</p>' +
              calc([('Inventario inicial de mercadería', II), ('+ Compras', CO), ('+ Fletes sobre compras', FL),
                    ('− Devoluciones y rebajas sobre compras', DC), ('− Descuento por pronto pago recibido', DPP),
                    ('= Mercadería disponible para la venta', DISP, 'sub'), ('− Inventario final de mercadería', IF),
                    ('= Costo de ventas', CV, 'tot')]) +
              paso(3, 'El asiento de ajuste del costo de ventas') +
              '<p>Con sistema periódico, el ajuste deja en cero las cuentas CCV y mueve Mercadería del saldo inicial '
              '(S/&nbsp;20&nbsp;000) al final (S/&nbsp;28&nbsp;000): sube S/&nbsp;8&nbsp;000, así que Mercadería va al debe.</p>' +
              asiento([('1', [('Costo de ventas', 'Gas', CV, 0),
                              ('Devoluciones y rebajas sobre compras', 'CCV', DC, 0),
                              ('Descuento por pronto pago obtenido', 'CCV', DPP, 0),
                              ('Mercadería', 'Act', IF - II, 0),
                              ('Compras', 'CCV', 0, CO),
                              ('Fletes sobre compras', 'CCV', 0, FL)],
                        'Por el costo de ventas del año y la actualización del inventario de mercadería.')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'S/ 116 000 es la mercadería disponible: falta restar el inventario final.'),
                        ('b', NO, 'S/ 118 000 suma el descuento recibido en vez de restarlo y no resta el inventario final.'),
                        ('c', SI, 'S/ 88 000.'),
                        ('d', NO, 'S/ 90 000 olvida restar el descuento por pronto pago recibido.'),
                        ('e', NO, 'La c es correcta.')]),
          resp='c) S/&nbsp;88&nbsp;000.')

# ---------------------------------------------------------------- 2025-0
AJ += group('grp-ajustes-ef250', 'Exámenes finales 2025-0',
            'Examen final 2025-0: 16 preguntas de opción múltiple de 1 o 1.5 puntos, sin puntos en contra. El solucionario '
            'es una hoja con la clave y el puntaje de cada pregunta.')

ED, TASA = 980000, 0.05
DEPA = ED * TASA
DEP24 = DEPA * 9 / 12
DEPAC = DEPA * 9 / 12 + DEPA + DEP24
VNL = ED - DEPAC
PR, TI = 250000, 0.01
INT = PR * TI * 11
assert (DEPA, DEP24, DEPAC, VNL, 893000 - VNL, INT) == (49000, 36750, 122500, 857500, 35500, 27500)
AJ += art('sl-aj-62', '62', 'Depreciación e intereses del año que no se registraron', 2, kind=SRC,
          chip='EF 2025-0 · Preg. 15 y 16', teo='t-aj-dep t-aj-acum t-aj-err',
          enun='<p><b>Pregunta 15 (1.5 puntos).</b> El 1.10.2024, El Mago S.A.C. vende un edificio por S/ 893,000 al '
               'crédito. Dicho activo fue adquirido el 01.04.2022 a un costo de S/ 980,000, el mismo que ha sido depreciado '
               'con una tasa anual de 5 %. Se sabe que la empresa no ha registrado la depreciación del edificio por el periodo '
               '2024. ¿Cuál sería el asiento de ajuste?</p>' +
               alts(['Cargar Gasto por depreciación de edificio y Abonar Depreciación acumulada de edificio por S/49,000',
                     'Debitar Gasto por depreciación de edificio y Abonar Depreciación acumulada de edificio por S/40,833',
                     'Debitar Resultados Acumulados y Cargar Depreciación acumulada de edificio por S/40,833',
                     'Debitar Gasto por depreciación de edificio y Acreditar Depreciación acumulada de edificio por S/36,750']) +
               '<p><b>Pregunta 16 (1.5 puntos).</b> Por no contar con liquidez suficiente, la empresa Chihuan S.A.C. buscó un '
               'financiamiento a corto plazo con una caja rural por S/ 250,000, pagadero dentro de 12 meses junto con los '
               'intereses. El dinero fue desembolsado el 1 de febrero de 2024 y la tasa de interés es de 1 % mensual. Ha '
               'llegado el cierre del periodo 2024 y no se ha efectuado registro de los intereses porque aún no se pagan a la '
               'fecha. ¿Cuál sería la afirmación correcta?</p>' +
               alts(['No se debe registrar el gasto por intereses porque aún no se pagan a la fecha del cierre 2024.',
                     'Debitar Gasto por intereses y Abonar Efectivo por S/30,000.',
                     'Cargar Gasto por intereses y Acreditar Intereses por pagar por S/27,500',
                     'Debitar Gasto por intereses y Abonar Intereses por pagar por S/30,000.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Pregunta 15: falta la <span class="u u-ma">depreciación de 2024</span> de un '
                   '<span class="u u-az">edificio</span> que se vendió el 1 de octubre; solo corre hasta la venta (enero a '
                   'setiembre). Es del <b>mismo año</b>, así que va a gasto, no a resultados acumulados. Pregunta 16: los '
                   '<span class="u u-ma">intereses</span> del préstamo se devengan cada mes aunque se paguen al final: hay que '
                   'reconocer el gasto y el <span class="u u-na">interés por pagar</span>.') +
              paso(2, 'Pregunta 15: la depreciación de enero a setiembre de 2024') +
              calc([('Depreciación anual: 980 000 × 5 %', DEPA), ('Meses de 2024 hasta la venta (enero a setiembre)', '9'),
                    ('Depreciación 2024: 49 000 × 9/12', DEP24, 'tot')]) +
              asiento([('1', [('Gasto por depreciación de edificio', 'Gas', DEP24, 0),
                              ('Depreciación acumulada de edificio', 'Act-', 0, DEP24)],
                        'Por la depreciación del edificio de enero a setiembre de 2024 (9 meses).')]) +
              descarte([('a', NO, 'S/ 49 000 es un año completo; el edificio se vendió el 1 de octubre.'),
                        ('b', NO, 'S/ 40 833 son 10 meses: cuenta octubre, cuando el edificio ya no era de la empresa.'),
                        ('c', NO, 'Resultados acumulados es para errores de años anteriores; esta depreciación es de 2024.'),
                        ('d', SI, 'S/ 36 750 = 49 000 × 9/12, a gasto del año.')]) +
              nota('Con este ajuste la depreciación acumulada a la venta es 36 750 (abril a diciembre de 2022) + 49 000 (2023) + '
                   '36 750 (2024) = S/&nbsp;122&nbsp;500; el valor en libros, S/&nbsp;857&nbsp;500, y la venta en '
                   'S/&nbsp;893&nbsp;000 deja una ganancia de S/&nbsp;35&nbsp;500.') +
              paso(3, 'Pregunta 16: intereses de febrero a diciembre') +
              calc([('Interés mensual: 250 000 × 1 %', PR * TI), ('Meses transcurridos en 2024 (febrero a diciembre)', '11'),
                    ('Intereses devengados al 31/12/24: 2 500 × 11', INT, 'tot')]) +
              asiento([('2', [('Gasto por intereses', 'Gas', INT, 0), ('Intereses por pagar', 'Pas', 0, INT)],
                        'Por los intereses devengados de febrero a diciembre de 2024 (11 meses), aún no pagados.')]) +
              descarte([('a', NO, 'Por devengado, el gasto se reconoce aunque no se haya pagado.'),
                        ('b', NO, 'No se pagó: no sale efectivo; y además cuenta 12 meses.'),
                        ('c', SI, 'S/ 27 500 de gasto contra Intereses por pagar.'),
                        ('d', NO, 'S/ 30 000 son 12 meses; en 2024 solo pasaron 11.')]),
          resp='Pregunta 15: d) Gasto por depreciación / Depreciación acumulada S/&nbsp;36&nbsp;750. '
               'Pregunta 16: c) Gasto por intereses / Intereses por pagar S/&nbsp;27&nbsp;500.')

# ---------------------------------------------------------------- 2024-1
AJ += group('grp-ajustes-ef241', 'Exámenes finales 2024-1',
            'Examen final 2024-1: 20 preguntas de opción múltiple de 1 punto, sin puntos en contra. El solucionario es '
            'un Excel con los asientos y la alternativa resaltada.')

AJ += art('sl-aj-63', '63', 'Alquiler pagado por adelantado registrado en una cuenta equivocada', 2, kind=SRC,
          chip='EF 2024-1 · Preg. 1', teo='t-aj-err t-aj-dif',
          enun='<p>Al 31/12/23 se verificó que el alquiler de la oficina pagado el 31 de marzo de 2023 por 36 meses se '
               'registró así:</p><ul><li>Cargo a la cuenta anticipo de clientes por S/ 36,000 y abono a efectivo por la '
               'misma cifra.</li></ul><p>El ajuste correspondiente al 31/12/23 es el siguiente. Marque la respuesta correcta:</p>' +
               alts(['Cargo: Gasto por alquileres por S/10,000 y abono a Alquileres pagados por adelantado por S/ 10.000',
                     'Cargo: Alquileres pagados por adelantado por S/ 26,000 y gastos de alquileres S/10,000. Abono: '
                     'Anticipo de clientes por S/36,000.',
                     'Cargo: Alquileres pagados por adelantado por S/ 27,000 y gastos de alquileres S/9,000. Abono: '
                     'Anticipo de clientes por S/36,000.',
                     'Cargo: Gasto por alquileres por S/9,000 y abono: Alquileres pagados por adelantado por S/9,000.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('La empresa <b>pagó</b> por adelantado 36 meses de alquiler: es un '
                   '<span class="u u-az">alquiler pagado por adelantado</span> (activo). Pero el contador lo cargó a '
                   '<span class="u u-na">anticipo de clientes</span>, que es un pasivo (dinero que nos adelantan los '
                   'clientes). Hay que sacar ese cargo del pasivo y repartir los S/&nbsp;36&nbsp;000 entre el '
                   '<span class="u u-ma">gasto del año</span> y lo que sigue pagado por adelantado.') +
              paso(2, 'Meses devengados') +
              calc([('Alquiler mensual: 36 000 / 36', 1000), ('Meses consumidos en 2023 (abril a diciembre)', '9'),
                    ('Gasto por alquileres 2023: 9 × 1 000', 9000, 'sub'),
                    ('Meses por consumir (36 − 9)', '27'),
                    ('Alquiler pagado por adelantado al 31/12/23: 27 × 1 000', 27000, 'tot')]) +
              '<p>Se pagó el 31 de marzo, así que el primer mes de uso es abril.</p>' +
              paso(3, 'El ajuste') +
              '<p>El asiento original dejó Anticipo de clientes con un cargo de S/&nbsp;36&nbsp;000; para anularlo se abona '
              'por el mismo monto. El efectivo sí salió, así que no se toca.</p>' +
              asiento([('1', [('Alquileres pagados por adelantado', 'Act', 27000, 0),
                              ('Gasto por alquileres', 'Gas', 9000, 0),
                              ('Anticipo de clientes', 'Pas', 0, 36000)],
                        'Por la corrección del pago del alquiler y el devengado de abril a diciembre de 2023 (9 meses).')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'Cuenta 10 meses y deja el cargo equivocado en Anticipo de clientes.'),
                        ('b', NO, 'Cuenta 10 meses (sería correcta si el pago hubiera sido el 1 de marzo).'),
                        ('c', SI, '9 meses de gasto y 27 meses por adelantado; anula el cargo a Anticipo de clientes.'),
                        ('d', NO, 'Parte de que el pago ya estaba en Alquileres pagados por adelantado, y no es así.')]) +
              nota('El mismo caso salió en el EF 2024-0 · Preg. 2 (1.5 puntos), pero pagado el <b>1 de marzo</b>: ahí cuentan '
                   '10 meses (marzo a diciembre) y la respuesta fue cargo a Alquileres pagados por adelantado S/&nbsp;26&nbsp;000 '
                   'y Gasto por alquileres S/&nbsp;10&nbsp;000, abono a Anticipo de clientes S/&nbsp;36&nbsp;000. Lee bien la fecha.'),
          resp='c) Alquileres pagados por adelantado S/&nbsp;27&nbsp;000 y Gasto por alquileres S/&nbsp;9&nbsp;000 al debe; '
               'Anticipo de clientes S/&nbsp;36&nbsp;000 al haber.')

AJ += art('sl-aj-64', '64', 'Devolución de un cliente mal registrada', 2, kind=SRC, chip='EF 2024-1 · Preg. 2',
          teo='t-aj-err',
          enun='<p>El contador de XYZ S.A.C. registró la devolución de mercadería por S/22,800 de un cliente de la siguiente '
               'manera:</p><ul><li>Cargo a mercadería y abono a efectivo por S/22,800 respectivamente.</li></ul>'
               '<p>La operación de venta se realizó al contado por S/ 22,800. Se sabe que XYZ S.A.C. usa el sistema periódico '
               'de registro y que no devolvió el efectivo al cliente. Marque la respuesta correcta:</p>' +
               alts(['El ajuste a realizar implica un cargo a efectivo por S/22,800, cargo a devoluciones y rebajas sobre '
                     'ventas por S/22,800. Lo anterior con un registro en el abono a mercadería por S/ 22,800 y un registro '
                     'en el abono a anticipo de clientes por S/ 22,800.',
                     'No hay necesidad de hacer ningún ajuste.',
                     'El ajuste a realizar implica: Cargo a Devoluciones y rebajas sobre compras y abono a efectivo por '
                     'S/22,800 respectivamente.',
                     'El ajuste a realizar implica: Cargo a efectivo y abono a devoluciones y rebajas sobre ventas por '
                     'S/22,800 respectivamente.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Un cliente devolvió mercadería por S/&nbsp;22&nbsp;800. Con <b>sistema periódico</b> la mercadería devuelta '
                   'no se carga a <span class="u u-az">Mercadería</span> (se verá en el inventario final). Además, '
                   '<b>no se devolvió el efectivo</b>: el <span class="u u-az">efectivo</span> no salió, y la empresa queda '
                   'debiéndole al cliente (<span class="u u-na">anticipo de clientes</span>). La devolución reduce las ventas: '
                   '<span class="u u-ve">devoluciones y rebajas sobre ventas</span>.') +
              paso(2, 'Anular el asiento equivocado') +
              '<p>Se hace el asiento inverso: el efectivo vuelve a su saldo y la mercadería se quita.</p>' +
              asiento([('1', [('Efectivo', 'Act', 22800, 0), ('Mercadería', 'Act', 0, 22800)],
                        'Por la anulación del registro equivocado de la devolución.')]) +
              paso(3, 'Registrar bien la devolución') +
              asiento([('2', [('Devoluciones y rebajas sobre ventas', 'Ing-', 22800, 0),
                              ('Anticipo de clientes', 'Pas', 0, 22800)],
                        'Por la devolución de mercadería; el importe queda a favor del cliente.')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', SI, 'Junta los dos asientos: cargo a Efectivo y a Devoluciones sobre ventas; abono a Mercadería '
                                  'y a Anticipo de clientes, S/ 22 800 cada uno.'),
                        ('b', NO, 'El registro tiene dos errores: tocó Mercadería (periódico) y bajó un efectivo que no salió.'),
                        ('c', NO, 'Devoluciones sobre <b>compras</b> es cuando nosotros devolvemos al proveedor.'),
                        ('d', NO, 'Una devolución de ventas se carga a Devoluciones y rebajas sobre ventas, no se abona.')]),
          resp='a) Efectivo y Devoluciones y rebajas sobre ventas al debe; Mercadería y Anticipo de clientes al haber '
               '(S/&nbsp;22&nbsp;800 cada uno).')

# =====================================================================================================  BALANCE CONSTRUCTIVO
BK = ''

BK += group('grp-constructivo-ef260', 'Exámenes finales 2026-0',
            'Examen final del verano 2026-0: 16 preguntas de opción múltiple de 1.25 puntos, sin puntos en contra.')

UN8, CAP8, RL8 = 4300000, 2600000, 100000
R10 = UN8 * 0.10
TOPE8 = CAP8 * 0.20
INC8 = min(R10, TOPE8 - RL8)
assert (R10, TOPE8, INC8) == (430000, 520000, 420000)
BK += art('sl-bk-60', '60', 'Reserva legal que llega al tope', 2, kind=SRC, chip='EF 2026-0 · Preg. 8', teo='t-bk-res',
          enun='<p>La empresa ABC S.A.C. tiene los siguientes datos:</p>' +
               tabla(['Dato', 'S/'], [['Saldo al 31/12/25: Capital social', CAP8],
                                      ['Saldo al 1/12/25 (sic; se entiende el saldo inicial): Reserva legal', RL8],
                                      ['Utilidad neta del año 2025', UN8]]) +
               '<p>Respecto al incremento de la reserva legal, marque la alternativa correcta:</p>' +
               alts(['No es necesario aumentar la reserva legal.', 'Se debe aumentar la reserva legal en S/420,000.',
                     'Se debe aumentar la reserva legal en S/ 430.000.', 'Se debe aumentar la reserva legal en S/ 520,000.',
                     'Se precisan más datos.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('La <span class="u u-mo">reserva legal</span> se forma con el 10 % de la '
                   '<span class="u u-mo">utilidad neta</span>, hasta llegar al 20 % del '
                   '<span class="u u-mo">capital social</span>. Ya hay S/&nbsp;100&nbsp;000 constituidos.') +
              paso(2, 'Comparar el 10 % con lo que falta para el tope') +
              calc([('10 % de la utilidad neta: 0.10 × 4 300 000', R10),
                    ('Tope: 20 % del capital: 0.20 × 2 600 000', TOPE8),
                    ('− Reserva ya constituida', RL8),
                    ('Lo que falta para el tope', TOPE8 - RL8, 'sub'),
                    ('Aumento de la reserva: el menor entre 430 000 y 420 000', INC8, 'tot'),
                    ('Reserva legal final: 100 000 + 420 000', RL8 + INC8)]) +
              paso(3, 'El asiento') +
              asiento([('1', [('Resultados acumulados', 'Pn', INC8, 0), ('Reserva legal', 'Pn', 0, INC8)],
                        'Por la reserva legal del ejercicio, hasta completar el 20 % del capital.')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'Todavía no llega al tope: le faltan S/ 420 000.'),
                        ('b', SI, 'El 10 % (S/ 430 000) supera lo que falta para el tope; solo se aumenta S/ 420 000.'),
                        ('c', NO, 'S/ 430 000 dejaría la reserva en S/ 530 000, por encima del tope de S/ 520 000.'),
                        ('d', NO, 'S/ 520 000 es el saldo final que puede tener la reserva, no el aumento.'),
                        ('e', NO, 'Con capital, reserva previa y utilidad neta basta.')]) +
              nota('El tope compara el <b>saldo final</b> de la reserva con el 20 % del capital. Siempre resta lo que ya está '
                   'constituido antes de comparar.'),
          resp='b) Se aumenta la reserva legal en S/&nbsp;420&nbsp;000 (queda en S/&nbsp;520&nbsp;000).')

BK += group('grp-constructivo-ef232', 'Exámenes finales 2023-2',
            'Examen final 2023-2: 16 preguntas de opción múltiple de 1.25 puntos, sin puntos en contra. El solucionario '
            'es un Excel con la clave y algunos cálculos.')

BK += art('sl-bk-61', '61', 'Qué va en cada columna del balance constructivo', 1, kind=SRC,
          chip='EF 2023-2 · Preg. 1 y 3', teo='t-bk-dist t-bk-ir t-bk-res',
          enun='<p><b>Pregunta 1.</b> Respecto a la elaboración del balance constructivo, marque el enunciado correcto:</p>' +
               alts(['La cuenta Fletes sobre compras siempre debe mostrar un saldo ajustado.',
                     'El registro del impuesto a la renta calculado implica un abono a la cuenta Dividendos por pagar.',
                     'En la elaboración del Balance constructivo la cuenta Capital social puede ser debitada por la '
                     'reinversión de utilidades.',
                     'En la elaboración del Balance constructivo la cuenta Capital social debe ser abonada en la columna de '
                     'ajustes un aporte en inmuebles de parte de un accionista que no fue registrado por el contador de la empresa.']) +
               '<p><b>Pregunta 3.</b> Respecto al balance constructivo, marque el enunciado correcto:</p>' +
               alts(['En la columna del Estado de situación financiera del Balance constructivo nunca se muestra la cuenta '
                     'Resultados acumulados con saldo deudor.',
                     'La declaración de dividendos implica un cargo en la columna del Estado de resultados.',
                     'Todas las cifras registradas en el Debe de la columna del Estado de situación financiera son cuentas de gastos.',
                     'Todas las respuestas son incorrectas.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Las dos preguntas revisan a qué columna va cada cosa: <span class="u u-ma">gastos</span> e '
                   '<span class="u u-ve">ingresos</span> al estado de resultados; dividendos y reserva a resultados acumulados; '
                   '<span class="u u-az">activos</span>, <span class="u u-na">pasivos</span> y '
                   '<span class="u u-mo">patrimonio</span> al estado de situación financiera.') +
              paso(2, 'Pregunta 1: el aporte no registrado') +
              '<p>Un aporte de un inmueble que el contador no registró es una operación omitida: se corrige en la columna de '
              'ajustes. Entra un activo y aumenta el capital (al haber). Con un monto de ejemplo de S/&nbsp;50&nbsp;000:</p>' +
              asiento([('1', [('Inmuebles', 'Act', 50000, 0), ('Capital social', 'Pn', 0, 50000)],
                        'Por el aporte de un inmueble que no se había registrado (monto de ejemplo).')]) +
              descarte([('a', NO, 'Fletes sobre compras (CCV) se cancela en el ajuste del costo de ventas: su saldo ajustado es cero.'),
                        ('b', NO, 'El IR se abona a Impuesto a la renta por pagar (Pas); Dividendos por pagar es otra deuda.'),
                        ('c', NO, 'Reinvertir (capitalizar) utilidades <b>aumenta</b> el capital: se abona, no se debita.'),
                        ('d', SI, 'El aporte omitido se registra en ajustes con abono a Capital social.')]) +
              paso(3, 'Pregunta 3: columnas del resultado y del ESF') +
              descarte([('a', NO, 'Si la empresa acumula pérdidas, Resultados acumulados tiene saldo deudor y va al debe del ESF.'),
                        ('b', NO, 'Los dividendos no son gasto: se cargan en la columna de resultados acumulados, no en el ER.'),
                        ('c', NO, 'El debe del ESF tiene activos (y, si las hay, pérdidas acumuladas); los gastos van al ER.'),
                        ('d', SI, 'Las tres anteriores son falsas.')]),
          resp='Pregunta 1: d) el aporte no registrado se abona a Capital social en la columna de ajustes. '
               'Pregunta 3: d) todas son incorrectas.')

# =====================================================================================================  CIERRE
CI = ''

CI += group('grp-cierre-ef261', 'Exámenes finales 2026-1',
            'Examen final 2026-1: las preguntas 14 a 16 forman el bloque «Asientos de cierre» (1.25 puntos cada una, '
            '−0.25 por respuesta incorrecta). La versión final del examen trae la alternativa resaltada; el desarrollo es nuestro.')

CI += art('sl-ci-60', '60', 'Trasladar el resultado del ejercicio', 1, kind=SRC, chip='EF 2026-1 · Preg. 14', teo='t-ci-res',
          enun='<p>Al finalizar el periodo contable, la empresa «Servicios Lumina S.A.» ha trasladado con éxito los saldos de '
               'todas sus cuentas de ingresos (S/ 450,000) y de gastos (S/ 310,000) a la cuenta transitoria Resultado del '
               'ejercicio. En este momento, dicha cuenta refleja un saldo acreedor de S/ 140,000.</p><p>¿Cuál es el asiento '
               'de cierre definitivo que se debe realizar para transferir este resultado al estado de situación financiera?</p>' +
               alts(['Un cargo (débito) a Resultados acumulados por S/ 140,000 y un abono (crédito) a Resultado del ejercicio por S/ 140,000.',
                     'Un cargo (débito) a Resultado del ejercicio por S/ 140,000 y un abono (crédito) a Resultados acumulados por S/ 140,000.',
                     'Un cargo (débito) a Efectivo por S/ 140,000 y un abono (crédito) a Resultado del ejercicio por S/ 140,000.',
                     'No se requiere ningún asiento adicional; la cuenta Resultado del ejercicio permanece abierta con ese '
                     'saldo para el siguiente año.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Ya se cerraron los <span class="u u-ve">ingresos</span> (S/&nbsp;450&nbsp;000, al haber de Resultado del '
                   'ejercicio) y los <span class="u u-ma">gastos</span> (S/&nbsp;310&nbsp;000, al debe). El saldo acreedor de '
                   'S/&nbsp;140&nbsp;000 es una utilidad, y debe pasar a <span class="u u-mo">resultados acumulados</span>.') +
              paso(2, 'Cómo quedó Resultado del ejercicio') +
              ctas(cta_t('Resultado del ejercicio', '', [('gastos', 310000)], [('ingresos', 450000)], sa=140000)) +
              paso(3, 'El asiento de cierre') +
              '<p>Para dejar en cero una cuenta con saldo acreedor se la carga. La contrapartida es Resultados acumulados, '
              'que crece (al haber) porque la empresa ganó.</p>' +
              asiento([('1', [('Resultado del ejercicio', '', 140000, 0), ('Resultados acumulados', 'Pn', 0, 140000)],
                        'Por el traslado de la utilidad del ejercicio a resultados acumulados.')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'Es el asiento de una <b>pérdida</b> (saldo deudor), no de una utilidad.'),
                        ('b', SI, 'Carga Resultado del ejercicio y abona Resultados acumulados.'),
                        ('c', NO, 'El cierre no mueve efectivo: la utilidad no es dinero que entra.'),
                        ('d', NO, 'Resultado del ejercicio es transitoria: debe quedar en cero cada año.')]),
          resp='b) Cargo a Resultado del ejercicio y abono a Resultados acumulados por S/&nbsp;140&nbsp;000.')

CI += art('sl-ci-61', '61', 'Qué cuentas quedan abiertas y para qué se cierra', 1, kind=SRC,
          chip='EF 2026-1 · Preg. 15 y 16', teo='t-ci-que t-ci-bal',
          enun='<p><b>Pregunta 15.</b> ¿Cuál de las siguientes cuentas permanecerá abierta y con saldo después de haber '
               'concluido exitosamente todo el proceso de asientos de cierre?</p>' +
               alts(['Depreciación Acumulada.', 'Gasto por Seguros.', 'Costo de Ventas.', 'Ingresos por Servicios Financieros.']) +
               '<p><b>Pregunta 16.</b> ¿Cuál es el objetivo fundamental de dejar las cuentas nominales con saldo cero mediante '
               'los asientos de cierre?</p>' +
               alts(['Reducir el volumen físico de las hojas del Libro Mayor.',
                     'Separar los ingresos y gastos de un periodo específico para que no se mezclen con los del periodo '
                     'siguiente, cumpliendo el principio de devengado.',
                     'Ocultar la información financiera del periodo a la administración.',
                     'Evitar el pago de impuestos acumulando los saldos en el activo.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Las cuentas <b>nominales</b> (<span class="u u-ve">ingresos</span>, <span class="u u-ma">gastos</span>, '
                   'costo de ventas) miden un solo año: se cierran contra Resultado del ejercicio. Las cuentas <b>reales</b> '
                   '(<span class="u u-az">activos</span> y sus correctoras, <span class="u u-na">pasivos</span>, '
                   '<span class="u u-mo">patrimonio</span>) acumulan de un año a otro: su saldo pasa al año siguiente.') +
              paso(2, 'Pregunta 15') +
              descarte([('a', SI, 'Depreciación acumulada (Act-) corrige el valor de un activo y se sigue acumulando año tras año.'),
                        ('b', NO, 'Gasto por seguros es nominal (Gas): queda en cero.'),
                        ('c', NO, 'Costo de ventas es nominal (Gas): queda en cero.'),
                        ('d', NO, 'Un ingreso (Ing) queda en cero.')]) +
              nota('En el curso también se hace el «cierre de cuentas de balance» (se cargan las de saldo acreedor y se abonan '
                   'las de saldo deudor), pero solo para reabrirlas con los mismos saldos el 1 de enero. Por eso la pregunta '
                   'habla de cuentas que siguen «con saldo»: la depreciación acumulada pasa al año siguiente; el gasto no.') +
              paso(3, 'Pregunta 16') +
              descarte([('a', NO, 'El cierre no busca ahorrar papel.'),
                        ('b', SI, 'Cada año empieza con ingresos y gastos en cero, así el resultado mide solo ese año.'),
                        ('c', NO, 'El cierre no oculta nada: el resultado pasa al patrimonio y se informa.'),
                        ('d', NO, 'El impuesto se calcula sobre la utilidad; cerrar cuentas no lo evita.')]),
          resp='Pregunta 15: a) Depreciación acumulada. Pregunta 16: b) separar los ingresos y gastos de cada periodo.')

# ---------------------------------------------------------------- 2026-0
CI += group('grp-cierre-ef260', 'Exámenes finales 2026-0',
            'Examen final del verano 2026-0: 16 preguntas de opción múltiple de 1.25 puntos, sin puntos en contra. '
            'Seis tocan el cierre, los dividendos y la reserva legal.')

ING6, GAS6 = 2500000, 3800000
PER6 = ING6 - GAS6
assert PER6 == -1300000
CI += art('sl-ci-62', '62', 'Cerrar el resultado cuando hay pérdida', 1, kind=SRC, chip='EF 2026-0 · Preg. 6', teo='t-ci-res',
          enun='<p>En el balance constructivo de la empresa Maquinsa S.A.C. tenemos los siguientes datos:</p>'
               '<ul><li>Total de ingresos por S/ 2,500,000.</li><li>Total de gastos por S/ 3,800,000.</li></ul>'
               '<p>Respecto al asiento de cierre de la cuenta de Resultado del ejercicio, marque la alternativa correcta.</p>' +
               alts(['Se carga a la cuenta resultado del ejercicio y se abona a la cuenta resultados acumulados por S/ 1,300,000.',
                     'Se carga a la cuenta pérdidas acumuladas y se abona a la cuenta resultado del ejercicio por S/ 3,800,000.',
                     'Se carga a la cuenta resultados acumulados y se abona a la cuenta pérdidas acumuladas por S/ 2,500,000.',
                     'Se carga a la cuenta de resultados acumulados y se abona a la cuenta de resultado del ejercicio por S/ 1,300,000.',
                     'Ninguna de las anteriores.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Los <span class="u u-ma">gastos</span> (S/&nbsp;3&nbsp;800&nbsp;000) superan a los '
                   '<span class="u u-ve">ingresos</span> (S/&nbsp;2&nbsp;500&nbsp;000): hay una pérdida, que reduce '
                   '<span class="u u-mo">resultados acumulados</span>.') +
              paso(2, 'El resultado') +
              calc([('Ingresos', ING6), ('− Gastos', GAS6), ('Resultado del ejercicio (pérdida)', PER6, 'tot')]) +
              ctas(cta_t('Resultado del ejercicio', '', [('gastos', GAS6)], [('ingresos', ING6)], sd=-PER6)) +
              paso(3, 'El asiento de cierre') +
              '<p>Resultado del ejercicio quedó con saldo <b>deudor</b> de S/&nbsp;1&nbsp;300&nbsp;000; para dejarlo en cero se '
              'abona. La pérdida reduce el patrimonio: se carga Resultados acumulados.</p>' +
              asiento([('1', [('Resultados acumulados', 'Pn', -PER6, 0), ('Resultado del ejercicio', '', 0, -PER6)],
                        'Por el traslado de la pérdida del ejercicio a resultados acumulados.')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'Es el asiento de una utilidad.'),
                        ('b', NO, 'El monto es el total de gastos, no el resultado.'),
                        ('c', NO, 'No mueve Resultado del ejercicio, que es la cuenta que hay que cerrar.'),
                        ('d', SI, 'Carga Resultados acumulados y abona Resultado del ejercicio por la pérdida.'),
                        ('e', NO, 'La d es correcta.')]),
          resp='d) Cargo a Resultados acumulados y abono a Resultado del ejercicio por S/&nbsp;1&nbsp;300&nbsp;000.')

VB7, DV7 = 100000, 5000
CI += art('sl-ci-63', '63', 'Cierre de ingresos con devoluciones sobre ventas', 2, kind=SRC, chip='EF 2026-0 · Preg. 7',
          teo='t-ci-res t-ci-orden',
          enun='<p>En el balance constructivo de la empresa Piedrahita S.A.C. tenemos las siguientes cuentas: ventas brutas, '
               'gastos de ventas, capital social, ventas diferidas, costo de ventas, efectivo, estimación de cuentas de '
               'cobranza dudosa y devolución y rebajas sobre ventas.</p><p>Respecto al asiento de cierre de las cuentas de '
               'ingresos, marque la alternativa correcta.</p>' +
               alts(['Se carga a las cuentas ventas brutas y ventas diferidas y se abona a la cuenta resultado del ejercicio.',
                     'Se carga a las cuentas de activo negativo y se abona a las cuentas de ingresos.',
                     'Se carga a la cuenta ventas brutas y se abona a la cuenta resultado del ejercicio y a la cuenta '
                     'devoluciones y rebajas sobre ventas.',
                     'Se carga a la cuenta resultado del ejercicio y se abona a la cuenta resultados acumulados.',
                     'Ninguna de las anteriores.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('De la lista, solo dos cuentas son de ingresos: <span class="u u-ve">ventas brutas</span> (Ing) y '
                   '<span class="u u-ve">devoluciones y rebajas sobre ventas</span> (Ing-, que resta). Las '
                   '<span class="u u-na">ventas diferidas</span> son un pasivo (cobradas y no entregadas), la '
                   '<span class="u u-az">estimación de cobranza dudosa</span> es Act-, y gastos de ventas y costo de ventas '
                   'se cierran con los gastos.') +
              paso(2, 'El asiento de cierre de ingresos') +
              '<p>Ventas brutas tiene saldo acreedor: se carga. Devoluciones y rebajas sobre ventas tiene saldo deudor: se abona. '
              'La diferencia (ventas netas) va al haber de Resultado del ejercicio. Con montos de ejemplo:</p>' +
              asiento([('1', [('Ventas brutas', 'Ing', VB7, 0),
                              ('Devoluciones y rebajas sobre ventas', 'Ing-', 0, DV7),
                              ('Resultado del ejercicio', '', 0, VB7 - DV7)],
                        'Por el cierre de las cuentas de ingresos (montos de ejemplo).')]) +
              paso(3, 'Descartar alternativas') +
              descarte([('a', NO, 'Ventas diferidas es un pasivo: no se cierra contra el resultado.'),
                        ('b', NO, 'Las cuentas Act- (estimación) son de balance: no se cierran contra ingresos.'),
                        ('c', SI, 'Carga Ventas brutas y abona Resultado del ejercicio y Devoluciones y rebajas sobre ventas.'),
                        ('d', NO, 'Ese es el traslado de una utilidad a resultados acumulados, no el cierre de ingresos.'),
                        ('e', NO, 'La c es correcta.')]),
          resp='c) Cargo a Ventas brutas; abono a Devoluciones y rebajas sobre ventas y a Resultado del ejercicio.')

DIVA = 50000
CI += art('sl-ci-64', '64', 'Saldos al cierre, dividendos y reserva legal (teoría)', 1, kind=SRC,
          chip='EF 2026-0 · Preg. 5, 10 y 11', teo='t-ci-dist t-ci-res',
          enun='<p><b>Pregunta 5.</b> Marque la alternativa correcta.</p>' +
               alts(['Un costo directo no puede ser variable y primo en simultáneo.',
                     'La distribución de dividendos implica un movimiento en la partida de resultado del ejercicio.',
                     'La reserva legal siempre debe incrementarse porque así lo exige la Ley General de Sociedades.',
                     'La cuenta de estimación de cobranza dudosa es una cuenta de activo con saldo negativo.',
                     'Ninguna de las anteriores.']) +
               '<p><b>Pregunta 10.</b> Marque la alternativa correcta. Al término de un ejercicio los saldos de las cuentas '
               'deben ser los siguientes:</p>' +
               alts(['La cuenta estimación de cuentas de cobranza dudosa debe tener un saldo deudor.',
                     'La cuenta gasto por dividendos debe tener un saldo deudor.',
                     'La cuenta resultados acumulados debe tener un saldo deudor.',
                     'La cuenta resultado del ejercicio debe tener saldo cero.', 'Ninguna de las anteriores.']) +
               '<p><b>Pregunta 11.</b> Respecto a los dividendos, marque la alternativa correcta.</p>' +
               alts(['La declaración de dividendos implica el registro de un gasto en el Estado de resultados.',
                     'La repartición de los dividendos en acciones implica un aumento en el capital social de la empresa.',
                     'La declaración de dividendos implica necesariamente un pago inmediato al accionista.',
                     'La declaración de dividendos implica un cargo en la cuenta resultado del ejercicio.',
                     'Ninguna de las anteriores.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Tres ideas del cierre: la <span class="u u-az">estimación de cobranza dudosa</span> corrige un activo '
                   '(Act-, saldo acreedor); Resultado del ejercicio es transitoria y termina en cero; los dividendos y la '
                   '<span class="u u-mo">reserva legal</span> salen de <span class="u u-mo">resultados acumulados</span>, '
                   'no son <span class="u u-ma">gastos</span>.') +
              paso(2, 'Los asientos de dividendos') +
              '<p>Con un monto de ejemplo de S/&nbsp;50&nbsp;000. Declarar dividendos en efectivo crea una deuda (se paga '
              'después); declararlos en acciones aumenta el capital:</p>' +
              asiento([('1', [('Resultados acumulados', 'Pn', DIVA, 0), ('Dividendos por pagar', 'Pas', 0, DIVA)],
                        'Por la declaración de dividendos en efectivo (monto de ejemplo).'),
                       ('2', [('Resultados acumulados', 'Pn', DIVA, 0), ('Capital social', 'Pn', 0, DIVA)],
                        'Por la distribución de dividendos en acciones (monto de ejemplo).')]) +
              paso(3, 'Pregunta 5') +
              descarte([('a', NO, 'La materia prima directa es costo directo, variable y primo a la vez.'),
                        ('b', NO, 'Los dividendos mueven Resultados acumulados; Resultado del ejercicio ya está en cero.'),
                        ('c', NO, 'Se deja de aumentar cuando llega al 20 % del capital (y si hay pérdida no se aumenta).'),
                        ('d', SI, 'Es Act-: una cuenta de activo que resta (saldo acreedor).'),
                        ('e', NO, 'La d es correcta.')]) +
              paso(4, 'Pregunta 10') +
              descarte([('a', NO, 'La estimación tiene saldo acreedor.'),
                        ('b', NO, 'No existe «gasto por dividendos»: los dividendos no son gasto.'),
                        ('c', NO, 'Solo si la empresa acumula pérdidas; normalmente es acreedor.'),
                        ('d', SI, 'Después de trasladarla a resultados acumulados, queda en cero.'),
                        ('e', NO, 'La d es correcta.')]) +
              paso(5, 'Pregunta 11') +
              descarte([('a', NO, 'Se distribuye utilidad ya ganada: no es gasto ni pasa por el ER.'),
                        ('b', SI, 'Asiento 2: cargo a Resultados acumulados y abono a Capital social.'),
                        ('c', NO, 'Al declararlos nace Dividendos por pagar; el pago puede ser después.'),
                        ('d', NO, 'El cargo es a Resultados acumulados.'),
                        ('e', NO, 'La b es correcta.')]),
          resp='Pregunta 5: d). Pregunta 10: d). Pregunta 11: b).')

# ---------------------------------------------------------------- 2025-1
CI += group('grp-cierre-ef251', 'Exámenes finales 2025-1',
            'Examen final 2025-1: 16 preguntas de opción múltiple de 1.25 puntos (−0.25 por respuesta incorrecta). El '
            'solucionario es una hoja con la clave.')

CI += art('sl-ci-65', '65', 'Cómo se cierra cada tipo de cuenta', 2, kind=SRC, chip='EF 2025-1 · Preg. 1 y 15',
          teo='t-ci-que t-ci-res t-ci-bal',
          enun='<p><b>Pregunta 1.</b> Marque la alternativa <b>incorrecta</b>. Durante el proceso de cierre contable, se '
               'cumple con lo siguiente:</p>' +
               alts(['Las cuentas de pasivo y patrimonio presentan saldo acreedor y se cierran al cargarlas.',
                     'Las cuentas de compras, fletes y seguros sobre compra tienen saldo deudor y se cierran con un abono.',
                     'Las cuentas de activo con saldo negativo tienen saldo acreedor y se cierran al cargarlas.',
                     'Las cuentas de gastos tienen saldo deudor y se cierran al abonarlas.',
                     'Liquidar una cuenta implica que en el libro mayor se deben totalizar las columnas del debe y el haber.']) +
               '<p><b>Pregunta 15.</b> Marque la alternativa correcta. La cuenta utilizada como intermediaria en el cierre de '
               'ingresos, gastos y para el traslado de los efectos de dichas cuentas al patrimonio es la siguiente:</p>' +
               alts(['Dividendos.', 'Reserva legal.', 'Capital.', 'Resultados del ejercicio.', 'Ninguna alternativa es correcta.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Regla del cierre: una cuenta se deja en cero registrando su saldo <b>en el lado contrario</b>. Las de saldo '
                   'acreedor (<span class="u u-na">pasivo</span>, <span class="u u-mo">patrimonio</span>, '
                   '<span class="u u-ve">ingresos</span>, Act-) se cargan; las de saldo deudor '
                   '(<span class="u u-az">activo</span>, <span class="u u-ma">gastos</span>) se abonan.') +
              paso(2, 'Pregunta 1: la que no se cumple') +
              '<p>Compras, fletes y seguros sobre compras (CCV) sí tienen saldo deudor, pero <b>no llegan al cierre</b>: se '
              'cancelan antes, en el asiento de ajuste del costo de ventas (sistema periódico), donde se abonan contra Costo '
              'de ventas y Mercadería. Cuando empieza el cierre ya están en cero.</p>' +
              descarte([('a', NO, 'Se cumple: en el cierre de cuentas de balance, pasivo y patrimonio se cargan.'),
                        ('b', SI, 'Es la incorrecta: esas cuentas ya se cancelaron en el ajuste del costo de ventas.'),
                        ('c', NO, 'Se cumple: depreciación acumulada y estimación (Act-) tienen saldo acreedor y se cargan.'),
                        ('d', NO, 'Se cumple: los gastos se abonan contra Resultado del ejercicio.'),
                        ('e', NO, 'Se cumple: para saldar una cuenta se suman el debe y el haber y se registra la diferencia.')]) +
              paso(3, 'Pregunta 15: la cuenta puente') +
              '<p>Ingresos y gastos se cierran contra <b>Resultado del ejercicio</b>; su saldo (la utilidad o pérdida) pasa '
              'después a Resultados acumulados, que es patrimonio. Por eso es una cuenta transitoria, sin elemento.</p>' +
              descarte([('a', NO, 'Los dividendos salen de Resultados acumulados, después del traslado.'),
                        ('b', NO, 'La reserva legal es patrimonio y se forma después, desde Resultados acumulados.'),
                        ('c', NO, 'El capital no recibe el resultado del año.'),
                        ('d', SI, 'Resultado del ejercicio es la cuenta intermedia.'),
                        ('e', NO, 'La d es correcta.')]),
          resp='Pregunta 1: b) (compras, fletes y seguros sobre compras se cancelan en el ajuste del costo de ventas). '
               'Pregunta 15: d) Resultados del ejercicio.')

# ---------------------------------------------------------------- 2024-0
CI += group('grp-cierre-ef240', 'Exámenes finales 2024-0',
            'Examen final 2024-0: 15 preguntas de opción múltiple de 1 o 1.5 puntos, sin puntos en contra. El solucionario '
            'es el examen con la alternativa resaltada.')

CAP, RA0, RL0, RD, RH = 230000, 150000, 37290, 284800, 375290
UN = RH - RD
RES10 = r2(UN * 0.10)
FALTA = CAP * 0.20 - RL0
RES = min(RES10, FALTA)
DIVMAX = RA0 + UN - RES
assert (UN, RES10, FALTA, RES, DIVMAX) == (90490, 9049, 8710, 8710, 231780)
assert round(UN * 0.705) == 63795
CI += art('sl-ci-66', '66', 'Utilidad, reserva legal y dividendos desde las cuentas T', 2, kind=SRC,
          chip='EF 2024-0 · Preg. 6', teo='t-ci-dist t-ci-res',
          enun='<p>A continuación, se presentan algunas cuentas del mayor general de «Streamers Unidos S.A.» al 31 de diciembre '
               'de 2023:</p>' +
               ctas(cta_t('Capital social', 'c-pn', [], [('', CAP)]),
                    cta_t('Resultados acumulados', 'c-pn', [], [('', RA0)]),
                    cta_t('Reserva legal', 'c-pn', [], [('', RL0)]),
                    cta_t('Resultados del ejercicio', '', [('', RD)], [('', RH)])) +
               '<p>Nota: la cuenta resultados del ejercicio incluye el registro del impuesto a la renta. Marque la respuesta correcta:</p>' +
               alts(['El resultado del ejercicio asciende a S/63,795.', 'La nueva reserva legal asciende a S/46,339.',
                     'La empresa puede distribuir dividendos hasta por S/231,780.', 'Ninguna respuesta es correcta.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Resultados del ejercicio ya incluye el <span class="u u-ma">impuesto a la renta</span>: su saldo es la '
                   '<span class="u u-mo">utilidad neta</span>. Con ella se calcula la <span class="u u-mo">reserva legal</span> '
                   '(10 %, tope 20 % del <span class="u u-mo">capital</span>) y lo que queda en '
                   '<span class="u u-mo">resultados acumulados</span> para dividendos.') +
              paso(2, 'Utilidad neta y reserva legal') +
              calc([('Haber de Resultados del ejercicio', RH), ('− Debe (gastos, incluido el IR)', RD),
                    ('Utilidad neta', UN, 'sub'),
                    ('10 % de la utilidad neta', RES10),
                    ('Tope: 20 % × 230 000 = 46 000; falta: 46 000 − 37 290', FALTA),
                    ('Reserva del ejercicio: el menor entre 9 049 y 8 710', RES, 'tot'),
                    ('Nueva reserva legal: 37 290 + 8 710', RL0 + RES)]) +
              paso(3, 'Los asientos de cierre') +
              asiento([('1', [('Resultado del ejercicio', '', UN, 0), ('Resultados acumulados', 'Pn', 0, UN)],
                        'Por el traslado de la utilidad neta a resultados acumulados.'),
                       ('2', [('Resultados acumulados', 'Pn', RES, 0), ('Reserva legal', 'Pn', 0, RES)],
                        'Por la reserva legal del ejercicio, hasta el 20 % del capital.')]) +
              paso(4, 'Lo que se puede repartir') +
              calc([('Resultados acumulados al inicio', RA0), ('+ Utilidad neta 2023', UN), ('− Reserva legal del ejercicio', RES),
                    ('Resultados acumulados disponibles para dividendos', DIVMAX, 'tot')]) +
              paso(5, 'Descartar alternativas') +
              descarte([('a', NO, 'S/ 63 795 = 90 490 × (1 − 0.295): vuelve a restar el IR, que ya estaba incluido.'),
                        ('b', NO, 'S/ 46 339 = 37 290 + 9 049: olvida el tope; la reserva no puede pasar de S/ 46 000.'),
                        ('c', SI, 'S/ 231 780 = 150 000 + 90 490 − 8 710.'),
                        ('d', NO, 'La c es correcta.')]),
          resp='c) Se pueden distribuir dividendos hasta por S/&nbsp;231&nbsp;780 (utilidad neta S/&nbsp;90&nbsp;490; reserva '
               'del año S/&nbsp;8&nbsp;710, que la deja en el tope de S/&nbsp;46&nbsp;000).')

# ---------------------------------------------------------------- 2023-2
CI += group('grp-cierre-ef232', 'Exámenes finales 2023-2',
            'Examen final 2023-2: 16 preguntas de opción múltiple de 1.25 puntos, sin puntos en contra. El solucionario es '
            'un Excel con la clave.')

CI += art('sl-ci-67', '67', 'El orden de los asientos del cierre', 1, kind=SRC, chip='EF 2023-2 · Preg. 8', teo='t-ci-orden',
          extra_chip='<span class="chip bad">Error en el solucionario</span>',
          enun='<p>Respecto al cierre de estados financieros, marque el enunciado que contenga el orden correcto de los '
               'siguientes asientos (del primero al último en ser registrado): 1) registro del impuesto a la renta / 2) cierre '
               'de gastos / 3) registro de la reserva legal / 4) registro del costo de ventas.</p>' +
               alts(['4 – 1 – 2 – 3', '3 – 1 – 4 – 2', '4 – 1 – 3 – 2', '1 – 4 – 2 – 3']),
          sol=paso(1, 'Leer el enunciado') +
              lect('Hay que ordenar un ajuste (<span class="u u-ma">costo de ventas</span>), el '
                   '<span class="u u-ma">impuesto a la renta</span>, el cierre de los <span class="u u-ma">gastos</span> y la '
                   '<span class="u u-mo">reserva legal</span>.') +
              paso(2, 'El orden del curso') +
              steps(['<b>Ajustes</b>, entre ellos el del costo de ventas (4): sin él no se conoce la utilidad antes de impuestos.',
                     '<b>Impuesto a la renta</b> (1): es un gasto más, por eso se registra antes de cerrar los gastos.',
                     '<b>Cierre de gastos</b> (2) y luego de ingresos, contra Resultado del ejercicio.',
                     'Traslado del resultado a Resultados acumulados y dividendos.',
                     '<b>Reserva legal</b> (3): se carga a Resultados acumulados, así que va después de trasladar la utilidad.',
                     'Cierre de las cuentas de balance.']) +
              '<p>Orden: 4 – 1 – 2 – 3.</p>' +
              paso(3, 'Descartar alternativas') +
              descarte([('a', SI, 'Ajuste de costo de ventas, IR, cierre de gastos y al final la reserva legal.'),
                        ('b', NO, 'La reserva legal no puede ir primero: se calcula sobre la utilidad neta, que aún no se conoce.'),
                        ('c', NO, 'Pone la reserva antes de cerrar los gastos; en el curso la reserva sale de Resultados '
                                  'acumulados, después de trasladar el resultado.'),
                        ('d', NO, 'El IR se calcula sobre la utilidad antes de impuestos, que necesita el costo de ventas.')]),
          resp='a) 4 – 1 – 2 – 3 (costo de ventas, impuesto a la renta, cierre de gastos, reserva legal).',
          err='La clave del examen (hojas «Respuestas» y «P1-P16») marca <b>c) 4 – 1 – 3 – 2</b>, que registra la reserva '
              'legal antes de cerrar los gastos. Con el orden del curso (impuesto a la renta → cierre de gastos → cierre de '
              'ingresos → resultado a resultados acumulados → dividendos → reserva legal → cuentas de balance), la reserva '
              'legal va al final: la respuesta es <b>a) 4 – 1 – 2 – 3</b>.')

T11D, T11H = 123809, 345453
U11 = T11H - T11D
assert U11 == 221644 and round(U11 * 0.295) == 65385 and round(U11 * 0.10) == 22164
CI += art('sl-ci-68', '68', 'Cerrar Resultado del ejercicio a partir de su cuenta T', 1, kind=SRC,
          chip='EF 2023-2 · Preg. 11', teo='t-ci-res t-ci-orden',
          enun='<p>Respecto a las acciones que se deben realizar para cerrar la cuenta de Resultado del ejercicio, ¿qué se '
               'debería hacer a continuación? Marque el enunciado correcto, considerando que la cuenta T de dicha partida '
               'contable es la siguiente:</p>' +
               ctas(cta_t('Resultado del ejercicio', '', [('', T11D)], [('', T11H)])) +
               alts(['Cargo a Gasto por impuesto a la renta por S/ 65,385 y abono a Tributos por pagar por S/ 65,385.',
                     'Cargo a Resultado del ejercicio por S/ 221,644 y abono a Resultados acumulados por S/221,644.',
                     'Cargo a Reserva legal por S/ 22,164 y abono a Resultado del ejercicio por S/ 21,644.',
                     'No es posible determinarlo.']),
          sol=paso(1, 'Leer el enunciado') +
              lect('En Resultado del ejercicio ya están los <span class="u u-ma">gastos</span> cerrados (debe, '
                   'S/&nbsp;123&nbsp;809) y los <span class="u u-ve">ingresos</span> cerrados (haber, S/&nbsp;345&nbsp;453). '
                   'Lo que sigue es pasar el saldo a <span class="u u-mo">resultados acumulados</span>.') +
              paso(2, 'El saldo') +
              calc([('Haber (ingresos)', T11H), ('− Debe (gastos)', T11D), ('Saldo acreedor: utilidad', U11, 'tot')]) +
              '<p>El impuesto a la renta ya está dentro de los S/&nbsp;123&nbsp;809: en el orden del curso se registra antes de '
              'cerrar los gastos. Por eso no toca volver a calcularlo.</p>' +
              paso(3, 'El asiento') +
              asiento([('1', [('Resultado del ejercicio', '', U11, 0), ('Resultados acumulados', 'Pn', 0, U11)],
                        'Por el traslado de la utilidad del ejercicio a resultados acumulados.')]) +
              paso(4, 'Descartar alternativas') +
              descarte([('a', NO, 'S/ 65 385 = 29.5 % de 221 644: el IR va antes de cerrar los gastos, no después.'),
                        ('b', SI, 'Carga Resultado del ejercicio y abona Resultados acumulados por S/ 221 644.'),
                        ('c', NO, 'La reserva legal se abona (aumenta) y se carga a Resultados acumulados; además no cuadra '
                                  '(22 164 contra 21 644).'),
                        ('d', NO, 'Con la cuenta T alcanza.')]),
          resp='b) Cargo a Resultado del ejercicio y abono a Resultados acumulados por S/&nbsp;221&nbsp;644.')


if __name__ == '__main__':
    import re
    allh = AJ + BK + CI
    ids = re.findall(r'<article class="[^"]*" id="([^"]+)"', allh)
    assert len(ids) == len(set(ids)), ids
    assert all(re.fullmatch(r'sl-(aj|bk|ci)-[6-8]\d', i) for i in ids), ids
    assert not re.search(r'[\x07\x08\x0b\x0c\t]', allh)
    print(len(ids), 'artículos:', ' '.join(ids))
