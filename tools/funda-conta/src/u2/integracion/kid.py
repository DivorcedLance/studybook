"""EF5 Kid (enero a junio de 2023). Solucionario oficial: solucionario EF5(3) (1).xlsx. Saldos iniciales: hoja esf incrustada en el enunciado."""
from lib import *
E = 'Kid S.A.C.'
d = {}
R2 = lambda x: round(x + 1e-9, 2)
ini_a = [('Efectivo', 286600), ('Cuentas por cobrar comerciales', 106000), ('Estimación para cuentas de cobranza dudosa', -18600), ('Mercadería', 20000), ('Alquiler pagado por adelantado', 26000),
         ('Inversiones en valores de largo plazo', 166000), ('Muebles y enseres', 20000), ('Depreciación acumulada de muebles y enseres', -5000), ('Maquinarias y equipos', 24000), ('Depreciación acumulada de maquinarias y equipos', -10000)]
ini_p = [('Tributos por pagar', 30532.5, 'c-pas'), ('Cuentas por pagar comerciales', 155500, 'c-pas'), ('Sueldos por pagar', 20000, 'c-pas'), ('Otras cuentas por pagar', 46000, 'c-pas'),
         ('Anticipos de clientes (venta diferida)', 60000, 'c-pas'), ('Capital social', 174000, 'c-pn'), ('Reserva legal', 31296.75, 'c-pn'), ('Resultados acumulados', 97670.75, 'c-pn')]
assert sum(v for _, v in ini_a) == sum(v for _, v, _ in ini_p) == 615000
vb, reb, dppc = 600000, 15000, 8900; vn = vb - reb - dppc
comp, fle, rcomp, dppo, don_r, don_o, robo, iff = 180000, 5000, 1800, 2000, 3500, 1000, 12500, 23200
cv = 20000 + comp + fle - rcomp - dppo + don_r - don_o - robo - iff
sue, alq, dv, dm, dq = 30000, 18000, 30000 * 0.10 * 2 / 12, (20000 - 5000) * 0.20 / 2, (24000 - 4000) * 0.25 / 2
cxc_f = 18600 + 60000; est_f = 0.25 * cxc_f; inc = est_f - 18600
g_cp, g_lp, divr, robo_ef = 6250, 39600, 14000, 500
oper = -sue - alq - dv - dm - dq - inc - robo - robo_ef - don_o + don_r + g_cp + g_lp + divr
ub = vn - cv; uo = ub + oper; inte = 2000 * 6; uai = uo - inte; ir = R2(uai * 0.295); un = R2(uai - ir)
cap1 = 174000 + 50000 + 32500; tope = 0.2 * cap1; rl = R2(min(0.1 * un, tope - 31296.75))
ra1 = R2(97670.75 - 22000 - 50000 + un - rl); pn = R2(cap1 + 31296.75 + rl + ra1)
cuota = R2(700000 / 60); pag_p = R2(5 * 700000 / 60); cp = R2(12 * 700000 / 60); lp = R2(700000 - pag_p - cp)
cob = 87400 + 500000 - reb - dppc; prov = 155500 + 162000 - rcomp + fle - dppo
op = [('Cobro a clientes (87 400 de 2022 + 500 000 − rebajas − pronto pago)', cob), ('Pago a proveedores (deuda de 2022, compras y fletes)', -prov), ('Pago de tributos de 2022', -30532.5),
      ('Pago de sueldos (20 000 de 2022 + 28 710)', -48710), ('Pago de otras cuentas por pagar de 2022', -46000), ('Robo de dinero', -robo_ef)]
inv = [('Compra del vehículo', -30000), ('Compra de acciones para especular', -25000), ('Venta de la mitad de esas acciones', 18750), ('Venta de inversiones de largo plazo', 105600), ('Dividendos cobrados', divr)]
fin = [('Préstamo recibido', 700000), ('Pago de 5 cuotas del préstamo', -pag_p), ('Pago de intereses (5 meses)', -10000), ('Pago de dividendos', -22000), ('Aporte de capital en efectivo', 32500)]
so, si, sf = [R2(sum(v for _, v in L)) for L in (op, inv, fin)]; ef = R2(286600 + so + si + sf)
ac = [('Efectivo', ef), ('Inversiones en valores de corto plazo', 12500), ('Cuentas por cobrar comerciales', cxc_f), ('Estimación para cuentas de cobranza dudosa', -est_f), ('Mercadería', iff), ('Alquiler pagado por adelantado', 26000 - alq)]
anc = [('Inversiones en valores de largo plazo', 166000 - 66000), ('Muebles y enseres', 20000), ('Depreciación acumulada de muebles y enseres', -(5000 + dm)), ('Vehículo', 30000), ('Depreciación acumulada del vehículo', -dv),
       ('Maquinarias y equipos', 24000), ('Depreciación acumulada de maquinarias y equipos', -(10000 + dq))]
