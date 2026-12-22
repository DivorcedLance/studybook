"""Solucionarios de PC4 antiguas (2025-2 hacia atrás) para la Unidad 4 de Fundamentos de Contabilidad.

Expone tres cadenas HTML: AJ (ajustes), BK (balance constructivo) y CI (cierre). build.py las inserta.
Ciclos: 2025-2 (fotos, sin solucionario), 2025-1, 2025-0, 2024-2 y 2024-1. Las PC4 2024-0 y 2023-2 son de otro tema
(costos, CVU y ratios) y no se incluyen.
"""
from lib import *

WC = '<span class="chip warnc">Sin solucionario</span>'
BAD = '<span class="chip bad">Error en el solucionario</span>'


def u(t, c):
    return '<span class="u u-%s">%s</span>' % (c, t)


def az(t): return u(t, 'az')
def na(t): return u(t, 'na')
def mo(t): return u(t, 'mo')
def ve(t): return u(t, 've')
def ma(t): return u(t, 'ma')


def close(a, b, msg=''):
    assert abs(r2(a) - r2(b)) < 0.006, 'cálculo: %s != %s %s' % (a, b, msg)


def saldos_finales(cuentas, extra=()):
    """Saldo ajustado de cada cuenta de la lista de ws (positivo = deudor)."""
    out = []
    for c in cuentas:
        net = r2((c.get('sd', 0) or 0) - (c.get('sa', 0) or 0) + (c.get('ad', 0) or 0) - (c.get('ah', 0) or 0))
        out.append((c['c'], c['e'], net, c.get('ra', False)))
    return out + list(extra)


def cierre_balance(saldos, num, glosa):
    """Asiento de cierre de las cuentas de balance: las de saldo acreedor al debe y las de saldo deudor al haber."""
    rows = [(c, e, -v, 0) for c, e, v in saldos if v < 0] + [(c, e, 0, v) for c, e, v in saldos if v > 0]
    return (num, rows, glosa)


AJ, BK, CI = [], [], []
n_aj, n_bk, n_ci = [20], [20], [20]


def add(lst, cnt, pref, title, d, enun, sol, resp, chip, teo, err=None, extra_chip=''):
    i = cnt[0]
    cnt[0] += 1
    lst.append(art('sl-%s-%d' % (pref, i), str(i), title, d, enun, sol, resp, kind='sl', chip=chip, teo=teo,
                   err=err, extra_chip=extra_chip))


# =====================================================================================================
# PC4 2025-2 (Sección B, fotos del enunciado; no hay solucionario)
# =====================================================================================================
BC252 = [  # cuenta, elemento, sumas debe, sumas haber, saldo deudor, saldo acreedor
    ('Efectivo', 'Act', 254550, 210000, 44550, 0),
    ('Inversiones en valores a corto plazo', 'Act', 15000, 0, 15000, 0),
    ('Cuentas por cobrar comerciales', 'Act', 345000, 275500, 69500, 0),
    ('Estimación para cuentas de cobranza dudosa', 'Act-', 0, 12000, 0, 12000),
    ('Mercadería', 'Act', 70500, 0, 70500, 0),
    ('Mercadería en tránsito', 'Act', 13500, 0, 13500, 0),
    ('Publicidad pagada por adelantado', 'Act', 4800, 0, 4800, 0),
    ('Alquileres pagados por adelantado', 'Act', 36000, 0, 36000, 0),
    ('Terreno', 'Act', 229000, 0, 229000, 0),
    ('Edificio', 'Act', 80500, 0, 80500, 0),
    ('Depreciación acumulada de edificio', 'Act-', 0, 24150, 0, 24150),
    ('Maquinaria y equipos', 'Act', 125000, 0, 125000, 0),
    ('Depreciación acumulada de maquinaria y equipo', 'Act-', 0, 50000, 0, 50000),
    ('Intangibles', 'Act', 12000, 0, 12000, 0),
    ('Amortización acumulada de intangibles', 'Act-', 0, 4000, 0, 4000),
    ('Sobregiro bancario', 'Pas', 0, 5000, 0, 5000),
    ('Tributos por pagar', 'Pas', 0, 24000, 0, 24000),
    ('Cuentas por pagar comerciales', 'Pas', 0, 135000, 0, 135000),
    ('Préstamos por pagar', 'Pas', 0, 87000, 0, 87000),
    ('Anticipos de clientes', 'Pas', 0, 8000, 0, 8000),
    ('Alquileres cobrados por adelantado', 'Pas', 0, 48000, 0, 48000),
    ('Capital social', 'Pn', 0, 150000, 0, 150000),
    ('Reserva legal', 'Pn', 0, 20000, 0, 20000),
    ('Compras', 'CCV', 180000, 0, 180000, 0),
    ('Devoluciones y rebajas sobre compras', 'CCV', 0, 7500, 0, 7500),
    ('Fletes y seguros sobre compras', 'CCV', 3500, 0, 3500, 0),
    ('Sueldos', 'Gas', 55000, 0, 55000, 0),
    ('Luz, agua y teléfono', 'Gas', 12000, 0, 12000, 0),
    ('Ventas', 'Ing', 0, 350000, 0, 350000),
    ('Devoluciones y rebajas sobre ventas', 'Ing-', 57000, 0, 57000, 0),
    ('Cobranza dudosa (gasto)', 'Gas', 12000, 0, 12000, 0),
    ('Resultados acumulados', 'Pn', 0, 95200, 0, 95200),
]
AJ.append(group('grp-ajustes-c252', 'Ciclo 2025-2',
                'PC4 2025-2, pregunta 1 (13 puntos): nueve ítems de ajuste de fin de año sobre un balance de comprobación. No hay '
                'solucionario oficial: la solución es nuestra.'))
BK.append(group('grp-constructivo-c252', 'Ciclo 2025-2',
                'PC4 2025-2, pregunta 2 (7 puntos): completar la hoja desde los saldos ajustados. Sin solucionario oficial.'))
close(sum(r[2] for r in BC252), 1505350); close(sum(r[3] for r in BC252), 1505350)
close(sum(r[4] for r in BC252), 1019850); close(sum(r[5] for r in BC252), 1019850)


def bc_tabla(bc, caption, sumas=True):
    if sumas:
        rows = [[c, a or '—', b or '—', x or '—', y or '—'] for c, e, a, b, x, y in bc]
        rows.append(dict(cells=['<b>Total</b>', sum(r[2] for r in bc), sum(r[3] for r in bc), sum(r[4] for r in bc),
                                sum(r[5] for r in bc)], cls='tot'))
        return tabla(['Cuenta', 'Sumas · debe', 'Sumas · haber', 'Saldo deudor', 'Saldo acreedor'], rows, caption=caption)
    rows = [[c, x or '—', y or '—'] for c, e, a, b, x, y in bc]
    rows.append(dict(cells=['<b>Total</b>', sum(r[4] for r in bc), sum(r[5] for r in bc)], cls='tot'))
    return tabla(['Cuenta', 'Saldo deudor', 'Saldo acreedor'], rows, caption=caption)


INTRO252 = ('<p>La empresa comercial cierra sus estados financieros del periodo 2024. Con el balance de comprobación al '
            '31 de diciembre de 2024 se pide ejecutar los siguientes ajustes (de aplicar).</p>')
BCT252 = bc_tabla(BC252, 'Balance de comprobación al 31 de diciembre de 2024 (en soles)')

# ---- Ítem 1: costo de ventas con pérdida y donaciones
II_aj = r2(70500 - 2800 + 1700 - 5400)
close(II_aj, 64000)
CV252 = r2(II_aj + 180000 + 3500 - 7500 - 35500)
close(CV252, 204500)
dif_merc = r2(35500 - II_aj)  # -28500 -> haber
a = asiento([
    ('1', [('Pérdida de mercadería', 'Gas', 2800, 0), ('Mercadería', 'Act', 0, 2800)],
     'Por la pérdida de mercadería detectada en el inventario físico.'),
    ('2', [('Mercadería', 'Act', 1700, 0), ('Ingreso por donación recibida', 'Ing', 0, 1700)],
     'Por la mercadería recibida en donación de una empresa relacionada.'),
    ('3', [('Gasto por donaciones', 'Gas', 5400, 0), ('Mercadería', 'Act', 0, 5400)],
     'Por la mercadería entregada en donación a la Teletón.'),
    ('4', [('Costo de ventas', 'Gas', CV252, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 7500, 0),
           ('Compras', 'CCV', 0, 180000), ('Fletes y seguros sobre compras', 'CCV', 0, 3500),
           ('Mercadería', 'Act', 0, -dif_merc)],
     'Por el ajuste del costo de ventas (sistema periódico): inventario final físico S/&nbsp;35&nbsp;500.'),
])
add(AJ, n_aj, 'aj', 'Costo de ventas con pérdida y donaciones de mercadería', 3,
    INTRO252 + BCT252 + '<p><b>1. Costo de ventas.</b> El resultado del inventario físico al final del año fue de '
    'S/&nbsp;35&nbsp;500, identificándose una pérdida de mercadería de S/&nbsp;2&nbsp;800. Esta pérdida no se registró. '
    'Tampoco se registraron la mercadería recibida como donación de una empresa relacionada por un valor de '
    'S/&nbsp;1&nbsp;700 y la mercadería entregada en donación en la Teletón por S/&nbsp;5&nbsp;400.</p>',
    paso(1, 'Leer el enunciado') +
    lect('El ' + az('inventario físico final') + ' es S/&nbsp;35&nbsp;500. Hay tres hechos que no pasaron por la cuenta '
         'Mercadería: una ' + ma('pérdida de S/&nbsp;2&nbsp;800') + ', una ' + ve('donación recibida de S/&nbsp;1&nbsp;700') +
         ' y una ' + ma('donación entregada de S/&nbsp;5&nbsp;400') + '. El costo de ventas usa el saldo de ' +
         az('Mercadería (S/&nbsp;70&nbsp;500)') + ', las compras, los fletes y las devoluciones del balance.') +
    paso(2, 'Primero, los tres movimientos que faltan') +
    '<p>El conteo físico ya refleja la realidad (la mercadería perdida y la donada ya no están; la recibida sí). Si no '
    'registramos estos hechos por separado, todo se iría al costo de ventas y lo inflaría. Por eso: la pérdida es un '
    'gasto, la donación entregada es un gasto y la donación recibida es un ingreso (así lo hace el solucionario de la '
    'PC4 2024-2: Mercadería / Ingreso por donación recibida). Los tres mueven la cuenta Mercadería.</p>' +
    calc([('Mercadería según balance', 70500), ('(−) Pérdida de mercadería', -2800), ('(+) Donación recibida', 1700),
          ('(−) Donación entregada', -5400), ('Mercadería antes del ajuste del costo de ventas', II_aj, 'tot')]) +
    paso(3, 'Costo de ventas') +
    calc([('Inventario inicial (ya corregido)', II_aj), ('(+) Compras', 180000), ('(+) Fletes y seguros sobre compras', 3500),
          ('(−) Devoluciones y rebajas sobre compras', -7500), ('(−) Inventario final físico', -35500),
          ('Costo de ventas', CV252, 'tot')]) +
    '<p>La cuenta Mercadería debe quedar en S/&nbsp;35&nbsp;500: tiene S/&nbsp;64&nbsp;000, así que va al <b>haber</b> por '
    'S/&nbsp;28&nbsp;500. La <b>Mercadería en tránsito</b> (S/&nbsp;13&nbsp;500) no entra: todavía no llega al almacén, no '
    'forma parte del conteo físico y sigue como activo.</p>' +
    paso(4, 'Los asientos') + a +
    nota('Si te olvidas de los asientos 1 a 3, el costo de ventas sale S/&nbsp;211&nbsp;000. La utilidad final es la misma '
         '(211&nbsp;000 = 204&nbsp;500 + 2&nbsp;800 + 5&nbsp;400 − 1&nbsp;700), pero el costo de ventas y la utilidad bruta '
         'quedan mal y la donación recibida no aparece como ingreso.'),
    'Pérdida de mercadería S/&nbsp;2&nbsp;800, donación recibida S/&nbsp;1&nbsp;700 (Ing), donación entregada '
    'S/&nbsp;5&nbsp;400 (Gas) y costo de ventas S/&nbsp;204&nbsp;500 (Mercadería al haber S/&nbsp;28&nbsp;500).',
    'PC4 2025-2 · Preg. 1 (ítem 1)', 't-aj-cv', extra_chip=WC)

# ---- Ítem 2: gastos acumulados
INT252 = r2(87000 * 0.10 * 6 / 12)
close(INT252, 4350)
a = asiento([
    ('5', [('Gasto por sueldos', 'Gas', 5000, 0), ('Remuneraciones por pagar', 'Pas', 0, 5000)],
     'Por la provisión de la planilla de diciembre de 2024, pagada el 6 de enero de 2025.'),
    ('6', [('Gasto por intereses', 'Gas', INT252, 0), ('Intereses por pagar', 'Pas', 0, INT252)],
     'Por los intereses devengados del préstamo de julio a diciembre de 2024 (6 meses).'),
])
add(AJ, n_aj, 'aj', 'Gastos acumulados: sueldos de diciembre e intereses del préstamo', 1,
    INTRO252 + '<p><b>2. Gastos acumulados.</b></p><p>a. Por política de la empresa, los sueldos se pagan el último día '
    'útil de cada mes y ascienden a S/&nbsp;5&nbsp;000 mensual. Sin embargo, el pago de diciembre recién se realizó el 6 de '
    'enero de 2025. Está pendiente de registro la provisión de la planilla de diciembre 2025 [sic: es diciembre de 2024].</p>'
    '<p>b. Se recibió un préstamo bancario por S/&nbsp;87&nbsp;000 el 1 de julio de 2024 por un plazo de 1 año y con una '
    'tasa de interés del 10&nbsp;% anual. El pago del principal como los intereses serán abonados al término del plazo del '
    'préstamo. No se registraron los intereses devengados.</p>'
    '<p>Del balance: Sueldos S/&nbsp;55&nbsp;000; Préstamos por pagar S/&nbsp;87&nbsp;000.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Los ' + ma('sueldos de diciembre') + ' (S/&nbsp;5&nbsp;000) ya se ganaron en 2024 aunque se ' +
         na('pagan en enero') + '. Los ' + ma('intereses') + ' del préstamo corren desde el 1 de julio y se ' +
         na('pagan al vencimiento') + '.') +
    paso(2, 'Sueldos') +
    '<p>El gasto se reconoce cuando el trabajador presta el servicio (devengado), no cuando se paga. El balance tiene '
    'Sueldos S/&nbsp;55&nbsp;000 = 11 meses × S/&nbsp;5&nbsp;000: falta diciembre. Como aún no se paga, la contrapartida es '
    'un pasivo.</p>' +
    paso(3, 'Intereses') +
    '<div class="math">\\[\\ma{\\text{Intereses}} = 87\\,000 \\times 10\\,\\% \\times \\tfrac{6}{12} = 4\\,350\\]</div>'
    '<p>De julio a diciembre son 6 meses. El principal no cambia (ya está en Préstamos por pagar); solo se reconoce el '
    'interés devengado, que se pagará en julio de 2025.</p>' +
    paso(4, 'Los asientos') + a,
    'Gasto por sueldos S/&nbsp;5&nbsp;000 / Remuneraciones por pagar; Gasto por intereses S/&nbsp;4&nbsp;350 / Intereses '
    'por pagar.',
    'PC4 2025-2 · Preg. 1 (ítem 2)', 't-aj-acum', extra_chip=WC)

