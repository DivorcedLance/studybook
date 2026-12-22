"""Solucionarios del tema «Análisis de estados financieros» (ids sl-ra-N). Las cifras se calculan y se comprueban aquí."""
import math as _m
from lib import *  # noqa: F401,F403
from ratios import NOTE, r2, alts, datos, sl, nb, frac

LET = 'abcde'


def opts(lst):
    return ''.join('<br><b>%s)</b> %s' % (LET[i], t) for i, t in enumerate(lst))


def up(v):
    """Redondeo al entero superior inmediato (criterio de varios enunciados para los días)."""
    return _m.ceil(v - 1e-9)


def grp(id, title, note=None):
    s = '  <h2 class="ex-group" id="%s">%s</h2>' % (id, title)
    if note:
        s += '\n  <p class="grp-note">%s</p>' % note
    return s


def check_ok(rows):
    """Comprueba que la alternativa marcada como correcta sea la que tiene True."""
    return [i for i, r in enumerate(rows) if r[2]][0]


ITEMS = []  # (grupo, html)


def add(g, html):
    ITEMS.append((g, html))


# =========================================================== 2026-1
def s2026_1():
    # ---- PC5 2026-1 Preg. 1 (Comercial Andina)
    A = {2025: dict(ef=80000, cxc=250000, inv=320000, gpa=20000, ppe=830000, cxp=280000, pcp=120000, dlp=350000, pn=750000,
                    vn=2000000, cv=1300000, go=480000, gf=50000),
         2024: dict(ef=120000, cxc=180000, inv=250000, gpa=15000, ppe=735000, cxp=220000, pcp=80000, dlp=300000, pn=700000,
                    vn=1700000, cv=1054000, go=442000, gf=40000)}
    for yv, d in A.items():
        d['ac'] = d['ef'] + d['cxc'] + d['inv'] + d['gpa']; d['at'] = d['ac'] + d['ppe']
        d['pc'] = d['cxp'] + d['pcp']; d['pt'] = d['pc'] + d['dlp']
        d['ub'] = d['vn'] - d['cv']; d['uo'] = d['ub'] - d['go']; d['uai'] = d['uo'] - d['gf']; d['ir'] = 0.30 * d['uai']; d['un'] = d['uai'] - d['ir']
        assert abs(d['at'] - d['pt'] - d['pn']) < 0.005
        d['mn'] = d['un'] / d['vn']; d['rot'] = d['vn'] / d['at']; d['mult'] = d['at'] / d['pn']; d['roe'] = d['mn'] * d['rot'] * d['mult']
        assert abs(d['roe'] - d['un'] / d['pn']) < 1e-12
        d['end'] = d['pt'] / d['at']; d['dp'] = d['pt'] / d['pn']; d['cob'] = d['uo'] / d['gf']
    a, b = A[2025], A[2024]
    assert a['un'] == 119000 and b['un'] == 114800 and a['ac'] == 670000 and a['at'] == 1500000 and b['at'] == 1300000
    assert round(a['roe'] * 100, 2) == 15.87 and round(b['roe'] * 100, 2) == 16.40
    RND = {2025: (0.06, 1.33, 2), 2024: (0.068, 1.31, 1.86)}  # factores como los redondean las alternativas
    rnd = lambda d: _m.prod(RND[2025 if d is a else 2024])
    esf_rows = [('grp', 'Activo'), ('row', 'Efectivo', [a['ef'], b['ef']], 'i1 c-act'), ('row', 'Cuentas por cobrar comerciales', [a['cxc'], b['cxc']], 'i1 c-act'),
                ('row', 'Inventarios', [a['inv'], b['inv']], 'i1 c-act'), ('row', 'Gastos pagados por anticipado', [a['gpa'], b['gpa']], 'i1 c-act'),
                ('sub', 'Total activo corriente', [a['ac'], b['ac']]), ('row', 'Propiedad, planta y equipo (neto)', [a['ppe'], b['ppe']], 'i1 c-act'),
                ('tot', 'Total activo', [a['at'], b['at']], None, 'ta'),
                ('grp', 'Pasivo y patrimonio'), ('row', 'Cuentas por pagar comerciales', [a['cxp'], b['cxp']], 'i1 c-pas'), ('row', 'Préstamos bancarios corto plazo', [a['pcp'], b['pcp']], 'i1 c-pas'),
                ('sub', 'Total pasivo corriente', [a['pc'], b['pc']]), ('row', 'Deuda financiera a largo plazo', [a['dlp'], b['dlp']], 'i1 c-pas'),
                ('sub', 'Total pasivo', [a['pt'], b['pt']]), ('row', 'Patrimonio', [a['pn'], b['pn']], 'i1 c-pn'),
                ('tot', 'Total pasivo y patrimonio', [a['at'], b['at']], None, 'tpp')]
    er_rows = [('row', 'Ventas netas', [a['vn'], b['vn']], 'c-ing'), ('row', '(−) Costo de ventas', [-a['cv'], -b['cv']], 'c-ccv'), ('sub', 'Utilidad bruta', [a['ub'], b['ub']]),
               ('row', '(−) Gastos operativos (administración y ventas)', [-a['go'], -b['go']], 'c-gas'), ('sub', 'Utilidad operativa (EBIT)', [a['uo'], b['uo']]),
               ('row', '(−) Gastos financieros (intereses)', [-a['gf'], -b['gf']], 'c-gas'), ('sub', 'Utilidad antes de impuestos', [a['uai'], b['uai']]),
               ('row', '(−) Impuesto a la renta (30 %)', [-a['ir'], -b['ir']], 'c-gas'), ('tot', 'Utilidad neta', [a['un'], b['un']])]
    esf = eeff('Comercial Andina S.A.C.', 'Estado de situación financiera al 31 de diciembre · en soles', esf_rows, check='ta=tpp', cols=['2025', '2024'])
    er = eeff('Comercial Andina S.A.C.', 'Estado de resultados del año · en soles', er_rows, cols=['2025', '2024'])
    enun_base = 'Estados financieros comparativos de Comercial Andina S.A.C. Use los saldos al cierre de cada periodo.<br>' + esf.replace('      ', '') + er.replace('      ', '')
    o1 = ['El ROE aumentó de 2024 a 2025 debido a una mejora en el margen neto de 6 % a 6.8 %.',
          'El ROE disminuyó de 16.40 % a 15.87 %, principalmente porque el margen neto cayó de 6.8 % a 6 %, efecto que no fue compensado por la leve mejora en la rotación de activos, de 1.31 a 1.33, ni por el mayor apalancamiento, de 1.86 a 2.',
          'El ROE se mantuvo constante porque la disminución del margen neto, de 6.8 % a 6 %, fue exactamente compensada por el aumento del apalancamiento financiero, de 1.86 a 2.',
          'El ROE aumentó debido al incremento del multiplicador de patrimonio, a pesar de la caída en el margen neto y la rotación de activos.',
          'El modelo Dupont no puede aplicarse en este caso porque la fórmula de verificación directa, utilidad neta ÷ patrimonio, no coincide.']
    rows = [
        ('a', o1[0], False, 'El ROE no aumentó (%s → %s) y el margen neto no mejoró: bajó de %s a %s.' % (pct(b['roe']), pct(a['roe']), pct(b['mn']), pct(a['mn']))),
        ('b', o1[1], True, 'Las tres cifras coinciden (redondeadas) y el margen neto es el único factor que cae.'),
        ('c', o1[2], False, 'El ROE no se mantuvo: bajó %s puntos porcentuales.' % f((b['roe'] - a['roe']) * 100, 2)),
        ('d', o1[3], False, 'El ROE bajó, y la rotación de activos no cayó: subió de %s a %s.' % (r2(b['rot']), r2(a['rot']))),
        ('e', o1[4], False, 'Sí coincide: el producto de los tres factores es exactamente UN ÷ patrimonio en los dos años.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Aplicando el modelo Dupont (' + u('mo', 'ROE') + ' = ' + u('ve', 'margen neto') + ' × ' + u('az', 'rotación de activos') + ' × ' + u('na', 'multiplicador de patrimonio') + '), ¿cuál afirmación explica la variación del ROE entre 2024 y 2025? Use los saldos al cierre.'),
        paso(2, 'Los tres factores, sin redondear (cuatro decimales a la vista; el cálculo usa todos)'),
        math('\\text{MN}_{2025}=\\frac{%s}{%s}=%s\\qquad\\text{MN}_{2024}=\\frac{%s}{%s}=%s' % (fx(a['un']), fx(a['vn']), f(a['mn'] * 100, 4) + '\\%', fx(b['un']), fx(b['vn']), f(b['mn'] * 100, 4) + '\\%')),
        math('\\text{Rot}_{2025}=\\frac{%s}{%s}=%s\\qquad\\text{Rot}_{2024}=\\frac{%s}{%s}=%s' % (fx(a['vn']), fx(a['at']), f(a['rot'], 4), fx(b['vn']), fx(b['at']), f(b['rot'], 4))),
        math('\\text{Mult}_{2025}=\\frac{%s}{%s}=%s\\qquad\\text{Mult}_{2024}=\\frac{%s}{%s}=%s' % (fx(a['at']), fx(a['pn']), f(a['mult'], 4), fx(b['at']), fx(b['pn']), f(b['mult'], 4))),
        paso(3, 'ROE con Dupont y verificación directa'),
        math('\\text{ROE}_{2025}=%s\\times%s\\times%s=\\am{%s}=\\frac{%s}{%s}' % (f(a['mn'], 6), f(a['rot'], 4), r2(a['mult']), f(a['roe'] * 100, 2) + '\\%', fx(a['un']), fx(a['pn']))),
        math('\\text{ROE}_{2024}=%s\\times%s\\times%s=\\am{%s}=\\frac{%s}{%s}' % (f(b['mn'], 6), f(b['rot'], 6), f(b['mult'], 6), f(b['roe'] * 100, 2) + '\\%', fx(b['un']), fx(b['pn']))),
        p('Si se multiplican los factores ya redondeados (6 %% × 1.33 × 2 = %s %%; 6.8 %% × 1.31 × 1.86 = %s %%) no sale exactamente el ROE: por eso se calcula con todos los decimales y se verifica con UN ÷ patrimonio.' % (f(rnd(a) * 100, 2), f(rnd(b) * 100, 2))),
        paso(4, 'Qué factor movió el ROE'),
        p('El margen neto cae de %s a %s; la rotación sube un poco (%s → %s) y el multiplicador sube (%s → %s). El efecto del margen pesa más: el ROE baja de %s a %s.' % (pct(b['mn']), pct(a['mn']), r2(b['rot']), r2(a['rot']), r2(b['mult']), r2(a['mult']), pct(b['roe']), pct(a['roe']))),
        paso(5, 'Revisar cada alternativa'),
        alts(rows)])
    add('g261', sl('sl-ra-1', '1', 'Dupont: ¿por qué bajó el ROE?', 2, 'PC5 2026-1 · Preg. 1.1', 't-ra-dupont t-ra-rentab',
                   enun_base + '<br><b>1.1 (2 puntos)</b> Aplicando el modelo Dupont (ROE = margen neto × rotación de activos × multiplicador de patrimonio), ¿cuál de las siguientes afirmaciones explica correctamente la variación del ROE entre 2024 y 2025?' + opts(o1),
                   sol, 'b) El ROE bajó de %s a %s porque cayó el margen neto.' % (pct(b['roe']), pct(a['roe'])),
                   goto='iw-ra-dupont', goto_label='Explorar Dupont →'))

    o2 = ['El endeudamiento total disminuyó de 0.50 a 0.46 y la cobertura de intereses mejoró, lo que indica una reducción del riesgo financiero.',
          'El endeudamiento total aumentó de 0.462 a 0.50, la razón deuda/patrimonio aumentó de 0.86 a 1.0, y la cobertura de intereses disminuyó de 5.1 a 4.4 veces; en conjunto, estos indicadores muestran un incremento del riesgo financiero, ya que la empresa está más apalancada y su margen de seguridad para cubrir intereses se redujo.',
          'La cobertura de intereses mejoró de 4.4 a 5.1 veces, lo cual compensa el mayor nivel de endeudamiento y, por lo tanto, hay menor riesgo financiero.',
          'El aumento del endeudamiento no representa un riesgo, ya que la utilidad operativa (EBIT) creció en términos absolutos de 204 000 a 220 000.',
          'La razón deuda/patrimonio igual a 1.0 en 2025 indica que la empresa está totalmente financiada con recursos propios.']
    assert round(b['end'], 3) == 0.462 and a['end'] == 0.5 and round(b['dp'], 2) == 0.86 and a['dp'] == 1 and round(b['cob'], 1) == 5.1 and a['cob'] == 4.4
    rows = [('a', o2[0], False, 'Está al revés: el endeudamiento sube de %s a %s y la cobertura baja.' % (f(b['end'], 3), r2(a['end']))),
            ('b', o2[1], True, 'Las tres cifras son correctas y la conclusión también: más deuda y menos holgura para pagar intereses.'),
            ('c', o2[2], False, 'La cobertura no mejoró: pasó de %s a %s veces (bajó).' % (f(b['cob'], 1), f(a['cob'], 1))),
            ('d', o2[3], False, 'Que la UO crezca en soles no basta: los intereses crecieron más (25 %% frente a %s), por eso la cobertura baja.' % pct(a['uo'] / b['uo'] - 1)),
            ('e', o2[4], False, 'Deuda/patrimonio = 1 significa un sol de deuda por cada sol de patrimonio: mitad y mitad, no «totalmente con recursos propios».')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Con el ' + u('na', 'endeudamiento total') + ' (pasivo total ÷ activo total), la ' + u('na', 'razón deuda/patrimonio') + ' y la ' + u('ma', 'cobertura de intereses') + ' (EBIT ÷ gastos financieros), ¿qué interpretación es la más adecuada sobre el riesgo financiero entre 2024 y 2025?'),
        paso(2, 'Calcular los tres ratios'),
        math('\\text{Endeudamiento total}:\\ \\frac{%s}{%s}=%s\\ (2025)\\qquad\\frac{%s}{%s}=%s\\ (2024)' % (fx(a['pt']), fx(a['at']), r2(a['end']), fx(b['pt']), fx(b['at']), f(b['end'], 3))),
        math('\\text{Deuda/patrimonio}:\\ \\frac{%s}{%s}=%s\\ (2025)\\qquad\\frac{%s}{%s}=%s\\ (2024)' % (fx(a['pt']), fx(a['pn']), r2(a['dp']), fx(b['pt']), fx(b['pn']), r2(b['dp']))),
        math('\\text{Cobertura}:\\ \\frac{%s}{%s}=%s\\ (2025)\\qquad\\frac{%s}{%s}=%s\\ (2024)' % (fx(a['uo']), fx(a['gf']), f(a['cob'], 1), fx(b['uo']), fx(b['gf']), f(b['cob'], 1))),
        paso(3, 'Interpretar'),
        p('Más deuda por cada sol de activo y de patrimonio, y la utilidad operativa cubre menos veces los intereses: el <b>riesgo financiero aumentó</b>.'),
        paso(4, 'Revisar cada alternativa'),
        alts(rows)])
    add('g261', sl('sl-ra-2', '2', 'Solvencia: endeudamiento y cobertura de intereses', 2, 'PC5 2026-1 · Preg. 1.2', 't-ra-solvencia',
                   'Con los mismos estados de Comercial Andina S.A.C. (pregunta anterior). <b>1.2 (2 puntos)</b> Considerando el ratio de endeudamiento total (pasivo total ÷ activo total), la razón deuda/patrimonio y la cobertura de intereses (EBIT ÷ gastos financieros), ¿cuál de las siguientes interpretaciones es la más adecuada respecto al riesgo financiero de la empresa entre 2024 y 2025?' + opts(o2),
                   sol, 'b) El riesgo financiero aumentó: endeudamiento total 0.46 → 0.50, deuda/patrimonio 0.86 → 1.00 y cobertura 5.1 → 4.4 veces.'))

    # ---- EF 2026-1 Preg. 11-12 (Si puedo y Bica)
    S = dict(vn=8540000, uo=826750, un=542500, ac=2340000, pc=1350000, pn=3100000, vcr=6240000, pcxc=700000)
    B = dict(vn=5280000, uo=715800, un=384000, ac=1920000, pc=1080000, pn=2400000, vcr=4300000, pcxc=575000)
    for d in (S, B):
        d['mo'] = d['uo'] / d['vn']; d['roe'] = d['un'] / d['pn']; d['lc'] = d['ac'] / d['pc']; d['rc'] = d['vcr'] / d['pcxc']; d['dias'] = 360 / d['rc']
    assert B['mo'] > S['mo'] and S['roe'] > B['roe'] and B['lc'] > S['lc'] and S['dias'] < B['dias']
    tdat = datos(['Concepto', 'Si puedo S.A.', 'Bica S.A.'], [['Ventas netas', f(S['vn']), f(B['vn'])], ['Utilidad operativa', f(S['uo']), f(B['uo'])], ['Utilidad neta', f(S['un']), f(B['un'])],
                ['Activo corriente', f(S['ac']), f(B['ac'])], ['Pasivo corriente', f(S['pc']), f(B['pc'])], ['Patrimonio neto', f(S['pn']), f(B['pn'])],
                ['Ventas al crédito', f(S['vcr']), f(B['vcr'])], ['Promedio de cuentas por cobrar comerciales', f(S['pcxc']), f(B['pcxc'])]]).replace('      ', '')
    o11 = ['Bica S.A. presenta un mayor margen operativo y un mayor retorno sobre el patrimonio.', 'Si puedo S.A. presenta un mayor margen operativo y un mayor retorno sobre el patrimonio.',
           'Si puedo S.A. presenta un menor margen operativo, pero Bica S.A. presenta un menor retorno sobre el patrimonio.', 'Bica S.A. presenta un menor margen operativo, pero Si puedo S.A. presenta un mayor retorno sobre el patrimonio.']
    rows = [('a', o11[0], False, 'La primera parte es cierta, pero el ROE de Bica (%s) es menor que el de Si puedo (%s).' % (pct(B['roe']), pct(S['roe']))),
            ('b', o11[1], False, 'Si puedo sí tiene mayor ROE, pero su margen operativo (%s) es menor que el de Bica (%s).' % (pct(S['mo']), pct(B['mo']))),
            ('c', o11[2], True, 'Las dos partes son ciertas: %s &lt; %s y %s &lt; %s.' % (pct(S['mo']), pct(B['mo']), pct(B['roe']), pct(S['roe']))),
            ('d', o11[3], False, 'Bica no tiene menor margen operativo: tiene el mayor.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Compare el ' + u('ve', 'margen operativo') + ' (utilidad operativa ÷ ventas netas) y el ' + u('mo', 'retorno sobre el patrimonio') + ' (ROE = utilidad neta ÷ patrimonio neto) de Si puedo S.A. y Bica S.A.'),
        paso(2, 'Margen operativo'),
        math('\\text{Si puedo}:\\ \\frac{%s}{%s}=%s\\qquad\\text{Bica}:\\ \\frac{%s}{%s}=%s' % (fx(S['uo']), fx(S['vn']), f(S['mo'] * 100, 2) + '\\%', fx(B['uo']), fx(B['vn']), f(B['mo'] * 100, 2) + '\\%')),
        paso(3, 'ROE'),
        math('\\text{Si puedo}:\\ \\frac{%s}{%s}=%s\\qquad\\text{Bica}:\\ \\frac{%s}{%s}=%s' % (fx(S['un']), fx(S['pn']), f(S['roe'] * 100, 2) + '\\%', fx(B['un']), fx(B['pn']), f(B['roe'] * 100, 2) + '\\%')),
        p('Bica gana más por cada sol vendido en la operación, pero Si puedo rinde más a sus accionistas: vende mucho más con un patrimonio proporcionalmente menor.'),
        paso(4, 'Revisar cada alternativa'),
        alts(rows)])
    add('g261', sl('sl-ra-3', '3', 'Si puedo y Bica: margen operativo y ROE', 2, 'EF 2026-1 · Preg. 11', 't-ra-rentab t-ra-interpretar',
                   'Se presenta la siguiente información correspondiente al ejercicio 2025 (en soles):<br>' + tdat + 'Marque la alternativa correcta:' + opts(o11),
                   sol, 'c) Si puedo tiene menor margen operativo (%s frente a %s) y Bica tiene menor ROE (%s frente a %s).' % (pct(S['mo']), pct(B['mo']), pct(B['roe']), pct(S['roe'])), chip='warnc'))
    o12 = ['Bica S.A. presenta una mejor liquidez corriente, mientras que Si puedo S.A. presenta una mejor gestión de cobranza.', 'Bica S.A. es superior tanto en liquidez corriente como en gestión de cobranza.',
           'Si puedo S.A. presenta una mejor liquidez corriente, mientras que Bica S.A. presenta una mejor gestión de cobranza.', 'Si puedo S.A. es superior tanto en liquidez corriente como en gestión de cobranza.']
    rows = [('a', o12[0], True, 'Bica: %s &gt; %s en liquidez; Si puedo cobra en %s días frente a %s.' % (r2(B['lc']), r2(S['lc']), f(S['dias'], 2), f(B['dias'], 2))),
            ('b', o12[1], False, 'Bica cobra más lento (%s días).' % f(B['dias'], 2)),
            ('c', o12[2], False, 'Las dos partes están invertidas.'),
            ('d', o12[3], False, 'La liquidez de Si puedo (%s) es menor que la de Bica (%s).' % (r2(S['lc']), r2(B['lc'])))]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Un inversionista que valora la ' + u('az', 'capacidad de pago de corto plazo') + ' (liquidez corriente) y la ' + u('ve', 'eficiencia en la recuperación de las cuentas por cobrar') + ' (rotación y días de cobro).'),
        paso(2, 'Liquidez corriente'),
        math('\\text{Si puedo}:\\ \\frac{%s}{%s}=%s\\qquad\\text{Bica}:\\ \\frac{%s}{%s}=%s' % (fx(S['ac']), fx(S['pc']), r2(S['lc']), fx(B['ac']), fx(B['pc']), r2(B['lc']))),
        paso(3, 'Rotación y días de cobro (360 días)'),
        math('\\text{Si puedo}:\\ \\frac{%s}{%s}=%s\\ \\text{veces}\\to\\frac{360}{%s}=%s\\ \\text{días}' % (fx(S['vcr']), fx(S['pcxc']), r2(S['rc']), r2(S['rc']), f(S['dias'], 2))),
        math('\\text{Bica}:\\ \\frac{%s}{%s}=%s\\ \\text{veces}\\to\\frac{360}{%s}=%s\\ \\text{días}' % (fx(B['vcr']), fx(B['pcxc']), r2(B['rc']), r2(B['rc']), f(B['dias'], 2))),
        p('La diferencia de liquidez es pequeña (%s frente a %s), pero Bica es mayor. Si puedo rota más sus cuentas por cobrar: cobra unos %s días antes.' % (r2(B['lc']), r2(S['lc']), f(B['dias'] - S['dias'], 0))),
        paso(4, 'Revisar cada alternativa'),
        alts(rows)])
    add('g261', sl('sl-ra-4', '4', 'Si puedo y Bica: liquidez y cobranza', 2, 'EF 2026-1 · Preg. 12', 't-ra-liquidez t-ra-gestion',
                   'Con los mismos datos de la pregunta anterior, si usted fuera un inversionista que valora tanto la capacidad de pago de corto plazo como la eficiencia en la recuperación de las cuentas por cobrar comerciales, marque la alternativa correcta:' + opts(o12),
                   sol, 'a) Bica tiene mejor liquidez corriente (%s) y Si puedo mejor cobranza (%s días).' % (r2(B['lc']), f(S['dias'], 2)), chip='warnc'))
    # ---- EF 2026-1 Preg. 13 (La Mundialista)
    lg, la, lb = 1.10, 0.80, 0.05
    o13 = ['La empresa podrá cumplir sin problemas sus obligaciones corrientes de corto plazo.', 'Para cumplir con sus obligaciones de corto plazo, la empresa debe poner especial atención en los inventarios.',
           'Para cumplir con sus obligaciones de corto plazo, la empresa debe poner especial atención en sus cuentas por cobrar.', 'La empresa evidencia alto efectivo disponible en bancos, que podría ser mejor utilizado.']
    rows = [('a', o13[0], False, 'Solo la liquidez general supera 1 (y apenas). Con lo que tiene en caja cubre el %s del pasivo corriente: depende de cobrar y de vender.' % pct(lb, 0)),
            ('b', o13[1], False, 'Los inventarios y prepagos solo aportan %s por cada sol de pasivo corriente (1.10 − 0.80); las cuentas por cobrar aportan %s.' % (r2(lg - la), r2(la - lb))),
            ('c', o13[2], True, 'De cada sol de pasivo corriente, %s se espera pagar con lo que se cobre a los clientes: la cobranza es la clave.' % r2(la - lb)),
            ('d', o13[3], False, 'Es al revés: 0.05 es casi nada de efectivo.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Liquidez ' + u('az', 'general 1.10') + ', ' + u('az', 'ácida 0.80') + ' y ' + u('az', 'absoluta 0.05') + '. ¿Qué se puede decir de su capacidad de pagar el corto plazo?'),
        paso(2, 'Separar los bloques del activo corriente'),
        p('Con las fórmulas del curso, cada liquidez agrega un bloque al numerador, y el denominador (pasivo corriente) es el mismo. Por cada sol de pasivo corriente:'),
        datos(['Bloque', 'Cálculo', 'Por cada S/ 1 de pasivo corriente'], [['Efectivo + inversiones CP', 'absoluta', r2(lb)], ['Cuentas por cobrar netas', 'ácida − absoluta = 0.80 − 0.05', r2(la - lb)], ['Inventarios y otros', 'general − ácida = 1.10 − 0.80', r2(lg - la)]], num_cols=(2,)),
        paso(3, 'Interpretar'),
        p('Casi todo lo que puede pagar en el corto plazo depende de <b>cobrar a sus clientes</b> (%s de cada sol). Si la cobranza se retrasa, no le alcanza.' % r2(la - lb)),
        paso(4, 'Revisar cada alternativa'),
        alts(rows)])
    add('g261', sl('sl-ra-5', '5', 'La Mundialista: leer las tres liquideces', 2, 'EF 2026-1 · Preg. 13', 't-ra-liquidez t-ra-interpretar',
                   'La empresa «La Mundialista S.A.» presenta la siguiente información para 2025, correspondiente a sus ratios de liquidez: liquidez general 1.10; liquidez ácida 0.80; liquidez absoluta 0.05. Al respecto, marque la respuesta correcta:' + opts(o13),
                   sol, 'c) Debe poner especial atención en sus cuentas por cobrar.', chip='warnc'))