pc = [('Tributos por pagar (impuesto a la renta)', ir), ('Cuentas por pagar comerciales', 18000), ('Sueldos por pagar', 1290), ('Intereses por pagar', 2000), ('Anticipos de clientes (venta diferida)', 20000), ('Préstamo bancario (corto plazo: 12 cuotas)', cp)]
pnc = [('Préstamo bancario (largo plazo)', lp)]
tac, tanc, tpc, tpnc = [R2(sum(v for _, v in L)) for L in (ac, anc, pc, pnc)]; ta = R2(tac + tanc); tp = R2(tpc + tpnc)
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
d.update(locals())
d['ini'] = table([('grp', 'Activo')] + [('i', a, v, 'c-act') for a, v in ini_a] + [('tot', 'Total activo', 615000, 'ta'), ('grp', 'Pasivo y patrimonio')] + [('i', a, v, c) for a, v, c in ini_p] +
    [('tot', 'Total pasivo y patrimonio', 615000, 'tpp')], E, 'Saldos', 'al 1 de enero de 2023 · en soles', check='ta=tpp')
d['er'] = table([('i', 'Ventas brutas', vb, 'c-ing'), ('i', 'Rebajas sobre ventas', -reb, 'c-ing'), ('i', 'Descuentos por pronto pago concedidos', -dppc, 'c-ing'), ('sub', 'Ventas netas', vn), ('grp', 'Costo de ventas'),
    ('i', 'Inventario inicial', 20000, 'c-ccv'), ('i', 'Compras', comp, 'c-ccv'), ('i', 'Fletes y seguros sobre compras', fle, 'c-ccv'), ('i', 'Rebajas sobre compras', -rcomp, 'c-ccv'), ('i', 'Descuentos por pronto pago obtenidos', -dppo, 'c-ccv'),
    ('i', 'Mercadería recibida en donación', don_r, 'c-ccv'), ('i', 'Mercadería donada', -don_o, 'c-ccv'), ('i', 'Mercadería robada', -robo, 'c-ccv'), ('i', 'Inventario final', -iff, 'c-ccv'), ('sub', 'Costo de ventas', -cv),
    ('sub', 'Utilidad bruta', ub), ('grp', 'Gastos e ingresos de operación'), ('i', 'Sueldos (5 000 × 6)', -sue, 'c-gas'), ('i', 'Alquiler (3 000 × 6)', -alq, 'c-gas'), ('i', 'Depreciación del vehículo (mayo y junio)', -dv, 'c-gas'),
    ('i', 'Depreciación de muebles y enseres', -dm, 'c-gas'), ('i', 'Depreciación de maquinarias y equipos', -dq, 'c-gas'), ('i', 'Incobrables (19 650 − 18 600)', -inc, 'c-gas'), ('i', 'Pérdida por robo de mercadería', -robo, 'c-gas'),
    ('i', 'Pérdida por robo de dinero', -robo_ef, 'c-gas'), ('i', 'Donación otorgada', -don_o, 'c-gas'), ('i', 'Ingreso por donación recibida', don_r, 'c-ing'), ('i', 'Ganancia en venta de acciones de corto plazo', g_cp, 'c-ing'),
    ('i', 'Ganancia en venta de inversiones de largo plazo', g_lp, 'c-ing'), ('i', 'Dividendos recibidos', divr, 'c-ing'), ('sub', 'Total gastos e ingresos de operación', oper), ('sub', 'Utilidad operativa', uo),
    ('grp', 'Partidas financieras'), ('i', 'Gastos por intereses (2 000 × 6)', -inte, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)],
    E, 'Estado de resultados', 'del 1 de enero al 30 de junio de 2023 · en soles')
d['ecpn'], _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2023', [174000, 31296.75, 97670.75]),
    ('Dividendos declarados y pagados (15 de marzo)', [None, None, -22000]), ('Capitalización de utilidades (30 de marzo)', [50000, None, -50000]), ('Aporte de capital en efectivo', [32500, None, None]),
    ('Utilidad neta del semestre', [None, None, un]), ('Reserva legal (hasta el tope)', [None, rl, -rl])], E, 'del 1 de enero al 30 de junio de 2023 · en soles', check_total=pn)
d['efe'] = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Efectivo neto de las actividades de operación', so), ('grp', 'Actividades de inversión')] + [('i', a, v) for a, v in inv] +
    [('sub', 'Efectivo neto de las actividades de inversión', si), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Efectivo neto de las actividades de financiamiento', sf),
    ('sub', 'Aumento neto del efectivo', R2(so + si + sf)), ('i', 'Saldo de efectivo al 1 de enero de 2023', 286600), ('tot', 'Saldo de efectivo al 30 de junio de 2023', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')],
    E, 'Estado de flujo de efectivo', 'del 1 de enero al 30 de junio de 2023 · en soles', check='eff=efesf')
d['esf'] = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + [('i', a, v, 'c-act') for a, v in anc] +
    [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc), ('grp', 'Pasivo no corriente')] +
    [('i', a, v, 'c-pas') for a, v in pnc] + [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', R2(31296.75 + rl), 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'),
    ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', R2(tp + pn), 'tpp')], E, 'Estado de situación financiera', 'al 30 de junio de 2023 · en soles', check='ta=tpp')
if __name__ == '__main__':
    for k in ['vn','cv','ub','oper','uo','uai','ir','un','rl','tope','ra1','pn','cob','prov','so','si','sf','ef','tac','tanc','ta','tpc','tp','cp','lp','inc','dv']: print(k, d[k])
