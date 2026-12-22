from lib import *

def pn1():
    cap0, rl0, ra0 = 235000, 45000, 175000
    aporte, un, fac, div = 250000, 45600, 20000, 50000
    capf = cap0 + aporte
    rl, tope, esp, diez = reserva(un, capf, rl0)
    assert rl == 4560
    tab, fin, tot = ecpn('EMDH S.A.C.', 'del 01 de enero al 31 de diciembre de 2024', ['Capital social', 'Reserva legal', 'Reserva facultativa', 'Resultados acumulados'],
                         [cap0, rl0, 0, ra0],
                         [('Aumento de capital en efectivo', {0: aporte}), ('Resultado del ejercicio 2024', {3: un}),
                          ('Reserva facultativa (voluntaria)', {2: fac, 3: -fac}), ('Declaración de dividendos', {3: -div}),
                          ('Reserva legal del periodo', {1: rl, 3: -rl})],
                         extra=('Comprobación: inicial + aporte + utilidad − dividendos', cap0 + rl0 + ra0 + aporte + un - div))
    assert fin == [485000, 49560, 20000, 146040] and tot == 700600
    enun = ('La empresa EMDH S.A.C. lo acaba de contratar a usted, destacado alumno de Fundamentos de Contabilidad, para que lo ayude a realizar el estado de cambios en el patrimonio neto. Se sabe lo siguiente:'
            '<ol><li>En enero de 2024, los socios realizan un aumento de capital por S/&nbsp;250&nbsp;000 en efectivo con el objetivo de mejorar la posición de la empresa.</li>'
            '<li>Los resultados del ejercicio 2024 fueron S/&nbsp;45&nbsp;600.</li><li>En junta de accionistas de diciembre 2023, se acuerda constituir de manera voluntaria una reserva por S/&nbsp;20&nbsp;000.</li>'
            '<li>En la misma junta, los accionistas deciden repartirse dividendos por S/&nbsp;50&nbsp;000, los cuales serán pagados en marzo del próximo año.</li></ol>'
            'Se solicita elaborar el estado de cambios en el patrimonio neto al cierre del 2024, sabiendo que los saldos iniciales fueron: capital social S/&nbsp;235&nbsp;000; reserva legal S/&nbsp;45&nbsp;000; resultados acumulados S/&nbsp;175&nbsp;000.')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        '      <div class="lect">1. Los socios realizan un <span class="u u-mo">aumento de capital por S/ 250 000</span> <span class="u u-az">en efectivo</span>. 2. Los <span class="u u-ve">resultados del ejercicio 2024 fueron S/ 45 600</span>. 3. Se acuerda constituir <span class="u u-mo">de manera voluntaria una reserva por S/ 20 000</span>. 4. Los accionistas deciden <span class="u u-mo">repartirse dividendos por S/ 50 000</span>, <span class="u u-na">que serán pagados en marzo del próximo año</span>.</div>',
        '      <p>Cuatro movimientos y una trampa: el enunciado no dice nada de la <b>reserva legal</b>, pero el curso la constituye siempre que hay utilidad. Otro detalle: la junta figura en «diciembre 2023», pero el caso pide registrar sus acuerdos en el ECPN de 2024 (si se hubieran registrado en 2023, ya estarían dentro de los saldos iniciales y no tendría sentido darlos). Los registramos en 2024.</p>',
        paso(2, 'Clasificar cada movimiento'),
        simple(['Hecho', 'Qué columna sube', 'Qué columna baja', '¿Cambia el total?'],
               [['Aumento de capital en efectivo', 'Capital social', '—', 'Sí, +250&nbsp;000'],
                ['Resultado del ejercicio', 'Resultados acumulados', '—', 'Sí, +45&nbsp;600'],
                ['Reserva voluntaria', 'Reserva facultativa', 'Resultados acumulados', 'No (traspaso)'],
                ['Dividendos declarados', '—', 'Resultados acumulados', 'Sí, −50&nbsp;000 (nace un pasivo)'],
                ['Reserva legal', 'Reserva legal', 'Resultados acumulados', 'No (traspaso)']], sticky=True),
        paso(3, 'Reserva legal con su tope'),
        '      <div class="math">\\[10\\%\\times\\ve{45\\,600}=4\\,560\\]</div>',
        '      <div class="math">\\[\\text{capital al cierre}=235\\,000+250\\,000=\\mo{485\\,000}\\qquad\\text{tope}=20\\%\\times485\\,000=97\\,000\\]</div>',
        '      <div class="math">\\[\\text{espacio}=97\\,000-45\\,000=52\\,000\\qquad\\min(4\\,560;\\,52\\,000)=\\am{4\\,560}\\]</div>',
        '      <p>El tope no limita: entra el 10 % completo. El tope se calcula con el capital <b>después</b> del aumento.</p>',
        paso(4, 'El estado de cambios en el patrimonio neto'),
        '      ' + tab,
        paso(5, 'Revisar'),
        '      <div class="math">\\[\\text{Resultados acumulados}=175\\,000+45\\,600-20\\,000-50\\,000-4\\,560=146\\,040\\]</div>',
        '      <div class="math">\\[\\text{Total}=455\\,000+250\\,000+45\\,600-50\\,000=700\\,600\\]</div>',
        '      <p>Los S/&nbsp;50&nbsp;000 de dividendos ya restan en el ECPN aunque se paguen en marzo: en el ESF aparecerán como <span class="c-pas">dividendos por pagar</span>.</p>'])
    resp = 'Saldos finales: capital social S/&nbsp;485&nbsp;000; reserva legal S/&nbsp;49&nbsp;560; reserva facultativa S/&nbsp;20&nbsp;000; resultados acumulados S/&nbsp;146&nbsp;040. Patrimonio total S/&nbsp;700&nbsp;600.'
    return article('ej', 'pn1', head(1, 'EMDH: aumento de capital, reserva voluntaria y dividendos', 2, '<span class="chip warnc">Sin solucionario</span>', 't-pn-ecpn t-pn-reservas', 'ex-pn1-1'), enun, sol, resp)

