from lib import *

def T(id_, n, title, d, teo, enun, sol, resp):
    return article('ej ex ex-teo', 'ex-t-pn-' + id_, head('T%d' % n, title, d, '', 't-pn-' + id_, 't-pn-' + id_, 'Ver la teoría ↑'), enun, sol, resp)

def X(id_, num, title, d, teo, ej, enun, sol, resp):
    return article('ej ex', id_, head(num, title, d, '', teo, ej, 'Parecido al ejercicio %s ↑' % ej[2:]), enun, sol, resp)

def t1():
    A, P, cap, rl, exc = 480000, 175000, 220000, 18000, 12000
    pn = A - P; ra = pn - cap - rl - exc
    assert ra == 55000
    enun = ('Al 31 de diciembre, Comercial Sol S.A.C. tiene activos por S/&nbsp;480&nbsp;000 y pasivos por S/&nbsp;175&nbsp;000 (entre ellos, dividendos por pagar por S/&nbsp;15&nbsp;000). Su patrimonio está formado por capital social S/&nbsp;220&nbsp;000, '
            'reserva legal S/&nbsp;18&nbsp;000, excedente de revaluación S/&nbsp;12&nbsp;000 y resultados acumulados. ¿Cuánto suman los resultados acumulados?')
    sol = '\n'.join([paso(1, 'Patrimonio total'),
        '      <div class="math">\\[\\mo{\\text{PN}}=\\az{480\\,000}-\\na{175\\,000}=305\\,000\\]</div>',
        '      <p>Los dividendos por pagar ya están dentro de los S/&nbsp;175&nbsp;000 de pasivo: son una deuda con los accionistas, no patrimonio. No se vuelven a restar.</p>',
        paso(2, 'Despejar resultados acumulados'),
        '      <div class="math">\\[\\text{RA}=305\\,000-220\\,000-18\\,000-12\\,000=\\am{55\\,000}\\]</div>'])
    return T('elementos', 1, 'Patrimonio como diferencia', 1, '', enun, sol, 'Resultados acumulados: S/&nbsp;55&nbsp;000 (patrimonio total S/&nbsp;305&nbsp;000).')

def t2():
    cap, un = 300000, 80000
    rows = []
    for caso, rl0 in (('A', 40000), ('B', 55000), ('C', 60000)):
        r, tope, esp, diez = reserva(un, cap, rl0)
        rows.append([caso, ('n', rl0), ('n', esp), ('n', diez), ('n', r), ('n', rl0 + r)])
    assert [x[4][1] for x in rows] == [8000, 5000, 0]
    enun = ('Una empresa tiene capital social de S/&nbsp;300&nbsp;000 al cierre del año y una utilidad neta de S/&nbsp;80&nbsp;000. Calcule la reserva legal del año si la reserva legal que ya tenía era: '
            'A) S/&nbsp;40&nbsp;000; B) S/&nbsp;55&nbsp;000; C) S/&nbsp;60&nbsp;000. D) ¿Y si en lugar de utilidad hubiera una pérdida de S/&nbsp;20&nbsp;000?')
    sol = '\n'.join([paso(1, 'El 10 % y el tope'),
        '      <div class="math">\\[10\\%\\times\\ve{80\\,000}=8\\,000\\qquad\\text{tope}=20\\%\\times\\mo{300\\,000}=60\\,000\\]</div>',
        paso(2, 'Espacio que queda y reserva de cada caso'),
        '      ' + simple(['Caso', 'Reserva inicial', 'Espacio hasta 60 000', '10 % de la UN', 'Reserva del año', 'Reserva final'], rows, sticky=True),
        '      <p>En A entra el 10 % completo. En B solo caben S/&nbsp;5&nbsp;000 y la reserva queda justo en el tope. En C ya está llena: no se reserva nada.</p>',
        paso(3, 'Caso D'), '      <p>Con pérdida no hay utilidad que separar: la reserva legal del año es <b>cero</b>. La pérdida baja resultados acumulados.</p>'])
    return T('reservas', 2, 'Reserva legal: cuatro casos', 1, '', enun, sol, 'A) S/&nbsp;8&nbsp;000; B) S/&nbsp;5&nbsp;000; C) S/&nbsp;0; D) S/&nbsp;0.')