# =========================================================== 2026-0
def s2026_0():
    # PC5 Preg. 7
    vco, vcr, ii, ff = 280000, 1320000, 320000, 315840
    prom = (ii + ff) / 2; rot = vcr / prom; dias = 360 / rot
    assert prom == 317920 and round(rot, 2) == 4.15 and round(dias, 2) == 86.71 and up(dias) == 87
    dt = 360 / ((vco + vcr) / prom)
    o = ['80 días', '62 días', '87 días', '75 días']
    rows = [('a', o[0], False, 'No sale con ninguna lectura de la fórmula.'), ('b', o[1], False, 'Tampoco: es menos que lo que da incluso con ventas totales (%s días).' % f(dt, 2)),
            ('c', o[2], True, '%s días redondeado al entero superior.' % f(dias, 2)), ('d', o[3], False, 'No corresponde a la fórmula del curso.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas al contado 280 000') + ' y ' + u('ve', 'ventas al crédito 1 320 000') + '; ' + u('az', 'CxC inicial 320 000') + ' y ' + u('az', 'final 315 840') + '. ¿Periodo promedio de cobro? 360 días; ' + u('ma', 'redondee al entero superior') + '.'),
        p('Solo las ventas <b>al crédito</b> generan cuentas por cobrar: las de contado no entran.'),
        paso(2, 'Promedio y rotación'),
        math('\\text{Promedio CxC}=\\frac{%s+%s}{2}=%s\\qquad\\text{Rotación}=\\frac{%s}{%s}=%s' % (fx(ii), fx(ff), fx(prom), fx(vcr), fx(prom), r2(rot))),
        paso(3, 'Días'),
        math('\\frac{360}{%s}=%s\\to\\am{%d\\ \\text{días}}' % (f(rot, 4), f(dias, 2), up(dias))),
        p('Si se usaran las ventas totales (%s) saldrían %s días: es el error típico.' % (f(vco + vcr), f(dt, 2))),
        paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-6', '6', 'Periodo promedio de cobro', 1, 'PC5 2026-0 · Preg. 7', 't-ra-gestion',
                   nb('Considerando la siguiente información, ¿a cuánto asciende el periodo promedio de cobro de la empresa? (Considere un periodo de 1 año, es decir, 360 días. Redondee hacia el entero superior inmediato). Ventas al contado: 280 000; ventas al crédito: 1 320 000; ventas totales: 1 600 000; saldo inicial de cuentas por cobrar: 320 000; saldo final de cuentas por cobrar: 315 840.') + opts(o),
                   sol, 'c) 87 días.'))
    # PC5 Preg. 12 (End S.A.C.)
    cv, go, gf, ir, t = 52400, 9800, 2500, 15340, 0.295
    uai = ir / t; un = uai - ir; uo = uai + gf; ub = uo + go; vn = ub + cv
    assert round(uai, 6) == 52000 and un == 36660 and vn == 116700
    mb, mo, mn = ub / vn, uo / vn, un / vn
    o = ['La diferencia entre el margen bruto y el margen operativo es mayor a 12 %.', 'La diferencia entre el margen operativo y el margen neto es mayor a 20 %.',
         'La diferencia entre el margen bruto y el margen neto es mayor a 23 %.', 'No hay diferencia entre el margen bruto y margen operativo.']
    assert mb - mn > 0.23 and mb - mo < 0.12 and mo - mn < 0.20
    rows = [('a', o[0], False, 'MB − MO = %s' % pct(mb - mo)), ('b', o[1], False, 'MO − MN = %s' % pct(mo - mn)), ('c', o[2], True, 'MB − MN = %s &gt; 23 %%' % pct(mb - mn)), ('d', o[3], False, 'Sí hay diferencia: los gastos operativos (%s %% de las ventas).' % f(go / vn * 100, 2))]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Datos: ' + u('ma', 'costo de ventas 52 400') + ', ' + u('ma', 'gastos operativos 9 800') + ', ' + u('ma', 'gastos financieros 2 500') + ', ' + u('ma', 'impuesto a la renta (29.5 %) 15 340') + '. No dan las ventas: hay que reconstruir el ER de abajo hacia arriba.'),
        paso(2, 'Reconstruir el estado de resultados'),
        math('\\text{UAI}=\\frac{%s}{0.295}=%s\\qquad\\text{UN}=%s-%s=%s' % (fx(ir), fx(uai), fx(uai), fx(ir), fx(un))),
        math('\\text{UO}=%s+%s=%s\\qquad\\text{UB}=%s+%s=%s\\qquad\\text{VN}=%s+%s=%s' % (fx(uai), fx(gf), fx(uo), fx(uo), fx(go), fx(ub), fx(ub), fx(cv), fx(vn))),
        paso(3, 'Márgenes'),
        math('\\text{MB}=\\frac{%s}{%s}=%s\\qquad\\text{MO}=\\frac{%s}{%s}=%s\\qquad\\text{MN}=\\frac{%s}{%s}=%s' % (fx(ub), fx(vn), f(mb * 100, 2) + '\\%', fx(uo), fx(vn), f(mo * 100, 2) + '\\%', fx(un), fx(vn), f(mn * 100, 2) + '\\%')),
        paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-7', '7', 'End S.A.C.: márgenes sin el dato de ventas', 2, 'PC5 2026-0 · Preg. 12', 't-ra-rentab',
                   nb('Se tiene la siguiente información de la empresa End S.A.C.: costo de ventas 52 400; gastos operativos 9 800; gastos financieros 2 500; impuesto a la renta (29.5 %) 15 340. Escoger la alternativa correcta:') + opts(o),
                   sol, 'c) MB %s − MN %s = %s, mayor a 23 %%.' % (pct(mb), pct(mn), pct(mb - mn))))
    # PC5 Preg. 15 (afirmación incorrecta), con sus variantes
    o = ['El análisis vertical permite realizar una comparación del desempeño de una empresa, así como su situación financiera en un mismo periodo.',
         'El análisis horizontal permite conocer la relación entre las cuentas de un estado financiero en diferentes periodos.',
         'Los ratios de liquidez muestran la capacidad de la empresa para cumplir obligaciones de largo plazo con recursos de corto plazo.',
         'Los ratios de solvencia muestran la autonomía de la empresa, es decir, si se encuentra endeudada y si cuenta con el respaldo suficiente para hacer frente a sus obligaciones contraídas.']
    rows = [('a', o[0], False, 'Es verdadera: el vertical trabaja dentro de un mismo periodo. Como piden la <b>incorrecta</b>, no se marca.'),
            ('b', o[1], False, 'Es verdadera: el horizontal compara periodos.'),
            ('c', o[2], True, 'Es <b>falsa</b> (por eso se marca): la liquidez mide obligaciones de <b>corto</b> plazo.'),
            ('d', o[3], False, 'Es verdadera: así se define la solvencia.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Marque la afirmación ' + u('ma', 'incorrecta') + '.'),
        p('Ojo con la palabra «incorrecta»: se busca la frase falsa.'),
        paso(2, 'Revisar cada alternativa'), alts(rows, 'Afirmación'),
        p('La misma pregunta salió con los nombres cruzados: en la PC5 2024-2 (pregunta 3) el horizontal decía «mismo periodo» y el vertical «diferentes periodos» (las dos falsas) y se pedía la correcta (la de solvencia); en el EF 2023-2 (pregunta 2) la correcta era «liquidez: obligaciones de corto plazo con recursos de corto plazo».')])
    add('g260', sl('sl-ra-8', '8', 'Vertical, horizontal, liquidez y solvencia: la afirmación incorrecta', 1, 'PC5 2026-0 · Preg. 15', 't-ra-vertical t-ra-horizontal t-ra-liquidez t-ra-solvencia',
                   'Marque la afirmación incorrecta según corresponda:' + opts(o), sol, 'c) La liquidez no mide obligaciones de largo plazo.'))
    # PC5 Preg. 16 (Expiloto, Piloto en curso, Piloto retirado)
    E = {'Expiloto S.A.C.': (1500, 4000, 8000, 4000), 'Piloto en curso S.A.C.': (2000, 6000, 10000, 2000), 'Piloto retirado S.A.C.': (1000, 3000, 9000, 6000)}
    calc = {k: (at - anc, pt - pnc, (at - anc) / (pt - pnc)) for k, (pnc, pt, at, anc) in E.items()}
    best = max(calc, key=lambda k: calc[k][2])
    assert best == 'Piloto en curso S.A.C.' and calc[best][2] == 2.0
    o = ['Expiloto S.A.C. tiene la mejor posición de liquidez.', 'Piloto en curso S.A.C. tiene la mejor posición de liquidez.', 'Piloto retirado S.A.C. tiene la mejor posición de liquidez.', 'Todos tienen la misma posición de liquidez.']
    rows = [('a', o[0], False, 'Su liquidez corriente es %s.' % r2(calc['Expiloto S.A.C.'][2])), ('b', o[1], True, 'La mayor: %s.' % r2(calc[best][2])), ('c', o[2], False, 'La menor: %s.' % r2(calc['Piloto retirado S.A.C.'][2])), ('d', o[3], False, 'Son distintas.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Solo dan ' + u('na', 'pasivo no corriente') + ', ' + u('na', 'total pasivo') + ', ' + u('az', 'total activo') + ' y ' + u('az', 'activo no corriente') + '. Para la liquidez corriente hacen falta el AC y el PC: se obtienen por diferencia.'),
        paso(2, 'Activo y pasivo corriente'),
        p('AC = total activo − activo no corriente; PC = total pasivo − pasivo no corriente.'),
        datos(['Empresa', 'AC', 'PC', 'Liquidez corriente', 'Capital de trabajo'], [[k, f(v[0]), f(v[1]), r2(v[2]), f(v[0] - v[1])] for k, v in calc.items()]),
        p('Con la división (liquidez corriente) y con la resta (capital de trabajo, que es lo que calcula el solucionario) gana la misma empresa.'),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-9', '9', 'Tres empresas: ¿cuál es más líquida?', 1, 'PC5 2026-0 · Preg. 16', 't-ra-liquidez',
                   'Teniendo en cuenta la siguiente información expresada en miles de soles, marque la alternativa correcta, si usted es un futuro inversionista:<br>' +
                   datos(['Partidas', 'Expiloto S.A.C.', 'Piloto en curso S.A.C.', 'Piloto retirado S.A.C.'], [['Pasivo no corriente'] + [f(v[0]) for v in E.values()], ['Total pasivo'] + [f(v[1]) for v in E.values()], ['Total activo'] + [f(v[2]) for v in E.values()], ['Activo no corriente'] + [f(v[3]) for v in E.values()]]).replace('      ', '') + opts(o),
                   sol, 'b) Piloto en curso S.A.C. (liquidez corriente 2.00).'))
    # EF 2026-0 Preg. 2 y 3
    T = {'Telefonol S.A.C.': (5000, 12000, 20000, 10000), 'Rimetel S.A.C.': (4000, 9000, 14000, 8000), 'Cobimos S.A.C.': (8000, 16000, 30000, 12000)}
    c = {}
    for k, (pnc, pt, at, anc) in T.items():
        acx, pcx, pn = at - anc, pt - pnc, at - pt
        c[k] = dict(ac=acx, pc=pcx, lc=acx / pcx, pn=pn, pt=pt, at=at, end=pt / pn, endt=pt / at)
    assert max(c, key=lambda k: c[k]['lc']) == 'Cobimos S.A.C.' and max(c, key=lambda k: c[k]['end']) == 'Rimetel S.A.C.' and max(c, key=lambda k: c[k]['endt']) == 'Rimetel S.A.C.'
    tab = datos(['Partidas', 'Telefonol S.A.C.', 'Rimetel S.A.C.', 'Cobimos S.A.C.'], [['Pasivo no corriente'] + [f(v[0]) for v in T.values()], ['Total pasivo'] + [f(v[1]) for v in T.values()], ['Total activo'] + [f(v[2]) for v in T.values()], ['Activo no corriente'] + [f(v[3]) for v in T.values()]]).replace('      ', '')
    o = ['Telefonol S.A.C. tiene la mejor posición de liquidez.', 'Rimetel S.A.C. tiene la mejor posición de liquidez.', 'Cobimos S.A.C. tiene la mejor posición de liquidez.', 'Todas las empresas tienen una capacidad de liquidez parecida.', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'Liquidez %s.' % r2(c['Telefonol S.A.C.']['lc'])), ('b', o[1], False, 'Liquidez %s, la menor.' % r2(c['Rimetel S.A.C.']['lc'])), ('c', o[2], True, 'Liquidez %s, la mayor.' % r2(c['Cobimos S.A.C.']['lc'])),
            ('d', o[3], False, 'Van de 1.20 a 2.25: no son parecidas.'), ('e', o[4], False, 'La c es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Con ' + u('na', 'pasivo no corriente') + ', ' + u('na', 'total pasivo') + ', ' + u('az', 'total activo') + ' y ' + u('az', 'activo no corriente') + ', ¿quién tiene la mejor posición de ' + u('az', 'liquidez') + '? Dos decimales.'),
        paso(2, 'AC, PC y liquidez corriente'),
        datos(['Empresa', 'AC = AT − ANC', 'PC = PT − PNC', 'Liquidez corriente'], [[k, f(v['ac']), f(v['pc']), r2(v['lc'])] for k, v in c.items()]),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-10', '10', 'Telefonol, Rimetel y Cobimos: liquidez', 1, 'EF 2026-0 · Preg. 2', 't-ra-liquidez',
                   'Teniendo en cuenta la siguiente información expresada en miles de soles, marque la alternativa correcta, si usted es un futuro inversionista (trabaje con dos decimales):<br>' + tab + opts(o), sol, 'c) Cobimos S.A.C. (2.25).',
                   goto='sl-ra-9', goto_label='Parecido a la PC5 2026-0 →'))
    o = ['Telefonol S.A.C. es la empresa más endeudada.', 'Rimetel S.A.C. es la empresa más endeudada.', 'Cobimos S.A.C. es la empresa más endeudada.', 'Todas las empresas tienen niveles similares de apalancamiento.', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'Endeudamiento patrimonial %s.' % r2(c['Telefonol S.A.C.']['end'])), ('b', o[1], True, 'El mayor: %s soles de deuda por cada sol de patrimonio.' % r2(c['Rimetel S.A.C.']['end'])),
            ('c', o[2], False, 'Es la menos endeudada (%s), aunque tenga la deuda más grande en soles.' % r2(c['Cobimos S.A.C.']['end'])), ('d', o[3], False, 'Van de 1.14 a 1.80.'), ('e', o[4], False, 'La b es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Con los datos de la pregunta 2, ¿cuál es la empresa ' + u('na', 'más endeudada') + '?'),
        paso(2, 'Patrimonio y endeudamiento patrimonial'),
        p('Patrimonio = total activo − total pasivo. Endeudamiento patrimonial = pasivo total ÷ patrimonio (formulario).'),
        datos(['Empresa', 'Pasivo total', 'Patrimonio', 'Pasivo ÷ patrimonio', 'Pasivo ÷ activo'], [[k, f(v['pt']), f(v['pn']), r2(v['end']), r2(v['endt'])] for k, v in c.items()]),
        p('Con las dos medidas gana la misma: Rimetel. La trampa es elegir a Cobimos porque su pasivo en soles (16 000) es el mayor: lo que importa es la proporción.'),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-11', '11', 'Telefonol, Rimetel y Cobimos: endeudamiento', 1, 'EF 2026-0 · Preg. 3', 't-ra-solvencia',
                   'Sobre la base de la información de la pregunta 2, marque la alternativa correcta (trabaje con dos decimales):' + opts(o), sol, 'b) Rimetel S.A.C. (1.80).'))
    # EF 2026-0 Preg. 15 (Marcus y Normic)
    M = dict(ub=82540, dev=4200, pt=46000, cv=65560, pn=76000)
    Nn = dict(ub=91500, dev=5000, pt=34000, cv=52800, pn=68000)
    for d in (M, Nn):
        d['vn'] = d['ub'] + d['cv']; d['at'] = d['pt'] + d['pn']; d['rot'] = d['vn'] / d['at']
    assert M['vn'] == 148100 and Nn['vn'] == 144300 and Nn['rot'] > M['rot']
    o = ['Marcus S.A.C. es más eficiente que Normic S.A.C.', 'Normic S.A.C. es más eficiente que Marcus S.A.C.', 'El ratio de rotación de activos totales de Marcus S.A.C. es 1.60 y el de Normic S.A.C. 1.30.', 'El ratio de rotación de activos totales de Normic S.A.C. es igual al de Marcus S.A.C.', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'Marcus rota %s veces, menos que Normic.' % r2(M['rot'])), ('b', o[1], True, 'Normic vende %s soles por cada sol de activo; Marcus, %s.' % (r2(Nn['rot']), r2(M['rot']))),
            ('c', o[2], False, 'Las cifras son %s y %s.' % (r2(M['rot']), r2(Nn['rot']))), ('d', o[3], False, 'No son iguales.'), ('e', o[4], False, 'La b es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Utilidad bruta') + ', ' + u('ve', 'devoluciones y rebajas') + ', ' + u('na', 'total pasivo') + ', ' + u('ma', 'costo de ventas') + ' y ' + u('mo', 'patrimonio neto') + ' de Marcus y Normic. ¿Rotación de activos totales = ventas netas ÷ activos totales?'),
        paso(2, 'Ventas netas y activo total'),
        p('Como UB = ventas netas − costo de ventas, las ventas netas son UB + costo de ventas. Las devoluciones ya están restadas dentro de las ventas netas: <b>no se vuelven a usar</b> (son un distractor). El activo total es pasivo + patrimonio.'),
        math('\\text{VN}_{M}=%s+%s=%s\\qquad\\text{AT}_{M}=%s+%s=%s' % (fx(M['ub']), fx(M['cv']), fx(M['vn']), fx(M['pt']), fx(M['pn']), fx(M['at']))),
        math('\\text{VN}_{N}=%s+%s=%s\\qquad\\text{AT}_{N}=%s+%s=%s' % (fx(Nn['ub']), fx(Nn['cv']), fx(Nn['vn']), fx(Nn['pt']), fx(Nn['pn']), fx(Nn['at']))),
        paso(3, 'Rotación de activos'),
        math('\\text{Marcus}:\\ \\frac{%s}{%s}=%s\\qquad\\text{Normic}:\\ \\frac{%s}{%s}=\\am{%s}' % (fx(M['vn']), fx(M['at']), r2(M['rot']), fx(Nn['vn']), fx(Nn['at']), r2(Nn['rot']))),
        paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-12', '12', 'Marcus y Normic: rotación de activos', 2, 'EF 2026-0 · Preg. 15', 't-ra-gestion',
                   nb('Las empresas Marcus S.A.C. y Normic S.A.C., del mismo sector, muestran la siguiente información de 2026. Utilidad bruta: S/ 82 540 y S/ 91 500; devoluciones y rebajas sobre ventas: S/ 4 200 y S/ 5 000; total pasivo: S/ 46 000 y S/ 34 000; costo de ventas: S/ 65 560 y S/ 52 800; patrimonio neto: S/ 76 000 y S/ 68 000. Indique la respuesta correcta en relación al ratio de rotación de activos totales:') + opts(o),
                   sol, 'b) Normic S.A.C. es más eficiente (%s frente a %s).' % (r2(Nn['rot']), r2(M['rot'])),
                   err=nb('<b>En el solucionario:</b> los cálculos usan otras cifras (ventas 136 400 y 142 000, ventas netas 132 200 y 137 000, utilidad bruta 66 640 y 84 200) que no son las del enunciado, y obtiene rotaciones de 1.08 y 1.34. Con los datos del examen son %s y %s. La alternativa marcada (b) sigue siendo la correcta.' % (r2(M['rot']), r2(Nn['rot'])))))
    # EF 2026-0 Preg. 16 (Conexión)
    vn, mb_, gfin, iop, pt, gop, pn = 146000, 0.48, 8240, 6000, 38000, 25000, 62000
    ub = vn * mb_; cvx = vn - ub; uo = ub - gop + iop; uai = uo - gfin; irx = uai * 0.295; un = uai - irx; at = pt + pn
    roa, roe = un / at, un / pn
    assert round(ub, 6) == 70080 and round(uai, 6) == 42840 and round(un, 2) == 30202.2 and roa < roe and roa < 0.35 and roe > 0.30
    o = ['El ratio del costo de ventas sobre ventas netas es 48 %.', 'El ROA es mayor al 35 %.', 'El ROE es menor al 30 %.', 'El ROA es menor que el ROE.', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'El 48 %% es el margen bruto; el costo de ventas es el %s.' % pct(cvx / vn)), ('b', o[1], False, 'ROA = %s.' % pct(roa)), ('c', o[2], False, 'ROE = %s.' % pct(roe)),
            ('d', o[3], True, '%s &lt; %s: el activo (%s) es mayor que el patrimonio (%s) porque hay deuda.' % (pct(roa), pct(roe), f(at), f(pn))), ('e', o[4], False, 'La d es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ve', 'Ventas netas 146 000') + ', ' + u('ma', 'gastos financieros 8 240') + ', ' + u('ve', 'ingresos operativos 6 000') + ', ' + u('na', 'total pasivo 38 000') + ', ' + u('ma', 'gastos operativos 25 000') + ', ' + u('mo', 'total patrimonio 62 000') + '; ' + u('ve', 'margen bruto 48 %') + '; IR 29.5 %.'),
        paso(2, 'Estado de resultados'),
        eeff('Conexión S.A.C.', 'Estado de resultados · en soles', [('row', 'Ventas netas', vn, 'c-ing'), ('row', 'Costo de ventas (52 %)', -cvx, 'c-ccv'), ('sub', 'Utilidad bruta (48 %)', ub),
             ('row', 'Gastos operativos', -gop, 'c-gas'), ('row', 'Ingresos operativos', iop, 'c-ing'), ('sub', 'Utilidad operativa', uo), ('row', 'Gastos financieros', -gfin, 'c-gas'),
             ('sub', 'Utilidad antes de impuestos', uai), ('row', 'Impuesto a la renta (29.5 %)', -irx, 'c-gas'), ('tot', 'Utilidad neta', un)]),
        paso(3, 'ROA y ROE'),
        math('\\text{ROA}=\\frac{%s}{%s+%s}=%s\\qquad\\text{ROE}=\\frac{%s}{%s}=%s' % (fx(un, 2), fx(pt), fx(pn), f(roa * 100, 2) + '\\%', fx(un, 2), fx(pn), f(roe * 100, 2) + '\\%')),
        paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g260', sl('sl-ra-13', '13', 'Conexión S.A.C.: ROA y ROE', 2, 'EF 2026-0 · Preg. 16', 't-ra-rentab',
                   nb('Se presenta la siguiente información de la empresa Conexión S.A.C. (importes en soles): ventas netas S/ 146 000; gastos financieros S/ 8 240; ingresos operativos S/ 6 000; total pasivo S/ 38 000; gastos operativos S/ 25 000; total patrimonio S/ 62 000. Teniendo en consideración que Conexión S.A.C. maneja un margen bruto de 48 % y que la tasa del impuesto a la renta es de 29.5 %, marque la alternativa correcta:') + opts(o),
                   sol, 'd) El ROA (%s) es menor que el ROE (%s).' % (pct(roa), pct(roe))))


