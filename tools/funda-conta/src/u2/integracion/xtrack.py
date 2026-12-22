"""EF6 X Track (junio a diciembre de 2022). Solucionario oficial: solucionario EF6m.xlsx. Enteros."""
from lib import *
E = 'X Track S.A.C.'
d = {}
vb, reb, dev, dppc = 1750000, 25000, 10000, 9000; vn = vb - reb - dev - dppc
comp, rcomp, devp, dppo, robo, don, iff = 250000, 5100, 4000, 2140, 2000, 6000, 25000
cv = 98000 + comp - rcomp - devp - dppo - robo + don - iff
alq, viat, sue, lat, deq, dve, prov = 6000, 8000, 21000, 8400, (50000 - 5000) / 5 * 7 / 12, (35000 - 5000) * 0.20 * 5 / 12, 0.02 * 50000
divr, gval, intg, inte = 12900, 35000, 1500, 2500
oper = -alq - robo + don - viat - sue - lat - deq - dve + divr - prov + gval
ub = vn - cv; uo = ub + oper; uai = uo + intg - inte; ir = r(0.295 * uai); un = uai - ir
rl, dvd, capz = r(0.10 * un), r(0.20 * un), r(0.25 * un); cap1 = 2448000 + capz; assert rl <= 0.2 * cap1
ra1 = un - rl - dvd - capz; pn = cap1 + rl + ra1
cob = 1700000 - reb - dev - dppc + 56000; pprov = 14000 + 194400 - rcomp - dppo
op = [('Cobro a clientes (incluye el anticipo de 56 000)', cob), ('Pago a proveedores (anticipo 14 000 + 194 400 − rebajas − pronto pago)', -pprov), ('Pago de sueldos (junio a octubre)', -15000),
      ('Entregas a rendir cuenta a los gerentes', -20000), ('Pago del alquiler por adelantado (3 años)', -36000), ('Pago de luz, agua y teléfono (junio a noviembre)', -7200)]
inv = [('Compra de acciones de la empresa Z', -100000), ('Compra del vehículo', -35000), ('Compra de acciones para especular', -90000), ('Venta de la mitad de esas acciones', 80000), ('Dividendos cobrados', divr)]
fin = [('Intereses cobrados', intg), ('Préstamo recibido', 480000), ('Pago de 4 cuotas', -40000), ('Pago de intereses', -2000)]
so, si, sf = [sum(v for _, v in L) for L in (op, inv, fin)]; ef = 2300000 + so + si + sf
ac = [('Efectivo', ef), ('Inversiones en valores de corto plazo', 45000), ('Cuentas por cobrar comerciales', 50000), ('Estimación para incobrables', -prov), ('Entregas a rendir cuenta (gerente de operaciones)', 10000),
      ('Otras cuentas por cobrar (gerente de ventas)', 2000), ('Anticipo a proveedores (14 000 − 7 000 + 4 000)', 11000), ('Mercadería', iff), ('Alquiler pagado por adelantado (corto plazo)', 12000)]
anc = [('Inversiones en valores de largo plazo', 100000), ('Equipos', 50000), ('Depreciación acumulada de equipos', -deq), ('Vehículos', 35000), ('Depreciación acumulada de vehículos', -dve), ('Alquiler pagado por adelantado (largo plazo)', 18000)]
pc = [('Tributos por pagar (impuesto a la renta)', ir), ('Sueldos por pagar', 6000), ('Cuentas por pagar comerciales', 48600), ('Otras cuentas por pagar (luz de diciembre)', 1200), ('Dividendos por pagar', dvd),
      ('Préstamo bancario (corto plazo: 12 cuotas)', 120000), ('Anticipos de clientes (venta diferida)', 56000), ('Intereses por pagar', 500)]
