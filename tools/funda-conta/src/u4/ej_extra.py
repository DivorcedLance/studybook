"""Unidad 4 · Ejercicios «para practicar» de las semanas 9 y 10 (resueltos) y sus ejemplos similares.

Expone: AJ_EJ, BK_EJ, CI_EJ (pestaña Ejercicios), AJ_EX, BK_EX, CI_EX (pestaña Ejemplos) y
ERR_AJ, ERR_BK, ERR_CI (filas de la tabla «Errores encontrados»: (ejercicio, 'El solucionario dice', 'Lo correcto')).

Fuentes: Para practicar extra/Semana 9 (ejercicio 2, ejercicio 4, ejercicio 5 de ajustes) y semana 10
(balance constructivo 1, 2 y 3). Todas las cifras se calculan aquí y los asientos/hojas se comprueban en lib.
"""
import re
from lib import *

__all__ = ['AJ_EJ', 'BK_EJ', 'CI_EJ', 'AJ_EX', 'BK_EX', 'CI_EX', 'ERR_AJ', 'ERR_BK', 'ERR_CI']

AJ_EJ = ''
BK_EJ = ''
CI_EJ = ''
AJ_EX = ''
BK_EX = ''
CI_EX = ''
ERR_AJ = []
ERR_BK = []
ERR_CI = []


# ---------------------------------------------------------------- utilidades locales
def u(k, t):
    return '<span class="u u-%s">%s</span>' % (k, t)


def ej(id, title, d, enun, sol, resp, chip='ok', teo='', err=None):
    return art(id, id.lstrip('abcdefghijklmnopqrstuvwxyz'), title, d, enun, sol, resp, kind='ej', chip=chip, teo=teo,
               goto='ex-%s-1' % id, err=err)


def strip_lect(sol):
    m = re.search(r'<div class="lect">(.*?)</div>', sol, re.S)
    return re.sub(r'<span class="u u-[a-z]+">(.*?)</span>', r'\1', m.group(1)) if m else ''


def items(d, ks):
    return ''.join('<p><b>%s.</b> %s</p>' % (k, d[k]) for k in ks)


def adj_tab(N, E, O, caption):
    rows = [[c, el(E[c]), N[c] if N[c] > 0 else '', -N[c] if N[c] < 0 else ''] for c in O if abs(N[c]) >= 0.005]
    td, th = r2(sum(r[2] or 0 for r in rows)), r2(sum(r[3] or 0 for r in rows))
    assert abs(td - th) < 0.006
    return tabla(['Cuenta', 'Elemento', 'Saldo deudor', 'Saldo acreedor'], rows + [dict(cells=['Totales', '', td, th], cls='tot')],
                 num_cols=[2, 3], caption=caption)


def ex(base, k, title, d, enun, sol, resp, teo=''):
    enun = p(strip_lect(sol)) + enun
    return art('ex-%s-%d' % (base, k), '%s.%d' % (base.lstrip('abcdefghijklmnopqrstuvwxyz'), k), title, d, enun, sol,
               resp, kind='ex', teo=teo)


def p(*parts):
    return ''.join('<p>%s</p>' % x for x in parts)


def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)


def cmp_tab(mal, bien):
    """Tabla «lo que registró» vs «lo correcto»: listas de (cuenta, debe, haber)."""
    rows = []
    for i in range(max(len(mal), len(bien))):
        a = mal[i] if i < len(mal) else ('', '', '')
        b = bien[i] if i < len(bien) else ('', '', '')
        rows.append([a[0], fmt(a[1]) if a[1] else '', fmt(a[2]) if a[2] else '',
                     b[0], fmt(b[1]) if b[1] else '', fmt(b[2]) if b[2] else ''])
    return tabla(['Lo que registró', 'Debe', 'Haber', 'Lo correcto', 'Debe', 'Haber'], rows, num_cols=[1, 2, 4, 5])


def dep(costo, vr, tasa=None, anios=None, meses=12):
    anual = (costo - vr) * tasa if tasa is not None else (costo - vr) / anios
    return r2(anual * meses / 12)


# ================================================================ EL CHAMO VELOZ (ejercicio 2 de ajustes, semana 9)
# (cuenta, elemento, suma debe, suma haber, saldo deudor, saldo acreedor)
CH = [
    ('Efectivo', 'Act', 450000, 50000, 400000, 0),
    ('Inversiones en valores de corto plazo', 'Act', 25000, 5000, 20000, 0),
    ('Cuentas por cobrar comerciales', 'Act', 340000, 0, 340000, 0),
    ('Estimación de cobranza dudosa (provisión para incobrables)', 'Act-', 0, 3600, 0, 3600),
    ('Mercadería', 'Act', 30000, 0, 30000, 0),
    ('Compras', 'CCV', 912000, 0, 912000, 0),
    ('Fletes y seguros sobre compras', 'CCV', 15000, 0, 15000, 0),
    ('Devoluciones y rebajas sobre compras', 'CCV', 0, 14200, 0, 14200),
    ('Seguros pagados por adelantado', 'Act', 36000, 0, 36000, 0),
    ('Vehículos', 'Act', 36300, 0, 36300, 0),
    ('Depreciación acumulada de vehículos', 'Act-', 0, 3630, 0, 3630),
    ('Maquinaria y equipos', 'Act', 1200000, 0, 1200000, 0),
    ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, 120000, 0, 120000),
    ('Inmuebles', 'Act', 1000000, 0, 1000000, 0),
    ('Depreciación acumulada de inmuebles', 'Act-', 0, 100000, 0, 100000),
    ('Intangibles', 'Act', 50000, 0, 50000, 0),
    ('Amortización acumulada de intangibles', 'Act-', 0, 5000, 0, 5000),
    ('Cuentas por pagar comerciales', 'Pas', 0, 157000, 0, 157000),
    ('Cuentas por pagar diversas', 'Pas', 0, 150000, 0, 150000),
    ('Capital social', 'Pn', 0, 1495000, 0, 1495000),
    ('Reserva legal', 'Pn', 0, 12500, 0, 12500),
    ('Resultados acumulados (utilidades retenidas)', 'Pn', 0, 31370, 0, 31370),
    ('Ventas', 'Ing', 0, 2020000, 0, 2020000),
    ('Descuentos por pronto pago obtenidos (el enunciado: «ingreso por descuentos por pronto pago»)', 'CCV', 0, 10500, 0, 10500),
    ('Ingreso por intereses', 'Ing', 0, 1000, 0, 1000),
    ('Gasto por sueldos', 'Gas', 32500, 0, 32500, 0),
    ('Gasto por luz, agua y teléfono', 'Gas', 52000, 0, 52000, 0),
]
assert sum(c[2] for c in CH) == sum(c[3] for c in CH) == 4178800
assert sum(c[4] for c in CH) == sum(c[5] for c in CH) == 4123800


def saldos_tab(rows, sumas=True, caption=None):
    head = ['Cuenta', 'Elemento'] + (['Sumas · debe', 'Sumas · haber'] if sumas else []) + ['Saldo deudor', 'Saldo acreedor']
    body = []
    for c in rows:
        r = [c[0], el(c[1])] + ([c[2] or '', c[3] or ''] if sumas else []) + [c[4] or '', c[5] or '']
        body.append(r)
    tots = ['Totales', ''] + ([sum(c[2] for c in rows), sum(c[3] for c in rows)] if sumas else []) + \
           [sum(c[4] for c in rows), sum(c[5] for c in rows)]
    body.append(dict(cells=tots, cls='tot'))
    return tabla(head, body, num_cols=list(range(2, len(head))), caption=caption)



CH_IT = {
    1: 'El 20 de marzo se vendió el vehículo al crédito. Se sabe que se obtuvo una ganancia del 50&nbsp;%. El contador no registró la operación. Los vehículos se deprecian con una tasa del 10&nbsp;% anual.',
    2: 'Los sueldos del año ascendieron a S/&nbsp;25&nbsp;000. Se sabe que se pagó correctamente este monto.',
    3: 'Los gastos de luz, agua y teléfono del mes de diciembre ascienden a S/&nbsp;5&nbsp;000 y serán cancelados el próximo año (no han sido registrados).',
    4: 'El contador registró una venta al crédito por S/&nbsp;90&nbsp;000 debitando efectivo y abonando ventas brutas.',
    5: 'El contador, en lugar de registrar una compra de inversiones en valores de corto plazo al contado por S/&nbsp;5&nbsp;000, lo hizo por S/&nbsp;15&nbsp;000.',
    6: 'Los seguros pagados por adelantado se amortizan a razón de S/&nbsp;12&nbsp;000 anuales y fueron adquiridos en 2021.',
    7: 'Los inmuebles tienen una tasa de depreciación de 5&nbsp;% anual.',
    8: 'Las maquinarias y equipos tienen un valor de rescate de S/&nbsp;20&nbsp;000 y se deprecian 15&nbsp;% anual.',
    9: 'El contador no registró una compra al contado por S/&nbsp;40&nbsp;000 y fletes por S/&nbsp;3&nbsp;000, porque la mercadería llegaría a fines de año. El 31 de diciembre la mercadería llegó y no se ha realizado registro alguno.',
    10: 'Se encontró que una venta al crédito por S/&nbsp;30&nbsp;000 no se registró en contabilidad.',
    11: 'Hubo una pérdida por robo de mercadería por S/&nbsp;4&nbsp;000, la cual no ha sido registrada.',
    12: 'La empresa logra cobrar una cuenta provisionada el año anterior por S/&nbsp;15&nbsp;000.',
    13: 'La empresa realiza el castigo de una cuenta previamente provisionada por S/&nbsp;10&nbsp;000.',
    14: 'El inventario final físico de mercadería es de S/&nbsp;8&nbsp;900.',
    15: 'Los accionistas reparten dividendos por S/&nbsp;12&nbsp;000. Los dividendos fueron pagados en efectivo y contabilidad no lo registró.',
    16: 'Los accionistas realizan una capitalización de utilidades por S/&nbsp;5&nbsp;000; contabilidad no lo había registrado.',
    17: 'El gasto por incobrables del año es equivalente al 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.',
    18: 'Los intangibles se amortizan a razón de 10&nbsp;% anual.',
    19: 'La empresa obtuvo durante el año descuentos por pronto pago por S/&nbsp;10&nbsp;000. Se sabe que el monto registrado de salida de efectivo es correcto; ese monto fue de S/&nbsp;50&nbsp;000.',
    20: 'El 1 de diciembre la empresa obtuvo un préstamo por S/&nbsp;100&nbsp;000, que se liquidará bimestralmente a partir del 1 de enero de 2023 durante un año. Genera un interés de S/&nbsp;500 mensual, que se pagará junto con las cuotas. El contador no tenía ninguna información de esta operación.',
}
CH_TAB = saldos_tab(CH, caption='El Chamo Veloz · Balance de comprobación al 31 de diciembre de 2022 · en soles')
CH_INTRO = p('La empresa «El Chamo Veloz» compra y vende motocicletas. El contador presentó el balance de comprobación '
             'del año 2022. Con los datos siguientes, elabora los asientos de ajuste. (Usamos los nombres de cuenta del '
             'curso: «estimación de cobranza dudosa» por «provisión para incobrables» y «resultados acumulados» por '
             '«utilidades retenidas».)')
CH_NOTA = '<p><small>Saldos completos del balance de comprobación: ver el primer ejercicio de El Chamo Veloz.</small></p>'

# --- cifras del caso
V_COSTO, V_DA0 = 36300, 3630
V_DEP = dep(V_COSTO, 0, tasa=0.10, meses=3)              # enero-marzo
V_DA = r2(V_DA0 + V_DEP)
V_VNL = r2(V_COSTO - V_DA)
V_PRECIO = r2(V_VNL * 1.5)
V_GAN = r2(V_PRECIO - V_VNL)
assert (V_DEP, V_DA, V_VNL, V_PRECIO, V_GAN) == (907.5, 4537.5, 31762.5, 47643.75, 15881.25)
DEP_INM = dep(1000000, 0, tasa=0.05)
DEP_MAQ = dep(1200000, 20000, tasa=0.15)
AMORT = r2(50000 * 0.10)
assert (DEP_INM, DEP_MAQ, AMORT) == (50000, 177000, 5000)
CXC_FIN = 340000 + 90000 + 30000 - 15000 - 10000
G_INC = r2(CXC_FIN * 0.05)
assert (CXC_FIN, G_INC) == (435000, 21750)
CH_II = 30000 - 4000                                      # mercadería después del robo
CH_COMP, CH_FLE, CH_DEV, CH_DESC, CH_IF = 912000 + 40000, 15000 + 3000, 14200, 10500 - 500, 8900
CH_CV = r2(CH_II + CH_COMP + CH_FLE - CH_DEV - CH_DESC - CH_IF)
CH_CV_SOL = r2(CH_II + CH_COMP + CH_FLE - CH_DEV - CH_IF)
assert (CH_CV, CH_CV_SOL) == (962900, 972900)

# ---- asientos (se reutilizan en la hoja de trabajo)
AS_CH = {
    '1a': [('Gasto por depreciación de vehículos', 'Gas', V_DEP, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, V_DEP)],
    '1b': [('Cuentas por cobrar diversas', 'Act', V_PRECIO, 0), ('Depreciación acumulada de vehículos', 'Act-', V_DA, 0),
           ('Vehículos', 'Act', 0, V_COSTO), ('Ganancia por venta de activo fijo', 'Ing', 0, V_GAN)],
    '2': [('Efectivo', 'Act', 7500, 0), ('Gasto por sueldos', 'Gas', 0, 7500)],
    '3': [('Gasto por luz, agua y teléfono', 'Gas', 5000, 0), ('Cuentas por pagar diversas', 'Pas', 0, 5000)],
    '4': [('Cuentas por cobrar comerciales', 'Act', 90000, 0), ('Efectivo', 'Act', 0, 90000)],
    '5': [('Efectivo', 'Act', 10000, 0), ('Inversiones en valores de corto plazo', 'Act', 0, 10000)],
    '6': [('Gasto por seguros', 'Gas', 12000, 0), ('Seguros pagados por adelantado', 'Act', 0, 12000)],
    '7': [('Gasto por depreciación de inmuebles', 'Gas', DEP_INM, 0), ('Depreciación acumulada de inmuebles', 'Act-', 0, DEP_INM)],
    '8': [('Gasto por depreciación de maquinaria y equipos', 'Gas', DEP_MAQ, 0),
          ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, DEP_MAQ)],
    '9': [('Compras', 'CCV', 40000, 0), ('Fletes y seguros sobre compras', 'CCV', 3000, 0), ('Efectivo', 'Act', 0, 43000)],
    '10': [('Cuentas por cobrar comerciales', 'Act', 30000, 0), ('Ventas', 'Ing', 0, 30000)],
    '11': [('Pérdida por robo de mercadería', 'Gas', 4000, 0), ('Mercadería', 'Act', 0, 4000)],
    '12a': [('Efectivo', 'Act', 15000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 15000)],
    '12b': [('Estimación de cobranza dudosa', 'Act-', 15000, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 15000)],
    '13': [('Estimación de cobranza dudosa', 'Act-', 10000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 10000)],
    '14': [('Costo de ventas', 'Gas', CH_CV, 0), ('Devoluciones y rebajas sobre compras', 'CCV', CH_DEV, 0),
           ('Descuentos por pronto pago obtenidos', 'CCV', CH_DESC, 0), ('Compras', 'CCV', 0, CH_COMP),
           ('Fletes y seguros sobre compras', 'CCV', 0, CH_FLE), ('Mercadería', 'Act', 0, CH_II - CH_IF)],
    '15': [('Resultados acumulados', 'Pn', 12000, 0), ('Efectivo', 'Act', 0, 12000)],
    '16': [('Resultados acumulados', 'Pn', 5000, 0), ('Capital social', 'Pn', 0, 5000)],
    '17': [('Gasto por cobranza dudosa', 'Gas', G_INC, 0), ('Estimación de cobranza dudosa', 'Act-', 0, G_INC)],
    '18': [('Gasto por amortización de intangibles', 'Gas', AMORT, 0), ('Amortización acumulada de intangibles', 'Act-', 0, AMORT)],
    '19': [('Descuentos por pronto pago obtenidos', 'CCV', 500, 0), ('Cuentas por pagar comerciales', 'Pas', 0, 500)],
    '20a': [('Efectivo', 'Act', 100000, 0), ('Préstamo por pagar (corto plazo)', 'Pas', 0, 100000)],
    '20b': [('Gasto por intereses', 'Gas', 500, 0), ('Intereses por pagar', 'Pas', 0, 500)],
}


def A(k, glosa, src=AS_CH):
    return (k, src[k], glosa)


# ---------------------------------------------------------------- aj20 · correcciones de registros
s = paso(1, 'Leer el enunciado') + lect(
    '2. Los ' + u('ma', 'sueldos del año') + ' ascendieron a S/&nbsp;25&nbsp;000 y se ' + u('az', 'pagó correctamente') +
    ' ese monto (en libros figuran S/&nbsp;32&nbsp;500).<br>'
    '4. Una venta ' + u('az', 'al crédito') + ' de S/&nbsp;90&nbsp;000 se registró ' + u('az', 'debitando efectivo') + '.<br>'
    '5. Una compra de ' + u('az', 'inversiones') + ' al contado de S/&nbsp;5&nbsp;000 se registró por S/&nbsp;15&nbsp;000.<br>'
    '10. Una ' + u('ve', 'venta al crédito') + ' de S/&nbsp;30&nbsp;000 no se registró.<br>'
    '19. Los ' + u('na', 'descuentos por pronto pago obtenidos') + ' del año fueron S/&nbsp;10&nbsp;000 (en libros: '
    'S/&nbsp;10&nbsp;500); la salida de efectivo registrada (S/&nbsp;50&nbsp;000) es correcta.')
s += paso(2, 'La regla: comparar lo registrado con lo correcto') + p(
    'Para corregir, escribe el asiento que hizo el contador y el que debió hacer; el ajuste es la diferencia, cuenta por cuenta.')
s += '<p><b>Ítem 2.</b> Gasto en libros 32&nbsp;500 contra 25&nbsp;000 reales: sobra 7&nbsp;500 de gasto. Como lo pagado de verdad '\
     'fue 25&nbsp;000, la salida de efectivo registrada también está inflada en 7&nbsp;500: se devuelve al efectivo.</p>'
s += cmp_tab([('Gasto por sueldos', 32500, ''), ('Efectivo', '', 32500)], [('Gasto por sueldos', 25000, ''), ('Efectivo', '', 25000)])
s += '<p><b>Ítem 4.</b> Debió ser cuentas por cobrar y no efectivo; las ventas están bien.</p>'
s += cmp_tab([('Efectivo', 90000, ''), ('Ventas', '', 90000)], [('Cuentas por cobrar comerciales', 90000, ''), ('Ventas', '', 90000)])
s += '<p><b>Ítem 5.</b> Sobran 10&nbsp;000 en inversiones y faltan 10&nbsp;000 en efectivo.</p>'
s += '<p><b>Ítem 19.</b> Al pagar a un proveedor se registró: cuentas por pagar al debe por 60&nbsp;500, efectivo 50&nbsp;000 '\
     'y descuento 10&nbsp;500. Lo correcto era 60&nbsp;000 / 50&nbsp;000 / 10&nbsp;000. Como el efectivo está bien, la diferencia '\
     'de 500 está en el descuento (sobra) y en cuentas por pagar (se rebajó de más).</p>'
s += paso(3, 'Los asientos') + asiento([
    A('2', 'Por el exceso de 7&nbsp;500 registrado en sueldos pagados (32&nbsp;500 − 25&nbsp;000).'),
    A('4', 'Por la venta al crédito registrada como venta al contado.'),
    A('5', 'Por la compra de inversiones registrada por 15&nbsp;000 en vez de 5&nbsp;000.'),
    A('10', 'Por la venta al crédito omitida.'),
    A('19', 'Por los descuentos por pronto pago obtenidos registrados en exceso (10&nbsp;500 − 10&nbsp;000).'),
])
s += nota('Los descuentos por pronto pago <b>obtenidos</b> (los que nos da el proveedor) son CCV en el curso: restan en el '
          'costo de ventas. El enunciado los llama «ingreso por descuentos por pronto pago»; el monto del ajuste es el mismo.')
AJ_EJ += ej('aj20', 'El Chamo Veloz · correcciones de registros equivocados (ítems 2, 4, 5, 10 y 19)', 1,
            CH_INTRO + CH_TAB + items(CH_IT, [2, 4, 5, 10, 19]), s,
            'Efectivo / Gasto por sueldos 7&nbsp;500; CxC / Efectivo 90&nbsp;000; Efectivo / Inversiones 10&nbsp;000; '
            'CxC / Ventas 30&nbsp;000; Descuentos obtenidos / Cuentas por pagar comerciales 500.', 'ok', 't-aj-err')

# ---------------------------------------------------------------- aj21 · devengados
s = paso(1, 'Leer el enunciado') + lect(
    '3. Los ' + u('ma', 'gastos de luz, agua y teléfono de diciembre') + ' (S/&nbsp;5&nbsp;000) ' + u('na', 'se pagarán el próximo año') +
    ' y no están registrados.<br>6. Los ' + u('az', 'seguros pagados por adelantado') + ' se consumen a razón de S/&nbsp;12&nbsp;000 '
    'al año (se compraron en 2021).<br>20. El 1 de diciembre se obtuvo un ' + u('na', 'préstamo') + ' de S/&nbsp;100&nbsp;000 que se '
    'paga en cuotas bimestrales durante 2023, con ' + u('ma', 'interés de S/&nbsp;500 al mes') + ' que se paga con las cuotas. '
    'Nada está registrado.')
s += paso(2, 'Qué devenga en 2022') + ul([
    'Luz, agua y teléfono de diciembre: es gasto de 2022 aunque se pague en 2023 → gasto contra una cuenta por pagar.',
    'Seguro: lo que se consume en el año (12&nbsp;000) pasa del activo al gasto. El saldo de 36&nbsp;000 queda en 24&nbsp;000 '
    '(dos años más de cobertura).',
    'Préstamo: primero se registra la entrada del dinero. Todo se paga dentro de 2023, así que es pasivo <b>corriente</b>. '
    'El interés de diciembre (1 mes × 500) ya se devengó aunque se pague en enero.'])
