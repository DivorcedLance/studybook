"""EF7 Park City (enero a junio de 2023). Solucionario oficial: solucionario EF7 (1).xlsx. Enteros."""
from lib import *
E = 'Park City S.A.C.'
d = {}
ini_a = [('Efectivo', 70000), ('Inversiones en valores de corto plazo', 80000), ('Cuentas por cobrar comerciales', 60000), ('Mercadería', 25000), ('Inmuebles, maquinaria y equipo', 150000), ('Depreciación acumulada de inmuebles, maquinaria y equipo', -7500)]
ini_p = [('Tributos por pagar', 2100, 'c-pas'), ('Cuentas por pagar comerciales', 25000, 'c-pas'), ('Sueldos por pagar', 9000, 'c-pas'), ('Capital social', 300000, 'c-pn'), ('Reserva legal', 4140, 'c-pn'), ('Resultados acumulados', 37260, 'c-pn')]
assert sum(v for _, v in ini_a) == sum(v for _, v, _ in ini_p) == 377500
vb, reb, dppc = 800000, 5000, 5000; vn = vb - reb - dppc
comp, fle, rcomp, dppo, robo, don, iff = 150000, 10000, 1000, 2400, 6000, 2000, 35000
cv = 25000 + comp + fle - rcomp - dppo - robo + don - iff
alq = 48000 / 48 * 4; dve = r((55000 - 5000) / 10 * 2 / 12); dim = 150000 * 0.10 / 2; lat = 21000; cxc_f = 25000; inc = r(0.05 * cxc_f); gacc = 0.45 * 30000
oper = -alq - dve - dim - lat - inc - robo + don + gacc
ub = vn - cv; uo = ub + oper; inte = 350 * 3; uai = uo - inte; ir = r(0.295 * uai); un = uai - ir
rl, capz, dvd = r(0.10 * un), r(0.30 * un), r(0.15 * un); cap1 = 300000 + 65000 + capz; assert 4140 + rl <= 0.2 * cap1
ra1 = 37260 + un - rl - capz - dvd; pn = cap1 + 4140 + rl + ra1
op = [('Cobro de las cuentas por cobrar de 2022 (60 000 − 5 000)', 55000), ('Cobro de ventas del semestre (800 000 − 5 000 − 25 000)', vb - reb - cxc_f), ('Pago de tributos de 2022', -2100), ('Pago de sueldos de 2022', -9000),
      ('Pago a proveedores de 2022 (25 000 − 2 400)', -(25000 - dppo)), ('Pago de compras del semestre (150 000 − 21 000 − 1 000 de rebajas)', -(comp - 21000 - rcomp)), ('Pago de fletes y seguros', -fle),
      ('Pago del alquiler por adelantado (4 años)', -48000), ('Pago de luz, agua y teléfono', -(lat - 1000))]
inv = [('Compra del vehículo', -55000), ('Venta de acciones de corto plazo (30 000 × 1.45)', 30000 + gacc), ('Compra de acciones de un competidor', -200000)]
fin = [('Préstamo recibido', 180000), ('Pago de 2 cuotas (mayo y junio)', -10000), ('Pago de intereses (abril y mayo)', -700), ('Aporte de capital', 65000), ('Pago de dividendos', -dvd)]
so, si, sf = [sum(v for _, v in L) for L in (op, inv, fin)]; ef = 70000 + so + si + sf
ac = [('Efectivo', ef), ('Inversiones en valores de corto plazo', 50000), ('Cuentas por cobrar comerciales', cxc_f), ('Estimación para incobrables', -inc), ('Mercadería', iff), ('Alquiler pagado por adelantado (corto plazo)', 12000)]
anc = [('Alquiler pagado por adelantado (largo plazo)', 32000), ('Inversiones en valores de largo plazo', 200000), ('Inmuebles, maquinaria y equipo', 150000), ('Depreciación acumulada de inmuebles, maquinaria y equipo', -(7500 + dim)),
       ('Vehículo', 55000), ('Depreciación acumulada del vehículo', -dve)]