def t3():
    enun = ('El 15 de marzo la junta de accionistas de Plásticos Ica S.A.C. declara dividendos en efectivo por S/&nbsp;40&nbsp;000. El 30 de abril paga el 60&nbsp;% y el resto lo pagará el año siguiente. '
            'En diciembre entrega además dividendos en acciones por S/&nbsp;10&nbsp;000. Registre los asientos y diga qué se ve en cada estado.')
    a = asiento([('1', [('Resultados acumulados', 'Pn', 40000, 0), ('Dividendos por pagar', 'Pas', 0, 40000)], 'Por la declaración de dividendos en efectivo (15/03).'),
                 ('2', [('Dividendos por pagar', 'Pas', 24000, 0), ('Efectivo y equivalentes de efectivo', 'Act', 0, 24000)], 'Por el pago del 60 % de los dividendos (30/04).'),
                 ('3', [('Resultados acumulados', 'Pn', 10000, 0), ('Capital social', 'Pn', 0, 10000)], 'Por la entrega de dividendos en acciones (diciembre).')])
    sol = '\n'.join([paso(1, 'Asientos'), '      ' + a,
        paso(2, 'Efecto en cada estado'),
        '      ' + simple(['Estado', 'Qué se ve'], [['ECPN', 'Dividendos en efectivo: (40&nbsp;000) en resultados acumulados. Dividendos en acciones: +10&nbsp;000 capital y (10&nbsp;000) resultados acumulados.'],
                                                    ['EFE', 'Pago de dividendos: (24&nbsp;000) en actividades de financiamiento.'], ['ESF', 'Dividendos por pagar: 16&nbsp;000 en el pasivo corriente.']]),
        '      <p>El patrimonio bajó S/&nbsp;40&nbsp;000 el día de la declaración, no el día del pago. Los dividendos en acciones no movieron el total.</p>'])
    return T('dividendos', 3, 'Declarar, pagar y repartir en acciones', 2, '', enun, sol, 'Patrimonio −S/&nbsp;40&nbsp;000; efectivo −S/&nbsp;24&nbsp;000 (financiamiento); dividendos por pagar S/&nbsp;16&nbsp;000; capital +S/&nbsp;10&nbsp;000 por los dividendos en acciones.')

def t4():
    enun = ('Los socios de Distribuidora Tacna S.A.C. aportan un local valorizado en S/&nbsp;150&nbsp;000 y S/&nbsp;50&nbsp;000 en efectivo. Además, la junta capitaliza utilidades por S/&nbsp;30&nbsp;000. '
            '¿Cuánto sube el capital social, cuánto sube el patrimonio y cuánto aparece en el estado de flujo de efectivo?')
    a = asiento([('1', [('Inmuebles (local)', 'Act', 150000, 0), ('Efectivo y equivalentes de efectivo', 'Act', 50000, 0), ('Capital social', 'Pn', 0, 200000)], 'Por el aporte de los socios en un inmueble y en efectivo.'),
                 ('2', [('Resultados acumulados', 'Pn', 30000, 0), ('Capital social', 'Pn', 0, 30000)], 'Por la capitalización de utilidades.')])
    sol = '\n'.join([paso(1, 'Asientos'), '      ' + a, paso(2, 'Efectos'),
        '      <div class="math">\\[\\Delta\\,\\text{capital}=150\\,000+50\\,000+30\\,000=230\\,000\\qquad\\Delta\\,\\mo{\\text{PN}}=150\\,000+50\\,000=200\\,000\\]</div>',
        '      <p>La capitalización solo cambia el nombre de S/&nbsp;30&nbsp;000 que ya eran de los dueños. En el EFE aparece únicamente el aporte en efectivo, S/&nbsp;50&nbsp;000, en financiamiento: el local no es dinero.</p>'])
    return T('aportes', 4, 'Aporte en bienes, en efectivo y capitalización', 1, '', enun, sol, 'Capital +S/&nbsp;230&nbsp;000; patrimonio +S/&nbsp;200&nbsp;000; EFE: S/&nbsp;50&nbsp;000 en financiamiento.')