s += paso(3, 'Los asientos') + asiento([
    A('3', 'Por el gasto de luz, agua y teléfono de diciembre pendiente de pago.'),
    A('6', 'Por el seguro consumido en 2022.'),
    A('20a', 'Por el préstamo recibido el 1 de diciembre, pagadero en 2023.'),
    A('20b', 'Por el interés devengado de diciembre (1 × 500).'),
])
AJ_EJ += ej('aj21', 'El Chamo Veloz · gastos devengados, seguro y préstamo (ítems 3, 6 y 20)', 1,
            p('El Chamo Veloz, año 2022. Registra los ajustes de estos ítems:') + items(CH_IT, [3, 6, 20]) + CH_NOTA, s,
            'Gasto LAT / CxP 5&nbsp;000; Gasto por seguros / Seguros pagados por adelantado 12&nbsp;000; '
            'Efectivo / Préstamo por pagar 100&nbsp;000; Gasto por intereses / Intereses por pagar 500.', 'ok', 't-aj-acum t-aj-dif')

# ---------------------------------------------------------------- aj22 · activo fijo
s = paso(1, 'Leer el enunciado') + lect(
    '1. El 20 de marzo se ' + u('az', 'vendió el vehículo al crédito') + ' con una ' + u('ve', 'ganancia del 50&nbsp;%') +
    '; no se registró. Los vehículos se deprecian 10&nbsp;% anual.<br>7. Inmuebles: 5&nbsp;% anual.<br>8. Maquinaria y equipos: '
    + u('az', 'valor de rescate S/&nbsp;20&nbsp;000') + ' y 15&nbsp;% anual.<br>18. Intangibles: 10&nbsp;% anual.')
s += paso(2, 'Venta del vehículo: primero la depreciación hasta la venta') + p(
    'Antes de dar de baja un activo se registra su depreciación del año hasta la fecha de venta. Se vendió el 20 de marzo y, '
    'como en el solucionario (y en el ejercicio de Tennis Plaza), se cuenta el mes de la venta completo: enero a marzo = 3 meses.')
s += calc([('Depreciación de enero a marzo: 36&nbsp;300 × 10&nbsp;% × 3/12', V_DEP),
           ('Depreciación acumulada al vender: 3&nbsp;630 + 907.50', V_DA, 'sub'),
           ('Valor neto en libros: 36&nbsp;300 − 4&nbsp;537.50', V_VNL, 'sub'),
           ('Precio de venta (ganancia del 50&nbsp;% sobre el valor en libros): 31&nbsp;762.50 × 1.5', V_PRECIO),
           ('Ganancia por venta: 47&nbsp;643.75 − 31&nbsp;762.50', V_GAN, 'tot')])
s += p('Se vendió al crédito, pero no es mercadería: la cuenta es <b>cuentas por cobrar diversas</b>, no comerciales. '
       'Con la venta, la cuenta Vehículos queda en cero: ya no hay depreciación de vehículos por el resto del año.')
s += paso(3, 'Depreciación y amortización del año') + calc([
    ('Inmuebles: 1&nbsp;000&nbsp;000 × 5&nbsp;%', DEP_INM),
    ('Maquinaria: (1&nbsp;200&nbsp;000 − 20&nbsp;000) × 15&nbsp;%', DEP_MAQ),
    ('Intangibles: 50&nbsp;000 × 10&nbsp;%', AMORT)])
s += p('El valor de rescate se resta <b>antes</b> de aplicar la tasa: (costo − valor residual) × tasa.')
s += paso(4, 'Los asientos') + asiento([
    A('1a', 'Por la depreciación del vehículo de enero a marzo (36&nbsp;300 × 10&nbsp;% × 3/12).'),
    A('1b', 'Por la venta al crédito del vehículo con ganancia (valor en libros 31&nbsp;762.50).'),
    A('7', 'Por la depreciación de inmuebles del año.'),
    A('8', 'Por la depreciación de maquinaria y equipos ((1&nbsp;200&nbsp;000 − 20&nbsp;000) × 15&nbsp;%).'),
    A('18', 'Por la amortización de intangibles del año.'),
])
AJ_EJ += ej('aj22', 'El Chamo Veloz · venta del vehículo, depreciación y amortización (ítems 1, 7, 8 y 18)', 2,
            p('El Chamo Veloz, año 2022. Registra los ajustes de estos ítems:') + items(CH_IT, [1, 7, 8, 18]) + CH_NOTA, s,
            'Depreciación del vehículo 907.50; venta: CxC diversas 47&nbsp;643.75 y DA 4&nbsp;537.50 / Vehículos 36&nbsp;300 y '
            'ganancia 15&nbsp;881.25; depreciación de inmuebles 50&nbsp;000; de maquinaria 177&nbsp;000; amortización 5&nbsp;000.',
            'ok', 't-aj-dep')

# ---------------------------------------------------------------- aj23 · cobranza dudosa
s = paso(1, 'Leer el enunciado') + lect(
    '12. Se ' + u('az', 'cobra una cuenta provisionada el año anterior') + ' por S/&nbsp;15&nbsp;000.<br>13. Se ' +
    u('az', 'castiga una cuenta provisionada') + ' por S/&nbsp;10&nbsp;000.<br>17. El ' + u('ma', 'gasto por incobrables del año') +
    ' es el 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.')
s += paso(2, 'Ítem 12: cobro de una cuenta provisionada en otro año') + p(
    'Son dos asientos: el cobro (efectivo contra cuentas por cobrar) y la reversión de la estimación. Como la estimación se '
    'hizo el año pasado, el gasto de ese año ya se cerró: no se puede «devolver» el gasto. Se reconoce un '
    '<b>ingreso por recupero</b> en el estado de resultados de este año.')
s += paso(3, 'Ítem 13: castigo') + p('Castigar es dar de baja la cuenta incobrable: se usa la estimación ya creada. '
                                      'No hay gasto nuevo (el gasto se reconoció al estimar).')
s += paso(4, 'Ítem 17: el gasto del año') + calc([
    ('Cuentas por cobrar comerciales del balance', 340000),
    ('+ venta al crédito mal registrada (ítem 4)', 90000),
    ('+ venta al crédito omitida (ítem 10)', 30000),
    ('− cobro de la cuenta provisionada (ítem 12)', -15000),
    ('− castigo (ítem 13)', -10000),
    ('Saldo final de cuentas por cobrar comerciales', CXC_FIN, 'sub'),
    ('Gasto del año: 435&nbsp;000 × 5&nbsp;%', G_INC, 'tot')])
s += p('La venta del vehículo (ítem 1) <b>no</b> entra: es una cuenta por cobrar diversa, no comercial. Ojo con la redacción: '
       'aquí el enunciado dice que el <b>gasto</b> es el 5&nbsp;%. Si dijera «la estimación debe ser el 5&nbsp;%», el ajuste sería '
       'la estimación requerida menos el saldo que ya tiene la cuenta.')
s += paso(5, 'Los asientos') + asiento([
    A('12a', 'Por el cobro de la cuenta provisionada el año anterior.'),
    A('12b', 'Por la reversión de la estimación de una cuenta de otro año: ingreso por recupero.'),
    A('13', 'Por el castigo de una cuenta ya provisionada.'),
    A('17', 'Por el gasto por cobranza dudosa del año (5&nbsp;% de 435&nbsp;000).'),
])
s += nota('Con estas cifras la estimación no alcanza: tenía 3&nbsp;600 y se le restan 15&nbsp;000 y 10&nbsp;000, así que antes del '
          'ítem 17 tendría saldo deudor (y al final solo 350). En la hoja de trabajo de la semana 10 el mismo caso aparece con '
          '1&nbsp;500 y 1&nbsp;000. Aquí respetamos el enunciado; en un examen, los datos sí serán coherentes.')
AJ_EJ += ej('aj23', 'El Chamo Veloz · cobranza dudosa: recupero, castigo y gasto del año (ítems 12, 13 y 17)', 2,
            p('El Chamo Veloz, año 2022. Registra los ajustes de estos ítems:') + items(CH_IT, [12, 13, 17]) + CH_NOTA, s,
            'Efectivo / CxC 15&nbsp;000 y Estimación / Ingreso por recupero 15&nbsp;000; Estimación / CxC 10&nbsp;000; '
            'Gasto por cobranza dudosa / Estimación 21&nbsp;750.', 'bad', 't-aj-cd',
            err='en el ítem 12 abona la reversión de la estimación a <b>utilidades retenidas</b>. En el curso, el cobro de una '
                'cuenta provisionada en otro año se reconoce como <b>ingreso por recupero</b> (Ing) del año. Además no indica el '
                'elemento de ninguna cuenta.')
ERR_AJ.append(('El Chamo Veloz, ítem 12 (cobro de cuenta provisionada el año anterior)',
               'Estimación (provisión) / Utilidades retenidas 15&nbsp;000',
               'Estimación de cobranza dudosa (Act-) / Ingreso por recupero (Ing) 15&nbsp;000'))

# ---------------------------------------------------------------- aj24 · mercadería y costo de ventas
s = paso(1, 'Leer el enunciado') + lect(
    '9. No se registró una ' + u('az', 'compra al contado') + ' de S/&nbsp;40&nbsp;000 con fletes de S/&nbsp;3&nbsp;000; la mercadería '
    'llegó el 31 de diciembre.<br>11. Hubo una ' + u('ma', 'pérdida por robo de mercadería') + ' de S/&nbsp;4&nbsp;000, no registrada.'
    '<br>14. El ' + u('az', 'inventario final físico') + ' es S/&nbsp;8&nbsp;900.')
s += paso(2, 'Ítems 9 y 11') + p(
    'La compra omitida va a Compras y Fletes (sistema periódico), contra efectivo. El solucionario la pasa primero por '
    '«mercadería en tránsito» y luego la saca; como llegó el mismo 31 de diciembre, el efecto es el mismo que un solo asiento.',
    'El robo es un gasto (pérdida) y sale de la cuenta Mercadería, que queda en 30&nbsp;000 − 4&nbsp;000 = 26&nbsp;000.')
s += paso(3, 'Ítem 14: costo de ventas con los saldos ya ajustados') + calc([
    ('Mercadería antes del ajuste (30&nbsp;000 − 4&nbsp;000 del robo)', CH_II),
    ('+ Compras (912&nbsp;000 + 40&nbsp;000)', CH_COMP),
    ('+ Fletes y seguros sobre compras (15&nbsp;000 + 3&nbsp;000)', CH_FLE),
    ('− Devoluciones y rebajas sobre compras', -CH_DEV),
    ('− Descuentos por pronto pago obtenidos (10&nbsp;500 − 500 del ítem 19)', -CH_DESC),
    ('− Inventario final físico', -CH_IF),
    ('Costo de ventas', CH_CV, 'tot')])
s += p('Mercadería pasa de 26&nbsp;000 a 8&nbsp;900: se abona la diferencia, 17&nbsp;100. Compras y fletes se cierran por su saldo '
       '(al haber); devoluciones y descuentos obtenidos, que tienen saldo acreedor, se cierran al debe.')
s += paso(4, 'Los asientos') + asiento([
    A('9', 'Por la compra al contado y sus fletes no registrados.'),
    A('11', 'Por la pérdida por robo de mercadería.'),
    A('14', 'Por el costo de ventas del año (inventario final 8&nbsp;900).'),
])
AJ_EJ += ej('aj24', 'El Chamo Veloz · compra omitida, robo y costo de ventas (ítems 9, 11 y 14)', 2,
            p('El Chamo Veloz, año 2022. Registra los ajustes de estos ítems (para el 14 usa también el ítem 19):') + items(CH_IT, [9, 11, 14, 19]) + CH_NOTA,
            s, 'Costo de ventas S/&nbsp;962&nbsp;900; Mercadería se abona por 17&nbsp;100.', 'bad', 't-aj-cv t-aj-err',
            err='calcula el costo de ventas en <b>972&nbsp;900</b> porque deja los descuentos por pronto pago obtenidos (10&nbsp;000) '
                'como ingreso. Con el criterio del curso son CCV y restan en el costo: <b>962&nbsp;900</b>. La utilidad no cambia, '
                'pero el costo de ventas y la utilidad bruta sí.')
ERR_AJ.append(('El Chamo Veloz, ítem 14 (costo de ventas)', 'Costo de ventas 972&nbsp;900; descuentos obtenidos como ingreso',
               'Costo de ventas 962&nbsp;900: los descuentos obtenidos (10&nbsp;000) son CCV y se cierran en el asiento del costo'))

# ---------------------------------------------------------------- aj25 · patrimonio
s = paso(1, 'Leer el enunciado') + lect(
    '15. Los accionistas ' + u('mo', 'reparten dividendos') + ' por S/&nbsp;12&nbsp;000, ' + u('az', 'pagados en efectivo') +
    '; no se registró.<br>16. Se ' + u('mo', 'capitalizan utilidades') + ' por S/&nbsp;5&nbsp;000; no se registró.')
s += paso(2, 'Qué cuentas se mueven') + ul([
    'Los dividendos salen de las utilidades acumuladas: <b>no son gasto</b>. Como ya se pagaron, la contrapartida es efectivo '
    '(si solo se hubieran acordado, sería dividendos por pagar).',
    'Capitalizar es pasar utilidades al capital: baja resultados acumulados y sube capital social. El patrimonio total no cambia.'])
s += paso(3, 'Los asientos') + asiento([
    A('15', 'Por los dividendos pagados en efectivo.'),
    A('16', 'Por la capitalización de utilidades.'),
])
AJ_EJ += ej('aj25', 'El Chamo Veloz · dividendos pagados y capitalización de utilidades (ítems 15 y 16)', 1,
            p('El Chamo Veloz, año 2022. Registra los ajustes de estos ítems:') + items(CH_IT, [15, 16]) + CH_NOTA, s,
            'Resultados acumulados / Efectivo 12&nbsp;000; Resultados acumulados / Capital social 5&nbsp;000.', 'ok', 't-aj-err')


# ================================================================ ejemplos similares (El Chamo Veloz)
# ex-aj20-1 · correcciones
s = paso(1, 'Leer el enunciado') + lect(
    'a) Una ' + u('az', 'venta al crédito') + ' de S/&nbsp;12&nbsp;000 se registró como venta al contado.<br>'
    'b) Los ' + u('ma', 'alquileres pagados') + ' del año fueron S/&nbsp;18&nbsp;000 y se pagó eso, pero se registró '
    'S/&nbsp;21&nbsp;000 de gasto y de salida de efectivo.<br>'
    'c) Una compra de ' + u('az', 'inversiones') + ' al contado de S/&nbsp;3&nbsp;000 se registró por S/&nbsp;8&nbsp;000.<br>'
    'd) Se omitió una ' + u('ve', 'venta al crédito') + ' de S/&nbsp;7&nbsp;500.<br>'
    'e) Al pagar a un proveedor se registró un ' + u('na', 'descuento obtenido') + ' de S/&nbsp;2&nbsp;700 cuando fue S/&nbsp;2&nbsp;400; '
    'el efectivo pagado está bien.')
s += paso(2, 'La diferencia entre lo registrado y lo correcto') + ul([
    'a) Sobra efectivo y falta cuentas por cobrar: 12&nbsp;000.',
    'b) Sobra gasto 21&nbsp;000 − 18&nbsp;000 = 3&nbsp;000 y falta ese efectivo.',
    'c) Sobran 8&nbsp;000 − 3&nbsp;000 = 5&nbsp;000 de inversiones; faltan en efectivo.',
    'd) Falta todo el asiento.',
    'e) Sobran 300 de descuento; cuentas por pagar se rebajó 300 de más.'])
s += paso(3, 'Los asientos') + asiento([
    ('a', [('Cuentas por cobrar comerciales', 'Act', 12000, 0), ('Efectivo', 'Act', 0, 12000)], 'Por la venta al crédito registrada al contado.'),
    ('b', [('Efectivo', 'Act', 3000, 0), ('Gasto por alquileres', 'Gas', 0, 3000)], 'Por el exceso registrado en alquileres pagados.'),
    ('c', [('Efectivo', 'Act', 5000, 0), ('Inversiones en valores de corto plazo', 'Act', 0, 5000)], 'Por la compra de inversiones registrada en exceso.'),
    ('d', [('Cuentas por cobrar comerciales', 'Act', 7500, 0), ('Ventas', 'Ing', 0, 7500)], 'Por la venta al crédito omitida.'),
    ('e', [('Descuentos por pronto pago obtenidos', 'CCV', 300, 0), ('Cuentas por pagar comerciales', 'Pas', 0, 300)],
     'Por el descuento obtenido registrado en exceso.'),
])
AJ_EX += ex('aj20', 1, 'Cinco correcciones de registro (cifras nuevas)', 1,
            p('Una distribuidora revisa sus registros del año y encuentra estos errores. Haz los asientos de ajuste.'), s,
            'CxC/Efectivo 12&nbsp;000; Efectivo/Alquileres 3&nbsp;000; Efectivo/Inversiones 5&nbsp;000; CxC/Ventas 7&nbsp;500; '
            'Descuentos obtenidos/CxP 300.', teo='t-aj-err')

# ex-aj21-1 · devengados
s = paso(1, 'Leer el enunciado') + lect(
    'a) El ' + u('ma', 'consumo de luz y agua de diciembre') + ', S/&nbsp;2&nbsp;800, ' + u('na', 'se pagará en enero') + '.<br>'
    'b) El ' + u('az', 'seguro pagado por adelantado') + ' (saldo S/&nbsp;18&nbsp;000) se consume a S/&nbsp;6&nbsp;000 por año.<br>'
    'c) El 1 de noviembre se recibió un ' + u('na', 'préstamo') + ' de S/&nbsp;60&nbsp;000 a pagar en 10 meses, con '
    + u('ma', 'interés de S/&nbsp;400 al mes') + ' pagadero con las cuotas. Nada se registró.')
s += paso(2, 'Cálculos') + calc([('Interés devengado: noviembre y diciembre = 2 × 400', 800),
                                  ('Seguro que queda como activo: 18&nbsp;000 − 6&nbsp;000', 12000)])
s += paso(3, 'Los asientos') + asiento([
    ('a', [('Gasto por luz, agua y teléfono', 'Gas', 2800, 0), ('Cuentas por pagar diversas', 'Pas', 0, 2800)], 'Por el consumo de diciembre pendiente de pago.'),
    ('b', [('Gasto por seguros', 'Gas', 6000, 0), ('Seguros pagados por adelantado', 'Act', 0, 6000)], 'Por el seguro consumido en el año.'),
    ('c1', [('Efectivo', 'Act', 60000, 0), ('Préstamo por pagar (corto plazo)', 'Pas', 0, 60000)], 'Por el préstamo recibido (se paga en menos de 12 meses).'),
    ('c2', [('Gasto por intereses', 'Gas', 800, 0), ('Intereses por pagar', 'Pas', 0, 800)], 'Por el interés de noviembre y diciembre.'),
])
AJ_EX += ex('aj21', 1, 'Servicio por pagar, seguro y préstamo con intereses', 1,
            p('Haz los ajustes al 31 de diciembre.'), s,
            'Gasto LAT 2&nbsp;800; gasto por seguros 6&nbsp;000; préstamo 60&nbsp;000; intereses 800.', teo='t-aj-acum')

# ex-aj22-1 · venta de vehículo y depreciaciones
e_dep = dep(48000, 0, tasa=0.10, meses=5)
e_da = r2(9600 + e_dep)
e_vnl = r2(48000 - e_da)
e_pre = r2(e_vnl * 1.2)
e_gan = r2(e_pre - e_vnl)
e_maq = dep(600000, 40000, tasa=0.12)
e_int = r2(30000 * 0.20)
assert (e_dep, e_da, e_vnl, e_pre, e_gan, e_maq, e_int) == (2000, 11600, 36400, 43680, 7280, 67200, 6000)
s = paso(1, 'Leer el enunciado') + lect(
    'a) El 10 de mayo se ' + u('az', 'vendió al crédito un vehículo') + ' (costo S/&nbsp;48&nbsp;000, depreciación acumulada al 1 de '
    'enero S/&nbsp;9&nbsp;600, 10&nbsp;% anual) con una ' + u('ve', 'ganancia del 20&nbsp;%') + ' sobre su valor en libros.<br>'
    'b) Maquinaria: costo S/&nbsp;600&nbsp;000, ' + u('az', 'valor de rescate S/&nbsp;40&nbsp;000') + ', 12&nbsp;% anual.<br>'
    'c) Intangibles: S/&nbsp;30&nbsp;000, 20&nbsp;% anual.')
s += paso(2, 'Cálculos') + calc([
    ('Depreciación enero–mayo (se cuenta mayo): 48&nbsp;000 × 10&nbsp;% × 5/12', e_dep),
    ('Depreciación acumulada al vender: 9&nbsp;600 + 2&nbsp;000', e_da),
    ('Valor en libros: 48&nbsp;000 − 11&nbsp;600', e_vnl, 'sub'),
    ('Precio: 36&nbsp;400 × 1.2', e_pre),
    ('Ganancia: 43&nbsp;680 − 36&nbsp;400', e_gan, 'sub'),
    ('Maquinaria: (600&nbsp;000 − 40&nbsp;000) × 12&nbsp;%', e_maq),
    ('Intangibles: 30&nbsp;000 × 20&nbsp;%', e_int)])
s += paso(3, 'Los asientos') + asiento([
    ('a1', [('Gasto por depreciación de vehículos', 'Gas', e_dep, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, e_dep)],
     'Por la depreciación del vehículo hasta la venta.'),
    ('a2', [('Cuentas por cobrar diversas', 'Act', e_pre, 0), ('Depreciación acumulada de vehículos', 'Act-', e_da, 0),
            ('Vehículos', 'Act', 0, 48000), ('Ganancia por venta de activo fijo', 'Ing', 0, e_gan)], 'Por la venta al crédito del vehículo.'),
    ('b', [('Gasto por depreciación de maquinaria y equipos', 'Gas', e_maq, 0),
           ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, e_maq)], 'Por la depreciación de la maquinaria.'),
    ('c', [('Gasto por amortización de intangibles', 'Gas', e_int, 0), ('Amortización acumulada de intangibles', 'Act-', 0, e_int)],
     'Por la amortización del año.'),
])
AJ_EX += ex('aj22', 1, 'Venta de un vehículo con ganancia y depreciaciones con valor de rescate', 2,
            p('Registra los ajustes al 31 de diciembre.'), s,
            'Ganancia por venta S/&nbsp;7&nbsp;280; depreciación de maquinaria 67&nbsp;200; amortización 6&nbsp;000.', teo='t-aj-dep')

