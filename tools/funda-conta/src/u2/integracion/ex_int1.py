from common import *
from lib import table, ecpn, f, r
E = 'Electro Sur S.A.C.'
vc, vcr = 200000, 40000; vn = vc + vcr; cv = vn / 1.5; compras = 120000; iff = 60000 + 20000 + compras - cv
dep = r((36000 - 3600) / 6 * 9 / 12); alq = 800 * 8; alq_ad = 9600 - alq; luz = 800 * 12; sue = 3000 * 12
gop = sue + luz + alq + dep; ub = vn - cv; uo = ub - gop; inte = 24000 * 0.12 / 12 * 3; int_pag = 480; uai = uo - inte; ir = r(uai * 0.295); un = uai - ir
cap1 = 100000 + 30000; rl = r(un * 0.1); assert 4000 + rl <= 0.2 * cap1; ra = 30200 + un - rl - 10000; pn = cap1 + 4000 + rl + ra
op = [('Cobro de ventas al contado', vc), ('Pago de compras al contado', -compras), ('Pago de sueldos', -sue), ('Pago de luz (diciembre 2024 a noviembre 2025)', -luz), ('Pago del alquiler adelantado', -9600)]
inv = [('Compra de activo fijo', -36000)]
fin = [('Aporte en efectivo', 10000), ('Préstamo recibido', 24000), ('Pago de cuotas (noviembre y diciembre)', -4000), ('Pago de intereses (octubre y noviembre)', -int_pag)]
so, si, sf = [sum(v for _, v in L) for L in (op, inv, fin)]; ef = 80000 + so + si + sf
ac = [('Efectivo', ef), ('Cuentas por cobrar comerciales', 10000 + vcr), ('Mercadería', iff), ('Alquiler pagado por adelantado', alq_ad)]
anc = [('Activo fijo', 36000), ('Depreciación acumulada', -dep)]
pc = [('Cuentas por pagar comerciales', 15000), ('Otras cuentas por pagar (luz de diciembre)', 800), ('Intereses por pagar', inte - int_pag), ('Impuesto a la renta por pagar', ir), ('Dividendos por pagar', 10000), ('Préstamo bancario (10 cuotas)', 20000)]
tac, tanc, tpc = sum(v for _, v in ac), sum(v for _, v in anc), sum(v for _, v in pc); ta = tac + tanc
assert abs(ta - tpc - pn) < 0.01, (ta, tpc + pn)
er = table([('i', 'Ventas netas (200 000 + 40 000)', vn, 'c-ing'), ('grp', 'Costo de ventas'), ('i', 'Inventario inicial', 60000, 'c-ccv'), ('i', 'Mercadería aportada', 20000, 'c-ccv'), ('i', 'Compras', compras, 'c-ccv'),
    ('i', 'Inventario final', -iff, 'c-ccv'), ('sub', 'Costo de ventas', -cv), ('sub', 'Utilidad bruta', ub), ('grp', 'Gastos de operación'), ('i', 'Sueldos', -sue, 'c-gas'), ('i', 'Luz', -luz, 'c-gas'),
    ('i', 'Alquiler (8 meses)', -alq, 'c-gas'), ('i', 'Depreciación (9 meses)', -dep, 'c-gas'), ('sub', 'Utilidad operativa', uo), ('i', 'Gastos por intereses (3 meses)', -inte, 'c-gas'),
    ('sub', 'Utilidad antes de impuesto a la renta', uai), ('i', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)], E, 'Estado de resultados', 'por el año 2025 · en soles')
ec, _ = ecpn([('Capital social', 'c-pn'), ('Reserva legal', 'c-pn'), ('Resultados acumulados', 'c-pn')], [('Saldos al 1 de enero de 2025', [100000, 4000, 30200]), ('Aporte en efectivo', [10000, None, None]),
    ('Aporte en mercadería', [20000, None, None]), ('Utilidad neta', [None, None, un]), ('Reserva legal (10 %)', [None, rl, -rl]), ('Dividendos declarados', [None, None, -10000])], E, 'por el año 2025 · en soles', check_total=pn)
efe = table([('grp', 'Actividades de operación')] + [('i', a, v) for a, v in op] + [('sub', 'Operación', so), ('grp', 'Actividades de inversión')] + [('i', a, v) for a, v in inv] + [('sub', 'Inversión', si),
    ('grp', 'Actividades de financiamiento')] + [('i', a, v) for a, v in fin] + [('sub', 'Financiamiento', sf), ('sub', 'Aumento neto del efectivo', so + si + sf), ('i', 'Saldo inicial', 80000),
    ('tot', 'Saldo final', ef, 'eff'), ('hl', 'Efectivo según el ESF', ef, 'efesf')], E, 'Estado de flujo de efectivo', 'por el año 2025 · en soles', check='eff=efesf')