def t5():
    cap0, rl0, ra0 = 400000, 30000, 120000
    un, ap, capz, div = 90000, 60000, 40000, 25000
    capf = cap0 + ap + capz
    rl, tope, esp, diez = reserva(un, capf, rl0); assert rl == 9000
    tab, fin, tot = ecpn('Andes S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Utilidad neta del ejercicio', {2: un}), ('Aporte de capital en efectivo', {0: ap}), ('Capitalización de utilidades', {0: capz, 2: -capz}),
         ('Dividendos declarados', {2: -div}), ('Reserva legal del periodo', {1: rl, 2: -rl})], extra=('Comprobación: inicial + UN + aporte − dividendos', cap0 + rl0 + ra0 + un + ap - div))
    assert tot == 675000
    enun = ('Andes S.A.C. tenía al 1 de enero de 2025: capital social S/&nbsp;400&nbsp;000, reserva legal S/&nbsp;30&nbsp;000 y resultados acumulados S/&nbsp;120&nbsp;000. En 2025: utilidad neta S/&nbsp;90&nbsp;000; '
            'aporte en efectivo S/&nbsp;60&nbsp;000; capitalización de utilidades S/&nbsp;40&nbsp;000; dividendos declarados S/&nbsp;25&nbsp;000; reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital. Elabore el ECPN.')
    sol = '\n'.join([paso(1, 'Reserva legal'),
        '      <div class="math">\\[\\text{capital al cierre}=400\\,000+60\\,000+40\\,000=500\\,000\\qquad\\text{tope}=100\\,000\\qquad\\text{espacio}=70\\,000\\]</div>',
        '      <div class="math">\\[10\\%\\times90\\,000=9\\,000\\;\\le\\;70\\,000\\;\\Rightarrow\\;\\am{9\\,000}\\]</div>',
        paso(2, 'ECPN'), '      ' + tab])
    return T('ecpn', 5, 'Un ECPN completo paso a paso', 2, '', enun, sol, 'Saldos finales: capital S/&nbsp;500&nbsp;000; reserva legal S/&nbsp;39&nbsp;000; resultados acumulados S/&nbsp;136&nbsp;000; total S/&nbsp;675&nbsp;000.')

def e11():
    cap0, rl0, ra0 = 180000, 30000, 95000
    ap, un, fac, div = 120000, 38000, 10000, 25000
    capf = cap0 + ap; rl, tope, esp, diez = reserva(un, capf, rl0); assert rl == 3800
    tab, fin, tot = ecpn('Textiles Paracas S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Reserva facultativa', 'Resultados acumulados'],
        [cap0, rl0, 0, ra0], [('Aumento de capital en efectivo', {0: ap}), ('Resultado del ejercicio', {3: un}), ('Reserva facultativa', {2: fac, 3: -fac}),
        ('Dividendos declarados', {3: -div}), ('Reserva legal del periodo', {1: rl, 3: -rl})], extra=('Comprobación: inicial + aporte + utilidad − dividendos', cap0 + rl0 + ra0 + ap + un - div))
    assert fin == [300000, 33800, 10000, 94200] and tot == 438000
    enun = ('Textiles Paracas S.A.C. empieza 2025 con capital social S/&nbsp;180&nbsp;000, reserva legal S/&nbsp;30&nbsp;000 y resultados acumulados S/&nbsp;95&nbsp;000. En 2025 los socios aumentan el capital con S/&nbsp;120&nbsp;000 en efectivo; '
            'la utilidad neta es S/&nbsp;38&nbsp;000; la junta crea una reserva voluntaria de S/&nbsp;10&nbsp;000 y declara dividendos por S/&nbsp;25&nbsp;000 que se pagarán en 2026. Elabore el ECPN.')
    sol = '\n'.join([paso(1, 'Reserva legal (aunque no la mencionen)'),
        '      <div class="math">\\[10\\%\\times38\\,000=3\\,800\\qquad\\text{tope}=20\\%\\times300\\,000=60\\,000\\qquad\\text{espacio}=30\\,000\\;\\Rightarrow\\;\\am{3\\,800}\\]</div>',
        paso(2, 'ECPN'), '      ' + tab])
    return X('ex-pn1-1', '1.1', 'Aumento de capital y reserva voluntaria', 2, 't-pn-ecpn t-pn-reservas', 'pn1', enun, sol, 'Capital S/&nbsp;300&nbsp;000; reserva legal S/&nbsp;33&nbsp;800; reserva facultativa S/&nbsp;10&nbsp;000; resultados acumulados S/&nbsp;94&nbsp;200; total S/&nbsp;438&nbsp;000.')

