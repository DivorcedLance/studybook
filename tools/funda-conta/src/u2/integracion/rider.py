"""EF4 Rider S.A.C. (2023). Solucionario oficial: solucionarioEF4m (1).xlsx. Enteros."""
from lib import *
E = 'Rider S.A.C.'
d = {}
vb = 3115 * 200; dev = 15 * 200; vn = vb - dev; vcr = 0.3 * vb; vco = vb - vcr
cxc = r(0.10 * (vcr - dev)); cob = vco + (vcr - dev - cxc)
com = r(0.02 * vn); com_x = 3000
comp, comp_cr, fle, dcomp = 269500, 69500, 10500, 15 * 80; cxp = comp_cr - dcomp
ii, iff = 121200, 1900 * 80; cv = ii + comp + fle - dcomp - iff
alq_ing = 18000 / 3; seg = 24000; pub = 54000; int_c = 2000; banco = 100
prest = 28000; cuota = prest / 4; int_g = 500 * 8; int_p = 500 * 5
sue = 8000 * 12; lat = 12000; inc = r(0.05 * cxc); dep_i = 0.10 * 320000; dep_m = (20000 - 4000) * 0.20
ub = vn - cv; gop = sue + com + seg + pub + lat + inc + dep_i + dep_m - alq_ing; uo = ub - gop
fin_net = int_c - int_g - banco; uai = uo + fin_net; ir = r(0.295 * uai); un = uai - ir
rl = r(0.1 * un); est = r(0.05 * un); capz = r(0.12 * un); div = 50000
cap1 = 210000 + 10000 + capz; assert 18000 + rl <= 0.2 * cap1
ra1 = 262000 + un - rl - est - capz - div; pn = cap1 + 18000 + rl + est + ra1
op = [('Cobro a clientes (436 100 al contado + 165 510 al crédito)', cob), ('Pago a proveedores', -(comp - comp_cr)), ('Pago de fletes y seguros sobre compras', -fle), ('Pago de sueldos', -sue),
      ('Pago de comisiones', -(com - com_x)), ('Pago de luz, agua y teléfono', -lat), ('Cobro del alquiler por adelantado (3 años)', 18000), ('Pago del seguro', -seg), ('Pago de la publicidad', -pub)]
inv = [('Compra de acciones (inversión de corto plazo)', -5000)]
fin = [('Préstamo recibido', prest), ('Pago de la primera cuota', -cuota), ('Pago de intereses', -int_p), ('Cargo bancario por mantenimiento', -banco), ('Intereses cobrados en las cuentas', int_c), ('Aporte de capital en efectivo', 10000)]
so, si, sf = [sum(v for _, v in L) for L in (op, inv, fin)]; ef1 = 53467 + so + si + sf
ac = [('Efectivo', ef1), ('Inversiones en valores de corto plazo', 5000), ('Cuentas por cobrar comerciales', cxc), ('Estimación para incobrables', -inc), ('Mercadería', iff)]
anc = [('Inmuebles, maquinaria y equipo', 320000), ('Depreciación acumulada de inmuebles, maquinaria y equipo', -(16667 + dep_i)), ('Muebles y enseres', 20000), ('Depreciación acumulada de muebles', -(8000 + dep_m))]
pc = [('Tributos por pagar (impuesto a la renta)', ir), ('Comisiones por pagar', com_x), ('Cuentas por pagar comerciales', cxp), ('Intereses por pagar', int_g - int_p),
      ('Alquiler cobrado por adelantado (corto plazo)', alq_ing), ('Dividendos por pagar', div), ('Préstamo bancario (corto plazo: 2 cuotas)', 2 * cuota)]
pnc = [('Alquiler cobrado por adelantado (largo plazo)', alq_ing), ('Préstamo bancario (largo plazo: 1 cuota)', cuota)]
tac, tanc, tpc, tpnc = [sum(v for _, v in L) for L in (ac, anc, pc, pnc)]; ta = tac + tanc; tp = tpc + tpnc
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
d.update(locals())
d['ini'] = table([('grp', 'Activo')] + [('i', a, v, 'c-act') for a, v in [('Efectivo', 53467), ('Inmuebles, maquinaria y equipo', 320000), ('Depreciación acumulada de inmuebles, maquinaria y equipo', -16667),
    ('Muebles y enseres', 8000), ('Depreciación acumulada de muebles de oficina', -8000), ('Mercadería', 121200)]] + [('tot', 'Total activo (con muebles de 8 000)', 478000), ('grp', 'Patrimonio')] +
    [('i', a, v, 'c-pn') for a, v in [('Capital social', 210000), ('Reserva legal', 18000), ('Resultados acumulados', 262000)]] + [('tot', 'Total patrimonio', 490000)], E, 'Saldos del enunciado', 'al 31 de diciembre de 2022 · en soles')