# ex-aj23-1 · cobranza dudosa (gasto como % de las CxC)
e_cxc = 280000 - 4000 - 3000
e_g = r2(e_cxc * 0.04)
assert e_g == 10920
s = paso(1, 'Leer el enunciado') + lect(
    'Cuentas por cobrar comerciales S/&nbsp;280&nbsp;000; estimación S/&nbsp;18&nbsp;000.<br>a) Se ' +
    u('az', 'cobró una cuenta provisionada el año anterior') + ' por S/&nbsp;4&nbsp;000.<br>b) Se ' + u('az', 'castigó') +
    ' una cuenta provisionada de S/&nbsp;3&nbsp;000.<br>c) El ' + u('ma', 'gasto por cobranza dudosa del año') +
    ' es el 4&nbsp;% del saldo final de cuentas por cobrar.')
s += paso(2, 'Cálculo') + calc([('Cuentas por cobrar finales: 280&nbsp;000 − 4&nbsp;000 − 3&nbsp;000', e_cxc),
                                 ('Gasto: 273&nbsp;000 × 4&nbsp;%', e_g, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('a1', [('Efectivo', 'Act', 4000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 4000)], 'Por el cobro.'),
    ('a2', [('Estimación de cobranza dudosa', 'Act-', 4000, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 4000)],
     'Por la reversión de la estimación de otro año.'),
    ('b', [('Estimación de cobranza dudosa', 'Act-', 3000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 3000)], 'Por el castigo.'),
    ('c', [('Gasto por cobranza dudosa', 'Gas', e_g, 0), ('Estimación de cobranza dudosa', 'Act-', 0, e_g)], 'Por el gasto del año (4&nbsp;%).'),
])
s += nota('Si la cuenta provisionada fuera <b>de este mismo año</b>, la reversión iría contra el gasto por cobranza dudosa '
          '(se anula un gasto que aún no se cerró), no contra un ingreso.')
AJ_EX += ex('aj23', 1, 'Recupero, castigo y gasto del año', 2, p('Haz los ajustes de cobranza dudosa.'), s,
            'Recupero 4&nbsp;000 (ingreso); castigo 3&nbsp;000; gasto 10&nbsp;920.', teo='t-aj-cd')

# ex-aj24-1 · costo de ventas con compra omitida y robo
e_ii = 45000 - 3000
e_cv = r2(e_ii + 620000 + 10000 - 6000 - 2500 - 38000)
assert e_cv == 625500
s = paso(1, 'Leer el enunciado') + lect(
    'Saldos: Mercadería S/&nbsp;45&nbsp;000; Compras S/&nbsp;600&nbsp;000; Fletes S/&nbsp;9&nbsp;000; Devoluciones sobre compras '
    'S/&nbsp;6&nbsp;000; Descuentos obtenidos S/&nbsp;2&nbsp;500.<br>a) No se registró una ' + u('az', 'compra al contado') +
    ' de S/&nbsp;20&nbsp;000 con flete de S/&nbsp;1&nbsp;000.<br>b) ' + u('ma', 'Robo de mercadería') + ' por S/&nbsp;3&nbsp;000.<br>'
    'c) ' + u('az', 'Inventario final físico') + ': S/&nbsp;38&nbsp;000.')
s += paso(2, 'Costo de ventas') + calc([
    ('Mercadería después del robo: 45&nbsp;000 − 3&nbsp;000', e_ii), ('+ Compras: 600&nbsp;000 + 20&nbsp;000', 620000),
    ('+ Fletes: 9&nbsp;000 + 1&nbsp;000', 10000), ('− Devoluciones sobre compras', -6000), ('− Descuentos obtenidos', -2500),
    ('− Inventario final', -38000), ('Costo de ventas', e_cv, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('a', [('Compras', 'CCV', 20000, 0), ('Fletes y seguros sobre compras', 'CCV', 1000, 0), ('Efectivo', 'Act', 0, 21000)], 'Por la compra omitida.'),
    ('b', [('Pérdida por robo de mercadería', 'Gas', 3000, 0), ('Mercadería', 'Act', 0, 3000)], 'Por el robo.'),
    ('c', [('Costo de ventas', 'Gas', e_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 6000, 0),
           ('Descuentos por pronto pago obtenidos', 'CCV', 2500, 0), ('Compras', 'CCV', 0, 620000),
           ('Fletes y seguros sobre compras', 'CCV', 0, 10000), ('Mercadería', 'Act', 0, 4000)],
     'Por el costo de ventas (Mercadería de 42&nbsp;000 a 38&nbsp;000).'),
])
AJ_EX += ex('aj24', 1, 'Costo de ventas después de una compra omitida y un robo', 2, p('Registra los ajustes y el costo de ventas.'), s,
            'Costo de ventas S/&nbsp;625&nbsp;500; Mercadería se abona por 4&nbsp;000.', teo='t-aj-cv')

# ex-aj25-1 · patrimonio
s = paso(1, 'Leer el enunciado') + lect(
    'a) Se ' + u('mo', 'pagaron dividendos') + ' en efectivo por S/&nbsp;8&nbsp;000; no se registró.<br>b) La junta ' +
    u('mo', 'acordó dividendos') + ' por S/&nbsp;5&nbsp;000 que ' + u('na', 'se pagarán en febrero') + '.<br>c) Se ' +
    u('mo', 'capitalizaron utilidades') + ' por S/&nbsp;20&nbsp;000.')
s += paso(2, 'Los asientos') + asiento([
    ('a', [('Resultados acumulados', 'Pn', 8000, 0), ('Efectivo', 'Act', 0, 8000)], 'Por los dividendos pagados.'),
    ('b', [('Resultados acumulados', 'Pn', 5000, 0), ('Dividendos por pagar', 'Pas', 0, 5000)], 'Por los dividendos acordados y no pagados.'),
    ('c', [('Resultados acumulados', 'Pn', 20000, 0), ('Capital social', 'Pn', 0, 20000)], 'Por la capitalización de utilidades.'),
])
s += p('Ninguno de los tres toca el estado de resultados: los dividendos son reparto de utilidades, no gasto.')
AJ_EX += ex('aj25', 1, 'Dividendos pagados, dividendos por pagar y capitalización', 1, p('Registra las omisiones.'), s,
            'Resultados acumulados se carga por 8&nbsp;000, 5&nbsp;000 y 20&nbsp;000.', teo='t-aj-err')


# ================================================================ hoja de trabajo: utilidades
def short(n):
    return n.split(' (')[0]


def ws_rows(base, entries, ra_names=('Resultados acumulados',)):
    """base: filas (cuenta, e, d, h, sd, sa); entries: lista de filas de asiento [(cta, e, debe, haber), ...].
    Devuelve (filas para ws, nets{nombre corto: saldo deudor(+)/acreedor(-)}, elems{nombre: e}, orden)."""
    rows, idx = [], {}
    for c in base:
        nm = short(c[0])
        idx[nm] = len(rows)
        rows.append(dict(c=nm, e=c[1], d=c[2], h=c[3], sd=c[4], sa=c[5], ad=0, ah=0, ra=nm in ra_names))
    for fil in entries:
        for cta, e, dv, hv in fil:
            nm = short(cta)
            if nm not in idx:
                idx[nm] = len(rows)
                rows.append(dict(c=nm, e=e, d=0, h=0, sd=0, sa=0, ad=0, ah=0, nueva=True, ra=nm in ra_names))
            r = rows[idx[nm]]
            assert r['e'] == e, (nm, r['e'], e)
            r['ad'] = r2(r['ad'] + (dv or 0))
            r['ah'] = r2(r['ah'] + (hv or 0))
    nets = {r['c']: r2(r['sd'] - r['sa'] + r['ad'] - r['ah']) for r in rows}
    elems = {r['c']: r['e'] for r in rows}
    return rows, nets, elems, [r['c'] for r in rows]


def cierre_entries(nets, elems, order, irv, un, res, div=0, ra_fin=0, rl='Reserva legal', ra='Resultados acumulados',
                   ra_ini=None, rl_prev=0, start=1):
    """Asientos de cierre en el orden del curso. Devuelve lista de entradas para asiento()."""
    E = []
    n = start
    E.append(('x%d' % n, [('Gasto por impuesto a la renta', 'Gas', irv, 0), ('Impuesto a la renta por pagar', 'Pas', 0, irv)],
              'Por el impuesto a la renta del ejercicio.')); n += 1
    gas = [(c, nets[c]) for c in order if elems[c] in ('Gas',) and nets[c] > 0]
    tg = r2(sum(v for _, v in gas) + irv)
    E.append(('x%d' % n, [('Resultado del ejercicio', '', tg, 0)] + [(c, 'Gas', 0, v) for c, v in gas] +
              [('Gasto por impuesto a la renta', 'Gas', 0, irv)], 'Por el cierre de las cuentas de gasto.')); n += 1
    ing = [(c, -nets[c]) for c in order if elems[c] == 'Ing' and nets[c] < 0]
    ingm = [(c, nets[c]) for c in order if elems[c] == 'Ing-' and nets[c] > 0]
    ti = r2(sum(v for _, v in ing) - sum(v for _, v in ingm))
    E.append(('x%d' % n, [(c, 'Ing', v, 0) for c, v in ing] + [(c, 'Ing-', 0, v) for c, v in ingm] +
              [('Resultado del ejercicio', '', 0, ti)], 'Por el cierre de las cuentas de ingreso.')); n += 1
    assert abs(r2(ti - tg) - un) < 0.006, (ti, tg, un)
    E.append(('x%d' % n, [('Resultado del ejercicio', '', un, 0), (ra, 'Pn', 0, un)],
              'Por el traslado de la utilidad neta a resultados acumulados.')); n += 1
    if div:
        E.append(('x%d' % n, [(ra, 'Pn', div, 0), ('Dividendos por pagar', 'Pas', 0, div)], 'Por los dividendos declarados.')); n += 1
    if res:
        E.append(('x%d' % n, [(ra, 'Pn', res, 0), (rl, 'Pn', 0, res)], 'Por la reserva legal del ejercicio (10&nbsp;% de la utilidad neta).')); n += 1
    deb, hab = [], []
    for c in order:
        v = nets[c]
        if elems[c] in ('Gas', 'Ing', 'Ing-', 'CCV') or abs(v) < 0.005 or c == ra:
            continue
        if c == rl:
            v = r2(v - res)
        if v > 0:
            hab.append((c, elems[c], 0, v))
        else:
            deb.append((c, elems[c], -v, 0))
    deb.append(('Impuesto a la renta por pagar', 'Pas', irv, 0))
    if div:
        deb.append(('Dividendos por pagar', 'Pas', div, 0))
    if ra_fin > 0:
        deb.append((ra, 'Pn', ra_fin, 0))
    elif ra_fin < 0:
        hab.append((ra, 'Pn', 0, -ra_fin))
    E.append(('x%d' % n, deb + hab, 'Por el cierre de las cuentas del estado de situación financiera.'))
    return E


def esf_check(rows):
    """rows de eeff; comprueba ta = tpp (último valor de cada clave)."""
    d = {r[3]: r[1] for r in rows if len(r) > 3}
    assert abs(d['ta'] - d['tpp']) < 0.006, (d['ta'], d['tpp'])
    return rows


# ================================================================ bk20 · hoja de trabajo de El Chamo Veloz (balance constructivo 1)
CH_ORDER_KEYS = ['1a', '1b', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12a', '12b', '13', '19', '14', '15', '16',
                 '17', '18', '20a', '20b']
ch_rows, CHN, CHE, CHO = ws_rows(CH, [AS_CH[k] for k in CH_ORDER_KEYS])
CH_WS, CHD = ws('El Chamo Veloz', 'Hoja de trabajo (balance constructivo) al 31 de diciembre de 2022 · en soles', ch_rows,
                sumas=True, ir=0.295, reserva=dict(cap=1500000, previa=12500), check_id='bk20')
CH_UAI, CH_IR, CH_UN, CH_RES, CH_RAF = CHD['uai'], CHD['ir'], CHD['un'], CHD['res'], CHD['ra_fin']
assert CH_UAI == 765823.75, CH_UAI


def g(nets, c):
    return nets[c]


ch_vn = -CHN['Ventas']
ch_ub = r2(ch_vn - CHN['Costo de ventas'])
ch_gop = ['Gasto por sueldos', 'Gasto por luz, agua y teléfono', 'Gasto por seguros', 'Gasto por depreciación de vehículos',
          'Gasto por depreciación de inmuebles', 'Gasto por depreciación de maquinaria y equipos',
          'Gasto por amortización de intangibles', 'Gasto por cobranza dudosa', 'Pérdida por robo de mercadería']
ch_oi = ['Ganancia por venta de activo fijo', 'Ingreso por recupero de cuentas provisionadas']
ch_uop = r2(ch_ub - sum(CHN[c] for c in ch_gop) - sum(CHN[c] for c in ch_oi))
ch_uai = r2(ch_uop - CHN['Ingreso por intereses'] - CHN['Gasto por intereses'])
assert ch_uai == CH_UAI
CH_ER = eeff('El Chamo Veloz', 'Estado de resultados del 1 de enero al 31 de diciembre de 2022 · en soles', [
    ('Ventas', ch_vn, 'i1 c-ing'), ('Costo de ventas', -CHN['Costo de ventas'], 'i1 c-gas'), ('Utilidad bruta', ch_ub, 'sub'),
    ('Gastos de operación', None, 'grp')] + [(c, -CHN[c], 'i1 c-gas') for c in ch_gop] +
    [('Otros ingresos de operación', None, 'grp')] + [(c, -CHN[c], 'i1 c-ing') for c in ch_oi] +
    [('Utilidad operativa', ch_uop, 'sub'), ('Ingreso por intereses', -CHN['Ingreso por intereses'], 'i1 c-ing'),
     ('Gasto por intereses', -CHN['Gasto por intereses'], 'i1 c-gas'), ('Utilidad antes de impuestos', CH_UAI, 'sub'),
     ('Impuesto a la renta (29.5&nbsp;%)', -CH_IR, 'i1 c-gas'), ('Utilidad neta', CH_UN, 'tot')])
ch_ac = [('Efectivo', CHN['Efectivo']), ('Inversiones en valores de corto plazo', CHN['Inversiones en valores de corto plazo']),
         ('Cuentas por cobrar comerciales (neto de estimación: %s − %s)' % (fmt(CHN['Cuentas por cobrar comerciales']), fmt(-CHN['Estimación de cobranza dudosa'])),
          r2(CHN['Cuentas por cobrar comerciales'] + CHN['Estimación de cobranza dudosa'])),
         ('Cuentas por cobrar diversas', CHN['Cuentas por cobrar diversas']), ('Mercadería', CHN['Mercadería']),
         ('Seguros pagados por adelantado', CHN['Seguros pagados por adelantado'])]
ch_anc = [('Maquinaria y equipos (neto)', r2(CHN['Maquinaria y equipos'] + CHN['Depreciación acumulada de maquinaria y equipos'])),
          ('Inmuebles (neto)', r2(CHN['Inmuebles'] + CHN['Depreciación acumulada de inmuebles'])),
          ('Intangibles (neto)', r2(CHN['Intangibles'] + CHN['Amortización acumulada de intangibles']))]
ch_pc = [('Cuentas por pagar comerciales', -CHN['Cuentas por pagar comerciales']), ('Cuentas por pagar diversas', -CHN['Cuentas por pagar diversas']),
         ('Intereses por pagar', -CHN['Intereses por pagar']), ('Impuesto a la renta por pagar', CH_IR),
         ('Préstamo por pagar', -CHN['Préstamo por pagar'])]
ch_pn = [('Capital social', -CHN['Capital social']), ('Reserva legal', r2(-CHN['Reserva legal'] + CH_RES)), ('Resultados acumulados', CH_RAF)]


def esf_rows(ac, anc, pc, pnc, pn):
    tac, tanc = r2(sum(v for _, v in ac)), r2(sum(v for _, v in anc))
    tpc, tpnc, tpn = r2(sum(v for _, v in pc)), r2(sum(v for _, v in pnc)), r2(sum(v for _, v in pn))
    R = [('Activo corriente', None, 'grp')] + [(t, v, 'i1 c-act') for t, v in ac] + [('Total activo corriente', tac, 'sub')]
    if anc:
        R += [('Activo no corriente', None, 'grp')] + [(t, v, 'i1 c-act') for t, v in anc] + [('Total activo no corriente', tanc, 'sub')]
    R += [('Total activo', r2(tac + tanc), 'tot', 'ta'), ('Pasivo corriente', None, 'grp')] + [(t, v, 'i1 c-pas') for t, v in pc] + \
         [('Total pasivo corriente', tpc, 'sub')]
    if pnc:
        R += [('Pasivo no corriente', None, 'grp')] + [(t, v, 'i1 c-pas') for t, v in pnc] + [('Total pasivo no corriente', tpnc, 'sub')]
    R += [('Patrimonio', None, 'grp')] + [(t, v, 'i1 c-pn') for t, v in pn] + [('Total patrimonio', tpn, 'sub'),
                                                                               ('Total pasivo y patrimonio', r2(tpc + tpnc + tpn), 'tot', 'tpp')]
    return esf_check(R)


CH_ESF = eeff('El Chamo Veloz', 'Estado de situación financiera al 31 de diciembre de 2022 · en soles',
              esf_rows(ch_ac, ch_anc, ch_pc, [], ch_pn), check='ta=tpp')

s = paso(1, 'Leer el enunciado') + lect(
    'Hoja de trabajo con el ' + u('az', 'balance de sumas y saldos') + ' de El Chamo Veloz y los 20 ' + u('mo', 'ajustes') +
    ' del ejercicio 2 de la semana 9. Se pide terminar la hoja: saldos ajustados, ' + u('ve', 'estado de resultados') +
    ', ' + u('mo', 'resultados acumulados') + ' y ' + u('az', 'estado de situación financiera') +
    '. El solucionario usa un ' + u('ma', 'impuesto a la renta de 29.5&nbsp;%') + ' y ' + u('mo', 'reserva legal de 10&nbsp;%') + '.')
s += paso(2, 'Los ajustes que entran a la hoja') + p(
    'Son los asientos de los ejercicios de El Chamo Veloz (ítems 1 a 20), con el criterio del curso: el recupero del ítem 12 es '
    'ingreso, los descuentos obtenidos son CCV y se cierran en el costo de ventas (962&nbsp;900), y la compra del ítem 9 va '
    'directo a compras y fletes. Las cifras de los ítems 12, 13 y 17 son las del enunciado (15&nbsp;000, 10&nbsp;000 y 21&nbsp;750).')
s += paso(3, 'La hoja de trabajo') + CH_WS
s += paso(4, 'Impuesto, utilidad y reserva legal') + calc([
    ('Utilidad antes de impuestos (haber − debe de la columna ER)', CH_UAI),
    ('Impuesto a la renta: 765&nbsp;823.75 × 29.5&nbsp;%', CH_IR), ('Utilidad neta', CH_UN, 'sub'),
    ('Reserva legal: 10&nbsp;% de la utilidad neta (tope: 20&nbsp;% × 1&nbsp;500&nbsp;000 − 12&nbsp;500 = 287&nbsp;500, no se alcanza)', CH_RES),
    ('Resultados acumulados finales: %s + %s − %s' % (fmt(-CHN['Resultados acumulados']), fmt(CH_UN), fmt(CH_RES)), CH_RAF, 'tot')])
s += p('El capital para el tope es el de después de la capitalización (1&nbsp;495&nbsp;000 + 5&nbsp;000). Los dividendos del '
       'ítem 15 ya entraron por ajustes (se pagaron), por eso no hay dividendos por pagar.')
s += paso(5, 'Estados financieros') + CH_ER + CH_ESF
BK_EJ += ej('bk20', 'El Chamo Veloz · hoja de trabajo completa (balance constructivo 1)', 3,
            CH_INTRO.replace('elabora los asientos de ajuste', 'elabora la hoja de trabajo (balance constructivo)') + CH_TAB +
            p('Información para los ajustes (tasa del impuesto a la renta: 29.5&nbsp;%; reserva legal: 10&nbsp;%):') + items(CH_IT, range(1, 21)), s,
            'Utilidad antes de impuestos %s; IR %s; utilidad neta %s; reserva legal %s; total activo = total pasivo y patrimonio.' % (
                S(CH_UAI), S(CH_IR), S(CH_UN), S(CH_RES)), 'bad', 't-bk-pasos t-bk-dist t-bk-ir',
            err='la hoja resuelta cambia los datos de los ítems 12 y 13 a 1&nbsp;500 y 1&nbsp;000 pero deja el gasto por incobrables '
                'en 21&nbsp;750, que es el 5&nbsp;% calculado con los datos originales (435&nbsp;000); con sus propios datos sería '
                '5&nbsp;% × 457&nbsp;500 = 22&nbsp;875. Además manda el recupero a utilidades retenidas (debe ser ingreso por '
                'recupero) y deja los descuentos obtenidos como ingreso (costo de ventas 972&nbsp;900 en vez de 962&nbsp;900). '
                'Por eso su utilidad antes de impuestos es 750&nbsp;823.75 y aquí sale ' + fmt(CH_UAI) + '.')
ERR_BK += [
    ('El Chamo Veloz (balance constructivo 1), ítems 12, 13 y 17',
     'Cambia 12 y 13 a 1&nbsp;500 y 1&nbsp;000 pero mantiene el gasto por incobrables en 21&nbsp;750',
     'Datos coherentes: con 15&nbsp;000 y 10&nbsp;000 el gasto es 5&nbsp;% × 435&nbsp;000 = 21&nbsp;750 (con 1&nbsp;500 y 1&nbsp;000 sería 22&nbsp;875)'),
    ('El Chamo Veloz (balance constructivo 1), ítem 12 y costo de ventas',
     'Recupero contra utilidades retenidas; descuentos obtenidos como ingreso; UAI 750&nbsp;823.75',
     'Ingreso por recupero 15&nbsp;000; descuentos obtenidos en el costo de ventas (962&nbsp;900); UAI %s' % fmt(CH_UAI)),
]

# ================================================================ ci20 · asientos de cierre de El Chamo Veloz
CH_CI = cierre_entries(CHN, CHE, CHO, CH_IR, CH_UN, CH_RES, ra_fin=CH_RAF)
s = paso(1, 'Leer el enunciado') + lect(
    'Con la hoja de trabajo de El Chamo Veloz terminada, registra el ' + u('ma', 'impuesto a la renta') + ', la ' +
    u('mo', 'reserva legal') + ' y los ' + u('mo', 'asientos de cierre') + '.')
s += paso(2, 'El orden del curso') + steps([
    'Impuesto a la renta (29.5&nbsp;%% de %s = %s).' % (fmt(CH_UAI), fmt(CH_IR)),
    'Cerrar los gastos (incluido el impuesto) contra «Resultado del ejercicio».',
    'Cerrar los ingresos contra «Resultado del ejercicio».',
    'Trasladar el resultado (utilidad neta %s) a resultados acumulados.' % fmt(CH_UN),
    'Reserva legal: 10&nbsp;%% de la utilidad neta = %s.' % fmt(CH_RES),
    'Cerrar las cuentas del estado de situación financiera: las de saldo acreedor al debe y las de saldo deudor al haber.'])
s += p('Compras, fletes, devoluciones y descuentos obtenidos ya quedaron en cero con el asiento del costo de ventas: no se cierran otra vez.')
s += paso(3, 'Los asientos') + asiento(CH_CI)
CI_EJ += ej('ci20', 'El Chamo Veloz · impuesto, reserva legal y asientos de cierre (balance constructivo 1)', 3,
            p('El Chamo Veloz, año 2022. Con los saldos ajustados de la hoja de trabajo, registra el impuesto a la renta (29.5&nbsp;%), '
              'la reserva legal (10&nbsp;% de la utilidad neta; capital 1&nbsp;500&nbsp;000) y los asientos de cierre.') +
            adj_tab(CHN, CHE, CHO, 'El Chamo Veloz · Saldos ajustados al 31 de diciembre de 2022 · en soles'), s,
            'IR %s; utilidad neta %s; reserva legal %s; resultados acumulados finales %s.' % (S(CH_IR), S(CH_UN), S(CH_RES), S(CH_RAF)),
            'bad', 't-ci-orden t-ci-res t-ci-dist t-ci-bal',
            err='además de arrastrar las cifras de su hoja (ver el balance constructivo), registra la reserva legal antes de cerrar '
                'las cuentas de resultados, cierra ingresos y gastos contra «utilidad neta» y en el cierre de cuentas de balance '
                '(x6) <b>omite Mercadería 8&nbsp;900</b>: su asiento no cuadra (debe 3&nbsp;172&nbsp;043.75, haber 3&nbsp;163&nbsp;143.75).')
ERR_CI.append(('El Chamo Veloz, cierre de cuentas de balance (x6)', 'No incluye Mercadería 8&nbsp;900; el asiento no cuadra',
               'Mercadería 8&nbsp;900 va al haber con los demás activos; el asiento cuadra'))


# ================================================================ bk21 · Ruleta (balance constructivo 3): desde saldos ajustados
RU = [
    ('Efectivo', 'Act', 0, 0, 2000000, 0), ('Inversiones en valores de corto plazo', 'Act', 0, 0, 20000, 0),
    ('Cuentas por cobrar comerciales', 'Act', 0, 0, 3000000, 0), ('Mercaderías', 'Act', 0, 0, 25000, 0),
    ('Inmuebles', 'Act', 0, 0, 1141450, 0), ('Maquinaria y equipos', 'Act', 0, 0, 42000, 0),
    ('Gasto por sueldos', 'Gas', 0, 0, 355000, 0), ('Gasto por alquileres', 'Gas', 0, 0, 25000, 0),
    ('Gasto por cobranza dudosa', 'Gas', 0, 0, 1000, 0), ('Gasto por depreciación de inmuebles', 'Gas', 0, 0, 1500, 0),
    ('Gasto por depreciación de maquinaria y equipos', 'Gas', 0, 0, 10000, 0), ('Costo de ventas', 'Gas', 0, 0, 960000, 0),
    ('Estimación de cobranza dudosa (provisión para incobrables)', 'Act-', 0, 0, 0, 2000),
    ('Depreciación acumulada de inmuebles', 'Act-', 0, 0, 0, 1500),
    ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, 0, 0, 12200),
    ('Cuentas por pagar comerciales', 'Pas', 0, 0, 0, 120000), ('Capital social', 'Pn', 0, 0, 0, 3000000),
    ('Ventas', 'Ing', 0, 0, 0, 3935250), ('Sueldos por pagar', 'Pas', 0, 0, 0, 5000),
    ('Resultados acumulados (utilidad retenida)', 'Pn', 0, 0, 0, 500000), ('Reserva legal', 'Pn', 0, 0, 0, 5000),
]
assert sum(c[4] for c in RU) == sum(c[5] for c in RU) == 7580950
ru_rows, RUN, RUE, RUO = ws_rows(RU, [])
RU_WS, RUD = ws('Ruleta', 'Hoja de trabajo al 31 de diciembre de 2020 · en soles (los saldos del enunciado ya están ajustados: '
                'la columna de ajustes va vacía)', ru_rows, ir=0.295, reserva=dict(cap=3000000, previa=5000), check_id='bk21')
RU_UAI, RU_IR, RU_UN, RU_RES, RU_RAF = RUD['uai'], RUD['ir'], RUD['un'], RUD['res'], RUD['ra_fin']
assert (RU_UAI, RU_IR, RU_UN, RU_RES) == (2582750, 761911.25, 1820838.75, 182083.88), (RU_UAI, RU_IR, RU_UN, RU_RES)
ru_gop = ['Gasto por sueldos', 'Gasto por alquileres', 'Gasto por cobranza dudosa', 'Gasto por depreciación de inmuebles',
          'Gasto por depreciación de maquinaria y equipos']
ru_ub = r2(-RUN['Ventas'] - RUN['Costo de ventas'])
RU_ER = eeff('Ruleta', 'Estado de resultados del 1 de enero al 31 de diciembre de 2020 · en soles', [
    ('Ventas', -RUN['Ventas'], 'i1 c-ing'), ('Costo de ventas', -RUN['Costo de ventas'], 'i1 c-gas'), ('Utilidad bruta', ru_ub, 'sub'),
    ('Gastos de operación', None, 'grp')] + [(c, -RUN[c], 'i1 c-gas') for c in ru_gop] +
    [('Utilidad operativa = utilidad antes de impuestos', RU_UAI, 'sub'), ('Impuesto a la renta (29.5&nbsp;%)', -RU_IR, 'i1 c-gas'),
     ('Utilidad neta', RU_UN, 'tot')])
RU_ESF = eeff('Ruleta', 'Estado de situación financiera al 31 de diciembre de 2020 · en soles', esf_rows(
    [('Efectivo', RUN['Efectivo']), ('Inversiones en valores de corto plazo', RUN['Inversiones en valores de corto plazo']),
     ('Cuentas por cobrar comerciales (3&nbsp;000&nbsp;000 − 2&nbsp;000 de estimación)', r2(RUN['Cuentas por cobrar comerciales'] + RUN['Estimación de cobranza dudosa'])),
     ('Mercaderías', RUN['Mercaderías'])],
    [('Inmuebles (neto)', r2(RUN['Inmuebles'] + RUN['Depreciación acumulada de inmuebles'])),
     ('Maquinaria y equipos (neto)', r2(RUN['Maquinaria y equipos'] + RUN['Depreciación acumulada de maquinaria y equipos']))],
    [('Cuentas por pagar comerciales', -RUN['Cuentas por pagar comerciales']), ('Sueldos por pagar', -RUN['Sueldos por pagar']),
     ('Impuesto a la renta por pagar', RU_IR)], [],
    [('Capital social', 3000000), ('Reserva legal (5&nbsp;000 + %s)' % fmt(RU_RES), r2(5000 + RU_RES)), ('Resultados acumulados', RU_RAF)]),
    check='ta=tpp')
RU_TAB = tabla(['Cuenta', 'Elemento', 'Saldo deudor', 'Saldo acreedor'],
               [[short(c[0]), el(c[1]), c[4] or '', c[5] or ''] for c in RU] +
               [dict(cells=['Totales', '', 7580950, 7580950], cls='tot')], num_cols=[2, 3],
               caption='Ruleta · Saldos ajustados al 31 de diciembre de 2020 · en soles')
s = paso(1, 'Leer el enunciado') + lect(
    'Se dan los ' + u('az', 'saldos ajustados') + ' de Ruleta al 31 de diciembre de 2020. Hay que repartirlos entre el ' +
    u('ve', 'estado de resultados') + ', ' + u('mo', 'resultados acumulados') + ' y el ' + u('az', 'estado de situación financiera') +
    ', con ' + u('ma', 'impuesto a la renta de 29.5&nbsp;%') + ' y ' + u('mo', 'reserva legal') + '.')
s += paso(2, 'A qué columna va cada cuenta') + ul([
    'Gastos (incluido el costo de ventas) e ingresos → estado de resultados.',
    'Utilidad retenida del año anterior → columna de resultados acumulados (al haber).',
    'Activos, correctoras (estimación, depreciación acumulada), pasivos, capital y reserva legal → estado de situación financiera.'])
s += paso(3, 'La hoja de trabajo') + RU_WS
s += paso(4, 'Impuesto, utilidad y reserva legal') + calc([
    ('Ingresos − gastos = 3&nbsp;935&nbsp;250 − 1&nbsp;352&nbsp;500', RU_UAI), ('Impuesto a la renta: 2&nbsp;582&nbsp;750 × 29.5&nbsp;%', RU_IR),
    ('Utilidad neta', RU_UN, 'sub'),
    ('Reserva legal: 1&nbsp;820&nbsp;838.75 × 10&nbsp;% = 182&nbsp;083.875 (tope 20&nbsp;% × 3&nbsp;000&nbsp;000 − 5&nbsp;000 = 595&nbsp;000)', RU_RES),
    ('Resultados acumulados finales: 500&nbsp;000 + 1&nbsp;820&nbsp;838.75 − 182&nbsp;083.88', RU_RAF, 'tot')])
s += p('El solucionario pone 2&nbsp;138&nbsp;754.88 porque redondea dos veces la misma media centésima; con la reserva ya '
       'redondeada a 182&nbsp;083.88 el saldo exacto es 2&nbsp;138&nbsp;754.87 (y así cuadra al céntimo).')
s += paso(5, 'Estados financieros') + RU_ER + RU_ESF
BK_EJ += ej('bk21', 'Ruleta · de los saldos ajustados a los estados financieros (balance constructivo 3)', 2,
            p('Con los saldos ajustados de Ruleta, completa la hoja de trabajo (estado de resultados, resultados acumulados y '
              'estado de situación financiera). Tasa del impuesto a la renta: 29.5&nbsp;%; reserva legal: 10&nbsp;% de la utilidad neta.') + RU_TAB,
            s, 'Utilidad neta %s; reserva legal %s; total activo %s.' % (S(RU_UN), S(RU_RES), S(6212750)), 'ok', 't-bk-dist t-bk-ir t-bk-ef')

# ================================================================ ci21 · cierre de Ruleta
RU_CI = cierre_entries(RUN, RUE, RUO, RU_IR, RU_UN, RU_RES, ra_fin=RU_RAF)
s = paso(1, 'Leer el enunciado') + lect('Con la hoja de trabajo de Ruleta, registra el ' + u('ma', 'impuesto a la renta') +
                                         ', la ' + u('mo', 'reserva legal') + ' y los ' + u('mo', 'asientos de cierre') + '.')
s += paso(2, 'El orden del curso') + p(
    'Impuesto → cierre de gastos → cierre de ingresos → resultado a resultados acumulados → reserva legal → cierre de las '
    'cuentas de balance. El solucionario registra la reserva legal en segundo lugar y cierra ingresos antes que gastos: las '
    'cifras son las mismas, pero en el examen sigue el orden del curso.')
s += paso(3, 'Los asientos') + asiento(RU_CI)
CI_EJ += ej('ci21', 'Ruleta · impuesto, reserva legal y asientos de cierre (balance constructivo 3)', 2,
            p('Ruleta, año 2020. Usa la hoja de trabajo del balance constructivo 3 y registra el impuesto a la renta (29.5&nbsp;%), '
              'la reserva legal y los asientos de cierre.') + RU_TAB, s,
            'IR %s; cierre de gastos 2&nbsp;114&nbsp;411.25; cierre de ingresos 3&nbsp;935&nbsp;250; utilidad neta %s; reserva %s.' % (
                S(RU_IR), S(RU_UN), S(RU_RES)), 'ok', 't-ci-orden t-ci-res t-ci-bal')


# ================================================================ TENNIS PLAZA (ejercicio 5 de ajustes, semana 9; balance constructivo 2)
TP = [
    ('Efectivo', 'Act', 230000, 50000, 180000, 0),
    ('Cuentas por cobrar comerciales', 'Act', 325000, 25000, 300000, 0),
    ('Estimación de cobranza dudosa', 'Act-', 0, 7500, 0, 7500),
    ('Mercadería', 'Act', 110000, 0, 110000, 0),
    ('Compras', 'CCV', 641500, 0, 641500, 0),
    ('Fletes y seguros sobre compras', 'CCV', 8500, 0, 8500, 0),
    ('Devoluciones y rebajas sobre compras', 'CCV', 0, 3210, 0, 3210),
    ('Mercadería en tránsito', 'Act', 16500, 0, 16500, 0),
    ('Seguros pagados por adelantado', 'Act', 90000, 0, 90000, 0),
    ('Terrenos', 'Act', 41790, 0, 41790, 0),
    ('Vehículos', 'Act', 75000, 0, 75000, 0),
    ('Depreciación acumulada de vehículos', 'Act-', 0, 25000, 0, 25000),
    ('Inmuebles', 'Act', 500000, 0, 500000, 0),
    ('Depreciación acumulada de inmuebles', 'Act-', 0, 110000, 0, 110000),
    ('Cuentas por pagar comerciales', 'Pas', 33580, 124000, 0, 90420),
    ('Alquileres pagados por adelantado (el enunciado: «cobrados»)', 'Act', 20000, 0, 20000, 0),
    ('Capital social', 'Pn', 0, 576800, 0, 576800),
    ('Reserva legal', 'Pn', 0, 4500, 0, 4500),
    ('Resultados acumulados (utilidades retenidas)', 'Pn', 0, 30000, 0, 30000),
    ('Ventas', 'Ing', 0, 1211600, 0, 1211600),
    ('Gasto por sueldos', 'Gas', 40340, 0, 40340, 0),
    ('Gasto por luz, agua y teléfono', 'Gas', 35400, 0, 35400, 0),
]
assert sum(c[2] for c in TP) == sum(c[3] for c in TP) == 2167610
assert sum(c[4] for c in TP) == sum(c[5] for c in TP) == 2059030

TP_IT = {
    1: 'El seguro pagado por adelantado fue adquirido el 1 de junio de 2020 y tiene una vigencia de 2 años.',
    2: 'El 16 de setiembre se vendió un vehículo al contado por S/&nbsp;30&nbsp;000. El vehículo tenía un valor original de S/&nbsp;40&nbsp;000 y una depreciación acumulada al 31/12/19 de S/&nbsp;8&nbsp;000 (vida útil 10 años). El contador no registró dicha operación.',
    3: 'El asistente de contabilidad se equivocó al registrar una venta al crédito por S/&nbsp;45&nbsp;000: la registró al contado y por S/&nbsp;50&nbsp;000.',
    4: 'Se realizó el cobro de una cuenta por cobrar por S/&nbsp;34&nbsp;000, pero el contador no registró el descuento por pronto pago de S/&nbsp;1&nbsp;000 que se otorgó.',
    5: 'La empresa alquiló una de sus instalaciones para un evento de una marca auspiciadora y cobró S/&nbsp;15&nbsp;500. El contador se olvidó de registrar esta operación.',
    6: 'El 30 de noviembre la mercadería que se encontraba en tránsito llegó a los almacenes. El monto de mercadería en tránsito comprende fletes y seguros por S/&nbsp;5&nbsp;000 y una rebaja sobre compra de S/&nbsp;1&nbsp;000. El contador no registró esta operación.',
    7: 'El 15 de diciembre se realizó una devolución de mercadería por S/&nbsp;1&nbsp;230. Se recibió el dinero en efectivo; el contador no registró la operación.',
    8: 'Los inmuebles se deprecian a razón de 5&nbsp;% anual y los vehículos a razón de 10&nbsp;% anual. Ambos activos se compraron en años anteriores y las depreciaciones de este año no han sido registradas.',
    9: 'El 23 de diciembre se realizó una donación de mercadería por S/&nbsp;5&nbsp;800. Esta operación no ha sido registrada.',
    10: 'Los sueldos del mes de diciembre no han sido cancelados y ascienden a S/&nbsp;14&nbsp;900.',
    11: 'Se logró cobrar una cuenta provisionada en años anteriores por S/&nbsp;5&nbsp;500.',
    12: 'La cuenta estimación para cuentas de cobranza dudosa es equivalente al 10&nbsp;% del saldo final de las cuentas por cobrar comerciales.',
    13: 'Hubo una pérdida de mercadería por S/&nbsp;9&nbsp;000. No fue registrada por el contador.',
    14: 'El inventario final de mercadería es de S/&nbsp;69&nbsp;000.',
}
TP_TAB = saldos_tab(TP, caption='Tennis Plaza · Balance de comprobación al 31 de diciembre de 2020 · en soles')
TP_NOTA = '<p><small>Saldos completos: ver el primer ejercicio de Tennis Plaza.</small></p>'

TP_SEG = r2(90000 / 24 * 7)
TPV_DEP = dep(40000, 0, anios=10, meses=9)
TPV_DA = 8000 + TPV_DEP
TPV_VNL = 40000 - TPV_DA
TPV_GAN = 30000 - TPV_VNL
TP_DINM, TP_DVEH = dep(500000, 0, tasa=0.05), dep(75000 - 40000, 0, tasa=0.10)
TP_CXC = 300000 + 45000 - 5500
TP_EREQ = r2(TP_CXC * 0.10)
TP_EACT = 7500 - 5500
TP_EAJ = r2(TP_EREQ - TP_EACT)
TP_II = 110000 - 5800 - 9000
TP_COMP, TP_FLE, TP_DEV = 641500 + 12500, 8500 + 5000, 3210 + 1000 + 1230
TP_CV = r2(TP_II + TP_COMP + TP_FLE - TP_DEV - 69000)
assert (TP_SEG, TPV_DEP, TPV_GAN, TP_DINM, TP_DVEH, TP_CXC, TP_EAJ, TP_CV) == (26250, 3000, 1000, 25000, 3500, 339500, 31950, 688260)
AS_TP = {
    '1': [('Gasto por seguros', 'Gas', TP_SEG, 0), ('Seguros pagados por adelantado', 'Act', 0, TP_SEG)],
    '2a': [('Gasto por depreciación de vehículos', 'Gas', TPV_DEP, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, TPV_DEP)],
    '2b': [('Efectivo', 'Act', 30000, 0), ('Depreciación acumulada de vehículos', 'Act-', TPV_DA, 0), ('Vehículos', 'Act', 0, 40000),
           ('Ganancia por venta de activo fijo', 'Ing', 0, TPV_GAN)],
    '3': [('Cuentas por cobrar comerciales', 'Act', 45000, 0), ('Ventas', 'Ing', 5000, 0), ('Efectivo', 'Act', 0, 50000)],
    '4': [('Gasto por descuentos por pronto pago concedidos', 'Gas', 1000, 0), ('Efectivo', 'Act', 0, 1000)],
    '5': [('Efectivo', 'Act', 15500, 0), ('Ingreso por alquileres', 'Ing', 0, 15500)],
    '6': [('Compras', 'CCV', 12500, 0), ('Fletes y seguros sobre compras', 'CCV', 5000, 0),
          ('Devoluciones y rebajas sobre compras', 'CCV', 0, 1000), ('Mercadería en tránsito', 'Act', 0, 16500)],
    '7': [('Efectivo', 'Act', 1230, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 0, 1230)],
    '8': [('Gasto por depreciación de inmuebles', 'Gas', TP_DINM, 0), ('Gasto por depreciación de vehículos', 'Gas', TP_DVEH, 0),
          ('Depreciación acumulada de inmuebles', 'Act-', 0, TP_DINM), ('Depreciación acumulada de vehículos', 'Act-', 0, TP_DVEH)],
    '9': [('Gasto por donaciones', 'Gas', 5800, 0), ('Mercadería', 'Act', 0, 5800)],
    '10': [('Gasto por sueldos', 'Gas', 14900, 0), ('Sueldos por pagar', 'Pas', 0, 14900)],
    '11a': [('Efectivo', 'Act', 5500, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 5500)],
    '11b': [('Estimación de cobranza dudosa', 'Act-', 5500, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 5500)],
    '12': [('Gasto por cobranza dudosa', 'Gas', TP_EAJ, 0), ('Estimación de cobranza dudosa', 'Act-', 0, TP_EAJ)],
    '13': [('Pérdida de mercadería', 'Gas', 9000, 0), ('Mercadería', 'Act', 0, 9000)],
    '14': [('Costo de ventas', 'Gas', TP_CV, 0), ('Devoluciones y rebajas sobre compras', 'CCV', TP_DEV, 0),
           ('Compras', 'CCV', 0, TP_COMP), ('Fletes y seguros sobre compras', 'CCV', 0, TP_FLE), ('Mercadería', 'Act', 0, TP_II - 69000)],
}
TP_INTRO = p('Tennis Plaza presenta su balance de comprobación al 31 de diciembre de 2020. Con la información siguiente, '
             'registra los asientos de ajuste. (En el enunciado, «alquileres cobrados por adelantado» aparece con saldo '
             '<b>deudor</b>; por eso la tratamos como alquileres pagados por adelantado, un activo.)')

# ---------------------------------------------------------------- aj33 · seguro, alquiler cobrado y sueldos
s = paso(1, 'Leer el enunciado') + lect(
    '1. El ' + u('az', 'seguro pagado por adelantado') + ' (S/&nbsp;90&nbsp;000) se adquirió el 1 de junio de 2020 y cubre 2 años.<br>'
    '5. La empresa ' + u('ve', 'alquiló una de sus instalaciones') + ' y cobró S/&nbsp;15&nbsp;500; no se registró.<br>'
    '10. Los ' + u('ma', 'sueldos de diciembre') + ', S/&nbsp;14&nbsp;900, ' + u('na', 'no se han pagado') + '.')
s += paso(2, 'Cálculo del seguro') + calc([('Costo mensual: 90&nbsp;000 / 24 meses', 3750),
                                            ('Meses consumidos en 2020: junio a diciembre = 7', 7),
                                            ('Gasto por seguros: 3&nbsp;750 × 7', TP_SEG, 'tot')])
s += p('El alquiler cobrado es un ingreso del año (la instalación ya se usó): efectivo contra ingreso por alquileres. '
       'Los sueldos de diciembre son gasto de 2020 aunque se paguen en enero: gasto contra sueldos por pagar.')
s += paso(3, 'Los asientos') + asiento([
    A('1', 'Por el seguro consumido de junio a diciembre (7 × 3&nbsp;750).', AS_TP),
    A('5', 'Por el alquiler cobrado y no registrado.', AS_TP),
    A('10', 'Por los sueldos de diciembre pendientes de pago.', AS_TP)])
AJ_EJ += ej('aj33', 'Tennis Plaza · seguro, alquiler cobrado y sueldos por pagar (ítems 1, 5 y 10)', 1,
            TP_INTRO + TP_TAB + items(TP_IT, [1, 5, 10]), s,
            'Gasto por seguros 26&nbsp;250; Efectivo / Ingreso por alquileres 15&nbsp;500; Gasto por sueldos / Sueldos por pagar 14&nbsp;900.',
            'ok', 't-aj-dif t-aj-acum')

# ---------------------------------------------------------------- aj34 · venta del vehículo y depreciación
s = paso(1, 'Leer el enunciado') + lect(
    '2. El 16 de setiembre se ' + u('az', 'vendió un vehículo al contado') + ' por S/&nbsp;30&nbsp;000 (costo S/&nbsp;40&nbsp;000, '
    'depreciación acumulada al 31/12/19 S/&nbsp;8&nbsp;000, vida útil 10 años); no se registró.<br>8. Los ' +
    u('ma', 'inmuebles se deprecian 5&nbsp;%') + ' y los ' + u('ma', 'vehículos 10&nbsp;%') + ' anual; no se registró la depreciación del año.')
s += paso(2, 'La venta: depreciación hasta setiembre y valor en libros') + calc([
    ('Depreciación enero–setiembre: 40&nbsp;000 / 10 × 9/12', TPV_DEP),
    ('Depreciación acumulada al vender: 8&nbsp;000 + 3&nbsp;000', TPV_DA), ('Valor en libros: 40&nbsp;000 − 11&nbsp;000', TPV_VNL, 'sub'),
    ('Ganancia: 30&nbsp;000 − 29&nbsp;000', TPV_GAN, 'tot')])
s += paso(3, 'Depreciación del año de lo que queda') + calc([
    ('Inmuebles: 500&nbsp;000 × 5&nbsp;%', TP_DINM), ('Vehículos que quedan: (75&nbsp;000 − 40&nbsp;000) × 10&nbsp;%', TP_DVEH)])
s += p('<b>Trampa:</b> el vehículo vendido ya se depreció hasta setiembre en el ítem 2; si calculas el 10&nbsp;% sobre 75&nbsp;000 lo '
       'depreciarías dos veces.')
s += paso(4, 'Los asientos') + asiento([
    A('2a', 'Por la depreciación del vehículo vendido, enero a setiembre.', AS_TP),
    A('2b', 'Por la venta al contado del vehículo con ganancia de 1&nbsp;000.', AS_TP),
    A('8', 'Por la depreciación del año de inmuebles y de los vehículos que quedan.', AS_TP)])
AJ_EJ += ej('aj34', 'Tennis Plaza · venta de un vehículo y depreciación del año (ítems 2 y 8)', 2,
            p('Tennis Plaza, año 2020. Registra los ajustes de estos ítems:') + items(TP_IT, [2, 8]) + TP_NOTA, s,
            'Depreciación hasta la venta 3&nbsp;000; ganancia por venta 1&nbsp;000; depreciación de inmuebles 25&nbsp;000 y de vehículos 3&nbsp;500.',
            'ok', 't-aj-dep')

# ---------------------------------------------------------------- aj35 · correcciones
s = paso(1, 'Leer el enunciado') + lect(
    '3. Una ' + u('az', 'venta al crédito') + ' de S/&nbsp;45&nbsp;000 se registró ' + u('az', 'al contado') + ' y por S/&nbsp;50&nbsp;000.<br>'
    '4. Se cobró una cuenta por cobrar de S/&nbsp;34&nbsp;000 y no se registró el ' + u('ma', 'descuento por pronto pago') +
    ' de S/&nbsp;1&nbsp;000 que se otorgó.<br>7. El 15 de diciembre se hizo una ' + u('az', 'devolución de mercadería') +
    ' (a un proveedor) por S/&nbsp;1&nbsp;230 y se recibió el dinero; no se registró.')
s += paso(2, 'Ítem 3: comparar') + cmp_tab([('Efectivo', 50000, ''), ('Ventas', '', 50000)],
                                           [('Cuentas por cobrar comerciales', 45000, ''), ('Ventas', '', 45000)])
s += p('Hay que quitar 50&nbsp;000 de efectivo, poner 45&nbsp;000 en cuentas por cobrar y bajar las ventas en 5&nbsp;000.')
s += paso(3, 'Ítem 4: comparar') + cmp_tab([('Efectivo', 34000, ''), ('Cuentas por cobrar comerciales', '', 34000)],
                                           [('Efectivo', 33000, ''), ('Gasto por descuentos concedidos', 1000, ''),
                                            ('Cuentas por cobrar comerciales', '', 34000)])
s += p('Entró 1&nbsp;000 menos de efectivo: gasto por descuento concedido contra efectivo. En el estado de resultados, el descuento '
       'concedido resta de las ventas brutas.')
s += paso(4, 'Ítem 7') + p('Devolver mercadería a un proveedor rebaja el costo de lo comprado: devoluciones sobre compras (CCV, saldo acreedor).')
s += paso(5, 'Los asientos') + asiento([
    A('3', 'Por la venta al crédito de 45&nbsp;000 registrada al contado por 50&nbsp;000.', AS_TP),
    A('4', 'Por el descuento por pronto pago concedido no registrado.', AS_TP),
    A('7', 'Por la devolución de mercadería al proveedor, cobrada en efectivo.', AS_TP)])
AJ_EJ += ej('aj35', 'Tennis Plaza · venta mal registrada, descuento concedido y devolución (ítems 3, 4 y 7)', 1,
            p('Tennis Plaza, año 2020. Registra los ajustes de estos ítems:') + items(TP_IT, [3, 4, 7]) + TP_NOTA, s,
            'CxC 45&nbsp;000 y Ventas 5&nbsp;000 / Efectivo 50&nbsp;000; Gasto por descuento / Efectivo 1&nbsp;000; '
            'Efectivo / Devoluciones sobre compras 1&nbsp;230.', 'ok', 't-aj-err')

# ---------------------------------------------------------------- aj36 · cobranza dudosa
s = paso(1, 'Leer el enunciado') + lect(
    '11. Se ' + u('az', 'cobró una cuenta provisionada en años anteriores') + ' por S/&nbsp;5&nbsp;500.<br>12. La ' +
    u('az', 'estimación de cobranza dudosa debe ser el 10&nbsp;%') + ' del saldo final de cuentas por cobrar comerciales.')
s += paso(2, 'Ítem 11') + p('Cobro (efectivo / cuentas por cobrar) y reversión de la estimación. Como es de años anteriores, '
                             'va a <b>ingreso por recupero</b>, no a resultados acumulados.')
s += paso(3, 'Ítem 12: estimación requerida menos la que ya hay') + calc([
    ('Cuentas por cobrar: 300&nbsp;000 + 45&nbsp;000 (ítem 3) − 5&nbsp;500 (ítem 11)', TP_CXC),
    ('Estimación requerida: 339&nbsp;500 × 10&nbsp;%', TP_EREQ, 'sub'),
    ('Estimación que ya hay: 7&nbsp;500 − 5&nbsp;500', TP_EACT),
    ('Ajuste: 33&nbsp;950 − 2&nbsp;000', TP_EAJ, 'tot')])
s += p('Aquí el enunciado fija el <b>saldo</b> de la estimación (no el gasto): por eso se resta lo que ya tiene la cuenta.')
s += paso(4, 'Los asientos') + asiento([
    A('11a', 'Por el cobro de la cuenta provisionada en años anteriores.', AS_TP),
    A('11b', 'Por la reversión de la estimación: ingreso por recupero.', AS_TP),
    A('12', 'Por el ajuste de la estimación al 10&nbsp;% de las cuentas por cobrar.', AS_TP)])
AJ_EJ += ej('aj36', 'Tennis Plaza · recupero y estimación de cobranza dudosa (ítems 11 y 12)', 2,
            p('Tennis Plaza, año 2020. Registra los ajustes de estos ítems:') + items(TP_IT, [11, 12]) + TP_NOTA, s,
            'Estimación / Ingreso por recupero 5&nbsp;500; Gasto por cobranza dudosa / Estimación 31&nbsp;950.', 'bad', 't-aj-cd',
            err='en el ítem 11 abona la reversión de la estimación a <b>utilidades retenidas</b> (lo deja como alternativa al '
                'ingreso por recupero). Con el criterio del curso va a <b>ingreso por recupero</b> (Ing). El ajuste del ítem 12 '
                '(31&nbsp;950) sí está bien.')
ERR_AJ.append(('Tennis Plaza, ítem 11 (cobro de cuenta provisionada en años anteriores)',
               'Estimación / Utilidades retenidas 5&nbsp;500 («se puede usar ingreso por recupero»)',
               'Estimación de cobranza dudosa (Act-) / Ingreso por recupero (Ing) 5&nbsp;500'))

# ---------------------------------------------------------------- aj37 · mercadería
s = paso(1, 'Leer el enunciado') + lect(
    '6. El 30 de noviembre llegó la ' + u('az', 'mercadería en tránsito') + ' (S/&nbsp;16&nbsp;500, que incluye fletes por '
    'S/&nbsp;5&nbsp;000 y una rebaja de S/&nbsp;1&nbsp;000); no se registró.<br>9. El 23 de diciembre se hizo una ' +
    u('ma', 'donación de mercadería') + ' por S/&nbsp;5&nbsp;800; no se registró.<br>13. Hubo una ' + u('ma', 'pérdida de mercadería') +
    ' por S/&nbsp;9&nbsp;000; no se registró.<br>14. El ' + u('az', 'inventario final') + ' es S/&nbsp;69&nbsp;000.')
s += paso(2, 'Ítem 6: separar la mercadería en tránsito') + calc([
    ('Mercadería en tránsito', 16500), ('− fletes incluidos', -5000), ('+ rebaja ya descontada', 1000),
    ('Compras (precio de la mercadería)', 12500, 'tot')])
s += p('Al llegar, sale de «mercadería en tránsito» y se reparte: compras 12&nbsp;500 y fletes 5&nbsp;000 al debe; la rebaja '
       '1&nbsp;000 al haber (devoluciones y rebajas sobre compras).')
s += paso(3, 'Ítems 9 y 13') + p('La donación y la pérdida son gastos y sacan mercadería: Mercadería queda en '
                                  '110&nbsp;000 − 5&nbsp;800 − 9&nbsp;000 = 95&nbsp;200.')
s += paso(4, 'Ítem 14: costo de ventas con los saldos ajustados') + calc([
    ('Mercadería antes del ajuste', TP_II), ('+ Compras: 641&nbsp;500 + 12&nbsp;500', TP_COMP),
    ('+ Fletes: 8&nbsp;500 + 5&nbsp;000', TP_FLE), ('− Devoluciones y rebajas: 3&nbsp;210 + 1&nbsp;000 + 1&nbsp;230', -TP_DEV),
    ('− Inventario final', -69000), ('Costo de ventas', TP_CV, 'tot')])
s += paso(5, 'Los asientos') + asiento([
    A('6', 'Por la llegada de la mercadería en tránsito.', AS_TP),
    A('9', 'Por la donación de mercadería.', AS_TP),
    A('13', 'Por la pérdida de mercadería.', AS_TP),
    A('14', 'Por el costo de ventas (Mercadería de 95&nbsp;200 a 69&nbsp;000).', AS_TP)])
AJ_EJ += ej('aj37', 'Tennis Plaza · mercadería en tránsito, donación, pérdida y costo de ventas (ítems 6, 9, 13 y 14)', 2,
            p('Tennis Plaza, año 2020. Registra los ajustes de estos ítems (para el 14 usa también el ítem 7):') + items(TP_IT, [6, 7, 9, 13, 14]) + TP_NOTA, s,
            'Costo de ventas S/&nbsp;688&nbsp;260; Mercadería se abona por 26&nbsp;200.', 'ok', 't-aj-cv')

# ================================================================ bk22 · hoja de trabajo de Tennis Plaza (balance constructivo 2)
TP_KEYS = ['1', '2a', '2b', '3', '4', '5', '6', '7', '8', '9', '10', '11a', '11b', '12', '13', '14']
tp_rows, TPN, TPE, TPO = ws_rows(TP, [AS_TP[k] for k in TP_KEYS])
TP_WS, TPD = ws('Tennis Plaza', 'Hoja de trabajo al 31 de diciembre de 2020 · en soles', tp_rows, sumas=True, ir=0.295,
                reserva=dict(cap=576800, previa=4500), check_id='bk22')
TP_UAI, TP_IR, TP_UN, TP_RES, TP_RAF = TPD['uai'], TPD['ir'], TPD['un'], TPD['res'], TPD['ra_fin']
tp_vb = -TPN['Ventas']
tp_vn = r2(tp_vb - TPN['Gasto por descuentos por pronto pago concedidos'])
tp_ub = r2(tp_vn - TPN['Costo de ventas'])
tp_gop = ['Gasto por sueldos', 'Gasto por luz, agua y teléfono', 'Gasto por seguros', 'Gasto por depreciación de vehículos',
          'Gasto por depreciación de inmuebles', 'Gasto por cobranza dudosa', 'Gasto por donaciones', 'Pérdida de mercadería']
tp_oi = ['Ingreso por alquileres', 'Ganancia por venta de activo fijo', 'Ingreso por recupero de cuentas provisionadas']
tp_uo = r2(tp_ub - sum(TPN[c] for c in tp_gop) - sum(TPN[c] for c in tp_oi))
assert tp_uo == TP_UAI, (tp_uo, TP_UAI)
TP_ER = eeff('Tennis Plaza', 'Estado de resultados del 1 de enero al 31 de diciembre de 2020 · en soles', [
    ('Ventas brutas', tp_vb, 'i1 c-ing'), ('Descuentos por pronto pago concedidos', -TPN['Gasto por descuentos por pronto pago concedidos'], 'i1 c-gas'),
    ('Ventas netas', tp_vn, 'sub'), ('Costo de ventas', -TPN['Costo de ventas'], 'i1 c-gas'), ('Utilidad bruta', tp_ub, 'sub'),
    ('Gastos de operación', None, 'grp')] + [(c, -TPN[c], 'i1 c-gas') for c in tp_gop] +
    [('Otros ingresos de operación', None, 'grp')] + [(c, -TPN[c], 'i1 c-ing') for c in tp_oi] +
    [('Utilidad operativa = utilidad antes de impuestos', TP_UAI, 'sub'), ('Impuesto a la renta (29.5&nbsp;%)', -TP_IR, 'i1 c-gas'),
     ('Utilidad neta', TP_UN, 'tot')])
TP_ESF = eeff('Tennis Plaza', 'Estado de situación financiera al 31 de diciembre de 2020 · en soles', esf_rows(
    [('Efectivo', TPN['Efectivo']),
     ('Cuentas por cobrar comerciales (339&nbsp;500 − 33&nbsp;950 de estimación)', r2(TPN['Cuentas por cobrar comerciales'] + TPN['Estimación de cobranza dudosa'])),
     ('Mercadería', TPN['Mercadería']), ('Seguros pagados por adelantado', TPN['Seguros pagados por adelantado']),
     ('Alquileres pagados por adelantado', TPN['Alquileres pagados por adelantado'])],
    [('Terrenos', TPN['Terrenos']), ('Vehículos (neto)', r2(TPN['Vehículos'] + TPN['Depreciación acumulada de vehículos'])),
     ('Inmuebles (neto)', r2(TPN['Inmuebles'] + TPN['Depreciación acumulada de inmuebles']))],
    [('Cuentas por pagar comerciales', -TPN['Cuentas por pagar comerciales']), ('Sueldos por pagar', -TPN['Sueldos por pagar']),
     ('Impuesto a la renta por pagar', TP_IR)], [],
    [('Capital social', 576800), ('Reserva legal', r2(4500 + TP_RES)), ('Resultados acumulados', TP_RAF)]), check='ta=tpp')
assert abs(TPN['Mercadería en tránsito']) < 0.005
s = paso(1, 'Leer el enunciado') + lect(
    'Hoja de trabajo de Tennis Plaza con el ' + u('az', 'balance de sumas y saldos') + ' y los 14 ' + u('mo', 'ajustes') +
    ' del ejercicio 5 de la semana 9. El material no da la tasa: usamos ' + u('ma', 'impuesto a la renta de 29.5&nbsp;%') +
    ' y ' + u('mo', 'reserva legal de 10&nbsp;%') + ', como en los otros balances constructivos.')
s += paso(2, 'Los ajustes') + p('Son los asientos de los ejercicios de Tennis Plaza, con el recupero del ítem 11 como ingreso. '
                                'Mercadería en tránsito queda en cero (la mercadería llegó) y compras, fletes y devoluciones '
                                'quedan en cero con el asiento del costo de ventas.')
s += paso(3, 'La hoja de trabajo') + TP_WS
s += paso(4, 'Impuesto, utilidad y reserva legal') + calc([
    ('Utilidad antes de impuestos', TP_UAI), ('Impuesto a la renta: %s × 29.5&nbsp;%%' % fmt(TP_UAI), TP_IR),
    ('Utilidad neta', TP_UN, 'sub'),
    ('Reserva legal: 10&nbsp;%% (tope 20&nbsp;%% × 576&nbsp;800 − 4&nbsp;500 = %s)' % fmt(576800 * 0.2 - 4500), TP_RES),
    ('Resultados acumulados finales: 30&nbsp;000 + %s − %s' % (fmt(TP_UN), fmt(TP_RES)), TP_RAF, 'tot')])
s += nota('El enunciado llama a una cuenta «alquileres <b>cobrados</b> por adelantado» pero la pone en la columna <b>deudora</b> '
          '(solo así cuadra el balance: 2&nbsp;059&nbsp;030). Una cuenta de saldo deudor pagada por adelantado es un activo: la '
          'tratamos como alquileres <b>pagados</b> por adelantado. No hay dato de su devengo, así que queda igual.')
s += paso(5, 'Estados financieros') + TP_ER + TP_ESF
BK_EJ += ej('bk22', 'Tennis Plaza · hoja de trabajo completa (balance constructivo 2)', 3,
            TP_INTRO.replace('registra los asientos de ajuste', 'elabora la hoja de trabajo') + TP_TAB +
            p('Información para los ajustes (el material no da la tasa del impuesto: usa 29.5&nbsp;%; reserva legal: 10&nbsp;%):') + items(TP_IT, range(1, 15)), s,
            'Utilidad antes de impuestos %s; IR %s; utilidad neta %s; reserva legal %s.' % (S(TP_UAI), S(TP_IR), S(TP_UN), S(TP_RES)),
            'warnc', 't-bk-pasos t-bk-dist t-bk-ir')
ERR_BK.append(('Tennis Plaza (balance constructivo 2 y ejercicio 5), balance de comprobación',
               'Error del enunciado (no del solucionario): «alquileres cobrados por adelantado» 20&nbsp;000 en la columna deudora',
               'Con saldo deudor es un activo (alquileres pagados por adelantado); así cuadra el balance'))

# ================================================================ ci22 · cierre de Tennis Plaza
TP_CI = cierre_entries(TPN, TPE, TPO, TP_IR, TP_UN, TP_RES, ra_fin=TP_RAF)
s = paso(1, 'Leer el enunciado') + lect('Con la hoja de trabajo de Tennis Plaza, registra el ' + u('ma', 'impuesto a la renta') +
                                         ', la ' + u('mo', 'reserva legal') + ' y los ' + u('mo', 'asientos de cierre') + '.')
s += paso(2, 'Cifras de la hoja') + calc([('Utilidad antes de impuestos', TP_UAI), ('Impuesto a la renta (29.5&nbsp;%)', TP_IR),
                                           ('Utilidad neta', TP_UN), ('Reserva legal (10&nbsp;%)', TP_RES),
                                           ('Resultados acumulados finales', TP_RAF, 'tot')])
s += p('El descuento por pronto pago concedido es cuenta de gasto: se cierra con los gastos. En el estado de resultados se '
       'presenta restando de las ventas brutas.')
s += paso(3, 'Los asientos (orden del curso)') + asiento(TP_CI)
CI_EJ += ej('ci22', 'Tennis Plaza · impuesto, reserva legal y asientos de cierre', 3,
            p('Tennis Plaza, año 2020. Con los saldos ajustados de la hoja de trabajo, registra el impuesto a la renta (29.5&nbsp;%), '
              'la reserva legal (10&nbsp;%) y los asientos de cierre.') +
            adj_tab(TPN, TPE, TPO, 'Tennis Plaza · Saldos ajustados al 31 de diciembre de 2020 · en soles'), s,
            'IR %s; utilidad neta %s; reserva legal %s; resultados acumulados finales %s.' % (S(TP_IR), S(TP_UN), S(TP_RES), S(TP_RAF)),
            'warnc', 't-ci-orden t-ci-res t-ci-bal')


# ================================================================ EJERCICIO 4 DE AJUSTES (semana 9): casos independientes
E4_INTRO = p('Ejercicio 4 de asientos de ajuste (semana 9). Cada caso es independiente de los demás.')

# ---------------------------------------------------------------- aj26 · P1 depreciación de cuatro activos
E4P1 = [('Inmuebles', 390000, 6500, 0, None, 30, 12), ('Muebles y enseres', 98000, 23250, 5000, 0.25, None, 12),
        ('Vehículos', 45000, 0, 3000, 0.20, None, 4), ('Maquinaria y equipos', 132000, 8666.67, 2000, None, 10, 12)]
e4d = {a[0]: dep(a[1], a[3], tasa=a[4], anios=a[5], meses=a[6]) for a in E4P1}
assert list(e4d.values()) == [13000, 23250, 2800, 13000]
s = paso(1, 'Leer el enunciado') + lect(
    'Una empresa tiene cuatro ' + u('az', 'activos fijos') + ' con su costo, ' + u('az', 'valor de rescate') + ' y tasa o vida útil. '
    'Los ' + u('az', 'vehículos se compraron el 13/09/20') + '. Registra el ' + u('ma', 'gasto por depreciación de 2020') + '.')
s += paso(2, 'Fórmula') + p('Depreciación = (costo − valor de rescate) × tasa (o ÷ años de vida útil) × meses/12. '
                            'La depreciación acumulada al 31-12-19 no entra en el cálculo del año: solo dice cuánto ya se depreció.')
s += calc([('Inmuebles: (390&nbsp;000 − 0) / 30', e4d['Inmuebles']),
           ('Muebles y enseres: (98&nbsp;000 − 5&nbsp;000) × 25&nbsp;%', e4d['Muebles y enseres']),
           ('Vehículos: (45&nbsp;000 − 3&nbsp;000) × 20&nbsp;% × 4/12', e4d['Vehículos']),
           ('Maquinaria y equipos: (132&nbsp;000 − 2&nbsp;000) / 10', e4d['Maquinaria y equipos']),
           ('Total', r2(sum(e4d.values())), 'tot')])
s += p('Vehículos: comprados el 13 de setiembre. El solucionario cuenta setiembre completo (setiembre a diciembre = 4 meses). '
       'Ojo: en la PC de 2026-1, con una compra del día 25, se contó desde el mes siguiente. Si se compra el día 1, el mes siempre cuenta.')
s += paso(3, 'El asiento') + asiento([('1', [('Gasto por depreciación de inmuebles', 'Gas', 13000, 0),
                                             ('Gasto por depreciación de muebles y enseres', 'Gas', 23250, 0),
                                             ('Gasto por depreciación de vehículos', 'Gas', 2800, 0),
                                             ('Gasto por depreciación de maquinaria y equipos', 'Gas', 13000, 0),
                                             ('Depreciación acumulada de inmuebles', 'Act-', 0, 13000),
                                             ('Depreciación acumulada de muebles y enseres', 'Act-', 0, 23250),
                                             ('Depreciación acumulada de vehículos', 'Act-', 0, 2800),
                                             ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, 13000)],
                                       'Por la depreciación de 2020 de los cuatro activos.')])
