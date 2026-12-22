"""PD3 caso 4 (GA.MMA S.A.C., 2023). Sin solucionario oficial: la solución es propia."""
from lib import *
E = 'GA.MMA S.A.C.'
d = {}
# ventas y costo
vc, vcr = 475000, 30000; ventas = vc + vcr
cv = ventas / 1.6; assert cv == 315625
ii, aporte_merc = 330000, 50000; inv_f = ii + aporte_merc - cv
# gastos
af = 50000; resc = 0.05 * af; dep_anual = (af - resc) / 8; dep = r(dep_anual * 10 / 12)
alq_mes = 15000 / 24; alq_gasto = r(alq_mes * 7); alq_cp = r(alq_mes * 12); alq_lp = 15000 - alq_gasto - alq_cp
viaje = 15000
lat = 1500 * 12; lat_pag = 1500 + 1500 * 11; lat_x = 1500
sueldos = 8000 * 12
prest = 72000; cuota = prest / 36; cuotas_pag = 3 * cuota
int_mes = prest * 0.10 / 12; int_gasto = 4 * int_mes; int_pag = 3 * int_mes; int_x = int_gasto - int_pag
gop = sueldos + lat + alq_gasto + viaje + dep
ub = ventas - cv; uo = ub - gop; uai = uo - int_gasto
ir = r(uai * 0.295); un = uai - ir
cap0, rl0, ra0 = 434000, 3000, 140000
cap1 = cap0 + 20000 + aporte_merc
rl_calc = r(un * 0.10); tope = 0.2 * cap1; rl = min(rl_calc, tope - rl0)
div = 25000
ra1 = ra0 + un - rl - div; rl1 = rl0 + rl
pn = cap1 + rl1 + ra1
# EFE
op = [('Cobro a clientes (ventas al contado)', vc), ('Pago de sueldos', -sueldos), ('Pago de luz, agua y teléfono', -lat_pag),
      ('Pago de alquiler por adelantado', -15000), ('Pago de gastos del viaje al congreso', -viaje)]
inv = [('Compra de activo fijo', -af)]
fin = [('Aporte de capital en efectivo', 20000), ('Préstamo bancario recibido', prest), ('Pago de cuotas del préstamo', -cuotas_pag), ('Pago de intereses', -int_pag)]
so, si, sf = sum(v for _, v in op), sum(v for _, v in inv), sum(v for _, v in fin)
ef0 = 250000; ef1 = ef0 + so + si + sf
# ESF
ac = [('Efectivo y equivalentes de efectivo', ef1), ('Inversiones en valores de corto plazo', 20000), ('Cuentas por cobrar comerciales', 40000 + vcr),
      ('Estimación de cobranza dudosa', -10000), ('Mercadería', inv_f), ('Alquiler pagado por adelantado (corto plazo)', alq_cp)]
anc = [('Alquiler pagado por adelantado (largo plazo)', alq_lp), ('Activo fijo', af), ('Depreciación acumulada', -dep)]
pc = [('Cuentas por pagar comerciales', 38000), ('Tributos por pagar', 13500 + ir), ('Otras cuentas por pagar (luz, agua y teléfono)', lat_x),
      ('Intereses por pagar', int_x), ('Dividendos por pagar', div), ('Préstamo bancario (corto plazo)', 12 * cuota)]
pnc = [('Préstamo bancario (largo plazo)', prest - cuotas_pag - 12 * cuota)]
tac, tanc = sum(v for _, v in ac), sum(v for _, v in anc); ta = tac + tanc
tpc, tpnc = sum(v for _, v in pc), sum(v for _, v in pnc); tp = tpc + tpnc
assert abs(ta - (tp + pn)) < 0.01, (ta, tp + pn)
d.update(locals())

