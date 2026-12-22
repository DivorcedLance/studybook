from common import *
from lib import table, ecpn, f, r
# T1 mapa
h1, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [
    ('Saldos al 1 de enero de 2025', [200000, 30000, 50000]), ('Utilidad neta del ejercicio', [None, None, 60000]), ('Reserva legal (10 %)', [None, 6000, -6000]),
    ('Dividendos declarados', [None, None, -20000])], 'Comercial Lima S.A.C.', 'por el año 2025 · en soles', check_total=320000)
# T2 orden: Librería Norte
E = 'Librería Norte S.A.C.'
vn, cv = 100000, 20000 + 60000 - 25000; ub = vn - cv; dep = 12000 / 5 / 2; gop = 18000 + dep; uo = ub - gop; inte = 20000 * 0.01 * 3; uai = uo - inte; ir = r(uai * 0.30); un = uai - ir
rl = r(un * 0.1); assert rl <= 0.2 * 40000; ra = 10000 + un - rl - 5000; pn = 40000 + rl + ra
so = 80000 - 60000 - 18000; si = -12000; sf = 20000 - 5000; ef = 30000 + so + si + sf
ta = ef + 20000 + 25000 + 12000 - dep; tp = inte + ir + 20000; assert abs(ta - tp - pn) < 0.01
er2 = table([('i', 'Ventas netas', vn, 'c-ing'), ('i', 'Costo de ventas (20 000 + 60 000 − 25 000)', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub), ('i', 'Sueldos', -18000, 'c-gas'),
    ('i', 'Depreciación del equipo (6 meses)', -dep, 'c-gas'), ('sub', 'Utilidad operativa', uo), ('i', 'Gastos por intereses (3 meses)', -inte, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai),
    ('i', 'Impuesto a la renta (30 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'por el año 2025 · en soles')
ec2, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2025', [40000, None, 10000]),
    ('Utilidad neta', [None, None, un]), ('Reserva legal (10 %)', [None, rl, -rl]), ('Dividendos declarados y pagados', [None, None, -5000])], E, 'por el año 2025 · en soles', check_total=pn)
efe2 = table([('grp', 'Actividades de operación'), ('i', 'Cobro de ventas al contado', 80000), ('i', 'Pago de compras al contado', -60000), ('i', 'Pago de sueldos', -18000), ('sub', 'Operación', so),
    ('grp', 'Actividades de inversión'), ('i', 'Compra de equipo', -12000), ('sub', 'Inversión', si), ('grp', 'Actividades de financiamiento'), ('i', 'Préstamo recibido', 20000),
    ('i', 'Pago de dividendos', -5000), ('sub', 'Financiamiento', sf), ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Saldo inicial', 30000), ('tot', 'Saldo final', ef, 'eff'),
    ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'por el año 2025 · en soles', check='eff=efesf')
esf2 = table([('grp', 'Activo'), ('i', 'Efectivo', ef, 'c-act'), ('i', 'Cuentas por cobrar comerciales', 20000, 'c-act'), ('i', 'Mercadería', 25000, 'c-act'), ('i', 'Equipo', 12000, 'c-act'),
    ('i', 'Depreciación acumulada', -dep, 'c-act'), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo'), ('i', 'Intereses por pagar', inte, 'c-pas'), ('i', 'Impuesto a la renta por pagar', ir, 'c-pas'),
    ('i', 'Préstamo bancario (largo plazo)', 20000, 'c-pas'), ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio'), ('i', 'Capital social', 40000, 'c-pn'), ('i', 'Reserva legal', rl, 'c-pn'),
    ('i', 'Resultados acumulados', ra, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tp + pn, 'tpp')], E, 'Estado de situación financiera', 'al 31 de diciembre de 2025 · en soles', check='ta=tpp')
# T4 cuadre
x = 41500 - 18000 - 35000 - (20000 - 8000 - 1500) + 50000
efe4 = table([('i', 'Efectivo neto de las actividades de operación', 35000), ('grp', 'Actividades de inversión'), ('i', 'Compra de maquinaria', -50000), ('i', 'Venta del vehículo (dato que falta)', x),
    ('sub', 'Inversión', x - 50000), ('grp', 'Actividades de financiamiento'), ('i', 'Préstamo recibido', 20000), ('i', 'Pago de dividendos', -8000), ('i', 'Pago de intereses', -1500), ('sub', 'Financiamiento', 10500),
    ('sub', 'Aumento neto del efectivo', 35000 + x - 50000 + 10500), ('i', 'Saldo inicial', 18000), ('tot', 'Saldo final', 18000 + 35000 + x - 50000 + 10500, 'eff'), ('hl', 'Efectivo según el ESF (dato)', 41500, 'efesf')],
    'Taller Ica S.A.C.', 'Estado de flujo de efectivo', 'por el año 2025 · en soles', check='eff=efesf')
D = DIF
A = r'''  <article class="ej ex ex-teo" id="ex-t-int-mapa">
    <div class="ej-head"><span class="num">T1</span><h3>De la utilidad neta al patrimonio del ESF</h3>@@D1@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-mapa" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="t-int-mapa">Ver la teoría ↑</button></span></div>
    <div class="enun">Comercial Lima S.A.C. empezó 2025 con capital S/&nbsp;200&nbsp;000, reserva legal S/&nbsp;30&nbsp;000 y resultados acumulados S/&nbsp;50&nbsp;000. Su estado de resultados de 2025 muestra una utilidad neta de S/&nbsp;60&nbsp;000. Se declararon dividendos por S/&nbsp;20&nbsp;000, de los que se pagaron S/&nbsp;12&nbsp;000 en diciembre. ¿Cuánto es el patrimonio al 31/12/2025 y dónde aparece cada dato?</div>
    <div class="sol">
      <p class="paso">Paso 1 · Reserva legal</p>
      <div class="math">\[10\%\times\ve{60\,000}=6\,000\qquad\text{tope}=20\%\times200\,000=40\,000;\ 30\,000+6\,000=36\,000\le40\,000\ \checkmark\]</div>
      <p class="paso">Paso 2 · ECPN</p>
      @@H1@@
      <p class="paso">Paso 3 · Dónde aparece cada dato</p>
      <ul><li>Utilidad neta 60 000: última línea del ER y fila del ECPN.</li><li>Reserva legal 6 000: solo en el ECPN (y su saldo, 36 000, en el ESF).</li><li>Dividendos 20 000: en el ECPN; los pagados (12 000) en el EFE, financiamiento; los no pagados (8 000) como <span class="c-pas">dividendos por pagar</span> en el ESF.</li><li>Patrimonio del ESF: 200 000 + 36 000 + 84 000 = 320 000.</li></ul>
    </div>
    <div class="resp"><b>Respuesta</b>Patrimonio S/&nbsp;320&nbsp;000 (capital 200&nbsp;000, reserva legal 36&nbsp;000, resultados acumulados 84&nbsp;000); dividendos por pagar S/&nbsp;8&nbsp;000.</div>
  </article>

  <article class="ej ex ex-teo" id="ex-t-int-orden">
    <div class="ej-head"><span class="num">T2</span><h3>Un caso integrado corto, en orden</h3>@@D2@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-orden" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="t-int-orden">Ver la teoría ↑</button></span></div>
    <div class="enun">Librería Norte S.A.C. tenía al 01/01/2025: efectivo S/&nbsp;30&nbsp;000, mercadería S/&nbsp;20&nbsp;000, capital S/&nbsp;40&nbsp;000 y resultados acumulados S/&nbsp;10&nbsp;000. En 2025: compró mercadería al contado por S/&nbsp;60&nbsp;000; vendió S/&nbsp;100&nbsp;000 (S/&nbsp;80&nbsp;000 al contado y S/&nbsp;20&nbsp;000 al crédito); el inventario final fue S/&nbsp;25&nbsp;000; pagó sueldos por S/&nbsp;18&nbsp;000; el 01/07 compró al contado un equipo de S/&nbsp;12&nbsp;000 (vida útil 5 años, sin valor de rescate); el 01/10 recibió un préstamo de S/&nbsp;20&nbsp;000 a pagar en 2027, con interés de 1&nbsp;% mensual que se paga al vencimiento; declaró y pagó dividendos por S/&nbsp;5&nbsp;000. Impuesto a la renta: 30&nbsp;%. Elabore los cuatro estados.</div>
    <div class="sol">
      <p class="paso">Paso 1 · Estado de resultados</p>
      <p>Depreciación: 12 000 ÷ 5 = 2 400 al año, por 6 meses = 1 200. Intereses: 20 000 × 1 % × 3 meses = 600 (devengados, no pagados).</p>
      @@ER2@@
      <p class="paso">Paso 2 · Reserva legal y ECPN</p>
      <p>Reserva legal: 10 % × 17 640 = 1 764 (tope 20 % × 40 000 = 8 000, no se pasa).</p>
      @@EC2@@
      <p class="paso">Paso 3 · Estado de flujo de efectivo</p>
      @@EFE2@@
      <p class="paso">Paso 4 · Estado de situación financiera y comprobación</p>
      @@ESF2@@
      <p>Lo que no se cobró (20 000) queda en cuentas por cobrar; lo que no se pagó (intereses e impuesto) queda en el pasivo.</p>
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;17&nbsp;640; patrimonio S/&nbsp;62&nbsp;640; efectivo final S/&nbsp;35&nbsp;000; total activo = pasivo + patrimonio = S/&nbsp;90&nbsp;800.</div>
  </article>

  <article class="ej ex ex-teo" id="ex-t-int-ajustes">
    <div class="ej-head"><span class="num">T3</span><h3>Cuatro datos repartidos en ER, EFE y ESF</h3>@@D2@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-ajustes" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="t-int-ajustes">Ver la teoría ↑</button></span></div>
    <div class="enun">Cierre al 31/12/2025. (a) El 01/04 se pagó un seguro anual de S/&nbsp;24&nbsp;000. (b) Los sueldos son S/&nbsp;5&nbsp;000 al mes y el de diciembre se paga en enero. (c) El 01/07 se recibió un préstamo de S/&nbsp;48&nbsp;000 en 24 cuotas mensuales iguales desde el 01/08. (d) El 01/04 se compró al contado un equipo de S/&nbsp;30&nbsp;000 con valor de rescate de 10&nbsp;% y vida útil de 6 años. ¿Qué va en cada estado?</div>
    <div class="sol">
      <p class="paso">Paso 1 · Cálculos</p>
      <ul><li>(a) Seguro: 24 000 ÷ 12 = 2 000 al mes; de abril a diciembre, 9 meses = 18 000.</li><li>(b) Sueldos: 5 000 × 12 = 60 000; pagados 11 meses = 55 000.</li><li>(c) Cuota: 48 000 ÷ 24 = 2 000; pagadas agosto a diciembre, 5 cuotas = 10 000; saldo 38 000: las 12 cuotas de 2026 (24 000) son corto plazo y el resto (14 000), largo plazo.</li><li>(d) Depreciación: (30 000 − 3 000) ÷ 6 = 4 500 al año; × 9/12 = 3 375.</li></ul>
      <p class="paso">Paso 2 · Tabla de trabajo</p>
      <div class="tbl"><table><thead><tr><th>Dato</th><th>ER</th><th>EFE</th><th>ESF al 31/12/2025</th></tr></thead><tbody>
        <tr><td>(a) Seguro</td><td>Gasto 18 000</td><td>Operación (24 000)</td><td><span class="c-act">Seguro pagado por adelantado</span> 6 000</td></tr>
        <tr><td>(b) Sueldos</td><td>Gasto 60 000</td><td>Operación (55 000)</td><td><span class="c-pas">Sueldos por pagar</span> 5 000</td></tr>
        <tr><td>(c) Préstamo</td><td>— (los intereses irían aparte)</td><td>Financiamiento +48 000 y (10 000)</td><td><span class="c-pas">Préstamo</span>: corto plazo 24 000, largo plazo 14 000</td></tr>
        <tr><td>(d) Equipo</td><td>Depreciación 3 375</td><td>Inversión (30 000)</td><td><span class="c-act">Equipo</span> 30 000 y depreciación acumulada (3 375)</td></tr>
      </tbody></table></div>
    </div>
    <div class="resp"><b>Respuesta</b>ER: gastos 18&nbsp;000 + 60&nbsp;000 + 3&nbsp;375. EFE: (24&nbsp;000) y (55&nbsp;000) en operación, (30&nbsp;000) en inversión, +48&nbsp;000 y (10&nbsp;000) en financiamiento. ESF: seguro adelantado 6&nbsp;000, sueldos por pagar 5&nbsp;000, préstamo 24&nbsp;000 + 14&nbsp;000, equipo neto 26&nbsp;625.</div>
  </article>

  <article class="ej ex ex-teo" id="ex-t-int-cuadre">
    <div class="ej-head"><span class="num">T4</span><h3>Datos que salen por diferencia</h3>@@D1@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-cuadre" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="t-int-cuadre">Ver la teoría ↑</button></span></div>
    <div class="enun">Taller Ica S.A.C. empezó 2025 con S/&nbsp;18&nbsp;000 de efectivo y lo terminó con S/&nbsp;41&nbsp;500. Sus actividades de operación generaron S/&nbsp;35&nbsp;000. Compró una maquinaria al contado por S/&nbsp;50&nbsp;000 y vendió un vehículo al contado (no se sabe por cuánto). Recibió un préstamo de S/&nbsp;20&nbsp;000, pagó dividendos por S/&nbsp;8&nbsp;000 e intereses por S/&nbsp;1&nbsp;500. (a) ¿Cuánto cobró por el vehículo? (b) Su ESF al cierre tiene total activo S/&nbsp;250&nbsp;000, total pasivo S/&nbsp;90&nbsp;000, capital S/&nbsp;120&nbsp;000 y reserva legal S/&nbsp;8&nbsp;000. ¿Cuánto son los resultados acumulados?</div>
    <div class="sol">
      <p class="paso">Paso 1 · El cobro por el vehículo</p>
      <div class="math">\[x=41\,500-18\,000-35\,000-(20\,000-8\,000-1\,500)-(-50\,000)=\am{28\,000}\]</div>
      @@EFE4@@
      <p class="paso">Paso 2 · Resultados acumulados</p>
      <div class="math">\[\mo{\text{RA}}=250\,000-90\,000-120\,000-8\,000=\am{32\,000}\]</div>
    </div>
    <div class="resp"><b>Respuesta</b>(a) S/&nbsp;28&nbsp;000. (b) S/&nbsp;32&nbsp;000.</div>
  </article>'''
ART = fill(A, D1=D[1], D2=D[2], H1=h1, ER2=er2, EC2=ec2, EFE2=efe2, ESF2=esf2, EFE4=efe4)
print(un, rl, ra, pn, ef, ta, tp, x)