def pn2():
    # Ayfon (EF3, Semana 5)
    ef0, cxc0, prov0, mer0, maq, da0 = 200000, 10000, -1000, 50000, 90000, -9000
    cap0, rl0, ra0 = 300400, 3600, 36000
    assert ef0 + cxc0 + prov0 + mer0 + maq + da0 == cap0 + rl0 + ra0 == 340000
    vb, reb, pend = 1900000, 90000, 12000
    cb, rebc, cpend, fle = 343000, 3000, 8000, 21000
    dep = 0.10 * maq; robo, don, fin_g = 10000, 3500, 1000; sue, sue_p = 99900, 900; IF = 39000
    vn = vb - reb
    cn = cb - rebc + fle
    cv = mer0 + cn - IF - robo - don
    assert cv == 358500
    ub = vn - cv
    cxcf = cxc0 + pend; provf = 0.10 * cxcf; incob = provf - (-prov0)
    gop = sue + dep + robo + don + incob
    uo = ub - gop; uai = uo - fin_g; ir = r2(0.295 * uai); un = r2(uai - ir)
    assert (uai, ir, un) == (1326900, 391435.5, 935464.5)
    capz = r2(0.15 * un); div = 30000
    capf = r2(cap0 + capz)
    rl, tope, esp, diez = reserva(un, capf, rl0)
    rl_of = r2(0.2 * cap0 - rl0)   # lo que hizo el solucionario (capital inicial)
    ra_f = r2(ra0 + un - capz - div - rl)
    ef = ef0 + (vb - pend) - reb - (cb - cpend) + rebc - fle - fin_g - (sue - sue_p)
    assert ef == 1545000
    er = estado('Ayfon', 'Estado de resultados del 01 de enero al 31 de diciembre de 2022 · en soles', [
        ('row', 'Ventas brutas', vb, 'c-ing'), ('row', 'Devoluciones y rebajas sobre ventas', -reb, 'c-ing'), ('sub', 'Ventas netas', vn),
        ('row', 'Costo de ventas', -cv, 'c-ccv'), ('sub', 'Utilidad bruta', ub), ('grp', 'Partidas operativas', None),
        ('row', 'Gasto por sueldos', -sue, 'c-gas'), ('row', 'Gasto por depreciación de maquinarias', -dep, 'c-gas'), ('row', 'Pérdida por robo de mercadería', -robo, 'c-gas'),
        ('row', 'Gasto por donaciones', -don, 'c-gas'), ('row', 'Gasto por incobrables', -incob, 'c-gas'), ('sub', 'Utilidad operativa', uo),
        ('grp', 'Partidas financieras', None), ('row', 'Gastos financieros', -fin_g, 'c-gas'), ('sub', 'Utilidad antes de impuesto a la renta', uai),
        ('row', 'Impuesto a la renta (29.5 %)', -ir, 'c-gas'), ('tot', 'Utilidad neta', un)])
    tp = r2(ir + cpend + sue_p + div)
    ta = r2(ef + cxcf - provf + IF + maq + da0 - dep)
    tab, fin, totpn = ecpn('Ayfon', 'del 01 de enero al 31 de diciembre de 2022', ['Capital social', 'Reserva legal', 'Utilidades retenidas'],
                           [cap0, rl0, ra0],
                           [('Utilidad neta del ejercicio', {2: un}), ('Capitalización de utilidades (15 %)', {0: capz, 2: -capz}),
                            ('Dividendos declarados', {2: -div}), ('Reserva legal del periodo', {1: rl, 2: -rl})],
                           extra=('Patrimonio neto según el ESF (activo − pasivo)', r2(ta - tp)))
    act = [('grp', 'Activo corriente', None), ('row', 'Efectivo', ef, 'c-act'), ('row', 'Cuentas por cobrar comerciales', cxcf, 'c-act'),
           ('row', 'Provisión para incobrables', -provf, 'c-act'), ('row', 'Mercadería', IF, 'c-act'), ('sub', 'Total activo corriente', ef + cxcf - provf + IF),
           ('grp', 'Activo no corriente', None), ('row', 'Maquinarias y equipos', maq, 'c-act'), ('row', 'Depreciación acumulada', da0 - dep, 'c-act'),
           ('sub', 'Total activo no corriente', maq + da0 - dep)]
    pas = [('grp', 'Pasivo corriente', None), ('row', 'Tributos por pagar', ir, 'c-pas'), ('row', 'Cuentas por pagar comerciales', cpend, 'c-pas'),
           ('row', 'Sueldos por pagar', sue_p, 'c-pas'), ('row', 'Dividendos por pagar', div, 'c-pas'), ('sub', 'Total pasivo', tp),
           ('grp', 'Patrimonio neto', None), ('row', 'Capital social', fin[0], 'c-pn'), ('row', 'Reserva legal', fin[1], 'c-pn'), ('row', 'Utilidades retenidas', fin[2], 'c-pn'),
           ('sub', 'Total patrimonio neto', totpn)]
    esf = estado('Ayfon', 'Estado de situación financiera al 31 de diciembre de 2022 · en soles',
                 act + [('tot', 'Total activo', ta, '', 'ta')] + pas + [('tot', 'Total pasivo y patrimonio', r2(tp + totpn), '', 'tpp')], 'ta=tpp')
    assert abs(ta - (tp + totpn)) < 0.005
    ini = simple(['Cuenta', 'S/', 'Cuenta', 'S/'], [['Efectivo', ('n', ef0), 'Capital social', ('n', cap0)], ['Mercadería', ('n', mer0), 'Reserva legal', ('n', rl0)],
                 ['Cuentas por cobrar comerciales', ('n', cxc0), 'Utilidades retenidas', ('n', ra0)], ['Provisión para incobrables', ('n', prov0), '', ''],
                 ['Maquinarias y equipos', ('n', maq), '', ''], ['Depreciación acumulada', ('n', da0), '', ''], ['@tot', 'Total', ('n', 340000), 'Total', ('n', 340000)]], sticky=True)
    enun = ('La empresa Ayfon se dedica a la compra y venta de celulares. El gerente general le solicita que elabore el Estado de Resultados, el Estado de Situación Financiera y el Estado de Cambios en el Patrimonio Neto por el año 2022. Saldos al 01 de enero del 2022:'
            + ini + '<ul><li>Durante el año se realizaron ventas por S/&nbsp;1&nbsp;900&nbsp;000. Se otorgaron rebajas sobre ventas por S/&nbsp;90&nbsp;000 (ventas al contado). Al 31 de diciembre, quedó pendiente de cobro, por las ventas de este año, S/&nbsp;12&nbsp;000.</li>'
            '<li>Durante el año se adquirió mercadería por S/&nbsp;343&nbsp;000. Se recibieron rebajas sobre compras por S/&nbsp;3&nbsp;000. Al 31 de diciembre, quedó pendiente de pago S/&nbsp;8&nbsp;000.</li>'
            '<li>Durante el año se pagaron fletes y seguros sobre compras por S/&nbsp;21&nbsp;000.</li><li>La tasa por depreciación de las maquinarias y equipos es de 10&nbsp;% anual.</li>'
            '<li>El jefe de almacenes informó que detectó un robo de mercadería valorizada en S/&nbsp;10&nbsp;000.</li><li>El banco cobra por gastos financieros S/&nbsp;1&nbsp;000.</li>'
            '<li>Al final del año, la empresa realiza la donación de celulares al asilo de ancianos de Lima. El valor de los celulares donados ascendió a S/&nbsp;3&nbsp;500.</li>'
            '<li>Los sueldos del año ascendieron a S/&nbsp;99&nbsp;900. De este monto, S/&nbsp;900 queda pendiente de pago.</li><li>El inventario final de mercadería es de S/&nbsp;39&nbsp;000.</li>'
            '<li>El saldo final de la cuenta provisión para incobrables es equivalente al 10&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>'
            '<li>La tasa del impuesto a la renta es de 29.5&nbsp;% y la reserva legal es de 10&nbsp;% de la utilidad neta.</li>'
            '<li>Los accionistas realizan una capitalización de utilidades equivalente al 15&nbsp;% de la utilidad neta. Además acuerdan repartir dividendos por S/&nbsp;30&nbsp;000; estos dividendos serán pagados en marzo del próximo año.</li></ul>')
    sol = '\n'.join([
        paso(1, 'Leer el enunciado'),
        '      <div class="lect"><span class="u u-ve">Ventas por S/ 1 900 000</span>; <span class="u u-ve">rebajas sobre ventas S/ 90 000</span> (al contado, se devuelve efectivo); <span class="u u-az">pendiente de cobro S/ 12 000</span>. <span class="u u-ma">Compras S/ 343 000</span>, rebajas sobre compras S/ 3 000, <span class="u u-na">pendiente de pago S/ 8 000</span>; fletes S/ 21 000. Depreciación 10 %. <span class="u u-ma">Robo S/ 10 000</span>, <span class="u u-ma">donación S/ 3 500</span>, <span class="u u-ma">gastos financieros S/ 1 000</span>, <span class="u u-ma">sueldos S/ 99 900</span> (<span class="u u-na">S/ 900 por pagar</span>). Inventario final S/ 39 000. Provisión 10 % de las cuentas por cobrar. <span class="u u-mo">Reserva legal 10 %</span>, <span class="u u-mo">capitalización 15 % de la utilidad neta</span>, <span class="u u-mo">dividendos S/ 30 000</span> <span class="u u-na">a pagar en marzo</span>.</div>',
        '      <p>Orden de trabajo: primero el estado de resultados (da la utilidad neta), luego el ECPN (usa la utilidad neta) y al final el ESF (usa el patrimonio del ECPN).</p>',
        paso(2, 'Costo de ventas'),
        '      <div class="math">\\[\\text{Compras netas}=343\\,000-3\\,000+21\\,000=361\\,000\\]</div>',
        '      <div class="math">\\[\\text{CV}=\\underbrace{50\\,000}_{II}+\\underbrace{361\\,000}_{CN}-\\underbrace{39\\,000}_{IF}-\\underbrace{10\\,000}_{\\text{robo}}-\\underbrace{3\\,500}_{\\text{donación}}=358\\,500\\]</div>',
        '      <p>¿Por qué se restan el robo y la donación? Esa mercadería salió del almacén, pero <b>no se vendió</b>: no es costo de ventas. Se muestra aparte como gasto (pérdida por robo y gasto por donaciones). Si no se restara, se contaría dos veces.</p>',
        paso(3, 'Gastos que necesitan un cálculo'),
        '      <div class="math">\\[\\text{Depreciación}=10\\%\\times90\\,000=9\\,000\\]</div>',
        '      <div class="math">\\[\\text{CxC finales}=10\\,000+12\\,000=22\\,000\\qquad\\text{provisión final}=10\\%\\times22\\,000=2\\,200\\]</div>',
        '      <div class="math">\\[\\text{Gasto por incobrables}=2\\,200-1\\,000=1\\,200\\]</div>',
        '      <p>La provisión ya tenía S/&nbsp;1&nbsp;000: solo se registra como gasto lo que falta para llegar a S/&nbsp;2&nbsp;200. (Como el enunciado no dice que se cobraron las cuentas iniciales, se asume que siguen pendientes, igual que el solucionario.)</p>',
        paso(4, 'Estado de resultados'),
        '      ' + er,
        '      <div class="math">\\[\\text{IR}=29.5\\%\\times1\\,326\\,900=391\\,435.50\\qquad\\ve{\\text{UN}}=935\\,464.50\\]</div>',
        paso(5, 'Capitalización y reserva legal'),
        '      <div class="math">\\[\\text{Capitalización}=15\\%\\times935\\,464.50=140\\,319.68\\qquad\\text{capital al cierre}=300\\,400+140\\,319.68=\\mo{440\\,719.68}\\]</div>',
        '      <div class="math">\\[10\\%\\times935\\,464.50=93\\,546.45\\qquad\\text{tope}=20\\%\\times440\\,719.68=88\\,143.94\\]</div>',
        '      <div class="math">\\[\\text{espacio}=88\\,143.94-3\\,600=84\\,543.94\\qquad\\min(93\\,546.45;\\;84\\,543.94)=\\am{84\\,543.94}\\]</div>',
        '      <p>Aquí el tope <b>sí</b> limita: la empresa ganó muchísimo para el tamaño de su capital. La reserva legal termina exactamente en el 20 % del capital (S/&nbsp;88&nbsp;143.94).</p>',
        paso(6, 'Estado de cambios en el patrimonio neto'),
        '      ' + tab,
        '      <div class="math">\\[\\text{Utilidades retenidas}=36\\,000+935\\,464.50-140\\,319.68-30\\,000-84\\,543.94=716\\,600.88\\]</div>',
        paso(7, 'Efectivo final y estado de situación financiera'),
        '      <div class="math">\\[\\begin{aligned}\\az{\\text{Efectivo}}&=200\\,000+\\underbrace{1\\,888\\,000}_{\\text{cobros}}-\\underbrace{90\\,000}_{\\text{rebajas}}-\\underbrace{335\\,000}_{\\text{compras}}+\\underbrace{3\\,000}_{\\text{rebaja recibida}}\\\\&\\quad-\\underbrace{21\\,000}_{\\text{fletes}}-\\underbrace{1\\,000}_{\\text{banco}}-\\underbrace{99\\,000}_{\\text{sueldos}}=1\\,545\\,000\\end{aligned}\\]</div>',
        '      ' + esf,
        '      <p>El ESF cuadra y su patrimonio (S/&nbsp;1&nbsp;245&nbsp;464.50) es el total final del ECPN. El impuesto a la renta y los dividendos todavía no se pagaron: por eso son pasivos.</p>'])
    resp = ('Utilidad neta S/&nbsp;935&nbsp;464.50. ECPN: capital S/&nbsp;440&nbsp;719.68; reserva legal S/&nbsp;88&nbsp;143.94 (aumento de S/&nbsp;84&nbsp;543.94, limitado por el tope); utilidades retenidas S/&nbsp;716&nbsp;600.88; patrimonio S/&nbsp;1&nbsp;245&nbsp;464.50. '
            'ESF: total activo = total pasivo y patrimonio = S/&nbsp;1&nbsp;675&nbsp;800.')
    err = ('<b>En el solucionario:</b> el tope de la reserva legal se calcula con el capital <b>inicial</b> (20&nbsp;% de 300&nbsp;400 = 60&nbsp;080), y sale una reserva del año de S/&nbsp;{RL} con utilidades retenidas de S/&nbsp;744&nbsp;664.82. '
           'Con el criterio de las evaluaciones recientes (capital al cierre, después de capitalizar) la reserva del año es S/&nbsp;84&nbsp;543.94 y las utilidades retenidas S/&nbsp;716&nbsp;600.88. El patrimonio total y el ESF no cambian. '
           'Además, la capitalización aparece como 140&nbsp;319.67 (se truncó; redondeada es 140&nbsp;319.68).').replace('{RL}', f(rl_of))
    return article('ej', 'pn2', head(2, 'Ayfon: estado de resultados, ECPN y ESF', 3, '<span class="chip bad">Error en el solucionario</span>', 't-pn-reservas t-pn-aportes t-pn-ecpn', 'ex-pn2-1'), enun, sol, resp, err), fin, rl

