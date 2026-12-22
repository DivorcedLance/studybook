"""Claro Parcial S.A.C. (enero a junio de 2025). Solucionario oficial: Solucionario EEFF Claro Parcial SAC.xlsx.
Correcciones: saldo inicial descuadrado (2 920 000 = otras cuentas por pagar que se pagan en el periodo), sueldos 720 000 por mes,
intereses 5 % trimestral sobre el saldo de la deuda, préstamo corriente/no corriente."""
from lib import *
E = 'Claro Parcial S.A.C.'
d = {}
vb = 125000 * 500; dev = 3000 * 500; vn = vb - dev
ii, comp, fle, seg_c, perd, don = 2120000, 45000000, 70000, 30500, 10000, 5000
iff = 4500 * 300; cv = ii + comp + fle + seg_c - perd + don - iff; ub = vn - cv
sueldo = 720000 * 6; seguro = 240000 * 6 / 12; publi = 540000 * 3 / 12; lat, limp, segu = 11200, 5600, 22800; dep = 1000000 / 25 / 2
gop = sueldo + seguro + publi + lat + limp + segu + perd - don + dep
uo = ub - gop
prest = 1500000; cuota = prest / 8; i1 = prest * 0.05; i2 = (prest - cuota) * 0.05; inte = i1 + i2
uai = uo - inte; ir = r(uai * 0.295); un = uai - ir
cap0, rl0, ra0 = 100000, 18000, 802000; cap1 = cap0 + 10000
tope = 0.2 * cap1; rl = min(r(0.1 * un), tope - rl0); est = r(0.05 * un); div = 2800000
ra1 = ra0 + un - rl - est - div; pn = cap1 + rl0 + rl + est + ra1
cobros = vn * 0.9; cxc = vn - cobros; cxp = 0.05 * comp; pagoprov = comp - cxp
op = [('Cobro a clientes', cobros), ('Pago a proveedores', -pagoprov), ('Pago de sueldos', -sueldo), ('Pago de fletes y seguros sobre compras', -(fle + seg_c)),
      ('Pago del seguro anual', -240000), ('Pago de la publicidad', -540000), ('Pago de luz, agua, teléfono, limpieza y seguridad', -(lat + limp + segu)),
      ('Otros pagos de operación (deuda que venía de 2024)', -2920000)]