# ---- Ítem 3: diferidos
PUB = r2(4800 / 12 * 4); close(PUB, 1600)
ALQP = r2(36000 / 24 * 2); close(ALQP, 3000)
ALQC = r2(48000 / 12 * 3); close(ALQC, 12000)
a = asiento([
    ('7', [('Gasto por publicidad', 'Gas', PUB, 0), ('Publicidad pagada por adelantado', 'Act', 0, PUB)],
     'Por el consumo de la publicidad de setiembre a diciembre (4 meses × S/&nbsp;400).'),
    ('8', [('Gasto por alquiler', 'Gas', ALQP, 0), ('Alquileres pagados por adelantado', 'Act', 0, ALQP)],
     'Por el alquiler devengado de noviembre y diciembre (2 meses × S/&nbsp;1&nbsp;500).'),
    ('9', [('Alquileres cobrados por adelantado', 'Pas', ALQC, 0), ('Ingreso por alquiler', 'Ing', 0, ALQC)],
     'Por el alquiler de la camioneta devengado de octubre a diciembre (3 meses × S/&nbsp;4&nbsp;000).'),
])
add(AJ, n_aj, 'aj', 'Diferidos: publicidad y alquiler pagados, alquiler cobrado por adelantado', 2,
    INTRO252 + '<p><b>3. Gastos e ingresos diferidos.</b></p><p>a. El 1 de setiembre de 2024 la empresa pagó '
    'S/&nbsp;4&nbsp;800 por el servicio de publicidad mensual por 12 meses, que entró en vigor al momento de la firma. No '
    'se registró el consumo del activo.</p><p>b. El 1 de agosto la empresa pagó alquileres de manera adelantada el importe '
    'de S/&nbsp;36&nbsp;000 por el periodo 2 años. La cobertura entró en vigor en noviembre de 2024.</p><p>c. La empresa le '
    'alquiló una camioneta 4x4 por un plazo de 12 meses a una empresa vinculada. La empresa se cobró de forma adelantada la '
    'totalidad de las cuotas por un monto de S/&nbsp;4&nbsp;800 [en el balance figura S/&nbsp;48&nbsp;000]. El contrato se '
    'firmó el día 01 de julio de 2024 y entró en vigor el 01/10/2024.</p>'
    '<p>Del balance: Publicidad pagada por adelantado S/&nbsp;4&nbsp;800; Alquileres pagados por adelantado '
    'S/&nbsp;36&nbsp;000; Alquileres cobrados por adelantado S/&nbsp;48&nbsp;000.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Dos pagos por adelantado (' + az('activos') + ': publicidad y alquiler) y un cobro por adelantado (' +
         na('pasivo') + ': alquiler de la camioneta). En los tres, lo que manda es la fecha en que <b>empieza el '
         'servicio</b>, no la fecha del pago o de la firma.') +
    paso(2, 'Cuánto se devengó en 2024') +
    tabla(['Partida', 'Cuota mensual', 'Meses de 2024', 'Devengado', 'Queda al 31/12'], [
        ['Publicidad (desde 1/9)', 400, '4 (set–dic)', PUB, 4800 - PUB],
        ['Alquiler pagado (vigente desde noviembre)', 1500, '2 (nov–dic)', ALQP, 36000 - ALQP],
        ['Alquiler cobrado (vigente desde 1/10)', 4000, '3 (oct–dic)', ALQC, 48000 - ALQC]]) +
    '<p><b>Trampa 1:</b> el alquiler se pagó el 1 de agosto, pero la cobertura empieza en noviembre: son 2 meses, no 5. '
    '<b>Trampa 2:</b> el contrato de la camioneta se firmó en julio, pero rige desde octubre: son 3 meses.</p>' +
    paso(3, 'Los asientos') + a +
    '<p>El activo pagado por adelantado baja contra el gasto. El pasivo cobrado por adelantado baja contra el ingreso: la '
    'empresa ya cumplió 3 meses de los 12 que debía.</p>' +
    nota('El enunciado impreso dice S/&nbsp;4&nbsp;800 en el ítem c, pero el balance de comprobación tiene Alquileres '
         'cobrados por adelantado S/&nbsp;48&nbsp;000 (y así se corrigió a mano en el examen). Con S/&nbsp;48&nbsp;000 la '
         'cuota es S/&nbsp;4&nbsp;000 al mes. Si usaras S/&nbsp;4&nbsp;800, el ajuste sería 3 × 400 = S/&nbsp;1&nbsp;200.'),
    'Publicidad S/&nbsp;1&nbsp;600 (Gas), alquiler pagado S/&nbsp;3&nbsp;000 (Gas) y alquiler cobrado S/&nbsp;12&nbsp;000 '
    '(Pas al debe, Ing al haber).',
    'PC4 2025-2 · Preg. 1 (ítem 3)', 't-aj-dif', extra_chip=WC)

# ---- Ítems 4 y 5: depreciación, amortización y cobranza dudosa
DEP_E = r2(80500 * 0.03); close(DEP_E, 2415)
DEP_M = r2(125000 * 0.20); close(DEP_M, 25000)
AMO = r2(12000 / 6); close(AMO, 2000)
EST_REQ = r2(69500 * 0.10); close(EST_REQ, 6950)
EXC = r2(12000 - EST_REQ); close(EXC, 5050)
a = asiento([
    ('10', [('Gasto por depreciación', 'Gas', DEP_E + DEP_M, 0), ('Depreciación acumulada de edificio', 'Act-', 0, DEP_E),
            ('Depreciación acumulada de maquinaria y equipo', 'Act-', 0, DEP_M)],
     'Por la depreciación de 2024: edificio 3&nbsp;% y maquinaria 20&nbsp;%.'),
    ('11', [('Gasto por amortización', 'Gas', AMO, 0), ('Amortización acumulada de intangibles', 'Act-', 0, AMO)],
     'Por la amortización de la patente del año 2024 (12&nbsp;000 / 6 años).'),
    ('12', [('Estimación para cuentas de cobranza dudosa', 'Act-', EXC, 0), ('Gasto por cobranza dudosa', 'Gas', 0, EXC)],
     'Por la reversión del exceso de estimación registrado en 2024 (tope de 10&nbsp;% de las cuentas por cobrar).'),
])
add(AJ, n_aj, 'aj', 'Depreciación, amortización de la patente y tope de la cobranza dudosa', 2,
    INTRO252 + '<p><b>4. Depreciación y amortización.</b></p><p>a. La empresa tiene pendiente el registro de las '
    'depreciaciones con las siguientes tasas anuales: Edificios 3&nbsp;% y Maquinaria 20&nbsp;%.</p><p>b. El 1 de enero de '
    '2022 se adquirió una patente por S/&nbsp;12&nbsp;000 por 6 años. El contador no registró la amortización del año '
    '2024.</p><p><b>5. Estimación para cuentas de cobranza dudosa.</b> El contador registró la estimación de la cobranza '
    'dudosa del año 2024 por el valor de S/&nbsp;12&nbsp;000, pero no consideró el tope del 10&nbsp;% de las cuentas por '
    'cobrar.</p><p>Del balance: Edificio S/&nbsp;80&nbsp;500 (dep. acumulada 24&nbsp;150); Maquinaria y equipos '
    'S/&nbsp;125&nbsp;000 (dep. acumulada 50&nbsp;000); Intangibles S/&nbsp;12&nbsp;000 (amortización acumulada 4&nbsp;000); '
    'Cuentas por cobrar comerciales S/&nbsp;69&nbsp;500; Estimación S/&nbsp;12&nbsp;000; Cobranza dudosa (gasto) '
    'S/&nbsp;12&nbsp;000.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Las tasas se aplican al ' + az('costo') + ' de cada activo por el año completo (no hay fechas de compra en 2024). '
         'La ' + az('patente') + ' se amortiza en 6 años desde 2022. La ' + az('estimación') + ' no puede pasar del '
         '10&nbsp;% de las cuentas por cobrar.') +
    paso(2, 'Depreciación y amortización') +
    calc([('Edificio: 80&nbsp;500 × 3&nbsp;%', DEP_E), ('Maquinaria: 125&nbsp;000 × 20&nbsp;%', DEP_M),
          ('Gasto por depreciación 2024', DEP_E + DEP_M, 'tot'), ('Patente: 12&nbsp;000 / 6 años', AMO, 'tot')]) +
    '<p>Los saldos acumulados confirman las cuotas: 24&nbsp;150 = 10 años × 2&nbsp;415 y 50&nbsp;000 = 2 años × 25&nbsp;000. '
    'La amortización acumulada de 4&nbsp;000 son 2022 y 2023; la de 2024 es gasto del año (no es un error de años '
    'anteriores, así que <b>no</b> va contra Resultados acumulados).</p>' +
    paso(3, 'Cobranza dudosa') +
    calc([('Tope: 10&nbsp;% × 69&nbsp;500', EST_REQ), ('Estimación registrada', 12000), ('Exceso a revertir', EXC, 'tot')]) +
    '<p>La estimación de S/&nbsp;12&nbsp;000 se registró en 2024 (el gasto «Cobranza dudosa» del balance es justo ese '
    'monto). Como el error es del mismo año, se corrige revirtiendo el gasto: la estimación baja (Act- al debe) y el gasto '
    'baja (Gas al haber). Si el exceso viniera de años anteriores, se usaría Ingreso por recupero.</p>' +
    paso(4, 'Los asientos') + a,
    'Depreciación S/&nbsp;27&nbsp;415 (2&nbsp;415 + 25&nbsp;000), amortización S/&nbsp;2&nbsp;000 y reversión de '
    'S/&nbsp;5&nbsp;050 de la estimación (queda en S/&nbsp;6&nbsp;950).',
    'PC4 2025-2 · Preg. 1 (ítems 4 y 5)', 't-aj-dep t-aj-cd', extra_chip=WC)

# ---- Pregunta 2: balance constructivo desde saldos ajustados
P2 = [  # cuenta, elemento, deudor, acreedor
    ('Efectivo', 'Act', 68752, 0), ('Cuentas por cobrar', 'Act', 89000, 0), ('Mercaderías', 'Act', 27400, 0),
    ('Seguros pagados por adelantado', 'Act', 5000, 0), ('Edificios', 'Act', 60000, 0),
    ('Depreciación acumulada de edificios', 'Act-', 0, 26800), ('Equipos', 'Act', 95000, 0),
    ('Depreciación acumulada de equipos', 'Act-', 0, 46875), ('Cuentas por pagar', 'Pas', 0, 18000),
    ('Capital social', 'Pn', 0, 142000), ('Resultados acumulados', 'Pn', 0, 52000), ('Ventas', 'Ing', 0, 200000),
    ('Compras', 'CCV', 0, 0), ('Gastos de incobrables', 'Gas', 24000, 0), ('Fletes sobre compras', 'CCV', 0, 0),
    ('Devoluciones sobre compras', 'CCV', 0, 0), ('Donaciones recibidas', 'Ing', 0, 9000),
    ('Gastos de sueldos', 'Gas', 35000, 0), ('Pérdida de mercadería', 'Gas', 4000, 0),
    ('Comisiones sobre ventas', 'Gas', 5048, 0), ('Alquiler cobrado por adelantado', 'Pas', 0, 3000),
    ('Gastos por seguros', 'Gas', 5000, 0), ('Depreciación edificio', 'Gas', 2800, 0),
    ('Depreciación equipos', 'Gas', 9875, 0), ('Depreciación vehículos', 'Gas', 4750, 0),
    ('Utilidad en venta de vehículo', 'Ing', 0, 7750), ('Amortización de intangibles', 'Gas', 4000, 0),
    ('Gasto por intereses', 'Gas', 4800, 0), ('Intereses por pagar', 'Pas', 0, 4800),
    ('Gasto por comisiones', 'Gas', 1800, 0), ('Costo de ventas', 'Gas', 64000, 0),
]
close(sum(r[2] for r in P2), 510225); close(sum(r[3] for r in P2), 510225)
cu = [dict(c=c, e=e, sd=x, sa=y, ra=(c == 'Resultados acumulados')) for c, e, x, y in P2]
h, dat = ws('Balance constructivo (desde saldos ajustados)', 'Al 31 de diciembre · en soles', cu,
            ir=15244.72 / 51677,  # 29.5 % con redondeo comercial: 15 244.715 -> 15 244.72
            reserva=dict(cap=15000), check_id='bk252')
ING = 200000 + 9000 + 7750
GAS = sum(r[2] for r in P2 if r[1] == 'Gas')
close(dat['uai'], ING - GAS); close(dat['res'], 3000)
UAI, IRv, UN = dat['uai'], dat['ir'], dat['un']
add(BK, n_bk, 'bk', 'Completar la hoja de trabajo a partir de los saldos ajustados', 2,
    '<p>Se le solicita completar el balance constructivo de una empresa comercial. Tener presente que la tasa del impuesto a '
    'la renta es del 29.50&nbsp;% y la reserva legal es de S/&nbsp;3&nbsp;000. La plantilla trae solo los saldos '
    'ajustados y pide las columnas de Estado de resultados (3 puntos), Utilidades retenidas (1 punto) y Balance general '
    '(3 puntos).</p>' +
    tabla(['Cuentas', 'Saldo ajustado · debe', 'Saldo ajustado · haber'],
          [[c, x or '—', y or '—'] for c, e, x, y in P2] + [dict(cells=['<b>Total</b>', 510225, 510225], cls='tot')]),
    paso(1, 'Leer el enunciado') +
    lect('Los saldos ya están ajustados: solo hay que mandar cada cuenta a su columna. Las de ' + ve('ingresos') + ' y ' +
         ma('gastos') + ' van al estado de resultados; las de ' + az('activo') + ', ' + na('pasivo') + ' y ' +
         mo('patrimonio') + ' al balance general; los ' + mo('resultados acumulados') + ' iniciales a utilidades '
         'retenidas. Datos: IR 29.5&nbsp;% y ' + mo('reserva legal S/&nbsp;3&nbsp;000') + ' (monto dado).') +
    paso(2, 'Cuidado con tres cuentas') +
    '<p><b>Alquiler cobrado por adelantado</b> e <b>Intereses por pagar</b> son pasivos: van al balance, no al estado de '
    'resultados. <b>Donaciones recibidas</b> y <b>Utilidad en venta de vehículo</b> son ingresos. Compras, Fletes y '
    'Devoluciones sobre compras ya están en cero porque se cerraron en el ajuste del costo de ventas.</p>' +
    paso(3, 'Resultado, impuesto y reserva') +
    calc([('Ingresos: 200&nbsp;000 + 9&nbsp;000 + 7&nbsp;750', ING), ('(−) Gastos (incluye costo de ventas)', -GAS),
          ('Utilidad antes de impuestos', UAI, 'sub'), ('(−) Impuesto a la renta 29.5&nbsp;%', -IRv),
          ('Utilidad neta', UN, 'tot'), ('Reserva legal (dato)', dat['res']),
          ('Resultados acumulados finales: 52&nbsp;000 + %s − 3&nbsp;000' % fmt(UN), dat['ra_fin'], 'tot')]) +
    '<p>La reserva es un monto dado (S/&nbsp;3&nbsp;000), menor que el 10&nbsp;% de la utilidad neta; no hay que '
    'calcularla. Se descuenta de los resultados acumulados y aparece en el balance como patrimonio.</p>' +
    paso(4, 'La hoja completa') +
    '<p>La hoja del enunciado empieza en los saldos ajustados; aquí esos saldos se copian en «Balance de saldos» y las '
    'columnas de ajustes quedan vacías (ya están incorporados).</p>' + h,
    'Utilidad antes de impuestos %s; IR %s; utilidad neta %s; reserva legal S/&nbsp;3&nbsp;000; resultados acumulados '
    'finales %s.' % (S(UAI), S(IRv), S(UN), S(dat['ra_fin'])),
    'PC4 2025-2 · Preg. 2', 't-bk-dist t-bk-ir t-bk-res', extra_chip=WC)