def e12():
    cap0, rl0, ra0 = 200000, 42000, 140000
    un, est, dive, diva = 70000, 3500, 20000, 30000
    capf = cap0 + diva; rl, tope, esp, diez = reserva(un, capf, rl0); assert (rl, tope, esp) == (4000, 46000, 4000)
    tab, fin, tot = ecpn('Ferretería Lince S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Reserva estatutaria', 'Resultados acumulados'],
        [cap0, rl0, 0, ra0], [('Utilidad neta del ejercicio', {3: un}), ('Dividendos en acciones', {0: diva, 3: -diva}), ('Dividendos en efectivo declarados', {3: -dive}),
        ('Reserva estatutaria (5 % de la UN)', {2: est, 3: -est}), ('Reserva legal del periodo', {1: rl, 3: -rl})], extra=('Comprobación: inicial + UN − dividendos en efectivo', cap0 + rl0 + ra0 + un - dive))
    assert tot == 432000 and fin[3] == 152500
    enun = ('Ferretería Lince S.A.C. tiene al inicio de 2025: capital social S/&nbsp;200&nbsp;000, reserva legal S/&nbsp;42&nbsp;000 y resultados acumulados S/&nbsp;140&nbsp;000. En 2025 la utilidad neta es S/&nbsp;70&nbsp;000. '
            'La junta acuerda dividendos en efectivo por S/&nbsp;20&nbsp;000 y dividendos en acciones por S/&nbsp;30&nbsp;000. Los estatutos piden una reserva del 5&nbsp;% de la utilidad neta. Reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital. Elabore el ECPN.')
    sol = '\n'.join([paso(1, 'Capital al cierre y reserva legal'),
        '      <div class="math">\\[\\text{capital al cierre}=200\\,000+30\\,000=230\\,000\\qquad\\text{tope}=46\\,000\\qquad\\text{espacio}=46\\,000-42\\,000=4\\,000\\]</div>',
        '      <div class="math">\\[10\\%\\times70\\,000=7\\,000>4\\,000\\;\\Rightarrow\\;\\am{4\\,000}\\]</div>',
        '      <p>Los dividendos en acciones suben el capital, y con él el tope. Aun así, solo caben S/&nbsp;4&nbsp;000. La reserva estatutaria (5&nbsp;% de 70&nbsp;000 = 3&nbsp;500) no tiene tope.</p>',
        paso(2, 'ECPN'), '      ' + tab])
    return X('ex-pn1-2', '1.2', 'Dividendos en acciones y reserva estatutaria con tope', 3, 't-pn-dividendos t-pn-reservas t-pn-ecpn', 'pn1', enun, sol, 'Capital S/&nbsp;230&nbsp;000; reserva legal S/&nbsp;46&nbsp;000; reserva estatutaria S/&nbsp;3&nbsp;500; resultados acumulados S/&nbsp;152&nbsp;500; total S/&nbsp;432&nbsp;000.')

