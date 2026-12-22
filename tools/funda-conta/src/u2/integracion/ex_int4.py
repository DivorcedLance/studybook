from common import *
from lib import table, ecpn, f, r
E = 'Bici Norte S.A.C.'
vn = 300000; vcr = 0.4 * vn; cxc = 0.2 * vcr; cob = vn - cxc; inc = r(0.05 * cxc); com = 0.03 * vn; com_x = 1500
cv = 50000 + 160000 - 60000; ub = vn - cv; alq = 12000 / 2; sue = 48000; dep = 10000
gop = sue + com + inc + dep - alq; uo = ub - gop; ir = r(0.30 * uo); un = uo - ir
rl, est, capz, div = r(0.1 * un), r(0.05 * un), r(0.10 * un), 15000; cap1 = 120000 + capz; assert 10000 + rl <= 0.2 * cap1
ra1 = 40000 + un - rl - est - capz - div; pn = cap1 + 10000 + rl + est + ra1
op = [('Cobro a clientes', cob), ('Pago de compras al contado', -160000), ('Pago de sueldos', -sue), ('Pago de comisiones', -(com - com_x)), ('Cobro del alquiler por adelantado (2 años)', 12000)]
so = sum(v for _, v in op); ef = 40000 + so
ta = ef + cxc - inc + 60000 + 100000 - 30000; tp = ir + com_x + alq + div
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
er = table([('i', 'Ventas netas', vn, 'c-ing'), ('i', 'Costo de ventas (50 000 + 160 000 − 60 000)', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub), ('i', 'Sueldos', -sue, 'c-gas'), ('i', 'Comisiones (3 %)', -com, 'c-gas'),
    ('i', 'Incobrables (5 % de 24 000)', -inc, 'c-gas'), ('i', 'Depreciación del equipo', -dep, 'c-gas'), ('i', 'Ingreso por alquiler (1 de 2 años)', alq, 'c-ing'), ('sub', 'Utilidad operativa', uo),
    ('i', 'Impuesto a la renta (30 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'por el año 2025 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Reserva estatutaria', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2025', [120000, 10000, None, 40000]),
    ('Utilidad neta', [None, None, None, un]), ('Reserva legal (10 %)', [None, rl, None, -rl]), ('Reserva estatutaria (5 %)', [None, None, est, -est]), ('Capitalización (10 %)', [capz, None, None, -capz]),
    ('Dividendos declarados', [None, None, None, -div])], E, 'por el año 2025 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('i', 'Inversión y financiamiento: sin movimientos', 0), ('sub', 'Aumento neto del efectivo', so),
    ('i', 'Saldo inicial', 40000), ('tot', 'Saldo final', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'por el año 2025 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo'), ('i', 'Efectivo', ef, 'c-act'), ('i', 'Cuentas por cobrar comerciales', cxc, 'c-act'), ('i', 'Estimación para incobrables', -inc, 'c-act'), ('i', 'Mercadería', 60000, 'c-act'),
    ('i', 'Equipo', 100000, 'c-act'), ('i', 'Depreciación acumulada', -30000, 'c-act'), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente'), ('i', 'Impuesto a la renta por pagar', ir, 'c-pas'),
    ('i', 'Comisiones por pagar', com_x, 'c-pas'), ('i', 'Alquiler cobrado por adelantado', alq, 'c-pas'), ('i', 'Dividendos por pagar', div, 'c-pas'), ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'),
    ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', 10000 + rl, 'c-pn'), ('i', 'Reserva estatutaria', est, 'c-pn'), ('i', 'Resultados acumulados', ra1, 'c-pn'), ('sub', 'Total patrimonio', pn),
    ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 31 de diciembre de 2025 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int4-1">
    <div class="ej-head"><span class="num">4.1</span><h3>Bici Norte: alquiler cobrado por adelantado, comisiones y capitalización</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-ajustes t-pn-aportes" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int4">Parecido al ejercicio 4 ↑</button></span></div>
    <div class="enun">
      <p>Bici Norte S.A.C. tiene al 31/12/2024: efectivo S/&nbsp;40&nbsp;000, mercadería S/&nbsp;50&nbsp;000, equipo S/&nbsp;100&nbsp;000 con depreciación acumulada (S/&nbsp;20&nbsp;000), capital S/&nbsp;120&nbsp;000, reserva legal S/&nbsp;10&nbsp;000 y resultados acumulados S/&nbsp;40&nbsp;000. En 2025: vendió S/&nbsp;300&nbsp;000 (60&nbsp;% al contado y 40&nbsp;% al crédito) y al cierre no ha cobrado el 20&nbsp;% de las ventas al crédito; el gasto por incobrables es el 5&nbsp;% del saldo final de cuentas por cobrar; pagó comisiones de 3&nbsp;% de las ventas, salvo S/&nbsp;1&nbsp;500 pendientes; compró mercadería al contado por S/&nbsp;160&nbsp;000 y el inventario final fue S/&nbsp;60&nbsp;000; el 1 de enero cobró S/&nbsp;12&nbsp;000 por alquilar un ambiente durante 2 años; pagó sueldos por S/&nbsp;48&nbsp;000; el equipo se deprecia 10&nbsp;% anual. Impuesto a la renta 30&nbsp;%. Al cierre se acordó una reserva estatutaria de 5&nbsp;%, capitalizar el 10&nbsp;% de la utilidad neta y dividendos de S/&nbsp;15&nbsp;000 a pagar en 2026. Elabore los cuatro estados.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Lo que cambia respecto de un caso simple</p>
      <ul>
        <li>El alquiler <b>cobrado</b> por adelantado es lo contrario de un pago adelantado: entra todo el efectivo (12 000), pero solo un año es ingreso (6 000); el otro año es un <span class="c-pas">pasivo</span> (la empresa debe el uso del ambiente).</li>
        <li>Ventas al crédito: 40 % × 300 000 = 120 000; por cobrar 20 % = 24 000; cobrado 276 000. Incobrables: 5 % × 24 000 = 1 200 (gasto, sin salida de efectivo).</li>
        <li>Comisiones: 3 % × 300 000 = 9 000; pagadas 7 500.</li>
      </ul>
      <p class="paso">Paso 2 · ER</p>
      @@ER@@
      <p class="paso">Paso 3 · Reservas, capitalización y ECPN</p>
      <p>Con la utilidad neta 61 460: reserva legal 6 146; reserva estatutaria 3 073; capitalización 6 146 (pasa de resultados acumulados a capital). Tope de la reserva legal: 20 % × 126 146 = 25 229, no se pasa.</p>
      @@EC@@
      <p class="paso">Paso 4 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 5 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;61&nbsp;460; patrimonio S/&nbsp;216&nbsp;460; efectivo final S/&nbsp;112&nbsp;500; total activo = pasivo + patrimonio = S/&nbsp;265&nbsp;300.</div>
  </article>'''
ART = fill(A, D=DIF[3], ER=er, EC=ec, EFE=efe, ESF=esf)
print(un, rl, est, capz, ra1, pn, ef, ta, tp)