# =====================================================================================================
# utilidades para hojas armadas a partir de los asientos
# =====================================================================================================
def mov(entries):
    """Suma debe/haber por cuenta a partir de una lista de asientos (num, filas, glosa). Devuelve (orden, dict)."""
    orden, M = [], {}
    for num, rows, gl in entries:
        for c, e, d, hh in rows:
            if c not in M:
                M[c] = [e, 0, 0]
                orden.append(c)
            M[c][1] = r2(M[c][1] + (d or 0))
            M[c][2] = r2(M[c][2] + (hh or 0))
    return orden, M


def hoja(bc, entries):
    """Cuentas para ws(): las del balance (con sus ajustes) y luego las que nacen en los ajustes."""
    orden, M = mov(entries)
    cu = []
    for c, e, a_, b_, x, y in bc:
        d = dict(c=c, e=e, d=a_, h=b_, sd=x, sa=y, ra=(c == 'Resultados acumulados'))
        if c in M:
            d['ad'], d['ah'] = M[c][1], M[c][2]
        cu.append(d)
    nb = set(r[0] for r in bc)
    for c in orden:
        if c not in nb:
            cu.append(dict(c=c, e=M[c][0], ad=M[c][1], ah=M[c][2], nueva=True))
    return cu


# =====================================================================================================
# PC4 2025-1 (pregunta única: ajustes, cierre y balance constructivo al 30/06/2024)
# =====================================================================================================
AJ.append(group('grp-ajustes-c251', 'Ciclo 2025-1',
                'PC4 2025-1, pregunta única: (a) diez asientos de ajuste del primer semestre de 2024 (9 puntos), '
                '(b) asientos de cierre (6.5 puntos) y (c) balance constructivo (4.5 puntos). Cierre semestral: los '
                'meses se cuentan de enero a junio.'))
BK.append(group('grp-constructivo-c251', 'Ciclo 2025-1',
                'PC4 2025-1, parte (c) (4.5 puntos): hoja de trabajo al 30 de junio de 2024 con los ajustes de la parte (a).'))
CI.append(group('grp-cierre-c251', 'Ciclo 2025-1',
                'PC4 2025-1, parte (b) (6.5 puntos): asientos de cierre del semestre, con dividendos declarados.'))

BC251 = [
    ('Efectivo', 'Act', 200000, 10000, 190000, 0),
    ('Cuentas por cobrar comerciales', 'Act', 37000, 6240, 30760, 0),
    ('Cuentas por cobrar al personal', 'Act', 6000, 0, 6000, 0),
    ('Entregas a rendir cuentas', 'Act', 5000, 0, 5000, 0),
    ('Mercadería', 'Act', 30000, 0, 30000, 0),
    ('Terreno', 'Act', 200000, 0, 200000, 0),
    ('Edificios', 'Act', 400000, 0, 400000, 0),
    ('Maquinaria y equipo', 'Act', 10800, 0, 10800, 0),
    ('Muebles y enseres', 'Act', 3600, 0, 3600, 0),
    ('Depreciación acumulada de edificios', 'Act-', 0, 192188, 0, 192188),
    ('Depreciación acumulada de maquinaria y equipo', 'Act-', 0, 10800, 0, 10800),
    ('Alquiler pagado por adelantado', 'Act', 14000, 0, 14000, 0),
    ('Inversión en valores a largo plazo', 'Act', 18000, 0, 18000, 0),
    ('Sueldos por pagar', 'Pas', 0, 7000, 0, 7000),
    ('Cuentas por pagar', 'Pas', 0, 4026, 0, 4026),
    ('Préstamos por pagar', 'Pas', 0, 10000, 0, 10000),
    ('Otras cuentas por pagar', 'Pas', 0, 600, 0, 600),
    ('Capital social', 'Pn', 0, 80000, 0, 80000),
    ('Reserva legal', 'Pn', 0, 16000, 0, 16000),
    ('Resultados acumulados', 'Pn', 0, 40000, 0, 40000),
    ('Compras', 'CCV', 309428, 0, 309428, 0),
    ('Fletes y seguros sobre compras', 'CCV', 4210, 0, 4210, 0),
    ('Devoluciones y rebajas sobre compras', 'CCV', 0, 570, 0, 570),
    ('Ventas', 'Ing', 0, 875808, 0, 875808),
    ('Devoluciones y rebajas sobre ventas', 'Ing-', 1154, 0, 1154, 0),
    ('Descuento por pronto pago concedido', 'Gas', 14250, 0, 14250, 0),
    ('Descuento por pronto pago obtenido', 'CCV', 0, 210, 0, 210),
]
close(sum(r[2] for r in BC251), 1253442); close(sum(r[3] for r in BC251), 1253442)
close(sum(r[4] for r in BC251), 1237202); close(sum(r[5] for r in BC251), 1237202)
BCT251 = bc_tabla(BC251, 'Balance de comprobación al 30 de junio de 2024 (en soles)')
INTRO251 = ('<p>Una empresa comercial realiza el cierre contable del primer semestre de 2024 (al 30.06.24). El contador le '
            'pide elaborar los asientos de ajuste y el proceso de cierre con la información siguiente.</p>')

# --- cálculos
DEP_ED = r2((400000 - 25000) / 20 * 6 / 12); close(DEP_ED, 9375)
DEP_MU = r2((6 * 600 - 6 * 50) / 4 / 12 * 2); close(DEP_MU, 137.5)
close(r2((400000 - 25000) / 20 * 10.25), 192187.5)   # la acumulada del balance ya llega a junio de 2024
ALQ251 = r2(14000 / 7 * 6); close(ALQ251, 12000)
EST251 = r2(7240 * 0.5 + 2620 * 1.0); close(EST251, 6240)
CV251 = r2(30000 + 309428 + 4210 - 570 - 210 - 12000); close(CV251, 330858)
INT251 = r2(10000 * 0.02 * 6); close(INT251, 1200)

E251 = [
    ('1', [('Gastos de viaje', 'Gas', 3800, 0), ('Cuentas por cobrar al personal', 'Act', 500, 0), ('Efectivo', 'Act', 700, 0),
           ('Entregas a rendir cuentas', 'Act', 0, 5000)],
     'Por la rendición del viaje: pasajes, hospedaje y cena (gasto), souvenirs (personal) y sobrante devuelto.'),
    ('2', [('Pérdida de efectivo', 'Gas', 100, 0), ('Efectivo', 'Act', 0, 100)], 'Por la pérdida de efectivo detectada.'),
    ('3', [('Gasto por depreciación', 'Gas', DEP_ED + DEP_MU, 0), ('Depreciación acumulada de edificios', 'Act-', 0, DEP_ED),
           ('Depreciación acumulada de muebles y enseres', 'Act-', 0, DEP_MU)],
     'Por la depreciación del semestre: edificio 6 meses y escritorios 2 meses (mayo y junio).'),
    ('4', [('Gasto por alquiler', 'Gas', ALQ251, 0), ('Alquiler pagado por adelantado', 'Act', 0, ALQ251)],
     'Por el alquiler devengado de enero a junio (6 × S/&nbsp;2&nbsp;000).'),
    ('5', [('Gasto por luz y agua', 'Gas', 3600, 0), ('Efectivo', 'Act', 0, 3000), ('Otras cuentas por pagar', 'Pas', 0, 600)],
     'Por luz y agua de enero a junio: enero a mayo pagados; junio se paga el 1 de julio.'),
    ('6', [('Otras cuentas por pagar', 'Pas', 600, 0), ('Efectivo', 'Act', 0, 600)],
     'Por el pago en enero de la luz y agua de diciembre de 2023.'),
    ('7', [('Gasto por sueldos', 'Gas', 42000, 0), ('Efectivo', 'Act', 0, 35000), ('Sueldos por pagar', 'Pas', 0, 7000)],
     'Por los sueldos de enero a junio: enero a mayo pagados; junio se paga el 1 de julio.'),
    ('8', [('Sueldos por pagar', 'Pas', 7000, 0), ('Efectivo', 'Act', 0, 7000)],
     'Por el pago en enero de los sueldos de diciembre de 2023.'),
    ('9', [('Gasto por internet', 'Gas', 900, 0), ('Efectivo', 'Act', 0, 900)],
     'Por el internet de enero a junio, pagado el último día de cada mes.'),
    ('10', [('Gasto por cobranza dudosa', 'Gas', EST251, 0), ('Estimación para cuentas de cobranza dudosa', 'Act-', 0, EST251)],
     'Por la estimación de cobranza dudosa según la antigüedad de las facturas.'),
    ('11', [('Estimación para cuentas de cobranza dudosa', 'Act-', 2620, 0), ('Cuentas por cobrar comerciales', 'Act', 0, 2620)],
     'Por el castigo de las facturas del cliente en quiebra.'),
    ('12', [('Costo de ventas', 'Gas', CV251, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 570, 0),
            ('Descuento por pronto pago obtenido', 'CCV', 210, 0), ('Compras', 'CCV', 0, 309428),
            ('Fletes y seguros sobre compras', 'CCV', 0, 4210), ('Mercadería', 'Act', 0, 18000)],
     'Por el ajuste del costo de ventas (inventario final físico S/&nbsp;12&nbsp;000).'),
    ('13', [('Gasto por intereses', 'Gas', INT251, 0), ('Efectivo', 'Act', 0, 600), ('Intereses por pagar', 'Pas', 0, 600)],
     'Por los intereses del semestre: el primer trimestre se pagó el 1 de abril; el segundo se paga el 1 de julio.'),
]
EI = {e[0]: e for e in E251}
_, M251 = mov(E251)
close(sum(v[1] for v in M251.values()), 422410.5)   # total de la columna de ajustes del solucionario

# --- artículo: rendición y pérdida de efectivo
add(AJ, n_aj, 'aj', 'Rendición de cuentas del viaje y pérdida de efectivo', 1,
    INTRO251 + BCT251 +
    '<p><b>1.</b> El gerente comercial viajó en mayo a Trujillo para concretar una alianza estratégica. Para el viaje se '
    'le asignó un importe de S/&nbsp;5&nbsp;000 (registrado oportunamente). El 30 de junio retorna y reporta: pasajes y '
    'hospedaje S/&nbsp;2&nbsp;500; cena de negocios S/&nbsp;1&nbsp;300; compra de souvenirs para su esposa '
    'S/&nbsp;500; efectivo devuelto (sobrante) S/&nbsp;700.</p><p><b>2.</b> Se detectó una pérdida de efectivo de '
    'S/&nbsp;100 que no había sido registrada oportunamente.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Los S/&nbsp;5&nbsp;000 están en ' + az('Entregas a rendir cuentas') + '. Se rinden en ' + ma('gastos de la '
         'empresa') + ' (pasajes, hospedaje y cena), un ' + az('gasto personal') + ' (souvenirs, que el gerente debe '
         'devolver) y ' + az('efectivo devuelto') + '. La ' + ma('pérdida de efectivo') + ' es un gasto.') +
    paso(2, 'Repartir los S/&nbsp;5&nbsp;000') +
    calc([('Pasajes y hospedaje + cena de negocios (gasto)', 3800), ('Souvenirs (cuenta por cobrar al personal)', 500),
          ('Efectivo devuelto', 700), ('Total rendido = entrega', 5000, 'tot')]) +
    '<p>Los souvenirs no son un gasto de la empresa: son del gerente, así que quedan como cuenta por cobrar al personal. '
    'La entrega a rendir se cancela por completo.</p>' +
    paso(3, 'Los asientos') + asiento([EI['1'], EI['2']]),
    'Gastos de viaje S/&nbsp;3&nbsp;800, CxC al personal S/&nbsp;500, Efectivo S/&nbsp;700 / Entregas a rendir '
    'S/&nbsp;5&nbsp;000; Pérdida de efectivo S/&nbsp;100 / Efectivo.',
    'PC4 2025-1 · Preg. única (a), ítems 1–2', 't-aj-rend t-aj-err')

# --- artículo: depreciación y alquiler
add(AJ, n_aj, 'aj', 'Depreciación del semestre y alquiler pagado por adelantado', 2,
    INTRO251 + '<p><b>3.</b> La empresa no ha registrado la depreciación del periodo. Información del activo fijo:</p>' +
    tabla(['Activo', 'Cantidad', 'Costo unitario', 'Valor de rescate unitario', 'Vida útil (años)', 'Fecha de adquisición'], [
        ['Terreno', 1, 200000, '—', '—', '01/04/2023'], ['Edificio', 1, 400000, 25000, 20, '01/04/2014'],
        ['Maquinaria y equipo', 4, 2700, '—', 5, '01/04/2018'], ['Muebles y enseres (escritorios)', 6, 600, 50, 4, '30/04/2024']]) +
    '<p><b>4.</b> La empresa no devengó durante el periodo (semestre) el alquiler pagado por adelantado. El saldo que '
    'figuraba al 31 de diciembre de 2023 estaba vigente por 7 meses adicionales.</p><p>Del balance: Depreciación acumulada '
    'de edificios S/&nbsp;192&nbsp;188; de maquinaria S/&nbsp;10&nbsp;800; Alquiler pagado por adelantado '
    'S/&nbsp;14&nbsp;000.</p>',
    paso(1, 'Leer el enunciado') +
    lect('El periodo es un <b>semestre</b> (enero a junio de 2024). El ' + az('terreno') + ' no se deprecia. La ' +
         az('maquinaria') + ' (vida 5 años desde abril de 2018) terminó de depreciarse en marzo de 2023. Los ' +
         az('escritorios') + ' se compraron el 30 de abril. El ' + az('alquiler pagado por adelantado') + ' cubría 7 meses.') +
    paso(2, 'Depreciación') +
    calc([('Edificio: (400&nbsp;000 − 25&nbsp;000) / 20 × 6/12', DEP_ED),
          ('Escritorios: (6 × 600 − 6 × 50) / 4 = 825 al año; × 2/12 (mayo y junio)', DEP_MU),
          ('Maquinaria: acumulada 10&nbsp;800 = costo (4 × 2&nbsp;700); ya no se deprecia', 0),
          ('Gasto por depreciación del semestre', DEP_ED + DEP_MU, 'tot')]) +
    '<p>Los escritorios se compraron el 30 de abril (no el día 1): el solucionario cuenta desde mayo, 2 meses. El valor '
    'de rescate y el costo se multiplican por las 6 unidades.</p>' +
    paso(3, 'Alquiler pagado por adelantado') +
    '<div class="math">\\[\\text{cuota} = \\frac{14\\,000}{7} = 2\\,000 \\qquad \\ma{\\text{Gasto}} = 2\\,000 \\times 6 = 12\\,000\\]</div>'
    '<p>Al 30 de junio queda 1 mes por consumir (S/&nbsp;2&nbsp;000).</p>' +
    paso(4, 'Los asientos') + asiento([EI['3'], EI['4']]) +
    nota('El dato del balance no cuadra con la tabla: la depreciación acumulada del edificio al 31/12/2023 debería ser '
         '18&nbsp;750 × 9.75 años = 182&nbsp;812.50, y el balance muestra 192&nbsp;188 (= 18&nbsp;750 × 10.25 años, como si '
         'ya incluyera el semestre). Sigue el enunciado («no ha registrado la depreciación del periodo») y registra los '
         'S/&nbsp;9&nbsp;375, como el solucionario.'),
    'Gasto por depreciación S/&nbsp;9&nbsp;512.50 (edificio 9&nbsp;375 + escritorios 137.50); maquinaria y terreno sin '
    'ajuste. Gasto por alquiler S/&nbsp;12&nbsp;000.',
    'PC4 2025-1 · Preg. única (a), ítems 3–4', 't-aj-dep t-aj-dif t-aj-no')

