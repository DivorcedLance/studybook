"""PD4 pregunta 2 (Editora Unión S.A., 2024). Solucionario oficial: Solución PD4 2025-2_vf.xlsx."""
from lib import *
E = 'Editora Unión S.A.'
d = {}
vn, cv = 4043260, 3547900; ub = vn - cv
g_reg = 145600 + 105300; dep, amort = 200000, 5000; gop = g_reg + dep + amort
uv = 145600; uo = ub - gop + uv; gf = 12200; uai = uo - gf
ir = r(uai * 0.295); un = uai - ir
cap0, rl0, ra0 = 440000, 6500, 276840
cap1 = cap0 + 100000 + 80000; rl = r(un * 0.10); tope = 0.2 * cap1; rl = min(rl, tope - rl0); rl1 = rl0 + rl
ra1 = ra0 + un - rl - 80000 - 130000; pn = cap1 + rl1 + ra1
trib = 33916 - 24800 + ir; diversas = 105300 - 96270
pas = [('Tributos por pagar', trib), ('Cuentas por pagar comerciales', 336554), ('Remuneraciones por pagar', 23630), ('Cuentas por pagar diversas', diversas), ('Préstamo bancario (corto plazo)', 120000)]
tpc = sum(v for _, v in pas); tp = tpc + 145000
ac = [('Efectivo', 23400), ('Cuentas por cobrar comerciales', 76500), ('Inventarios', 144920)]
anc = [('Propiedad, planta y equipo', 1633500), ('Depreciación acumulada', -436790), ('Intangibles', 74000), ('Amortización acumulada', -6000)]
tac, tanc = sum(v for _, v in ac), sum(v for _, v in anc); ta = tac + tanc
assert ta == 1509530 and abs(tp + pn - ta) < 0.01, (ta, tp + pn)
op = [('Cobranza a clientes', 4058100), ('Pago a proveedores', -3842302), ('Pago de tributos pendientes', -24800), ('Pago de sueldos', -145600), ('Pago de otros gastos operativos', -96270)]
fin = [('Préstamo recibido del Banco Majesty', 95000), ('Pago de intereses', -12200), ('Pago de dividendos', -130000)]
so, sf = sum(v for _, v in op), sum(v for _, v in fin)
ef0, ef1 = 13560, 23400
venta_terreno = ef1 - ef0 - so - sf - (-167900 - 3000)
inv = [('Compra de activo fijo', -167900), ('Compra de intangibles (software contable)', -3000), ('Venta del terreno (dato hallado por diferencia)', venta_terreno)]
si = sum(v for _, v in inv)
assert ef0 + so + si + sf == ef1
d.update(locals())
d['er'] = table([('grp', 'Ingresos'), ('i', 'Ventas netas', vn, 'c-ing'), ('i', 'Costo de ventas', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub),
  ('grp', 'Gastos e ingresos de operación'), ('i', 'Sueldos', -145600, 'c-gas'), ('i', 'Otros gastos operativos', -105300, 'c-gas'), ('i', 'Depreciación (faltaba registrar)', -dep, 'c-gas'),
  ('i', 'Amortización (faltaba registrar)', -amort, 'c-gas'), ('i', 'Utilidad en venta de propiedad, planta y equipo', uv, 'c-ing'), ('sub', 'Utilidad operativa', uo),
  ('grp', 'Partidas financieras'), ('i', 'Gastos financieros (intereses)', -gf, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai),
  ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'por el año 2024 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [
  ('Saldos al 1 de enero de 2024', [cap0, rl0, ra0]), ('Aporte de un accionista en activo fijo', [100000, None, None]), ('Capitalización de utilidades', [80000, None, -80000]),
  ('Utilidad neta del ejercicio', [None, None, un]), ('Reserva legal (10 % de la utilidad neta)', [None, rl, -rl]), ('Dividendos declarados y pagados', [None, None, -130000])], E,
  'del 1 de enero al 31 de diciembre de 2024 · en soles', check_total=pn)
d['efe'] = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so), ('grp', 'Actividades de inversión')] +
  [('i', a, v) for a, v in inv] + [('sub', 'Efectivo neto de las actividades de inversión', si), ('grp', 'Actividades de financiamiento')] +
  [('i', a, v) for a, v in fin] + [('sub', 'Efectivo neto de las actividades de financiamiento', sf), ('sub', 'Aumento neto del efectivo', so + si + sf),
  ('i', 'Saldo de efectivo al 1 de enero de 2024', ef0), ('tot', 'Saldo de efectivo al 31 de diciembre de 2024', ef1, 'eff'), ('hl', 'Efectivo según el ESF', 23400, 'efesf')],
  E, 'Estado de flujo de efectivo', 'por el año 2024 · en soles', check='eff=efesf')
d['esf'] = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] +
  [('i', a, v, 'c-act') for a, v in anc] + [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] +
  [('i', a, v, 'c-pas') for a, v in pas] + [('sub', 'Total pasivo corriente', tpc), ('grp', 'Pasivo no corriente'), ('i', 'Préstamo bancario (largo plazo)', 145000, 'c-pas'),
  ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', rl1, 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'),
  ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 31 de diciembre de 2024 · en soles', check='ta=tpp')
if __name__ == '__main__':
    for k in ['ub','gop','uo','uai','ir','un','rl','tope','rl1','cap1','ra1','pn','trib','diversas','tpc','tp','ta','so','sf','venta_terreno','si']: print(k, d[k])