def e21():
    ef0, cxc0, mer0, eq, da0 = 80000, 6000, 20000, 40000, -4000
    cap0, rl0, ra0 = 120000, 2000, 20000
    assert ef0 + cxc0 + mer0 + eq + da0 == cap0 + rl0 + ra0 == 142000
    vb, pend, dev = 300000, 10000, 5000
    cb, cpend, fle, robo = 120000, 15000, 4000, 2000
    dep = 0.10 * eq; sue, suep, IF = 60000, 3000, 30000
    vn = vb - dev; cn = cb + fle; cv = mer0 + cn - IF - robo; ub = vn - cv
    g = sue + dep + robo; uai = ub - g; ir = r2(0.295 * uai); un = r2(uai - ir)
    assert (cv, uai, ir, un) == (112000, 117000, 34515, 82485)
    capz = r2(0.20 * un); div = 10000; capf = r2(cap0 + capz)
    rl, tope, esp, diez = reserva(un, capf, rl0)
    ef = ef0 + (vb - pend) - dev - (cb - cpend) - fle - (sue - suep)
    cxcf = cxc0 + pend
    ta = r2(ef + cxcf + IF + eq + da0 - dep); tp = r2(ir + cpend + suep + div)
    er = estado('Celulares Norte S.A.C.', 'Estado de resultados del 01 de enero al 31 de diciembre de 2025 · en soles', [
        ('row', 'Ventas brutas', vb, 'c-ing'), ('row', 'Devoluciones sobre ventas', -dev, 'c-ing'), ('sub', 'Ventas netas', vn), ('row', 'Costo de ventas', -cv, 'c-ccv'),
        ('sub', 'Utilidad bruta', ub), ('grp', 'Partidas operativas', None), ('row', 'Gasto por sueldos', -sue, 'c-gas'), ('row', 'Gasto por depreciación', -dep, 'c-gas'),
        ('row', 'Pérdida por robo de mercadería', -robo, 'c-gas'), ('sub', 'Utilidad operativa', ub - g), ('sub', 'Utilidad antes de impuesto a la renta', uai),
        ('row', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)])
    tab, fin, tot = ecpn('Celulares Norte S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Utilidad neta del ejercicio', {2: un}), ('Capitalización de utilidades (20 %)', {0: capz, 2: -capz}), ('Dividendos declarados', {2: -div}), ('Reserva legal del periodo', {1: rl, 2: -rl})],
        extra=('Patrimonio neto según el ESF (activo − pasivo)', r2(ta - tp)))
    esf = estado('Celulares Norte S.A.C.', 'Estado de situación financiera al 31 de diciembre de 2025 · en soles', [
        ('grp', 'Activo corriente', None), ('row', 'Efectivo', ef, 'c-act'), ('row', 'Cuentas por cobrar comerciales', cxcf, 'c-act'), ('row', 'Mercadería', IF, 'c-act'),
        ('grp', 'Activo no corriente', None), ('row', 'Equipos', eq, 'c-act'), ('row', 'Depreciación acumulada', da0 - dep, 'c-act'), ('tot', 'Total activo', ta, '', 'ta'),
        ('grp', 'Pasivo corriente', None), ('row', 'Tributos por pagar', ir, 'c-pas'), ('row', 'Cuentas por pagar comerciales', cpend, 'c-pas'), ('row', 'Sueldos por pagar', suep, 'c-pas'),
        ('row', 'Dividendos por pagar', div, 'c-pas'), ('sub', 'Total pasivo', tp), ('grp', 'Patrimonio neto', None), ('row', 'Capital social', fin[0], 'c-pn'),
        ('row', 'Reserva legal', fin[1], 'c-pn'), ('row', 'Resultados acumulados', fin[2], 'c-pn'), ('sub', 'Total patrimonio', tot), ('tot', 'Total pasivo y patrimonio', r2(tp + tot), '', 'tpp')], 'ta=tpp')
    assert abs(ta - tp - tot) < 0.005 and ta == 277000
    enun = ('Celulares Norte S.A.C. empieza 2025 con: efectivo S/&nbsp;80&nbsp;000, cuentas por cobrar S/&nbsp;6&nbsp;000, mercadería S/&nbsp;20&nbsp;000, equipos S/&nbsp;40&nbsp;000, depreciación acumulada S/&nbsp;(4&nbsp;000); capital social S/&nbsp;120&nbsp;000, reserva legal S/&nbsp;2&nbsp;000 y resultados acumulados S/&nbsp;20&nbsp;000. En 2025: '
            '<ul><li>Ventas S/&nbsp;300&nbsp;000; quedó pendiente de cobro S/&nbsp;10&nbsp;000 de estas ventas. Devoluciones sobre ventas S/&nbsp;5&nbsp;000, devueltas en efectivo.</li><li>Compras de mercadería S/&nbsp;120&nbsp;000; quedó pendiente de pago S/&nbsp;15&nbsp;000. Fletes sobre compras pagados S/&nbsp;4&nbsp;000.</li>'
            '<li>Depreciación 10&nbsp;% anual de los equipos. Robo de mercadería por S/&nbsp;2&nbsp;000. Sueldos S/&nbsp;60&nbsp;000, de los que S/&nbsp;3&nbsp;000 quedan por pagar. Inventario final S/&nbsp;30&nbsp;000.</li>'
            '<li>Impuesto a la renta 29.5&nbsp;% (se paga el año siguiente). Reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital. Se capitaliza el 20&nbsp;% de la utilidad neta y se declaran dividendos por S/&nbsp;10&nbsp;000 que se pagarán en 2026.</li></ul>Elabore el estado de resultados, el ECPN y el ESF.')
    sol = '\n'.join([paso(1, 'Costo de ventas'),
        '      <div class="math">\\[\\text{CV}=20\\,000+(120\\,000+4\\,000)-30\\,000-2\\,000=112\\,000\\]</div>',
        paso(2, 'Estado de resultados'), '      ' + er,
        paso(3, 'Capitalización y reserva legal'),
        '      <div class="math">\\[\\text{capitalización}=20\\%\\times82\\,485=16\\,497\\qquad\\text{capital al cierre}=136\\,497\\]</div>',
        '      <div class="math">\\[\\text{tope}=20\\%\\times136\\,497=27\\,299.40\\qquad\\text{espacio}=25\\,299.40\\qquad10\\%\\times82\\,485=\\am{8\\,248.50}\\]</div>',
        paso(4, 'ECPN'), '      ' + tab,
        paso(5, 'Efectivo y ESF'),
        '      <div class="math">\\[\\text{Efectivo}=80\\,000+290\\,000-5\\,000-105\\,000-4\\,000-57\\,000=199\\,000\\]</div>',
        '      ' + esf])
    return X('ex-pn2-1', '2.1', 'Los tres estados de una tienda de celulares', 3, 't-pn-reservas t-pn-aportes t-pn-ecpn', 'pn2', enun, sol,
             'Utilidad neta S/&nbsp;82&nbsp;485; reserva legal del año S/&nbsp;8&nbsp;248.50; patrimonio S/&nbsp;214&nbsp;485; total activo = total pasivo y patrimonio = S/&nbsp;277&nbsp;000.')