# =========================================================== 2025-1 y 2025-0
def s2025():
    # PC5 2025-1 Preg. 2
    cxc = (375000 - 25000, 250000 - 35000); vcr = 1320000
    pcxc = sum(cxc) / 2; rc = vcr / pcxc; dc = 360 / rc
    cxp = (370000, 250000); ccr = 675000
    pcxp = sum(cxp) / 2; rp = ccr / pcxp; dp = 360 / rp
    assert pcxc == 282500 and round(dc, 2) == 77.05 and up(dc) == 78 and pcxp == 310000 and round(dp, 2) == 165.33 and up(dp) == 166
    tdat = datos(['Partida', 'al 31/12/2023', 'al 31/12/2024'], [['Ventas totales', '1 200 000', '1 500 000'], ['Ventas al contado', '250 000', '180 000'], ['Ventas al crédito', '950 000', '1 320 000'],
                 ['Cuentas por cobrar', '375 000', '250 000'], ['Estimación de cobranza dudosa', '(25 000)', '(35 000)'], ['Cuentas por pagar', '370 000', '250 000'],
                 ['Compras totales', '650 000', '750 000'], ['Compras al contado', '65 000', '75 000'], ['Compras al crédito', '585 000', '675 000']])
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Ratios de gestión del ' + u('ma', 'año 2024') + ': días de ' + u('az', 'cuentas por cobrar') + ' y de ' + u('na', 'cuentas por pagar') + '. Los saldos de 2023 y 2024 sirven para el promedio; las ventas y compras al crédito que se usan son las de 2024.'),
        paso(2, 'Cuentas por cobrar (netas de la estimación)'),
        math('\\text{CxC netas}:\\ %s-%s=%s\\ (2023)\\qquad %s-%s=%s\\ (2024)' % (fx(375000), fx(25000), fx(cxc[0]), fx(250000), fx(35000), fx(cxc[1]))),
        math('\\text{Promedio}=%s\\qquad\\text{Rotación}=\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{%d\\ \\text{días}}' % (fx(pcxc), fx(vcr), fx(pcxc), r2(rc), f(rc, 4), f(dc, 2), up(dc))),
        paso(3, 'Cuentas por pagar'),
        math('\\text{Promedio}=\\frac{%s+%s}{2}=%s\\qquad\\text{Rotación}=\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{%d\\ \\text{días}}' % (fx(cxp[0]), fx(cxp[1]), fx(pcxp), fx(ccr), fx(pcxp), r2(rp), f(rp, 4), f(dp, 2), up(dp))),
        paso(4, 'Interpretar'),
        p('La empresa cobra en unos %d días y paga en unos %d: sus proveedores le financian bastante más tiempo del que ella da a sus clientes.' % (up(dc), up(dp))),
        p('Errores típicos: usar las ventas o compras <b>totales</b>, usar los montos de 2023 en el numerador o usar las CxC brutas (el solucionario usa las netas).')])
    add('g251', sl('sl-ra-14', '14', 'UP Mining: días de cobro y de pago', 2, 'PC5 2025-1 · Preg. 2', 't-ra-gestion',
                   nb('La empresa UP Mining S.A.C. le consulta por los ratios de gestión del año 2024: a.1) número de días de cuentas por cobrar (1 punto); b.1) número de días de cuentas por pagar (1 punto). Se le brinda la siguiente información:<br>') + nb(tdat.replace('      ', '')),
                   sol, '%d días de cobro y %d días de pago (%s y %s sin redondear).' % (up(dc), up(dp), f(dc, 2), f(dp, 2))))
    # PC5 2025-1 Preg. 3
    ac, ef, inv, cxc_, est, merc, seg, pub, pc = 790000, 70000, 80000, 255000, 15000, 320000, 45000, 35000, 665000
    assert ef + inv + cxc_ - est + merc + seg + pub == ac
    lc, la = ac / pc, (ef + inv + cxc_ - est) / pc
    assert round(lc, 2) == 1.19 and round(la, 2) == 0.59
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('az', 'Liquidez corriente') + ' (0.5 puntos) y ' + u('az', 'liquidez ácida') + ' (0.5 puntos) al 31/12/2024.'),
        paso(2, 'Liquidez corriente'),
        math(frac(fx(ac), fx(pc), r2(lc), True)),
        paso(3, 'Liquidez ácida (fórmula del curso)'),
        math('\\frac{%s+%s+(%s-%s)}{%s}=\\frac{%s}{%s}=\\am{%s}' % (fx(ef), fx(inv), fx(cxc_), fx(est), fx(pc), fx(ef + inv + cxc_ - est), fx(pc), r2(la))),
        p('Quedan fuera las mercaderías y los dos gastos pagados por adelantado. Con «AC − mercaderías» saldría %s, que no es el criterio del curso.' % r2((ac - merc) / pc)),
        paso(4, 'Interpretar'),
        p('Cubre su pasivo corriente %s veces con todo el activo corriente, pero sin vender inventario solo cubriría el %s: depende de vender la mercadería.' % (r2(lc), pct(la, 0)))])
    add('g251', sl('sl-ra-15', '15', 'UP Silver: liquidez corriente y ácida', 1, 'PC5 2025-1 · Preg. 3', 't-ra-liquidez',
                   nb('UP Silver Corporation S.A.C. le solicita determinar los ratios de liquidez al 31/12/2024: a) liquidez corriente (0.5 puntos); b) liquidez ácida (0.5 puntos). Total activo corriente 790 000; efectivo 70 000; inversiones (corto plazo) 80 000; cuentas por cobrar comerciales 255 000; estimación de cobranza dudosa (15 000); mercaderías 320 000; seguro pagado por adelantado 45 000; publicidad pagada por adelantado 35 000; total pasivo corriente 665 000.'),
                   sol, 'Liquidez corriente %s; liquidez ácida %s.' % (r2(lc), r2(la))))
    # EF 2025-1 Preg. 11
    Y = {2023: dict(ac=583000, ef=45000, inv=38000, cxc=195000, est=10000, pc=675000), 2024: dict(ac=790000, ef=70000, inv=80000, cxc=255000, est=15000, pc=665000)}
    for d in Y.values():
        d['lc'] = d['ac'] / d['pc']; d['la'] = (d['ef'] + d['inv'] + d['cxc'] - d['est']) / d['pc']; d['lb'] = (d['ef'] + d['inv']) / d['pc']
    vlc = Y[2024]['lc'] / Y[2023]['lc'] - 1; vla = Y[2024]['la'] / Y[2023]['la'] - 1; vlb = Y[2024]['lb'] / Y[2023]['lb'] - 1
    assert up(vlc * 100) == 38
    o = ['En el año 2024, el ratio de liquidez corriente decreció en 38 %.', 'En el año 2024, el ratio de liquidez ácida se incrementó en 30 %.', 'En el año 2024, el ratio de liquidez corriente se incrementó en 38 %.', 'En el año 2025, el ratio de liquidez absoluta se incrementó en 38 %.', 'Ninguna alternativa es correcta.']
    rows = [('a', o[0], False, 'No decreció: subió.'), ('b', o[1], False, 'La ácida subió %s, no 30 %%.' % pct(vla)), ('c', o[2], True, '%s → 38 %% al entero superior.' % pct(vlc)),
            ('d', o[3], False, 'No hay datos de 2025 (en 2024 la absoluta subió %s).' % pct(vlb)), ('e', o[4], False, 'La c es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Saldos de ' + u('az', '2023') + ' y ' + u('az', '2024') + ' de Saberes S.A.C. Calcular los ratios de liquidez y su ' + u('mo', 'variación') + ' (análisis horizontal de un ratio), redondeando al entero superior.'),
        paso(2, 'Los tres ratios en cada año'),
        datos(['Ratio', '2023', '2024', 'Variación'], [['Liquidez corriente', r2(Y[2023]['lc']), r2(Y[2024]['lc']), pct(vlc)], ['Liquidez ácida', r2(Y[2023]['la']), r2(Y[2024]['la']), pct(vla)], ['Liquidez absoluta', r2(Y[2023]['lb']), r2(Y[2024]['lb']), pct(vlb)]]),
        math('\\%%\\ \\text{variación LC}=\\frac{%s-%s}{%s}=%s\\%%\\to\\am{38\\%%}' % (f(Y[2024]['lc'], 4), f(Y[2023]['lc'], 4), f(Y[2023]['lc'], 4), f(vlc * 100, 2))),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g251', sl('sl-ra-16', '16', 'Saberes S.A.C.: variación de la liquidez', 2, 'EF 2025-1 · Preg. 11', 't-ra-liquidez t-ra-horizontal',
                   nb('La empresa Saberes S.A.C. le muestra la siguiente información (2023 y 2024): total activo corriente 583 000 y 790 000; efectivo 45 000 y 70 000; inversiones (corto plazo) 38 000 y 80 000; cuentas por cobrar comerciales 195 000 y 255 000; estimación de cobranza dudosa (10 000) y (15 000); mercaderías 270 000 y 320 000; seguro pagado por adelantado 25 000 y 45 000; publicidad pagada por adelantado 20 000 y 35 000; total pasivo corriente 675 000 y 665 000. Marque la alternativa correcta luego de calcular los ratios de liquidez. Considere que el resultado debe redondearse al entero superior inmediato.') + opts(o),
                   sol, 'c) La liquidez corriente subió %s (≈ 38 %%).' % pct(vlc)))
    # EF 2025-1 Preg. 12
    c22, c23 = 275000 - 35000, 350000 - 45000; vcr = 1100000; pc_ = (c22 + c23) / 2; rc = vcr / pc_; dc = 360 / rc
    p22, p23 = 380000, 175000; ccr = 875000; pp = (p22 + p23) / 2; rp = ccr / pp; dpg = 360 / rp
    assert up(dc) == 90 and up(dpg) == 115
    o = ['El número promedio de días por cobrar y por pagar son exactamente iguales.', 'El plazo promedio de cobro es de 90 días y el de pago asciende a 115 días.', 'El plazo promedio de pago es de 90 días y el de cobro es de 115 días.', 'El plazo promedio de cobro es de 80 días y el de pago es de 110 días.', 'Ninguna alternativa es correcta.']
    rows = [('a', o[0], False, 'Son 90 y 115.'), ('b', o[1], True, '%s → 90 y %s → 115.' % (f(dc, 2), f(dpg, 2))), ('c', o[2], False, 'Está invertido.'), ('d', o[3], False, 'No coincide con el cálculo.'), ('e', o[4], False, 'La b es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Ratios de gestión de ' + u('ma', '2023') + ': se usan las ' + u('ve', 'ventas al crédito de 2023') + ', las ' + u('na', 'compras al crédito de 2023') + ' y el promedio de los saldos 2022-2023. Redondeo al entero superior.'),
        paso(2, 'Cobro (CxC netas)'),
        math('\\text{Promedio}=\\frac{%s+%s}{2}=%s\\qquad\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{90}' % (fx(c22), fx(c23), fx(pc_), fx(vcr), fx(pc_), r2(rc), f(rc, 4), f(dc, 2))),
        paso(3, 'Pago'),
        math('\\text{Promedio}=\\frac{%s+%s}{2}=%s\\qquad\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{115}' % (fx(p22), fx(p23), fx(pp), fx(ccr), fx(pp), r2(rp), f(rp, 4), f(dpg, 2))),
        paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g251', sl('sl-ra-17', '17', 'Conocimiento S.A.C.: plazos de cobro y de pago', 2, 'EF 2025-1 · Preg. 12', 't-ra-gestion',
                   nb('La empresa Conocimiento S.A.C. le muestra la siguiente información (2022 y 2023): ventas al contado 175 000 y 150 000; ventas al crédito 850 000 y 1 100 000; cuentas por cobrar comerciales 275 000 y 350 000; estimación de cobranza dudosa (35 000) y (45 000); cuentas por pagar comerciales 380 000 y 175 000; compras al contado 105 000 y 125 000; compras al crédito 785 000 y 875 000. Marque la alternativa correcta luego de calcular los ratios de gestión para el año 2023. Redondee al entero superior inmediato.') + opts(o),
                   sol, 'b) Cobro en 90 días y pago en 115 días.', goto='sl-ra-14', goto_label='Parecido a la PC5 2025-1 →'))
    # EF 2025-1 Preg. 13
    A = {2022: (1000000, 350000, 100000, 80000, 40000), 2023: (900000, 200000, 95000, 90000, 45000), 2024: (1200000, 400000, 110000, 100000, 55000)}
    rr = {k: dict(roec=v[2] / v[4], roe=v[2] / v[3], mn=v[2] / v[0]) for k, v in A.items()}
    assert rr[2022]['roec'] > rr[2023]['roec'] > rr[2024]['roec']
    o = ['El ROE específico ha variado en forma ascendente del 2022 al 2024.', 'El margen neto del 2024 es del 12 %.', 'El ROE específico ha experimentado un decrecimiento desde 2022 hasta el 2024.', 'El ROE se mantiene igual en todos los periodos pese a la variación de las ventas.', 'Ninguna alternativa es correcta.']
    rows = [('a', o[0], False, 'Baja todos los años.'), ('b', o[1], False, 'Margen neto 2024 = %s.' % pct(rr[2024]['mn'])), ('c', o[2], True, '%s → %s → %s.' % tuple(pct(rr[k]['roec']) for k in (2022, 2023, 2024))),
            ('d', o[3], False, 'ROE: %s, %s y %s.' % tuple(pct(rr[k]['roe']) for k in (2022, 2023, 2024))), ('e', o[4], False, 'La c es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Ventas, utilidad operativa, ' + u('ma', 'utilidad neta') + ', ' + u('mo', 'patrimonio') + ' y ' + u('mo', 'capital social') + ' de 2022, 2023 y 2024.'),
        paso(2, 'Ratios de cada año'),
        datos(['Ratio', '2022', '2023', '2024'], [['ROE específico (UN ÷ capital social)'] + [pct(rr[k]['roec']) for k in A], ['ROE (UN ÷ patrimonio)'] + [pct(rr[k]['roe']) for k in A], ['Margen neto'] + [pct(rr[k]['mn']) for k in A]]),
        p('La utilidad neta sube en 2024, pero el capital social crece más (de 45 000 a 55 000): por eso el ROE específico baja.'.replace(' 0', '&nbsp;0')),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g251', sl('sl-ra-18', '18', 'Alpes S.A.C.: ROE específico en tres años', 1, 'EF 2025-1 · Preg. 13', 't-ra-rentab t-ra-horizontal',
                   nb('La compañía minera Alpes S.A.C. le muestra la siguiente información (2022, 2023, 2024): ventas 1 000 000, 900 000 y 1 200 000; utilidad operativa 350 000, 200 000 y 400 000; utilidad neta 100 000, 95 000 y 110 000; patrimonio 80 000, 90 000 y 100 000; capital social 40 000, 45 000 y 55 000. En relación a los ratios de rentabilidad, marque la alternativa correcta:') + opts(o),
                   sol, 'c) El ROE específico decrece: %s, %s y %s.' % tuple(pct(rr[k]['roec']) for k in (2022, 2023, 2024))))
    # EF 2025-1 Preg. 14
    cv = {2022: 750000, 2023: 850000, 2024: 950000}; inv = {2022: 120000, 2023: 90000, 2024: 85000}
    ri = {k: cv[k] / ((inv[k - 1] + inv[k]) / 2) for k in (2023, 2024)}
    assert ri[2024] > ri[2023]
    o = ['En el año 2024, el ratio de rotación de inventarios disminuyó.', 'El año 2023 tiene un mejor ratio de rotación de inventarios que el año 2024.', 'En el año 2024, el ratio de rotación de inventarios se incrementó.', 'Durante los años 2023 y 2024, el ratio de rotación de inventarios se mantuvo constante.', 'Ninguna alternativa es correcta.']
    rows = [('a', o[0], False, 'Aumentó.'), ('b', o[1], False, '2023 rota %s veces, menos que 2024.' % r2(ri[2023])), ('c', o[2], True, '%s → %s veces.' % (r2(ri[2023]), r2(ri[2024]))), ('d', o[3], False, 'Cambió.'), ('e', o[4], False, 'La c es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect(u('ma', 'Costo de ventas') + ' e ' + u('az', 'inventario de mercadería') + ' de 2022, 2023 y 2024. Rotación de inventarios de 2023 y 2024. El saldo de 2022 solo sirve para el promedio de 2023.'),
        paso(2, 'Rotación de cada año'),
        math('2023:\\ \\frac{%s}{(%s+%s)/2}=\\frac{%s}{%s}=%s\\qquad 2024:\\ \\frac{%s}{(%s+%s)/2}=\\frac{%s}{%s}=%s' % (fx(cv[2023]), fx(inv[2022]), fx(inv[2023]), fx(cv[2023]), fx((inv[2022] + inv[2023]) / 2), r2(ri[2023]), fx(cv[2024]), fx(inv[2023]), fx(inv[2024]), fx(cv[2024]), fx((inv[2023] + inv[2024]) / 2), r2(ri[2024]))),
        p('En días: %s (2023) y %s (2024). Vende su inventario más rápido: mejoró la gestión.' % (f(360 / ri[2023], 2), f(360 / ri[2024], 2))),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g251', sl('sl-ra-19', '19', 'Visto S.A.C.: rotación de inventarios', 1, 'EF 2025-1 · Preg. 14', 't-ra-gestion',
                   nb('La compañía Visto S.A.C. le solicita determinar la rotación de inventarios de los años 2023 y 2024. Costo de ventas: 750 000 (2022), 850 000 (2023) y 950 000 (2024); inventario de mercadería: 120 000, 90 000 y 85 000. Marque la alternativa correcta:') + opts(o),
                   sol, 'c) Se incrementó: %s → %s veces.' % (r2(ri[2023]), r2(ri[2024]))))
    # EF 2025-0 Preg. 9
    ac0, anc0, pc0, pnc0, pn0, ap = 350000, 250000, 350000, 150000, 100000, 300000
    assert ac0 + anc0 == pc0 + pnc0 + pn0
    lc0, lc1 = ac0 / pc0, (ac0 + ap) / pc0; e0, e1 = (pc0 + pnc0) / pn0, (pc0 + pnc0) / (pn0 + ap)
    o = ['Cambió el ratio de liquidez absoluta.', 'No cambió el ratio de liquidez corriente.', 'Cambió el ratio de endeudamiento patrimonial.', 'Cambió el ratio de liquidez ácida.']
    rows = [('a', o[0], False, 'Es verdadera (el efectivo sube 300 000): no es la que se busca.'.replace(' 0', '&nbsp;0')), ('b', o[1], True, 'Es <b>falsa</b>: la liquidez corriente pasa de %s a %s.' % (r2(lc0), r2(lc1))),
            ('c', o[2], False, 'Es verdadera: de %s a %s.' % (r2(e0), r2(e1))), ('d', o[3], False, 'Es verdadera: el efectivo está en el numerador de la ácida.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Recibe un ' + u('mo', 'aporte de capital en efectivo por S/ 300 000') + '. ¿Qué afirmación es ' + u('ma', 'incorrecta') + '?'),
        paso(2, 'Qué cambia con el aporte'),
        p('Asiento: Efectivo (activo corriente) al debe y Capital (patrimonio) al haber. Sube el activo corriente y el patrimonio; el pasivo no cambia.'),
        math('\\text{LC}:\\ \\frac{%s}{%s}=%s\\to\\frac{%s}{%s}=%s\\qquad\\text{Endeudamiento}:\\ \\frac{%s}{%s}=%s\\to\\frac{%s}{%s}=%s' % (fx(ac0), fx(pc0), r2(lc0), fx(ac0 + ap), fx(pc0), r2(lc1), fx(pc0 + pnc0), fx(pn0), r2(e0), fx(pc0 + pnc0), fx(pn0 + ap), r2(e1))),
        paso(3, 'Revisar cada alternativa'), alts(rows, 'Afirmación')])
    add('g250', sl('sl-ra-20', '20', 'Las verdes: efecto de un aporte de capital', 2, 'EF 2025-0 · Preg. 9', 't-ra-liquidez t-ra-solvencia',
                   nb('El gerente financiero, al ver que el ratio de liquidez corriente de la empresa «Las verdes» es muy bajo en comparación con las demás empresas de su industria, recibe un aporte de capital en efectivo por S/ 300 000. Inicialmente: total activo corriente 350 000; total activo no corriente 250 000; total pasivo corriente 350 000; total pasivo no corriente 150 000; total patrimonio 100 000. Respecto a la situación de la empresa después del aporte, marque la respuesta incorrecta:') + opts(o),
                   sol, 'b) Es falso que no cambió la liquidez corriente: sube de %s a %s.' % (r2(lc0), r2(lc1))))