# --- artículo: gastos del semestre e intereses
add(AJ, n_aj, 'aj', 'Gastos del semestre no registrados e intereses del préstamo', 3,
    INTRO251 + '<p><b>5.</b> No se registraron los siguientes gastos correspondientes al semestre:</p>' +
    tabla(['Concepto', 'Monto mensual (S/)', 'Forma de pago'], [
        ['Luz y agua (*)', 600, 'Primer día del mes siguiente'], ['Sueldos (*)', 7000, 'Primer día del mes siguiente'],
        ['Internet', 150, 'Último día del mes']], num_cols=[1]) +
    '<p>(*) Considerar que el saldo pendiente de pago correspondiente a sueldos y a luz y agua, al corte del 31 de '
    'diciembre de 2023, se ejecutó durante el primer semestre del 2024.</p><p><b>9.</b> El préstamo por pagar fue otorgado '
    'el 01.01.24 y se cancelará dentro de 2 años. Genera un interés de 2&nbsp;% mensual sobre el saldo del capital, que se '
    'cancela en forma trimestral, al día siguiente del cierre del trimestre. El contador no había registrado los intereses '
    'correspondientes al 2024.</p><p>Del balance: Sueldos por pagar S/&nbsp;7&nbsp;000; Otras cuentas por pagar '
    'S/&nbsp;600 (luz y agua de diciembre de 2023); Préstamos por pagar S/&nbsp;10&nbsp;000.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Nada de esto se registró: ni el ' + ma('gasto') + ' de los seis meses ni los ' + az('pagos en efectivo') +
         '. Luz y sueldos se pagan el mes siguiente: lo de enero a mayo ya se pagó y ' + na('junio queda por pagar') +
         '. Además, en enero se pagaron los ' + na('saldos de diciembre de 2023') + ' (S/&nbsp;7&nbsp;000 y S/&nbsp;600).') +
    paso(2, 'Gasto, pago y deuda de cada concepto') +
    tabla(['Concepto', 'Gasto (6 meses)', 'Pagado en el semestre', 'Por pagar al 30/06'], [
        ['Luz y agua', 3600, 3000, 600], ['Sueldos', 42000, 35000, 7000], ['Internet', 900, 900, '—'],
        ['Intereses (2&nbsp;% × 10&nbsp;000 = 200 al mes)', INT251, '600 (1.er trimestre, el 1 de abril)', '600 (2.º trimestre)']]) +
    '<p>El gasto se reconoce por lo devengado (6 meses), no por lo pagado. Lo que todavía se debe al 30 de junio es pasivo. '
    'Y los saldos que venían de diciembre se cancelan contra efectivo (asientos 6 y 8): por eso Sueldos por pagar y Otras '
    'cuentas por pagar terminan con el mismo saldo que al inicio, pero ahora corresponden a junio.</p>' +
    paso(3, 'Los asientos') + asiento([EI['5'], EI['6'], EI['7'], EI['8'], EI['9'], EI['13']]),
    'Luz y agua S/&nbsp;3&nbsp;600, sueldos S/&nbsp;42&nbsp;000, internet S/&nbsp;900 e intereses S/&nbsp;1&nbsp;200; '
    'por pagar al 30/06: sueldos 7&nbsp;000, luz 600 e intereses 600.',
    'PC4 2025-1 · Preg. única (a), ítems 5 y 9', 't-aj-acum')

# --- artículo: cobranza dudosa, castigo y costo de ventas; dividendos
add(AJ, n_aj, 'aj', 'Cobranza dudosa por antigüedad, castigo y costo de ventas', 2,
    INTRO251 + '<p><b>6.</b> Política de cobranza dudosa: se provisiona el 50&nbsp;% de las facturas mayores a 60 días y el '
    '100&nbsp;% de las facturas mayores a 120 días. Antigüedad de las cuentas por cobrar al 30.06.24:</p>' +
    tabla(['Antigüedad', 'S/'], [['Facturas menores a 30 días', 16700], ['Mayores a 30 y hasta 60 días', 4200],
                                 ['Mayores a 60 y hasta 120 días', 7240], ['Mayores a 120 días', 2620],
                                 dict(cells=['Total', 30760], cls='tot')]) +
    '<p><b>7.</b> En la junta de directorio se decide castigar las facturas de un cliente que se encuentra en quiebra. Estas '
    'facturas corresponden al monto total de las facturas mayores a 120 días.</p><p><b>8.</b> No se ha registrado el '
    'asiento de ajuste del costo de ventas (sistema periódico). El saldo inicial y final (físico) de mercaderías es de '
    'S/&nbsp;30&nbsp;000 y S/&nbsp;12&nbsp;000, respectivamente.</p><p><b>10.</b> El 30 de junio los accionistas acuerdan '
    'repartir dividendos en efectivo por S/&nbsp;10&nbsp;000 sobre los resultados obtenidos. Se pagarán en setiembre.</p>'
    '<p>Del balance: Compras 309&nbsp;428; Fletes y seguros sobre compras 4&nbsp;210; Devoluciones y rebajas sobre compras '
    '570; Descuento por pronto pago obtenido 210; no hay estimación previa.</p>',
    paso(1, 'Leer el enunciado') +
    lect('La ' + az('estimación') + ' se calcula por tramos de antigüedad; no había saldo previo. El ' + az('castigo') +
         ' da de baja las facturas de más de 120 días contra la estimación. El ' + u('costo de ventas', 'ma') +
         ' usa el sistema periódico. Los ' + na('dividendos') + ' no son un ajuste: van en el cierre.') +
    paso(2, 'Estimación y castigo') +
    calc([('50&nbsp;% × 7&nbsp;240 (60 a 120 días)', 3620), ('100&nbsp;% × 2&nbsp;620 (más de 120 días)', 2620),
          ('Estimación requerida (saldo previo 0)', EST251, 'tot')]) +
    '<p>Primero se constituye la estimación (gasto) y luego se castiga: el castigo no toca resultados, solo cruza la '
    'estimación con la cuenta por cobrar. Quedan CxC 28&nbsp;140 y estimación 3&nbsp;620.</p>' +
    paso(3, 'Costo de ventas') +
    calc([('Inventario inicial', 30000), ('(+) Compras', 309428), ('(+) Fletes y seguros sobre compras', 4210),
          ('(−) Devoluciones y rebajas sobre compras', -570), ('(−) Descuento por pronto pago obtenido', -210),
          ('(−) Inventario final físico', -12000), ('Costo de ventas', CV251, 'tot')]) +
    '<p>Mercadería pasa de 30&nbsp;000 a 12&nbsp;000: va al haber por 18&nbsp;000.</p>' +
    paso(4, 'Los asientos') + asiento([EI['10'], EI['11'], EI['12']]) +
    '<p><b>Ítem 10 (dividendos):</b> no requiere ajuste. Es una distribución de utilidades, no un gasto; se registra en '
    'el cierre (Resultados acumulados / Dividendos por pagar S/&nbsp;10&nbsp;000), después de trasladar el resultado.</p>',
    'Estimación S/&nbsp;6&nbsp;240, castigo S/&nbsp;2&nbsp;620, costo de ventas S/&nbsp;330&nbsp;858; dividendos '
    'sin ajuste (van al cierre).',
    'PC4 2025-1 · Preg. única (a), ítems 6–8 y 10', 't-aj-cd t-aj-cv t-aj-no')

# --- balance constructivo
cu251 = hoja(BC251, E251)
h, d251 = ws('Balance constructivo', 'Al 30 de junio de 2024 · en soles', cu251, sumas=True, ir=0.295,
             reserva=dict(cap=80000, previa=16000), dividendos=10000, check_id='bk251')
close(d251['uai'], 450193.5); close(d251['ir'], 132807.08); close(d251['un'], 317386.42)
close(d251['res'], 0); close(d251['ra_fin'], 347386.42); close(d251['fin']['esd'], 824540)
add(BK, n_bk, 'bk', 'Hoja de trabajo semestral con dividendos y reserva en el tope', 3,
    '<p>Con el balance de comprobación al 30 de junio de 2024 y los asientos de ajuste de la parte (a) (ver los cuatro '
    'artículos de ajustes del ciclo 2025-1), complete el balance constructivo. Se acordaron dividendos en efectivo por '
    'S/&nbsp;10&nbsp;000. Capital social S/&nbsp;80&nbsp;000 y reserva legal S/&nbsp;16&nbsp;000.</p>' + BCT251,
    paso(1, 'Leer el enunciado') +
    lect('Columnas: sumas, saldos, ' + u('ajustes', 'ma') + ', saldos ajustados, estado de resultados, ' +
         mo('resultados acumulados') + ' y estado de situación financiera. La ' + mo('reserva legal') + ' ya está en '
         '16&nbsp;000 = 20&nbsp;% × 80&nbsp;000. Los ' + na('dividendos') + ' (10&nbsp;000) salen de resultados acumulados.') +
    paso(2, 'Ajustes y cuentas nuevas') +
    '<p>Cada asiento de ajuste se pasa a su cuenta; las cuentas que no estaban en el balance (gastos del semestre, '
    'estimación, costo de ventas, intereses por pagar, depreciación acumulada de muebles) se agregan debajo. La columna de '
    'ajustes suma %s a cada lado. Compras, fletes, devoluciones y descuentos obtenidos quedan en cero: se cerraron en el '
    'costo de ventas.</p>' % S(d251['T']['ad']) +
    paso(3, 'Impuesto, utilidad y distribución') +
    calc([('Ingresos: ventas 875&nbsp;808 − devoluciones 1&nbsp;154', 874654),
          ('(−) Gastos y costo de ventas (incluye descuento concedido 14&nbsp;250)', -(874654 - d251['uai'])),
          ('Utilidad antes de impuestos', d251['uai'], 'sub'), ('(−) Impuesto a la renta 29.5&nbsp;%', -d251['ir']),
          ('Utilidad neta', d251['un'], 'tot'),
          ('Reserva legal: tope 20&nbsp;% × 80&nbsp;000 = 16&nbsp;000, ya cubierto', 0),
          ('Resultados acumulados: 40&nbsp;000 + utilidad − dividendos 10&nbsp;000', d251['ra_fin'], 'tot')]) +
    '<p>La reserva no aumenta porque ya llegó a su tope. El enunciado no da la tasa del impuesto; el solucionario usa '
    '29.5&nbsp;%.</p>' +
    paso(4, 'La hoja') + h,
    'Utilidad antes de impuestos %s; IR %s; utilidad neta %s; reserva 0 (tope); resultados acumulados finales %s; '
    'total del ESF %s.' % (S(d251['uai']), S(d251['ir']), S(d251['un']), S(d251['ra_fin']), S(d251['fin']['esd'])),
    'PC4 2025-1 · Preg. única (c)', 't-bk-pasos t-bk-ir t-bk-res',
    err='en la columna de resultados acumulados no pone el saldo inicial de 40&nbsp;000 (lo manda directo al ESF) y muestra '
        'un saldo final de 307&nbsp;386.42. Con el criterio del curso, el saldo inicial entra en esa columna y el saldo '
        'final es 40&nbsp;000 + 317&nbsp;386.42 − 10&nbsp;000 = 347&nbsp;386.42. El total del ESF (824&nbsp;540) es el '
        'mismo. Además, la tasa de IR (29.5&nbsp;%) no figura en el enunciado.',
    extra_chip=BAD)

# --- cierre
fin251 = saldos_finales(cu251)
gastos = [(c, e, v) for c, e, v, ra in fin251 if e in ('Gas', 'CCV') and v]
ingresos = [(c, e, v) for c, e, v, ra in fin251 if e in ('Ing', 'Ing-') and v]
assert all(e == 'Gas' for c, e, v in gastos)
TG = r2(sum(v for c, e, v in gastos) + d251['ir'])
TI = r2(-sum(v for c, e, v in ingresos))
close(TI - TG, d251['un'])
bal = [(c, e, v) for c, e, v, ra in fin251 if e in ('Act', 'Act-', 'Pas', 'Pn') and v and c != 'Resultados acumulados']
bal += [('Impuesto a la renta por pagar', 'Pas', -d251['ir']), ('Dividendos por pagar', 'Pas', -10000),
        ('Resultados acumulados', 'Pn', -d251['ra_fin'])]
ent = [
    ('C1', [('Gasto por impuesto a la renta', 'Gas', d251['ir'], 0), ('Impuesto a la renta por pagar', 'Pas', 0, d251['ir'])],
     'Por el impuesto a la renta del semestre (29.5&nbsp;%% × %s).' % fmt(d251['uai'])),
    ('C2', [('Resultado del ejercicio', '', TG, 0)] + [(c, e, 0, v) for c, e, v in gastos] +
     [('Gasto por impuesto a la renta', 'Gas', 0, d251['ir'])], 'Por el cierre de las cuentas de gasto.'),
    ('C3', [(c, e, -v if v < 0 else 0, v if v > 0 else 0) for c, e, v in ingresos] + [('Resultado del ejercicio', '', 0, TI)],
     'Por el cierre de las cuentas de ingreso (las devoluciones sobre ventas restan).'),
    ('C4', [('Resultado del ejercicio', '', d251['un'], 0), ('Resultados acumulados', 'Pn', 0, d251['un'])],
     'Por el traslado de la utilidad neta a resultados acumulados.'),
    ('C5', [('Resultados acumulados', 'Pn', 10000, 0), ('Dividendos por pagar', 'Pas', 0, 10000)],
     'Por los dividendos en efectivo acordados el 30 de junio (se pagan en setiembre).'),
    cierre_balance(bal, 'C6', 'Por el cierre de las cuentas de balance al 30 de junio de 2024.'),
]
tabla_fin = tabla(['Cuenta', 'Saldo ajustado deudor', 'Saldo ajustado acreedor'],
                  [[c, v if v > 0 else '—', -v if v < 0 else '—'] for c, e, v, ra in fin251 if v])