def e22():
    cap0, rl0, ra0 = 250000, 45000, 80000
    un, div = 200000, 40000; capz = 0.30 * un; capf = cap0 + capz
    rl, tope, esp, diez = reserva(un, capf, rl0); rl_mal = min(diez, 0.2 * cap0 - rl0)
    assert (rl, rl_mal) == (17000, 5000)
    tab, fin, tot = ecpn('Inversiones Chimbote S.A.C.', 'del 01 de enero al 31 de diciembre de 2025', ['Capital social', 'Reserva legal', 'Resultados acumulados'], [cap0, rl0, ra0],
        [('Utilidad neta del ejercicio', {2: un}), ('Capitalización de utilidades (30 %)', {0: capz, 2: -capz}), ('Dividendos declarados', {2: -div}), ('Reserva legal del periodo', {1: rl, 2: -rl})],
        extra=('Comprobación: inicial + UN − dividendos', cap0 + rl0 + ra0 + un - div))
    assert tot == 535000 and fin[2] == 163000
    enun = ('Inversiones Chimbote S.A.C. tiene al inicio del año capital S/&nbsp;250&nbsp;000, reserva legal S/&nbsp;45&nbsp;000 y resultados acumulados S/&nbsp;80&nbsp;000. La utilidad neta del año es S/&nbsp;200&nbsp;000; se capitaliza el 30&nbsp;% de la utilidad neta y se declaran dividendos por S/&nbsp;40&nbsp;000. '
            'Calcule la reserva legal del año y elabore el ECPN. ¿Qué pasaría si se usara el capital inicial para el tope?')
    sol = '\n'.join([paso(1, 'Capital al cierre'), '      <div class="math">\\[250\\,000+30\\%\\times200\\,000=250\\,000+60\\,000=310\\,000\\]</div>',
        paso(2, 'Reserva legal'), '      <div class="math">\\[\\text{tope}=62\\,000\\qquad\\text{espacio}=62\\,000-45\\,000=17\\,000\\qquad10\\%\\times200\\,000=20\\,000\\;\\Rightarrow\\;\\am{17\\,000}\\]</div>',
        '      <p>Con el capital inicial el tope sería 50&nbsp;000 y solo cabrían S/&nbsp;5&nbsp;000: es lo que hizo el solucionario del ejercicio 2. Con el criterio del curso (capital al cierre) son S/&nbsp;17&nbsp;000. El total del patrimonio es el mismo en los dos casos; cambia cuánto queda en resultados acumulados.</p>',
        paso(3, 'ECPN'), '      ' + tab])
    return X('ex-pn2-2', '2.2', 'Cuando la capitalización cambia el tope', 2, 't-pn-reservas t-pn-aportes', 'pn2', enun, sol, 'Reserva legal del año S/&nbsp;17&nbsp;000 (con el capital inicial saldrían S/&nbsp;5&nbsp;000). Saldos finales: capital S/&nbsp;310&nbsp;000; reserva legal S/&nbsp;62&nbsp;000; resultados acumulados S/&nbsp;163&nbsp;000; total S/&nbsp;535&nbsp;000.')