def panel():
    a1 = pn1(); a2, fin2, rl2 = pn2(); a3 = pn3(); a4 = pn4()
    B = ['<div class="panel" id="pn-patrimonio-ejercicios" role="tabpanel" hidden>', '  ' + (LEG % NOTE), '  ' + DIFLEG,
         '  <div class="box"><p>Los ejercicios de patrimonio del material del curso: el caso 2 de la práctica dirigida 3 (2025-2) el ejercicio EF3 de «Para practicar» (semana 5), que pide el estado de resultados, el ECPN y el ESF, y dos preguntas de reserva legal de los seminarios de repaso del material más reciente. El primer paso es siempre leer el enunciado marcando cada dato con su color.</p></div>',
         '''  <div class="box">
    <h3>Errores encontrados</h3>
    <div class="tbl"><table>
      <thead><tr><th>Ejercicio</th><th>El solucionario dice</th><th>Lo correcto</th></tr></thead>
      <tbody>
        <tr><td>1 (PD3, caso 2)</td><td>No tiene solucionario</td><td>Patrimonio final S/&nbsp;700&nbsp;600, con reserva legal de S/&nbsp;4&nbsp;560 aunque el enunciado no la mencione</td></tr>
        <tr><td>2 (EF3, Ayfon)</td><td>Reserva legal del año S/&nbsp;56&nbsp;480 (tope con el capital inicial); utilidades retenidas S/&nbsp;744&nbsp;664.82</td><td>Reserva legal del año S/&nbsp;84&nbsp;543.94 (tope con el capital al cierre); utilidades retenidas S/&nbsp;716&nbsp;600.88. El total del patrimonio es el mismo</td></tr>
        <tr><td>3 y 4 (seminarios)</td><td>No tienen solucionario</td><td>3: a) S/&nbsp;40&nbsp;890. 4: b) S/&nbsp;2&nbsp;000 (manda el tope)</td></tr>
      </tbody>
    </table></div>
  </div>''',
         '  <div class="jump" aria-label="Ir al ejercicio"><button class="warnc" data-go="pn1">1</button><button class="bad" data-go="pn2">2</button><button class="warnc" data-go="pn3">3</button><button class="warnc" data-go="pn4">4</button></div>', '', a1, a2, a3, a4, '</div>']
    return '\n'.join(B) + '\n'