pnc = [('Préstamo bancario (largo plazo)', 320000)]
tac, tanc, tpc, tpnc = [sum(v for _, v in L) for L in (ac, anc, pc, pnc)]; ta = tac + tanc; tp = tpc + tpnc
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
d.update(locals())
d['er'] = table([('i', 'Ventas brutas', vb, 'c-ing'), ('i', 'Rebajas sobre ventas', -reb, 'c-ing'), ('i', 'Devoluciones sobre ventas', -dev, 'c-ing'), ('i', 'Descuentos por pronto pago concedidos', -dppc, 'c-ing'), ('sub', 'Ventas netas', vn),
    ('grp', 'Costo de ventas'), ('i', 'Mercadería aportada al constituir la empresa', 98000, 'c-ccv'), ('i', 'Compras', comp, 'c-ccv'), ('i', 'Rebajas sobre compras', -rcomp, 'c-ccv'), ('i', 'Devoluciones sobre compras', -devp, 'c-ccv'),
    ('i', 'Descuentos por pronto pago obtenidos', -dppo, 'c-ccv'), ('i', 'Mercadería robada', -robo, 'c-ccv'), ('i', 'Mercadería recibida en donación', don, 'c-ccv'), ('i', 'Inventario final', -iff, 'c-ccv'), ('sub', 'Costo de ventas', -cv),
    ('sub', 'Utilidad bruta', ub), ('grp', 'Gastos e ingresos de operación'), ('i', 'Alquiler (julio a diciembre)', -alq, 'c-gas'), ('i', 'Sueldos (3 000 × 7)', -sue, 'c-gas'), ('i', 'Luz, agua y teléfono (1 200 × 7)', -lat, 'c-gas'),
    ('i', 'Viáticos sustentados', -viat, 'c-gas'), ('i', 'Depreciación de equipos (7 meses)', -deq, 'c-gas'), ('i', 'Depreciación de vehículos (5 meses)', -dve, 'c-gas'), ('i', 'Incobrables (2 % de 50 000)', -prov, 'c-gas'),
    ('i', 'Pérdida por robo de mercadería', -robo, 'c-gas'), ('i', 'Ingreso por donación de mercadería', don, 'c-ing'), ('i', 'Dividendos recibidos', divr, 'c-ing'), ('i', 'Ganancia en venta de valores negociables', gval, 'c-ing'),
    ('sub', 'Total gastos e ingresos de operación', oper), ('sub', 'Utilidad operativa', uo), ('grp', 'Partidas financieras'), ('i', 'Ingresos por intereses', intg, 'c-ing'), ('i', 'Gastos por intereses (500 × 5)', -inte, 'c-gas'),
    ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'del 1 de junio al 31 de diciembre de 2022 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Constitución (1 de junio)', [2448000, None, None]), ('Utilidad neta', [None, None, un]),
    ('Reserva legal (10 %)', [None, rl, -rl]), ('Dividendos declarados (20 %)', [None, None, -dvd]), ('Capitalización (25 %)', [capz, None, -capz])], E, 'del 1 de junio al 31 de diciembre de 2022 · en soles', check_total=pn)
d['efe'] = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so), ('grp', 'Actividades de inversión')] + [('i', a, v) for a, v in inv] +
    [('sub', 'Efectivo neto de las actividades de inversión', si), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Efectivo neto de las actividades de financiamiento', sf),
    ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Efectivo aportado al 1 de junio', 2300000), ('tot', 'Saldo de efectivo al 31 de diciembre de 2022', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')],
    E, 'Estado de flujo de efectivo', 'del 1 de junio al 31 de diciembre de 2022 · en soles', check='eff=efesf')
d['esf'] = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + [('i', a, v, 'c-act') for a, v in anc] +
    [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc), ('grp', 'Pasivo no corriente')] +
    [('i', a, v, 'c-pas') for a, v in pnc] + [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', rl, 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'),
    ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 31 de diciembre de 2022 · en soles', check='ta=tpp')
if __name__ == '__main__':
    for k in ['vn','cv','ub','oper','uo','uai','ir','un','rl','dvd','capz','cap1','ra1','pn','cob','pprov','so','si','sf','ef','ta','tp','deq','dve']: print(k, d[k])