add(CI, n_ci, 'ci', 'Cierre semestral: impuesto, resultado, dividendos y cuentas de balance', 3,
    '<p>Con los saldos ajustados al 30 de junio de 2024 (después de los trece asientos de ajuste del ciclo 2025-1) '
    'registre los asientos de cierre. Los accionistas acordaron dividendos en efectivo por S/&nbsp;10&nbsp;000, pagaderos '
    'en setiembre. Capital social S/&nbsp;80&nbsp;000; reserva legal S/&nbsp;16&nbsp;000. Tasa del impuesto a la renta: '
    '29.5&nbsp;% (la que usa el solucionario; el enunciado no la indica).</p>' + tabla_fin,
    paso(1, 'Leer el enunciado') +
    lect('Orden del curso: ' + ma('impuesto a la renta') + ' → cierre de ' + ma('gastos') + ' → cierre de ' +
         ve('ingresos') + ' → resultado a ' + mo('resultados acumulados') + ' → ' + na('dividendos') + ' → ' +
         mo('reserva legal') + ' → cierre de cuentas de balance.') +
    paso(2, 'Impuesto y resultado') +
    calc([('Ingresos netos (875&nbsp;808 − 1&nbsp;154)', TI), ('(−) Gastos antes de impuesto', -(TG - d251['ir'])),
          ('Utilidad antes de impuestos', d251['uai'], 'sub'), ('Impuesto a la renta 29.5&nbsp;%', d251['ir']),
          ('Utilidad neta', d251['un'], 'tot')]) +
    paso(3, 'Reserva legal') +
    '<p>10&nbsp;% de la utilidad sería 31&nbsp;738.64, pero el tope es 20&nbsp;% × 80&nbsp;000 = 16&nbsp;000 y la reserva ya '
    'tiene 16&nbsp;000: <b>no hay asiento de reserva</b>.</p>' +
    paso(4, 'Los asientos de cierre') + asiento(ent) +
    '<p>En el último asiento las cuentas con saldo acreedor (correctoras, pasivos y patrimonio) se cargan y los activos se '
    'abonan; así todas quedan en cero y se reabren el periodo siguiente.</p>',
    'IR %s; utilidad neta %s a resultados acumulados; dividendos S/&nbsp;10&nbsp;000; sin reserva (tope); '
    'resultados acumulados finales %s.' % (S(d251['ir']), S(d251['un']), S(d251['ra_fin'])),
    'PC4 2025-1 · Preg. única (b)', 't-ci-orden t-ci-res t-ci-dist t-ci-bal',
    err='cierra los ingresos (asiento 16) antes que los gastos (asiento 17); el orden del curso es impuesto → gastos → '
        'ingresos. Su «versión 1» carga el impuesto directo a Resultado del ejercicio (la «versión 2», con gasto por '
        'impuesto a la renta, es la del curso). Cierra resultados acumulados por 347&nbsp;386.42, que es lo correcto, '
        'pero su propia hoja muestra 307&nbsp;386.42 en esa columna. La tasa de 29.5&nbsp;% no está en el enunciado.',
    extra_chip=BAD)

def hu(x):
    """Redondeo comercial al entero (0.5 sube), como piden los enunciados."""
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def ws_dist(caption, sub, cuentas, filas, sumas=False, **kw):
    """ws() con varias filas de distribución de utilidades (capitalización, dividendos, reserva) en el orden dado.
    filas: lista de (texto, elemento, monto). Se pasa la suma como «dividendos» y luego se reemplaza esa fila."""
    tot = r2(sum(f[2] for f in filas))
    h_, d_ = ws(caption, sub, cuentas, sumas=sumas, dividendos=tot, **kw)
    cols = (['d', 'h'] if sumas else []) + ['sd', 'sa', 'ad', 'ah', 'jd', 'ja', 'erd', 'erh', 'rad', 'rah', 'esd', 'esh']

    import re
    mm = re.search(r'<tr class="hl"><td>Dividendos por pagar.*?</td>(.*?)</tr>', h_, re.S)
    assert mm, 'fila de dividendos no encontrada'
    tds = mm.group(1)
    assert tds.count(fmt(tot)) == 2, 'fila de dividendos inesperada'
    new = ''.join('<tr class="hl"><td>%s %s</td>%s</tr>' % (t, el(e), tds.replace(fmt(tot), fmt(m))) for t, e, m in filas)
    return h_[:mm.start()] + new + h_[mm.end():], d_


# =====================================================================================================
# PC4 2025-0 (caso en dos partes: balance constructivo desde saldos ajustados y asientos de cierre)
# =====================================================================================================
BK.append(group('grp-constructivo-c250', 'Ciclo 2025-0',
                'PC4 2025-0, parte I (6.25 puntos): completar la hoja desde los saldos ajustados, con capitalización de '
                'utilidades y reserva legal con tope. Cifras redondeadas a enteros, como pide el enunciado.'))
CI.append(group('grp-cierre-c250', 'Ciclo 2025-0',
                'PC4 2025-0, parte II (13.75 puntos): asientos de impuesto, capitalización, reserva, cierre de todas las '
                'cuentas y traslado del resultado; más dos preguntas (utilidad bruta y utilidad antes de impuestos).'))
SA250 = [
    ('Efectivo', 'Act', 1688725, 0), ('Inversiones en valores de corto plazo', 'Act', 35000, 0),
    ('Cuentas por cobrar comerciales', 'Act', 428000, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 68000),
    ('Existencias', 'Act', 25000, 0), ('Existencias por recibir', 'Act', 4000, 0), ('Terrenos', 'Act', 500000, 0),
    ('Tributos por pagar', 'Pas', 0, 14500), ('Cuentas por pagar comerciales', 'Pas', 0, 35000),
    ('Préstamo por pagar', 'Pas', 0, 20000), ('Capital social', 'Pn', 0, 705500), ('Reserva legal', 'Pn', 0, 126990),
    ('Resultados acumulados', 'Pn', 0, 154000), ('Ventas brutas', 'Ing', 0, 2715000), ('Compras', 'CCV', 0, 0),
    ('Fletes y seguros sobre ventas', 'Gas', 6200, 0), ('Otros gastos incidentales sobre ventas', 'Gas', 2500, 0),
    ('Devoluciones y rebajas sobre compras', 'CCV', 0, 0), ('Pérdida en venta de vehículos', 'Gas', 13640, 0),
    ('Utilidad en venta de valores', 'Ing', 0, 25000), ('Ingreso por donaciones de existencias', 'Ing', 0, 5000),
    ('Devoluciones y rebajas sobre ventas', 'Ing-', 76350, 0), ('Pérdida de efectivo', 'Gas', 12275, 0),
    ('Gasto por sueldos', 'Gas', 30000, 0), ('Gastos por luz, agua y teléfono', 'Gas', 1800, 0),
    ('Ingreso por descuento por pronto pago', 'Ing', 0, 28000), ('Fletes y seguros sobre compras', 'CCV', 0, 0),
    ('Costo de ventas', 'Gas', 1097300, 0), ('Ingreso por recupero de ejercicios anteriores', 'Ing', 0, 22000),
    ('Cuentas por pagar diversas', 'Pas', 0, 1800),
]
close(sum(r[2] for r in SA250), 3920790); close(sum(r[3] for r in SA250), 3920790)
ING250 = sum(r[3] for r in SA250 if r[1] == 'Ing')
DEB250 = sum(r[2] for r in SA250 if r[1] in ('Gas', 'Ing-'))
close(ING250, 2795000); close(DEB250, 1240065)
UAI250 = ING250 - DEB250; close(UAI250, 1554935)
IR250 = hu(UAI250 * 0.295); close(IR250, 458706)
UN250 = UAI250 - IR250; close(UN250, 1096229)
CAP250 = hu(UN250 * 0.05); close(CAP250, 54811)
TOPE250 = hu((705500 + CAP250) * 0.20); close(TOPE250, 152062)
RES250 = min(hu(UN250 * 0.10), TOPE250 - 126990); close(RES250, 25072)
RAF250 = 154000 + UN250 - CAP250 - RES250; close(RAF250, 1170346)
UB250_SOL = 2715000 - 76350 - 1097300; close(UB250_SOL, 1541350)
CV250 = 1097300 - 28000                      # criterio del curso: el descuento por pronto pago obtenido es CCV
UB250 = 2715000 - 76350 - CV250; close(UB250, 1569350)
cu = [dict(c=c, e=e, sd=x, sa=y, ra=(c == 'Resultados acumulados')) for c, e, x, y in SA250]
h, d250 = ws_dist('Balance constructivo', 'Al 31 de diciembre de 2024 · en soles', cu,
                  [('Capitalización de utilidades (aumento de capital social)', 'Pn', CAP250),
                   ('Reserva legal del ejercicio', 'Pn', RES250)], ir=IR250 / UAI250, check_id='bk250')
close(d250['ir'], IR250); close(d250['un'], UN250); close(d250['ra_fin'], RAF250); close(d250['fin']['esd'], 2680725)
TSA250 = tabla(['Cuentas', 'Saldo ajustado · debe', 'Saldo ajustado · haber'],
               [[c, x or '—', y or '—'] for c, e, x, y in SA250] + [dict(cells=['<b>Total</b>', 3920790, 3920790], cls='tot')])
ENUN250 = ('<p>Una empresa dedicada a la venta de artículos de playa presenta sus saldos ajustados al 31 de diciembre de '
           '2024. En el periodo se aplicaron: impuesto a la renta 29.5&nbsp;% (se paga el próximo año); reserva legal '
           '10&nbsp;% de la utilidad neta 2024, con tope; capitalización de utilidades 5&nbsp;% de la utilidad neta 2024. '
           'Redondear al entero más cercano.</p>')
add(BK, n_bk, 'bk', 'Hoja desde saldos ajustados con capitalización de utilidades y tope de la reserva', 2,
    ENUN250 + '<p><b>Parte I.</b> Completar el balance constructivo (columnas de estado de resultados, resultados '
    'acumulados y estado de situación financiera).</p>' + TSA250,
    paso(1, 'Leer el enunciado') +
    lect('Hay que clasificar: ' + ve('ingresos') + ' (ventas, utilidad en venta de valores, donaciones, descuento por '
         'pronto pago, recupero), ' + ma('gastos') + ' (fletes sobre ventas, pérdidas, sueldos, servicios, costo de '
         'ventas) y cuentas de balance. Después: ' + ma('IR 29.5&nbsp;%') + ', ' + mo('capitalización 5&nbsp;%') +
         ' y ' + mo('reserva legal 10&nbsp;% con tope') + '.') +
    paso(2, 'Utilidad e impuesto') +
    calc([('Ingresos (haber del ER)', ING250), ('(−) Gastos y devoluciones sobre ventas (debe del ER)', -DEB250),
          ('Utilidad antes de impuestos', UAI250, 'sub'), ('(−) IR 29.5&nbsp;% (458&nbsp;705.83 → entero)', -IR250),
          ('Utilidad neta', UN250, 'tot')]) +
    paso(3, 'Capitalización y reserva legal') +
    calc([('Capitalización: 5&nbsp;%% × %s (54&nbsp;811.45 → entero)' % fmt(UN250), CAP250),
          ('Reserva al 10&nbsp;%%: 10&nbsp;%% × %s' % fmt(UN250), hu(UN250 * 0.10)),
          ('Tope: 20&nbsp;% × capital después de capitalizar (705&nbsp;500 + 54&nbsp;811)', TOPE250),
          ('(−) Reserva ya constituida', -126990), ('Reserva del ejercicio (lo que falta para el tope)', RES250, 'tot')]) +
    '<p>El 10&nbsp;% (109&nbsp;623) supera lo que falta para el tope, así que solo se registran 25&nbsp;072. El '
    'solucionario calcula el tope con el capital ya aumentado por la capitalización (760&nbsp;311); con el capital previo '
    '(705&nbsp;500) el tope sería 141&nbsp;100 y la reserva 14&nbsp;110. La capitalización va de resultados acumulados a '
    'capital social: no sale dinero.</p>' +
    paso(4, 'La hoja') +
    '<p>Los saldos ajustados se copian en «Balance de saldos» (las columnas de ajustes quedan vacías). El IR del ejercicio '
    'aparece como «Impuesto a la renta por pagar»; el solucionario lo suma a Tributos por pagar (14&nbsp;500 + 458&nbsp;706 '
    '= 473&nbsp;206): es lo mismo.</p>' + h +
    nota('«Ingreso por descuento por pronto pago» se trata aquí como ingreso, como en el solucionario. Con el criterio '
         'del curso 2026-1, el descuento por pronto pago obtenido de proveedores es CCV y resta del costo de ventas: la '
         'utilidad antes de impuestos no cambia, pero la utilidad bruta sí.'),
    'UAI %s; IR %s; utilidad neta %s; capitalización %s; reserva %s; resultados acumulados finales %s; total ESF %s.' % (
        S(UAI250), S(IR250), S(UN250), S(CAP250), S(RES250), S(RAF250), S(2680725)),
    'PC4 2025-0 · Parte I', 't-bk-dist t-bk-ir t-bk-res')

# --- cierre 2025-0
g250 = [(c, e, x) for c, e, x, y in SA250 if e == 'Gas' and x]
i250 = [(c, e, y) for c, e, x, y in SA250 if e == 'Ing' and y]
TG250 = sum(v for c, e, v in g250) + IR250
TI250 = sum(v for c, e, v in i250) - 76350
close(TI250 - TG250, UN250)
bal250 = [(c, e, x - y) for c, e, x, y in SA250 if e in ('Act', 'Act-', 'Pas', 'Pn') and c not in (
    'Capital social', 'Reserva legal', 'Resultados acumulados')]
bal250 += [('Impuesto a la renta por pagar', 'Pas', -IR250), ('Capital social', 'Pn', -(705500 + CAP250)),
           ('Reserva legal', 'Pn', -(126990 + RES250)), ('Resultados acumulados', 'Pn', -RAF250)]