pc = [('Tributos por pagar (impuesto a la renta)', ir), ('Cuentas por pagar comerciales', 21000), ('Otras cuentas por pagar (luz, agua y teléfono)', 1000), ('Intereses por pagar', 350), ('Préstamo bancario (corto plazo: 12 cuotas)', 60000)]
pnc = [('Préstamo bancario (largo plazo)', 110000)]
tac, tanc, tpc, tpnc = [sum(v for _, v in L) for L in (ac, anc, pc, pnc)]; ta = tac + tanc; tp = tpc + tpnc
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
d.update(locals())
d['ini'] = table([('grp', 'Activo')] + [('i', a, v, 'c-act') for a, v in ini_a] + [('tot', 'Total activo', 377500, 'ta'), ('grp', 'Pasivo y patrimonio')] + [('i', a, v, c) for a, v, c in ini_p] +
    [('tot', 'Total pasivo y patrimonio', 377500, 'tpp')], E, 'Saldos', 'al 1 de enero de 2023 · en soles', check='ta=tpp')
d['er'] = table([('i', 'Ventas brutas', vb, 'c-ing'), ('i', 'Rebajas sobre ventas', -reb, 'c-ing'), ('i', 'Descuentos por pronto pago concedidos', -dppc, 'c-ing'), ('sub', 'Ventas netas', vn), ('grp', 'Costo de ventas'),
    ('i', 'Inventario inicial', 25000, 'c-ccv'), ('i', 'Compras', comp, 'c-ccv'), ('i', 'Fletes y seguros sobre compras', fle, 'c-ccv'), ('i', 'Rebajas sobre compras', -rcomp, 'c-ccv'), ('i', 'Descuentos por pronto pago obtenidos', -dppo, 'c-ccv'),
    ('i', 'Mercadería robada', -robo, 'c-ccv'), ('i', 'Mercadería recibida en donación', don, 'c-ccv'), ('i', 'Inventario final', -iff, 'c-ccv'), ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub),
    ('grp', 'Gastos e ingresos de operación'), ('i', 'Alquiler (marzo a junio)', -alq, 'c-gas'), ('i', 'Depreciación del vehículo (mayo y junio)', -dve, 'c-gas'), ('i', 'Depreciación de inmuebles, maquinaria y equipo (medio año)', -dim, 'c-gas'),
    ('i', 'Luz, agua y teléfono', -lat, 'c-gas'), ('i', 'Incobrables (5 % de 25 000)', -inc, 'c-gas'), ('i', 'Pérdida por robo de mercadería', -robo, 'c-gas'), ('i', 'Ingreso por donación de mercadería', don, 'c-ing'),
    ('i', 'Ganancia en venta de acciones (45 % de 30 000)', gacc, 'c-ing'), ('sub', 'Total gastos e ingresos de operación', oper), ('sub', 'Utilidad operativa', uo), ('grp', 'Partidas financieras'),
    ('i', 'Gastos por intereses (abril a junio)', -inte, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)],
    E, 'Estado de resultados', 'del 1 de enero al 30 de junio de 2023 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2023', [300000, 4140, 37260]), ('Aporte de capital', [65000, None, None]),
    ('Utilidad neta', [None, None, un]), ('Reserva legal (10 %)', [None, rl, -rl]), ('Capitalización (30 %)', [capz, None, -capz]), ('Dividendos declarados y pagados (15 %)', [None, None, -dvd])],
    E, 'del 1 de enero al 30 de junio de 2023 · en soles', check_total=pn)
d['efe'] = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so), ('grp', 'Actividades de inversión')] + [('i', a, v) for a, v in inv] +
    [('sub', 'Efectivo neto de las actividades de inversión', si), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Efectivo neto de las actividades de financiamiento', sf),
    ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Saldo de efectivo al 1 de enero de 2023', 70000), ('tot', 'Saldo de efectivo al 30 de junio de 2023', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')],
    E, 'Estado de flujo de efectivo', 'del 1 de enero al 30 de junio de 2023 · en soles', check='eff=efesf')
d['esf'] = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + [('i', a, v, 'c-act') for a, v in anc] +
    [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc), ('grp', 'Pasivo no corriente')] +
    [('i', a, v, 'c-pas') for a, v in pnc] + [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', 4140 + rl, 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'),
    ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 30 de junio de 2023 · en soles', check='ta=tpp')
if __name__ == '__main__':
    for k in ['vn','cv','ub','oper','uo','uai','ir','un','rl','capz','dvd','cap1','ra1','pn','so','si','sf','ef','ta','tp']: print(k, d[k])