esf = table([('grp', 'Activo corriente')] + [('i', a, v, 'c-act') for a, v in ac] + [('sub', 'Total activo corriente', tac), ('grp', 'Activo no corriente')] + [('i', a, v, 'c-act') for a, v in anc] +
    [('sub', 'Total activo no corriente', tanc), ('tot', 'Total activo', ta, 'ta'), ('grp', 'Pasivo corriente')] + [('i', a, v, 'c-pas') for a, v in pc] + [('sub', 'Total pasivo', tpc), ('grp', 'Patrimonio'),
    ('i', 'Capital social', cap1, 'c-pn'), ('i', 'Reserva legal', 4000 + rl, 'c-pn'), ('i', 'Resultados acumulados', ra, 'c-pn'), ('sub', 'Total patrimonio', pn), ('tot', 'Total pasivo y patrimonio', tpc + pn, 'tpp')],
    E, 'Estado de situación financiera', 'al 31 de diciembre de 2025 · en soles', check='ta=tpp')
A = r'''  <article class="ej ex" id="ex-int1-1">
    <div class="ej-head"><span class="num">1.1</span><h3>Electro Sur: los cuatro estados de un año</h3>@@D@@<span class="head-btns"><button class="teo-btn" type="button" data-teo="t-int-orden t-int-ajustes" aria-expanded="false">Teoría</button><button class="sim-btn" type="button" data-goto="int1">Parecido al ejercicio 1 ↑</button></span></div>
    <div class="enun">
      <p>Electro Sur S.A.C. presenta al 31/12/2024: efectivo S/&nbsp;80&nbsp;000, cuentas por cobrar S/&nbsp;10&nbsp;000, mercadería S/&nbsp;60&nbsp;000, cuentas por pagar comerciales S/&nbsp;15&nbsp;000, otras cuentas por pagar S/&nbsp;800 (la luz de diciembre), capital S/&nbsp;100&nbsp;000, reserva legal S/&nbsp;4&nbsp;000 y resultados acumulados S/&nbsp;30&nbsp;200. En 2025:</p>
      <ol>
        <li>01/04: compra al contado de un activo fijo de S/&nbsp;36&nbsp;000, valor de rescate 10&nbsp;%, vida útil 6 años.</li>
        <li>01/05: pago adelantado de S/&nbsp;9&nbsp;600 por 12 meses de alquiler.</li>
        <li>01/08: aporte de los accionistas de S/&nbsp;10&nbsp;000 en efectivo y S/&nbsp;20&nbsp;000 en mercadería.</li>
        <li>Compras de mercadería al contado S/&nbsp;120&nbsp;000. Ventas: S/&nbsp;200&nbsp;000 al contado y S/&nbsp;40&nbsp;000 al crédito, con margen de 50&nbsp;% sobre el costo.</li>
        <li>Luz S/&nbsp;800 al mes, se paga el mes siguiente; sueldos S/&nbsp;3&nbsp;000 al mes, pagados a fin de mes.</li>
        <li>Dividendos declarados por S/&nbsp;10&nbsp;000, que se pagarán en 2026.</li>
        <li>01/10: préstamo de S/&nbsp;24&nbsp;000 en 12 cuotas mensuales desde el 01/11, con interés de 12&nbsp;% anual sobre el capital inicial que se paga con la cuota del mes siguiente.</li>
      </ol>
      <p>Impuesto a la renta 29.5&nbsp;%; reserva legal 10&nbsp;%. Trabaje con enteros. Elabore los cuatro estados de 2025.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Cálculos de lo devengado</p>
      <ul>
        <li>Costo de ventas: 240 000 ÷ 1.5 = 160 000; inventario final = 60 000 + 20 000 + 120 000 − 160 000 = 40 000.</li>
        <li>Depreciación: (36 000 − 3 600) ÷ 6 = 5 400 al año; × 9/12 = 4 050.</li>
        <li>Alquiler: 800 al mes; mayo a diciembre, 8 meses = 6 400; quedan 3 200 por adelantado (4 meses de 2026, corriente).</li>
        <li>Luz: 800 × 12 = 9 600 de gasto; se pagan diciembre 2024 a noviembre 2025 (también 9 600) y queda por pagar la de diciembre.</li>
        <li>Préstamo: cuota 2 000; interés 24 000 × 12 % ÷ 12 = 240 al mes; gasto de octubre a diciembre = 720; pagados octubre y noviembre = 480; quedan 10 cuotas (20 000), todas en los próximos 12 meses: corto plazo.</li>
      </ul>
      <p class="paso">Paso 2 · Estado de resultados</p>
      @@ER@@
      <p>Impuesto: 23 230 × 29.5 % = 6 852.85 ≈ 6 853. Reserva legal: 10 % × 16 377 = 1 637.7 ≈ 1 638 (tope 20 % × 130 000 = 26 000).</p>
      <p class="paso">Paso 3 · ECPN</p>
      @@EC@@
      <p class="paso">Paso 4 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 5 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;16&nbsp;377; patrimonio S/&nbsp;170&nbsp;577; efectivo final S/&nbsp;98&nbsp;320; total activo = pasivo + patrimonio = S/&nbsp;223&nbsp;470.</div>
  </article>'''
ART = fill(A, D=DIF[3], ER=er, EC=ec, EFE=efe, ESF=esf)
print(cv, iff, dep, ub, gop, uo, uai, ir, un, rl, ra, pn, so, si, sf, ef, ta, tpc)