AJ_EJ += ej('aj26', 'Depreciación de cuatro activos con valor de rescate y compra a mitad de año (ejercicio 4, pregunta 1)', 1,
            E4_INTRO + tabla(['Activo fijo', 'Costo', 'Dep. acum. al 31-12-19', 'Valor de rescate', 'Tasa anual o años de vida útil'],
                             [['Inmuebles', 390000, 6500, 0, '30 años'], ['Muebles y enseres', 98000, 23250, 5000, '25&nbsp;%'],
                              ['Vehículos (comprados el 13/09/20)', 45000, 0, 3000, '20&nbsp;%'],
                              ['Maquinaria y equipos', 132000, 8666.67, 2000, '10 años']]) +
            p('Registra el gasto por depreciación de 2020 de los cuatro activos.'), s,
            'Inmuebles 13&nbsp;000; muebles 23&nbsp;250; vehículos 2&nbsp;800; maquinaria 13&nbsp;000 (total 52&nbsp;050).', 'ok', 't-aj-dep')

# ---------------------------------------------------------------- aj27 · P2 y P3 venta de activo fijo
e4_dep9 = dep(150000, 0, anios=10, meses=9)
e4_da = 12500 + e4_dep9
e4_vnl = 150000 - e4_da
assert (e4_dep9, e4_da, e4_vnl) == (11250, 23750, 126250)
s = paso(1, 'Leer el enunciado') + lect(
    'El 1 de octubre de 2020 se ' + u('az', 'venden maquinarias al contado') + ': P2 por S/&nbsp;123&nbsp;000 y P3 por '
    'S/&nbsp;153&nbsp;000. Costo S/&nbsp;150&nbsp;000; ' + u('az', 'depreciación acumulada al 31-12-19') + ' S/&nbsp;12&nbsp;500; '
    'vida útil 10 años, sin valor de rescate.')
