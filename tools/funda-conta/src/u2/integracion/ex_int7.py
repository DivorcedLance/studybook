from common import *
from lib import table, ecpn, f, r
E = 'Jardín Sur S.A.C.'
vn = 150000 - 1000; cv = 30000 + 70000 - 500 - 35000; ub = vn - cv; uo = ub - 2000 - 12000; uai = uo - 600; ir = r(0.295 * uai); un = uai - ir
rl, capz, dvd = r(0.1 * un), r(0.2 * un), r(0.1 * un); cap1 = 60000 + capz; assert rl <= 0.2 * cap1
ra = 15000 + un - rl - capz - dvd; pn = cap1 + rl + ra
op = [('Cobro de cuentas por cobrar de 2025 (20 000 − 1 000)', 19000), ('Cobro de ventas al contado', 150000), ('Pago a proveedores de 2025 (15 000 − 500)', -14500), ('Pago de compras al contado', -70000),
      ('Pago del alquiler por adelantado (2 años)', -12000), ('Pago de sueldos', -12000)]
fin = [('Préstamo recibido', 36000), ('Pago de 2 cuotas (mayo y junio)', -3000), ('Pago de intereses (abril y mayo)', -400), ('Pago de dividendos', -dvd)]
so, sf = sum(v for _, v in op), sum(v for _, v in fin); ef = 40000 + so + sf
ta = ef + 35000 + 6000 + 4000; tp = ir + 200 + 18000 + 15000
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
er = table([('i', 'Ventas brutas', 150000, 'c-ing'), ('i', 'Descuento por pronto pago concedido', -1000, 'c-ing'), ('sub', 'Ventas netas', vn), ('grp', 'Costo de ventas'), ('i', 'Inventario inicial', 30000, 'c-ccv'),
    ('i', 'Compras', 70000, 'c-ccv'), ('i', 'Descuento por pronto pago obtenido', -500, 'c-ccv'), ('i', 'Inventario final', -35000, 'c-ccv'), ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub),
    ('i', 'Alquiler (marzo a junio)', -2000, 'c-gas'), ('i', 'Sueldos', -12000, 'c-gas'), ('sub', 'Utilidad operativa', uo), ('i', 'Gastos por intereses (abril a junio)', -600, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai),
    ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'del 1 de enero al 30 de junio de 2026 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2026', [60000, None, 15000]), ('Utilidad neta', [None, None, un]),
    ('Reserva legal (10 %)', [None, rl, -rl]), ('Capitalización (20 %)', [capz, None, -capz]), ('Dividendos declarados y pagados (10 %)', [None, None, -dvd])], E, 'del 1 de enero al 30 de junio de 2026 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Financiamiento', sf),
    ('sub', 'Aumento neto del efectivo', so + sf), ('i', 'Saldo inicial', 40000), ('tot', 'Saldo final', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'del 1 de enero al 30 de junio de 2026 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo'), ('i', 'Efectivo', ef, 'c-act'), ('i', 'Mercadería', 35000, 'c-act'), ('i', 'Alquiler pagado por adelantado (corto plazo)', 6000, 'c-act'), ('i', 'Alquiler pagado por adelantado (largo plazo)', 4000, 'c-act'),
    ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo'), ('i', 'Impuesto a la renta por pagar', ir, 'c-pas'), ('i', 'Intereses por pagar', 200, 'c-pas'), ('i', 'Préstamo bancario (corto plazo: 12 cuotas)', 18000, 'c-pas'),
    ('i', 'Préstamo bancario (largo plazo)', 15000, 'c-pas'), ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', rl, 'c-pn'), ('i', 'Resultados acumulados', ra, 'c-pn'),
    ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 30 de junio de 2026 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int7-1">
    <div class="ej-head"><span class="num">7.1</span><h3>Jardín Sur: pronto pago, alquiler adelantado y préstamo mensual</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-ajustes t-er-ventas" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int7">Parecido al ejercicio 7 ↑</button></span></div>
    <div class="enun"><p>Jardín Sur S.A.C. tiene al 01/01/2026: efectivo S/&nbsp;40&nbsp;000, cuentas por cobrar S/&nbsp;20&nbsp;000, mercadería S/&nbsp;30&nbsp;000, cuentas por pagar S/&nbsp;15&nbsp;000, capital S/&nbsp;60&nbsp;000 y resultados acumulados S/&nbsp;15&nbsp;000. De enero a junio: en enero cobra todas las cuentas por cobrar con un descuento por pronto pago de S/&nbsp;1&nbsp;000; en febrero paga a los proveedores con un descuento por pronto pago de S/&nbsp;500; el 01/03 paga S/&nbsp;12&nbsp;000 por 2 años de alquiler; el 01/04 recibe un préstamo de S/&nbsp;36&nbsp;000 en 24 cuotas mensuales desde el 01/05, con interés de S/&nbsp;200 al mes que se paga con cada cuota; vende al contado S/&nbsp;150&nbsp;000 y compra al contado S/&nbsp;70&nbsp;000; paga sueldos por S/&nbsp;12&nbsp;000. Inventario final S/&nbsp;35&nbsp;000. Impuesto 29.5&nbsp;%; reserva legal 10&nbsp;%; se capitaliza el 20&nbsp;% de la utilidad neta y se reparte (y paga) el 10&nbsp;%. Elabore los cuatro estados (con enteros).</p></div>
    <div class="sol">
      <p class="paso">Paso 1 · Cálculos</p>
      <ul><li>Pronto pago concedido 1 000: resta de las ventas. Obtenido 500: resta del costo de ventas.</li><li>Alquiler: 12 000 ÷ 24 = 500 al mes; gasto de marzo a junio 2 000; quedan 6 000 (próximos 12 meses) y 4 000 (después).</li><li>Préstamo: cuota 36 000 ÷ 24 = 1 500; se pagaron las del 01/05 y 01/06 (3 000). Quedan 33 000: 12 cuotas (18 000) son corto plazo y 15 000 largo plazo.</li><li>Intereses: abril, mayo y junio = 600 de gasto; se pagaron dos con las cuotas (400) y queda 200 por pagar.</li></ul>
      <p class="paso">Paso 2 · ER</p>
      @@ER@@
      <p class="paso">Paso 3 · ECPN</p>
      <p>Con la utilidad neta @@UN@@: reserva legal @@RL@@, capitalización @@CZ@@ y dividendos @@DV@@. Tope: 20 % × @@C1@@ = @@TP@@; @@RL@@ no lo pasa.</p>
      @@EC@@
      <p class="paso">Paso 4 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 5 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;@@UN@@; patrimonio S/&nbsp;@@PN@@; efectivo final S/&nbsp;@@EF@@; total activo S/&nbsp;@@TA@@.</div>
  </article>'''
ART = fill(A, D=DIF[2], ER=er, EC=ec, EFE=efe, ESF=esf, UN=f(un), RL=f(rl), CZ=f(capz), DV=f(dvd), C1=f(cap1), TP=f(r(0.2*cap1)), PN=f(pn), EF=f(ef), TA=f(ta))
print(un, rl, capz, dvd, ra, pn, so, sf, ef, ta)