ent250 = [
    ('1', [('Gasto por impuesto a la renta', 'Gas', IR250, 0), ('Impuesto a la renta por pagar', 'Pas', 0, IR250)],
     'Por el impuesto a la renta 2024 (29.5&nbsp;%% × %s), que se paga el próximo año.' % fmt(UAI250)),
    ('2', [('Resultado del ejercicio', '', TG250, 0)] + [(c, e, 0, v) for c, e, v in g250] +
     [('Gasto por impuesto a la renta', 'Gas', 0, IR250)], 'Por el cierre de las cuentas de gasto.'),
    ('3', [(c, e, v, 0) for c, e, v in i250] + [('Devoluciones y rebajas sobre ventas', 'Ing-', 0, 76350),
                                              ('Resultado del ejercicio', '', 0, TI250)],
     'Por el cierre de las cuentas de ingreso.'),
    ('4', [('Resultado del ejercicio', '', UN250, 0), ('Resultados acumulados', 'Pn', 0, UN250)],
     'Por el traslado de la utilidad neta a resultados acumulados.'),
    ('5', [('Resultados acumulados', 'Pn', CAP250, 0), ('Capital social', 'Pn', 0, CAP250)],
     'Por la capitalización del 5&nbsp;% de la utilidad neta.'),
    ('6', [('Resultados acumulados', 'Pn', RES250, 0), ('Reserva legal', 'Pn', 0, RES250)],
     'Por el incremento de la reserva legal hasta su tope (20&nbsp;% del capital).'),
    cierre_balance(bal250, '7', 'Por el cierre de las cuentas de activo, pasivo y patrimonio.'),
]
add(CI, n_ci, 'ci', 'Cierre con capitalización de utilidades, reserva con tope y dos preguntas', 2,
    ENUN250 + '<p><b>Parte II.</b> La empresa está en pleno proceso de cierre contable. 1. Presentar los asientos: a) '
    'impuesto a la renta (1 punto); b) capitalización de utilidades (0.5); c) incremento de reserva legal (0.5); d) cierre '
    'de las cuentas de activo, pasivo, patrimonio, ingresos y gastos (7.25); e) traslado del resultado del ejercicio a '
    'resultados acumulados (1.5). 2. Responder: a) ¿a cuánto asciende la utilidad bruta? (1.5); b) ¿a cuánto asciende la '
    'utilidad antes del impuesto a la renta? (1.5).</p>' + TSA250,
    paso(1, 'Leer el enunciado') +
    lect('Las cifras salen de la hoja de la parte I: ' + ma('IR %s' % S(IR250)) + ', ' + mo('capitalización %s' % S(CAP250)) +
         ' y ' + mo('reserva %s' % S(RES250)) + '. Los asientos van en el orden del curso, aunque el enunciado los liste '
         'en otro orden.') +
    paso(2, 'Las dos preguntas') +
    calc([('Ventas brutas', 2715000), ('(−) Devoluciones y rebajas sobre ventas', -76350), ('Ventas netas', 2638650, 'sub'),
          ('(−) Costo de ventas: 1&nbsp;097&nbsp;300 − descuento por pronto pago obtenido 28&nbsp;000', -CV250),
          ('<b>Utilidad bruta</b>', UB250, 'tot'),
          ('(−) Gastos de ventas y otros gastos: 6&nbsp;200 + 2&nbsp;500 + 13&nbsp;640 + 12&nbsp;275 + 30&nbsp;000 + 1&nbsp;800', -66415),
          ('(+) Otros ingresos: 25&nbsp;000 + 5&nbsp;000 + 22&nbsp;000', 52000),
          ('<b>Utilidad antes del impuesto a la renta</b>', UAI250, 'tot')]) +
    '<p>Con el criterio del curso, el descuento por pronto pago obtenido de los proveedores rebaja el costo de lo '
    'comprado: es CCV y resta del costo de ventas (aunque la cuenta se llame «Ingreso por descuento por pronto pago»). '
    'Por eso la utilidad bruta es 1&nbsp;569&nbsp;350; la utilidad antes de impuestos no cambia. En el cierre (asiento 3) '
    'se cancela junto con los ingresos porque así viene en la hoja; el resultado es el mismo.</p>' +
    paso(3, 'Los asientos') + asiento(ent250) +
    '<p>La capitalización y la reserva se cargan a resultados acumulados <b>después</b> de trasladar la utilidad: así se '
    've de dónde salen. En el asiento 7 se cierran las cuentas de balance con sus saldos finales (capital 760&nbsp;311, '
    'reserva 152&nbsp;062, resultados acumulados 1&nbsp;170&nbsp;346).</p>',
    'Utilidad bruta %s (el solucionario: %s); UAI %s; IR %s; capitalización %s; reserva %s; utilidad neta %s a '
    'resultados acumulados.' % (S(UB250), S(UB250_SOL), S(UAI250), S(IR250), S(CAP250), S(RES250), S(UN250)),
    'PC4 2025-0 · Parte II', 't-ci-orden t-ci-res t-ci-dist t-ci-bal',
    err='la utilidad bruta sale 1&nbsp;541&nbsp;350 porque trata el descuento por pronto pago (28&nbsp;000) como otro '
        'ingreso; con el criterio del curso es CCV y la utilidad bruta es 1&nbsp;569&nbsp;350 (la utilidad antes de '
        'impuestos, 1&nbsp;554&nbsp;935, es la misma). Además, siguiendo el orden en que el enunciado lista los asientos, '
        'registra la capitalización y la reserva (cargos a resultados acumulados) antes de cerrar ingresos y gastos y de '
        'trasladar la utilidad, y cierra ingresos y gastos en un solo asiento. El orden del curso es: impuesto → gastos '
        '→ ingresos → resultado a resultados acumulados → capitalización/dividendos → reserva → cuentas de balance.',
    extra_chip=BAD)

# =====================================================================================================
# PC4 2024-2 (ejercicio único: ajustes y cierre, balance constructivo y estados financieros)
# =====================================================================================================
AJ.append(group('grp-ajustes-c242', 'Ciclo 2024-2',
                'PC4 2024-2, ejercicio único (20 puntos): (a) ajustes y cierre (6 puntos), (b) balance constructivo '
                '(10) y (c) estado de situación financiera y estado de resultados (2 + 2). Redondeo a enteros.'))
BK.append(group('grp-constructivo-c242', 'Ciclo 2024-2',
                'PC4 2024-2, partes (b) y (c): hoja de trabajo al 31/12/2023 y estados financieros.'))
CI.append(group('grp-cierre-c242', 'Ciclo 2024-2',
                'PC4 2024-2, parte (a): asientos de cierre con impuesto, dividendos del 20&nbsp;% y reserva legal con tope.'))
BC242 = [
    ('Efectivo', 'Act', 423258, 115827, 307431, 0), ('Cuentas por cobrar comerciales', 'Act', 108675, 0, 108675, 0),
    ('Provisión para cuentas de cobranza dudosa', 'Act-', 0, 2588, 0, 2588),
    ('Cuentas por cobrar diversas', 'Act', 43124, 0, 43124, 0), ('Cuentas por cobrar al personal', 'Act', 51750, 0, 51750, 0),
    ('Mercadería', 'Act', 3702, 0, 3702, 0), ('Publicidad contratada por adelantado', 'Act', 60375, 0, 60375, 0),
    ('Terrenos', 'Act', 462300, 0, 462300, 0), ('Vehículos', 'Act', 103500, 0, 103500, 0),
    ('Depreciación acumulada de vehículos', 'Act-', 0, 10350, 0, 10350),
    ('Remuneraciones por pagar', 'Pas', 0, 6325, 0, 6325), ('Anticipo de clientes', 'Pas', 0, 86250, 0, 86250),
    ('Préstamos por pagar', 'Pas', 0, 73600, 0, 73600), ('Capital social', 'Pn', 9200, 34500, 0, 25300),
    ('Reserva legal', 'Pn', 0, 1725, 0, 1725), ('Resultados acumulados', 'Pn', 0, 15525, 0, 15525),
    ('Compras', 'CCV', 931500, 0, 931500, 0), ('Fletes sobre compras', 'CCV', 8625, 0, 8625, 0),
    ('Seguros sobre compras', 'CCV', 4313, 0, 4313, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 0, 20700, 0, 20700),
    ('Ventas', 'Ing', 0, 2043188, 0, 2043188), ('Fletes sobre ventas', 'Gas', 17250, 0, 17250, 0),
    ('Devoluciones y rebajas sobre ventas', 'Ing-', 11730, 0, 11730, 0),
    ('Descuento por pronto pago recibido', 'CCV', 0, 27600, 0, 27600),
    ('Descuento por pronto pago otorgado', 'Gas', 8280, 0, 8280, 0), ('Gasto de sueldos', 'Gas', 95450, 0, 95450, 0),
    ('Gasto de alquiler', 'Gas', 66240, 0, 66240, 0), ('Gasto de teléfono', 'Gas', 3105, 0, 3105, 0),
    ('Gasto de luz', 'Gas', 4744, 0, 4744, 0), ('Gasto de agua', 'Gas', 10074, 0, 10074, 0),
    ('Gasto de comisiones', 'Gas', 10983, 0, 10983, 0),
]
close(sum(r[2] for r in BC242), 2438178); close(sum(r[3] for r in BC242), 2438178)
close(sum(r[4] for r in BC242), 2313151); close(sum(r[5] for r in BC242), 2313151)
BCT242 = bc_tabla(BC242, 'Balance de comprobación al 31 de diciembre de 2023 (en soles)')
INTRO242 = ('<p>Una empresa que compra y vende pelotas de fútbol presenta su balance de comprobación al 31 de diciembre de '
            '2023. Con la información adicional obtenida ese día hay que hacer los ajustes necesarios. Usa sistema '
            'periódico. Redondear a números enteros.</p>')
DEP242 = r2(50000 * 0.20 * 9 / 12); close(DEP242, 7500)
VL242 = 50000 - DEP242; GAN242 = 65000 - VL242; close(GAN242, 22500)
EST242 = hu(108675 * 0.05); close(EST242, 5434)
AJE242 = EST242 - 2588; close(AJE242, 2846)
MER242 = 3702 + 19200
CV242 = MER242 + 931500 + 8625 + 4313 - 20700 - 27600 - 27800; close(CV242, 891240)
E242 = [
    ('1', [('Gasto por depreciación de vehículos', 'Gas', DEP242, 0), ('Depreciación acumulada de vehículos', 'Act-', 0, DEP242)],
     'Por la depreciación del vehículo vendido, de febrero a octubre de 2023 (9 meses).'),
    ('2', [('Efectivo', 'Act', 65000, 0), ('Depreciación acumulada de vehículos', 'Act-', DEP242, 0),
           ('Vehículos', 'Act', 0, 50000), ('Utilidad en venta de activo fijo', 'Ing', 0, GAN242)],
     'Por la venta al contado del vehículo el 31/10/2023.'),
    ('3', [('Mercadería', 'Act', 19200, 0), ('Ingreso por donación recibida', 'Ing', 0, 19200)],
     'Por la donación de mercadería recibida el 25/09/2023.'),
    ('4', [('Gasto de cobranza dudosa', 'Gas', AJE242, 0), ('Provisión para cuentas de cobranza dudosa', 'Act-', 0, AJE242)],
     'Por el ajuste de la provisión al 5&nbsp;% de las cuentas por cobrar.'),
    ('5', [('Costo de ventas', 'Gas', CV242, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 20700, 0),
           ('Descuento por pronto pago recibido', 'CCV', 27600, 0), ('Mercadería', 'Act', 27800 - MER242, 0),
           ('Compras', 'CCV', 0, 931500), ('Fletes sobre compras', 'CCV', 0, 8625), ('Seguros sobre compras', 'CCV', 0, 4313)],
     'Por el ajuste del costo de ventas (inventario final físico S/&nbsp;27&nbsp;800).'),
]
EI2 = {e[0]: e for e in E242}
ERR242 = ('calcula la depreciación mensual redondeada (833) × 9 = 7&nbsp;497 y una utilidad en venta de '
          '22&nbsp;497; sin redondear a medio camino: 50&nbsp;000 × 20&nbsp;% × 9/12 = 7&nbsp;500 y utilidad 22&nbsp;500 '
          '(la utilidad antes de impuestos no cambia). Además deja el «descuento por pronto pago recibido» '
          '(27&nbsp;600) fuera del costo de ventas (918&nbsp;840, como ingreso financiero); con el criterio del curso es '
          'CCV y el costo de ventas es 891&nbsp;240.')
add(AJ, n_aj, 'aj', 'Venta de un vehículo sin depreciación registrada', 2,
    INTRO242 + BCT242 + '<p><b>1.</b> Uno de los vehículos fue adquirido en 2023 por S/&nbsp;50&nbsp;000 (31/01/2023) y '
    'fue vendido por S/&nbsp;65&nbsp;000 al contado el 31/10/2023. El vehículo tenía una tasa de depreciación anual de '
    '20&nbsp;% y no contaba con valor de rescate; sin embargo, su depreciación no ha sido registrada desde que se adquirió '
    'y tampoco se registró la venta.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Faltan dos asientos: la ' + ma('depreciación') + ' hasta el día de la venta y la ' + az('venta') + ' misma '
         '(entra ' + az('efectivo') + ', sale el ' + az('vehículo') + ' con su depreciación y nace una ' +
         ve('utilidad') + ' o pérdida).') +
    paso(2, 'Depreciación hasta la venta') +
    '<div class="math">\\[\\ma{\\text{Depreciación}} = 50\\,000 \\times 20\\,\\% \\times \\tfrac{9}{12} = 7\\,500\\]</div>'
    '<p>Se compró el 31 de enero (último día del mes): el solucionario cuenta desde febrero hasta octubre, 9 meses.</p>' +
    paso(3, 'Resultado de la venta') +
    calc([('Costo del vehículo', 50000), ('(−) Depreciación acumulada a la venta', -DEP242),
          ('Valor en libros', VL242, 'sub'), ('Precio de venta (al contado)', 65000),
          ('Utilidad en venta (65&nbsp;000 − 42&nbsp;500)', GAN242, 'tot')]) +
    paso(4, 'Los asientos') + asiento([EI2['1'], EI2['2']]) +
    '<p>Primero se registra la depreciación (gasto del año) y luego se da de baja el activo con toda su depreciación '
    'acumulada; la depreciación acumulada de vehículos termina igual que en el balance (10&nbsp;350, de los otros '
    'vehículos).</p>',
    'Depreciación S/&nbsp;7&nbsp;500; venta: Efectivo 65&nbsp;000 y Dep. acumulada 7&nbsp;500 / Vehículos 50&nbsp;000 y '
    'Utilidad en venta S/&nbsp;22&nbsp;500.',
    'PC4 2024-2 · Ejercicio único (a), ítem 1', 't-aj-dep t-aj-err',
    err='calcula la depreciación mensual redondeada (833) × 9 meses = 7&nbsp;497 y una utilidad de 22&nbsp;497. Sin '
        'redondear a medio camino: 50&nbsp;000 × 20&nbsp;% × 9/12 = 7&nbsp;500 y utilidad 22&nbsp;500 (el efecto neto en '
        'el resultado es el mismo: 15&nbsp;000).', extra_chip=BAD)