s += paso(2, 'Valor en libros al 1 de octubre') + calc([
    ('Depreciación de enero a setiembre: 150&nbsp;000 / 10 × 9/12', e4_dep9),
    ('Depreciación acumulada al vender: 12&nbsp;500 + 11&nbsp;250', e4_da), ('Valor en libros: 150&nbsp;000 − 23&nbsp;750', e4_vnl, 'sub'),
    ('P2: 123&nbsp;000 − 126&nbsp;250 (pérdida)', 123000 - e4_vnl), ('P3: 153&nbsp;000 − 126&nbsp;250 (ganancia)', 153000 - e4_vnl, 'tot')])
s += p('Se vende el 1 de octubre: se deprecia hasta el 30 de setiembre (9 meses). La depreciación de esos 9 meses tiene que estar '
       'registrada antes de dar de baja el activo; si no lo está, va primero el asiento 0.')
s += paso(3, 'Los asientos') + asiento([
    ('0', [('Gasto por depreciación de maquinaria y equipos', 'Gas', e4_dep9, 0),
           ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, e4_dep9)], 'Por la depreciación de enero a setiembre (si aún no se registró).'),
    ('P2', [('Efectivo', 'Act', 123000, 0), ('Depreciación acumulada de maquinaria y equipos', 'Act-', e4_da, 0),
            ('Pérdida por venta de activo fijo', 'Gas', 3250, 0), ('Maquinaria y equipos', 'Act', 0, 150000)],
     'Por la venta al contado con pérdida de 3&nbsp;250.'),
    ('P3', [('Efectivo', 'Act', 153000, 0), ('Depreciación acumulada de maquinaria y equipos', 'Act-', e4_da, 0),
            ('Maquinaria y equipos', 'Act', 0, 150000), ('Ganancia por venta de activo fijo', 'Ing', 0, 26750)],
     'Por la venta al contado con ganancia de 26&nbsp;750.')])