d['er'] = table([('i', 'Ventas brutas (3 115 × 200)', vb, 'c-ing'), ('i', 'Devoluciones sobre ventas (15 × 200)', -dev, 'c-ing'), ('sub', 'Ventas netas', vn), ('grp', 'Costo de ventas'),
    ('i', 'Inventario inicial', ii, 'c-ccv'), ('i', 'Compras', comp, 'c-ccv'), ('i', 'Fletes y seguros sobre compras', fle, 'c-ccv'), ('i', 'Devoluciones sobre compras (15 × 80)', -dcomp, 'c-ccv'),
    ('i', 'Inventario final (1 900 × 80)', -iff, 'c-ccv'), ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub), ('grp', 'Gastos e ingresos de operación'),
    ('i', 'Sueldos', -sue, 'c-gas'), ('i', 'Comisiones (2 % de las ventas netas)', -com, 'c-gas'), ('i', 'Ingreso por alquiler (1 de 3 años)', alq_ing, 'c-ing'), ('i', 'Seguro', -seg, 'c-gas'),
    ('i', 'Publicidad (septiembre)', -pub, 'c-gas'), ('i', 'Luz, agua y teléfono', -lat, 'c-gas'), ('i', 'Incobrables (5 % de 18 390)', -inc, 'c-gas'), ('i', 'Depreciación de inmuebles, maquinaria y equipo', -dep_i, 'c-gas'),
    ('i', 'Depreciación de muebles', -dep_m, 'c-gas'), ('sub', 'Total gastos e ingresos de operación', -gop), ('sub', 'Utilidad operativa', uo), ('grp', 'Partidas financieras'),
    ('i', 'Intereses ganados', int_c, 'c-ing'), ('i', 'Intereses del préstamo (8 meses × 500)', -int_g, 'c-gas'), ('i', 'Mantenimiento de cuentas', -banco, 'c-gas'),
    ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'del 1 de enero al 31 de diciembre de 2023 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Reserva estatutaria', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2023', [210000, 18000, None, 262000]),
    ('Aporte de capital en efectivo', [10000, None, None, None]), ('Utilidad neta', [None, None, None, un]), ('Reserva legal (10 %)', [None, rl, None, -rl]), ('Reserva estatutaria (5 %)', [None, None, est, -est]),
    ('Capitalización (12 % de la utilidad)', [capz, None, None, -capz]), ('Dividendos declarados', [None, None, None, -div])], E, 'del 1 de enero al 31 de diciembre de 2023 · en soles', check_total=pn)
d['efe'] = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so), ('grp', 'Actividades de inversión')] +
    [('i', a, v) for a, v in inv] + [('sub', 'Efectivo neto de las actividades de inversión', si), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] +
    [('sub', 'Efectivo neto de las actividades de financiamiento', sf), ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Saldo de efectivo al 1 de enero de 2023', 53467),
     ('tot', 'Saldo de efectivo al 31 de diciembre de 2023', ef1, 'eff'), ('hl', 'Efectivo según el ESF', ef1, 'efesf')], E, 'Estado de flujo de efectivo', 'del 1 de enero al 31 de diciembre de 2023 · en soles', check='eff=efesf')
d['esf'] = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + [('i', a, v, 'c-act') for a, v in anc] +
    [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc),
    ('grp', 'Pasivo no corriente')] + [('i', a, v, 'c-pas') for a, v in pnc] + [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', 18000 + rl, 'c-pn'),
    ('i', 'Reserva estatutaria', est, 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')],
    E, 'Estado de situación financiera', 'al 31 de diciembre de 2023 · en soles', check='ta=tpp')
if __name__ == '__main__':
    for k in ['vn','vcr','cxc','cob','com','cxp','cv','ub','gop','uo','fin_net','uai','ir','un','rl','est','capz','cap1','ra1','pn','so','si','sf','ef1','tac','tanc','ta','tpc','tp','inc']: print(k, d[k])