def mcl(opts): return '<ol type="a">' + ''.join('<li>%s</li>' % o for o in opts) + '</ol>'

def pn3():
    uai, cap, rl0 = 580000, 350000, 25000
    ir = r2(0.295 * uai); un = uai - ir
    rl, tope, esp, diez = reserva(un, cap, rl0); assert (ir, un, rl, esp) == (171100, 408900, 40890, 45000)
    enun = ('Skyler está revisando los registros de su car wash. Ha notado que el saldo inicial de la Reserva Legal es S/.&nbsp;25&nbsp;000 y del Capital Social es S/.&nbsp;350&nbsp;000. Asimismo, ha confirmado que la utilidad antes del Impuesto a la Renta es de S/.&nbsp;580&nbsp;000. '
            'La tasa del IR es 29.5&nbsp;% y de la RL es 10&nbsp;%. Señale la alternativa correcta:' + mcl(['Se debe registrar la Reserva Legal por S/.&nbsp;40&nbsp;890.', 'Se debe registrar la Reserva Legal por S/.&nbsp;45&nbsp;000.', 'Se debe registrar la Reserva Legal por S/.&nbsp;45&nbsp;890.', 'Ninguna de las anteriores.']))
    sol = '\n'.join([paso(1, 'Leer el enunciado'),
        '      <div class="lect">Reserva legal inicial <span class="u u-mo">S/. 25 000</span>; capital social <span class="u u-mo">S/. 350 000</span>; <span class="u u-ve">utilidad <b>antes</b> del impuesto a la renta S/. 580 000</span>; IR 29.5 %; RL 10 %.</div>',
        '      <p>Ojo con la palabra «antes»: la reserva se calcula sobre la utilidad <b>neta</b>. Primero hay que restar el impuesto.</p>',
        paso(2, 'Utilidad neta'), '      <div class="math">\\[\\text{IR}=29.5\\%\\times580\\,000=171\\,100\\qquad\\ve{\\text{UN}}=580\\,000-171\\,100=408\\,900\\]</div>',
        paso(3, 'Reserva con tope'), '      <div class="math">\\[10\\%\\times408\\,900=40\\,890\\qquad\\text{tope}=20\\%\\times350\\,000=70\\,000\\qquad\\text{espacio}=70\\,000-25\\,000=45\\,000\\]</div>',
        '      <div class="math">\\[\\min(40\\,890;\\;45\\,000)=\\am{40\\,890}\\]</div>',
        '      <p>Las otras alternativas son trampas: 45&nbsp;000 es el espacio hasta el tope (no el 10&nbsp;%), y 45&nbsp;890 no sale de ningún cálculo correcto. El 10&nbsp;% de la utilidad antes de impuestos sería 58&nbsp;000, que ni siquiera cabe.</p>'])
    return article('ej', 'pn3', head(3, 'Skyler: la reserva sale de la utilidad neta', 1, '<span class="chip warnc">Sin solucionario</span>', 't-pn-reservas t-er-niveles', 'ex-pn3-1'), enun, sol, 'a) Se debe registrar la reserva legal por S/.&nbsp;40&nbsp;890.')