s += nota('Se da de baja el costo completo (150&nbsp;000) y toda la depreciación acumulada (23&nbsp;750). El error típico es abonar '
          'el valor en libros (126&nbsp;250) a la cuenta del activo.')
AJ_EJ += ej('aj27', 'Venta de maquinaria con pérdida y con ganancia (ejercicio 4, preguntas 2 y 3)', 2,
            E4_INTRO + p('El 1 de octubre de 2020 una empresa vende maquinarias y equipos al contado. Costo S/&nbsp;150&nbsp;000; '
                         'depreciación acumulada al 31-12-19 S/&nbsp;12&nbsp;500; vida útil 10 años sin valor de rescate. '
                         'Registra la venta si el precio es (P2) S/&nbsp;123&nbsp;000 y (P3) S/&nbsp;153&nbsp;000.'), s,
            'P2: pérdida por venta 3&nbsp;250; P3: ganancia por venta 26&nbsp;750 (depreciación acumulada dada de baja 23&nbsp;750).', 'ok', 't-aj-dep')

# ---------------------------------------------------------------- aj28 · P4 a P6 estimación y cobros
s = paso(1, 'Leer el enunciado') + lect(
    'P4. El 31-12-20 el contador decide registrar una ' + u('ma', 'estimación de cobranza dudosa') + ' de S/&nbsp;15&nbsp;000.<br>'
    'P5. El 1-11-20 se ' + u('az', 'cobra una cuenta provisionada') + ' por S/&nbsp;5&nbsp;000; la estimación se hizo ' +
    u('ma', 'en 2020') + '.<br>P6. Igual, pero la estimación se hizo ' + u('ve', 'en 2019') + '.')
s += paso(2, 'La clave: ¿de qué año es la estimación?') + ul([
    'Mismo año (P5): el gasto todavía está abierto, así que se revierte el gasto.',
    'Año anterior (P6): ese gasto ya se cerró; se reconoce un ingreso por recupero este año.',
    'En ambos casos, primero se registra el cobro: efectivo contra cuentas por cobrar.'])
s += paso(3, 'Los asientos') + asiento([
    ('P4', [('Gasto por cobranza dudosa', 'Gas', 15000, 0), ('Estimación de cobranza dudosa', 'Act-', 0, 15000)], 'Por la estimación del año.'),
    ('P5a', [('Efectivo', 'Act', 5000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 5000)], 'Por el cobro.'),
    ('P5b', [('Estimación de cobranza dudosa', 'Act-', 5000, 0), ('Gasto por cobranza dudosa', 'Gas', 0, 5000)],
     'Por la reversión de una estimación del mismo año.'),
    ('P6a', [('Efectivo', 'Act', 5000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 5000)], 'Por el cobro.'),
    ('P6b', [('Estimación de cobranza dudosa', 'Act-', 5000, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 5000)],
     'Por la reversión de una estimación de otro año.')])
AJ_EJ += ej('aj28', 'Estimación de cobranza dudosa y cobro de cuentas provisionadas (ejercicio 4, preguntas 4 a 6)', 1,
            E4_INTRO + p('P4. Al 31-12-20 se decide registrar una estimación de cobranza dudosa de S/&nbsp;15&nbsp;000. '
                         'P5. El 1-11-20 se cobra una cuenta provisionada por S/&nbsp;5&nbsp;000; la estimación se hizo en 2020. '
                         'P6. Mismo caso, pero la estimación se hizo en 2019.'), s,
            'P4: gasto 15&nbsp;000; P5: se revierte el gasto (5&nbsp;000); P6: ingreso por recupero 5&nbsp;000.', 'ok', 't-aj-cd')

# ---------------------------------------------------------------- aj29 · P7 y P8 castigo y recupero de cuenta castigada
s = paso(1, 'Leer el enunciado') + lect(
    'P7. El 31-12-20 se ' + u('az', 'castiga una cuenta por cobrar') + ' ya provisionada por S/&nbsp;9&nbsp;000.<br>'
    'P8. El 1-4-20 se ' + u('az', 'recibe el pago') + ' de S/&nbsp;4&nbsp;200 de una cuenta ' + u('ve', 'castigada el año anterior') + '.')
s += paso(2, 'Qué pasa en cada caso') + ul([
    'Castigo: la cuenta ya no se cobrará; se usa la estimación creada antes. No hay gasto nuevo.',
    'Cuenta castigada que se cobra: ya no está en cuentas por cobrar ni en la estimación (se dieron de baja con el castigo). '
    'Todo el cobro es un ingreso por recupero.'])
s += paso(3, 'Los asientos') + asiento([
    ('P7', [('Estimación de cobranza dudosa', 'Act-', 9000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 9000)], 'Por el castigo.'),
    ('P8', [('Efectivo', 'Act', 4200, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 4200)],
     'Por el cobro de una cuenta castigada el año anterior.')])
s += p('El archivo trae además la «historia» de la cuenta de P8: venta (CxC / Ventas), estimación (Gasto / Estimación), castigo '
       '(Estimación / CxC) y, al final, el recupero. Sirve para ver por qué ya no hay nada que dar de baja.')
AJ_EJ += ej('aj29', 'Castigo y cobro de una cuenta ya castigada (ejercicio 4, preguntas 7 y 8)', 1,
            E4_INTRO + p('P7. Al 31-12-20 se castiga una cuenta por cobrar previamente provisionada por S/&nbsp;9&nbsp;000. '
                         'P8. El 1-4-20 se recibe el pago de S/&nbsp;4&nbsp;200 de una cuenta que se castigó el año anterior.'), s,
            'P7: Estimación / CxC 9&nbsp;000; P8: Efectivo / Ingreso por recupero 4&nbsp;200.', 'ok', 't-aj-cd')

# ---------------------------------------------------------------- aj30 · P9 costo de ventas con datos sueltos
e9_ii = 50000 + 5500 - 9000
e9_cv = r2(e9_ii + 810000 + 23000 - 14500 - 3500 - 35000)
e9_cv_sol = r2(e9_ii + 810000 + 23000 - 14500 - 35000)
assert (e9_ii, e9_cv, e9_cv_sol) == (46500, 826500, 830000)
s = paso(1, 'Leer el enunciado') + lect(
    u('az', 'Inventario inicial') + ' 50&nbsp;000; ' + u('az', 'inventario final') + ' 35&nbsp;000; compras brutas 810&nbsp;000; '
    'fletes 23&nbsp;000; devoluciones y rebajas 14&nbsp;500; ' + u('na', 'descuentos por pronto pago recibidos') + ' 3&nbsp;500; ' +
    u('az', 'donaciones de mercadería recibidas') + ' 5&nbsp;500; ' + u('ma', 'donaciones en efectivo otorgadas') + ' 12&nbsp;000; ' +
    u('ma', 'pérdida por robo de mercadería') + ' 9&nbsp;000.')
s += paso(2, 'Qué entra y qué no') + ul([
    'Donación de mercadería recibida: entró mercadería (Mercadería al debe, contra un ingreso). Sube la mercadería.',
    'Robo: salió mercadería (Mercadería al haber, contra una pérdida). Baja la mercadería.',
    'Donación <b>en efectivo</b> otorgada: es un gasto pagado con efectivo; no toca la mercadería. <b>Trampa:</b> no entra.',
    'Descuentos por pronto pago recibidos (obtenidos): CCV, restan en el costo de ventas.'])
s += paso(3, 'Costo de ventas') + calc([
    ('Mercadería antes del ajuste: 50&nbsp;000 + 5&nbsp;500 − 9&nbsp;000', e9_ii), ('+ Compras brutas', 810000), ('+ Fletes', 23000),
    ('− Devoluciones y rebajas sobre compras', -14500), ('− Descuentos por pronto pago obtenidos', -3500),
    ('− Inventario final', -35000), ('Costo de ventas', e9_cv, 'tot')])
s += paso(4, 'El asiento') + asiento([('P9', [('Costo de ventas', 'Gas', e9_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 14500, 0),
                                              ('Descuentos por pronto pago obtenidos', 'CCV', 3500, 0), ('Compras', 'CCV', 0, 810000),
                                              ('Fletes y seguros sobre compras', 'CCV', 0, 23000), ('Mercadería', 'Act', 0, 11500)],
                                       'Por el costo de ventas (Mercadería de 46&nbsp;500 a 35&nbsp;000).')])
AJ_EJ += ej('aj30', 'Costo de ventas con donaciones, robo y descuentos (ejercicio 4, pregunta 9)', 2,
            E4_INTRO + tabla(['Dato', 'S/'], [['Inventario inicial de mercadería', 50000], ['Inventario final de mercadería', 35000],
                                              ['Compras brutas', 810000], ['Fletes y seguros sobre compras', 23000],
                                              ['Devoluciones y rebajas sobre compras', 14500], ['Descuentos por pronto pago recibidos', 3500],
                                              ['Donaciones de mercadería recibidas', 5500], ['Donaciones en efectivo otorgadas', 12000],
                                              ['Pérdida por robo de mercadería', 9000]]) + p('Registra el asiento del costo de ventas.'),
            s, 'Costo de ventas S/&nbsp;826&nbsp;500; Mercadería se abona por 11&nbsp;500.', 'bad', 't-aj-cv',
            err='calcula el costo de ventas en <b>830&nbsp;000</b> sin restar los descuentos por pronto pago recibidos (3&nbsp;500). '
                'Con el criterio del curso son CCV: costo de ventas <b>826&nbsp;500</b> y el descuento se cierra al debe en el '
                'mismo asiento.')
ERR_AJ.append(('Ejercicio 4, pregunta 9 (costo de ventas)', 'Costo de ventas 830&nbsp;000 (sin descuentos obtenidos)',
               'Costo de ventas 826&nbsp;500: se restan los descuentos por pronto pago obtenidos (3&nbsp;500)'))

# ---------------------------------------------------------------- aj31 · P10 y P13
e10_cv = r2(30000 + 515000 + 50000 - 9800 - 500 - 55000)
e10_cv_sol = r2(30000 + 515000 + 50000 - 9800 - 55000)
assert (e10_cv, e10_cv_sol) == (529700, 530200)
E10 = [('Efectivo', 'Act', 20000, 4300, 15700, 0), ('Cuentas por cobrar comerciales', 'Act', 15000, 3000, 12000, 0),
       ('Mercadería', 'Act', 30000, 0, 30000, 0), ('Compras brutas', 'CCV', 500000, 0, 500000, 0),
       ('Fletes y seguros sobre compras', 'CCV', 50000, 0, 50000, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 0, 9800, 0, 9800),
       ('Ingreso por donaciones de mercadería', 'Ing', 0, 1000, 0, 1000),
       ('Descuentos por pronto pago obtenidos (el enunciado: «ingreso por descuentos»)', 'CCV', 0, 500, 0, 500),
       ('Ventas brutas', 'Ing', 0, 45000, 0, 45000), ('Gasto por sueldos (así, en la columna acreedora)', 'Gas', 0, 11500, 0, 11500),
       ('Capital social', 'Pn', 0, 500000, 0, 500000), ('Resultados acumulados', 'Pn', 0, 36000, 0, 36000),
       ('Reserva legal', 'Pn', 0, 3900, 0, 3900)]
assert sum(c[4] for c in E10) == sum(c[5] for c in E10) == 607700
s = paso(1, 'Leer el enunciado') + lect(
    'P10. El ' + u('az', 'inventario final físico') + ' al 31-12-20 es S/&nbsp;55&nbsp;000 y se olvidó registrar una ' +
    u('az', 'compra al crédito') + ' de S/&nbsp;15&nbsp;000. Registra la omisión y el costo de ventas.<br>'
    'P13. <b>Después</b> del asiento de costo de ventas aparece otra ' + u('az', 'compra al contado') + ' de S/&nbsp;30&nbsp;000 '
    'no registrada. Registra la omisión y el ajuste del costo de ventas.')
s += paso(2, 'P10: omisión y costo de ventas') + calc([
    ('Mercadería (inventario inicial)', 30000), ('+ Compras: 500&nbsp;000 + 15&nbsp;000', 515000), ('+ Fletes', 50000),
    ('− Devoluciones y rebajas', -9800), ('− Descuentos por pronto pago obtenidos', -500), ('− Inventario final', -55000),
    ('Costo de ventas', e10_cv, 'tot')])
s += p('La donación de mercadería recibida (1&nbsp;000) ya está dentro del saldo de Mercadería (30&nbsp;000): no se suma otra vez. '
       'Mercadería pasa de 30&nbsp;000 a 55&nbsp;000: se carga 25&nbsp;000.')
s += paso(3, 'P13: compra descubierta después del cierre del costo') + p(
    'Compras ya quedó en cero con el asiento del costo de ventas. La compra nueva vuelve a dejar 30&nbsp;000 en Compras: hay que '
    'pasarlos también al costo de ventas. El inventario final físico (55&nbsp;000) no cambia, así que Mercadería no se toca.')
s += calc([('Costo de ventas de P10', e10_cv), ('+ compra omitida', 30000), ('Costo de ventas final', e10_cv + 30000, 'tot')])
s += paso(4, 'Los asientos') + asiento([
    ('P10a', [('Compras', 'CCV', 15000, 0), ('Cuentas por pagar comerciales', 'Pas', 0, 15000)], 'Por la compra al crédito omitida.'),
    ('P10b', [('Costo de ventas', 'Gas', e10_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 9800, 0),
              ('Descuentos por pronto pago obtenidos', 'CCV', 500, 0), ('Mercadería', 'Act', 25000, 0),
              ('Compras', 'CCV', 0, 515000), ('Fletes y seguros sobre compras', 'CCV', 0, 50000)],
     'Por el costo de ventas (Mercadería de 30&nbsp;000 a 55&nbsp;000).'),
    ('P13a', [('Compras', 'CCV', 30000, 0), ('Efectivo', 'Act', 0, 30000)], 'Por la compra al contado omitida.'),
    ('P13b', [('Costo de ventas', 'Gas', 30000, 0), ('Compras', 'CCV', 0, 30000)], 'Por el traslado de la compra al costo de ventas.')])
s += nota('El balance del enunciado pone «gasto por sueldos» 11&nbsp;500 en la columna <b>acreedora</b> (así suma 607&nbsp;700). '
          'Un gasto tiene saldo deudor: es un error del enunciado que no afecta lo que se pide.')
AJ_EJ += ej('aj31', 'Compra omitida y costo de ventas, antes y después del asiento (ejercicio 4, preguntas 10 y 13)', 2,
            E4_INTRO + saldos_tab(E10, caption='Pregunta 10 · Balance de comprobación al 31-12-20 · en soles') +
            p('P10: inventario final físico S/&nbsp;55&nbsp;000; compra al crédito omitida S/&nbsp;15&nbsp;000. P13: luego del asiento '
              'de costo de ventas se encuentra otra compra al contado de S/&nbsp;30&nbsp;000 no registrada.'), s,
            'P10: costo de ventas S/&nbsp;529&nbsp;700 (Mercadería se carga 25&nbsp;000); P13: costo de ventas sube a S/&nbsp;559&nbsp;700.',
            'bad', 't-aj-cv t-aj-err',
            err='en P10 deja el descuento por pronto pago (500) como ingreso: costo de ventas 530&nbsp;200 en vez de <b>529&nbsp;700</b>. '
                'En P13 los asientos (Compras / Efectivo y Costo de ventas / Compras 30&nbsp;000) están bien, pero su tabla de '
                'comparación tiene celdas <b>#REF!</b> y pone «compras 530&nbsp;000» y «costo de ventas 545&nbsp;200»: olvida la compra '
                'de 15&nbsp;000 de P10 (compras correctas: 545&nbsp;000; costo de ventas final: 559&nbsp;700).')
