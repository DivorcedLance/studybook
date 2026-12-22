from common import *
from lib import table, ecpn, f, r
E = 'Móvil Plus S.A.C.'
vb = 2000 * 400; dev = 50 * 400; vn = vb - dev; cxc = 0.2 * vn; cob = vn - cxc
comp, fle = 500000, 10000; cxp = 0.1 * comp; iff = 1000 * 230; cv = 200000 + comp + fle - iff; ub = vn - cv
seg = 24000 * 4 / 12; sue = 20000 * 6; dep = 120000 / 10 / 2; gop = seg + sue + dep; uo = ub - gop
cuota = 200000 / 8; i1 = 0.03 * 200000; i2 = 0.03 * (200000 - cuota); inte = i1 + i2; uai = uo - inte; ir = r(uai * 0.295); un = uai - ir
rl = min(r(0.1 * un), 0.2 * 300000 - 56000); est = r(0.05 * un); ra = 102000 + un - rl - est - 30000; pn = 300000 + 56000 + rl + est + ra
op = [('Cobro a clientes', cob), ('Pago a proveedores', -(comp - cxp)), ('Pago de fletes', -fle), ('Pago del seguro anual', -24000), ('Pago de sueldos', -sue)]
fin = [('Préstamo recibido', 200000), ('Pago de 2 cuotas', -2 * cuota), ('Pago de intereses', -inte)]
so, sf = sum(v for _, v in op), sum(v for _, v in fin); ef = 150000 + so + sf
ac = [('Efectivo', ef), ('Cuentas por cobrar comerciales', cxc), ('Mercadería', iff), ('Seguro pagado por adelantado', 24000 - seg)]
anc = [('Equipo', 120000), ('Depreciación acumulada', -(12000 + dep))]
pc = [('Cuentas por pagar comerciales', cxp), ('Impuesto a la renta por pagar', ir), ('Dividendos por pagar', 30000), ('Préstamo bancario (corto plazo: 4 cuotas)', 4 * cuota)]
pnc = [('Préstamo bancario (largo plazo: 2 cuotas)', 2 * cuota)]
tac, tanc, tpc, tpnc = [sum(v for _, v in L) for L in (ac, anc, pc, pnc)]; ta = tac + tanc; tp = tpc + tpnc
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
er = table([('i', 'Ventas brutas (2 000 × 400)', vb, 'c-ing'), ('i', 'Devoluciones (50 × 400)', -dev, 'c-ing'), ('sub', 'Ventas netas', vn), ('grp', 'Costo de ventas'), ('i', 'Inventario inicial', 200000, 'c-ccv'),
    ('i', 'Compras', comp, 'c-ccv'), ('i', 'Fletes sobre compras', fle, 'c-ccv'), ('i', 'Inventario final (1 000 × 230)', -iff, 'c-ccv'), ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub),
    ('grp', 'Gastos de operación'), ('i', 'Sueldos (6 meses)', -sue, 'c-gas'), ('i', 'Seguro (marzo a junio)', -seg, 'c-gas'), ('i', 'Depreciación del equipo (medio año)', -dep, 'c-gas'), ('sub', 'Utilidad operativa', uo),
    ('i', 'Gastos por intereses (6 000 + 5 250)', -inte, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)],
    E, 'Estado de resultados', 'del 1 de enero al 30 de junio de 2026 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Reserva estatutaria', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2026', [300000, 56000, None, 102000]),
    ('Utilidad neta', [None, None, None, un]), ('Reserva legal (hasta el tope)', [None, rl, None, -rl]), ('Reserva estatutaria (5 %)', [None, None, est, -est]), ('Dividendos declarados', [None, None, None, -30000])],
    E, 'del 1 de enero al 30 de junio de 2026 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('grp', 'Actividades de inversión'), ('i', 'Sin movimientos', 0), ('sub', 'Inversión', 0),
    ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Financiamiento', sf), ('sub', 'Aumento neto del efectivo', so + sf), ('i', 'Saldo inicial', 150000),
    ('tot', 'Saldo final', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'del 1 de enero al 30 de junio de 2026 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + [('i', a, v, 'c-act') for a, v in anc] +
    [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo corriente', tpc),
    ('grp', 'Pasivo no corriente')] + [('i', a, v, 'c-pas') for a, v in pnc] + [('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', 300000, 'c-pn'), ('i', 'Reserva legal', 56000 + rl, 'c-pn'),
    ('i', 'Reserva estatutaria', est, 'c-pn'), ('i', 'Resultados acumulados', ra, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')],
    E, 'Estado de situación financiera', 'al 30 de junio de 2026 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int3-1">
    <div class="ej-head"><span class="num">3.1</span><h3>Móvil Plus: un semestre con préstamo trimestral y reservas</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-ajustes t-er-reserva" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int3">Parecido al ejercicio 3 ↑</button></span></div>
    <div class="enun">
      <p>Móvil Plus S.A.C. vende celulares. Saldos al 31/12/2025: efectivo S/&nbsp;150&nbsp;000, mercadería S/&nbsp;200&nbsp;000, equipo S/&nbsp;120&nbsp;000 (comprado el 01/01/2025, vida útil 10 años), depreciación acumulada (S/&nbsp;12&nbsp;000), capital S/&nbsp;300&nbsp;000, reserva legal S/&nbsp;56&nbsp;000 y resultados acumulados S/&nbsp;102&nbsp;000. Del 1 de enero al 30 de junio de 2026:</p>
      <ol>
        <li>Vendió 2&nbsp;000 celulares a S/&nbsp;400; le devolvieron 50. Al cierre, el 20&nbsp;% de las ventas netas está pendiente de cobro.</li>
        <li>Compró mercadería por S/&nbsp;500&nbsp;000 y pagó fletes por S/&nbsp;10&nbsp;000; al cierre debe a proveedores el 10&nbsp;% de las compras. Inventario final: 1&nbsp;000 celulares a S/&nbsp;230.</li>
        <li>El 01/03 pagó un seguro anual de S/&nbsp;24&nbsp;000. Sueldos: S/&nbsp;20&nbsp;000 al mes, pagados a fin de mes.</li>
        <li>El 01/01 recibió un préstamo de S/&nbsp;200&nbsp;000 a pagar en 2 años con cuotas trimestrales iguales; interés trimestral de 3&nbsp;% sobre la deuda, pagado con cada cuota.</li>
        <li>Se acordó una reserva estatutaria de 5&nbsp;% de la utilidad neta y dividendos por S/&nbsp;30&nbsp;000 que se pagarán en agosto.</li>
      </ol>
      <p>Impuesto a la renta 29.5&nbsp;%; trabaje con enteros. Elabore los cuatro estados del semestre.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Lo devengado en el semestre</p>
      <ul>
        <li>Ventas netas: 800 000 − 20 000 = 780 000; por cobrar 156 000; cobrado 624 000.</li>
        <li>Costo de ventas: 200 000 + 500 000 + 10 000 − 230 000 = 480 000. A proveedores se pagó 450 000.</li>
        <li>Seguro: 2 000 al mes × 4 meses (marzo a junio) = 8 000; quedan 16 000 por adelantado.</li>
        <li>Depreciación: 120 000 ÷ 10 ÷ 2 = 6 000.</li>
        <li>Préstamo: 8 cuotas de 25 000. Interés del 1.er trimestre: 3 % × 200 000 = 6 000; del 2.º: 3 % × 175 000 = 5 250. Quedan 6 cuotas: 4 en los próximos 12 meses (100 000, corto plazo) y 2 después (50 000, largo plazo).</li>
      </ul>
      <p class="paso">Paso 2 · ER</p>
      @@ER@@
      <p class="paso">Paso 3 · Reservas y ECPN</p>
      <p>Tope de la reserva legal: 20 % × 300 000 = 60 000; ya hay 56 000, así que solo se agregan <b>4 000</b> (aunque el 10 % daría 10 910). Reserva estatutaria: 5 % × 109 099 = 5 454.95 ≈ 5 455.</p>
      @@EC@@
      <p class="paso">Paso 4 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 5 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;109&nbsp;099; reserva legal +4&nbsp;000 (llega a 60&nbsp;000); reserva estatutaria 5&nbsp;455; patrimonio S/&nbsp;537&nbsp;099; efectivo final S/&nbsp;308&nbsp;750; total activo S/&nbsp;812&nbsp;750.</div>
  </article>'''
ART = fill(A, D=DIF[3], ER=er, EC=ec, EFE=efe, ESF=esf)
print(vn, cv, ub, gop, uo, inte, uai, ir, un, rl, est, ra, pn, so, sf, ef, ta, tp)