add(AJ, n_aj, 'aj', 'Donación de mercadería, provisión al 5&nbsp;% y costo de ventas', 2,
    INTRO242 + '<p><b>2.</b> Se detectó la omisión del registro de una donación de mercadería recibida el 25 de setiembre '
    'de 2023 por S/&nbsp;19&nbsp;200.</p><p><b>3.</b> Política: «La empresa debe mantener un saldo final de provisión para '
    'cuentas de cobranza dudosa equivalente al 5&nbsp;% del saldo final de cuentas por cobrar comerciales».</p><p><b>4.</b> '
    'El inventario final (físico) fue de S/&nbsp;27&nbsp;800. Se utiliza el sistema periódico.</p><p>Del balance: '
    'Mercadería 3&nbsp;702; Compras 931&nbsp;500; Fletes sobre compras 8&nbsp;625; Seguros sobre compras 4&nbsp;313; '
    'Devoluciones y rebajas sobre compras 20&nbsp;700; Descuento por pronto pago recibido 27&nbsp;600; Cuentas por cobrar '
    'comerciales 108&nbsp;675; Provisión 2&nbsp;588.</p>',
    paso(1, 'Leer el enunciado') +
    lect('La ' + ve('donación recibida') + ' aumenta ' + az('Mercadería') + ' y es un ingreso. La ' + az('provisión') +
         ' debe <b>quedar</b> en 5&nbsp;%: se ajusta solo la diferencia con el saldo actual. El ' + ma('costo de ventas') +
         ' usa la mercadería ya aumentada por la donación.') +
    paso(2, 'Provisión') +
    calc([('Saldo requerido: 5&nbsp;% × 108&nbsp;675 (5&nbsp;433.75 → entero)', EST242), ('(−) Saldo actual', -2588),
          ('Ajuste (gasto)', AJE242, 'tot')]) +
    paso(3, 'Costo de ventas') +
    calc([('Inventario inicial 3&nbsp;702 + donación 19&nbsp;200', MER242), ('(+) Compras', 931500),
          ('(+) Fletes sobre compras', 8625), ('(+) Seguros sobre compras', 4313),
          ('(−) Devoluciones y rebajas sobre compras', -20700), ('(−) Descuento por pronto pago recibido', -27600),
          ('(−) Inventario final físico', -27800), ('Costo de ventas', CV242, 'tot')]) +
    '<p>Mercadería tiene 22&nbsp;902 y debe quedar en 27&nbsp;800: va al <b>debe</b> por 4&nbsp;898. El descuento por '
    'pronto pago recibido de los proveedores rebaja el costo de lo comprado: es CCV y se cierra en este asiento.</p>' +
    paso(4, 'Los asientos') + asiento([EI2['3'], EI2['4'], EI2['5']]),
    'Mercadería / Ingreso por donación S/&nbsp;19&nbsp;200; provisión +S/&nbsp;2&nbsp;846 (queda 5&nbsp;434); costo de '
    'ventas S/&nbsp;891&nbsp;240 (Mercadería al debe 4&nbsp;898).',
    'PC4 2024-2 · Ejercicio único (a), ítems 2–4', 't-aj-cv t-aj-cd t-aj-err',
    err='el costo de ventas sale 918&nbsp;840 porque deja el descuento por pronto pago recibido (27&nbsp;600) fuera del '
        'asiento y lo presenta como ingreso financiero. Con el criterio del curso es CCV: costo de ventas 891&nbsp;240. '
        'La utilidad antes de impuestos (955&nbsp;446) no cambia.', extra_chip=BAD)

cu242 = hoja(BC242, E242)
UAI242 = 955446
IR242 = hu(UAI242 * 0.295); close(IR242, 281857)
UN242 = UAI242 - IR242
DIV242 = hu(UN242 * 0.20); close(DIV242, 134718)
h, d242 = ws('Balance constructivo', 'Al 31 de diciembre de 2023 · en soles', cu242, sumas=True, ir=IR242 / UAI242,
             reserva=dict(cap=25300, previa=1725), dividendos=DIV242, check_id='bk242')
close(d242['uai'], UAI242); close(d242['un'], 673589); close(d242['res'], 3335); close(d242['ra_fin'], 551061)
F = {c: v for c, e, v, ra in saldos_finales(cu242)}
ER242 = [('Ventas brutas', 2043188, 'i1 c-ing'), ('(−) Devoluciones y rebajas sobre ventas', -11730, 'i1'),
         ('(−) Descuento por pronto pago otorgado', -8280, 'i1'), ('Ventas netas', 2023178, 'sub'),
         ('(−) Costo de ventas', -CV242, 'i1 c-ccv'), ('Utilidad bruta', 2023178 - CV242, 'sub')]
gop = [('Fletes sobre ventas', 17250), ('Gasto de sueldos', 95450), ('Gasto de alquiler', 66240), ('Gasto de teléfono', 3105),
       ('Gasto de luz', 4744), ('Gasto de agua', 10074), ('Gasto de comisiones', 10983),
       ('Gasto por depreciación de vehículos', DEP242), ('Gasto de cobranza dudosa', AJE242)]
for c, v in gop:
    close(F[c], v)
ER242 += [('Gastos e ingresos operativos', None, 'grp')] + [('(−) ' + c, -v, 'i1 c-gas') for c, v in gop] + [
    ('(+) Utilidad en venta de activo fijo', GAN242, 'i1 c-ing'), ('(+) Ingreso por donación recibida', 19200, 'i1 c-ing')]
UOP242 = 2023178 - CV242 - sum(v for c, v in gop) + GAN242 + 19200
close(UOP242, UAI242)
ER242 += [('Utilidad operativa = utilidad antes de impuestos', UOP242, 'sub'), ('(−) Impuesto a la renta 29.5&nbsp;%', -IR242, 'i1'),
          ('Utilidad neta', UN242, 'tot')]
AC = [('Efectivo', F['Efectivo']), ('Cuentas por cobrar comerciales', 108675),
      ('(−) Provisión para cuentas de cobranza dudosa', -EST242), ('Cuentas por cobrar diversas', 43124),
      ('Cuentas por cobrar al personal', 51750), ('Mercadería', 27800), ('Publicidad contratada por adelantado', 60375)]
ANC = [('Terrenos', 462300), ('Vehículos', F['Vehículos']), ('(−) Depreciación acumulada de vehículos', -10350)]
PS = [('Remuneraciones por pagar', 6325), ('Anticipo de clientes', 86250), ('Impuesto a la renta por pagar', IR242),
      ('Dividendos por pagar', DIV242), ('Préstamos por pagar', 73600)]
PN = [('Capital social', 25300), ('Reserva legal', 1725 + 3335), ('Resultados acumulados', 551061)]
TA = sum(v for c, v in AC + ANC); TPP = sum(v for c, v in PS + PN)
close(TA, 1164171); close(TPP, TA); close(TA, d242['fin']['esd'] - 10350 - EST242)
ESF242 = eeff('Estado de situación financiera', 'Al 31 de diciembre de 2023 · en soles',
              [('Activo corriente', None, 'grp')] + [(c, v, 'i1 c-act') for c, v in AC] +
              [('Total activo corriente', sum(v for c, v in AC), 'sub'), ('Activo no corriente', None, 'grp')] +
              [(c, v, 'i1 c-act') for c, v in ANC] + [('Total activo no corriente', sum(v for c, v in ANC), 'sub'),
                                                       ('Total activo', TA, 'tot', 'ta'), ('Pasivo', None, 'grp')] +
              [(c, v, 'i1 c-pas') for c, v in PS] + [('Total pasivo', sum(v for c, v in PS), 'sub'),
                                                     ('Patrimonio', None, 'grp')] +
              [(c, v, 'i1 c-pn') for c, v in PN] + [('Total patrimonio', sum(v for c, v in PN), 'sub'),
                                                    ('Total pasivo y patrimonio', TPP, 'tot', 'tpp')], check='ta=tpp')
add(BK, n_bk, 'bk', 'Hoja de trabajo con venta de activo, donación y dividendos; estados financieros', 3,
    INTRO242 + BCT242 + '<p>Además de los ítems 1 a 4 (ver los dos artículos de ajustes del ciclo 2024-2): tasa del '
    'impuesto a la renta 29.5&nbsp;%; reserva legal 10&nbsp;%; los accionistas deciden declarar dividendos por el '
    '20&nbsp;% de la utilidad del periodo, que se pagarán en el primer trimestre de 2024. Se pide: (b) elaborar el balance '
    'constructivo (10 puntos) y (c) el estado de situación financiera (2) y el estado de resultados (2).</p>',
    paso(1, 'Leer el enunciado') +
    lect('Los ' + u('ajustes', 'ma') + ' son los cinco asientos de los ítems 1 a 4. Después: ' + ma('IR 29.5&nbsp;%') +
         ', ' + na('dividendos 20&nbsp;% de la utilidad neta') + ' y ' + mo('reserva legal 10&nbsp;% con tope de '
         '20&nbsp;% del capital') + '.') +
    paso(2, 'Impuesto, dividendos y reserva') +
    calc([('Utilidad antes de impuestos', UAI242), ('(−) IR 29.5&nbsp;% (281&nbsp;856.57 → entero)', -IR242),
          ('Utilidad neta', UN242, 'sub'), ('Dividendos: 20&nbsp;% × 673&nbsp;589 (134&nbsp;717.80 → entero)', DIV242),
          ('Reserva al 10&nbsp;%: 67&nbsp;359, pero tope 20&nbsp;% × 25&nbsp;300 = 5&nbsp;060 − 1&nbsp;725 ya constituida', 3335),
          ('Resultados acumulados: 15&nbsp;525 + 673&nbsp;589 − 134&nbsp;718 − 3&nbsp;335', d242['ra_fin'], 'tot')]) +
    paso(3, 'La hoja') + h +
    paso(4, 'Estados financieros') +
    '<p>El descuento por pronto pago otorgado resta de las ventas brutas; la utilidad en venta del vehículo y la donación '
    'recibida son ingresos de la parte operativa. No hay partidas financieras (los descuentos ya están en ventas y en el '
    'costo de ventas).</p>' +
    eeff('Estado de resultados', 'Del 1 de enero al 31 de diciembre de 2023 · en soles', ER242) + ESF242,
    'UAI S/&nbsp;955&nbsp;446; IR S/&nbsp;281&nbsp;857; utilidad neta S/&nbsp;673&nbsp;589; dividendos S/&nbsp;134&nbsp;718; '
    'reserva S/&nbsp;3&nbsp;335; resultados acumulados S/&nbsp;551&nbsp;061; total activo S/&nbsp;1&nbsp;164&nbsp;171.',
    'PC4 2024-2 · Ejercicio único (b) y (c)', 't-bk-pasos t-bk-res t-bk-ef',
    err=ERR242 + ' En su estado de resultados la utilidad antes de impuestos sale 955&nbsp;447 y la neta 673&nbsp;590 '
        '(1 sol más que en su hoja, por redondeos), y los subtotales del activo no corriente y del patrimonio están '
        'rotulados «Total activo corriente» y «Total pasivo».', extra_chip=BAD)

fin242 = saldos_finales(cu242)
g242 = [(c, e, v) for c, e, v, ra in fin242 if e in ('Gas', 'CCV') and v]
assert all(e == 'Gas' for c, e, v in g242)
i242 = [(c, e, v) for c, e, v, ra in fin242 if e in ('Ing', 'Ing-') and v]
TG242 = r2(sum(v for c, e, v in g242) + IR242); TI242 = r2(-sum(v for c, e, v in i242))
close(TI242 - TG242, UN242)
bal242 = [(c, e, v) for c, e, v, ra in fin242 if e in ('Act', 'Act-', 'Pas', 'Pn') and v and c not in (
    'Resultados acumulados', 'Reserva legal')]
bal242 += [('Reserva legal', 'Pn', -(1725 + 3335)), ('Impuesto a la renta por pagar', 'Pas', -IR242),
           ('Dividendos por pagar', 'Pas', -DIV242), ('Resultados acumulados', 'Pn', -551061)]
ent242 = [
    ('6', [('Gasto por impuesto a la renta', 'Gas', IR242, 0), ('Impuesto a la renta por pagar', 'Pas', 0, IR242)],
     'Por el impuesto a la renta 2023 (29.5&nbsp;% × 955&nbsp;446).'),
    ('7', [('Resultado del ejercicio', '', TG242, 0)] + [(c, e, 0, v) for c, e, v in g242] +
     [('Gasto por impuesto a la renta', 'Gas', 0, IR242)], 'Por el cierre de las cuentas de gasto.'),
    ('8', [(c, e, -v if v < 0 else 0, v if v > 0 else 0) for c, e, v in i242] + [('Resultado del ejercicio', '', 0, TI242)],
     'Por el cierre de las cuentas de ingreso.'),
    ('9', [('Resultado del ejercicio', '', UN242, 0), ('Resultados acumulados', 'Pn', 0, UN242)],
     'Por el traslado de la utilidad neta a resultados acumulados.'),
    ('10', [('Resultados acumulados', 'Pn', DIV242, 0), ('Dividendos por pagar', 'Pas', 0, DIV242)],
     'Por la declaración de dividendos (20&nbsp;% de la utilidad neta), a pagar en el primer trimestre de 2024.'),
    ('11', [('Resultados acumulados', 'Pn', 3335, 0), ('Reserva legal', 'Pn', 0, 3335)],
     'Por el incremento de la reserva legal hasta el tope de 20&nbsp;% del capital.'),
    cierre_balance(bal242, '12', 'Por el cierre de las cuentas de balance al 31 de diciembre de 2023.'),
]
add(CI, n_ci, 'ci', 'Cierre con dividendos del 20&nbsp;% y reserva en el tope', 2,
    INTRO242 + '<p>Después de los ajustes de los ítems 1 a 4 (ver los artículos de ajustes del ciclo 2024-2): tasa del '
    'impuesto 29.5&nbsp;%; reserva legal 10&nbsp;% (con tope); dividendos declarados por el 20&nbsp;% de la utilidad del '
    'periodo, a pagar en el primer trimestre de 2024. Registre los asientos de cierre, incluido el del impuesto a la '
    'renta. Capital social 25&nbsp;300; reserva legal 1&nbsp;725; resultados acumulados 15&nbsp;525.</p>',
    paso(1, 'Leer el enunciado') +
    lect('Orden: ' + ma('impuesto') + ' → cierre de ' + ma('gastos') + ' → cierre de ' + ve('ingresos') + ' → utilidad a ' +
         mo('resultados acumulados') + ' → ' + na('dividendos') + ' → ' + mo('reserva legal') + ' → cuentas de balance.') +
    paso(2, 'Montos') +
    calc([('Utilidad antes de impuestos', UAI242), ('Impuesto a la renta 29.5&nbsp;%', IR242), ('Utilidad neta', UN242, 'sub'),
          ('Dividendos 20&nbsp;%', DIV242), ('Reserva: tope 5&nbsp;060 − 1&nbsp;725', 3335, 'tot')]) +
    paso(3, 'Los asientos') + asiento(ent242),
    'IR S/&nbsp;281&nbsp;857; utilidad neta S/&nbsp;673&nbsp;589 a resultados acumulados; dividendos S/&nbsp;134&nbsp;718; '
    'reserva S/&nbsp;3&nbsp;335; resultados acumulados finales S/&nbsp;551&nbsp;061.',
    'PC4 2024-2 · Ejercicio único (a), cierre', 't-ci-orden t-ci-res t-ci-dist t-ci-bal',
    err='registra la reserva y los dividendos (cargos a resultados acumulados) antes de cerrar ingresos y gastos, y cierra '
        'los ingresos antes que los gastos; el orden del curso es impuesto → gastos → ingresos → resultado → dividendos '
        '→ reserva → balance. Por los redondeos de la depreciación usa 7&nbsp;497 y 22&nbsp;497, y deja el descuento '
        'recibido (27&nbsp;600) como ingreso y el otorgado como gasto financiero.', extra_chip=BAD)

# =====================================================================================================
# PC4 2024-1 (pregunta única: completar la hoja desde los ajustes, asientos de cierre y dos preguntas)
# =====================================================================================================
BK.append(group('grp-constructivo-c241', 'Ciclo 2024-1',
                'PC4 2024-1, pregunta 1, parte 1 (10 puntos): completar la hoja (ya trae sumas, saldos y ajustes) con '
                'capitalización, dividendos y reserva. Redondeo a enteros.'))
CI.append(group('grp-cierre-c241', 'Ciclo 2024-1',
                'PC4 2024-1, pregunta 1, partes 2 y 3 (10 puntos): siete asientos (costo de ventas, impuesto, '
                'capitalización, dividendos, reserva, cierre de ingresos y traslado) y dos preguntas.'))