ERR_AJ += [('Ejercicio 4, pregunta 10 (costo de ventas)', 'Costo de ventas 530&nbsp;200 (descuento de 500 como ingreso)',
            'Costo de ventas 529&nbsp;700'),
           ('Ejercicio 4, pregunta 13 (tabla «correcto»)', 'Compras 530&nbsp;000; costo de ventas 545&nbsp;200; celdas #REF!',
            'Compras 545&nbsp;000 (500&nbsp;000 + 15&nbsp;000 + 30&nbsp;000); costo de ventas final 559&nbsp;700')]

# ---------------------------------------------------------------- aj32 · P11 y P12
s = paso(1, 'Leer el enunciado') + lect(
    'P11. ' + u('az', 'Alquileres pagados por adelantado') + ' S/&nbsp;36&nbsp;000, pagados el 1 de agosto de 2020 por ' +
    u('az', '3 años') + '.<br>P12. Una ' + u('az', 'venta al crédito') + ' de S/&nbsp;85&nbsp;000 se registró ' +
    u('az', 'al contado y por S/&nbsp;95&nbsp;000') + '.')
s += paso(2, 'P11') + calc([('Alquiler mensual: 36&nbsp;000 / 36 meses', 1000), ('Meses de 2020: agosto a diciembre', 5),
                            ('Gasto por alquileres: 1&nbsp;000 × 5', 5000, 'tot')])
s += paso(3, 'P12') + cmp_tab([('Efectivo', 95000, ''), ('Ventas', '', 95000)],
                              [('Cuentas por cobrar comerciales', 85000, ''), ('Ventas', '', 85000)])
s += paso(4, 'Los asientos') + asiento([
    ('P11', [('Gasto por alquileres', 'Gas', 5000, 0), ('Alquileres pagados por adelantado', 'Act', 0, 5000)], 'Por el alquiler de agosto a diciembre.'),
    ('P12', [('Cuentas por cobrar comerciales', 'Act', 85000, 0), ('Ventas', 'Ing', 10000, 0), ('Efectivo', 'Act', 0, 95000)],
     'Por la venta al crédito de 85&nbsp;000 registrada al contado por 95&nbsp;000.')])
AJ_EJ += ej('aj32', 'Alquiler pagado por adelantado y venta mal registrada (ejercicio 4, preguntas 11 y 12)', 1,
            E4_INTRO + p('P11. Una empresa tiene alquileres pagados por adelantado por S/&nbsp;36&nbsp;000 al 31-12-20, pagados el '
                         '1 de agosto de 2020 con vigencia de 3 años. P12. El asistente registró una venta al crédito de '
                         'S/&nbsp;85&nbsp;000 como venta al contado por S/&nbsp;95&nbsp;000. Registra los ajustes.'), s,
            'P11: gasto por alquileres 5&nbsp;000; P12: CxC 85&nbsp;000 y Ventas 10&nbsp;000 / Efectivo 95&nbsp;000.', 'ok', 't-aj-dif t-aj-err')


# ================================================================ ejemplos similares (ejercicio 4 y Tennis Plaza)
# ex-aj26-1
x1, x2, x3 = dep(600000, 0, anios=25), dep(80000, 8000, tasa=0.20, meses=6), dep(30000, 3000, anios=10, meses=2)
assert (x1, x2, x3) == (24000, 7200, 450)
s = paso(1, 'Leer el enunciado') + lect(
    'Edificio: costo S/&nbsp;600&nbsp;000, sin valor residual, 25 años. Equipos: costo S/&nbsp;80&nbsp;000, ' +
    u('az', 'valor de rescate S/&nbsp;8&nbsp;000') + ', 20&nbsp;% anual, ' + u('az', 'comprados el 1 de julio') + '. Muebles: '
    'S/&nbsp;30&nbsp;000, valor residual S/&nbsp;3&nbsp;000, 10 años, ' + u('az', 'comprados el 20 de octubre') +
    '. Si la compra no es el día 1, se deprecia desde el mes siguiente.')
s += paso(2, 'Cálculos') + calc([('Edificio: 600&nbsp;000 / 25', x1), ('Equipos: (80&nbsp;000 − 8&nbsp;000) × 20&nbsp;% × 6/12 (julio cuenta: se compró el día 1)', x2),
                                  ('Muebles: (30&nbsp;000 − 3&nbsp;000) / 10 × 2/12 (noviembre y diciembre)', x3), ('Total', r2(x1 + x2 + x3), 'tot')])
s += p('Si el criterio fuera contar el mes de compra (como en el ejercicio 4), los muebles tendrían 3 meses: 675.')
s += paso(3, 'El asiento') + asiento([('1', [('Gasto por depreciación de edificios', 'Gas', x1, 0), ('Gasto por depreciación de equipos', 'Gas', x2, 0),
                                             ('Gasto por depreciación de muebles y enseres', 'Gas', x3, 0),
                                             ('Depreciación acumulada de edificios', 'Act-', 0, x1), ('Depreciación acumulada de equipos', 'Act-', 0, x2),
                                             ('Depreciación acumulada de muebles y enseres', 'Act-', 0, x3)], 'Por la depreciación del año.')])
AJ_EX += ex('aj26', 1, 'Tres activos: uno comprado el día 1 y otro a mitad de mes', 1, p('Calcula y registra la depreciación del año.'), s,
            'Edificio 24&nbsp;000; equipos 7&nbsp;200; muebles 450.', teo='t-aj-dep')

# ex-aj27-1
s = paso(1, 'Leer el enunciado') + lect(
    'El 1 de julio se ' + u('az', 'vende al contado') + ' una máquina por S/&nbsp;70&nbsp;000. Costo S/&nbsp;120&nbsp;000; ' +
    u('az', 'depreciación acumulada al 31 de diciembre anterior') + ' S/&nbsp;36&nbsp;000; vida útil 10 años, sin valor residual.')
