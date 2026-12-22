"""Ejemplos del tema «Análisis de estados financieros»: de la teoría (ex-t-ra-…) y parecidos a los ejercicios (ex-raN-k)."""
from lib import *  # noqa: F401,F403
from ratios import NOTE, r2, datos, nb

T = 0.295


def ex_teo(id, num, title, d, teo, enun, sol, resp):
    return article('ex ex-teo', id, num, title, d, nb(enun), nb(sol), nb(resp), teo=teo, goto=teo, goto_label='Ver la teoría ↑')


def ex(id, num, title, d, teo, n, enun, sol, resp):
    return article('ex', id, num, title, d, nb(enun), nb(sol), nb(resp), teo=teo, goto='ra%d' % n, goto_label='Parecido al ejercicio %d ↑' % n)


def er(vn, cv, go, gf, t=T, iop=0):
    ub = vn - cv; uo = ub - go + iop; uai = uo - gf; ir = uai * t; un = uai - ir
    return dict(vn=vn, cv=cv, go=go, gf=gf, ub=ub, uo=uo, uai=uai, ir=ir, un=un)


def pm(v):
    return f(v * 100, 2) + '\\%'


def teoria_ex():
    out = []
    # vertical
    e = er(500000, 300000, 120000, 10000)
    assert e['uai'] == 70000
    rows = [['Ventas netas', f(e['vn']), pct(1)], ['Costo de ventas', f(-e['cv'], par=True), pct(e['cv'] / e['vn'])], ['Utilidad bruta', f(e['ub']), pct(e['ub'] / e['vn'])],
            ['Gastos operativos', f(-e['go'], par=True), pct(e['go'] / e['vn'])], ['Utilidad operativa', f(e['uo']), pct(e['uo'] / e['vn'])], ['Gastos financieros', f(-e['gf'], par=True), pct(e['gf'] / e['vn'])],
            ['Utilidad antes de impuestos', f(e['uai']), pct(e['uai'] / e['vn'])], ['Impuesto a la renta (29.5 %)', f(-e['ir'], par=True), pct(e['ir'] / e['vn'])], ['Utilidad neta', f(e['un']), pct(e['un'] / e['vn'])]]
    sol = '\n'.join([paso(1, 'Base: ventas netas'), p('Cada partida se divide entre %s.' % f(e['vn'], sol=True)),
                     paso(2, 'Tabla'), datos(['Partida', 'S/', '% de las ventas'], rows),
                     paso(3, 'Leer la estructura'), p('De cada sol vendido, %s céntimos se van en el costo de la mercadería, %s en gastos operativos y quedan %s céntimos de utilidad neta.' % (f(e['cv'] / e['vn'] * 100, 0), f(e['go'] / e['vn'] * 100, 0), f(e['un'] / e['vn'] * 100, 2)))])
    out.append(ex_teo('ex-t-ra-vertical', 'T1', 'Análisis vertical de un estado de resultados', 1, 't-ra-vertical',
                      'Ventas netas 500 000; costo de ventas 300 000; gastos operativos 120 000; gastos financieros 10 000; impuesto a la renta 29.5 %. Haga el análisis vertical.', sol,
                      'Costo de ventas %s; utilidad operativa %s; utilidad neta %s de las ventas.' % (pct(e['cv'] / e['vn']), pct(e['uo'] / e['vn']), pct(e['un'] / e['vn']))))
    # horizontal
    v0, v1, c0, c1 = 400000, 460000, 240000, 290000
    gv, gc = v1 / v0 - 1, c1 / c0 - 1
    mb0, mb1 = (v0 - c0) / v0, (v1 - c1) / v1
    assert round(gv, 6) == 0.15 and mb1 < mb0
    yrs = [(2022, 320000), (2023, 352000), (2024, 400000), (2025, 460000)]
    sol = '\n'.join([paso(1, 'Variación de cada partida'),
                     math('\\text{Ventas}:\\ \\frac{%s-%s}{%s}=%s\\qquad\\text{Costo}:\\ \\frac{%s-%s}{%s}=%s' % (fx(v1), fx(v0), fx(v0), pm(gv), fx(c1), fx(c0), fx(c0), pm(gc))),
                     paso(2, 'Qué significa'), p('El costo creció más que las ventas, así que el margen bruto bajó de %s a %s aunque «todo creció».' % (pct(mb0), pct(mb1))),
                     paso(3, 'Tendencia de las ventas (2022 = 100)'), datos(['Año', 'Ventas', 'Índice'], [[str(a), f(v), f(v / yrs[0][1] * 100, 1)] for a, v in yrs])])
    out.append(ex_teo('ex-t-ra-horizontal', 'T2', 'Variación de ventas y costo; índice de tendencia', 1, 't-ra-horizontal',
                      'Las ventas pasan de 400 000 (2024) a 460 000 (2025) y el costo de ventas de 240 000 a 290 000. Calcule la variación porcentual de cada una e interprete. Las ventas de 2022 y 2023 fueron 320 000 y 352 000: calcule el índice de tendencia con base 2022.', sol,
                      'Ventas +%s, costo +%s; el margen bruto baja de %s a %s. Índice 2025: %s.' % (pct(gv), pct(gc), pct(mb0), pct(mb1), f(yrs[3][1] / yrs[0][1] * 100, 1))))
    # liquidez
    ef, inv, cxc, est, merc, seg, pc = 30000, 20000, 90000, 5000, 110000, 15000, 160000
    ac = ef + inv + cxc - est + merc + seg
    lc, la, lb, mal = ac / pc, (ef + inv + cxc - est) / pc, (ef + inv) / pc, (ac - merc) / pc
    sol = '\n'.join([paso(1, 'Activo corriente'), p('AC = %s + %s + (%s − %s) + %s + %s = %s.' % (f(ef), f(inv), f(cxc), f(est), f(merc), f(seg), f(ac))),
                     paso(2, 'Las tres liquideces'),
                     math('\\text{Corriente}=\\frac{%s}{%s}=%s\\qquad\\text{Ácida}=\\frac{%s+%s+%s}{%s}=%s\\qquad\\text{Absoluta}=\\frac{%s+%s}{%s}=%s' % (fx(ac), fx(pc), r2(lc), fx(ef), fx(inv), fx(cxc - est), fx(pc), r2(la), fx(ef), fx(inv), fx(pc), r2(lb))),
                     paso(3, 'La trampa'), p('Con «AC − inventarios» saldría %s, porque dejaría dentro los seguros pagados por adelantado. El curso usa efectivo + inversiones CP + CxC netas.' % r2(mal)),
                     paso(4, 'Interpretar'), p('Con todo el activo corriente cubre %s veces su pasivo corriente, pero sin vender mercadería cubre solo el %s: depende del inventario.' % (r2(lc), pct(la, 0)))])
    out.append(ex_teo('ex-t-ra-liquidez', 'T3', 'Corriente, ácida y absoluta', 1, 't-ra-liquidez',
                      'Efectivo 30 000; inversiones de corto plazo 20 000; cuentas por cobrar comerciales 90 000; estimación de cobranza dudosa (5 000); mercaderías 110 000; seguros pagados por adelantado 15 000; pasivo corriente 160 000. Calcule las tres liquideces.', sol,
                      'Corriente %s; ácida %s; absoluta %s.' % (r2(lc), r2(la), r2(lb))))
    # gestión
    vcr, c0_, c1_, ccr, p0, p1, cv, i0, i1 = 900000, 140000, 160000, 600000, 70000, 80000, 720000, 100000, 140000
    rc = vcr / ((c0_ + c1_) / 2); rp = ccr / ((p0 + p1) / 2); ri = cv / ((i0 + i1) / 2)
    assert rc == 6 and rp == 8 and ri == 6
    sol = '\n'.join([paso(1, 'Promedios'), p('CxC: (%s + %s) ÷ 2 = %s. CxP: (%s + %s) ÷ 2 = %s. Inventarios: (%s + %s) ÷ 2 = %s.' % (f(c0_), f(c1_), f((c0_ + c1_) / 2), f(p0), f(p1), f((p0 + p1) / 2), f(i0), f(i1), f((i0 + i1) / 2))),
                     paso(2, 'Rotaciones y días (360)'),
                     datos(['Ratio', 'Rotación', 'Días'], [['Cuentas por cobrar', '%s ÷ %s = %s' % (f(vcr), f((c0_ + c1_) / 2), r2(rc)), f(360 / rc)], ['Cuentas por pagar', '%s ÷ %s = %s' % (f(ccr), f((p0 + p1) / 2), r2(rp)), f(360 / rp)], ['Inventarios', '%s ÷ %s = %s' % (f(cv), f((i0 + i1) / 2), r2(ri)), f(360 / ri)]]),
                     paso(3, 'Interpretar'), p('La mercadería pasa %s días en el almacén y luego se cobra en %s días: desde que compra hasta que cobra pasan %s días, pero paga a los %s. Durante %s días tiene que financiarse con otros recursos.' % (f(360 / ri), f(360 / rc), f(360 / ri + 360 / rc), f(360 / rp), f(360 / ri + 360 / rc - 360 / rp)))])
    out.append(ex_teo('ex-t-ra-gestion', 'T4', 'Rotaciones de cobro, pago e inventario', 2, 't-ra-gestion',
                      'Ventas al crédito 900 000; CxC comerciales inicial 140 000 y final 160 000; compras al crédito 600 000; CxP comerciales inicial 70 000 y final 80 000; costo de ventas 720 000; inventario inicial 100 000 y final 140 000. Calcule rotaciones y días (360 días).', sol,
                      'Cobro %s días, pago %s días, inventario %s días.' % (f(360 / rc), f(360 / rp), f(360 / ri))))
    # solvencia
    pt, pn, ebit, gf, prest = 300000, 200000, 90000, 15000, 100000
    e0, et, cob = pt / pn, pt / (pt + pn), ebit / gf
    e1 = (pt + prest) / pn
    sol = '\n'.join([paso(1, 'Ratios'), math('\\text{Endeudamiento patrimonial}=\\frac{%s}{%s}=%s\\qquad\\text{Endeudamiento total}=\\frac{%s}{%s}=%s\\qquad\\text{Cobertura}=\\frac{%s}{%s}=%s' % (fx(pt), fx(pn), r2(e0), fx(pt), fx(pt + pn), r2(et), fx(ebit), fx(gf), r2(cob))),
                     p('Por cada sol de los dueños hay %s soles de deuda; el %s del activo lo financian terceros; la utilidad operativa paga %s veces los intereses.' % (r2(e0), pct(et, 0), f(cob, 0))),
                     paso(2, 'Si toma un préstamo de S/ 100 000'), math('\\frac{%s+%s}{%s}=%s' % (fx(pt), fx(prest), fx(pn), r2(e1))), p('El endeudamiento sube: la empresa es menos solvente y el banco la verá más riesgosa.')])
    out.append(ex_teo('ex-t-ra-solvencia', 'T5', 'Endeudamiento y cobertura de intereses', 1, 't-ra-solvencia',
                      'Pasivo total 300 000; patrimonio 200 000; utilidad operativa 90 000; gastos por intereses 15 000. Calcule el endeudamiento patrimonial, el endeudamiento total y la cobertura de intereses. ¿Qué pasa con el endeudamiento patrimonial si toma un préstamo de 100 000?', sol,
                      'Endeudamiento patrimonial %s (con el préstamo, %s); total %s; cobertura %s veces.' % (r2(e0), r2(e1), r2(et), r2(cob))))
    # rentabilidad
    e = er(500000, 300000, 120000, 10000)
    pn, cap, at = 250000, 150000, 400000
    sol = '\n'.join([paso(1, 'Márgenes (del ejemplo T1)'), math('\\text{MB}=%s\\qquad\\text{MO}=%s\\qquad\\text{MN}=%s' % (pm(e['ub'] / e['vn']), pm(e['uo'] / e['vn']), pm(e['un'] / e['vn']))),
                     paso(2, 'Sobre la inversión'), math('\\text{ROE}=\\frac{%s}{%s}=%s\\qquad\\text{ROE específico}=\\frac{%s}{%s}=%s\\qquad\\text{ROA}=\\frac{%s}{%s}=%s' % (fx(e['un']), fx(pn), pm(e['un'] / pn), fx(e['un']), fx(cap), pm(e['un'] / cap), fx(e['un']), fx(at), pm(e['un'] / at))),
                     p('El ROA es menor que el ROE porque el activo (%s) es mayor que el patrimonio (%s): parte del activo está financiado con deuda.' % (f(at), f(pn)))])
    out.append(ex_teo('ex-t-ra-rentab', 'T6', 'Márgenes, ROE, ROE específico y ROA', 1, 't-ra-rentab',
                      'Con el estado de resultados del ejemplo T1 (utilidad neta 49 350), un patrimonio de 250 000 (capital social 150 000) y un activo total de 400 000, calcule los márgenes, el ROE, el ROE específico y el ROA.', sol,
                      'MN %s; ROE %s; ROE específico %s; ROA %s.' % (pct(e['un'] / e['vn']), pct(e['un'] / pn), pct(e['un'] / cap), pct(e['un'] / at))))
    assert round(e['un'], 2) == 49350
    # dupont
    Y = {2024: dict(un=60000, vn=800000, at=500000, pn=300000), 2025: dict(un=63000, vn=900000, at=600000, pn=300000)}
    for d in Y.values():
        d['mn'] = d['un'] / d['vn']; d['rot'] = d['vn'] / d['at']; d['mult'] = d['at'] / d['pn']; d['roe'] = d['mn'] * d['rot'] * d['mult']
        assert abs(d['roe'] - d['un'] / d['pn']) < 1e-12
    a, b = Y[2025], Y[2024]
    sol = '\n'.join([paso(1, 'Los tres factores'), datos(['Factor', '2024', '2025'], [['Margen neto', pct(b['mn']), pct(a['mn'])], ['Rotación de activos', r2(b['rot']), r2(a['rot'])], ['Multiplicador', r2(b['mult']), r2(a['mult'])], ['ROE (producto)', pct(b['roe']), pct(a['roe'])], ['ROE directo (UN ÷ PN)', pct(b['un'] / b['pn']), pct(a['un'] / a['pn'])]]),
                     paso(2, 'Qué pasó'), p('El ROE sube de %s a %s. El margen neto baja y la rotación también; lo que empuja es el multiplicador: la empresa financió con deuda el activo adicional (el patrimonio no cambió).' % (pct(b['roe']), pct(a['roe'])))])
    out.append(ex_teo('ex-t-ra-dupont', 'T7', 'Dupont en dos años', 2, 't-ra-dupont',
                      '2024: utilidad neta 60 000, ventas 800 000, activo total 500 000, patrimonio 300 000. 2025: utilidad neta 63 000, ventas 900 000, activo total 600 000, patrimonio 300 000. Descomponga el ROE con Dupont y explique la variación.', sol,
                      'ROE %s → %s, por el mayor multiplicador (%s → %s).' % (pct(b['roe']), pct(a['roe']), r2(b['mult']), r2(a['mult']))))
    # interpretar
    A = dict(lc=1.8, end=0.6, dc=40, mn=0.08); B = dict(lc=1.1, end=1.9, dc=65, mn=0.12)
    rows = [['Liquidez corriente', r2(A['lc']), r2(B['lc']), 'A: más activo corriente por cada sol de deuda de corto plazo'], ['Endeudamiento patrimonial', r2(A['end']), r2(B['end']), 'A: menos deuda por cada sol de patrimonio'],
            ['Días de cobro', f(A['dc']), f(B['dc']), 'A: cobra 25 días antes'], ['Margen neto', pct(A['mn']), pct(B['mn']), 'B: gana más por cada sol vendido']]
    sol = '\n'.join([paso(1, 'Comparar ratio por ratio'), datos(['Ratio', 'A', 'B', 'Mejor y por qué'], rows, num_cols=(1, 2)),
                     paso(2, 'Respuesta de examen'), p('«A es más líquida (1.80 frente a 1.10) y más solvente (0.60 frente a 1.90) y cobra más rápido (40 frente a 65 días); B es más rentable por venta (margen neto 12 % frente a 8 %). Un banco que presta a corto plazo prefiere a A; un inversionista que busca margen miraría a B, sabiendo que asume más riesgo.»')])
    out.append(ex_teo('ex-t-ra-interpretar', 'T8', 'Escribir la interpretación completa', 2, 't-ra-interpretar',
                      'Empresa A: liquidez corriente 1.80, endeudamiento patrimonial 0.60, días de cobro 40, margen neto 8 %. Empresa B: 1.10, 1.90, 65 días, 12 %. Compare y redacte la conclusión.', sol, 'A gana en liquidez, solvencia y cobranza; B en margen neto.'))
    return out