def rl_ex(id_, num, title, d, ej, uai, tasa, cap, rl0, extra=''):
    ir = r2(tasa * uai); un = r2(uai - ir); rl, tope, esp, diez = reserva(un, cap, rl0)
    pc = ('%g' % (tasa * 100)).replace('.', '.')
    enun = ('Una empresa tiene utilidad antes del impuesto a la renta de S/&nbsp;' + f(uai) + ', capital social al cierre de S/&nbsp;' + f(cap) + ' y reserva legal inicial de S/&nbsp;' + f(rl0) +
            '. Tasa del impuesto: ' + pc + '&nbsp;%. Reserva legal 10&nbsp;% con tope de 20&nbsp;% del capital. ¿Cuánto se registra como reserva legal del año?' + extra)
    sol = '\n'.join([paso(1, 'Utilidad neta'),
        '      <div class="math">\\[\\text{IR}=' + pc + '\\%\\times' + tx(uai) + '=' + tx(ir) + '\\qquad\\ve{\\text{UN}}=' + tx(un) + '\\]</div>',
        paso(2, 'El 10 % y el espacio'),
        '      <div class="math">\\[10\\%\\times' + tx(un) + '=' + tx(diez) + '\\qquad\\text{tope}=' + tx(tope) + '\\qquad\\text{espacio}=' + tx(tope) + '-' + tx(rl0) + '=' + tx(esp) + '\\]</div>',
        '      <div class="math">\\[\\min(' + tx(diez) + ';\\;' + tx(esp) + ')=\\am{' + tx(rl) + '}\\]</div>',
        '      <p>' + ('Manda el tope: no cabe el 10&nbsp;% completo.' if rl < diez else 'Cabe el 10&nbsp;% completo.') + '</p>'])
    return X(id_, num, title, d, 't-pn-reservas', ej, enun, sol, 'Reserva legal del año: S/&nbsp;' + f(rl) + ' (utilidad neta S/&nbsp;' + f(un) + ').'), rl

def e31():
    a, rl = rl_ex('ex-pn3-1', '3.1', 'De la utilidad antes de impuestos a la reserva', 1, 'pn3', 300000, 0.295, 500000, 60000); assert rl == 21150; return a
def e32():
    a, rl = rl_ex('ex-pn3-2', '3.2', 'Tasa de 30 % y tope que limita', 2, 'pn3', 420000, 0.30, 200000, 22000); assert rl == 18000; return a

