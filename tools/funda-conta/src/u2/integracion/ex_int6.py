from common import *
from lib import table, ecpn, f, r
E = 'Rueda Nueva S.A.C.'
vn = 300000 - 5000; cv = 40000 + 120000 - 45000; ub = vn - cv; uo = ub - 24000 - 5000; ir = r(0.30 * uo); un = uo - ir
rl, dvd = r(0.1 * un), r(0.2 * un); ra = un - rl - dvd; pn = 540000 + rl + ra
op = [('Cobro de ventas (300 000 − 30 000)', 270000), ('Devolución de dinero a clientes', -5000), ('Anticipo recibido de un cliente', 15000), ('Anticipo entregado al proveedor', -20000),
      ('Pago de compras', -80000), ('Pago de sueldos (julio a noviembre)', -20000), ('Entrega a rendir al gerente', -6000), ('Devolución del sobrante por el gerente', 1000)]
so = sum(v for _, v in op); ef = 540000 - 40000 + so
ta = ef + 30000 + 45000; tp = ir + 20000 + 4000 + dvd + 15000
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
er = table([('i', 'Ventas', 300000, 'c-ing'), ('i', 'Devoluciones sobre ventas', -5000, 'c-ing'), ('sub', 'Ventas netas', vn), ('i', 'Costo de ventas (40 000 + 120 000 − 45 000)', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub),
    ('i', 'Sueldos (4 000 × 6)', -24000, 'c-gas'), ('i', 'Viáticos sustentados', -5000, 'c-gas'), ('sub', 'Utilidad operativa', uo), ('i', 'Impuesto a la renta (30 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)],
    E, 'Estado de resultados', 'del 1 de julio al 31 de diciembre de 2026 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Constitución (1 de julio)', [540000, None, None]), ('Utilidad neta', [None, None, un]),
    ('Reserva legal (10 %)', [None, rl, -rl]), ('Dividendos declarados (20 %)', [None, None, -dvd])], E, 'del 1 de julio al 31 de diciembre de 2026 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('sub', 'Aumento neto del efectivo', so), ('i', 'Efectivo aportado al 1 de julio', 500000),
    ('tot', 'Saldo final', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'del 1 de julio al 31 de diciembre de 2026 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo'), ('i', 'Efectivo', ef, 'c-act'), ('i', 'Cuentas por cobrar comerciales', 30000, 'c-act'), ('i', 'Mercadería', 45000, 'c-act'), ('i', 'Anticipo a proveedores (ya usado)', 0, 'c-act'),
    ('i', 'Entregas a rendir cuenta (ya rendidas)', 0, 'c-act'), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo'), ('i', 'Impuesto a la renta por pagar', ir, 'c-pas'), ('i', 'Cuentas por pagar comerciales', 20000, 'c-pas'),
    ('i', 'Sueldos por pagar (diciembre)', 4000, 'c-pas'), ('i', 'Dividendos por pagar', dvd, 'c-pas'), ('i', 'Anticipos de clientes', 15000, 'c-pas'), ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'),
    ('i', 'Capital social', 540000, 'c-pn'), ('i', 'Reserva legal', rl, 'c-pn'), ('i', 'Resultados acumulados', ra, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')],
    E, 'Estado de situación financiera', 'al 31 de diciembre de 2026 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int6-1">
    <div class="ej-head"><span class="num">6.1</span><h3>Rueda Nueva: empresa nueva con anticipos y entregas a rendir</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-ajustes" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int6">Parecido al ejercicio 6 ↑</button></span></div>
    <div class="enun"><p>Rueda Nueva S.A.C. se constituye el 1 de julio de 2026 con S/&nbsp;500&nbsp;000 en efectivo y S/&nbsp;40&nbsp;000 en mercadería. De julio a diciembre: entrega S/&nbsp;20&nbsp;000 a un proveedor para una futura compra; compra mercadería por S/&nbsp;120&nbsp;000, usa todo el anticipo, paga S/&nbsp;80&nbsp;000 y queda debiendo el resto; vende S/&nbsp;300&nbsp;000 y quedan S/&nbsp;30&nbsp;000 por cobrar; clientes devuelven mercadería por S/&nbsp;5&nbsp;000 y se les devuelve el dinero; entrega S/&nbsp;6&nbsp;000 a un gerente para un viaje, quien sustenta S/&nbsp;5&nbsp;000 y devuelve S/&nbsp;1&nbsp;000; en diciembre un cliente paga S/&nbsp;15&nbsp;000 para una venta futura. Sueldos: S/&nbsp;4&nbsp;000 al mes; el de diciembre está pendiente. Inventario final S/&nbsp;45&nbsp;000. Impuesto a la renta 30&nbsp;%; reserva legal 10&nbsp;%; dividendos declarados: 20&nbsp;% de la utilidad neta, a pagar en 2027. Elabore los cuatro estados.</p></div>
    <div class="sol">
      <p class="paso">Paso 1 · Clasificar lo nuevo</p>
      <ul><li>El anticipo al proveedor es un <span class="c-act">activo</span> hasta que llega la mercadería; aquí se usa todo en la compra.</li><li>La entrega a rendir es un <span class="c-act">activo</span> hasta que el gerente rinde cuentas: 5 000 pasan a gasto de viáticos y 1 000 vuelven a caja.</li><li>El cobro para una venta futura es un <span class="c-pas">pasivo</span> (anticipo de clientes), no un ingreso.</li></ul>
      <p class="paso">Paso 2 · ER</p>
      @@ER@@
      <p class="paso">Paso 3 · ECPN</p>
      @@EC@@
      <p class="paso">Paso 4 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 5 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;105&nbsp;700; patrimonio S/&nbsp;624&nbsp;560; efectivo final S/&nbsp;655&nbsp;000; total activo S/&nbsp;730&nbsp;000.</div>
  </article>'''
ART = fill(A, D=DIF[2], ER=er, EC=ec, EFE=efe, ESF=esf)
print(un, rl, dvd, ra, pn, so, ef, ta)