er_rows = [('grp', 'Ventas netas'), ('i', 'Ventas al contado', vc, 'c-ing'), ('i', 'Ventas al crédito', vcr, 'c-ing'), ('sub', 'Ventas netas', ventas),
  ('grp', 'Costo de ventas'), ('i', 'Inventario inicial de mercadería', ii, 'c-ccv'), ('i', 'Mercadería aportada por los accionistas', aporte_merc, 'c-ccv'),
  ('i', 'Inventario final de mercadería', -inv_f, 'c-ccv'), ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub),
  ('grp', 'Gastos de operación'), ('i', 'Sueldos', -sueldos, 'c-gas'), ('i', 'Luz, agua y teléfono', -lat, 'c-gas'), ('i', 'Alquiler del local (7 meses)', -alq_gasto, 'c-gas'),
  ('i', 'Gastos del viaje al congreso', -viaje, 'c-gas'), ('i', 'Depreciación del activo fijo (10 meses)', -dep, 'c-gas'), ('sub', 'Total gastos de operación', -gop),
  ('sub', 'Utilidad operativa', uo), ('grp', 'Partidas financieras'), ('i', 'Gastos por intereses (septiembre a diciembre)', -int_gasto, 'c-gas'),
  ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)]
d['er'] = table(er_rows, E, 'Estado de resultados', 'del 1 de enero al 31 de diciembre de 2023 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [
  ('Saldos al 1 de enero de 2023', [cap0, rl0, ra0]), ('Aporte de capital en efectivo', [20000, None, None]), ('Aporte de capital en mercadería', [aporte_merc, None, None]),
  ('Utilidad neta del ejercicio', [None, None, un]), ('Reserva legal (10 % de la utilidad neta)', [None, rl, -rl]), ('Dividendos declarados', [None, None, -div])], E,
  'del 1 de enero al 31 de diciembre de 2023 · en soles', check_total=pn)
efe_rows = [('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so),
  ('grp', 'Actividades de inversión')] + [('i', a, v) for a, v in inv] + [('sub', 'Efectivo neto de las actividades de inversión', si),
  ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Efectivo neto de las actividades de financiamiento', sf),
  ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Saldo de efectivo al 1 de enero de 2023', ef0), ('tot', 'Saldo de efectivo al 31 de diciembre de 2023', ef1, 'eff'),
  ('hl', 'Efectivo según el ESF', ac[0][1], 'efesf')]
d['efe'] = table(efe_rows, E, 'Estado de flujo de efectivo', 'del 1 de enero al 31 de diciembre de 2023 · en soles', check='eff=efesf')
esf_rows = [('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + \
  [('i', a, v, 'c-act') for a, v in anc] + [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + \
  [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc), ('grp', 'Pasivo no corriente')] + [('i', a, v, 'c-pas') for a, v in pnc] + \
  [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', rl1, 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'),
   ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')]
d['esf'] = table(esf_rows, E, 'Estado de situación financiera', 'al 31 de diciembre de 2023 · en soles', check='ta=tpp')
ini = [('grp', 'Activo')] + [('i', a, v, 'c-act') for a, v in [('Efectivo', 250000), ('Inversiones en valores de corto plazo', 20000), ('Cuentas por cobrar comerciales', 40000), ('Estimación por cobranza dudosa', -10000), ('Mercadería', 330000)]] + \
  [('tot', 'Total activo', 630000, 'ta'), ('grp', 'Pasivo y patrimonio')] + [('i', a, v, c) for a, v, c in [('Cuentas por pagar comerciales', 38000, 'c-pas'), ('Tributos por pagar', 13500, 'c-pas'), ('Otras cuentas por pagar', 1500, 'c-pas'), ('Capital social', 434000, 'c-pn'), ('Reserva legal', 3000, 'c-pn'), ('Resultados acumulados', 140000, 'c-pn')]] + [('tot', 'Total pasivo y patrimonio', 630000, 'tpp')]
d['ini'] = table(ini, E, 'Saldos', 'al 31 de diciembre de 2022 · en soles', check='ta=tpp')
if __name__ == '__main__':
    for k in ['ventas','cv','inv_f','dep_anual','dep','alq_gasto','alq_cp','alq_lp','gop','ub','uo','int_gasto','int_pag','int_x','uai','ir','un','rl','tope','cap1','rl1','ra1','pn','so','si','sf','ef1','tac','tanc','ta','tpc','tp']:
        print(k, d[k])