# =========================================================== 2024-2
def s2024_2():
    o = ['El análisis horizontal permite realizar una comparación del desempeño de una empresa, así como su situación financiera en un mismo periodo.', 'El análisis vertical permite conocer la relación entre las cuentas de un estado financiero en diferentes periodos.',
         'Los ratios de liquidez muestran la capacidad de la empresa para cumplir obligaciones de largo plazo con recursos de corto plazo.', 'Los ratios de solvencia muestran la autonomía de la empresa, es decir, si se encuentra endeudada y si cuenta con el respaldo suficiente para hacer frente a sus obligaciones contraídas.']
    rows = [('a', o[0], False, 'Describe el análisis <b>vertical</b> (mismo periodo).'), ('b', o[1], False, 'Describe el análisis <b>horizontal</b> (diferentes periodos).'), ('c', o[2], False, 'La liquidez es de corto plazo.'), ('d', o[3], True, 'Es la definición de solvencia.')]
    add('g242', sl('sl-ra-21', '21', 'Afirmaciones cruzadas sobre el análisis', 1, 'PC5 2024-2 · Preg. 3', 't-ra-vertical t-ra-horizontal t-ra-solvencia', 'Marque la afirmación correcta según corresponda:' + opts(o),
                   '\n'.join([paso(1, 'Leer el enunciado'), lect('Marque la afirmación ' + u('ve', 'correcta') + '.'), p('En a) y b) se intercambiaron los nombres: el vertical es el del mismo periodo y el horizontal el de diferentes periodos.'), paso(2, 'Revisar cada alternativa'), alts(rows, 'Afirmación')]),
                   'd) La de los ratios de solvencia.', goto='sl-ra-8', goto_label='Misma pregunta en la PC5 2026-0 →'))
    # Preg. 5 ROE (igual al EF 2023-2 Preg. 15)
    T = {'Toyotan S.A.C.': (9000, 1500, 4500, 3000), 'Nissam S.A.C.': (6000, 1200, 4000, 2000), 'Mitsubizhi S.A.C.': (3000, 600, 1500, 500)}
    roe = {k: v[1] / v[3] for k, v in T.items()}
    assert max(roe, key=roe.get) == 'Mitsubizhi S.A.C.'
    o = ['El mejor rendimiento sobre la inversión es de Nissam S.A.C.', 'El mejor rendimiento sobre la inversión es de Toyotan S.A.C.', 'El mejor rendimiento sobre la inversión es de Mitsubizhi S.A.C.', 'El mejor nivel de ventas es de Mitsubizhi S.A.C.']
    rows = [('a', o[0], False, 'ROE %s.' % pct(roe['Nissam S.A.C.'], 0)), ('b', o[1], False, 'ROE %s, aunque tenga la mayor utilidad en soles.' % pct(roe['Toyotan S.A.C.'], 0)), ('c', o[2], True, 'ROE %s.' % pct(roe['Mitsubizhi S.A.C.'], 0)), ('d', o[3], False, 'Mitsubizhi vende lo menos (3 000); Toyotan lo más.'.replace(' 0', '&nbsp;0'))]
    tab = datos(['Partidas', 'Toyotan S.A.C.', 'Nissam S.A.C.', 'Mitsubizhi S.A.C.'], [['Ventas netas'] + [f(v[0]) for v in T.values()], ['Utilidad neta'] + [f(v[1]) for v in T.values()], ['Activo total'] + [f(v[2]) for v in T.values()], ['Patrimonio neto'] + [f(v[3]) for v in T.values()]])
    sol = '\n'.join([paso(1, 'Leer el enunciado'), lect('Futuro inversionista: comparar el rendimiento sobre la inversión ' + u('mo', 'aplicando el ROE') + ' (utilidad neta ÷ patrimonio neto).'),
                     paso(2, 'ROE de cada empresa'), datos(['Empresa', 'UN ÷ patrimonio', 'ROE'], [[k, '%s ÷ %s' % (f(v[1]), f(v[3])), pct(roe[k], 0)] for k, v in T.items()], num_cols=(2,)),
                     p('El inversionista mira cuánto rinde cada sol que pone en el patrimonio, no el tamaño de la utilidad ni de las ventas.'), paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g242', sl('sl-ra-22', '22', 'Toyotan, Nissam y Mitsubizhi: ROE', 1, 'PC5 2024-2 · Preg. 5 · EF 2023-2 · Preg. 15', 't-ra-rentab',
                   'Teniendo en cuenta la siguiente información expresada en miles de soles, marque la alternativa correcta, si usted es un futuro inversionista (para este caso aplique el ROE):<br>' + tab.replace('      ', '') + opts(o),
                   sol, 'c) Mitsubizhi S.A.C. (ROE 120 %).'))
    # Preg. 6 (liquidez, otra versión de la PC5 2026-0 Preg. 16)
    E = {'Expiloto S.A.C.': (2000, 6000, 10000, 2000), 'Piloto en curso S.A.C.': (1500, 4000, 8000, 4000), 'Piloto retirado S.A.C.': (1000, 3000, 9000, 6000)}
    calc = {k: (at - anc, pt - pnc, (at - anc) / (pt - pnc)) for k, (pnc, pt, at, anc) in E.items()}
    assert max(calc, key=lambda k: calc[k][2]) == 'Expiloto S.A.C.'
    o = ['Expiloto S.A.C. tiene la mejor posición de liquidez.', 'Piloto en curso S.A.C. tiene la mejor posición de liquidez.', 'Piloto retirado S.A.C. tiene la mejor posición de liquidez.', 'No se puede determinar con la información mostrada.']
    rows = [('a', o[0], True, 'Liquidez %s, la mayor.' % r2(calc['Expiloto S.A.C.'][2])), ('b', o[1], False, 'Liquidez %s.' % r2(calc['Piloto en curso S.A.C.'][2])), ('c', o[2], False, 'Liquidez %s.' % r2(calc['Piloto retirado S.A.C.'][2])), ('d', o[3], False, 'Sí se puede: AC y PC salen por diferencia.')]
    tab = datos(['Partidas', 'Expiloto S.A.C.', 'Piloto en curso S.A.C.', 'Piloto retirado S.A.C.'], [['Pasivo no corriente'] + [f(v[0]) for v in E.values()], ['Total pasivo'] + [f(v[1]) for v in E.values()], ['Total activo'] + [f(v[2]) for v in E.values()], ['Activo no corriente'] + [f(v[3]) for v in E.values()]])
    sol = '\n'.join([paso(1, 'Leer el enunciado'), lect('Mismos rubros que en la PC5 2026-0, ' + u('ma', 'con otras cifras') + '. AC = AT − ANC; PC = PT − PNC.'),
                     paso(2, 'Liquidez corriente'), datos(['Empresa', 'AC', 'PC', 'Liquidez corriente'], [[k, f(v[0]), f(v[1]), r2(v[2])] for k, v in calc.items()]),
                     paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g242', sl('sl-ra-23', '23', 'Expiloto y Pilotos: liquidez (otra versión)', 1, 'PC5 2024-2 · Preg. 6', 't-ra-liquidez',
                   'Teniendo en cuenta la siguiente información expresada en miles de soles, marque la alternativa correcta, si usted es un futuro inversionista:<br>' + tab.replace('      ', '') + opts(o),
                   sol, 'a) Expiloto S.A.C. (2.00).', goto='sl-ra-9', goto_label='Versión de la PC5 2026-0 →'))
    # Preg. 12
    o = ['Si el CIF real es mayor al CIF aplicado, entonces tendremos un CIF sobreaplicado.', 'Si el CIF real es menor al CIF aplicado, entonces tendremos un CIF subaplicado.', 'La rotación de cuentas por pagar indica cuántas veces en un periodo los inventarios logran rotar del almacén.', 'En el marco de solicitud de un préstamo corporativo al banco, conviene que el nivel de endeudamiento patrimonial de la empresa sea el menor posible.']
    rows = [('a', o[0], False, 'Real &gt; aplicado es <b>sub</b>aplicación: se aplicó menos de lo que se gastó.'), ('b', o[1], False, 'Real &lt; aplicado es <b>sobre</b>aplicación.'), ('c', o[2], False, 'Eso es la rotación de <b>inventarios</b>; la de CxP mide cuántas veces se paga a los proveedores.'),
            ('d', o[3], True, 'Un banco presta con más confianza a quien tiene poca deuda por cada sol de patrimonio.')]
    add('g242', sl('sl-ra-24', '24', 'CIF, rotación de CxP y endeudamiento', 1, 'PC5 2024-2 · Preg. 12', 't-ra-solvencia t-ra-gestion', 'Marque la afirmación correcta según corresponda.' + opts(o),
                   '\n'.join([paso(1, 'Leer el enunciado'), lect('Marque la afirmación ' + u('ve', 'correcta') + '. Mezcla costos (CIF) y ratios.'), paso(2, 'Revisar cada alternativa'), alts(rows, 'Afirmación')]), 'd) Conviene el menor endeudamiento patrimonial posible.'))
    # Preg. 14-16
    vcr, ci, cf = 450000, 125000, 99000; pr = (ci + cf) / 2; rc = vcr / pr; dc = 360 / rc
    ccr, pi, pf = 1500000, 125000, 356500; pp = (pi + pf) / 2; rp = ccr / pp; dp = 360 / rp
    cvt, ii, if_ = 3250000, 375000, 280000; pinv = (ii + if_) / 2; ri = cvt / pinv; di = 360 / ri
    assert round(dc) == 90 and round(dp) == 58 and round(di) == 36
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Tres preguntas con 360 días: ' + u('az', 'periodo promedio de cobro') + ' (ventas al contado 750 000 y ' + u('ve', 'al crédito 450 000') + '), ' + u('na', 'periodo promedio de pago') + ' (compras al contado 850 000 y ' + u('na', 'al crédito 1 500 000') + ') y ' + u('ma', 'días de inventario') + ' (costo de ventas total 3 250 000).'),
        paso(2, 'Pregunta 14: cobro'),
        math('\\frac{%s+%s}{2}=%s\\qquad\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{90\\ \\text{días}}' % (fx(ci), fx(cf), fx(pr), fx(vcr), fx(pr), r2(rc), f(rc, 4), f(dc, 2))),
        paso(3, 'Pregunta 15: pago'),
        math('\\frac{%s+%s}{2}=%s\\qquad\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{58\\ \\text{días}}' % (fx(pi), fx(pf), fx(pp), fx(ccr), fx(pp), r2(rp), f(rp, 4), f(dp, 2))),
        paso(4, 'Pregunta 16: inventarios'),
        math('\\frac{%s+%s}{2}=%s\\qquad\\frac{%s}{%s}=%s\\qquad\\frac{360}{%s}=%s\\to\\am{36\\ \\text{días}}' % (fx(ii), fx(if_), fx(pinv), fx(cvt), fx(pinv), r2(ri), f(ri, 4), f(di, 2))),
        p('En la 16 el enunciado separa un «costo de ventas al crédito» (750 000) y «al contado» (2 500 000): el costo de ventas no se divide así; se usa el total.'.replace(' 0', '&nbsp;0').replace('750 000', '750&nbsp;000')),
        paso(5, 'Revisar las alternativas'),
        p('Las lecturas equivocadas más comunes tampoco dan ninguna de las otras alternativas: con ventas totales el cobro sale %s días; con compras totales el pago sale %s; con el «costo al crédito» los días de inventario salen %s y con el «costo al contado», %s.' % (f(360 / (1200000 / pr), 2), f(360 / (2350000 / pp), 2), f(360 / (750000 / pinv), 2), f(360 / (2500000 / pinv), 2))),
        datos(['Pregunta', 'Alternativa correcta', 'Otras alternativas', 'Por qué no'], [['14 (cobro)', 'c) 90 días', 'a) 70, b) 85, d) 105', 'Ninguna sale de la fórmula, ni siquiera con un error típico.'],
              ['15 (pago)', 'b) 58 días', 'a) 56, c) 85, d) 60', '56 y 60 están cerca, pero el cálculo da %s → 58. 85 no sale de ninguna lectura.' % f(dp, 2)],
              ['16 (inventario)', 'a) 36 días', 'b) 26, c) 30, d) 46', 'Con el costo total da %s → 36; 46 se acerca a usar solo el costo al contado (%s), que es un error.' % (f(di, 2), f(360 / (2500000 / pinv), 2))]])])
    add('g242', sl('sl-ra-25', '25', 'Días de cobro, de pago y de inventario', 1, 'PC5 2024-2 · Preg. 14, 15 y 16', 't-ra-gestion',
                   nb('Considere un año de 360 días. <b>14.</b> ¿A cuánto asciende el periodo promedio de cobro? Ventas al contado 750 000; ventas al crédito 450 000; saldo inicial de cuentas por cobrar 125 000; saldo final 99 000. (a) 70 días; b) 85 días; c) 90 días; d) 105 días.) <b>15.</b> ¿A cuánto asciende el periodo promedio de pago? Compras al contado 850 000; compras al crédito 1 500 000; saldo inicial de cuentas por pagar 125 000; saldo final 356 500. (a) 56 días; b) 58 días; c) 85 días; d) 60 días.) <b>16.</b> ¿A cuánto asciende el número de días de rotación de inventarios? Costo de ventas al crédito 750 000; costo de ventas al contado 2 500 000; costo de ventas total 3 250 000; inventario inicial 375 000; inventario final 280 000. (a) 36 días; b) 26 días; c) 30 días; d) 46 días.)'),
                   sol, '14: c) 90 días. 15: b) 58 días. 16: a) 36 días.'))