BC241 = [  # cuenta, elemento, sumas d, sumas h, saldo d, saldo a, ajuste d, ajuste h
    ('Ventas brutas', 'Ing', 0, 5499840, 0, 5499840, 72147, 33198),
    ('Resultados acumulados', 'Pn', 0, 168390, 0, 168390, 0, 0),
    ('Reserva legal', 'Pn', 0, 431070, 0, 431070, 0, 0),
    ('Provisión para cuentas de cobranza dudosa', 'Act-', 0, 33690, 0, 33690, 16830, 189135),
    ('Mercaderías', 'Act', 224523, 0, 224523, 0, 0, 151470),
    ('Inmuebles, maquinaria y equipo', 'Act', 2666073, 0, 2666073, 0, 0, 0),
    ('Gasto de sueldos', 'Gas', 266610, 0, 266610, 0, 143520, 0),
    ('Gasto de luz, agua y teléfono', 'Gas', 263790, 0, 263790, 0, 0, 0),
    ('Fletes y seguros sobre compras', 'CCV', 50520, 0, 50520, 0, 0, 50520),
    ('Efectivo', 'Act', 2393910, 280653, 2113257, 0, 201621, 141120),
    ('Devoluciones y rebajas sobre ventas', 'Ing-', 144330, 0, 144330, 0, 0, 0),
    ('Devoluciones y rebajas sobre compras', 'CCV', 0, 28050, 0, 28050, 28050, 0),
    ('Depreciación acumulada de inmuebles, maquinaria y equipo', 'Act-', 0, 757710, 0, 757710, 0, 132795),
    ('Cuentas por pagar comerciales', 'Pas', 168390, 695970, 0, 527580, 0, 0),
    ('Cuentas por cobrar comerciales', 'Act', 1645077, 168390, 1476687, 0, 0, 16830),
    ('Compras brutas', 'CCV', 3592140, 0, 3592140, 0, 0, 3592140),
    ('Capital social', 'Pn', 0, 3351600, 0, 3351600, 0, 0),
]
NUE241 = [('Depreciación de inmuebles, maquinaria y equipo', 'Gas', 132795, 0),
          ('Gasto de cuentas de cobranza dudosa', 'Gas', 189135, 0), ('Sueldos por pagar', 'Pas', 68973, 311943),
          ('Costo de ventas', 'Gas', 3766080, 0)]
cu241 = [dict(c=c, e=e, d=a_, h=b_, sd=x, sa=y, ad=p, ah=q, ra=(c == 'Resultados acumulados'))
         for c, e, a_, b_, x, y, p, q in BC241] + [dict(c=c, e=e, ad=p, ah=q, nueva=True) for c, e, p, q in NUE241]
close(sum(r[6] for r in BC241) + sum(r[2] for r in NUE241), 4619151)
CV241 = 224523 - 73053 + 3592140 + 50520 - 28050; close(CV241, 3766080)
UAI241 = 5460891 - 4906260; close(UAI241, 554631)
IR241 = hu(UAI241 * 0.295); close(IR241, 163616)
UN241 = UAI241 - IR241; close(UN241, 391015)
CAP241 = hu(UN241 * 0.30); close(CAP241, 117305)
DIV241 = hu(UN241 * 0.15); close(DIV241, 58652)
RES241 = hu(UN241 * 0.10); close(RES241, 39102)
assert 431070 + RES241 <= 0.20 * 3351600   # no llega al tope
RAF241 = 168390 + UN241 - CAP241 - DIV241 - RES241; close(RAF241, 344346)
UB241 = 5460891 - 144330 - CV241; close(UB241, 1550481)
h, d241 = ws_dist('Balance constructivo', 'Al 31 de diciembre de 2023 · en soles', cu241,
                  [('Capitalización de utilidades (dividendos en acciones)', 'Pn', CAP241),
                   ('Dividendos por pagar', 'Pas', DIV241), ('Reserva legal del ejercicio', 'Pn', RES241)],
                  sumas=True, ir=IR241 / UAI241, check_id='bk241')
close(d241['uai'], UAI241); close(d241['un'], UN241); close(d241['ra_fin'], RAF241); close(d241['fin']['esd'], 6372741)
TBC241 = tabla(['Cuenta', 'Sumas · debe', 'Sumas · haber', 'Saldo deudor', 'Saldo acreedor', 'Ajuste debe', 'Ajuste haber'],
               [[c, a_ or '—', b_ or '—', x or '—', y or '—', p or '—', q or '—'] for c, e, a_, b_, x, y, p, q in BC241] +
               [[c, '', '', '', '', p or '—', q or '—'] for c, e, p, q in NUE241] +
               [dict(cells=['<b>Total</b>', 11415363, 11415363, 10797930, 10797930, 4619151, 4619151], cls='tot')],
               caption='Balance constructivo incompleto (anexo 1) · en soles')
ENUN241 = ('<p>Una empresa comercial está en pleno proceso de cierre contable al 31 de diciembre de 2023, sobre la base '
           'del balance constructivo incompleto del anexo. En 2023 se aplicaron: impuesto a la renta 29.5&nbsp;%; reserva '
           'legal 10&nbsp;% de la utilidad neta (considerar el tope); capitalización de utilidades (dividendos en '
           'acciones) 30&nbsp;% de la utilidad neta; dividendos en efectivo pendientes de pago 15&nbsp;% de la utilidad '
           'neta (se pagan en marzo). Redondear al entero más cercano.</p>')
NOTA241 = nota('En el anexo del examen la suma del debe de Efectivo figura como 1&nbsp;063&nbsp;677 (y el subtotal '
               '10&nbsp;085&nbsp;130); debe ser 2&nbsp;393&nbsp;910 (= saldo 2&nbsp;113&nbsp;257 + haber 280&nbsp;653), '
               'con lo que la columna suma 11&nbsp;415&nbsp;363 como el haber. Aquí va corregido.')
add(BK, n_bk, 'bk', 'Completar la hoja: capitalización, dividendos y reserva sobre la utilidad neta', 2,
    ENUN241 + '<p><b>1.</b> Completar el balance constructivo (10 puntos).</p>' + TBC241,
    paso(1, 'Leer el enunciado') +
    lect('La hoja ya trae los ' + u('ajustes', 'ma') + '. Falta: saldos ajustados, ' + ve('estado de resultados') + ', ' +
         mo('resultados acumulados') + ' y estado de situación financiera. La utilidad neta se reparte en ' +
         mo('capitalización 30&nbsp;%') + ', ' + na('dividendos 15&nbsp;%') + ' y ' + mo('reserva 10&nbsp;%') + '.') +
    paso(2, 'Saldos ajustados') +
    '<p>Saldo ajustado = saldo ± ajustes. Ejemplos: Ventas 5&nbsp;499&nbsp;840 − 72&nbsp;147 + 33&nbsp;198 = '
    '5&nbsp;460&nbsp;891; Provisión 33&nbsp;690 − 16&nbsp;830 + 189&nbsp;135 = 205&nbsp;995; Efectivo 2&nbsp;113&nbsp;257 + '
    '201&nbsp;621 − 141&nbsp;120 = 2&nbsp;173&nbsp;758. Compras, fletes y devoluciones sobre compras quedan en cero.</p>' +
    paso(3, 'Resultado y distribución') +
    calc([('Ventas brutas (haber del ER)', 5460891), ('(−) Debe del ER (gastos, costo de ventas, devoluciones)', -4906260),
          ('Utilidad antes de impuestos', UAI241, 'sub'), ('(−) IR 29.5&nbsp;% (163&nbsp;616.15 → entero)', -IR241),
          ('Utilidad neta', UN241, 'tot'), ('Capitalización 30&nbsp;% (117&nbsp;304.50 → entero)', CAP241),
          ('Dividendos en efectivo 15&nbsp;% (58&nbsp;652.25 → entero)', DIV241),
          ('Reserva legal 10&nbsp;% (39&nbsp;101.50 → entero)', RES241),
          ('Resultados acumulados: 168&nbsp;390 + 391&nbsp;015 − 117&nbsp;305 − 58&nbsp;652 − 39&nbsp;102', RAF241, 'tot')]) +
    '<p>Tope de la reserva: 20&nbsp;% × 3&nbsp;351&nbsp;600 = 670&nbsp;320 (o 693&nbsp;781 con el capital ya aumentado, '
    'como el solucionario); con 431&nbsp;070 + 39&nbsp;102 = 470&nbsp;172 no se llega, así que va el 10&nbsp;% completo.</p>' +
    paso(4, 'La hoja') + h + NOTA241,
    'UAI %s; IR %s; utilidad neta %s; capitalización %s; dividendos %s; reserva %s; resultados acumulados finales %s; '
    'total ESF %s.' % (S(UAI241), S(IR241), S(UN241), S(CAP241), S(DIV241), S(RES241), S(RAF241), S(6372741)),
    'PC4 2024-1 · Preg. 1 (1)', 't-bk-pasos t-bk-ir t-bk-res',
    err='en la columna de resultados acumulados no incluye el saldo inicial de 168&nbsp;390 (lo manda directo al ESF) y '
        'muestra un «saldo final» de 175&nbsp;956. Con el criterio del curso el saldo inicial entra en esa columna y el '
        'saldo final es 344&nbsp;346; el total del ESF (6&nbsp;372&nbsp;741) es el mismo.', extra_chip=BAD)

ing241 = [('Ventas brutas', 'Ing', 5460891, 0), ('Devoluciones y rebajas sobre ventas', 'Ing-', 0, 144330),
          ('Resultado del ejercicio', '', 0, 5460891 - 144330)]
gas241 = [('Gasto de sueldos', 410130), ('Gasto de luz, agua y teléfono', 263790),
          ('Depreciación de inmuebles, maquinaria y equipo', 132795), ('Gasto de cuentas de cobranza dudosa', 189135),
          ('Costo de ventas', CV241)]
close(sum(v for c, v in gas241) + 144330, 4906260)
ent241 = [
    ('1', [('Costo de ventas', 'Gas', CV241, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 28050, 0),
           ('Compras brutas', 'CCV', 0, 3592140), ('Fletes y seguros sobre compras', 'CCV', 0, 50520),
           ('Mercaderías', 'Act', 0, 151470)], 'Por el ajuste del costo de ventas (inventario final 73&nbsp;053).'),
    ('2', [('Gasto por impuesto a la renta', 'Gas', IR241, 0), ('Impuesto a la renta por pagar', 'Pas', 0, IR241)],
     'Por el impuesto a la renta 2023 (29.5&nbsp;% × 554&nbsp;631).'),
    ('—', [('Resultado del ejercicio', '', sum(v for c, v in gas241) + IR241, 0)] + [(c, 'Gas', 0, v) for c, v in gas241] +
     [('Gasto por impuesto a la renta', 'Gas', 0, IR241)], 'Por el cierre de las cuentas de gasto (no se pide, pero sin él el traslado no cuadra).'),
    ('3', ing241, 'Por el cierre de las cuentas de ingreso.'),
    ('4', [('Resultado del ejercicio', '', UN241, 0), ('Resultados acumulados', 'Pn', 0, UN241)],
     'Por el traslado de la utilidad neta a resultados acumulados.'),
    ('5', [('Resultados acumulados', 'Pn', CAP241, 0), ('Capital social', 'Pn', 0, CAP241)],
     'Por la capitalización de utilidades (dividendos en acciones, 30&nbsp;%).'),
    ('6', [('Resultados acumulados', 'Pn', DIV241, 0), ('Dividendos por pagar', 'Pas', 0, DIV241)],
     'Por los dividendos en efectivo (15&nbsp;%), a pagar en marzo de 2024.'),
    ('7', [('Resultados acumulados', 'Pn', RES241, 0), ('Reserva legal', 'Pn', 0, RES241)],
     'Por el incremento de la reserva legal (10&nbsp;%).'),
]
add(CI, n_ci, 'ci', 'Costo de ventas, impuesto, reparto de la utilidad y cierre de ingresos', 2,
    ENUN241 + '<p><b>2.</b> Presentar los asientos: a) costo de ventas (1.5 puntos); b) impuesto a la renta (1); c) '
    'capitalización de utilidades (1); d) reparto de dividendos en efectivo, pendientes de pago (1); e) incremento de '
    'reserva legal (1); f) cierre de las cuentas de ingresos (1); g) traslado del resultado del ejercicio a resultados '
    'acumulados (1). <b>3.</b> Responder: a) ¿a cuánto asciende la utilidad bruta? (1.5); b) ¿a cuánto asciende la '
    'utilidad antes del impuesto a la renta? (1).</p><p>Datos de la hoja: Mercaderías inicial 224&nbsp;523 y final '
    '73&nbsp;053; Compras brutas 3&nbsp;592&nbsp;140; Fletes y seguros sobre compras 50&nbsp;520; Devoluciones y rebajas '
    'sobre compras 28&nbsp;050; Ventas brutas ajustadas 5&nbsp;460&nbsp;891; Devoluciones sobre ventas 144&nbsp;330; '
    'utilidad antes de impuestos 554&nbsp;631 (ver el artículo de la hoja 2024-1).</p>',
    paso(1, 'Leer el enunciado') +
    lect('El ' + ma('costo de ventas') + ' es el ajuste que ya está en la hoja (Mercaderías baja 151&nbsp;470). Luego, '
         'en el orden del curso: ' + ma('impuesto') + ', cierre de ' + ve('ingresos') + ', traslado a ' +
         mo('resultados acumulados') + ' y reparto: ' + mo('capitalización') + ', ' + na('dividendos') + ', ' +
         mo('reserva') + '.') +
    paso(2, 'Las dos preguntas') +
    calc([('Ventas brutas', 5460891), ('(−) Devoluciones y rebajas sobre ventas', -144330), ('Ventas netas', 5316561, 'sub'),
          ('(−) Costo de ventas: 151&nbsp;470 + 3&nbsp;592&nbsp;140 + 50&nbsp;520 − 28&nbsp;050', -CV241),
          ('<b>Utilidad bruta</b>', UB241, 'tot'),
          ('(−) Sueldos, servicios, depreciación y cobranza dudosa', -(410130 + 263790 + 132795 + 189135)),
          ('<b>Utilidad antes del impuesto a la renta</b>', UAI241, 'tot')]) +
    paso(3, 'Los asientos') + asiento(ent241) +
    '<p>El solucionario acepta registrar el impuesto contra «Resultado del ejercicio» y cerrar las ventas contra '
    '«Utilidad neta»; con el criterio del curso se usa el gasto por impuesto y la cuenta Resultado del ejercicio. El '
    'enunciado lista capitalización, dividendos y reserva antes del cierre de ingresos; aquí van después del traslado, '
    'como en el orden del curso.</p>',
    'Costo de ventas %s; IR %s; capitalización %s; dividendos %s; reserva %s; utilidad bruta %s; UAI %s.' % (
        S(CV241), S(IR241), S(CAP241), S(DIV241), S(RES241), S(UB241), S(UAI241)),
    'PC4 2024-1 · Preg. 1 (2) y (3)', 't-ci-orden t-ci-res t-ci-dist',
    err='siguiendo el orden en que el enunciado lista los asientos, registra la capitalización, los dividendos y la '
        'reserva (cargos a resultados acumulados) antes de cerrar los ingresos y de trasladar la utilidad. Los montos '
        'son correctos; el orden del curso es impuesto → gastos → ingresos → resultado → capitalización/dividendos → '
        'reserva.', extra_chip=BAD)


AJ = ''.join(AJ)
BK = ''.join(BK)
CI = ''.join(CI)
