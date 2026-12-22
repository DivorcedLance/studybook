from common import *
from lib import table, ecpn, f, r
E = 'Juguetes Lima S.A.C.'
vb, dppc = 200000, 2000; vn = vb - dppc; cxc_n = 30000; cob = 25000 + (vb - 15000 - cxc_n) - dppc
cv = 40000 + 90000 - 1000 - 50000; ub = vn - cv; est = 0.20 * (5000 + cxc_n); inc = est - 5000
uo = ub - 24000 - 3000 - inc + 3000; ir = r(uo * 0.295); un = uo - ir; rl = r(0.1 * un); assert 8000 + rl <= 20000
ra = 20000 + un - rl; pn = 100000 + 8000 + rl + ra
op = [('Cobro de las cuentas por cobrar no provisionadas', 25000), ('Cobro de ventas del semestre (200 000 − 15 000 − 30 000 − 2 000)', vb - 15000 - cxc_n - dppc), ('Pago de la deuda con proveedores', -20000),
      ('Pago de compras (90 000 − 1 000 de pronto pago)', -89000), ('Pago de sueldos', -24000)]
inv = [('Compra de acciones para especular', -10000), ('Venta de esas acciones', 13000)]
so, si = sum(v for _, v in op), sum(v for _, v in inv); ef = 50000 + so + si
ta = ef + 5000 + cxc_n - est + 50000 + 60000 - 15000; tp = ir
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
ini = table([('grp', 'Activo')] + [('i', a, v, 'c-act') for a, v in [('Efectivo', 50000), ('Cuentas por cobrar comerciales', 30000), ('Estimación de cobranza dudosa', -5000), ('Mercadería', 40000), ('Equipo', 60000), ('Depreciación acumulada', -12000)]] +
    [('tot', 'Total activo', 163000, 'ta'), ('grp', 'Pasivo y patrimonio')] + [('i', a, v, c) for a, v, c in [('Cuentas por pagar comerciales', 20000, 'c-pas'), ('Anticipos de clientes', 15000, 'c-pas'), ('Capital social', 100000, 'c-pn'), ('Reserva legal', 8000, 'c-pn'), ('Resultados acumulados', 20000, 'c-pn')]] +
    [('tot', 'Total pasivo y patrimonio', 163000, 'tpp')], E, 'Saldos', 'al 1 de enero de 2026 · en soles', check='ta=tpp')
er = table([('i', 'Ventas brutas', vb, 'c-ing'), ('i', 'Descuentos por pronto pago concedidos', -dppc, 'c-ing'), ('sub', 'Ventas netas', vn), ('i', 'Costo de ventas (40 000 + 90 000 − 1 000 − 50 000)', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub),
    ('i', 'Sueldos', -24000, 'c-gas'), ('i', 'Depreciación del equipo (medio año)', -3000, 'c-gas'), ('i', 'Incobrables (7 000 − 5 000)', -inc, 'c-gas'), ('i', 'Ganancia en venta de acciones', 3000, 'c-ing'), ('sub', 'Utilidad operativa', uo),
    ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'del 1 de enero al 30 de junio de 2026 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2026', [100000, 8000, 20000]), ('Utilidad neta', [None, None, un]), ('Reserva legal (10 %)', [None, rl, -rl])],
    E, 'del 1 de enero al 30 de junio de 2026 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('grp', 'Actividades de inversión')] + [('i', a, v) for a, v in inv] + [('sub', 'Inversión', si),
    ('sub', 'Aumento neto del efectivo', so + si), ('i', 'Saldo inicial', 50000), ('tot', 'Saldo final', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'del 1 de enero al 30 de junio de 2026 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo'), ('i', 'Efectivo', ef, 'c-act'), ('i', 'Cuentas por cobrar comerciales (5 000 dudosas + 30 000)', 5000 + cxc_n, 'c-act'), ('i', 'Estimación de cobranza dudosa', -est, 'c-act'), ('i', 'Mercadería', 50000, 'c-act'),
    ('i', 'Equipo', 60000, 'c-act'), ('i', 'Depreciación acumulada', -15000, 'c-act'), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo'), ('i', 'Impuesto a la renta por pagar', ir, 'c-pas'), ('i', 'Anticipos de clientes (ya usados)', 0, 'c-pas'),
    ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', 100000, 'c-pn'), ('i', 'Reserva legal', 8000 + rl, 'c-pn'), ('i', 'Resultados acumulados', ra, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')],
    E, 'Estado de situación financiera', 'al 30 de junio de 2026 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int5-1">
    <div class="ej-head"><span class="num">5.1</span><h3>Juguetes Lima: anticipo de clientes y cuentas provisionadas</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-ajustes t-er-ventas" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int5">Parecido al ejercicio 5 ↑</button></span></div>
    <div class="enun">
      @@INI@@
      <p>Del 1 de enero al 30 de junio de 2026: se cobran las cuentas por cobrar que no estaban provisionadas y se paga la deuda con proveedores. Las ventas fueron S/&nbsp;200&nbsp;000: S/&nbsp;15&nbsp;000 se cubrieron con el anticipo del cliente, S/&nbsp;30&nbsp;000 quedan por cobrar y el resto se cobró con un descuento por pronto pago de S/&nbsp;2&nbsp;000. Se compró mercadería al contado por S/&nbsp;90&nbsp;000 con un descuento por pronto pago de S/&nbsp;1&nbsp;000. Se compraron acciones para especular por S/&nbsp;10&nbsp;000 y se vendieron todas en S/&nbsp;13&nbsp;000. Sueldos: S/&nbsp;4&nbsp;000 al mes, pagados. El equipo se deprecia 10&nbsp;% anual. La estimación de cobranza dudosa debe ser el 20&nbsp;% del saldo final de cuentas por cobrar. Inventario final S/&nbsp;50&nbsp;000. Impuesto a la renta 29.5&nbsp;%; reserva legal 10&nbsp;%. Elabore los cuatro estados.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Lo particular</p>
      <ul>
        <li>De 30 000 por cobrar, 5 000 eran dudosos (provisionados): se cobran 25 000 y los 5 000 siguen en cuentas por cobrar.</li>
        <li>Anticipo: 15 000 de la venta no entran como efectivo; el pasivo «anticipos de clientes» queda en 0.</li>
        <li>Estimación final: 20 % × (5 000 + 30 000) = 7 000; ya había 5 000, así que el gasto del semestre es 2 000.</li>
        <li>Pronto pago: el concedido resta de las ventas brutas; el obtenido, en el costo de ventas.</li>
      </ul>
      <p class="paso">Paso 2 · ER</p>
      @@ER@@
      <p class="paso">Paso 3 · ECPN</p>
      <p>Reserva legal: 10 % × 65 565 = 6 556.5 ≈ 6 557; 8 000 + 6 557 = 14 557 no pasa el tope (20 000).</p>
      @@EC@@
      <p class="paso">Paso 4 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 5 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;65&nbsp;565; patrimonio S/&nbsp;193&nbsp;565; efectivo final S/&nbsp;98&nbsp;000; total activo S/&nbsp;221&nbsp;000.</div>
  </article>'''
ART = fill(A, D=DIF[3], INI=ini, ER=er, EC=ec, EFE=efe, ESF=esf)
print(vn, cv, uo, ir, un, rl, ra, pn, so, si, ef, ta)