# =========================================================== 2024-1 y 2024-0
def s2024():
    # PC5 2024-1 Preg. 2 (mensual)
    e1 = dict(v=740000, ci=360000, cf=415000, c=480000, pi=60000, pf=70000)
    e2 = dict(v=900000, ci=180000, cf=120000, c=340000, pi=70000, pf=90000)
    for d in (e1, e2):
        d['rc'] = d['v'] / ((d['ci'] + d['cf']) / 2); d['dc'] = 30 / d['rc']; d['rp'] = d['c'] / ((d['pi'] + d['pf']) / 2); d['dp'] = 30 / d['rp']
    assert e2['dc'] < e1['dc'] and e2['dp'] > e1['dp']
    rows = [['Rotación de CxC', r2(e1['rc']), r2(e2['rc'])], ['Días de cobro (30 ÷ rotación)', f(e1['dc'], 2), f(e2['dc'], 2)], ['Rotación de CxP', r2(e1['rp']), r2(e2['rp'])], ['Días de pago', f(e1['dp'], 2), f(e2['dp'], 2)]]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Datos de ' + u('ma', 'un mes (enero): un mes tiene 30 días') + '. ¿Qué empresa tiene mejor gestión de ' + u('az', 'cobranzas') + '? ¿Y de ' + u('na', 'pagos') + '?'),
        paso(2, 'Rotaciones y días'),
        datos(['', 'Empresa 1', 'Empresa 2'], rows),
        paso(3, 'Interpretar'),
        p('<b>Cobranzas:</b> la Empresa 2 cobra en %s días frente a %s: cobra antes. <b>Pagos:</b> la Empresa 2 paga a los %s días y la Empresa 1 a los %s: la Empresa 2 aprovecha más el crédito de sus proveedores (mejor gestión de pagos).' % (f(e2['dc'], 2), f(e1['dc'], 2), f(e2['dp'], 2), f(e1['dp'], 2)))])
    add('g241', sl('sl-ra-26', '26', 'Dos empresas: gestión de cobranzas y de pagos (un mes)', 2, 'PC5 2024-1 · Preg. 2', 't-ra-gestion',
                   nb('Información de dos empresas del mismo rubro (en soles; considere que un mes tiene 30 días). Ventas al crédito de enero: 740 000 y 900 000; cuentas por cobrar comerciales al 01/01/2024: 360 000 y 180 000; al 31/01/2024: 415 000 y 120 000; compras al crédito: 480 000 y 340 000; cuentas por pagar comerciales al 01/01/2024: 60 000 y 70 000; al 31/01/2024: 70 000 y 90 000. a) ¿Qué empresa tiene una mejor gestión de cobranzas? (1 punto) b) ¿Qué empresa tiene una mejor gestión de pagos? (1 punto)'),
                   sol, 'a) La Empresa 2 (cobra en %s días). b) La Empresa 2 (paga en %s días, más tarde que la Empresa 1).' % (f(e2['dc'], 2), f(e2['dp'], 2)),
                   err='<b>En el solucionario:</b> redondea las rotaciones a enteros (2, 6, 7 y 4) antes de dividir y obtiene 15, 5, 4 y 8 días. Sin redondear: %s, %s, %s y %s días. Las conclusiones no cambian.' % (f(e1['dc'], 2), f(e2['dc'], 2), f(e1['dp'], 2), f(e2['dp'], 2))))
    # PC5 2024-1 Preg. 4
    pc, plp, pn, cap, prest = 5000, 20000, 30000, 20000, 20000
    e0, e1_ = (pc + plp) / pn, (pc + plp + prest) / pn
    assert e1_ == 1.5
    o = ['El ratio de endeudamiento patrimonial se mantiene.', 'El nuevo ratio de endeudamiento patrimonial es de 1.5.', 'El nuevo ratio de endeudamiento patrimonial es de 0.9.', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'Cambia de %s a %s por el préstamo.' % (r2(e0), r2(e1_))), ('b', o[1], True, '%s ÷ %s = 1.5.' % (f(pc + plp + prest), f(pn))), ('c', o[2], False, 'Saldría si se sumara la capitalización al patrimonio (45 000 ÷ 50 000): la capitalización no aumenta el patrimonio.'.replace(' 0', '&nbsp;0')), ('d', o[3], False, 'La b es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Inside Out SAC: AC 6 000, ANC 49 000; ' + u('na', 'pasivo de corto plazo 5 000') + ', ' + u('na', 'de largo plazo 20 000') + '; ' + u('mo', 'patrimonio 30 000') + '. Hace una ' + u('mo', 'capitalización de utilidades por S/ 20 000') + ' y pide un ' + u('na', 'préstamo de LP de S/ 20 000') + '.'),
        paso(2, 'Efecto de cada operación'),
        p('<b>Capitalización de utilidades:</b> resultados acumulados (Pn) al debe y capital social (Pn) al haber. Es un cambio <b>dentro</b> del patrimonio: el total sigue en %s. <b>Préstamo:</b> efectivo (Act) al debe y préstamo por pagar LP (Pas) al haber: el pasivo sube a %s.' % (f(pn), f(pc + plp + prest))),
        math('\\text{Antes}:\\ \\frac{%s}{%s}=%s\\qquad\\text{Después}:\\ \\frac{%s}{%s}=\\am{%s}' % (fx(pc + plp), fx(pn), r2(e0), fx(pc + plp + prest), fx(pn), f(e1_, 1))),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g241', sl('sl-ra-27', '27', 'Capitalización y préstamo: endeudamiento patrimonial', 2, 'PC5 2024-1 · Preg. 4', 't-ra-solvencia',
                   nb('La empresa «Inside Out SAC» presenta: activos corrientes 6 000; activos no corrientes 49 000; total activos 55 000; pasivo de corto plazo 5 000; pasivo de largo plazo 20 000; patrimonio neto 30 000. Si la empresa decide realizar una capitalización de utilidades por S/ 20 000 y solicita un préstamo al banco de LP de S/ 20 000, ¿qué se puede decir del ratio de endeudamiento patrimonial?') + opts(o),
                   sol, 'b) El nuevo endeudamiento patrimonial es 1.5.'))
    # PC5 2024-1 Preg. 5
    Y = {2023: (7500, 5000, 950, 500, 310), 2024: (9400, 7200, 950, 500, 221)}
    m = {}
    for k, (vn, cv, go, gf, ir) in Y.items():
        ub = vn - cv; uo = ub - go; un = uo - gf - ir
        m[k] = dict(ub=ub, uo=uo, un=un, mb=ub / vn, mo=uo / vn, mn=un / vn)
    assert m[2023]['un'] == 740 and m[2024]['un'] == 529 and round(m[2024]['mo'], 3) == 0.133 and round(m[2023]['mn'], 3) != 0.105
    o = ['El margen neto en el 2023 es 0.105.', 'El margen operativo en 2024 es 0.133.', 'a) y b).', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'MN 2023 = 740 ÷ 7 500 = %s.' % f(m[2023]['mn'], 4)), ('b', o[1], True, 'MO 2024 = 1 250 ÷ 9 400 = %s.' % f(m[2024]['mo'], 4)), ('c', o[2], False, 'La a es falsa.'), ('d', o[3], False, 'La b es correcta.')]
    rows = [tuple(nb(x) if isinstance(x, str) else x for x in r) for r in rows]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('2023: ' + u('ve', 'ventas netas 7 500') + ', costo de ventas 5 000, gastos operativos 950, financieros 500, IR 310. 2024: ' + u('ve', 'ventas netas 9 400') + ', costo 7 200, gastos operativos 950, financieros 500, IR 221. La utilidad neta es la incógnita.'),
        paso(2, 'Utilidades y márgenes'),
        datos(['', '2023', '2024'], [['Utilidad bruta', f(m[2023]['ub']), f(m[2024]['ub'])], ['Utilidad operativa', f(m[2023]['uo']), f(m[2024]['uo'])], ['Utilidad neta', f(m[2023]['un']), f(m[2024]['un'])],
              ['Margen bruto', f(m[2023]['mb'], 4), f(m[2024]['mb'], 4)], ['Margen operativo', f(m[2023]['mo'], 4), f(m[2024]['mo'], 4)], ['Margen neto', f(m[2023]['mn'], 4), f(m[2024]['mn'], 4)]]),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    add('g241', sl('sl-ra-28', '28', 'Márgenes de dos años con la utilidad neta como incógnita', 1, 'PC5 2024-1 · Preg. 5', 't-ra-rentab',
                   nb('A partir de la información de los años 2023 y 2024 (2023: costo de ventas −5 000, ventas netas 7 500, gastos operativos −950, gastos financieros −500, impuesto a la renta −310, utilidad neta ¿X?; 2024: costo de ventas −7 200, ventas netas 9 400, gastos operativos −950, gastos financieros −500, impuesto a la renta −221, utilidad neta ¿X?), marque la alternativa correcta:') + opts(o),
                   sol, 'b) El margen operativo de 2024 es 0.133.'))
    # EF 2024-1 Preg. 7 y 9
    U = dict(ac=204573, anc=346892, pc=141922, pnc=236241, pn=173302, vcr=243658, pcxc=28837, vb=335915, dev=31342, cv=145324, go=[34913, 31374, 14825, 32845], gi=27455, idpp=12342, ir=8903)
    O = dict(ac=532280, anc=2038245, pc=641625, pnc=467366, pn=1461534, vcr=2244185, pcxc=227200, vb=3146515, dev=231990, cv=2000345, go=[133045, 98345, 109425, 226660], gi=34211, idpp=1334, ir=95279)
    for d in (U, O):
        d['at'] = d['ac'] + d['anc']; d['pt'] = d['pc'] + d['pnc']; assert d['at'] == d['pt'] + d['pn']
        d['lc'] = d['ac'] / d['pc']; d['end'] = d['pt'] / d['pn']; d['rc'] = d['vcr'] / d['pcxc']; d['dias'] = 360 / d['rc']
        d['vn'] = d['vb'] - d['dev']; d['ub'] = d['vn'] - d['cv']; d['uo'] = d['ub'] - sum(d['go']); d['uai'] = d['uo'] - d['gi'] + d['idpp']; d['un'] = d['uai'] - d['ir']
        d['mo'] = d['uo'] / d['vn']; d['roe'] = d['un'] / d['pn']; d['gov'] = sum(d['go']) / d['vn']
    assert U['un'] == 21276 and O['un'] == 218549 and U['uo'] == 45292 and O['uo'] == 346705
    o = ['Unos S.A. es menos líquida que Otros S.A.', 'Otros S.A. es menos solvente que Unos S.A.', 'Otros S.A. cobra más rápido sus cuentas por cobrar comerciales que Unos S.A.', 'Ninguna alternativa es correcta.']
    rows = [('a', o[0], False, 'Unos tiene liquidez %s y Otros %s: Unos es <b>más</b> líquida.' % (r2(U['lc']), r2(O['lc']))), ('b', o[1], False, 'Otros tiene menos endeudamiento patrimonial (%s frente a %s): es <b>más</b> solvente.' % (r2(O['end']), r2(U['end']))),
            ('c', o[2], True, 'Otros rota %s veces (%s días); Unos %s veces (%s días).' % (r2(O['rc']), f(O['dias'], 2), r2(U['rc']), f(U['dias'], 2))), ('d', o[3], False, 'La c es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Comparar ' + u('az', 'liquidez') + ', ' + u('na', 'solvencia') + ' y ' + u('ve', 'velocidad de cobro') + ' de Unos S.A. y Otros S.A. al 31/12/2023.'),
        paso(2, 'Ratios'),
        datos(['Ratio', 'Unos S.A.', 'Otros S.A.'], [['Liquidez corriente', r2(U['lc']), r2(O['lc'])], ['Endeudamiento patrimonial', r2(U['end']), r2(O['end'])], ['Rotación de CxC', r2(U['rc']), r2(O['rc'])], ['Días de cobro', f(U['dias'], 2), f(O['dias'], 2)]]),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    tab = datos(['Partidas', 'Unos S.A.', 'Otros S.A.'], [['Activo corriente', f(U['ac']), f(O['ac'])], ['Activo no corriente', f(U['anc']), f(O['anc'])], ['Total activos', f(U['at']), f(O['at'])], ['Pasivo corriente', f(U['pc']), f(O['pc'])], ['Pasivo no corriente', f(U['pnc']), f(O['pnc'])],
               ['Total pasivo', f(U['pt']), f(O['pt'])], ['Total patrimonio neto', f(U['pn']), f(O['pn'])], ['Ventas al crédito 2023', f(U['vcr']), f(O['vcr'])], ['Promedio de cuentas por cobrar comerciales 2023', f(U['pcxc']), f(O['pcxc'])]])
    add('g241', sl('sl-ra-29', '29', 'Unos y Otros: liquidez, solvencia y cobranza', 1, 'EF 2024-1 · Preg. 7', 't-ra-liquidez t-ra-solvencia t-ra-gestion',
                   'Se presentan determinados datos del estado de situación financiera de «Unos S.A.» y «Otros S.A.» al 31 de diciembre de 2023:<br>' + tab.replace('      ', '') + 'Marque la respuesta correcta:' + opts(o),
                   sol, 'c) Otros S.A. cobra más rápido (%s frente a %s días).' % (f(O['dias'], 2), f(U['dias'], 2))))
    o = ['Unos S.A. presenta un mayor margen operativo.', 'Otros S.A. presenta un mayor retorno sobre el patrimonio (ROE específico).', 'Otros S.A. aparentemente gestiona mejor sus gastos operativos (rotación CxC).', 'Todas son correctas.']
    rows = [('a', o[0], False, 'Es verdadera (%s frente a %s), pero no es la única.' % (pct(U['mo']), pct(O['mo']))), ('b', o[1], False, 'Verdadera con el ROE (UN ÷ patrimonio): %s frente a %s.' % (pct(O['roe']), pct(U['roe']))),
            ('c', o[2], False, 'Verdadera si se mide con gastos operativos ÷ ventas: %s frente a %s.' % (pct(O['gov']), pct(U['gov']))), ('d', o[3], True, 'Las tres son ciertas con el criterio del solucionario.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('Estado de resultados 2023 de las mismas empresas: comparar ' + u('ve', 'margen operativo') + ', ' + u('mo', 'retorno sobre el patrimonio') + ' y ' + u('ma', 'gestión de gastos operativos') + '.'),
        paso(2, 'Ratios'),
        datos(['Ratio', 'Unos S.A.', 'Otros S.A.'], [['Ventas netas', f(U['vn']), f(O['vn'])], ['Margen operativo', pct(U['mo']), pct(O['mo'])], ['ROE (UN ÷ patrimonio)', pct(U['roe']), pct(O['roe'])], ['Gastos operativos ÷ ventas netas', pct(U['gov']), pct(O['gov'])]]),
        p('El enunciado no da el capital social, así que el «ROE específico» de la alternativa b solo puede calcularse como ROE con el patrimonio (es lo que hace el solucionario). Y «gestiona mejor sus gastos operativos» se mide con gastos operativos ÷ ventas, no con la rotación de CxC.'),
        paso(3, 'Revisar cada alternativa'), alts(rows)])
    tab = datos(['Partidas', 'Unos S.A.', 'Otros S.A.'], [['Ventas brutas', f(U['vb']), f(O['vb'])], ['Devoluciones y rebajas sobre ventas', f(-U['dev'], par=True), f(-O['dev'], par=True)], ['Ventas netas', f(U['vn']), f(O['vn'])], ['Costo de ventas', f(-U['cv'], par=True), f(-O['cv'], par=True)], ['Utilidad bruta', f(U['ub']), f(O['ub'])],
               ['Gastos de alquileres', f(-U['go'][0], par=True), f(-O['go'][0], par=True)], ['Gastos de depreciación', f(-U['go'][1], par=True), f(-O['go'][1], par=True)], ['Gastos de luz, agua y teléfono', f(-U['go'][2], par=True), f(-O['go'][2], par=True)], ['Gastos de sueldos', f(-U['go'][3], par=True), f(-O['go'][3], par=True)],
               ['Utilidad operativa', f(U['uo']), f(O['uo'])], ['Gastos de intereses', f(-U['gi'], par=True), f(-O['gi'], par=True)], ['Ingresos por descuentos de pronto pago', f(U['idpp']), f(O['idpp'])], ['Utilidad antes del impuesto a la renta', f(U['uai']), f(O['uai'])],
               ['Impuesto a la renta', f(-U['ir'], par=True), f(-O['ir'], par=True)], ['Utilidad neta', f(U['un']), f(O['un'])]])
    add('g241', sl('sl-ra-30', '30', 'Unos y Otros: margen, ROE y gastos', 2, 'EF 2024-1 · Preg. 9', 't-ra-rentab t-ra-interpretar',
                   'Sobre las mismas empresas «Unos S.A.» y «Otros S.A.», se presentan datos del estado de resultados por el periodo 2023:<br>' + tab.replace('      ', '') + 'Marque la respuesta correcta:' + opts(o),
                   sol, 'd) Todas son correctas.',
                   err=nb('<b>En el enunciado y el solucionario:</b> la alternativa b dice «ROE específico», pero no hay capital social; el solucionario usa el ROE con el patrimonio. La c dice «(rotación CxC)», pero el solucionario mide gastos operativos ÷ ventas. Además, el impuesto de Otros S.A. figura como 95 279 en el examen y como 92 579 (29.5 %) en el solucionario, con utilidades netas de 218 549 y 221 249. Con cualquiera de las dos cifras la respuesta es la misma.')))
    # EF 2024-0 Preg. 14 y 15
    vn, iop, gop, gf, pn, ub = 125000, 3000, 18000, 6250, 65000, 56300
    uo = ub + iop - gop; uai = uo - gf; un = uai * (1 - 0.295); roe = un / pn
    assert roe > 0.36
    o = ['El ROE es igual al 36 %.', 'El ROE es mayor al 36 %.', 'El ROE es menor al 36 %.', 'El ROE es negativo.']
    rows = [('a', o[0], False, 'Es %s.' % pct(roe)), ('b', o[1], True, '%s &gt; 36 %%.' % pct(roe)), ('c', o[2], False, 'Es mayor.'), ('d', o[3], False, 'La utilidad es positiva.')]
    sol = '\n'.join([paso(1, 'Leer el enunciado'), lect(u('ve', 'Utilidad bruta 56 300') + ', ' + u('ve', 'ingresos operativos 3 000') + ', ' + u('ma', 'gastos operativos 18 000') + ', ' + u('ma', 'gastos financieros 6 250') + ', ' + u('mo', 'patrimonio 65 000') + ', IR 29.5 %. Las ventas netas (125 000) no hacen falta para el ROE.'),
                     paso(2, 'Utilidad neta'), math('\\text{UO}=%s+%s-%s=%s\\qquad\\text{UAI}=%s-%s=%s\\qquad\\text{UN}=%s\\times(1-0.295)=%s' % (fx(ub), fx(iop), fx(gop), fx(uo), fx(uo), fx(gf), fx(uai), fx(uai), fx(un, 2))),
                     paso(3, 'ROE'), math('\\frac{%s}{%s}=\\am{%s}' % (fx(un, 2), fx(pn), f(roe * 100, 2) + '\\%')), paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g240', sl('sl-ra-31', '31', 'Lucía Yamamoto S.A.C.: ¿ROE mayor o menor a 36 %?', 1, 'EF 2024-0 · Preg. 14', 't-ra-rentab',
                   nb('Información de la empresa «Lucía Yamamoto S.A.C.»: ventas netas 125 000; ingresos operativos 3 000; gastos operativos 18 000; gastos financieros 6 250; total patrimonio 65 000; utilidad bruta 56 300. Teniendo en consideración que maneja una tasa del impuesto a la renta del 29.5 %, indique la respuesta correcta:') + opts(o), sol, 'b) El ROE (%s) es mayor al 36 %%.' % pct(roe)))
    go, t, gf, cv, vn = 9600, 0.295, 2300, 48500, 110400
    ub = vn - cv; uo = ub - go; uai = uo - gf; un = uai * (1 - t)
    mb, mo, mn = ub / vn, uo / vn, un / vn
    assert not (mb - mo > 0.12) and not (mo - mn < 0.13) and not (mb - mn > 0.27)
    o = ['La diferencia entre el margen bruto y el margen operativo es mayor a 12 %.', 'La diferencia entre el margen operativo y el margen neto es menor a 13 %.', 'La diferencia entre el margen bruto y el margen neto es mayor a 27 %.', 'Ninguna respuesta es correcta.']
    rows = [('a', o[0], False, 'MB − MO = %s.' % pct(mb - mo)), ('b', o[1], False, 'MO − MN = %s, que no es menor a 13 %%.' % pct(mo - mn)), ('c', o[2], False, 'MB − MN = %s.' % pct(mb - mn)), ('d', o[3], True, 'Ninguna de las tres se cumple.')]
    sol = '\n'.join([paso(1, 'Leer el enunciado'), lect(u('ve', 'Ventas 110 400') + ', ' + u('ma', 'costo de ventas 48 500') + ', ' + u('ma', 'gastos operativos 9 600') + ', ' + u('ma', 'gastos financieros 2 300') + ', IR 29.5 %.'),
                     paso(2, 'Utilidades'), math('\\text{UB}=%s\\qquad\\text{UO}=%s\\qquad\\text{UAI}=%s\\qquad\\text{UN}=%s' % (fx(ub), fx(uo), fx(uai), fx(un))),
                     paso(3, 'Márgenes'), math('\\text{MB}=%s\\qquad\\text{MO}=%s\\qquad\\text{MN}=%s' % (f(mb * 100, 2) + '\\%', f(mo * 100, 2) + '\\%', f(mn * 100, 2) + '\\%')),
                     paso(4, 'Revisar cada alternativa'), alts(rows)])
    add('g240', sl('sl-ra-32', '32', 'Grigor Dimitrov S.A.C.: diferencias entre márgenes', 1, 'EF 2024-0 · Preg. 15', 't-ra-rentab',
                   nb('Información de la empresa «Grigor Dimitrov S.A.C.»: gastos operativos 9 600; impuesto a la renta 29.50 %; gastos financieros 2 300; costo de ventas 48 500. Marque la respuesta correcta, si se conoce que las ventas ascienden a S/ 110 400:') + opts(o), sol, 'd) Ninguna es correcta.', goto='sl-ra-7', goto_label='Parecido a la PC5 2026-0 →'))


# =========================================================== 2023-2
def s2023_2():
    M = dict(vn=5000000, cv=2250000, ub=2750000, uo=1350000, un=740955, pn=750000, cap=500000, at=650000, vcr=7150000, ci=345000, cf=423000, c=425000, pi=50000, pf=65000)
    K = dict(vn=3000000, cv=1050000, ub=1950000, uo=998123, un=570431.72, pn=525000, cap=350000, at=410000, vcr=850000, ci=125000, cf=115000, c=315000, pi=80000, pf=89000)
    for d in (M, K):
        d['roec'] = d['un'] / d['cap']; d['mb'] = d['ub'] / d['vn']; d['mo'] = d['uo'] / d['vn']; d['mn'] = d['un'] / d['vn']
        d['rc'] = d['vcr'] / ((d['ci'] + d['cf']) / 2); d['dc'] = 30 / d['rc']; d['rp'] = d['c'] / ((d['pi'] + d['pf']) / 2); d['dp'] = 30 / d['rp']
    assert round(M['rc']) == 19 and round(K['rc']) == 7 and round(M['dc']) == 2 and round(K['dc']) == 4 and round(M['rp']) == 7 and round(K['rp']) == 4 and round(M['dp']) == 4 and round(K['dp']) == 8
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('a) ' + u('mo', 'ROE específico') + ' (UN ÷ capital social) y los ' + u('ve', 'tres márgenes') + '; ¿en qué empresa invertir? b) ' + u('az', 'gestión de cobranzas') + '; c) ' + u('na', 'gestión de pagos') + '. ' + u('ma', 'Un mes tiene 30 días') + '; redondear al entero más cercano.'),
        paso(2, 'a) Rentabilidad'),
        datos(['Ratio', 'Magic S.A.C.', 'Kingdom S.A.C.'], [['ROE específico', pct(M['roec']), pct(K['roec'])], ['Margen bruto', pct(M['mb']), pct(K['mb'])], ['Margen operativo', pct(M['mo']), pct(K['mo'])], ['Margen neto', pct(M['mn']), pct(K['mn'])]]),
        p('Kingdom gana en los cuatro: conviene invertir en Kingdom S.A.C.'),
        paso(3, 'b) y c) Gestión (30 días)'),
        datos(['Ratio', 'Magic S.A.C.', 'Kingdom S.A.C.'], [['Rotación de CxC', '%s ≈ %d' % (r2(M['rc']), round(M['rc'])), '%s ≈ %d' % (r2(K['rc']), round(K['rc']))], ['Días de cobro', '%s ≈ %d' % (f(M['dc'], 2), round(M['dc'])), '%s ≈ %d' % (f(K['dc'], 2), round(K['dc']))],
              ['Rotación de CxP', '%s ≈ %d' % (r2(M['rp']), round(M['rp'])), '%s ≈ %d' % (r2(K['rp']), round(K['rp']))], ['Días de pago', '%s ≈ %d' % (f(M['dp'], 2), round(M['dp'])), '%s ≈ %d' % (f(K['dp'], 2), round(K['dp']))]]),
        p('Magic cobra antes (unos 2 días frente a 4): mejor gestión de cobranzas. Kingdom paga después (unos 8 días frente a 4): mejor gestión de pagos.'),
        p('Los «activos totales» de la tabla (650 000 y 410 000) son menores que el patrimonio: no cuadran, pero no se usan en lo que se pide.'.replace(' 0', '&nbsp;0'))])
    add('g232', sl('sl-ra-33', '33', 'Magic y Kingdom: ROE específico, márgenes y gestión', 3, 'PC4 2023-2 · Preg. 3', 't-ra-rentab t-ra-gestion t-ra-interpretar',
                   nb('Información de dos empresas del mismo rubro (al cierre de 2022): ventas netas 5 000 000 y 3 000 000; costo de ventas (2 250 000) y (1 050 000); utilidad bruta 2 750 000 y 1 950 000; utilidad operativa 1 350 000 y 998 123; utilidad neta 740 955 y 570 431.72; patrimonio neto 750 000 y 525 000; capital social 500 000 y 350 000; activos totales 650 000 y 410 000. Tabla 2 (enero de 2023): ventas al crédito 7 150 000 y 850 000; CxC comerciales al 01/01 345 000 y 125 000; al 31/01 423 000 y 115 000; compras al crédito 425 000 y 315 000; CxP comerciales al 01/01 50 000 y 80 000; al 31/01 65 000 y 89 000. a) Hallar el ROE específico (0.5 puntos) y los tres márgenes de cada empresa (3 puntos); ¿en qué empresa se debería invertir? (0.5 puntos). b) ¿Qué empresa tiene mejor gestión de cobranzas? (1.5 puntos). c) ¿Qué empresa tiene mejor gestión de pagos? (1.5 puntos). Un mes tiene 30 días; redondear al entero más cercano.'),
                   sol, 'a) Kingdom (ROE específico %s; márgenes %s, %s y %s). b) Magic cobra antes. c) Kingdom paga después.' % (pct(K['roec']), pct(K['mb']), pct(K['mo']), pct(K['mn'])), goto='sl-ra-26', goto_label='Parecido a la PC5 2024-1 →'))
    o = ['El análisis horizontal permite realizar una comparación del desempeño de una empresa, así como su situación financiera en un mismo período.', 'El análisis vertical permite conocer la relación entre las cuentas de un estado financiero en diferentes períodos.', 'Las ratios de liquidez muestran la capacidad de la empresa para cumplir obligaciones de corto plazo con recursos de corto plazo.', 'Ninguna de las anteriores.']
    rows = [('a', o[0], False, 'Mismo periodo es el vertical.'), ('b', o[1], False, 'Diferentes periodos es el horizontal.'), ('c', o[2], True, 'Es la definición de liquidez.'), ('d', o[3], False, 'La c es correcta.')]
    add('g232', sl('sl-ra-34', '34', 'Horizontal, vertical y liquidez', 1, 'EF 2023-2 · Preg. 2', 't-ra-vertical t-ra-horizontal t-ra-liquidez', 'Marque la afirmación correcta:' + opts(o),
                   '\n'.join([paso(1, 'Leer el enunciado'), lect('Marque la afirmación ' + u('ve', 'correcta') + '.'), paso(2, 'Revisar cada alternativa'), alts(rows, 'Afirmación')]), 'c) La de los ratios de liquidez.', goto='sl-ra-8', goto_label='Misma idea en la PC5 2026-0 →'))
    # EF 2023-2 Preg. 13-14 (BJADC)
    un = {2022: -410, 2021: -50}; pn = {2022: 7308, 2021: 7970}; uo = {2022: -491, 2021: 27}; vn = {2022: 5077, 2021: 3716}
    roe = {k: un[k] / pn[k] for k in un}; mo = {k: uo[k] / vn[k] for k in uo}
    assert round(roe[2021] * 100) == -1 and round(roe[2022] * 100) == -6 and round(mo[2021] * 100) == 1 and round(mo[2022] * 100) == -10
    o13 = ['No, ya que mejora de −8 % a −2 %.', 'No, ya que mejora de −14 % a −3 %.', 'No, ya que mejora de −12 % a −3 %.', 'Ninguna de las anteriores.']
    o14 = ['En los años 2021 y 2022 ha empeorado el margen de 1 % a −10 %, respectivamente.', 'En los años 2021 y 2022 ha mejorado el margen de −31 % a −4 %, respectivamente.', 'En los años 2021 y 2022 ha mejorado el margen de 63 % a 65 %, respectivamente.', 'Ninguna de las anteriores.']
    rows13 = [('a', o13[0], False, 'No mejora: empeora.'), ('b', o13[1], False, 'Ídem.'), ('c', o13[2], False, 'Ídem.'), ('d', o13[3], True, 'El ROE pasa de %s a %s: <b>sí</b> empeoró.' % (pct(roe[2021], 0), pct(roe[2022], 0)))]
    rows14 = [('a', o14[0], True, '%s → %s.' % (pct(mo[2021], 0), pct(mo[2022], 0))), ('b', o14[1], False, 'Cifras inventadas; además empeoró.'), ('c', o14[2], False, '63 %% y 65 %% son el margen <b>bruto</b> (%s y %s), no el operativo.' % (pct(2350 / 3716, 0), pct(3280 / 5077, 0))), ('d', o14[3], False, 'La a es correcta.')]
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        lect('¿Empeoró BJADC según el ' + u('mo', 'retorno sobre el patrimonio') + ' (ROE)? ¿Qué pasó con su ' + u('ve', 'margen operativo') + '? ' + u('ma', 'Redondear los porcentajes sin decimales') + '.'),
        p('Datos del ER: ventas netas 3 716 (2021) y 5 077 (2022); utilidad operativa 27 y (491); pérdida del ejercicio (50) y (410). Patrimonio: 7 970 y 7 308.'.replace('3 716', '3&nbsp;716').replace('5 077', '5&nbsp;077').replace('7 970', '7&nbsp;970').replace('7 308', '7&nbsp;308')),
        paso(2, 'Pregunta 13: ROE'),
        math('2021:\\ \\frac{-50}{%s}=%s\\to -1\\%%\\qquad 2022:\\ \\frac{-410}{%s}=%s\\to -6\\%%' % (fx(7970), f(roe[2021] * 100, 2) + '\\%', fx(7308), f(roe[2022] * 100, 2) + '\\%')),
        alts(rows13),
        paso(3, 'Pregunta 14: margen operativo'),
        math('2021:\\ \\frac{27}{%s}=%s\\to 1\\%%\\qquad 2022:\\ \\frac{-491}{%s}=%s\\to -10\\%%' % (fx(3716), f(mo[2021] * 100, 2) + '\\%', fx(5077), f(mo[2022] * 100, 2) + '\\%')),
        alts(rows14),
        p('Las ventas crecieron %s, pero los gastos operativos crecieron %s: por eso la empresa pasa de ganar a perder en la operación.' % (pct(5077 / 3716 - 1), pct(3771 / 2323 - 1)))])
    add('g232', sl('sl-ra-35', '35', 'BJADC: ROE y margen operativo negativos', 2, 'EF 2023-2 · Preg. 13 y 14', 't-ra-rentab t-ra-horizontal',
                   nb('Caso BJADC SA (en miles). ESF: total patrimonio 7 970 (2021) y 7 308 (2022); total activos 13 377 y 14 056. ER: ventas netas 3 716 y 5 077; costo de ventas (1 366) y (1 797); utilidad bruta 2 350 y 3 280; total gastos operativos (2 323) y (3 771); utilidad operativa 27 y (491); pérdida del ejercicio (50) y (410). Redondear sin decimales los porcentajes. <b>13.</b> Considerando el retorno sobre el patrimonio, ¿se puede afirmar que BJADC SA ha empeorado en el tiempo?') + opts(o13) + '<br><b>14.</b> Considerando el margen operativo, puede afirmar que BJADC SA:' + opts(o14),
                   sol, '13: d) Ninguna (el ROE empeoró de −1 % a −6 %). 14: a) Empeoró de 1 % a −10 %.',
                   err='<b>En el examen:</b> el ESF dice «expresado en dólares» y el ER «en soles», y en el ER dos filas se llaman «Utilidad financiera» (la primera es el resultado financiero y la segunda la utilidad antes de otros ingresos). No cambia las respuestas.'))