fin = [('Préstamo bancario recibido', prest), ('Pago de cuotas del préstamo (2 cuotas)', -2 * cuota), ('Pago de intereses', -inte), ('Aporte de capital en efectivo', 10000)]
so, sf = sum(v for _, v in op), sum(v for _, v in fin); ef0 = 260000; ef1 = ef0 + so + sf
ac = [('Efectivo', ef1), ('Cuentas por cobrar comerciales', cxc), ('Mercadería', iff), ('Publicidad pagada por adelantado', 540000 - publi), ('Seguro pagado por adelantado', 240000 - seguro)]
anc = [('Terreno', 500000), ('Edificio', 1000000), ('Depreciación acumulada del edificio', -(40000 + dep))]
pc = [('Cuentas por pagar comerciales', cxp), ('Tributos por pagar (impuesto a la renta)', ir), ('Dividendos por pagar', div), ('Préstamo bancario (corto plazo: 4 cuotas)', 4 * cuota)]
pnc = [('Préstamo bancario (largo plazo: 2 cuotas)', 2 * cuota)]
tac, tanc = sum(v for _, v in ac), sum(v for _, v in anc); ta = tac + tanc
tpc, tpnc = sum(v for _, v in pc), sum(v for _, v in pnc); tp = tpc + tpnc
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
d.update(locals())
d['er'] = table([('grp', 'Ventas netas'), ('i', 'Ventas brutas (125 000 × 500)', vb, 'c-ing'), ('i', 'Devoluciones sobre ventas (3 000 × 500)', -dev, 'c-ing'), ('sub', 'Ventas netas', vn),
  ('grp', 'Costo de ventas'), ('i', 'Inventario inicial', ii, 'c-ccv'), ('i', 'Compras', comp, 'c-ccv'), ('i', 'Fletes y seguros sobre compras', fle + seg_c, 'c-ccv'),
  ('i', 'Mercadería perdida (sale del inventario)', -perd, 'c-ccv'), ('i', 'Mercadería recibida en donación (entra al inventario)', don, 'c-ccv'), ('i', 'Inventario final (4 500 × 300)', -iff, 'c-ccv'),
  ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub), ('grp', 'Gastos e ingresos de operación'), ('i', 'Sueldos (720 000 × 6)', -sueldo, 'c-gas'),
  ('i', 'Seguro (6 de 12 meses)', -seguro, 'c-gas'), ('i', 'Publicidad (3 de 12 meses)', -publi, 'c-gas'), ('i', 'Luz, agua y teléfono', -lat, 'c-gas'), ('i', 'Limpieza', -limp, 'c-gas'),
  ('i', 'Seguridad', -segu, 'c-gas'), ('i', 'Pérdida de mercadería', -perd, 'c-gas'), ('i', 'Ingreso por mercadería recibida en donación', don, 'c-ing'), ('i', 'Depreciación del edificio (medio año)', -dep, 'c-gas'),
  ('sub', 'Total gastos e ingresos de operación', -gop), ('sub', 'Utilidad operativa', uo), ('grp', 'Partidas financieras'), ('i', 'Gastos por intereses (75 000 + 65 625)', -inte, 'c-gas'),
  ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta del periodo', un)], E, 'Estado de resultados', 'del 1 de enero al 30 de junio de 2025 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Reserva estatutaria', 'c-pn'), ('Resultados acumulados', 'c-pn')], [
  ('Saldos al 1 de enero de 2025', [cap0, rl0, None, ra0]), ('Aporte de capital en efectivo', [10000, None, None, None]), ('Utilidad neta del periodo', [None, None, None, un]),
  ('Reserva legal (hasta el tope)', [None, rl, None, -rl]), ('Reserva estatutaria (5 % de la utilidad neta)', [None, None, est, -est]), ('Dividendos declarados', [None, None, None, -div])], E,
  'del 1 de enero al 30 de junio de 2025 · en soles', check_total=pn)
d['efe'] = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so), ('grp', 'Actividades de inversión'),
  ('i', 'No hubo compras ni ventas de activo fijo', 0), ('sub', 'Efectivo neto de las actividades de inversión', 0), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] +
  [('sub', 'Efectivo neto de las actividades de financiamiento', sf), ('sub', 'Aumento neto del efectivo', so + sf), ('i', 'Saldo de efectivo al 1 de enero de 2025', ef0),
   ('tot', 'Saldo de efectivo al 30 de junio de 2025', ef1, 'eff'), ('hl', 'Efectivo según el ESF', ac[0][1], 'efesf')], E, 'Estado de flujo de efectivo', 'del 1 de enero al 30 de junio de 2025 · en soles', check='eff=efesf')
d['esf'] = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] +
  [('i', a, v, 'c-act') for a, v in anc] + [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] +
  [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc), ('grp', 'Pasivo no corriente')] + [('i', a, v, 'c-pas') for a, v in pnc] +
  [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', rl0 + rl, 'c-pn'), ('i', 'Reserva estatutaria', est, 'c-pn'),
   ('i', 'Resultados acumulados', ra1, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 30 de junio de 2025 · en soles', check='ta=tpp')
d['ini'] = table([('grp', 'Activo')] + [('i', a, v, 'c-act') for a, v in [('Efectivo', 260000), ('Mercadería', 2120000), ('Terreno', 500000), ('Edificio', 1000000), ('Depreciación acumulada del edificio', -40000)]] +
  [('tot', 'Total activo', 3840000), ('grp', 'Patrimonio')] + [('i', a, v, 'c-pn') for a, v in [('Capital social', 100000), ('Reserva legal', 18000), ('Resultados acumulados', 802000)]] +
  [('tot', 'Total pasivo y patrimonio', 920000)], E, 'Saldos del enunciado', 'al 31 de diciembre de 2024 · en soles')
if __name__ == '__main__':
    for k in ['vn','cv','ub','gop','uo','i1','i2','inte','uai','ir','un','rl','est','ra1','pn','cobros','pagoprov','so','sf','ef1','tac','tanc','ta','tpc','tp']: print(k, d[k])