def pn4():
    d, h, rl0, cap = 134000, 200000, 18000, 100000
    uai = h - d; ir = r2(0.295 * uai); un = r2(uai - ir)
    rl, tope, esp, diez = reserva(un, cap, rl0); assert (uai, ir, un, diez, rl) == (66000, 19470, 46530, 4653, 2000)
    enun = ('En el balance constructivo de la empresa Miramar se tiene la siguiente información: la suma del debe y del haber de las columnas del estado de resultados son de S/&nbsp;134&nbsp;000 y S/&nbsp;200&nbsp;000, respectivamente; el saldo inicial de reserva legal es de S/&nbsp;18&nbsp;000; '
            'el saldo final de capital social es de S/&nbsp;100&nbsp;000. Si la tasa del impuesto a la renta es de 29.5&nbsp;% y la reserva legal es de 10&nbsp;%, marque la afirmación correcta:'
            + mcl(['El impuesto a la renta es de S/&nbsp;19&nbsp;400.', 'El incremento de la reserva legal en el periodo es de S/&nbsp;2&nbsp;000.', 'El incremento de la reserva legal en el periodo es de S/&nbsp;4&nbsp;653.', 'La utilidad neta es de S/&nbsp;46&nbsp;500.', 'Ninguna respuesta es correcta.']))
    sol = '\n'.join([paso(1, 'Utilidad antes de impuestos desde el balance constructivo'),
        '      <p>En las columnas del estado de resultados, el <b>debe</b> junta los <span class="c-gas">gastos</span> (y el costo de ventas) y el <b>haber</b> junta los <span class="c-ing">ingresos</span>. La diferencia es la utilidad antes de impuestos.</p>',
        '      <div class="math">\\[\\text{UAI}=200\\,000-134\\,000=66\\,000\\qquad\\text{IR}=29.5\\%\\times66\\,000=19\\,470\\qquad\\ve{\\text{UN}}=46\\,530\\]</div>',
        paso(2, 'Reserva legal con tope'),
        '      <div class="math">\\[10\\%\\times46\\,530=4\\,653\\qquad\\text{tope}=20\\%\\times100\\,000=20\\,000\\qquad\\text{espacio}=20\\,000-18\\,000=2\\,000\\]</div>',
        '      <div class="math">\\[\\min(4\\,653;\\;2\\,000)=\\am{2\\,000}\\]</div>',
        '      <p>La alternativa c) es la trampa de quien olvida el tope. a) y d) tienen el impuesto y la utilidad mal redondeados (19&nbsp;470 y 46&nbsp;530).</p>'])
    return article('ej', 'pn4', head(4, 'Miramar: reserva desde el balance constructivo', 2, '<span class="chip warnc">Sin solucionario</span>', 't-pn-reservas t-er-niveles', 'ex-pn4-1'), enun, sol, 'b) El incremento de la reserva legal en el periodo es S/&nbsp;2&nbsp;000 (lo limita el tope).')