def e41():
    d, h, rl0, cap = 90000, 150000, 12000, 80000
    uai = h - d; ir = r2(0.295 * uai); un = r2(uai - ir); rl, tope, esp, diez = reserva(un, cap, rl0); assert (un, rl) == (42300, 4000)
    enun = ('En el balance constructivo de una empresa, las columnas del estado de resultados suman S/&nbsp;90&nbsp;000 en el debe y S/&nbsp;150&nbsp;000 en el haber. La reserva legal inicial es S/&nbsp;12&nbsp;000 y el capital social final, S/&nbsp;80&nbsp;000. IR 29.5&nbsp;%, reserva legal 10&nbsp;%. Calcule la utilidad neta y el incremento de la reserva legal.')
    sol = '\n'.join([paso(1, 'Utilidad antes de impuestos'), '      <div class="math">\\[150\\,000-90\\,000=60\\,000\\qquad\\text{IR}=17\\,700\\qquad\\ve{\\text{UN}}=42\\,300\\]</div>',
        paso(2, 'Reserva'), '      <div class="math">\\[10\\%\\times42\\,300=4\\,230\\qquad\\text{tope}=16\\,000\\qquad\\text{espacio}=16\\,000-12\\,000=4\\,000\\;\\Rightarrow\\;\\am{4\\,000}\\]</div>'])
    return X('ex-pn4-1', '4.1', 'Balance constructivo con utilidad', 2, 't-pn-reservas', 'pn4', enun, sol, 'Utilidad neta S/&nbsp;42&nbsp;300; reserva legal del año S/&nbsp;4&nbsp;000.')

def e42():
    enun = ('En el balance constructivo de otra empresa, las columnas del estado de resultados suman S/&nbsp;250&nbsp;000 en el debe y S/&nbsp;210&nbsp;000 en el haber. Reserva legal inicial S/&nbsp;5&nbsp;000; capital S/&nbsp;100&nbsp;000. IR 29.5&nbsp;%, reserva legal 10&nbsp;%. ¿Cuánto es el impuesto, la reserva del año y qué pasa con resultados acumulados?')
    sol = '\n'.join([paso(1, 'Resultado'), '      <div class="math">\\[210\\,000-250\\,000=-40\\,000\\]</div>',
        '      <p>El debe (gastos) es mayor que el haber (ingresos): hay <b>pérdida</b> de S/&nbsp;40&nbsp;000. Sin utilidad no se calcula impuesto a la renta (en este curso) ni reserva legal.</p>',
        paso(2, 'Efecto en el patrimonio'), '      <p>La pérdida entra al ECPN como (40&nbsp;000) en resultados acumulados. La reserva legal queda en S/&nbsp;5&nbsp;000.</p>'])
    return X('ex-pn4-2', '4.2', 'Cuando hay pérdida', 1, 't-pn-reservas t-pn-ecpn', 'pn4', enun, sol, 'Impuesto S/&nbsp;0; reserva legal del año S/&nbsp;0; resultados acumulados bajan S/&nbsp;40&nbsp;000.')

def panel():
    B = ['<div class="panel" id="pn-patrimonio-ejemplos" role="tabpanel" hidden>', '  ' + (LEG % NOTE), '  ' + DIFLEG,
         '  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría (uno por cada caja). Después hay dos ejemplos por cada ejercicio (2.1 y 2.2 se parecen al ejercicio 2), con cifras nuevas que cuadran.</p></div>',
         '  <div class="jump" aria-label="Ir a los ejemplos"><button data-go="grp-patrimonio-teo">Teoría</button><button data-go="ex-pn1-1">1</button><button data-go="ex-pn2-1">2</button></div>', '',
         '  <h2 class="ex-group" id="grp-patrimonio-teo">Ejemplos de la teoría</h2>', t1(), t2(), t3(), t4(), t5(),
         '  <h2 class="ex-group" id="grp-patrimonio-e1">Parecidos al ejercicio 1</h2>', e11(), e12(),
         '  <h2 class="ex-group" id="grp-patrimonio-e2">Parecidos al ejercicio 2</h2>', e21(), e22(),
         '  <h2 class="ex-group" id="grp-patrimonio-e3">Parecidos al ejercicio 3</h2>', e31(), e32(),
         '  <h2 class="ex-group" id="grp-patrimonio-e4">Parecidos al ejercicio 4</h2>', e41(), e42(), '</div>']
    return '\n'.join(B) + '\n'
