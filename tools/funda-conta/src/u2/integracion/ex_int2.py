from common import *
from lib import table, ecpn, f, r
E = 'Textos Andinos S.A.'
vn, cv = 900000, 600000; ub = vn - cv; gop = 120000 + 60000 + 40000; uv = 10000; uo = ub - gop + uv; gf = 6000; uai = uo - gf; ir = r(uai * 0.30); un = uai - ir
cap1 = 300000 + 40000 + 50000; rl = r(0.1 * un); assert 10000 + rl <= 0.2 * cap1; ra = 90000 + un - rl - 50000 - 25000; pn = cap1 + 10000 + rl + ra
trib = 15000 - 15000 + ir; div = 60000 - 52000
op = [('Cobranza a clientes', 880000), ('Pago a proveedores', -610000), ('Pago de tributos', -15000), ('Pago de sueldos', -120000), ('Pago de otros gastos operativos', -52000)]
fin = [('Préstamo recibido', 30000), ('Pago de intereses', -6000), ('Pago de dividendos', -25000)]
so, sf = sum(v for _, v in op), sum(v for _, v in fin); ef1 = 47000; x = ef1 - 20000 - so - sf + 70000; si = x - 70000
pas = [('Tributos por pagar', trib), ('Cuentas por pagar comerciales', 60000), ('Cuentas por pagar diversas', div)]
tpc = sum(v for _, v in pas); tp = tpc + 30000
ta = 47000 + 70000 + 110000 + 450000 - 80000
assert abs(ta - tp - pn) < 0.01, (ta, tp + pn)
er = table([('i', 'Ventas netas', vn, 'c-ing'), ('i', 'Costo de ventas', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub), ('i', 'Sueldos', -120000, 'c-gas'), ('i', 'Otros gastos operativos', -60000, 'c-gas'),
    ('i', 'Depreciación (faltaba)', -40000, 'c-gas'), ('i', 'Utilidad en venta de vehículo', uv, 'c-ing'), ('sub', 'Utilidad operativa', uo), ('i', 'Gastos financieros (intereses)', -gf, 'c-gas'),
    ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (30 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'por el año 2025 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2025', [300000, 10000, 90000]), ('Aporte en activo fijo', [40000, None, None]),
    ('Capitalización de utilidades', [50000, None, -50000]), ('Utilidad neta', [None, None, un]), ('Reserva legal (10 %)', [None, rl, -rl]), ('Dividendos declarados y pagados', [None, None, -25000])], E, 'por el año 2025 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('grp', 'Actividades de inversión'), ('i', 'Compra de activo fijo', -70000),
    ('i', 'Venta del vehículo (por diferencia)', x), ('sub', 'Inversión', si), ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Financiamiento', sf),
    ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Saldo inicial', 20000), ('tot', 'Saldo final', 20000 + so + si + sf, 'eff'), ('hl', 'Efectivo según el ESF', ef1, 'efesf')], E, 'Estado de flujo de efectivo', 'por el año 2025 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo'), ('i', 'Efectivo', 47000, 'c-act'), ('i', 'Cuentas por cobrar comerciales', 70000, 'c-act'), ('i', 'Inventarios', 110000, 'c-act'), ('i', 'Propiedad, planta y equipo', 450000, 'c-act'),
    ('i', 'Depreciación acumulada', -80000, 'c-act'), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo')] + [('i', a, v, 'c-pas') for a, v in pas] + [('i', 'Préstamo bancario (largo plazo)', 30000, 'c-pas'),
    ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', 10000 + rl, 'c-pn'), ('i', 'Resultados acumulados', ra, 'c-pn'), ('sub', 'Total patrimonio', pn),
    ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 31 de diciembre de 2025 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int2-1">
    <div class="ej-head"><span class="num">2.1</span><h3>Textos Andinos: completar los estados</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-cuadre t-int-mapa" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int2">Parecido al ejercicio 2 ↑</button></span></div>
    <div class="enun">
      <p>Textos Andinos S.A. empezó 2025 con efectivo S/&nbsp;20&nbsp;000, tributos por pagar S/&nbsp;15&nbsp;000, capital S/&nbsp;300&nbsp;000, reserva legal S/&nbsp;10&nbsp;000 y resultados acumulados S/&nbsp;90&nbsp;000. Su ER preliminar muestra ventas netas S/&nbsp;900&nbsp;000, costo de ventas S/&nbsp;600&nbsp;000, gastos operativos registrados S/&nbsp;180&nbsp;000 (sueldos 120&nbsp;000 y otros 60&nbsp;000) y utilidad en venta de un vehículo S/&nbsp;10&nbsp;000. Falta registrar la depreciación del año, S/&nbsp;40&nbsp;000.</p>
      <p>En el año: se pagaron sueldos por S/&nbsp;120&nbsp;000 y otros gastos por S/&nbsp;52&nbsp;000; se cobraron S/&nbsp;880&nbsp;000 a clientes y se pagaron S/&nbsp;610&nbsp;000 a proveedores; se pagaron los tributos pendientes (S/&nbsp;15&nbsp;000); se capitalizaron utilidades por S/&nbsp;50&nbsp;000; un accionista aportó un activo fijo de S/&nbsp;40&nbsp;000; se declararon y pagaron dividendos por S/&nbsp;25&nbsp;000; se recibió un préstamo de largo plazo de S/&nbsp;30&nbsp;000 y se pagaron S/&nbsp;6&nbsp;000 de intereses; se compró al contado un activo fijo de S/&nbsp;70&nbsp;000 y se vendió el vehículo al contado. Impuesto a la renta 30&nbsp;%; reserva legal 10&nbsp;%.</p>
      <p>El ESF al 31/12/2025 muestra: efectivo 47&nbsp;000, cuentas por cobrar 70&nbsp;000, inventarios 110&nbsp;000, propiedad, planta y equipo 450&nbsp;000, depreciación acumulada (80&nbsp;000), cuentas por pagar comerciales 60&nbsp;000 y préstamo de largo plazo 30&nbsp;000; faltan tributos por pagar, cuentas por pagar diversas y el patrimonio. Complete el ER, el ECPN y el ESF, y elabore el EFE hallando cuánto se cobró por el vehículo.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Completar el ER</p>
      @@ER@@
      <p class="paso">Paso 2 · Reserva legal y ECPN</p>
      <p>Capital final: 300 000 + 40 000 + 50 000 = 390 000; tope 78 000. Reserva: 10 % × 58 800 = 5 880.</p>
      @@EC@@
      <p class="paso">Paso 3 · Completar el ESF</p>
      <p>Tributos por pagar = 15 000 − 15 000 + 25 200 = 25 200. Cuentas por pagar diversas = 60 000 − 52 000 = 8 000.</p>
      @@ESF@@
      <p class="paso">Paso 4 · EFE con el dato por diferencia</p>
      <div class="math">\[x=47\,000-20\,000-83\,000-(-1\,000)-(-70\,000)=\am{15\,000}\]</div>
      @@EFE@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;58&nbsp;800; tributos por pagar S/&nbsp;25&nbsp;200; diversas S/&nbsp;8&nbsp;000; capital 390&nbsp;000, reserva legal 15&nbsp;880, resultados acumulados 67&nbsp;920; cobro por el vehículo S/&nbsp;15&nbsp;000.</div>
  </article>'''
ART = fill(A, D=DIF[3], ER=er, EC=ec, EFE=efe, ESF=esf)
print(uo, uai, ir, un, rl, ra, pn, so, sf, x, ta, tp)