s += paso(2, 'Cálculos') + calc([('Depreciación enero–junio: 120&nbsp;000 / 10 × 6/12', 6000), ('Depreciación acumulada: 36&nbsp;000 + 6&nbsp;000', 42000),
                                  ('Valor en libros: 120&nbsp;000 − 42&nbsp;000', 78000, 'sub'), ('Pérdida: 70&nbsp;000 − 78&nbsp;000', -8000, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('1', [('Gasto por depreciación de maquinaria y equipos', 'Gas', 6000, 0), ('Depreciación acumulada de maquinaria y equipos', 'Act-', 0, 6000)],
     'Por la depreciación hasta la venta.'),
    ('2', [('Efectivo', 'Act', 70000, 0), ('Depreciación acumulada de maquinaria y equipos', 'Act-', 42000, 0),
           ('Pérdida por venta de activo fijo', 'Gas', 8000, 0), ('Maquinaria y equipos', 'Act', 0, 120000)], 'Por la venta con pérdida.')])
AJ_EX += ex('aj27', 1, 'Venta de una máquina a mitad de año con pérdida', 2, p('Registra la venta.'), s, 'Pérdida por venta S/&nbsp;8&nbsp;000.', teo='t-aj-dep')

# ex-aj28-1
s = paso(1, 'Leer el enunciado') + lect(
    'a) Al cierre se registra una ' + u('ma', 'estimación') + ' de S/&nbsp;8&nbsp;000.<br>b) Se cobra S/&nbsp;1&nbsp;200 de una cuenta '
    'estimada ' + u('ma', 'este mismo año') + '.<br>c) Se cobra S/&nbsp;2&nbsp;000 de una cuenta estimada ' + u('ve', 'el año pasado') + '.')
s += paso(2, 'Los asientos') + asiento([
    ('a', [('Gasto por cobranza dudosa', 'Gas', 8000, 0), ('Estimación de cobranza dudosa', 'Act-', 0, 8000)], 'Por la estimación.'),
    ('b1', [('Efectivo', 'Act', 1200, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 1200)], 'Por el cobro.'),
    ('b2', [('Estimación de cobranza dudosa', 'Act-', 1200, 0), ('Gasto por cobranza dudosa', 'Gas', 0, 1200)], 'Mismo año: se revierte el gasto.'),
    ('c1', [('Efectivo', 'Act', 2000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 2000)], 'Por el cobro.'),
    ('c2', [('Estimación de cobranza dudosa', 'Act-', 2000, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 2000)],
     'Otro año: ingreso por recupero.')])
AJ_EX += ex('aj28', 1, 'Estimación, cobro del mismo año y cobro de otro año', 1, p('Registra las tres operaciones.'), s,
            'Gasto 8&nbsp;000; reversión del gasto 1&nbsp;200; ingreso por recupero 2&nbsp;000.', teo='t-aj-cd')

# ex-aj29-1
s = paso(1, 'Leer el enunciado') + lect('a) Se ' + u('az', 'castiga') + ' una cuenta provisionada de S/&nbsp;6&nbsp;500.<br>b) Un cliente '
                                         'paga S/&nbsp;1&nbsp;800 de una deuda ' + u('ve', 'castigada hace dos años') + '.')
s += paso(2, 'Los asientos') + asiento([
    ('a', [('Estimación de cobranza dudosa', 'Act-', 6500, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 6500)], 'Por el castigo.'),
    ('b', [('Efectivo', 'Act', 1800, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 1800)], 'Por el cobro de una cuenta castigada.')])
s += p('El castigo no cambia el total del activo: baja la cuenta por cobrar y baja la estimación que la restaba.')
AJ_EX += ex('aj29', 1, 'Castigo y recupero de una cuenta castigada', 1, p('Registra ambas operaciones.'), s,
            'Estimación / CxC 6&nbsp;500; Efectivo / Ingreso por recupero 1&nbsp;800.', teo='t-aj-cd')

# ex-aj30-1
y_ii = 40000 + 3000 - 4000
y_cv = y_ii + 500000 + 12000 - 8000 - 2000 - 28000
assert (y_ii, y_cv) == (39000, 513000)
s = paso(1, 'Leer el enunciado') + lect(
    'Inventario inicial 40&nbsp;000; inventario final 28&nbsp;000; compras 500&nbsp;000; fletes 12&nbsp;000; devoluciones 8&nbsp;000; ' +
    u('na', 'descuentos obtenidos') + ' 2&nbsp;000; ' + u('az', 'donación de mercadería recibida') + ' 3&nbsp;000; ' +
    u('ma', 'robo de mercadería') + ' 4&nbsp;000; ' + u('ma', 'donación en efectivo otorgada') + ' 5&nbsp;000.')
s += paso(2, 'Costo de ventas') + calc([('Mercadería: 40&nbsp;000 + 3&nbsp;000 − 4&nbsp;000', y_ii), ('+ Compras', 500000), ('+ Fletes', 12000),
                                         ('− Devoluciones', -8000), ('− Descuentos obtenidos', -2000), ('− Inventario final', -28000),
                                         ('Costo de ventas', y_cv, 'tot')])
s += p('La donación en efectivo (5&nbsp;000) no entra: no mueve mercadería.')
s += paso(3, 'El asiento') + asiento([('1', [('Costo de ventas', 'Gas', y_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 8000, 0),
                                             ('Descuentos por pronto pago obtenidos', 'CCV', 2000, 0), ('Compras', 'CCV', 0, 500000),
                                             ('Fletes y seguros sobre compras', 'CCV', 0, 12000), ('Mercadería', 'Act', 0, 11000)],
                                       'Por el costo de ventas (Mercadería de 39&nbsp;000 a 28&nbsp;000).')])
AJ_EX += ex('aj30', 1, 'Costo de ventas con datos que entran y datos que no', 2, p('Registra el costo de ventas.'), s,
            'Costo de ventas S/&nbsp;513&nbsp;000.', teo='t-aj-cv')

# ex-aj31-1
z_cv = 20000 + 310000 + 6000 - 4000 - 1000 - 25000
assert z_cv == 306000
s = paso(1, 'Leer el enunciado') + lect(
    'Saldos: Mercadería 20&nbsp;000; Compras 300&nbsp;000; Fletes 6&nbsp;000; Devoluciones 4&nbsp;000; Descuentos obtenidos 1&nbsp;000. '
    'Inventario final 25&nbsp;000. Se omitió una ' + u('az', 'compra al crédito') + ' de 10&nbsp;000. Después del costo de ventas '
    'aparece otra ' + u('az', 'compra al contado') + ' de 8&nbsp;000.')
s += paso(2, 'Cálculos') + calc([('Costo de ventas: 20&nbsp;000 + 310&nbsp;000 + 6&nbsp;000 − 4&nbsp;000 − 1&nbsp;000 − 25&nbsp;000', z_cv),
                                  ('Costo de ventas final (+ 8&nbsp;000)', z_cv + 8000, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('1', [('Compras', 'CCV', 10000, 0), ('Cuentas por pagar comerciales', 'Pas', 0, 10000)], 'Por la compra al crédito omitida.'),
    ('2', [('Costo de ventas', 'Gas', z_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 4000, 0),
           ('Descuentos por pronto pago obtenidos', 'CCV', 1000, 0), ('Mercadería', 'Act', 5000, 0), ('Compras', 'CCV', 0, 310000),
           ('Fletes y seguros sobre compras', 'CCV', 0, 6000)], 'Por el costo de ventas (Mercadería sube de 20&nbsp;000 a 25&nbsp;000).'),
    ('3', [('Compras', 'CCV', 8000, 0), ('Efectivo', 'Act', 0, 8000)], 'Por la compra al contado descubierta después.'),
    ('4', [('Costo de ventas', 'Gas', 8000, 0), ('Compras', 'CCV', 0, 8000)], 'Por el traslado de esa compra al costo de ventas.')])
AJ_EX += ex('aj31', 1, 'Inventario final mayor que el inicial y compra descubierta tarde', 2, p('Registra todo.'), s,
            'Costo de ventas 306&nbsp;000 y luego 314&nbsp;000; Mercadería se carga 5&nbsp;000.', teo='t-aj-cv')

# ex-aj32-1
s = paso(1, 'Leer el enunciado') + lect(
    'a) ' + u('az', 'Alquiler pagado por adelantado') + ' de S/&nbsp;48&nbsp;000 el 1 de marzo, por 2 años.<br>b) Una venta al crédito '
    'de S/&nbsp;30&nbsp;000 se registró al contado por S/&nbsp;33&nbsp;000.')
s += paso(2, 'Cálculos') + calc([('Alquiler mensual: 48&nbsp;000 / 24', 2000), ('Gasto de marzo a diciembre: 2&nbsp;000 × 10', 20000, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('a', [('Gasto por alquileres', 'Gas', 20000, 0), ('Alquileres pagados por adelantado', 'Act', 0, 20000)], 'Por 10 meses de alquiler devengado.'),
    ('b', [('Cuentas por cobrar comerciales', 'Act', 30000, 0), ('Ventas', 'Ing', 3000, 0), ('Efectivo', 'Act', 0, 33000)],
     'Por la venta al crédito registrada al contado y por más.')])
AJ_EX += ex('aj32', 1, 'Alquiler por adelantado desde marzo y venta registrada por más', 1, p('Registra los ajustes.'), s,
            'Gasto por alquileres 20&nbsp;000; CxC 30&nbsp;000 y Ventas 3&nbsp;000 / Efectivo 33&nbsp;000.', teo='t-aj-dif')

# ex-aj33-1
s = paso(1, 'Leer el enunciado') + lect(
    'a) Seguro de S/&nbsp;36&nbsp;000 ' + u('az', 'pagado el 1 de abril') + ' por un año.<br>b) Se ' + u('ve', 'cobró un alquiler') +
    ' de S/&nbsp;4&nbsp;000 que no se registró.<br>c) ' + u('ma', 'Sueldos de diciembre') + ' S/&nbsp;6&nbsp;500, ' + u('na', 'por pagar') + '.')
s += paso(2, 'Cálculos') + calc([('Seguro mensual: 36&nbsp;000 / 12', 3000), ('Abril a diciembre: 3&nbsp;000 × 9', 27000, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('a', [('Gasto por seguros', 'Gas', 27000, 0), ('Seguros pagados por adelantado', 'Act', 0, 27000)], 'Por 9 meses de seguro.'),
    ('b', [('Efectivo', 'Act', 4000, 0), ('Ingreso por alquileres', 'Ing', 0, 4000)], 'Por el alquiler cobrado.'),
    ('c', [('Gasto por sueldos', 'Gas', 6500, 0), ('Sueldos por pagar', 'Pas', 0, 6500)], 'Por los sueldos de diciembre.')])
AJ_EX += ex('aj33', 1, 'Seguro desde abril, alquiler cobrado y sueldos por pagar', 1, p('Registra los ajustes.'), s,
            'Gasto por seguros 27&nbsp;000; ingreso por alquileres 4&nbsp;000; sueldos por pagar 6&nbsp;500.', teo='t-aj-dif')

# ex-aj34-1
s = paso(1, 'Leer el enunciado') + lect(
    'Vehículos S/&nbsp;50&nbsp;000 (20&nbsp;% anual). El 15 de junio se ' + u('az', 'vendió al contado') + ' uno de ellos por '
    'S/&nbsp;18&nbsp;000: costo S/&nbsp;30&nbsp;000, depreciación acumulada al 31/12 anterior S/&nbsp;12&nbsp;000. No se registró '
    'ni la venta ni la depreciación del año.')
s += paso(2, 'Cálculos') + calc([('Depreciación del vendido, enero–junio: 30&nbsp;000 × 20&nbsp;% × 6/12', 3000),
                                  ('Depreciación acumulada: 12&nbsp;000 + 3&nbsp;000', 15000), ('Valor en libros: 30&nbsp;000 − 15&nbsp;000', 15000, 'sub'),
                                  ('Ganancia: 18&nbsp;000 − 15&nbsp;000', 3000, 'sub'),
                                  ('Depreciación del año de lo que queda: (50&nbsp;000 − 30&nbsp;000) × 20&nbsp;%', 4000, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('1', [('Gasto por depreciación de vehículos', 'Gas', 3000, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, 3000)], 'Depreciación del vendido.'),
    ('2', [('Efectivo', 'Act', 18000, 0), ('Depreciación acumulada de vehículos', 'Act-', 15000, 0), ('Vehículos', 'Act', 0, 30000),
           ('Ganancia por venta de activo fijo', 'Ing', 0, 3000)], 'Por la venta.'),
    ('3', [('Gasto por depreciación de vehículos', 'Gas', 4000, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, 4000)],
     'Depreciación del año de los vehículos que quedan.')])
AJ_EX += ex('aj34', 1, 'Venta de un vehículo y depreciación del resto', 2, p('Registra los ajustes.'), s,
            'Ganancia 3&nbsp;000; depreciación total del año 7&nbsp;000 (3&nbsp;000 + 4&nbsp;000).', teo='t-aj-dep')

# ex-aj35-1
s = paso(1, 'Leer el enunciado') + lect(
    'a) Venta ' + u('az', 'al crédito') + ' de S/&nbsp;20&nbsp;000 registrada al contado por S/&nbsp;24&nbsp;000.<br>b) Cobro de una '
    'cuenta de S/&nbsp;15&nbsp;000 con ' + u('ma', 'descuento por pronto pago') + ' de S/&nbsp;500 no registrado (se registró como '
    'si entraran 15&nbsp;000).<br>c) ' + u('az', 'Devolución de mercadería a un proveedor') + ' por S/&nbsp;800, cobrada en efectivo, no registrada.')
s += paso(2, 'Los asientos') + asiento([
    ('a', [('Cuentas por cobrar comerciales', 'Act', 20000, 0), ('Ventas', 'Ing', 4000, 0), ('Efectivo', 'Act', 0, 24000)], 'Corrige la venta.'),
    ('b', [('Gasto por descuentos por pronto pago concedidos', 'Gas', 500, 0), ('Efectivo', 'Act', 0, 500)], 'Por el descuento concedido.'),
    ('c', [('Efectivo', 'Act', 800, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 0, 800)], 'Por la devolución al proveedor.')])
AJ_EX += ex('aj35', 1, 'Tres correcciones: venta, descuento concedido y devolución', 1, p('Registra los ajustes.'), s,
            'CxC 20&nbsp;000 y Ventas 4&nbsp;000 / Efectivo 24&nbsp;000; descuento 500; devolución 800.', teo='t-aj-err')

# ex-aj36-1 y -2
w_cxc = 200000 + 10000 - 2000
w_req = r2(w_cxc * 0.05)
assert (w_cxc, w_req) == (208000, 10400)
s = paso(1, 'Leer el enunciado') + lect(
    'Cuentas por cobrar S/&nbsp;200&nbsp;000; estimación S/&nbsp;9&nbsp;000. a) Se omitió una venta al crédito de S/&nbsp;10&nbsp;000. '
    'b) Se ' + u('az', 'cobró una cuenta provisionada el año anterior') + ' por S/&nbsp;2&nbsp;000. c) La ' +
    u('az', 'estimación debe ser el 5&nbsp;%') + ' de las cuentas por cobrar.')
s += paso(2, 'Cálculo') + calc([('Cuentas por cobrar: 200&nbsp;000 + 10&nbsp;000 − 2&nbsp;000', w_cxc), ('Estimación requerida: 5&nbsp;%', w_req),
                                 ('Estimación que hay: 9&nbsp;000 − 2&nbsp;000', 7000), ('Ajuste', w_req - 7000, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('a', [('Cuentas por cobrar comerciales', 'Act', 10000, 0), ('Ventas', 'Ing', 0, 10000)], 'Venta omitida.'),
    ('b1', [('Efectivo', 'Act', 2000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 2000)], 'Cobro.'),
    ('b2', [('Estimación de cobranza dudosa', 'Act-', 2000, 0), ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 2000)], 'Recupero.'),
    ('c', [('Gasto por cobranza dudosa', 'Gas', 3400, 0), ('Estimación de cobranza dudosa', 'Act-', 0, 3400)], 'Ajuste de la estimación al 5&nbsp;%.')])
AJ_EX += ex('aj36', 1, 'Estimación como porcentaje del saldo (falta estimación)', 2, p('Registra los ajustes.'), s,
            'Recupero 2&nbsp;000; gasto por cobranza dudosa 3&nbsp;400.', teo='t-aj-cd')
s = paso(1, 'Leer el enunciado') + lect('Cuentas por cobrar S/&nbsp;150&nbsp;000; estimación S/&nbsp;12&nbsp;000. La ' +
                                         u('az', 'estimación debe ser el 6&nbsp;%') + ' de las cuentas por cobrar.')
s += paso(2, 'Cálculo') + calc([('Estimación requerida: 150&nbsp;000 × 6&nbsp;%', 9000), ('Estimación que hay', 12000),
                                 ('Sobra', -3000, 'tot')])
s += p('Si la estimación que hay es mayor que la requerida, se reduce: la estimación baja (al debe) contra un ingreso por recupero.')
s += paso(3, 'El asiento') + asiento([('1', [('Estimación de cobranza dudosa', 'Act-', 3000, 0),
                                             ('Ingreso por recupero de cuentas provisionadas', 'Ing', 0, 3000)], 'Por el exceso de estimación.')])
AJ_EX += ex('aj36', 2, 'Estimación como porcentaje del saldo (sobra estimación)', 2, p('Registra el ajuste.'), s,
            'Estimación / Ingreso por recupero 3&nbsp;000.', teo='t-aj-cd')

# ex-aj37-1
v_ii = 60000 - 2000 - 1500
v_cv = v_ii + 410000 + 8500 - 3700 - 52000
assert (v_ii, v_cv) == (56500, 419300)
s = paso(1, 'Leer el enunciado') + lect(
    'Saldos: Mercadería 60&nbsp;000; Compras 400&nbsp;000; Fletes 7&nbsp;000; Devoluciones 3&nbsp;000; ' + u('az', 'Mercadería en tránsito') +
    ' 10&nbsp;800 (incluye fletes 1&nbsp;500 y una rebaja de 700), que ya llegó. ' + u('ma', 'Donación de mercadería') + ' 2&nbsp;000 y ' +
    u('ma', 'pérdida de mercadería') + ' 1&nbsp;500, no registradas. Inventario final 52&nbsp;000.')
s += paso(2, 'Cálculos') + calc([('Compras de la mercadería en tránsito: 10&nbsp;800 − 1&nbsp;500 + 700', 10000),
                                  ('Mercadería antes del ajuste: 60&nbsp;000 − 2&nbsp;000 − 1&nbsp;500', v_ii),
                                  ('Costo de ventas: 56&nbsp;500 + 410&nbsp;000 + 8&nbsp;500 − 3&nbsp;700 − 52&nbsp;000', v_cv, 'tot')])
s += paso(3, 'Los asientos') + asiento([
    ('1', [('Compras', 'CCV', 10000, 0), ('Fletes y seguros sobre compras', 'CCV', 1500, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 0, 700),
           ('Mercadería en tránsito', 'Act', 0, 10800)], 'Llegada de la mercadería en tránsito.'),
    ('2', [('Gasto por donaciones', 'Gas', 2000, 0), ('Mercadería', 'Act', 0, 2000)], 'Donación.'),
    ('3', [('Pérdida de mercadería', 'Gas', 1500, 0), ('Mercadería', 'Act', 0, 1500)], 'Pérdida.'),
    ('4', [('Costo de ventas', 'Gas', v_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 3700, 0), ('Compras', 'CCV', 0, 410000),
           ('Fletes y seguros sobre compras', 'CCV', 0, 8500), ('Mercadería', 'Act', 0, 4500)], 'Costo de ventas.')])
AJ_EX += ex('aj37', 1, 'Mercadería en tránsito, donación, pérdida y costo de ventas', 2, p('Registra los ajustes.'), s,
            'Costo de ventas S/&nbsp;419&nbsp;300.', teo='t-aj-cv')


# ================================================================ ejemplos de hoja de trabajo y cierre
# ex-bk20-1 · Comercial Andes (con sumas y ajustes)
CA = [('Efectivo', 'Act', 90000, 30000, 60000, 0), ('Cuentas por cobrar comerciales', 'Act', 80000, 0, 80000, 0),
      ('Estimación de cobranza dudosa', 'Act-', 0, 2000, 0, 2000), ('Mercadería', 'Act', 25000, 0, 25000, 0),
      ('Compras', 'CCV', 150000, 0, 150000, 0), ('Fletes y seguros sobre compras', 'CCV', 5000, 0, 5000, 0),
      ('Devoluciones y rebajas sobre compras', 'CCV', 0, 3000, 0, 3000), ('Equipos', 'Act', 100000, 0, 100000, 0),
      ('Depreciación acumulada de equipos', 'Act-', 0, 20000, 0, 20000), ('Cuentas por pagar comerciales', 'Pas', 10000, 45000, 0, 35000),
      ('Capital social', 'Pn', 0, 140000, 0, 140000), ('Reserva legal', 'Pn', 0, 6000, 0, 6000),
      ('Resultados acumulados', 'Pn', 0, 14000, 0, 14000), ('Ventas', 'Ing', 0, 260000, 0, 260000),
      ('Gasto por sueldos', 'Gas', 40000, 0, 40000, 0), ('Gasto por alquileres', 'Gas', 20000, 0, 20000, 0)]
assert sum(c[2] for c in CA) == sum(c[3] for c in CA) == 520000 and sum(c[4] for c in CA) == sum(c[5] for c in CA) == 480000
ca_est = r2(86000 * 0.05 - 2000)
ca_cv = 25000 + 150000 + 5000 - 3000 - 22000
CA_AS = [('a', [('Gasto por depreciación de equipos', 'Gas', 10000, 0), ('Depreciación acumulada de equipos', 'Act-', 0, 10000)], 'Depreciación 10&nbsp;%.'),
         ('b', [('Gasto por sueldos', 'Gas', 4000, 0), ('Sueldos por pagar', 'Pas', 0, 4000)], 'Sueldos de diciembre por pagar.'),
         ('c', [('Cuentas por cobrar comerciales', 'Act', 6000, 0), ('Ventas', 'Ing', 0, 6000)], 'Venta al crédito omitida.'),
         ('d', [('Gasto por cobranza dudosa', 'Gas', ca_est, 0), ('Estimación de cobranza dudosa', 'Act-', 0, ca_est)],
          'Estimación al 5&nbsp;% de 86&nbsp;000 (4&nbsp;300 − 2&nbsp;000).'),
         ('e', [('Costo de ventas', 'Gas', ca_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 3000, 0), ('Compras', 'CCV', 0, 150000),
                ('Fletes y seguros sobre compras', 'CCV', 0, 5000), ('Mercadería', 'Act', 0, 3000)], 'Costo de ventas (inventario final 22&nbsp;000).')]
ca_rows, CAN, CAE, CAO = ws_rows(CA, [e[1] for e in CA_AS])
CA_WS, CAD = ws('Comercial Andes', 'Hoja de trabajo al 31 de diciembre · en soles', ca_rows, sumas=True, ir=0.295,
                reserva=dict(cap=140000, previa=6000), check_id='exbk20')
assert (CAD['uai'], CAD['ir'], CAD['un'], CAD['res'], CAD['ra_fin']) == (34700, 10236.5, 24463.5, 2446.35, 36017.15), CAD
CA_ESF = eeff('Comercial Andes', 'Estado de situación financiera al 31 de diciembre · en soles', esf_rows(
    [('Efectivo', 60000), ('Cuentas por cobrar comerciales (86&nbsp;000 − 4&nbsp;300)', 81700), ('Mercadería', 22000)],
    [('Equipos (100&nbsp;000 − 30&nbsp;000)', 70000)],
    [('Cuentas por pagar comerciales', 35000), ('Sueldos por pagar', 4000), ('Impuesto a la renta por pagar', CAD['ir'])], [],
    [('Capital social', 140000), ('Reserva legal', r2(6000 + CAD['res'])), ('Resultados acumulados', CAD['ra_fin'])]), check='ta=tpp')
s = paso(1, 'Leer el enunciado') + lect(
    'Con el ' + u('az', 'balance de sumas y saldos') + ' de Comercial Andes y estos ajustes, completa la hoja: a) ' +
    u('ma', 'depreciación') + ' de equipos 10&nbsp;%; b) ' + u('na', 'sueldos de diciembre por pagar') + ' S/&nbsp;4&nbsp;000; c) ' +
    u('ve', 'venta al crédito omitida') + ' S/&nbsp;6&nbsp;000; d) la ' + u('az', 'estimación debe ser el 5&nbsp;%') + ' de las cuentas por '
    'cobrar; e) ' + u('az', 'inventario final') + ' S/&nbsp;22&nbsp;000. IR 29.5&nbsp;%; reserva legal 10&nbsp;%.')
s += paso(2, 'Los ajustes') + asiento(CA_AS)
s += paso(3, 'La hoja de trabajo') + CA_WS
s += paso(4, 'Impuesto y reserva') + calc([('Utilidad antes de impuestos', CAD['uai']), ('IR: 34&nbsp;700 × 29.5&nbsp;%', CAD['ir']),
                                            ('Utilidad neta', CAD['un'], 'sub'), ('Reserva legal: 10&nbsp;%', CAD['res']),
                                            ('Resultados acumulados finales: 14&nbsp;000 + 24&nbsp;463.50 − 2&nbsp;446.35', CAD['ra_fin'], 'tot')])
s += paso(5, 'Estado de situación financiera') + CA_ESF
BK_EX += ex('bk20', 1, 'Hoja de trabajo con balance de sumas y cinco ajustes', 3,
            p('Comercial Andes.') + saldos_tab(CA, caption='Comercial Andes · Balance de comprobación al 31 de diciembre · en soles'), s,
            'Utilidad neta S/&nbsp;24&nbsp;463.50; reserva legal 2&nbsp;446.35; total activo = total pasivo y patrimonio.',
            teo='t-bk-pasos t-bk-ir')

# ex-bk21-1 · Servicios Lima (desde saldos ajustados, reserva con tope)
SL = [('Efectivo', 'Act', 0, 0, 125000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 0, 40000, 0),
      ('Estimación de cobranza dudosa', 'Act-', 0, 0, 0, 2000), ('Mercadería', 'Act', 0, 0, 15000, 0), ('Equipos', 'Act', 0, 0, 60000, 0),
      ('Depreciación acumulada de equipos', 'Act-', 0, 0, 0, 18000), ('Cuentas por pagar comerciales', 'Pas', 0, 0, 0, 22000),
      ('Sueldos por pagar', 'Pas', 0, 0, 0, 3000), ('Capital social', 'Pn', 0, 0, 0, 100000), ('Reserva legal', 'Pn', 0, 0, 0, 18000),
      ('Resultados acumulados', 'Pn', 0, 0, 0, 12000), ('Ventas', 'Ing', 0, 0, 0, 300000), ('Ingreso por alquileres', 'Ing', 0, 0, 0, 15000),
      ('Costo de ventas', 'Gas', 0, 0, 180000, 0), ('Gasto por sueldos', 'Gas', 0, 0, 60000, 0),
      ('Gasto por depreciación de equipos', 'Gas', 0, 0, 6000, 0), ('Gasto por cobranza dudosa', 'Gas', 0, 0, 1000, 0),
      ('Gasto por intereses', 'Gas', 0, 0, 3000, 0)]
assert sum(c[4] for c in SL) == sum(c[5] for c in SL) == 490000
sl_rows, SLN, SLE, SLO = ws_rows(SL, [])
SL_WS, SLD = ws('Comercial Lima', 'Hoja de trabajo desde saldos ajustados · en soles', sl_rows, ir=0.295,
                reserva=dict(cap=100000, previa=18000), check_id='exbk21')
assert (SLD['uai'], SLD['ir'], SLD['un'], SLD['res'], SLD['ra_fin']) == (65000, 19175, 45825, 2000, 55825), SLD
s = paso(1, 'Leer el enunciado') + lect('Saldos ajustados de Comercial Lima. ' + u('ma', 'IR 29.5&nbsp;%') + '. ' + u('mo', 'Reserva legal') +
                                         ': 10&nbsp;% de la utilidad neta con ' + u('mo', 'tope del 20&nbsp;% del capital') +
                                         '; ya hay S/&nbsp;18&nbsp;000 de reserva.')
s += paso(2, 'La hoja') + SL_WS
s += paso(3, 'La reserva legal con tope') + calc([('Utilidad neta', SLD['un']), ('10&nbsp;% de la utilidad neta', r2(SLD['un'] * 0.1)),
                                                   ('Tope: 20&nbsp;% × 100&nbsp;000 = 20&nbsp;000; ya hay 18&nbsp;000; falta', 2000),
                                                   ('Reserva del año (la menor)', SLD['res'], 'tot')])
s += p('Una vez que la reserva llega al 20&nbsp;% del capital, ya no se sigue separando. El interés es gasto financiero en el '
       'estado de resultados; el alquiler, otro ingreso de operación.')
BK_EX += ex('bk21', 1, 'De saldos ajustados a estados, con reserva legal topada', 2,
            saldos_tab(SL, sumas=False, caption='Comercial Lima · Saldos ajustados · en soles') + p('Completa la hoja de trabajo.'), s,
            'Utilidad neta 45&nbsp;825; reserva legal 2&nbsp;000 (por el tope); resultados acumulados finales 55&nbsp;825.', teo='t-bk-res t-bk-dist')

# ex-bk22-1 · Deportes Sur (ajustes, IR 30 % y dividendos)
DS = [('Efectivo', 'Act', 0, 0, 141000, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 0, 50000, 0),
      ('Estimación de cobranza dudosa', 'Act-', 0, 0, 0, 1500), ('Mercadería', 'Act', 0, 0, 30000, 0), ('Compras', 'CCV', 0, 0, 200000, 0),
      ('Fletes y seguros sobre compras', 'CCV', 0, 0, 4000, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 0, 0, 0, 2500),
      ('Seguros pagados por adelantado', 'Act', 0, 0, 12000, 0), ('Vehículos', 'Act', 0, 0, 80000, 0),
      ('Depreciación acumulada de vehículos', 'Act-', 0, 0, 0, 16000), ('Cuentas por pagar comerciales', 'Pas', 0, 0, 0, 40000),
      ('Alquileres cobrados por adelantado', 'Pas', 0, 0, 0, 9000), ('Capital social', 'Pn', 0, 0, 0, 150000),
      ('Reserva legal', 'Pn', 0, 0, 0, 10000), ('Resultados acumulados', 'Pn', 0, 0, 0, 20000), ('Ventas', 'Ing', 0, 0, 0, 330000),
      ('Gasto por sueldos', 'Gas', 0, 0, 50000, 0), ('Gasto por luz, agua y teléfono', 'Gas', 0, 0, 12000, 0)]
assert sum(c[4] for c in DS) == sum(c[5] for c in DS) == 579000
ds_cv = 28000 + 200000 + 4000 - 2500 - 26000
DS_AS = [('a', [('Gasto por seguros', 'Gas', 3000, 0), ('Seguros pagados por adelantado', 'Act', 0, 3000)], 'Seguro de octubre a diciembre (12&nbsp;000 × 3/12).'),
         ('b', [('Alquileres cobrados por adelantado', 'Pas', 3000, 0), ('Ingreso por alquileres', 'Ing', 0, 3000)],
          'Alquiler devengado de noviembre y diciembre (9&nbsp;000 × 2/6).'),
         ('c', [('Gasto por depreciación de vehículos', 'Gas', 16000, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, 16000)], 'Depreciación 20&nbsp;%.'),
         ('d', [('Pérdida por robo de mercadería', 'Gas', 2000, 0), ('Mercadería', 'Act', 0, 2000)], 'Robo de mercadería.'),
         ('e', [('Costo de ventas', 'Gas', ds_cv, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 2500, 0), ('Compras', 'CCV', 0, 200000),
                ('Fletes y seguros sobre compras', 'CCV', 0, 4000), ('Mercadería', 'Act', 0, 2000)], 'Costo de ventas (inventario final 26&nbsp;000).')]
ds_rows, DSN, DSE, DSO = ws_rows(DS, [e[1] for e in DS_AS])
DS_WS, DSD = ws('Deportes Sur', 'Hoja de trabajo al 31 de diciembre · en soles', ds_rows, ir=0.30, reserva=dict(cap=150000, previa=10000),
                dividendos=lambda un: r2(un * 0.40), check_id='exbk22')
assert (DSD['uai'], DSD['ir'], DSD['un'], DSD['div'], DSD['res'], DSD['ra_fin']) == (46500, 13950, 32550, 13020, 3255, 36275), DSD
s = paso(1, 'Leer el enunciado') + lect(
    'Saldos de Deportes Sur. Ajustes: a) seguro de S/&nbsp;12&nbsp;000 ' + u('az', 'pagado el 1 de octubre') + ' por un año; b) el '
    + u('na', 'alquiler cobrado por adelantado') + ' (S/&nbsp;9&nbsp;000) cubre 6 meses desde el 1 de noviembre; c) depreciación de '
    'vehículos 20&nbsp;%; d) ' + u('ma', 'robo de mercadería') + ' S/&nbsp;2&nbsp;000; e) inventario final S/&nbsp;26&nbsp;000. ' +
    u('ma', 'IR 30&nbsp;%') + '; se ' + u('mo', 'declaran dividendos del 40&nbsp;%') + ' de la utilidad neta; reserva legal 10&nbsp;%.')
s += paso(2, 'Los ajustes') + asiento(DS_AS)
s += paso(3, 'La hoja de trabajo') + DS_WS
s += paso(4, 'Reparto de la utilidad') + calc([('Utilidad antes de impuestos', DSD['uai']), ('IR 30&nbsp;%', DSD['ir']), ('Utilidad neta', DSD['un'], 'sub'),
                                                ('Dividendos: 40&nbsp;% × 32&nbsp;550 (por pagar)', DSD['div']), ('Reserva legal: 10&nbsp;% × 32&nbsp;550', DSD['res']),
                                                ('Resultados acumulados finales: 20&nbsp;000 + 32&nbsp;550 − 13&nbsp;020 − 3&nbsp;255', DSD['ra_fin'], 'tot')])
s += p('Los dividendos declarados y no pagados son un pasivo (dividendos por pagar) y salen de la columna de resultados acumulados.')
BK_EX += ex('bk22', 1, 'Hoja de trabajo con devengados, IR de 30&nbsp;% y dividendos', 3,
            p('Deportes Sur.') + saldos_tab(DS, sumas=False, caption='Deportes Sur · Balance de comprobación al 31 de diciembre · en soles'), s,
            'Utilidad neta 32&nbsp;550; dividendos por pagar 13&nbsp;020; reserva legal 3&nbsp;255; resultados acumulados 36&nbsp;275.',
            teo='t-bk-pasos t-bk-res')

# ex-ci20-1 / ex-ci21-1 / ex-ci22-1 · cierres de los ejemplos anteriores
for base, nm, N, E, O, D, extra in (
        ('ci20', 'Comercial Andes', CAN, CAE, CAO, CAD, 'IR 29.5&nbsp;%; reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital'),
        ('ci21', 'Comercial Lima', SLN, SLE, SLO, SLD, 'IR 29.5&nbsp;%; reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital'),
        ('ci22', 'Deportes Sur', DSN, DSE, DSO, DSD, 'IR 30&nbsp;%; dividendos declarados: 40&nbsp;% de la utilidad neta; reserva legal 10&nbsp;%')):
    E_ = cierre_entries(N, E, O, D['ir'], D['un'], D['res'], div=D['div'], ra_fin=D['ra_fin'])
    s = paso(1, 'Leer el enunciado') + lect('Con los saldos ajustados de ' + nm + ' (' + extra + '), registra el ' + u('ma', 'impuesto') +
                                             (', los ' + u('mo', 'dividendos') if D['div'] else '') + ', la ' + u('mo', 'reserva legal') +
                                             ' y los ' + u('mo', 'asientos de cierre') + '.')
    s += paso(2, 'Cifras') + calc([('Impuesto a la renta', D['ir']), ('Utilidad neta', D['un'])] +
                                  ([('Dividendos declarados', D['div'])] if D['div'] else []) +
                                  [('Reserva legal', D['res']), ('Resultados acumulados finales', D['ra_fin'], 'tot')])
    s += paso(3, 'Los asientos (orden del curso)') + asiento(E_)
    CI_EX += ex(base, 1, 'Cierre de ' + nm, 2, adj_tab(N, E, O, nm + ' · Saldos ajustados · en soles'), s,
                'Utilidad neta %s a resultados acumulados; reserva legal %s%s.' % (
                    S(D['un']), S(D['res']), ('; dividendos por pagar ' + S(D['div'])) if D['div'] else ''),
                teo='t-ci-orden t-ci-res t-ci-dist')


# ---------------------------------------------------------------- orden final de los artículos (por número de id)
def _ordenar(h):
    arts = re.findall(r'  <article .*?</article>\n', h, re.S)
    assert ''.join(arts) == h
    key = lambda a: [int(x) for x in re.findall(r'id="[a-z-]*?(\d+)(?:-(\d+))?"', a)[0] if x]
    return ''.join(sorted(arts, key=key))


AJ_EJ, BK_EJ, CI_EJ, AJ_EX, BK_EX, CI_EX = [_ordenar(x) for x in (AJ_EJ, BK_EJ, CI_EJ, AJ_EX, BK_EX, CI_EX)]

# comprobación: tras el asiento del costo de ventas, las cuentas CCV quedan en cero en todas las hojas
for _N, _E in ((CHN, CHE), (TPN, TPE), (CAN, CAE), (DSN, DSE)):
    for _c, _v in _N.items():
        assert _E[_c] != 'CCV' or abs(_v) < 0.005, (_c, _v)