def solucionarios():
    ITEMS.clear()
    s2026_1(); s2026_0(); s2025(); s2024_2(); s2024(); s2023_2()
    groups = [('g261', 'Ciclo 2026-1', 'PC5 (con solucionario) y examen final (sin solucionario: las soluciones del EF son propias).'),
              ('g260', 'Ciclo 2026-0', 'PC5 y examen final de verano, con solucionario.'),
              ('g251', 'Ciclo 2025-1', 'PC5 y examen final.'),
              ('g250', 'Ciclo 2025-0', 'Examen final.'),
              ('g242', 'Ciclo 2024-2', 'PC5.'),
              ('g241', 'Ciclo 2024-1', 'PC5 y examen final.'),
              ('g240', 'Ciclo 2024-0', 'Examen final.'),
              ('g232', 'Ciclo 2023-2', 'PC4 y examen final.')]
    out = [legend(NOTE)]
    out.append('  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Preguntas de análisis de estados financieros que salieron en prácticas calificadas (PC) y exámenes finales (EF), resueltas paso a paso. La etiqueta de cada una dice de qué evaluación y pregunta salió. En las de alternativas, la tabla final explica por qué cada alternativa es o no la correcta.</p>' + DIF_LEG + '</div>')
    ids = [h.split('id="')[1].split('"')[0] for _, h in ITEMS]
    items = [('grp-ratios-' + g, t, 'jump-g') for g, t, _ in groups] + [(i, i.split('-')[-1], '') for i in ids]
    out.append(jump(items, 'Ir al problema'))
    for g, t, n in groups:
        out.append(grp('grp-ratios-' + g, t, n))
        out.extend(h for gg, h in ITEMS if gg == g)
    return '\n'.join(out)