def ejercicios_ex():
    out = []
    # ---- parecidos al 1 (vertical y horizontal)
    y0, y1 = er(600000, 360000, 150000, 12000), er(750000, 435000, 165000, 15000)
    keys = [('Ventas netas', 'vn', 1), ('Costo de ventas', 'cv', -1), ('Utilidad bruta', 'ub', 1), ('Gastos operativos', 'go', -1), ('Utilidad operativa', 'uo', 1), ('Gastos financieros', 'gf', -1), ('Utilidad antes de impuestos', 'uai', 1), ('Impuesto a la renta', 'ir', -1), ('Utilidad neta', 'un', 1)]
    rows = [[n, f(s * y1[k], par=True), pct(y1[k] / y1['vn']), f(s * y0[k], par=True), pct(y1[k] / y0[k] - 1)] for n, k, s in keys]
    sol = '\n'.join([paso(1, 'Armar los dos estados'), p('UB = VN − CV; UO = UB − gastos operativos; UAI = UO − gastos financieros; IR = 29.5 % de la UAI.'),
                     paso(2, 'Vertical 2025 y horizontal'), datos(['Partida', '2025', '% vertical', '2024', '% variación'], rows),
                     paso(3, 'Interpretar'), p('Las ventas suben %s, el costo %s y los gastos operativos solo %s: la utilidad operativa crece %s. El margen operativo pasa de %s a %s.' % (pct(y1['vn'] / y0['vn'] - 1), pct(y1['cv'] / y0['cv'] - 1), pct(y1['go'] / y0['go'] - 1), pct(y1['uo'] / y0['uo'] - 1), pct(y0['uo'] / y0['vn']), pct(y1['uo'] / y1['vn'])))])
    out.append(ex('ex-ra1-1', '1.1', 'Vertical y horizontal de un estado de resultados', 2, 't-ra-vertical t-ra-horizontal', 1,
                  'Ventas netas 600 000 (2024) y 750 000 (2025); costo de ventas 360 000 y 435 000; gastos operativos 150 000 y 165 000; gastos financieros 12 000 y 15 000; impuesto a la renta 29.5 %. Haga el análisis vertical de 2025 y el horizontal 2024-2025.', sol,
                  'Margen operativo %s → %s; utilidad neta +%s.' % (pct(y0['uo'] / y0['vn']), pct(y1['uo'] / y1['vn']), pct(y1['un'] / y0['un'] - 1))))
    esf = [('Efectivo', 45000, 'c-act'), ('Cuentas por cobrar comerciales', 85000, 'c-act'), ('Mercaderías', 120000, 'c-act'), ('Inmuebles, maquinaria y equipo (neto)', 250000, 'c-act')]
    at = sum(x[1] for x in esf)
    pas = [('Cuentas por pagar comerciales', 95000, 'c-pas'), ('Préstamo de largo plazo', 155000, 'c-pas'), ('Capital social', 200000, 'c-pn'), ('Resultados acumulados', 50000, 'c-pn')]
    assert at == sum(x[1] for x in pas) == 500000
    rows = [('grp', 'Activo')] + [('row', n, [v, pct(v / at)], 'i1 ' + c) for n, v, c in esf] + [('tot', 'Total activo', [at, pct(1)], None, 'ta'), ('grp', 'Pasivo y patrimonio')] + [('row', n, [v, pct(v / at)], 'i1 ' + c) for n, v, c in pas] + [('tot', 'Total pasivo y patrimonio', [at, pct(1)], None, 'tpp')]
    sol = '\n'.join([paso(1, 'Base: total activo'), p('Cada partida (de los dos lados) se divide entre %s.' % f(at, sol=True)),
                     paso(2, 'Estado con porcentajes'), eeff('Comercial Pacífico S.A.C.', 'Estado de situación financiera · análisis vertical', rows, cols=['S/', '%']),
                     paso(3, 'Interpretar'), p('La mitad del activo es de largo plazo (%s) y el %s es corriente. Los terceros financian el %s del activo y los dueños el %s.' % (pct(250000 / at, 0), pct(250000 / at, 0), pct(250000 / at, 0), pct(250000 / at, 0)))])
    out.append(ex('ex-ra1-2', '1.2', 'Análisis vertical de un estado de situación financiera', 1, 't-ra-vertical', 1,
                  'Comercial Pacífico S.A.C.: efectivo 45 000; cuentas por cobrar comerciales 85 000; mercaderías 120 000; inmuebles, maquinaria y equipo (neto) 250 000; cuentas por pagar comerciales 95 000; préstamo de largo plazo 155 000; capital social 200 000; resultados acumulados 50 000. Haga el análisis vertical.', sol,
                  'Activo corriente 50 %; pasivo 50 % y patrimonio 50 % del total.'))
    # ---- parecido al 2 (tendencias)
    yrs = [2022, 2023, 2024, 2025]; v = [250000, 275000, 330000, 363000]; c = [150000, 170500, 211200, 239580]
    iv = [x / v[0] * 100 for x in v]; ic = [x / c[0] * 100 for x in c]
    rows = [['Ventas'] + [f(x) for x in v], ['Índice ventas'] + [f(x, 1) for x in iv], ['Costo de ventas'] + [f(x) for x in c], ['Índice costo'] + [f(x, 1) for x in ic], ['Costo ÷ ventas'] + [pct(a / b) for a, b in zip(c, v)]]
    sol = '\n'.join([paso(1, 'Índices con base 2022'), datos([''] + [str(y) for y in yrs], rows),
                     paso(2, 'Interpretar'), p('Las ventas crecen %s en tres años, pero el costo crece %s: cada año el costo se come una parte mayor de las ventas (de %s a %s). El margen bruto se va reduciendo.' % (pct(v[3] / v[0] - 1), pct(c[3] / c[0] - 1), pct(c[0] / v[0]), pct(c[3] / v[3])))])
    out.append(ex('ex-ra2-1', '2.1', 'Tendencia de ventas y costo', 1, 't-ra-horizontal', 2,
                  'Ventas: 250 000 (2022), 275 000, 330 000 y 363 000 (2025). Costo de ventas: 150 000, 170 500, 211 200 y 239 580. Haga el análisis de tendencias (base 2022) e interprete.', sol,
                  'Índice 2025: ventas %s, costo %s; el costo pasa de %s a %s de las ventas.' % (f(iv[3], 1), f(ic[3], 1), pct(c[0] / v[0]), pct(c[3] / v[3]))))
    # ex-ra2-2: horizontal del ESF
    P = [('Efectivo', 60000, 42000), ('Cuentas por cobrar comerciales', 80000, 104000), ('Mercaderías', 100000, 135000), ('Cuentas por pagar comerciales', 70000, 98000), ('Patrimonio', 250000, 260000)]
    rows = [[n, f(a), f(b), f(b - a, par=True), pct(b / a - 1)] for n, a, b in P]
    var = {n: b / a - 1 for n, a, b in P}
    assert var['Mercaderías'] > var['Cuentas por cobrar comerciales'] > 0 > var['Efectivo']
    sol = '\n'.join([paso(1, 'Variación absoluta y porcentual'), p('Variación absoluta = 2025 − 2024; variación porcentual = absoluta ÷ 2024.'),
                     datos(['Partida', '2024', '2025', 'Variación S/', 'Variación %'], rows),
                     paso(2, 'Interpretar'), p('El efectivo baja %s mientras las mercaderías suben %s y las cuentas por cobrar %s: el dinero se quedó en inventario y en clientes. Las cuentas por pagar suben %s: parte de ese crecimiento lo financian los proveedores.' % (pct(-var['Efectivo']), pct(var['Mercaderías']), pct(var['Cuentas por cobrar comerciales']), pct(var['Cuentas por pagar comerciales'])))])
    out.append(ex('ex-ra2-2', '2.2', 'Análisis horizontal de partidas del ESF', 1, 't-ra-horizontal', 2,
                  'Saldos 2024 y 2025: efectivo 60 000 y 42 000; cuentas por cobrar comerciales 80 000 y 104 000; mercaderías 100 000 y 135 000; cuentas por pagar comerciales 70 000 y 98 000; patrimonio 250 000 y 260 000. Haga el análisis horizontal e interprete.', sol,
                  'Efectivo %s; CxC +%s; mercaderías +%s; CxP +%s.' % (pct(var['Efectivo']), pct(var['Cuentas por cobrar comerciales']), pct(var['Mercaderías']), pct(var['Cuentas por pagar comerciales']))))
    # ---- parecidos al 3 (ratios completos)
    E0 = dict(ef=40000, inv=10000, cxc=60000, est=3000, merc=90000, gpa=8000)
    E1 = dict(ef=55000, inv=25000, cxc=84000, est=4000, merc=110000, gpa=12000, ppe=330000, cxp0=50000, cxp=70000, pcp=40000, plp=150000, cap=300000, ua=52000)
    ac = E1['ef'] + E1['inv'] + E1['cxc'] - E1['est'] + E1['merc'] + E1['gpa']; at = ac + E1['ppe']; pc = E1['cxp'] + E1['pcp']; pt = pc + E1['plp']; pn = E1['cap'] + E1['ua']
    assert at == pt + pn
    e = er(980000, 588000, 250000, 18000)
    vcr, ccr = 0.7 * e['vn'], 480000
    pcxc = ((E0['cxc'] - E0['est']) + (E1['cxc'] - E1['est'])) / 2; pinv = (E0['merc'] + E1['merc']) / 2; pcxp = (E1['cxp0'] + E1['cxp']) / 2
    dcb, dpg = 360 / (vcr / pcxc), 360 / (ccr / pcxp)
    assert dpg - dcb > 5
    R = [['Liquidez corriente', '%s ÷ %s' % (f(ac), f(pc)), r2(ac / pc)], ['Liquidez ácida', '(%s + %s + %s) ÷ %s' % (f(E1['ef']), f(E1['inv']), f(E1['cxc'] - E1['est']), f(pc)), r2((E1['ef'] + E1['inv'] + E1['cxc'] - E1['est']) / pc)],
         ['Liquidez absoluta', '(%s + %s) ÷ %s' % (f(E1['ef']), f(E1['inv']), f(pc)), r2((E1['ef'] + E1['inv']) / pc)],
         ['Rotación CxC', '%s ÷ %s' % (f(vcr), f(pcxc)), '%s → %s días' % (r2(vcr / pcxc), f(360 / (vcr / pcxc), 2))], ['Rotación CxP', '%s ÷ %s' % (f(ccr), f(pcxp)), '%s → %s días' % (r2(ccr / pcxp), f(360 / (ccr / pcxp), 2))],
         ['Rotación inventarios', '%s ÷ %s' % (f(e['cv']), f(pinv)), '%s → %s días' % (r2(e['cv'] / pinv), f(360 / (e['cv'] / pinv), 2))], ['Rotación de activos', '%s ÷ %s' % (f(e['vn']), f(at)), r2(e['vn'] / at)],
         ['Endeudamiento patrimonial', '%s ÷ %s' % (f(pt), f(pn)), r2(pt / pn)], ['Margen neto', '%s ÷ %s' % (f(e['un'], 2), f(e['vn'])), pct(e['un'] / e['vn'])], ['ROE', '%s ÷ %s' % (f(e['un'], 2), f(pn)), pct(e['un'] / pn)], ['ROA', '%s ÷ %s' % (f(e['un'], 2), f(at)), pct(e['un'] / at)]]
    sol = '\n'.join([paso(1, 'Totales y promedios'), p('AC %s; activo total %s; PC %s; pasivo total %s; patrimonio %s. Ventas al crédito = 70 %% × %s = %s. Promedios: CxC netas %s; CxP %s; inventarios %s.' % (f(ac), f(at), f(pc), f(pt), f(pn), f(e['vn']), f(vcr), f(pcxc), f(pcxp), f(pinv))),
                     paso(2, 'Estado de resultados'), p('UB %s; UO %s; UAI %s; IR %s; UN %s.' % (f(e['ub']), f(e['uo']), f(e['uai']), f(e['ir'], 2), f(e['un'], 2))),
                     paso(3, 'Ratios'), datos(['Ratio', 'Cálculo', 'Resultado'], R, num_cols=(2,)),
                     paso(4, 'Interpretar'), p('Liquidez cómoda; cobra en unos %s días y paga en unos %s: %s. El endeudamiento patrimonial (%s) es moderado.' % (f(dcb, 0), f(dpg, 0), 'cobra antes de pagar' if dcb < dpg else 'paga antes de cobrar', r2(pt / pn)))])
    out.append(ex('ex-ra3-1', '3.1', 'Todos los ratios de una empresa', 3, 't-ra-liquidez t-ra-gestion t-ra-solvencia t-ra-rentab', 3,
                  'Saldos 2024 / 2025: efectivo 40 000 / 55 000; inversiones CP 10 000 / 25 000; CxC comerciales 60 000 / 84 000; estimación de cobranza dudosa (3 000) / (4 000); mercaderías 90 000 / 110 000. 2025: gastos pagados por anticipado 12 000; inmuebles, maquinaria y equipo neto 330 000; CxP comerciales 70 000 (2024: 50 000); préstamo CP 40 000; préstamo LP 150 000; capital 300 000; resultados acumulados 52 000. ER 2025: ventas netas 980 000 (70 % al crédito); costo de ventas 588 000; gastos operativos 250 000; gastos financieros 18 000; IR 29.5 %. Compras al crédito 480 000. Calcule los ratios.', sol,
                  'Liquidez corriente %s; días de cobro %s; endeudamiento %s; ROE %s.' % (r2(ac / pc), f(360 / (vcr / pcxc), 2), r2(pt / pn), pct(e['un'] / pn))))
    # ex-ra3-2: gestión con CxC netas y redondeo al entero superior
    import math as _m
    vco, vcr2, c0, e0, c1, e1, ccr2, p0, p1, cvx, i0, i1 = 300000, 1450000, 310000, 20000, 360000, 30000, 900000, 210000, 190000, 1100000, 160000, 200000
    pcx = ((c0 - e0) + (c1 - e1)) / 2; rcx = vcr2 / pcx; dcx = 360 / rcx
    pcp = (p0 + p1) / 2; rcp = ccr2 / pcp; dcp = 360 / rcp
    pin = (i0 + i1) / 2; rin = cvx / pin; din = 360 / rin
    up = lambda v: _m.ceil(v - 1e-9)
    assert pcx == 310000 and up(dcx) == 77 and up(dcp) == 80 and up(din) == 59
    sol = '\n'.join([paso(1, 'Promedios'), p('CxC netas: %s y %s → promedio %s. CxP: promedio %s. Inventarios: promedio %s.' % (f(c0 - e0), f(c1 - e1), f(pcx), f(pcp), f(pin))),
                     paso(2, 'Rotaciones y días'), datos(['Ratio', 'Rotación', 'Días', 'Al entero superior'], [['Cobro', '%s ÷ %s = %s' % (f(vcr2), f(pcx), f(rcx, 4)), f(dcx, 2), str(up(dcx))], ['Pago', '%s ÷ %s = %s' % (f(ccr2), f(pcp), f(rcp, 4)), f(dcp, 2), str(up(dcp))], ['Inventario', '%s ÷ %s = %s' % (f(cvx), f(pin), f(rin, 4)), f(din, 2), str(up(din))]], num_cols=(2, 3)),
                     paso(3, 'Interpretar'), p('La mercadería pasa unos %d días en almacén y luego tarda %d en cobrarse: %d días desde la compra hasta el cobro. Como paga a los %d días, necesita financiar unos %d días con otros recursos.' % (up(din), up(dcx), up(din) + up(dcx), up(dcp), up(din) + up(dcx) - up(dcp))),
                     p('Si se usaran las ventas totales (%s) el cobro saldría %s días; con las CxC brutas, %s.' % (f(vco + vcr2), f(360 / ((vco + vcr2) / pcx), 2), f(360 / (vcr2 / ((c0 + c1) / 2)), 2)))])
    out.append(ex('ex-ra3-2', '3.2', 'Días de cobro, pago e inventario con estimación de cobranza dudosa', 2, 't-ra-gestion', 3,
                  'Ventas al contado 300 000 y al crédito 1 450 000. CxC comerciales: 310 000 (inicio) y 360 000 (cierre); estimación de cobranza dudosa (20 000) y (30 000). Compras al crédito 900 000; CxP comerciales 210 000 y 190 000. Costo de ventas 1 100 000; inventarios 160 000 y 200 000. Calcule los días de cobro, de pago y de inventario (360 días, redondeo al entero superior).', sol,
                  'Cobro %d días, pago %d días, inventario %d días.' % (up(dcx), up(dcp), up(din))))
    # ---- parecido al 4 (comparar dos empresas)
    P = dict(ac=420000, pc=300000, ef=60000, pt=500000, pn=400000, vn=1500000, un=96000)
    Q = dict(ac=380000, pc=190000, ef=150000, pt=250000, pn=650000, vn=1200000, un=84000)
    rows = []
    for n, fn, fmt, better in [('Liquidez corriente', lambda d: d['ac'] / d['pc'], r2, max), ('Liquidez absoluta (solo efectivo)', lambda d: d['ef'] / d['pc'], r2, max), ('Endeudamiento patrimonial', lambda d: d['pt'] / d['pn'], r2, min),
                               ('Margen neto', lambda d: d['un'] / d['vn'], pct, max), ('ROE', lambda d: d['un'] / d['pn'], pct, max), ('Rotación de activos', lambda d: d['vn'] / (d['pt'] + d['pn']), r2, max)]:
        a, b = fn(P), fn(Q)
        rows.append([n, fmt(a), fmt(b), 'Pampa' if better(a, b) == a else 'Quillay'])
    sol = '\n'.join([paso(1, 'Ratios de cada empresa'), datos(['Ratio', 'Pampa', 'Quillay', 'Mejor'], rows, num_cols=(1, 2)),
                     paso(2, 'Conclusión'), p('Quillay es más líquida, más solvente y tiene mejor margen neto; Pampa tiene mejor ROE y rota más sus activos porque trabaja con más deuda (endeudamiento %s). Más ROE con más deuda es más rentable, pero también más riesgoso.' % r2(P['pt'] / P['pn']))])
    out.append(ex('ex-ra4-1', '4.1', 'Pampa y Quillay: ¿cuál es mejor?', 2, 't-ra-interpretar t-ra-liquidez t-ra-solvencia t-ra-rentab', 4,
                  'Pampa: AC 420 000; PC 300 000; efectivo 60 000; pasivo total 500 000; patrimonio 400 000; ventas netas 1 500 000; utilidad neta 96 000. Quillay: AC 380 000; PC 190 000; efectivo 150 000; pasivo total 250 000; patrimonio 650 000; ventas netas 1 200 000; utilidad neta 84 000. Compare liquidez, solvencia y rentabilidad.', sol,
                  'Quillay: liquidez, solvencia y margen neto. Pampa: ROE y rotación de activos.'))
    # ex-ra4-2: Dupont para comparar dos empresas
    D = {'Andes S.A.C.': (1800000, 108000, 1200000, 400000), 'Costa S.A.C.': (900000, 81000, 1000000, 600000)}
    rr = {}
    for n, (vn, un, at, pn) in D.items():
        mn, rot, mu = un / vn, vn / at, at / pn
        assert abs(mn * rot * mu - un / pn) < 1e-12
        rr[n] = (mn, rot, mu, un / pn)
    a, b = rr['Andes S.A.C.'], rr['Costa S.A.C.']
    assert a[3] > b[3] and a[0] < b[0] and a[2] > b[2]
    sol = '\n'.join([paso(1, 'Los tres factores'), datos(['Factor', 'Andes', 'Costa'], [['Margen neto', pct(a[0]), pct(b[0])], ['Rotación de activos', f(a[1], 2), f(b[1], 2)], ['Multiplicador', f(a[2], 2), f(b[2], 2)], ['ROE', pct(a[3]), pct(b[3])]]),
                     paso(2, 'Interpretar'), p('Costa gana más por cada sol vendido (%s frente a %s), pero Andes tiene mayor ROE (%s frente a %s): vende más por cada sol de activo y se financia mucho más con deuda (multiplicador %s frente a %s). Parte de la ventaja de Andes es riesgo financiero.' % (pct(b[0]), pct(a[0]), pct(a[3]), pct(b[3]), f(a[2], 2), f(b[2], 2)))])
    out.append(ex('ex-ra4-2', '4.2', 'Andes y Costa: Dupont para comparar', 2, 't-ra-dupont t-ra-interpretar', 4,
                  'Andes S.A.C.: ventas netas 1 800 000; utilidad neta 108 000; activo total 1 200 000; patrimonio 400 000. Costa S.A.C.: ventas netas 900 000; utilidad neta 81 000; activo total 1 000 000; patrimonio 600 000. Descomponga el ROE de cada una con Dupont y explique la diferencia.', sol,
                  'ROE Andes %s y Costa %s; Costa tiene mejor margen; Andes, más rotación y más deuda.' % (pct(a[3]), pct(b[3]))))
    return out


def ejemplos():
    out = [legend(NOTE), DIF_LEG]
    out.append('  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay ejemplos parecidos a cada ejercicio (por ejemplo, 3.1 se parece al ejercicio 3), con cifras nuevas que cuadran.</p></div>')
    tex = teoria_ex(); eex = ejercicios_ex()
    out.append(jump([('grp-ratios-teo', 'Teoría', ''), ('ex-ra1-1', '1', ''), ('ex-ra2-1', '2', ''), ('ex-ra3-1', '3', ''), ('ex-ra4-1', '4', '')], 'Ir a los ejemplos del ejercicio'))
    out.append('  <h2 class="ex-group" id="grp-ratios-teo">Ejemplos de la teoría</h2>')
    out.extend(tex)
    out.append('  <h2 class="ex-group" id="grp-ratios-ej">Ejemplos parecidos a los ejercicios</h2>')
    out.extend(eex)
    return '\n'.join(out)
