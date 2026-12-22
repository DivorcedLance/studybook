"""Tema 2 · Estado de situación financiera (abreviatura esf)."""
from lib import *

EXTRA_GROUPS = [('grp-esf-g250', 'Ciclo 2025-0'), ('grp-esf-g242', 'Ciclo 2024-2'), ('grp-esf-g241', 'Ciclo 2024-1'), ('grp-esf-g240', 'Ciclo 2024-0'), ('grp-esf-g232', 'Ciclo 2023-2')]


# =================================================================== TEORÍA
def teoria():
    h = ''
    h += theory_box('t-esf-que', 't-az', '1. ¿Qué es el estado de situación financiera?',
        '    <p>Es el estado financiero que muestra los <span class="c-act">activos</span>, los <span class="c-pas">pasivos</span> y el <span class="c-pn">patrimonio</span> de una empresa. En clase se dice que es <b>una fotografía de la empresa a una fecha determinada</b> y que es <b>acumulativo</b>: sus saldos vienen desde que la empresa empezó.</p>\n'
        '    <p>El <b>encabezado</b> siempre tiene cuatro datos: nombre de la empresa, nombre del estado, fecha («Al 31 de diciembre de 2026») y moneda («Expresado en soles»).</p>\n'
        '    <p>El cuerpo sigue la ecuación contable: a un lado el activo (primero el corriente, luego el no corriente) y al otro el pasivo (corriente y no corriente) y el patrimonio. <b>Total activo = total pasivo + patrimonio.</b> «Corriente» quiere decir <b>dentro de los próximos 12 meses</b>; «no corriente», después de 12 meses.</p>',
        plan=['La fecha del ESF es <b>un día</b> («al 31 de marzo»), no un periodo. Es lo que más se equivoca en el encabezado.',
              'En los estados, los montos que restan (depreciación acumulada, estimación de cobranza dudosa, pérdidas) van <b>entre paréntesis</b> debajo de la cuenta a la que restan.',
              'En la PC1 se califica partida por partida (de 0.39 a 1.25 puntos cada saldo): un saldo bien calculado en el lugar equivocado (corriente en vez de no corriente) no suma.'],
        ex='ex-t-esf-que')

    h += theory_box('t-esf-act', 't-az', '2. Activo corriente y no corriente',
        '    ' + table([('Activo corriente (hasta 12 meses)', 'c-act'), ('Activo no corriente (más de 12 meses)', 'c-act')], [[
            '<b>A. Disponible</b>: Efectivo (caja y bancos) · Inversiones en valores de corto plazo.<br><b>B. Exigible</b>: Cuentas por cobrar comerciales · Estimación de cobranza dudosa (−) · Cuentas por cobrar al personal y accionistas · Entregas a rendir cuentas · Préstamos e intereses por cobrar · Otras cuentas por cobrar · Anticipo a proveedores.<br><b>C. Realizable</b>: Mercadería · Suministros · Mercadería en tránsito (existencias por recibir). En una industria: materia prima, productos en proceso y terminados.<br><b>Gastos pagados por adelantado de corto plazo</b>: publicidad, alquiler, seguro.',
            '<b>Activo fijo tangible</b> (inmueble, maquinaria y equipo): Terrenos · Inmuebles · Maquinaria y equipos · Vehículos · Muebles y enseres · Equipos diversos · Depreciación acumulada (−).<br><b>Intangible</b>: Patentes · Derechos de marca · Franquicias · Software · Amortización acumulada (−).<br><b>Inversiones de largo plazo</b>.<br><b>Pagados por adelantado de largo plazo</b> (la parte que se consumirá después de 12 meses).']], sticky=False),
        steps=['Ordena el activo corriente de lo más líquido a lo menos líquido: disponible, exigible, realizable y adelantados.',
               'Pon cada activo negativo justo debajo del activo al que resta.',
               'Revisa los dos casos que dependen de la intención o del plazo: inversiones y pagados por adelantado.'],
        plan=['<b>Inversiones</b>: si se compran «para especular» o «para venderlas en el corto plazo», son corrientes; si son «para tomar decisiones en la compañía» o «de largo plazo», no corrientes.',
              'Los <b>terrenos no se deprecian</b>. Los demás activos fijos sí; los intangibles se amortizan.',
              '<b>Mercadería en tránsito</b> (comprada, todavía no llega) es activo corriente, en una cuenta aparte de Mercadería.',
              'Un mismo pago adelantado puede partirse en dos: la parte de los próximos 12 meses es corriente y el resto, no corriente.'],
        ex='ex-t-esf-act')

    h += theory_box('t-esf-pas', 't-na', '3. Pasivo corriente y no corriente',
        '    ' + table([('Pasivo corriente (hasta 12 meses)', 'c-pas'), ('Pasivo no corriente (más de 12 meses)', 'c-pas')], [[
            'Sobregiro bancario · Tributos por pagar · Sueldos o remuneraciones por pagar · Beneficios sociales por pagar · Cuentas por pagar comerciales · Anticipo de clientes · Préstamos por pagar de corto plazo · Intereses por pagar · Dividendos por pagar · Cuentas por pagar diversas · Cobrados por adelantado de corto plazo (alquileres, intereses, ventas)',
            'Deudas a largo plazo · Bonos por pagar · Préstamos por pagar de largo plazo · Intereses por pagar de largo plazo · Cobrados por adelantado de largo plazo']], sticky=False) + '\n'
        '    <p><b>Porción corriente de la deuda.</b> De una deuda de largo plazo, lo que vence en los próximos 12 meses se presenta como pasivo corriente. Ejemplo: un préstamo de 600&nbsp;000 en 60 cuotas mensuales de 10&nbsp;000; después de pagar la primera, quedan 590&nbsp;000: las 12 cuotas siguientes (\\(12\\times10\\,000=\\na{120\\,000}\\)) son corrientes y el resto (\\(\\na{470\\,000}\\)) no corriente.</p>\n'
        '    <p><b>Sobregiro bancario.</b> Si al final el saldo de Efectivo sale negativo, el banco nos prestó: se presenta Efectivo en 0 y la diferencia como Sobregiro bancario (pasivo corriente).</p>',
        steps=['Clasifica cada deuda por su vencimiento: ¿se paga dentro de 12 meses?',
               'Si una deuda se paga en cuotas, cuenta las cuotas de los próximos 12 meses: esa es la parte corriente.',
               'Si el efectivo quedó negativo, reclasifícalo como sobregiro.'],
        plan=['Un préstamo que vence <b>en 12 meses exactos</b> es corriente (PC1 2026-1).',
              'Un préstamo que solo «se solicitó» y no se recibió <b>no se registra</b>: no hay dinero ni deuda todavía.',
              'Los intereses se registran cuando se devengan (mes a mes), aunque se paguen después. Si se pagarán junto con el préstamo dentro de varios años, son intereses por pagar de <b>largo</b> plazo.',
              '<b>Anticipo de clientes</b> es pasivo: la empresa cobró y todavía debe entregar la mercadería. Cuando la entrega, baja el anticipo y se registra la venta (y su costo).',
              'Proveedores de mercadería → Cuentas por pagar comerciales. Compras al crédito de activos fijos o servicios → Otras cuentas por pagar (o diversas).'],
        ex='ex-t-esf-pas')

    h += theory_box('t-esf-pn', 't-mo', '4. El patrimonio',
        '    <p>Son los «derechos internos» del negocio: lo de los dueños. Es la parte que queda de los activos después de restar los pasivos.</p>\n'
        '    <ul><li><b class="c-pn">Capital social</b>: los aportes de los socios para constituir la empresa (y los aumentos), respaldados en acciones.</li>'
        '<li><b class="c-pn">Reservas</b>: legal (la exige la ley), estatutaria (la pide el estatuto), contractual (la exige un contrato) y facultativa o voluntaria.</li>'
        '<li><b class="c-pn">Resultados acumulados</b> (utilidades retenidas): las utilidades netas desde el inicio que no se repartieron. Cambian con el resultado de cada año, la reserva legal, los dividendos y las capitalizaciones. Si son negativos se llaman <b>pérdidas acumuladas</b> y restan.</li></ul>\n'
        '    <div class="math">\\[\\mo{\\text{Resultados acumulados finales}}=\\text{iniciales}+\\ve{\\text{utilidad neta}}§-\\mo{\\text{reserva legal del ejercicio}}-\\text{dividendos}\\]</div>',
        plan=['En los solucionarios de la PC1 el <b>resultado del ejercicio se suma dentro de Resultados acumulados</b> (no se presenta en una fila aparte).',
              'Un aporte adicional de los socios aumenta el Capital social, no los resultados.',
              'La reserva legal sale de las utilidades: pasa de Resultados acumulados a Reserva legal. El patrimonio total no cambia.'],
        ex='ex-t-esf-pn')

    h += theory_box('t-esf-dep', 't-ma', '5. Depreciación y amortización',
        '    <p>Los activos fijos se desgastan: cada periodo una parte de su costo se vuelve <span class="c-gas">gasto por depreciación</span>. Lo acumulado se guarda en <span class="c-act">Depreciación acumulada</span>, un activo negativo que resta al costo. Con los intangibles es igual, pero se llama <b>amortización</b>.</p>\n'
        '    <div class="math">\\[\\ma{\\text{Gasto anual}}=\\frac{\\text{Costo}-\\text{Valor de rescate}}{\\text{Vida útil (años)}}\\qquad \\text{Tasa}=\\frac{1}{\\text{Vida útil}}\\times100\\%\\]</div>\n'
        '    <div class="math">\\[\\ma{\\text{Gasto mensual}}=\\frac{\\text{Gasto anual}}{12}\\qquad \\az{\\text{Depreciación acumulada}}=\\text{gasto mensual}\\times\\text{meses de uso}\\]</div>\n'
        '    <p>Ejemplo de clase: costo 5&nbsp;000, vida útil 5 años, rescate 10 % del costo: \\((5\\,000-500)\\div5=900\\) por año. El otro método del curso, <b>unidades de producción</b>, reparte \\((\\text{costo}-\\text{rescate})\\) entre las unidades que el activo producirá en toda su vida.</p>',
        steps=['Valor depreciable = costo − valor de rescate (si el rescate es un %, calcúlalo sobre el costo).',
               'Gasto anual: divide entre la vida útil, o multiplica por la tasa anual.',
               'Gasto mensual = anual ÷ 12.',
               'Cuenta los meses desde la compra hasta la fecha del ESF.',
               'Depreciación acumulada = mensual × meses. Valor en libros = costo − depreciación acumulada.'],
        plan=['Con tasa: «20 % anual» es lo mismo que 5 años. Los solucionarios aplican la tasa sobre (costo − rescate): \\((6\\,800-500)\\times20\\%=1\\,260\\).',
              'Contar meses con cuidado: del 01/05/2019 al 31/12/2024 son \\(8+5\\times12=68\\) meses. Un truco: los meses del primer año, más 12 por cada año completo.',
              'Si la compra es el día 1, ese mes cuenta completo. Compras a mitad de mes: el patrón de los solucionarios es que si se compra hasta el día 15, ese mes cuenta; si se compra después del 15, se empieza el mes siguiente (12/03 → marzo, 14/05 → mayo, 16/06 → julio). No es una regla escrita del curso: escribe siempre qué meses cuentas.',
              'En la plantilla la depreciación es: <span class="c-act">−Depreciación acumulada</span> y <span class="c-gas">−Resultados acumulados</span>. No toca el Efectivo: nadie paga la depreciación.',
              'La depreciación acumulada nunca pasa del valor depreciable.'],
        ex='ex-t-esf-dep')

    h += theory_box('t-esf-adel', 't-ve', '6. Pagos y cobros adelantados, anticipos y estimaciones',
        '    <p><b>Pagado por adelantado</b> (seguro, alquiler, publicidad, servicios): al pagar es un <span class="c-act">activo</span>; cada mes se consume una parte, que pasa a <span class="c-gas">gasto</span> (devengado). Lo que queda se separa: los próximos 12 meses son corriente y el resto, no corriente.</p>\n'
        '    <p>Ejemplo: seguro de 36&nbsp;000 por 3 años desde el 1 de abril. Por mes: \\(36\\,000\\div36=1\\,000\\). Al 31 de diciembre se consumieron 9 meses (9&nbsp;000 de gasto). Quedan 27&nbsp;000: <span class="c-act">12&nbsp;000 corriente</span> y <span class="c-act">15&nbsp;000 no corriente</span>.</p>\n'
        '    <p><b>Cobrado por adelantado / anticipo de clientes</b>: es <span class="c-pas">pasivo</span>; cuando se entrega lo vendido, baja el pasivo y se registra el ingreso.</p>\n'
        '    <p><b>Anticipo a proveedores</b>: es <span class="c-act">activo</span>. Cuando llega la mercadería, baja el anticipo y sube Mercadería. Una devolución que el proveedor deja como «saldo a favor» también es anticipo a proveedores.</p>\n'
        '    <p><b>Entregas a rendir cuentas</b>: dinero dado a un trabajador para gastos de la empresa. Al rendir: los comprobantes son gasto, lo devuelto vuelve a Efectivo y lo que no devuelve pasa a <span class="c-act">Cuentas por cobrar al personal</span>. Si todavía no rinde, sigue como entrega a rendir.</p>\n'
        '    <p><b>Estimación de cobranza dudosa</b>: la parte de las cuentas por cobrar que probablemente no se cobrará; es un activo negativo. Si la política es «10 % de las cuentas por cobrar finales», el <b>gasto</b> del periodo es la diferencia entre la estimación que debe quedar y la que ya había.</p>\n'
        '    <div class="math">\\[\\ma{\\text{Gasto por cobranza dudosa}}=\\%\\times\\text{CxC final}§-\\text{estimación inicial}\\]</div>',
        plan=['Si la estimación que debe quedar es <b>menor</b> que la que había, la diferencia aumenta los resultados (se revierte), como en la PD2.',
              'Una «ganancia del 40 %» es sobre el costo: costo = precio ÷ 1.40.',
              'El flete pagado para traer la mercadería es parte de su costo: suma a Mercadería, no es gasto.',
              'Con «el contrato se firmó y pagó el 01/05 por un año» y un saldo dado al 30/06, el saldo corresponde a los 10 meses que faltan: divide entre 10 para tener el monto mensual.'],
        ex='ex-t-esf-adel')

    h += theory_box('t-esf-ir', 't-mo', '7. Impuesto a la renta y reserva legal',
        '    <div class="math">\\[\\text{UAI}=\\ve{\\text{Ingresos}}-\\ma{\\text{Gastos (incluido el costo de ventas)}}\\]</div>\n'
        '    <div class="math">\\[\\na{\\text{Impuesto a la renta}}=\\text{UAI}\\times\\text{tasa}\\qquad \\ve{\\text{Utilidad neta}}=\\text{UAI}-\\na{\\text{IR}}\\]</div>\n'
        '    <div class="math">\\[\\mo{\\text{Reserva legal del ejercicio}}=10\\%\\times\\ve{\\text{UN}}§\\text{sin que la reserva acumulada}§\\text{pase de }20\\%\\text{ del capital}\\]</div>\n'
        '    <p>El impuesto se debe al Estado (se paga en marzo del año siguiente): va a <span class="c-pas">Tributos por pagar</span>, pasivo corriente. La tasa es la que diga el enunciado (29.5 % o 30 %).</p>',
        steps=['Calcula la utilidad antes de impuestos (UAI): ingresos − costo de ventas − gastos del periodo.',
               'IR = UAI × tasa → súmalo a Tributos por pagar.',
               'Utilidad neta = UAI − IR.',
               'Reserva legal: 10 % de la utilidad neta. Revisa el tope: reserva inicial + reserva del ejercicio ≤ 20 % del capital; si se pasa, solo se separa lo que falta para llegar al tope.',
               'Resultados acumulados finales = iniciales + utilidad neta − reserva del ejercicio.'],
        plan=['«Provisionar el incremento del saldo de la cuenta, de corresponder» (PC1 2026-1) es pedir que revises el tope.',
              'Si los saldos dicen «Tributos por pagar (sin IR)», el IR del año se suma a ese saldo (PC1 2026-0).',
              'Con pérdidas acumuladas, el solucionario de 2026-0 igual separa el 10 % de la utilidad neta del año: sigue ese criterio.',
              'La reserva legal no es gasto y no cambia el total del patrimonio: mueve dinero de una cuenta del patrimonio a otra.',
              'Si el enunciado dice «no se calcula el impuesto ni la reserva legal», no los calcules.'],
        ex='ex-t-esf-ir')

    h += theory_box('t-esf-armar', 't-az', '8. Armar el ESF y completar datos faltantes',
        '    <p>Las preguntas de la PC1 son de tres tipos: (a) una lista de saldos que hay que ordenar (con impuesto, reserva y reclasificaciones), (b) un ESF inicial más transacciones (se resuelve con la plantilla) y (c) un ESF con «faltan datos».</p>\n'
        '    <div class="math">\\[\\text{Capital de trabajo}=\\az{\\text{Activo corriente}}-\\na{\\text{Pasivo corriente}}\\]</div>',
        steps=['Clasifica cada cuenta: activo corriente, activo no corriente, pasivo corriente, pasivo no corriente o patrimonio.',
               'Reclasifica: sobregiro, porción corriente de las deudas, partes de corto y largo plazo de los adelantados.',
               'Si hay «utilidad antes de impuestos» o ingresos y gastos en la lista, conviértelos en IR, reserva legal y resultados acumulados: <b>no son cuentas del ESF</b>.',
               'Ordena, suma los subtotales y comprueba total activo = total pasivo + patrimonio.',
               'Para datos faltantes: usa las igualdades (activo corriente = total activo − activo no corriente; pasivo = total pasivo y patrimonio − patrimonio; estimación = % de las cuentas por cobrar).'],
        plan=['En «faltan datos», primero calcula lo que sale directo (depreciaciones), después lo que sale de un total y al final lo que sale de una igualdad.',
              'Las cuentas de signo negativo de una lista pueden venir sin signo (Cementos Nórdicos): igual se restan.',
              'No confundas «Total pasivo» con «Total pasivo y patrimonio».',
              'Revisa el encabezado: empresa, «Estado de situación financiera», «Al …» y moneda.'],
        ex='ex-t-esf-armar')
    return h


# =================================================================== utilidades
def ir_rl(uai, tasa, capital, rl_ini, aplica_rl=True):
    ir = r2(uai * tasa) if uai > 0 else 0
    un = r2(uai - ir)
    if not aplica_rl or un <= 0:
        return ir, un, 0, ''
    rl = r2(un * 0.10)
    tope = r2(capital * 0.20)
    nota = f'10 % × {nf(un)} = {nf(rl)}; tope 20 % × {nf(capital)} = {nf(tope)}; '
    if rl_ini + rl > tope:
        rl = r2(max(0, tope - rl_ini))
        nota += f'como ya hay {nf(rl_ini)}, solo cabe {nf(rl)}.'
    else:
        nota += f'{nf(rl_ini)} + {nf(rl)} = {nf(rl_ini + rl)} no pasa el tope.'
    return ir, un, rl, nota


def calc_ir_html(uai, tasa, un, ir, rl, nota, extra=''):
    h = (f'<div class="math">\\[\\text{{UAI}}={mj(uai)}\\qquad \\na{{\\text{{IR}}}}={mj(uai)}\\times{tasa*100:g}\\%={mj(ir)}\\qquad \\ve{{\\text{{UN}}}}={mj(uai)}-{mj(ir)}={mj(un)}\\]</div>\n')
    if rl or nota:
        h += f'<p>Reserva legal: {nota}</p>\n'
    return h + extra


def classify_table(items):
    G = {'AC': ('Activo corriente', 'c-act'), 'ANC': ('Activo no corriente', 'c-act'), 'PC': ('Pasivo corriente', 'c-pas'), 'PNC': ('Pasivo no corriente', 'c-pas'), 'PN': ('Patrimonio', 'c-pn')}
    rows = [[nm, (nf(v), 'n'), (G[g][0], G[g][1])] for nm, g, v in items]
    return table(['Cuenta', ('Monto', 'n'), 'Clasificación'], rows, sticky=False)


def uai_of(c, from_op=1):
    """suma de los cambios en Resultados acumulados de las transacciones (sin saldo inicial)"""
    return r2(sum(d.get('ra', 0) for n, t, d, tg in c.ops if n != 'SI'))


# =================================================================== EJERCICIOS
FCINV = [('Efectivo', 'AC', 20000), ('Inversiones en valores CP', 'AC', 100000), ('Cuentas por cobrar comerciales', 'AC', 46000), ('Estimación ctas. cob. dudosa (prov. por incobrables)', 'AC', -3600),
         ('Cuentas por cobrar al personal', 'AC', 10800), ('Entregas a rendir cuentas', 'AC', 30000), ('Anticipo a proveedores', 'AC', 44000), ('Mercadería', 'AC', 180000), ('Mercadería en tránsito', 'AC', 22900),
         ('Alquileres pagados por adelantado CP', 'AC', 48000), ('Inversiones en valores LP', 'ANC', 180000), ('Terrenos', 'ANC', 900000), ('Inmuebles', 'ANC', 1000000), ('Depreciación acumulada de inmuebles', 'ANC', -50000),
         ('Maquinarias y equipos', 'ANC', 91000), ('Depreciación acumulada de maquinarias y equipos', 'ANC', -9100), ('Vehículos', 'ANC', 100000), ('Depreciación acumulada de vehículos', 'ANC', -10000),
         ('Derecho de marca', 'ANC', 70000), ('Amortización acumulada de derecho de marca', 'ANC', -3500), ('Alquileres pagados por adelantado LP', 'ANC', 24000),
         ('Sobregiro bancario', 'PC', 2000), ('Tributos por pagar', 'PC', 30000), ('Sueldos por pagar', 'PC', 24000), ('Cuentas por pagar comerciales', 'PC', 174000), ('Otras cuentas por pagar', 'PC', 6420),
         ('Anticipo de clientes', 'PC', 44200), ('Préstamo por pagar CP', 'PC', 200000), ('Préstamo por pagar LP', 'PNC', 600000),
         ('Capital social', 'PN', 1500000), ('Reserva legal', 'PN', 44000), ('Reserva facultativa', 'PN', 24000), ('Resultados acumulados (utilidades retenidas)', 'PN', 141880)]
HALA = [('Efectivo', 'AC', 50000), ('Inversiones en valores de corto plazo', 'AC', 20000), ('Cuentas por cobrar comerciales', 'AC', 12000), ('Mercadería', 'AC', 11000),
        ('Edificio', 'ANC', 134000), ('Dep. acumulada de edificios', 'ANC', -13400), ('Maquinarias y equipos', 'ANC', 87000), ('Dep. acumulada de maquinaria y equipos', 'ANC', -5600),
        ('Tributos por pagar', 'PC', 30000), ('Cuentas por pagar comerciales', 'PC', 15000), ('Sueldos por pagar', 'PC', 20000), ('Préstamo por pagar de largo plazo', 'PNC', 20000),
        ('Capital social', 'PN', 180000), ('Reserva legal', 'PN', 5000), ('Resultados acumulados', 'PN', 25000)]
VISCA = [('Efectivo', 'AC', 52100), ('Inversión en valores de corto plazo', 'AC', 22000), ('Cuentas por cobrar comerciales', 'AC', 46700), ('Otras cuentas por cobrar', 'AC', 4300), ('Entregas a rendir cuentas', 'AC', 1400),
         ('Anticipo a proveedores', 'AC', 20000), ('Mercadería', 'AC', 101000), ('Alquileres pagados por adelantado de corto plazo', 'AC', 12000),
         ('Inversiones en valores de largo plazo', 'ANC', 120000), ('Terrenos', 'ANC', 500000), ('Maquinarias y equipo', 'ANC', 234000), ('Depreciación acumulada de maquinarias y equipo', 'ANC', -11700),
         ('Vehículos', 'ANC', 45000), ('Depreciación acumulada de vehículos', 'ANC', -4000), ('Derecho de marca', 'ANC', 120000), ('Amortización acumulada de derecho de marca', 'ANC', -12000),
         ('Tributos por pagar', 'PC', 20400), ('Cuentas por pagar comerciales', 'PC', 254900), ('Sueldos por pagar', 'PC', 69000), ('Otras cuentas por pagar', 'PC', 32100), ('Préstamo por pagar corto plazo', 'PC', 80000),
         ('Préstamo por pagar de largo plazo', 'PNC', 120000), ('Capital social', 'PN', 560900), ('Reserva legal', 'PN', 15500), ('Resultados acumulados (utilidades retenidas)', 'PN', 98000)]
CEMENTOS = [('Efectivo', 'AC', 20000), ('Inversiones en valores de corto plazo', 'AC', 15000), ('Cuentas por cobrar comerciales', 'AC', 41000), ('Estimación para cuentas de cobranza dudosa', 'AC', -80),
            ('Cuentas por cobrar al personal y accionistas', 'AC', 12000), ('Entregas a rendir cuentas', 'AC', 50), ('Anticipo a proveedores', 'AC', 250), ('Otras cuentas por cobrar', 'AC', 250),
            ('Mercadería', 'AC', 65000), ('Mercadería en tránsito', 'AC', 2500), ('Suministros diversos', 'AC', 950), ('Alquiler pagado por adelantado corto plazo', 'AC', 1200),
            ('Inversiones en valores de largo plazo', 'ANC', 20000), ('Terrenos', 'ANC', 100000), ('Inmuebles', 'ANC', 350000), ('Depreciación acumulada de inmuebles', 'ANC', -17000),
            ('Maquinarias y equipos', 'ANC', 220000), ('Depreciación acumulada de maquinarias y equipos', 'ANC', -26000), ('Muebles y enseres', 'ANC', 3000), ('Depreciación acumulada de muebles y enseres', 'ANC', -500),
            ('Vehículos', 'ANC', 35000), ('Depreciación acumulada de vehículos', 'ANC', -3500), ('Intangibles', 'ANC', 2000), ('Amortización acumulada de intangibles', 'ANC', -500),
            ('Sobregiro bancario', 'PC', 650), ('Tributos por pagar', 'PC', 8000), ('Remuneraciones por pagar', 'PC', 6000), ('Beneficios sociales de los trabajadores por pagar', 'PC', 340),
            ('Cuentas por pagar comerciales', 'PC', 80000), ('Cuentas por pagar diversas', 'PC', 3500), ('Préstamo por pagar de corto plazo', 'PC', 18500), ('Anticipo de clientes', 'PC', 1000),
            ('Dividendos por pagar', 'PC', 2000), ('Publicidad cobrada por adelantado corto plazo', 'PC', 700), ('Préstamo por pagar de largo plazo', 'PNC', 74000),
            ('Capital social', 'PN', 557000), ('Reserva legal', 'PN', 25000), ('Reserva estatutaria', 'PN', 3500), ('Reserva contractual', 'PN', 430), ('Reserva facultativa', 'PN', 4000), ('Resultados acumulados', 'PN', 56000)]


def lista_enun(items, absneg=False):
    xs = items[:]
    xs = sorted(xs, key=lambda x: x[0])
    return '; '.join(f'{nm} {nf(abs(v) if absneg else v)}' for nm, g, v in xs) + '.'


def case_pacifico():
    c = Case(names={'prcp': 'Obligaciones financieras de corto plazo', 'prlp': 'Obligaciones financieras de largo plazo', 'est': 'Estimación de cobranza dudosa', 'ra': 'Utilidades retenidas'})
    c.ini(ef=359167, cxc=220000, est=-28000, ocxc=70000, mer=80000, servcp=20000, ter=1500000, ime=3550000, da_ime=-100583,
          trib=25000, cxp=130000, ocxp=10000, prcp=183000, prlp=732000, cap=2660000, rl=300000, ra=1630584)
    c.op(1, '10/07 Pago a proveedores.', ef=-50000, cxp=-50000)
    c.op(2, '15/07 Mercadería al contado.', mer=300000, ef=-300000)
    c.op('3a', '18/08 Venta de 350 000: mitad contado, mitad crédito.', {'ra': 'ing'}, ef=175000, cxc=175000, ra=350000)
    c.op('3b', 'Costo de esa venta.', {'ra': 'ccv'}, mer=-200000, ra=-200000)
    c.op(4, '15/09 Pago de todos los tributos.', ef=-25000, trib=-25000)
    c.op(5, '01/10 «Se solicitó» un préstamo: no dice que se recibió. No se registra.')
    c.op(6, '18/10 Entrega a rendir cuentas al gerente general.', earc=7500, ef=-7500)
    c.op(7, '30/10 Rinde 6 500 en gastos y no devuelve los 1 000 restantes: los debe a la empresa.', {'ra': 'gas'}, earc=-7500, cxcp=1000, ra=-6500)
    c.op(8, '10/11 Cobro del saldo de la venta del 18/08.', ef=175000, cxc=-175000)
    c.op(9, '05/12 Acciones de un competidor para influir en sus decisiones a largo plazo: inversión no corriente.', invlp=75000, ef=-75000)
    c.op('a', 'Depreciación del semestre: 3 550 000 × 85 % ÷ 15 ÷ 2 = 100 583 (redondeado a soles).', {'ra': 'gas'}, da_ime=-100583, ra=-100583)
    c.op('b', 'Servicios: el contrato pagado el 01/05 por un año deja 10 meses al 30/06 → 2 000 por mes; julio-diciembre = 12 000.', {'ra': 'gas'}, servcp=-12000, ra=-12000)
    c.op('c₁', '01/07 Se paga el recibo de luz, agua y teléfono de junio (saldo de Otras cuentas por pagar).', ef=-10000, ocxp=-10000)
    c.op('c₂', 'LAT de julio a diciembre: 6 × 10 000; se pagan julio-noviembre y diciembre queda por pagar.', {'ra': 'gas'}, ef=-50000, ocxp=10000, ra=-60000)
    c.op('d', 'Sueldos del semestre, pagados cada mes.', {'ra': 'gas'}, ef=-200000, ra=-200000)
    c.op('e', 'Estimación: 10 % × 220 000 = 22 000; había 28 000 → se revierte 6 000.', {'ra': 'ing'}, est=6000, ra=6000)
    c.op('f', 'Cuota semestral: 183 000 ÷ 2 = 91 500; intereses 915 000 × 5 % × 6/12 = 22 875. Tras pagar, las 2 cuotas de los próximos 12 meses (183 000) siguen en corto plazo: baja el largo plazo.', {'ra': 'gas'}, ef=-114375, prlp=-91500, ra=-22875)
    return c


def case_harvey():
    c = Case(names={'antc': 'Anticipo de clientes (venta diferida)', 'antp': 'Anticipo a proveedores (saldo a favor)', 'ra': 'Utilidades retenidas', 'segcp': 'Seguro pagado por adelantado CP', 'seglp': 'Seguro pagado por adelantado LP'})
    c.ini(ef=300000, mer=120000, inm=250000, da_inm=-37500, cap=315000, rl=50000, ra=267500)
    c.op(1, '15/02 Mercadería al crédito (180 000) más el transporte pagado (500): el flete es parte del costo.', mer=180500, cxp=180000, ef=-500)
    c.op(2, '19/02 Pago de esa deuda.', ef=-180000, cxp=-180000)
    c.op(3, '20/02 Devolución de 3 500 que el proveedor deja como saldo a favor.', mer=-3500, antp=3500)
    c.op('4a', '18/03 Venta de 360 000: 60 % contado, 40 % crédito.', {'ra': 'ing'}, ef=216000, cxc=144000, ra=360000)
    c.op('4b', 'Ganancia del 80 % sobre el costo: costo = 360 000 ÷ 1.80.', {'ra': 'ccv'}, mer=-200000, ra=-200000)
    c.op('5a', '01/04 Seguro de 3 años (1 000 por mes). Al cierre quedarán 12 000 de 2023 (CP) y 15 000 de 2024-2025 (LP).', segcp=12000, seglp=24000, ef=-36000)
    c.op('5b', 'Seguro consumido abril-diciembre: 9 × 1 000.', {'ra': 'gas'}, seglp=-9000, ra=-9000)
    c.op(6, '18/04 Cobro de la venta del 18/03.', ef=144000, cxc=-144000)
    c.op('7a', '20/04 Venta al contado de mercadería de 20 000 con 90 % de ganancia: 20 000 × 1.90.', {'ra': 'ing'}, ef=38000, ra=38000)
    c.op('7b', 'Costo.', {'ra': 'ccv'}, mer=-20000, ra=-20000)
    c.op('8a', '01/05 Préstamo de 500 000 que se paga con sus intereses en 2025: largo plazo.', ef=500000, prlp=500000)
    c.op('8b', 'Intereses mayo-diciembre: 8 × 500, se pagarán en 2025.', {'ra': 'gas'}, intlp=4000, ra=-4000)
    c.op(9, '14/05 Vehículo al crédito.', veh=50000, ocxp=50000)
    c.op(10, '20/06 Adelanto de un cliente para una venta futura: pasivo.', ef=25000, antc=25000)
    c.op('11a', '18/08 Venta de 12 000 pagada con el adelanto.', {'ra': 'ing'}, antc=-12000, ra=12000)
    c.op('11b', 'Costo.', {'ra': 'ccv'}, mer=-4000, ra=-4000)
    c.op(12, '15/09 Acciones para especular: corto plazo.', inv=35000, ef=-35000)
    c.op('13a', '01/10 Derecho de marca por 4 años.', marca=240000, ef=-240000)
    c.op('13b', 'Amortización octubre-diciembre: 240 000 ÷ 48 × 3.', {'ra': 'gas'}, am_marca=-15000, ra=-15000)
    c.op(14, '20/10 Mercadería de China al crédito; llega en febrero: en tránsito.', mert=12500, cxp=12500)
    c.op('15a', '01/11 Préstamo de 600 000 en 60 cuotas mensuales de 10 000 desde el 01/12.', ef=600000, prcp=120000, prlp=480000)
    c.op('15b', '01/12 Primera cuota más el interés de noviembre. Las 12 cuotas de 2023 siguen en CP; baja el LP.', {'ra': 'gas'}, ef=-11500, prlp=-10000, ra=-1500)
    c.op('15c', 'Interés de diciembre: se paga el 01/01.', {'ra': 'gas'}, intcp=1500, ra=-1500)
    c.op(16, '02/12 Entregas a rendir: 10 000 al gerente y 5 000 al asistente.', earc=15000, ef=-15000)
    c.op(17, '10/12 Mercadería al crédito.', mer=90000, cxp=90000)
    c.op('18a', '15/12 Venta al crédito.', {'ra': 'ing'}, cxc=150000, ra=150000)
    c.op('18b', 'Costo.', {'ra': 'ccv'}, mer=-50000, ra=-50000)
    c.op(19, '29/12 El asistente rinde 3 500 y devuelve 1 500.', {'ra': 'gas'}, earc=-5000, ef=1500, ra=-3500)
    c.op(20, 'Depreciación del vehículo: (50 000 − 2 000) ÷ 10 = 4 800 al año; mayo-diciembre = 8 meses.', {'ra': 'gas'}, da_veh=-3200, ra=-3200)
    c.op(21, 'Depreciación de inmuebles: 5 % × 250 000.', {'ra': 'gas'}, da_inm=-12500, ra=-12500)
    c.op(22, 'Sueldos: 12 × 6 500; diciembre queda por pagar.', {'ra': 'gas'}, ef=-71500, sue=6500, ra=-78000)
    c.op(23, 'Luz, agua y teléfono: 25 700, de los que 700 quedan por pagar.', {'ra': 'gas'}, ef=-25000, ocxp=700, ra=-25700)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 315000, 50000)
    c.op(24, f'Impuesto a la renta: 29.5 % × {nf(uai)}.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.op(25, 'Reserva legal: 10 % de la utilidad neta.', ra=-rl, rl=rl)
    c.calc = (uai, ir, un, rl, nota)
    return c


def case_marbel():
    c = Case(names={'est': 'Provisión para incobrables', 'ra': 'Utilidades retenidas', 'inm': 'Inmueble (tienda)', 'intcp': 'Intereses por pagar', 'segcp': 'Seguro pagado por adelantado CP', 'seglp': 'Seguro pagado por adelantado LP'})
    c.ini(ef=250000, inv=25000, cxc=31000, est=-3100, mue=90000, da_mue=-9000, cxp=29000, cap=300000, rl=6000, ra=48900)
    c.op('1a', '01/01 Préstamo de 450 000 en 60 cuotas mensuales de 7 500 desde el 01/02: 12 cuotas (90 000) en CP.', ef=450000, prcp=90000, prlp=360000)
    c.op('1b', '01/02 y 01/03: dos cuotas más los intereses de enero y febrero (2 × 700). Las cuotas de los próximos 12 meses siguen en CP: baja el LP.', {'ra': 'gas'}, ef=-16400, prlp=-15000, ra=-1400)
    c.op('1c', 'Interés de marzo, se paga el 01/04.', {'ra': 'gas'}, intcp=700, ra=-700)
    c.op('2a', '03/01 Cobro a clientes.', ef=27900, cxc=-27900)
    c.op('2b', '03/01 Pago de todas las deudas del año anterior.', ef=-29000, cxp=-29000)
    c.op(3, '05/01 Tienda comprada con el préstamo.', inm=250000, ef=-250000)
    c.op(4, '10/01 Mercadería 55 000: 60 % contado, 40 % crédito.', mer=55000, ef=-33000, cxp=22000)
    c.op(5, '20/01 Un cliente paga por adelantado: pasivo.', ef=15000, antc=15000)
    c.op('6a', '25/01 Venta al crédito de 60 000.', {'ra': 'ing'}, cxc=60000, ra=60000)
    c.op('6b', 'Ganancia del 40 % sobre el costo: 60 000 ÷ 1.40.', {'ra': 'ccv'}, mer=-r2(60000 / 1.4), ra=-r2(60000 / 1.4))
    c.op(7, '30/01 Pago al proveedor del 10/01.', ef=-22000, cxp=-22000)
    c.op('8a', '01/02 Seguro de 2 años (1 000 por mes): al cierre, 12 000 CP y el resto LP.', segcp=12000, seglp=12000, ef=-24000)
    c.op('8b', 'Seguro consumido febrero-marzo.', {'ra': 'gas'}, seglp=-2000, ra=-2000)
    c.op(9, '02/02 Aporte de los accionistas.', ef=100000, cap=100000)
    c.op(10, '05/02 Adelanto al proveedor.', antp=15000, ef=-15000)
    c.op(11, '10/02 Mercadería de China al crédito; llega en abril.', mert=8000, cxp=8000)
    c.op(12, '20/02 Mercadería al crédito más el flete pagado.', mer=32000, cxp=31000, ef=-1000)
    c.op(13, '25/02 Acciones para especular.', inv=18000, ef=-18000)
    c.op('14a', '14/02 Venta al contado de mercadería de 15 000 con 50 % de ganancia.', {'ra': 'ing'}, ef=22500, ra=22500)
    c.op('14b', 'Costo.', {'ra': 'ccv'}, mer=-15000, ra=-15000)
    c.op(15, '01/03 Compra de 5 000 con el saldo a favor.', mer=5000, antp=-5000)
    c.op('16a', '15/03 Se entrega la mercadería al cliente del 20/01: venta de 8 000 con su adelanto.', {'ra': 'ing'}, antc=-8000, ra=8000)
    c.op('16b', 'Costo.', {'ra': 'ccv'}, mer=-3500, ra=-3500)
    c.op(17, '28/03 Entregas a rendir: 5 000 a cada gerente.', earc=10000, ef=-10000)
    c.op(18, '30/03 El gerente de producción rinde 4 300 y no devuelve 700.', {'ra': 'gas'}, earc=-5000, cxcp=700, ra=-4300)
    est = r2(c['cxc'] * 0.10)
    c.op(19, f'Provisión: 10 % × {nf(c["cxc"])} = {nf(est)}; había 3 100.', {'ra': 'gas'}, est=-(est - 3100), ra=-(est - 3100))
    c.op(20, 'Depreciación de muebles: 90 000 × 20 % × 3/12.', {'ra': 'gas'}, da_mue=-4500, ra=-4500)
    c.op(21, 'Depreciación del inmueble: 250 000 ÷ 30 ÷ 12 × 3 (enero a marzo).', {'ra': 'gas'}, da_inm=-r2(250000 / 30 / 12 * 3), ra=-r2(250000 / 30 / 12 * 3))
    return c


def case_choco():
    c = Case(names={'pubcp': 'Publicidad pagada por adelantado CP', 'publp': 'Publicidad pagada por adelantado LP', 'alqcp': 'Alquiler pagado por adelantado CP'})
    c.op(1, '01/05 Aportes: efectivo, mercadería y muebles.', ef=150000, mer=70000, mue=25000, cap=245000)
    c.op('2a', '01/07 Alquiler de un año pagado por adelantado (2 000 por mes).', alqcp=24000, ef=-24000)
    c.op('2b', 'Alquiler consumido julio-diciembre.', {'ra': 'gas'}, alqcp=-12000, ra=-12000)
    c.op(3, '10/07 Mercadería al crédito.', mer=51000, cxp=51000)
    c.op('4a', '01/08 Venta de 200 000: mitad contado, mitad crédito.', {'ra': 'ing'}, ef=100000, cxc=100000, ra=200000)
    c.op('4b', 'Costo.', {'ra': 'ccv'}, mer=-75000, ra=-75000)
    c.op(5, '05/08 Pago al proveedor.', ef=-51000, cxp=-51000)
    c.op(6, '25/08 Vehículo al contado.', veh=60000, ef=-60000)
    c.op(7, '01/09 Cobro al cliente.', ef=100000, cxc=-100000)
    c.op(8, '15/09 Chocolates importados al crédito; llegan en febrero: en tránsito.', mert=70000, cxp=70000)
    c.op('9a', '01/10 Publicidad por dos años (2 000 por mes): al cierre, 12 meses CP y 9 meses LP.', pubcp=24000, publp=24000, ef=-48000)
    c.op('9b', 'Publicidad consumida octubre-diciembre.', {'ra': 'gas'}, publp=-6000, ra=-6000)
    c.op('10a', '15/10 Venta al crédito.', {'ra': 'ing'}, cxc=135000, ra=135000)
    c.op('10b', 'Costo.', {'ra': 'ccv'}, mer=-43000, ra=-43000)
    c.op(11, '16/10 Cobro anticipado: la venta se registra al entregar.', ef=100000, antc=100000)
    c.op(12, '20/10 Mercadería al crédito.', mer=94000, cxp=94000)
    c.op('13a', '21/10 Se entrega la mercadería del 16/10: venta.', {'ra': 'ing'}, antc=-100000, ra=100000)
    c.op('13b', 'Costo.', {'ra': 'ccv'}, mer=-33000, ra=-33000)
    c.op(14, '25/10 Viáticos entregados al gerente (aún no rinde).', earc=5000, ef=-5000)
    c.op(15, 'Sueldos mayo-diciembre: 50 000; quedan 2 000 por pagar.', {'ra': 'gas'}, ef=-48000, sue=2000, ra=-50000)
    c.op(16, 'Depreciación de muebles: (25 000 − 100) ÷ 5 = 4 980 al año; mayo-diciembre = 8 meses.', {'ra': 'gas'}, da_mue=-3320, ra=-3320)
    c.op(17, 'Depreciación del vehículo: 60 000 × 15 % = 9 000 al año (750 por mes); se compró el 25/08, después del 15, así que se cuenta desde septiembre: 4 meses.', {'ra': 'gas'}, da_veh=-3000, ra=-3000)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 245000, 0, aplica_rl=False)
    c.op(18, f'Impuesto a la renta: 29.5 % × {nf(uai)}; se paga en marzo.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.calc = (uai, ir, un, rl, nota)
    return c


def case_bowser():
    c = Case(names={'cxcp': 'Cuentas por cobrar a accionistas', 'ocxp': 'Otras cuentas por pagar (vehículo)', 'alqcp': 'Alquiler pagado por adelantado CP', 'alqlp': 'Alquiler pagado por adelantado LP', 'intcp': 'Intereses por pagar',
                    'antp': 'Anticipo a proveedores', 'prcp': 'Préstamo por pagar CP', 'prlp': 'Préstamo por pagar LP', 'veh': 'Vehículo', 'da_veh': 'Depreciación acumulada de vehículo'})
    c.op(1, '01/10 Aportes de los dos socios: efectivo y muebles.', ef=300000, mue=30000, cap=330000)
    c.op('2a', '01/10 Alquiler de 2 años pagado por adelantado (1 500 por mes): al cierre, 12 meses CP y 9 meses LP.', alqcp=18000, alqlp=18000, ef=-36000)
    c.op('2b', 'Alquiler consumido octubre-diciembre: 3 × 1 500.', {'ra': 'gas'}, alqlp=-4500, ra=-4500)
    c.op(3, '05/10 Mercadería al crédito.', mer=80000, cxp=80000)
    c.op(4, '16/10 Mercadería: 60 % contado, 40 % crédito; el transporte (1 000) es parte del costo.', mer=51000, ef=-31000, cxp=20000)
    c.op('5a', '26/10 Venta: 70 % contado, 30 % crédito.', {'ra': 'ing'}, ef=14700, cxc=6300, ra=21000)
    c.op('5b', 'Costo.', {'ra': 'ccv'}, mer=-8000, ra=-8000)
    c.op(6, '01/11 Se paga la deuda del 05/10.', ef=-80000, cxp=-80000)
    c.op('7a', '01/11 Préstamo de 48 000 en 24 cuotas mensuales de 2 000 desde el 01/12: 12 cuotas CP y 12 LP.', ef=48000, prcp=24000, prlp=24000)
    c.op('7b', '01/12 Primera cuota más el interés de noviembre. Las 12 cuotas siguientes siguen en CP: baja el LP.', {'ra': 'gas'}, ef=-2500, prlp=-2000, ra=-500)
    c.op('7c', 'Interés de diciembre: se pagará el 01/01.', {'ra': 'gas'}, intcp=500, ra=-500)
    c.op(8, '14/11 Cobro de la venta del 26/10.', ef=6300, cxc=-6300)
    c.op(9, '16/11 Entrega a rendir al jefe de marketing.', earc=4000, ef=-4000)
    c.op(10, '23/11 Acciones para especular: corto plazo.', inv=32500, ef=-32500)
    c.op(11, '25/11 Rinde 3 500 y devuelve 500.', {'ra': 'gas'}, earc=-4000, ef=500, ra=-3500)
    c.op('12a', '01/12 Vehículo al crédito (no es mercadería: otras cuentas por pagar).', veh=80000, ocxp=80000)
    c.op('12b', 'Depreciación de diciembre: 80 000 × 20 % ÷ 12.', {'ra': 'gas'}, da_veh=-r2(16000 / 12), ra=-r2(16000 / 12))
    c.op(13, '05/12 Aumento de capital: 50 000 cada socio.', ef=100000, cap=100000)
    c.op(14, '10/12 Depósito para reservar una compra futura: anticipo a proveedores.', antp=25000, ef=-25000)
    c.op(15, '11/12 Mercadería pagada que viene en camino desde China: en tránsito.', mert=15000, ef=-15000)
    c.op(16, '15/12 Préstamo personal a un socio: la empresa tiene un derecho de cobro.', cxcp=2000, ef=-2000)
    c.op(17, '27/12 Entrega a rendir al gerente general (todavía no rinde).', earc=6000, ef=-6000)
    c.op(18, 'Depreciación de muebles: 30 000 × 25 % ÷ 12 × 3 (octubre-diciembre).', {'ra': 'gas'}, da_mue=-1875, ra=-1875)
    c.op(19, 'Sueldos del periodo: 15 000; quedan 1 250 por pagar.', {'ra': 'gas'}, ef=-13750, sue=1250, ra=-15000)
    c.op(20, 'Luz, agua y teléfono, pagados.', {'ra': 'gas'}, ef=-900, ra=-900)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 430000, 0, aplica_rl=False)
    if ir:
        c.op(21, f'Impuesto a la renta: 29.5 % × {nf(uai)}.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.calc = (uai, ir, un, rl, nota)
    return c


def case_juegos():
    c = Case(names={'cxcp': 'Cuentas por cobrar a accionistas', 'alqcp': 'Alquiler pagado por adelantado', 'intcp': 'Intereses por pagar', 'prcp': 'Préstamo por pagar CP'})
    c.op(1, '01/11 Aportes: efectivo y muebles.', ef=200000, mue=24000, cap=224000)
    c.op('2a', '01/11 Alquiler de un año pagado por adelantado (1 000 por mes).', alqcp=12000, ef=-12000)
    c.op('2b', 'Alquiler consumido noviembre-diciembre.', {'ra': 'gas'}, alqcp=-2000, ra=-2000)
    c.op(3, '05/11 Mercadería al crédito.', mer=60000, cxp=60000)
    c.op('4a', '10/11 Venta: mitad al contado.', {'ra': 'ing'}, ef=15000, cxc=15000, ra=30000)
    c.op('4b', 'Costo.', {'ra': 'ccv'}, mer=-12000, ra=-12000)
    c.op('5a', '01/11 Préstamo de 24 000 en 12 cuotas de 2 000 desde el 01/12: todo es CP.', ef=24000, prcp=24000)
    c.op('5b', '01/12 Primera cuota más el interés de noviembre (200).', {'ra': 'gas'}, ef=-2200, prcp=-2000, ra=-200)
    c.op('5c', 'Interés de diciembre por pagar.', {'ra': 'gas'}, intcp=200, ra=-200)
    c.op(6, '20/12 Depósito a un proveedor por una compra de enero.', antp=5000, ef=-5000)
    c.op(7, '22/12 Préstamo a un socio.', cxcp=1500, ef=-1500)
    c.op(8, '28/12 Entrega a rendir (aún no rinde).', earc=3000, ef=-3000)
    c.op(9, 'Depreciación de muebles: 24 000 × 25 % ÷ 12 × 2.', {'ra': 'gas'}, da_mue=-1000, ra=-1000)
    c.op(10, 'Sueldos: 8 000; quedan 2 000 por pagar.', {'ra': 'gas'}, ef=-6000, sue=2000, ra=-8000)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 224000, 0, aplica_rl=False)
    c.op(11, f'Impuesto a la renta: 29.5 % × {nf(uai)}.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.calc = (uai, ir, un, rl, nota)
    return c


def case_frozen():
    c = Case(names={'maq': 'Equipos', 'da_maq': 'Depreciación acumulada de equipos', 'inm': 'Inmuebles', 'da_inm': 'Depreciación acumulada de inmuebles', 'veh': 'Vehículos', 'da_veh': 'Depreciación acumulada de vehículos',
                    'alqcp': 'Alquileres pagados por adelantado CP', 'alqlp': 'Alquileres pagados por adelantado LP', 'segcp': 'Seguros pagados por adelantado CP', 'seglp': 'Seguros pagados por adelantado LP',
                    'intcp': 'Intereses por pagar', 'prcp': 'Préstamos por pagar CP', 'prlp': 'Préstamos por pagar LP', 'antp': 'Anticipo a proveedores (devolución)', 'ra': 'Resultados acumulados'})
    c.ini(ef=29000, inv=5000, cxc=15000, est=-1500, inm=54000, da_inm=-5400, maq=12000, da_maq=-600, trib=9800, cxp=45000, sue=5000, cap=35000, rl=1200, ra=11500)
    c.op('1a', '01/01 Se cobran las cuentas por cobrar del año anterior.', ef=15000, cxc=-15000)
    c.op('1b', '01/01 Se pagan los tributos del año anterior.', ef=-9800, trib=-9800)
    c.op('2a', '01/01 Alquiler de 3 años (500 por mes): al cierre, 12 meses CP y 12 LP.', alqcp=6000, alqlp=12000, ef=-18000)
    c.op('2b', 'Alquiler consumido en 2022: 12 × 500.', {'ra': 'gas'}, alqlp=-6000, ra=-6000)
    c.op(3, '12/01 Mercadería al crédito más fletes y seguros pagados (parte del costo).', mer=100000, cxp=99000, ef=-1000)
    c.op(4, '14/01 Se pagan las remuneraciones del año anterior.', ef=-5000, sue=-5000)
    c.op('5a', '15/01 Venta de mercadería que costó 80 000 con 70 % de ganancia: 80 000 × 1.70; 30 % contado, 70 % crédito.', {'ra': 'ing'}, ef=40800, cxc=95200, ra=136000)
    c.op('5b', 'Costo.', {'ra': 'ccv'}, mer=-80000, ra=-80000)
    c.op(6, '28/02 Se paga el 20 % del saldo de cuentas por pagar al 27/02: 20 % × (45 000 + 99 000).', ef=-28800, cxp=-28800)
    c.op(7, '01/03 Mercadería al crédito.', mer=34000, cxp=34000)
    c.op('8a', '30/03 Venta al contado de 45 000 con 50 % de ganancia.', {'ra': 'ing'}, ef=45000, ra=45000)
    c.op('8b', 'Costo: 45 000 ÷ 1.50.', {'ra': 'ccv'}, mer=-30000, ra=-30000)
    c.op('9a', '01/06 Seguro de 2 años (2 000 por mes): al cierre, 12 meses CP y 5 meses LP.', segcp=24000, seglp=24000, ef=-48000)
    c.op('9b', 'Seguro consumido junio-diciembre: 7 × 2 000.', {'ra': 'gas'}, seglp=-14000, ra=-14000)
    c.op('10a', '01/05 Préstamo de 306 000 en 36 cuotas de 8 500 desde el 01/06: 12 cuotas CP y 24 LP.', ef=306000, prcp=102000, prlp=204000)
    c.op('10b', 'Cuotas de junio a diciembre: 7 × 8 500. Las 12 cuotas siguientes siguen en CP: baja el LP.', ef=-59500, prlp=-59500)
    c.op('10c', 'Intereses mayo-diciembre: 8 × 250; se pagaron 7 (cada uno con la cuota del mes siguiente) y el de diciembre queda por pagar.', {'ra': 'gas'}, ef=-1750, intcp=250, ra=-2000)
    c.op('11a', '01/08 Vehículo al crédito.', veh=35000, ocxp=35000)
    c.op('11b', 'Depreciación agosto-diciembre: (35 000 − 5 000) ÷ 10 ÷ 12 × 5.', {'ra': 'gas'}, da_veh=-1250, ra=-1250)
    c.op(12, 'Sueldos: 12 × 1 000; se pagan el mes siguiente, diciembre queda por pagar.', {'ra': 'gas'}, ef=-11000, sue=1000, ra=-12000)
    c.op('13a', 'Depreciación de inmuebles: 20 % × 54 000.', {'ra': 'gas'}, da_inm=-10800, ra=-10800)
    c.op('13b', 'Depreciación de equipos: 10 % × 12 000.', {'ra': 'gas'}, da_maq=-1200, ra=-1200)
    c.op(14, '31/12 Pintado de la oficina, se paga en enero.', {'ra': 'gas'}, ocxp=5000, ra=-5000)
    c.op(15, 'Gasto por cobranza dudosa: 5 % × 95 200 (el enunciado dice que el <b>gasto</b> es el 5 %).', {'ra': 'gas'}, est=-4760, ra=-4760)
    c.op(16, '25/12 Entrega a rendir al gerente de ventas.', earc=2500, ef=-2500)
    c.op(17, '27/12 Se vende la mitad de las acciones (valen 2 500) en 7 000: ganancia 4 500.', {'ra': 'ing'}, ef=7000, inv=-2500, ra=4500)
    c.op(18, '29/12 Un cliente separa mercadería que se entregará el año siguiente: anticipo de clientes.', ef=4000, antc=4000)
    c.op(19, '31/12 Devolución de mercadería comprada al contado; el proveedor deja el saldo a favor.', antp=5000, mer=-5000)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 35000, 1200)
    c.op(20, f'Impuesto a la renta: 29.5 % × {nf(uai)}.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.op(21, 'Reserva legal: 10 % de la utilidad neta.', ra=-rl, rl=rl)
    c.calc = (uai, ir, un, rl, nota)
    return c


def case_truchas():
    c = Case(names={'segcp': 'Seguro pagado por adelantado CP', 'seglp': 'Seguro pagado por adelantado LP', 'intcp': 'Intereses por pagar', 'prcp': 'Préstamo por pagar CP', 'prlp': 'Préstamo por pagar LP'})
    c.ini(ef=20000, inv=8000, cxc=10000, est=-1000, inm=60000, da_inm=-6000, trib=4000, cxp=15000, cap=60000, rl=2000, ra=10000)
    c.op(1, '02/01 Se cobran las cuentas por cobrar y se pagan los tributos del año anterior.', ef=6000, cxc=-10000, trib=-4000)
    c.op(2, '10/01 Mercadería al crédito.', mer=50000, cxp=50000)
    c.op('3a', '20/01 Venta de mercadería que costó 30 000 con 60 % de ganancia, al crédito: 30 000 × 1.60.', {'ra': 'ing'}, cxc=48000, ra=48000)
    c.op('3b', 'Costo.', {'ra': 'ccv'}, mer=-30000, ra=-30000)
    c.op('4a', '01/04 Seguro de 2 años (500 por mes): al cierre, 12 meses CP y 3 LP.', segcp=6000, seglp=6000, ef=-12000)
    c.op('4b', 'Seguro consumido abril-diciembre.', {'ra': 'gas'}, seglp=-4500, ra=-4500)
    c.op('5a', '01/07 Préstamo de 36 000 en 24 cuotas de 1 500 desde el 01/08: 12 CP y 12 LP.', ef=36000, prcp=18000, prlp=18000)
    c.op('5b', 'Cuotas agosto-diciembre: 5 × 1 500.', ef=-7500, prlp=-7500)
    c.op('5c', 'Intereses julio-diciembre: 6 × 100; el de diciembre queda por pagar.', {'ra': 'gas'}, ef=-500, intcp=100, ra=-600)
    c.op(6, 'Depreciación de inmuebles: 10 % × 60 000.', {'ra': 'gas'}, da_inm=-6000, ra=-6000)
    c.op(7, 'Gasto por cobranza dudosa: 5 % × 48 000.', {'ra': 'gas'}, est=-2400, ra=-2400)
    c.op(8, '28/12 Se venden todas las acciones (valen 8 000) en 9 500.', {'ra': 'ing'}, ef=9500, inv=-8000, ra=1500)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 60000, 2000)
    c.op(9, f'Impuesto a la renta: 29.5 % × {nf(uai)}.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.op(10, 'Reserva legal.', ra=-rl, rl=rl)
    c.calc = (uai, ir, un, rl, nota)
    return c


def ejercicios():
    out = []
    G = lambda n: (f'ex-esf{n}-1', 'Ver ejemplos similares →')
    # esf1
    g, gl = G(1)
    out.append(article('ej', 'esf1', '1', 'FC Inversiones: clasificar 33 cuentas y armar el ESF', 2, 'ok', teo='t-esf-act t-esf-pas t-esf-armar', goto=g, golabel=gl,
        enun='<b>PD2 2025-2, ejercicio 1.</b> Clasifique las cuentas de FC Inversiones S.A.C. en activo corriente, activo no corriente, pasivo corriente, pasivo no corriente y patrimonio neto, y elabore el estado de situación financiera al cierre de 2024: ' + lista_enun(FCINV),
        sol=paso(1, 'Clasificar') + '\n' + classify_table(FCINV) + '\n<p>Las tres que más se equivocan: los alquileres pagados por adelantado LP (activo <b>no corriente</b>), el sobregiro bancario (pasivo corriente) y el anticipo de clientes (pasivo, no activo).</p>\n' +
            paso(2, 'Armar el ESF') + '\n' + esf_list('FC Inversiones S.A.C.', 'al 31 de diciembre de 2024', FCINV),
        resp=f'Total activo = total pasivo + patrimonio = {S(esf_html.last["ta"])}. Activo corriente {S(esf_html.last["AC"])}; pasivo corriente {S(esf_html.last["PC"])}.'))
    # esf2
    c = case_pacifico()
    g, gl = G(2)
    out.append(article('ej', 'esf2', '2', 'Comercial Pacífico: un semestre de transacciones y ajustes', 3, 'ok', teo='t-esf-pas t-esf-adel t-esf-dep t-ec-plant', goto=g, golabel=gl,
        enun='<b>PD2 2025-2, ejercicio 2.</b> Elabore el ESF de Comercial Pacífico S.A.C. al 31 de diciembre de 2024. ESF al 30/06/2024: Efectivo 359,167; Cuentas por cobrar comerciales 220,000; Estimación de cobranza dudosa (28,000); Otras cuentas por cobrar 70,000; Mercadería 80,000; Servicios contratados por adelantado 20,000; Terrenos 1,500,000; Edificios, maquinaria y equipo 3,550,000; Depreciación acumulada (100,583); Tributos por pagar 25,000; Cuentas por pagar comerciales 130,000; Otras cuentas por pagar 10,000; Obligaciones financieras de corto plazo 183,000; de largo plazo 732,000; Capital social 2,660,000; Reserva legal 300,000; Utilidades retenidas 1,630,584. '
             'Operaciones: 1) 10/07 se cancelan S/&nbsp;50,000 de cuentas por pagar comerciales. 2) 15/07 se compran S/&nbsp;300,000 de mercadería al contado. 3) 18/08 venta por S/&nbsp;350,000, 50 % al contado y 50 % al crédito; la mercadería costó S/&nbsp;200,000. 4) 15/09 se pagan todos los tributos pendientes. 5) 01/10 se solicitó al banco un préstamo por S/&nbsp;300,000. 6) 18/10 se entregan S/&nbsp;7,500 al gerente general para un viaje. 7) 30/10 el gerente regresa y declara haber gastado S/&nbsp;6,500; no devuelve el remanente. 8) 10/11 se cobra el saldo de la venta del 18/08. 9) 05/12 se compran al contado S/&nbsp;75,000 en acciones de un competidor, para tomar decisiones en esa compañía en el largo plazo. '
             'Datos: a) los edificios, maquinaria y equipo se compraron el 01/01/24, vida útil 15 años, rescate 15 %. b) Los servicios contratados por adelantado al 30/06 son el saldo de un contrato firmado y pagado el 01/05/2024 por un año. c) En el segundo semestre se consumió S/&nbsp;10,000 mensuales de luz, agua y teléfono; los recibos se pagan el primer día del mes siguiente. d) Los sueldos del semestre fueron S/&nbsp;200,000, pagados al final de cada mes. e) La estimación final debe ser el 10 % de las cuentas por cobrar comerciales. f) Las obligaciones financieras son el saldo de un préstamo del 01/01/2024; cuotas e intereses se pagan al cierre de cada semestre, a 5 % anual sobre el saldo.',
        warn='<b>Sobre el material:</b> el ESF inicial y el solucionario usan la depreciación con decimales (100,583.33) y por eso cuadran a ±1 sol. Aquí trabajamos en soles enteros (100,583 por semestre); el resultado es el mismo salvo ese redondeo.',
        sol=paso(1, 'Las trampas') + '\n<ul><li><b>Operación 5</b>: el préstamo solo «se solicitó». No hay dinero ni deuda: no se registra. Por eso el efectivo termina negativo.</li>'
            '<li><b>Operación 7</b>: el gerente gastó 6&nbsp;500 de 7&nbsp;500 y no devolvió 1&nbsp;000 → Cuentas por cobrar al personal.</li>'
            '<li><b>Operación 9</b>: acciones «para tomar decisiones … en el largo plazo» → inversión <b>no corriente</b>.</li>'
            '<li><b>Préstamo</b>: 183&nbsp;000 de corto plazo = 2 cuotas semestrales → cada cuota es 91&nbsp;500. Interés del semestre: \\(915\\,000\\times5\\%\\times\\frac{6}{12}=22\\,875\\).</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'Efectivo negativo: sobregiro') + f'\n<p>El efectivo termina en {nf(c["ef"], paren=False)}: se presenta Efectivo 0 y un <b>sobregiro bancario de {S(-c["ef"])}</b> en el pasivo corriente.</p>\n' +
            paso(4, 'El ESF al 31 de diciembre') + '\n' + c.esf('Comercial Pacífico S.A.C.', 'al 31 de diciembre de 2024', hl=('sob',)),
        resp=f'Sobregiro bancario {S(-c["ef"])}; utilidades retenidas {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0] - c["ef"])}.'))
    # esf3
    g, gl = G(3)
    out.append(article('ej', 'esf3', '3', 'Hala Madrid Store: de la lista al ESF', 1, 'ok', teo='t-esf-armar t-esf-act t-esf-pas', goto=g, golabel=gl,
        enun='<b>Ejercicios ESF 2025-2, ejercicio 1.</b> Clasifique las cuentas al 31/12/24 y elabore el ESF: ' + lista_enun(HALA),
        sol=paso(1, 'Clasificar') + '\n' + classify_table(HALA) + '\n' + paso(2, 'El ESF') + '\n' + esf_list('Hala Madrid Store', 'al 31 de diciembre de 2024', HALA),
        resp=f'Total activo = total pasivo + patrimonio = {S(esf_html.last["ta"])}.'))
    # esf4
    g, gl = G(4)
    out.append(article('ej', 'esf4', '4', 'Visca Barca: adelantados, inversiones e intangibles', 2, 'ok', teo='t-esf-act t-esf-pas t-esf-armar', goto=g, golabel=gl,
        enun='<b>Ejercicios ESF 2025-2, ejercicio 2.</b> Clasifique las cuentas al 31/12/24 y elabore el ESF: ' + lista_enun(VISCA),
        warn='<b>Sobre el solucionario:</b> el encabezado dice «al 31-12-2023», pero los datos son al 31/12/24. Las cifras están bien.',
        sol=paso(1, 'Clasificar') + '\n' + classify_table(VISCA) + '\n' + paso(2, 'El ESF') + '\n' + esf_list('Visca Barca S.A.C.', 'al 31 de diciembre de 2024', VISCA),
        resp=f'Total activo = total pasivo + patrimonio = {S(esf_html.last["ta"])}.'))
    # esf5
    g, gl = G(5)
    out.append(article('ej', 'esf5', '5', 'Cementos Nórdicos: 41 cuentas en miles de soles', 2, 'ok', teo='t-esf-act t-esf-pas t-esf-pn t-esf-armar', goto=g, golabel=gl,
        enun='<b>Ejercicios ESF 2025-2, ejercicio 3.</b> Cementos Nórdicos S.A.C. produce cemento. Clasifique las cuentas al 31.12.24 (en miles de soles) y elabore el ESF: ' + lista_enun(CEMENTOS, absneg=True),
        warn='<b>Sobre el material:</b> en la lista, la depreciación y la amortización acumuladas y la estimación vienen <b>sin signo</b>: igual restan. El encabezado del solucionario dice «2023»; los datos son de 2024.',
        sol=paso(1, 'Clasificar (las que restan van con paréntesis)') + '\n' + classify_table(CEMENTOS) + '\n' + paso(2, 'El ESF') + '\n' + esf_list('Cementos Nórdicos S.A.C.', 'al 31 de diciembre de 2024', CEMENTOS, moneda='Expresado en miles de soles') +
            '\n<p>Cuatro reservas distintas (legal, estatutaria, contractual y facultativa): todas son patrimonio.</p>',
        resp=f'Total activo = total pasivo + patrimonio = {nf(esf_html.last["ta"])} miles de soles.'))
    # esf6
    c = case_harvey()
    uai, ir, un, rl, nota = c.calc
    g, gl = G(6)
    out.append(article('ej', 'esf6', '6', 'Harvey Specter: un año completo con impuesto y reserva legal', 3, 'ok', teo='t-esf-adel t-esf-pas t-esf-dep t-esf-ir', goto=g, golabel=gl,
        enun='<b>Para practicar extra, semana 3 (ejercicio ESF3).</b> Elabore el ESF al 31 de diciembre de 2022 de una empresa que compra y vende libros para abogados. Saldos al 01/01/2022: Efectivo 300,000; Mercadería 120,000; Inmuebles 250,000; Depreciación acumulada de inmuebles (37,500); Capital social 315,000; Reserva legal 50,000; Utilidades retenidas 267,500. '
             'Operaciones: 15/02 mercadería al crédito por S/&nbsp;180,000; el transporte, pagado al contado, costó S/&nbsp;500. 19/02 se paga esa deuda. 20/02 se devuelve mercadería por S/&nbsp;3,500; el proveedor no devuelve dinero, lo deja como saldo a favor. 18/03 venta por S/&nbsp;360,000 con una ganancia del 80 %, 40 % al crédito y 60 % al contado. 01/04 seguro contra incendios por S/&nbsp;36,000 por 3 años. 18/04 se cobra la venta del 18/03. 20/04 venta al contado de mercadería valorizada en S/&nbsp;20,000 con 90 % de ganancia. 01/05 préstamo bancario de S/&nbsp;500,000 que se pagará con sus intereses en 2025; interés mensual S/&nbsp;500. 14/05 vehículo al crédito por S/&nbsp;50,000. 20/06 una clienta adelanta S/&nbsp;25,000 para una venta futura. 18/08 venta a esa clienta por S/&nbsp;12,000, pagada con su saldo a favor; la mercadería costó S/&nbsp;4,000. 15/09 acciones por S/&nbsp;35,000 para especular. 01/10 se pagan S/&nbsp;240,000 por el derecho a usar una marca durante 4 años. 20/10 mercadería de China al crédito por S/&nbsp;12,500, llegará en febrero. 01/11 préstamo de S/&nbsp;600,000 pagadero cada primero de mes desde el 01/12 durante 5 años; interés mensual S/&nbsp;1,500. 02/12 se entregan S/&nbsp;10,000 al gerente de marketing y S/&nbsp;5,000 a su asistente para un viaje. 10/12 mercadería al crédito por S/&nbsp;90,000. 15/12 venta al crédito por S/&nbsp;150,000; la mercadería costó S/&nbsp;50,000. 29/12 el asistente rinde S/&nbsp;3,500 y devuelve el resto. '
             'Datos: vehículos, vida útil 10 años y rescate S/&nbsp;2,000; inmuebles, 5 % anual; sueldos S/&nbsp;6,500 mensuales, pagados de enero a noviembre; luz, agua y teléfono del año S/&nbsp;25,700, de los que S/&nbsp;700 quedan por pagar; impuesto a la renta 29.5 % y reserva legal 10 %.',
        warn='<b>Sobre el solucionario:</b> el ESF está fechado «2018» (es 2022) y una hoja auxiliar repite los saldos iniciales con otro capital y otra reserva. Las cifras de la solución están bien. El vehículo (comprado el 14/05) se deprecia 8 meses, desde mayo.',
        sol=paso(1, 'Leer las trampas') + '\n<ul><li>«Ganancia del 80 %» es sobre el costo: costo = 360&nbsp;000 ÷ 1.80 = 200&nbsp;000.</li><li>El flete es parte del costo de la mercadería.</li><li>La devolución con saldo a favor es Anticipo a proveedores.</li>'
            '<li>Dos préstamos: el de 500&nbsp;000 se paga en 2025 (todo no corriente, intereses incluidos); el de 600&nbsp;000 se paga en cuotas (12 cuotas en corriente).</li><li>Al final hay que calcular impuesto y reserva legal.</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'Impuesto y reserva legal') + '\n<p>La UAI es la suma de todos los ingresos, costos y gastos del año (la columna Utilidades retenidas sin el saldo inicial):</p>\n' + calc_ir_html(uai, 0.295, un, ir, rl, nota) +
            paso(4, 'El ESF') + '\n' + c.esf('Harvey Specter', 'al 31 de diciembre de 2022'),
        resp=f'UAI {S(uai)}; IR {S(ir)}; reserva legal {S(rl)}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # esf7
    c = case_marbel()
    g, gl = G(7)
    out.append(article('ej', 'esf7', '7', 'Marbel Perú: un trimestre con préstamo en cuotas', 3, 'ok', teo='t-esf-pas t-esf-adel t-esf-dep', goto=g, golabel=gl,
        enun='<b>Para practicar extra, semana 3 (ESF5, 60 minutos).</b> Marbel Perú vende funkos y muñecos de superhéroes. Elabore el ESF al 31 de marzo de 2023. Saldos al 1 de enero: Efectivo 250,000; Inversiones en valores de corto plazo 25,000; Cuentas por cobrar comerciales 31,000; Provisión para incobrables (3,100); Muebles y enseres 90,000; Depreciación acumulada (9,000); Cuentas por pagar comerciales 29,000; Capital social 300,000; Reserva legal 6,000; Utilidades retenidas 48,900. '
             'Operaciones: 01/01 préstamo por S/&nbsp;450,000 pagadero mensualmente durante 5 años desde el 01/02, con interés mensual de S/&nbsp;700 que se paga junto con la cuota. 03/01 se cobran S/&nbsp;27,900 a clientes y se pagan todas las deudas del año anterior. 05/01 se compra una tienda por S/&nbsp;250,000. 10/01 mercadería por S/&nbsp;55,000, 60 % al contado y 40 % al crédito. 20/01 un cliente entrega S/&nbsp;15,000 para recibir funkos en marzo y abril. 25/01 venta al crédito por S/&nbsp;60,000 con una ganancia del 40 %. 30/01 se paga al proveedor del 10/01. 01/02 seguro contra incendios por S/&nbsp;24,000, vigencia 2 años. 02/02 los accionistas aportan S/&nbsp;100,000. 05/02 se adelantan S/&nbsp;15,000 a un proveedor. 10/02 mercadería de China al crédito por S/&nbsp;8,000, llega en abril. 20/02 mercadería al crédito por S/&nbsp;31,000; se pagan S/&nbsp;1,000 de flete. 25/02 acciones para especular por S/&nbsp;18,000. 14/02 venta al contado de mercadería valorizada en S/&nbsp;15,000 con ganancia del 50 %. 01/03 compra de S/&nbsp;5,000 al proveedor del adelanto, usando el saldo a favor. 15/03 se entregan funkos al cliente del 20/01: venta de S/&nbsp;8,000, la mercadería costó S/&nbsp;3,500, con su saldo a favor. 28/03 se entregan S/&nbsp;5,000 a cada uno de dos gerentes para un viaje. 30/03 el gerente de producción rinde S/&nbsp;4,300 y no devuelve el resto. '
             'Al 31 de marzo la provisión debe ser el 10 % de las cuentas por cobrar comerciales. Muebles: 20 % anual; inmueble: vida útil 30 años. No se calcula impuesto ni reserva legal.',
        warn='<b>Sobre el material:</b> el enunciado pide el ESF «al 30 de marzo», pero los datos y el solucionario son al 31 de marzo. El solucionario redondea un centavo distinto (59,849.52 en utilidades retenidas).',
        sol=paso(1, 'El préstamo en cuotas') + '\n<p>60 cuotas de \\(450\\,000\\div60=7\\,500\\). Al 31/03 se pagaron 2 (febrero y marzo): saldo 435&nbsp;000. Corriente: las 12 cuotas siguientes = 90&nbsp;000. No corriente: 345&nbsp;000. Intereses: 700 por mes; al 31/03 se pagaron enero y febrero y se debe marzo.</p>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(3, 'El ESF') + '\n' + c.esf('Marbel Perú', 'al 31 de marzo de 2023'),
        resp=f'Efectivo {S(c["ef"])}; utilidades retenidas {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # esf8
    c = case_choco()
    uai, ir, un, rl, nota = c.calc
    g, gl = G(8)
    out.append(article('ej', 'esf8', '8', 'Chocolatemá: el primer año, con impuesto', 3, 'warnc', teo='t-esf-adel t-esf-dep t-esf-ir', goto=g, golabel=gl,
        enun='<b>Para practicar extra, semanas 1 y 2 (ejercicio ESF 1).</b> Chocolatemá compra y vende chocolates al por mayor. Elabore su ESF al 31 de diciembre de 2022. El 1 de mayo se constituyó con aportes de efectivo S/&nbsp;150,000, mercadería S/&nbsp;70,000 y muebles y enseres S/&nbsp;25,000. 1/07: alquila un almacén y paga por adelantado un año, S/&nbsp;24,000. 10/07: mercadería al crédito por S/&nbsp;51,000. 1/08: primera venta por S/&nbsp;200,000, mitad al contado y mitad al crédito; costo S/&nbsp;75,000. 05/08: paga la deuda del 10/07. 25/08: vehículo al contado por S/&nbsp;60,000. 01/09: cobra al cliente del 1/08. 15/09: chocolates de Estados Unidos por S/&nbsp;70,000 al crédito; llegan en febrero. 1/10: paga S/&nbsp;48,000 por un contrato de publicidad de dos años. 15/10: venta al crédito por S/&nbsp;135,000; costo S/&nbsp;43,000. 16/10: recibe S/&nbsp;100,000 de un cliente por una venta (costo S/&nbsp;33,000) que se registrará al entregar la mercadería. 20/10: mercadería al crédito por S/&nbsp;94,000. 21/10: entrega la mercadería al cliente del 16/10. 25/10: entrega S/&nbsp;5,000 al gerente general para viáticos. Sueldos del 1 de mayo al 31 de diciembre: S/&nbsp;50,000, de los que falta pagar S/&nbsp;2,000. Muebles: vida útil 5 años, rescate S/&nbsp;100. Vehículos: 15 % anual. Impuesto a la renta 29.5 %, se paga en marzo.',
        warn='<b>Sobre el material:</b> no trae solucionario; la solución es nuestra. El enunciado no pide reserva legal. El vehículo se compró el 25/08: lo depreciamos desde septiembre (4 meses), con el patrón de los solucionarios (compra después del día 15: se empieza el mes siguiente). Si se cuenta agosto serían 5 meses (3&nbsp;750): vale si se escribe el criterio.',
        sol=paso(1, 'Adelantados y anticipos') + '\n<ul><li>Alquiler: 2&nbsp;000 por mes; julio-diciembre se consumen 12&nbsp;000; quedan 12&nbsp;000 (enero-junio 2023): corriente.</li><li>Publicidad: 2&nbsp;000 por mes; octubre-diciembre 6&nbsp;000; quedan 42&nbsp;000: 24&nbsp;000 corriente (2023) y 18&nbsp;000 no corriente.</li>'
            '<li>El cobro del 16/10 es anticipo de clientes hasta el 21/10, cuando se entrega: ahí se registra la venta.</li><li>Los chocolates que llegan en febrero son mercadería en tránsito.</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(3, 'Impuesto a la renta') + '\n' + calc_ir_html(uai, 0.295, un, ir, 0, '') +
            paso(4, 'El ESF') + '\n' + c.esf('Chocolatemá', 'al 31 de diciembre de 2022'),
        resp=f'UAI {S(uai)}; impuesto {S(ir)}; utilidad neta {S(un)}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # esf9
    c = case_bowser()
    uai, ir, un, rl, nota = c.calc
    g, gl = G(9)
    out.append(article('ej', 'esf9', '9', 'Bowser: un trimestre con anticipos, tránsito y una pérdida', 3, 'warnc', teo='t-esf-act t-esf-pas t-esf-adel t-esf-ir', goto=g, golabel=gl,
        enun='<b>Para practicar extra, semanas 1 y 2 (ejercicio ESF 2).</b> Dos hermanos constituyen Bowser, que vende videojuegos, el 1 de octubre de 2022. Elabore el ESF al 31 de diciembre de 2022. Aportes: efectivo S/&nbsp;300,000 y muebles y enseres S/&nbsp;30,000. 01/10: alquila una tienda por dos años y paga los dos años por adelantado, S/&nbsp;36,000. 05/10: mercadería al crédito por S/&nbsp;80,000. 16/10: mercadería por S/&nbsp;50,000, 60 % al contado y 40 % al crédito; además se pagan S/&nbsp;1,000 en efectivo por el transporte. 26/10: venta por S/&nbsp;21,000, 70 % al contado y 30 % al crédito; costo S/&nbsp;8,000. 01/11: se paga la deuda del 05/10. 01/11: préstamo bancario de S/&nbsp;48,000, pagadero mes a mes desde el 01/12 en 24 meses, con interés de S/&nbsp;500 mensuales. 14/11: se cobra la venta al crédito del 26/10. 16/11: el jefe de marketing recibe S/&nbsp;4,000 para un viaje de negocios. 23/11: acciones por S/&nbsp;32,500 para especular. 25/11: el jefe de marketing rinde gastos por S/&nbsp;3,500 y devuelve el resto. 01/12: vehículo al crédito por S/&nbsp;80,000. «0/12»: se paga la primera cuota del préstamo, con intereses. 05/12: cada uno de los dos socios aporta S/&nbsp;50,000 más. 10/12: depósito de S/&nbsp;25,000 a un proveedor para reservar videojuegos que salen en marzo. 11/12: se pagan S/&nbsp;15,000 por videojuegos de China, ya embarcados rumbo al Callao. 15/12: un socio pide a la empresa un préstamo personal de S/&nbsp;2,000. 27/12: el gerente general recibe S/&nbsp;6,000 para un viaje de negocios. Muebles: 25 % anual; vehículo: 20 % anual. Sueldos del periodo S/&nbsp;15,000, de los que quedan S/&nbsp;1,250 por pagar. Luz, agua y teléfono S/&nbsp;900, pagados. El impuesto a la renta es el 29.5 % del resultado; no aplique reserva legal.',
        warn='<b>Sobre el material:</b> no trae solucionario; la solución es nuestra. La fecha «0/12» del pago de la primera cuota es el <b>01/12</b> (el préstamo se paga «desde el 01/12»). Donde el enunciado dice «cobraron por el transporte», entendemos que la empresa <b>pagó</b> el transporte de la mercadería.',
        sol=paso(1, 'Lo nuevo de este caso') + '\n<ul><li><b>Anticipo a proveedores</b> (depósito para reservar una compra): activo corriente, no es mercadería todavía.</li><li><b>Mercadería en tránsito</b>: ya se pagó y viene en camino.</li><li><b>Préstamo a un socio</b>: cuentas por cobrar a accionistas (activo).</li><li><b>Entrega a rendir del 27/12</b>: el gerente aún no rinde, sigue como activo.</li><li>El alquiler de 2 años se parte: 12 meses CP (2023) y 9 meses LP (enero-setiembre 2024).</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(3, 'Impuesto a la renta') + '\n' +
            f'<div class="math">\\[\\text{{Resultado}}={mj(uai)}\\]</div>\n<p>El resultado es una <b>pérdida</b>: no hay impuesto a la renta que pagar (el impuesto es 29.5 % de una utilidad, no de una pérdida). Los resultados acumulados quedan negativos.</p>\n' +
            paso(4, 'El ESF') + '\n' + c.esf('Bowser S.A.C.', 'al 31 de diciembre de 2022'),
        resp=f'Resultado del periodo {nf(uai)} (pérdida, sin impuesto); efectivo {S(c["ef"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # esf10
    c = case_frozen()
    uai, ir, un, rl, nota = c.calc
    g, gl = G(10)
    out.append(article('ej', 'esf10', '10', 'Frozen Salmon: un año completo con préstamo, seguro, venta de acciones y reserva', 3, 'ok', teo='t-esf-adel t-esf-pas t-esf-dep t-esf-ir', goto=g, golabel=gl,
        enun='<b>Para practicar extra, semana 3 (ejercicio ESF4).</b> Frozen Salmon compra y vende salmón congelado. Elabore el ESF al 31 de diciembre de 2022. Saldos al 01/01/2022: Efectivo 29,000; Inversiones en valores de corto plazo 5,000; Cuentas por cobrar comerciales 15,000; Estimación de cobranza dudosa (1,500); Inmuebles 54,000; Depreciación acumulada de inmuebles (5,400); Equipos 12,000; Depreciación acumulada de equipos (600); Tributos por pagar 9,800; Cuentas por pagar comerciales 45,000; Sueldos por pagar 5,000; Capital social 35,000; Reserva legal 1,200; Resultados acumulados 11,500. '
             'Operaciones: 1) 01/01 se cobran todas las cuentas por cobrar y se pagan los tributos del año anterior. 2) 01/01 se pagan S/&nbsp;18,000 por el alquiler de las oficinas de los próximos 3 años. 3) 12/01 mercadería al crédito por S/&nbsp;99,000; además se pagan S/&nbsp;1,000 de fletes y seguros. 4) 14/01 se pagan las remuneraciones del año anterior. 5) 15/01 venta de mercadería valorizada en S/&nbsp;80,000 con margen de ganancia del 70 %, 70 % al crédito y 30 % al contado. 6) 28/02 se paga el 20 % del saldo de cuentas por pagar comerciales al 27/02. 7) 01/03 mercadería al crédito por S/&nbsp;34,000. 8) 30/03 venta al contado por S/&nbsp;45,000 con margen del 50 %. 9) 01/06 seguro por S/&nbsp;48,000 con validez de dos años. 10) 01/05 préstamo de S/&nbsp;306,000 a 3 años, con interés de S/&nbsp;250 mensuales; se paga mes a mes la amortización más los intereses, al inicio de cada mes, desde el 1 de junio. 11) 01/08 vehículo al crédito por S/&nbsp;35,000, vida útil 10 años, rescate S/&nbsp;5,000. 12) Sueldos de S/&nbsp;1,000 mensuales, pagados los primeros días del mes siguiente. 13) Depreciación: inmuebles 20 % anual y equipos 10 % anual. 14) 31/12 se pinta la oficina; al pintor se le pagarán S/&nbsp;5,000 el 15 de enero. 15) El gasto del año por cobranza dudosa equivale al 5 % del saldo final de las cuentas por cobrar comerciales. 16) 25/12 se entregan S/&nbsp;2,500 al gerente de ventas para un viaje de negocios. 17) 27/12 se vende la mitad de las acciones de corto plazo en S/&nbsp;7,000. 18) 29/12 un cliente deja S/&nbsp;4,000 para separar mercadería que recibirá el año siguiente. 19) 31/12 se devuelve mercadería comprada al contado por S/&nbsp;5,000; el proveedor no devuelve dinero, el saldo queda a favor. 20) Impuesto a la renta 29.5 % y reserva legal 10 % de la utilidad neta.',
        warn='<b>Sobre el material:</b> el enunciado (un <code>.doc</code>) lista la operación del 01/06 antes que la del 01/05 y escribe la póliza como «S/&nbsp;2,000 0000»; no cambia nada. Los saldos iniciales están en la hoja del solucionario. El solucionario está bien.',
        sol=paso(1, 'Lo nuevo de este caso') + '\n<ul><li><b>Venta de acciones</b>: la mitad vale 2&nbsp;500 en libros y se vende en 7&nbsp;000: la ganancia de 4&nbsp;500 es un ingreso.</li><li><b>Estimación</b>: aquí el enunciado dice que el <b>gasto</b> es el 5 % de las cuentas por cobrar finales (no que el saldo final sea el 5 %). La estimación final queda en 1&nbsp;500 + 4&nbsp;760.</li><li>Préstamo: 36 cuotas de \\(306\\,000\\div36=8\\,500\\); se pagaron 7 (junio-diciembre).</li><li>«Margen del 70 %» sobre lo que costó: venta = 80&nbsp;000 × 1.70.</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(3, 'Impuesto y reserva legal') + '\n' + calc_ir_html(uai, 0.295, un, ir, rl, nota) +
            paso(4, 'El ESF') + '\n' + c.esf('Frozen Salmon', 'al 31 de diciembre de 2022'),
        resp=f'UAI {S(uai)}; IR {S(ir)}; reserva legal {S(rl)}; efectivo {S(c["ef"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    return out


# =================================================================== EJEMPLOS
def ejemplos():
    out = []
    items = [('Efectivo', 'AC', 18000), ('Cuentas por cobrar comerciales', 'AC', 9000), ('Mercadería', 'AC', 15000), ('Muebles y enseres', 'ANC', 12000), ('Depreciación acumulada de muebles', 'ANC', -2400),
             ('Cuentas por pagar comerciales', 'PC', 8600), ('Sueldos por pagar', 'PC', 2000), ('Préstamo por pagar de largo plazo', 'PNC', 10000), ('Capital social', 'PN', 25000), ('Resultados acumulados', 'PN', 6000)]
    out.append(article('teo', 'ex-t-esf-que', 'T1', 'Librería Central: el resultado que falta', 1, teo='t-esf-que', goto='t-esf-que', golabel='Ver la teoría ↑',
        enun='Saldos al 31 de diciembre de 2026: Efectivo 18&nbsp;000; Cuentas por cobrar comerciales 9&nbsp;000; Mercadería 15&nbsp;000; Muebles y enseres 12&nbsp;000; Depreciación acumulada de muebles 2&nbsp;400; Cuentas por pagar comerciales 8&nbsp;600; Sueldos por pagar 2&nbsp;000; Préstamo de largo plazo 10&nbsp;000; Capital social 25&nbsp;000. Halle los resultados acumulados y arme el ESF.',
        sol=paso(1, 'Usar la ecuación') + '\n<div class="math">\\[\\az A=18\\,000+9\\,000+15\\,000+12\\,000-2\\,400=51\\,600\\qquad \\na P=8\\,600+2\\,000+10\\,000=20\\,600\\]</div>\n<div class="math">\\[\\mo{PN}=51\\,600-20\\,600=31\\,000\\qquad \\mo{\\text{RA}}=31\\,000-25\\,000=6\\,000\\]</div>\n' +
            paso(2, 'El ESF') + '\n' + esf_list('Librería Central S.A.C.', 'al 31 de diciembre de 2026', items),
        resp='Resultados acumulados S/&nbsp;6&nbsp;000; total activo S/&nbsp;51&nbsp;600.'))
    ac = [('Acciones compradas para venderlas el próximo mes', 'Activo corriente'), ('Acciones de una empresa proveedora para tener un director en su directorio', 'Activo no corriente'),
          ('Seguro pagado por adelantado que cubre los próximos 8 meses', 'Activo corriente'), ('Parte del alquiler pagado por adelantado que corresponde a 2029', 'Activo no corriente'),
          ('Mercadería importada que llegará en dos meses', 'Activo corriente'), ('Terreno donde está el almacén', 'Activo no corriente'), ('Préstamo a un trabajador que se le descuenta en 6 meses', 'Activo corriente')]
    out.append(article('teo', 'ex-t-esf-act', 'T2', '¿Corriente o no corriente? La intención y el plazo', 1, teo='t-esf-act', goto='t-esf-act', golabel='Ver la teoría ↑',
        enun='Clasifique cada activo: ' + '; '.join(a for a, _ in ac) + '.',
        sol=paso(1, 'Clasificar') + '\n' + table(['Activo', 'Clasificación', ], [[a, (b, 'c-act')] for a, b in ac], sticky=False) + '\n<p>Las inversiones dependen de la intención; los adelantados, de cuándo se consumen.</p>',
        resp='No corrientes: las acciones para tener un director, el alquiler de 2029 y el terreno. El resto, corrientes.'))
    out.append(article('teo', 'ex-t-esf-pas', 'T3', 'Porción corriente y sobregiro', 2, teo='t-esf-pas', goto='t-esf-pas', golabel='Ver la teoría ↑',
        enun='a) El 01/11/2026 una empresa recibe un préstamo de 240&nbsp;000 que se paga en 48 cuotas mensuales de 5&nbsp;000 desde el 30/11/2026. ¿Cómo se presenta al 31/12/2026? b) Al cierre, la columna Efectivo de la plantilla suma −3&nbsp;500. ¿Qué se presenta en el ESF?',
        sol=paso(1, 'Cuotas pagadas y saldo') + '\n<p>Se pagaron noviembre y diciembre: \\(240\\,000-2\\times5\\,000=230\\,000\\).</p>\n' + paso(2, 'Partir el saldo') + '\n<div class="math">\\[\\na{\\text{PC}}=12\\times5\\,000=60\\,000\\qquad \\na{\\text{PNC}}=230\\,000-60\\,000=170\\,000\\]</div>\n' +
            paso(3, 'Sobregiro') + '\n<p>Efectivo se presenta en 0 y aparece <span class="c-pas">Sobregiro bancario 3&nbsp;500</span> en el pasivo corriente.</p>',
        resp='a) Préstamo por pagar CP 60&nbsp;000 y LP 170&nbsp;000. b) Efectivo 0 y sobregiro bancario 3&nbsp;500.'))
    out.append(article('teo', 'ex-t-esf-pn', 'T4', 'Los resultados acumulados al final del año', 1, teo='t-esf-pn', goto='t-esf-pn', golabel='Ver la teoría ↑',
        enun='Resultados acumulados al 01/01: 30&nbsp;000. Utilidad neta del año: 50&nbsp;000. Reserva legal del año: 5&nbsp;000. Los socios aportan además 20&nbsp;000. ¿Cuánto suman los resultados acumulados al 31/12?',
        sol=paso(1, 'Sumar y restar') + '\n<div class="math">\\[\\mo{\\text{RA}}=30\\,000+\\ve{50\\,000}-\\mo{5\\,000}=75\\,000\\]</div>\n<p>El aporte de 20&nbsp;000 va a Capital social, no a resultados.</p>',
        resp='S/&nbsp;75&nbsp;000.'))
    out.append(article('teo', 'ex-t-esf-dep', 'T5', 'Un vehículo comprado en abril', 1, teo='t-esf-dep', goto='t-esf-dep', golabel='Ver la teoría ↑',
        enun='Vehículo comprado el 01/04/2025 por 60&nbsp;000, valor de rescate 10 % del costo, vida útil 5 años. Calcule la depreciación acumulada y el valor en libros al 31/12/2026.',
        sol=paso(1, 'Gasto anual y mensual') + '\n<div class="math">\\[\\frac{60\\,000-6\\,000}{5}=10\\,800\\text{ al año}\\qquad \\frac{10\\,800}{12}=900\\text{ al mes}\\]</div>\n' +
            paso(2, 'Meses') + '\n<p>2025: abril a diciembre = 9 meses. 2026: 12 meses. Total 21.</p>\n' +
            paso(3, 'Acumulada y valor en libros') + '\n<div class="math">\\[\\az{\\text{Dep. acumulada}}=900\\times21=18\\,900\\qquad \\text{Valor en libros}=60\\,000-18\\,900=41\\,100\\]</div>',
        resp='Depreciación acumulada S/&nbsp;18&nbsp;900; valor en libros S/&nbsp;41&nbsp;100.'))
    out.append(article('teo', 'ex-t-esf-adel', 'T6', 'Alquiler adelantado, entrega a rendir y estimación', 2, teo='t-esf-adel', goto='t-esf-adel', golabel='Ver la teoría ↑',
        enun='a) El 01/07/2026 se pagan 24&nbsp;000 de alquiler por 2 años. b) Se entregan 3&nbsp;000 a un vendedor para un viaje; rinde 2&nbsp;200 y devuelve 500. c) Las cuentas por cobrar finales son 80&nbsp;000, la estimación debe ser el 5 % y ya había 2&nbsp;500. Presente cada efecto al 31/12/2026.',
        sol=paso(1, 'Alquiler') + '\n<p>1&nbsp;000 por mes; julio-diciembre: 6&nbsp;000 de gasto. Quedan 18&nbsp;000: <span class="c-act">12&nbsp;000 corriente</span> (2027) y <span class="c-act">6&nbsp;000 no corriente</span> (enero-junio 2028).</p>\n' +
            paso(2, 'Entrega a rendir') + '\n<p>\\(3\\,000-2\\,200-500=300\\): el vendedor debe 300 → Cuentas por cobrar al personal. Gasto de viaje: 2&nbsp;200.</p>\n' +
            paso(3, 'Estimación') + '\n<div class="math">\\[5\\%\\times80\\,000=4\\,000\\qquad \\ma{\\text{gasto}}=4\\,000-2\\,500=1\\,500\\]</div>',
        resp='a) 12&nbsp;000 CP y 6&nbsp;000 LP (gasto 6&nbsp;000). b) CxC al personal 300 (gasto 2&nbsp;200). c) Estimación (4&nbsp;000), gasto 1&nbsp;500.'))
    ir, un, rl, nota = ir_rl(120000, 0.295, 100000, 15000)
    out.append(article('teo', 'ex-t-esf-ir', 'T7', 'Cuando el tope de la reserva legal recorta', 2, teo='t-esf-ir', goto='t-esf-ir', golabel='Ver la teoría ↑',
        enun='Utilidad antes de impuestos 120&nbsp;000; tasa 29.5 %. Capital social 100&nbsp;000; reserva legal acumulada 15&nbsp;000; resultados acumulados iniciales 40&nbsp;000. Calcule el impuesto, la reserva legal y los resultados acumulados finales.',
        sol=paso(1, 'Impuesto y utilidad neta') + '\n' + calc_ir_html(120000, 0.295, un, ir, rl, nota) +
            paso(2, 'Resultados acumulados') + f'\n<div class="math">\\[\\mo{{\\text{{RA}}}}=40\\,000+{mj(un)}-{mj(rl)}={mj(40000 + un - rl)}\\]</div>',
        resp=f'IR {S(ir)}; reserva legal {S(rl)} (no {S(un * 0.1)}, por el tope); resultados acumulados {S(40000 + un - rl)}.'))
    out.append(article('teo', 'ex-t-esf-armar', 'T8', 'Datos faltantes y capital de trabajo', 2, teo='t-esf-armar', goto='t-esf-armar', golabel='Ver la teoría ↑',
        enun='Total activo 300&nbsp;000; activo no corriente 180&nbsp;000; pasivo corriente 70&nbsp;000. Las cuentas por cobrar netas de estimación suman 36&nbsp;000 y la estimación es el 10 % de las cuentas por cobrar. Halle el capital de trabajo, las cuentas por cobrar y la estimación.',
        sol=paso(1, 'Activo corriente') + '\n<div class="math">\\[\\az{AC}=300\\,000-180\\,000=120\\,000\\qquad \\text{Capital de trabajo}=120\\,000-\\na{70\\,000}=50\\,000\\]</div>\n' +
            paso(2, 'Cuentas por cobrar') + '\n<div class="math">\\[\\text{CxC}-10\\%\\,\\text{CxC}=36\\,000§\\Rightarrow\\ 0.9\\,\\text{CxC}=36\\,000\\ \\Rightarrow\\ \\text{CxC}=40\\,000\\qquad \\text{estimación}=4\\,000\\]</div>',
        resp='Capital de trabajo S/&nbsp;50&nbsp;000; cuentas por cobrar 40&nbsp;000; estimación 4&nbsp;000.'))

    out.append('  <h2 class="ex-group" id="grp-esf-ej">Parecidos a los ejercicios</h2>\n')
    G = lambda n: (f'esf{n}', f'Parecido al ejercicio {n} ↑')
    andes = [('Efectivo', 'AC', 35000), ('Inversiones en valores de corto plazo', 'AC', 12000), ('Cuentas por cobrar comerciales', 'AC', 28000), ('Estimación de cobranza dudosa', 'AC', -2800), ('Entregas a rendir cuentas', 'AC', 1500),
             ('Anticipo a proveedores', 'AC', 4000), ('Mercadería', 'AC', 46000), ('Alquiler pagado por adelantado CP', 'AC', 6000), ('Alquiler pagado por adelantado LP', 'ANC', 3000), ('Terrenos', 'ANC', 80000),
             ('Vehículos', 'ANC', 60000), ('Depreciación acumulada de vehículos', 'ANC', -12000), ('Software', 'ANC', 9000), ('Amortización acumulada de software', 'ANC', -3000),
             ('Sobregiro bancario', 'PC', 1200), ('Tributos por pagar', 'PC', 7300), ('Cuentas por pagar comerciales', 'PC', 31000), ('Anticipo de clientes', 'PC', 5500), ('Préstamo por pagar CP', 'PC', 18000),
             ('Préstamo por pagar LP', 'PNC', 54000), ('Capital social', 'PN', 120000), ('Reserva legal', 'PN', 9000), ('Resultados acumulados', 'PN', 20700)]
    g, gl = G(1)
    out.append(article('ex', 'ex-esf1-1', '1.1', 'Andes Trading: 23 cuentas', 2, teo='t-esf-act t-esf-pas', goto=g, golabel=gl,
        enun='Clasifique y arme el ESF al 31/12/2026: ' + lista_enun(andes),
        sol=paso(1, 'Clasificar') + '\n' + classify_table(andes) + '\n' + paso(2, 'El ESF') + '\n' + esf_list('Andes Trading S.A.C.', 'al 31 de diciembre de 2026', andes),
        resp=f'Total activo = pasivo + patrimonio = {S(esf_html.last["ta"])}.'))
    c = Case(names={'segcp': 'Seguro pagado por adelantado'})
    c.ini(ef=60000, cxc=50000, est=-6000, mer=40000, segcp=6000, ime=300000, da_ime=-30000, cxp=35000, prcp=40000, prlp=120000, cap=200000, ra=25000)
    c.op(1, 'Mercadería al crédito.', mer=30000, cxp=30000)
    c.op('2a', 'Ventas del semestre: mitad contado, mitad crédito.', {'ra': 'ing'}, ef=45000, cxc=45000, ra=90000)
    c.op('2b', 'Costo.', {'ra': 'ccv'}, mer=-54000, ra=-54000)
    c.op(3, 'Cobro a clientes.', ef=60000, cxc=-60000)
    c.op(4, 'Pago a proveedores.', ef=-40000, cxp=-40000)
    c.op(5, '«Se solicitó» un préstamo de 50 000; el banco responderá en enero: no se registra.')
    c.op(6, 'Sueldos pagados.', {'ra': 'gas'}, ef=-18000, ra=-18000)
    c.op('a', 'Depreciación del semestre: 300 000 ÷ 10 ÷ 2.', {'ra': 'gas'}, da_ime=-15000, ra=-15000)
    c.op('b', 'Seguro consumido julio-diciembre.', {'ra': 'gas'}, segcp=-6000, ra=-6000)
    c.op('c', 'Estimación: 10 % × 35 000 = 3 500; había 6 000 → se revierte 2 500.', {'ra': 'ing'}, est=2500, ra=2500)
    c.op('d', 'Cuota semestral de 20 000 más intereses 160 000 × 6 % × 6/12 = 4 800; las 2 cuotas siguientes siguen en CP.', {'ra': 'gas'}, ef=-24800, prlp=-20000, ra=-4800)
    g, gl = G(2)
    out.append(article('ex', 'ex-esf2-1', '2.1', 'Comercial Andina: del 30 de junio al 31 de diciembre', 3, teo='t-esf-pas t-esf-adel t-esf-dep', goto=g, golabel=gl,
        enun='ESF al 30/06/2026: Efectivo 60&nbsp;000; Cuentas por cobrar 50&nbsp;000; Estimación (6&nbsp;000); Mercadería 40&nbsp;000; Seguro pagado por adelantado 6&nbsp;000 (pagado el 01/01 por 12 meses); Edificios, maquinaria y equipo 300&nbsp;000 (vida útil 10 años, sin rescate); Depreciación acumulada (30&nbsp;000); Cuentas por pagar 35&nbsp;000; Préstamo CP 40&nbsp;000 y LP 120&nbsp;000 (8 cuotas semestrales de 20&nbsp;000, interés 6 % anual sobre el saldo, que se pagan al cierre de cada semestre); Capital 200&nbsp;000; Resultados acumulados 25&nbsp;000. Segundo semestre: 1) mercadería al crédito 30&nbsp;000; 2) ventas 90&nbsp;000, mitad al contado, costo 54&nbsp;000; 3) cobro de 60&nbsp;000; 4) pago de 40&nbsp;000 a proveedores; 5) se solicitó un préstamo de 50&nbsp;000 que el banco evaluará en enero; 6) sueldos pagados 18&nbsp;000. La estimación final debe ser el 10 % de las cuentas por cobrar.',
        sol=paso(1, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(2, 'El ESF') + '\n' + c.esf('Comercial Andina S.A.C.', 'al 31 de diciembre de 2026'),
        resp=f'Efectivo {S(c["ef"])}; resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    real = [('Efectivo', 'AC', 30000), ('Inversiones en valores de corto plazo', 'AC', 10000), ('Cuentas por cobrar comerciales', 'AC', 15000), ('Mercadería', 'AC', 25000), ('Edificio', 'ANC', 100000),
            ('Depreciación acumulada de edificio', 'ANC', -10000), ('Maquinaria y equipo', 'ANC', 40000), ('Depreciación acumulada de maquinaria', 'ANC', -8000), ('Tributos por pagar', 'PC', 6000),
            ('Sueldos por pagar', 'PC', 9000), ('Cuentas por pagar comerciales', 'PC', 12000), ('Préstamo por pagar de largo plazo', 'PNC', 30000), ('Capital social', 'PN', 120000), ('Reserva legal', 'PN', 5000), ('Resultados acumulados', 'PN', 20000)]
    g, gl = G(3)
    out.append(article('ex', 'ex-esf3-1', '3.1', 'Real Sport Store: una lista corta', 1, teo='t-esf-armar', goto=g, golabel=gl,
        enun='Arme el ESF al 31/12/2026: ' + lista_enun(real),
        sol=paso(1, 'Clasificar y ordenar') + '\n' + esf_list('Real Sport Store', 'al 31 de diciembre de 2026', real),
        resp=f'Total activo = pasivo + patrimonio = {S(esf_html.last["ta"])}.'))
    atl = [('Efectivo', 'AC', 20000), ('Inversiones en valores de corto plazo', 'AC', 8000), ('Cuentas por cobrar comerciales', 'AC', 22000), ('Otras cuentas por cobrar', 'AC', 3000), ('Entregas a rendir cuentas', 'AC', 1000),
           ('Anticipo a proveedores', 'AC', 5000), ('Mercadería', 'AC', 40000), ('Alquiler pagado por adelantado CP', 'AC', 6000), ('Inversiones en valores de largo plazo', 'ANC', 50000), ('Terrenos', 'ANC', 150000),
           ('Vehículos', 'ANC', 30000), ('Depreciación acumulada de vehículos', 'ANC', -6000), ('Derecho de marca', 'ANC', 40000), ('Amortización acumulada de marca', 'ANC', -4000),
           ('Tributos por pagar', 'PC', 9000), ('Cuentas por pagar comerciales', 'PC', 70000), ('Sueldos por pagar', 'PC', 15000), ('Otras cuentas por pagar', 'PC', 11000), ('Préstamo por pagar CP', 'PC', 25000),
           ('Préstamo por pagar LP', 'PNC', 60000), ('Capital social', 'PN', 140000), ('Reserva legal', 'PN', 9000), ('Utilidades retenidas', 'PN', 26000)]
    g, gl = G(4)
    out.append(article('ex', 'ex-esf4-1', '4.1', 'Atlético Lima: halla las utilidades retenidas', 2, teo='t-esf-armar t-esf-act', goto=g, golabel=gl,
        enun='Con estos saldos al 31/12/2026 arme el ESF y halle las utilidades retenidas: ' + lista_enun([x for x in atl if x[0] != 'Utilidades retenidas']),
        sol=paso(1, 'Totales sin la cuenta que falta') + '\n<p>Activo: 365&nbsp;000. Pasivo: 190&nbsp;000. Patrimonio = 175&nbsp;000 → utilidades retenidas = 175&nbsp;000 − 140&nbsp;000 − 9&nbsp;000 = 26&nbsp;000.</p>\n' + paso(2, 'El ESF') + '\n' + esf_list('Atlético Lima S.A.C.', 'al 31 de diciembre de 2026', atl),
        resp='Utilidades retenidas S/&nbsp;26&nbsp;000; total activo S/&nbsp;365&nbsp;000.'))
    andc = [('Efectivo', 'AC', 5000), ('Cuentas por cobrar comerciales', 'AC', 18000), ('Estimación de cobranza dudosa', 'AC', -900), ('Mercadería', 'AC', 22000), ('Suministros diversos', 'AC', 600),
            ('Inmuebles', 'ANC', 90000), ('Depreciación acumulada de inmuebles', 'ANC', -9000), ('Maquinaria y equipo', 'ANC', 60000), ('Depreciación acumulada de maquinaria', 'ANC', -12000), ('Intangibles', 'ANC', 4000), ('Amortización acumulada', 'ANC', -1000),
            ('Sobregiro bancario', 'PC', 700), ('Tributos por pagar', 'PC', 2500), ('Cuentas por pagar comerciales', 'PC', 21000), ('Dividendos por pagar', 'PC', 1500), ('Publicidad cobrada por adelantado CP', 'PC', 400), ('Beneficios sociales por pagar', 'PC', 900),
            ('Préstamo por pagar de largo plazo', 'PNC', 30000), ('Capital social', 'PN', 100000), ('Reserva estatutaria', 'PN', 2000), ('Reserva legal', 'PN', 6000), ('Resultados acumulados', 'PN', 11700)]
    g, gl = G(5)
    out.append(article('ex', 'ex-esf5-1', '5.1', 'Andina de Cementos: los negativos que vienen sin signo', 2, teo='t-esf-armar t-esf-pas', goto=g, golabel=gl,
        enun='En miles de soles, al 31/12/2026 (la estimación y las cuentas acumuladas vienen sin signo): ' + lista_enun(andc, absneg=True),
        sol=paso(1, 'Restar lo que acompaña a un activo') + '\n<p>Estimación, depreciación y amortización acumuladas restan aunque vengan sin signo.</p>\n' + paso(2, 'El ESF') + '\n' + esf_list('Andina de Cementos S.A.C.', 'al 31 de diciembre de 2026', andc, moneda='Expresado en miles de soles'),
        resp=f'Total activo = pasivo + patrimonio = {nf(esf_html.last["ta"])} miles de soles.'))
    c = Case(names={'ra': 'Utilidades retenidas'})
    c.ini(ef=100000, mer=50000, inm=120000, da_inm=-12000, cap=200000, rl=39000, ra=19000)
    c.op(1, '01/03 Mercadería al crédito 90 000 más flete pagado 1 000.', mer=91000, cxp=90000, ef=-1000)
    c.op('2a', '15/03 Venta de 180 000 con 50 % de ganancia sobre el costo: mitad contado, mitad crédito.', {'ra': 'ing'}, ef=90000, cxc=90000, ra=180000)
    c.op('2b', 'Costo: 180 000 ÷ 1.50.', {'ra': 'ccv'}, mer=-120000, ra=-120000)
    c.op('3a', '01/04 Seguro de 2 años (1 000 por mes).', segcp=12000, seglp=12000, ef=-24000)
    c.op('3b', 'Seguro consumido abril-diciembre.', {'ra': 'gas'}, seglp=-9000, ra=-9000)
    c.op(4, '01/06 Pago al proveedor.', ef=-60000, cxp=-60000)
    c.op('5a', '01/07 Préstamo de 120 000 que se paga con sus intereses en 2029.', ef=120000, prlp=120000)
    c.op('5b', 'Intereses julio-diciembre: 6 × 400.', {'ra': 'gas'}, intlp=2400, ra=-2400)
    c.op(6, '15/08 Anticipo de un cliente.', ef=10000, antc=10000)
    c.op('7a', '20/10 Se entrega al cliente: venta de 6 000.', {'ra': 'ing'}, antc=-6000, ra=6000)
    c.op('7b', 'Costo.', {'ra': 'ccv'}, mer=-4000, ra=-4000)
    c.op('8a', '01/10 Derecho de marca por 3 años.', marca=36000, ef=-36000)
    c.op('8b', 'Amortización octubre-diciembre.', {'ra': 'gas'}, am_marca=-3000, ra=-3000)
    c.op(9, '01/11 Cobro a clientes.', ef=30000, cxc=-30000)
    c.op(10, 'Sueldos de 1 500 por mes; diciembre queda por pagar.', {'ra': 'gas'}, ef=-16500, sue=1500, ra=-18000)
    c.op(11, 'Depreciación de inmuebles: 5 % × 120 000.', {'ra': 'gas'}, da_inm=-6000, ra=-6000)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 200000, 39000)
    c.op(12, 'Impuesto a la renta 29.5 %.', {'ra': 'gas'}, trib=ir, ra=-ir)
    c.op(13, 'Reserva legal (con tope).', ra=-rl, rl=rl)
    g, gl = G(6)
    out.append(article('ex', 'ex-esf6-1', '6.1', 'Librería Jurídica Norte: un año con impuesto y tope de reserva', 3, teo='t-esf-ir t-esf-adel t-esf-pas', goto=g, golabel=gl,
        enun='Saldos al 01/01/2026: Efectivo 100&nbsp;000; Mercadería 50&nbsp;000; Inmuebles 120&nbsp;000; Depreciación acumulada (12&nbsp;000); Capital 200&nbsp;000; Reserva legal 39&nbsp;000; Utilidades retenidas 19&nbsp;000. 01/03: mercadería al crédito 90&nbsp;000; flete pagado 1&nbsp;000. 15/03: venta de 180&nbsp;000 con 50 % de ganancia sobre el costo, mitad al contado. 01/04: seguro de 2 años por 24&nbsp;000. 01/06: se pagan 60&nbsp;000 al proveedor. 01/07: préstamo de 120&nbsp;000 que se pagará con sus intereses (400 mensuales) en 2029. 15/08: un cliente adelanta 10&nbsp;000; el 20/10 se le entrega mercadería por 6&nbsp;000 (costo 4&nbsp;000). 01/10: derecho de marca por 3 años, 36&nbsp;000. 01/11: cobro de 30&nbsp;000. Sueldos 1&nbsp;500 mensuales, pagados hasta noviembre. Inmuebles: 5 % anual. IR 29.5 %; reserva legal 10 %.',
        sol=paso(1, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(2, 'Impuesto y reserva legal') + '\n' + calc_ir_html(uai, 0.295, un, ir, rl, nota) + paso(3, 'El ESF') + '\n' + c.esf('Librería Jurídica Norte S.A.C.', 'al 31 de diciembre de 2026'),
        resp=f'IR {S(ir)}; reserva legal {S(rl)} (el tope la recorta); total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    c = Case(names={'est': 'Estimación de cobranza dudosa', 'intcp': 'Intereses por pagar', 'segcp': 'Seguro pagado por adelantado'})
    c.ini(ef=80000, cxc=20000, est=-1000, mue=40000, da_mue=-4000, cxp=15000, cap=100000, ra=20000)
    c.op('1a', '01/01 Préstamo de 240 000 en 48 cuotas mensuales de 5 000 desde el 01/02.', ef=240000, prcp=60000, prlp=180000)
    c.op('1b', '01/02 y 01/03: dos cuotas más intereses de enero y febrero (2 × 600).', {'ra': 'gas'}, ef=-11200, prlp=-10000, ra=-1200)
    c.op('1c', 'Interés de marzo por pagar.', {'ra': 'gas'}, intcp=600, ra=-600)
    c.op(2, '03/01 Cobro de 12 000 y pago de toda la deuda inicial.', ef=12000 - 15000, cxc=-12000, cxp=-15000)
    c.op(3, '10/01 Mercadería 50 000: 40 % contado, 60 % crédito.', mer=50000, ef=-20000, cxp=30000)
    c.op(4, '20/01 Anticipo de un cliente.', ef=9000, antc=9000)
    c.op('5a', '25/01 Venta al crédito de 42 000 con 40 % de ganancia.', {'ra': 'ing'}, cxc=42000, ra=42000)
    c.op('5b', 'Costo: 42 000 ÷ 1.40.', {'ra': 'ccv'}, mer=-30000, ra=-30000)
    c.op('6a', '01/02 Seguro de un año.', segcp=6000, ef=-6000)
    c.op('6b', 'Seguro consumido febrero-marzo.', {'ra': 'gas'}, segcp=-1000, ra=-1000)
    c.op(7, '05/02 Adelanto a un proveedor.', antp=8000, ef=-8000)
    c.op(8, '15/02 Mercadería importada al crédito; llega en mayo.', mert=7000, cxp=7000)
    c.op(9, '01/03 Compra de 5 000 con el adelanto.', mer=5000, antp=-5000)
    c.op('10a', '10/03 Se entrega al cliente del 20/01: venta de 6 000.', {'ra': 'ing'}, antc=-6000, ra=6000)
    c.op('10b', 'Costo.', {'ra': 'ccv'}, mer=-4000, ra=-4000)
    c.op(11, '20/03 Entrega a rendir 4 000; rinde 3 200 y no devuelve 800.', {'ra': 'gas'}, ef=-4000, cxcp=800, ra=-3200)
    est = r2(c['cxc'] * 0.10)
    c.op(12, f'Estimación: 10 % × {nf(c["cxc"])} = {nf(est)}; había 1 000.', {'ra': 'gas'}, est=-(est - 1000), ra=-(est - 1000))
    c.op(13, 'Depreciación de muebles: 40 000 × 10 % × 3/12.', {'ra': 'gas'}, da_mue=-1000, ra=-1000)
    g, gl = G(7)
    out.append(article('ex', 'ex-esf7-1', '7.1', 'Funko House: préstamo en cuotas y anticipos', 3, teo='t-esf-pas t-esf-adel', goto=g, golabel=gl,
        enun='Saldos al 01/01/2027: Efectivo 80&nbsp;000; Cuentas por cobrar 20&nbsp;000; Estimación (1&nbsp;000); Muebles 40&nbsp;000; Depreciación acumulada (4&nbsp;000); Cuentas por pagar 15&nbsp;000; Capital 100&nbsp;000; Resultados acumulados 20&nbsp;000. 01/01: préstamo de 240&nbsp;000 en 48 cuotas mensuales de 5&nbsp;000 desde el 01/02, con interés de 600 mensual pagado con la cuota. 03/01: se cobran 12&nbsp;000 y se paga toda la deuda inicial. 10/01: mercadería 50&nbsp;000, 40 % al contado. 20/01: anticipo de un cliente, 9&nbsp;000. 25/01: venta al crédito de 42&nbsp;000 con 40 % de ganancia. 01/02: seguro de un año, 6&nbsp;000. 05/02: adelanto a un proveedor, 8&nbsp;000. 15/02: mercadería importada al crédito, 7&nbsp;000, llega en mayo. 01/03: compra de 5&nbsp;000 con el adelanto. 10/03: se entrega al cliente del 20/01 mercadería por 6&nbsp;000 (costo 4&nbsp;000). 20/03: se entregan 4&nbsp;000 a un trabajador para un viaje; rinde 3&nbsp;200 y no devuelve el resto. La estimación final es el 10 % de las cuentas por cobrar. Muebles: 10 % anual. ESF al 31/03/2027, sin impuesto.',
        sol=paso(1, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(2, 'El ESF') + '\n' + c.esf('Funko House S.A.C.', 'al 31 de marzo de 2027'),
        resp=f'Efectivo {S(c["ef"])}; préstamo CP {S(c["prcp"])} y LP {S(c["prlp"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    c = Case(names={'alqcp': 'Alquiler pagado por adelantado CP'})
    c.op(1, '01/07 Aportes.', ef=80000, mer=30000, mue=12000, cap=122000)
    c.op('2a', '01/08 Alquiler de un año pagado por adelantado.', alqcp=12000, ef=-12000)
    c.op('2b', 'Consumido agosto-diciembre.', {'ra': 'gas'}, alqcp=-5000, ra=-5000)
    c.op(3, '15/08 Mercadería al crédito.', mer=40000, cxp=40000)
    c.op('4a', '01/09 Venta de 70 000, mitad al contado.', {'ra': 'ing'}, ef=35000, cxc=35000, ra=70000)
    c.op('4b', 'Costo.', {'ra': 'ccv'}, mer=-35000, ra=-35000)
    c.op(5, '10/09 Pago al proveedor.', ef=-40000, cxp=-40000)
    c.op('6a', '01/10 Publicidad de 2 años.', pubcp=12000, publp=12000, ef=-24000)
    c.op('6b', 'Consumida octubre-diciembre.', {'ra': 'gas'}, publp=-3000, ra=-3000)
    c.op(7, '15/10 Anticipo de un cliente; se entregará en enero.', ef=20000, antc=20000)
    c.op(8, '20/11 Importación al crédito, en tránsito.', mert=15000, cxp=15000)
    c.op(9, 'Sueldos de 3 000 por mes (julio-diciembre); diciembre por pagar.', {'ra': 'gas'}, ef=-15000, sue=3000, ra=-18000)
    c.op(10, 'Depreciación de muebles: 12 000 ÷ 6 ÷ 2.', {'ra': 'gas'}, da_mue=-1000, ra=-1000)
    uai = uai_of(c)
    ir, un, rl, nota = ir_rl(uai, 0.295, 122000, 0, aplica_rl=False)
    c.op(11, 'Impuesto a la renta 29.5 %.', {'ra': 'gas'}, trib=ir, ra=-ir)
    g, gl = G(8)
    out.append(article('ex', 'ex-esf8-1', '8.1', 'Dulce Andino: seis meses con impuesto', 2, teo='t-esf-adel t-esf-ir', goto=g, golabel=gl,
        enun='01/07/2026: aportes de efectivo 80&nbsp;000, mercadería 30&nbsp;000 y muebles 12&nbsp;000 (vida útil 6 años, sin rescate). 01/08: alquiler de un año pagado por adelantado, 12&nbsp;000. 15/08: mercadería al crédito 40&nbsp;000. 01/09: venta de 70&nbsp;000, mitad al contado; costo 35&nbsp;000. 10/09: se paga al proveedor. 01/10: publicidad de 2 años, 24&nbsp;000. 15/10: un cliente adelanta 20&nbsp;000 por mercadería que se entregará en enero. 20/11: importación al crédito por 15&nbsp;000, llega en febrero. Sueldos: 3&nbsp;000 por mes, diciembre por pagar. IR 29.5 %, sin reserva legal. ESF al 31/12/2026.',
        sol=paso(1, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(2, 'Impuesto') + '\n' + calc_ir_html(uai, 0.295, un, ir, 0, '') + paso(3, 'El ESF') + '\n' + c.esf('Dulce Andino S.A.C.', 'al 31 de diciembre de 2026'),
        resp=f'Impuesto {S(ir)}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    c = case_juegos()
    uai, ir, un, rl, nota = c.calc
    g, gl = G(9)
    out.append(article('ex', 'ex-esf9-1', '9.1', 'Juegos Andinos: dos meses, con utilidad', 2, teo='t-esf-act t-esf-pas t-esf-ir', goto=g, golabel=gl,
        enun='01/11/2026: aportes de efectivo 200&nbsp;000 y muebles 24&nbsp;000 (25 % anual). 01/11: alquiler de un año pagado por adelantado, 12&nbsp;000. 05/11: mercadería al crédito 60&nbsp;000. 10/11: venta de 30&nbsp;000, mitad al contado; costo 12&nbsp;000. 01/11: préstamo de 24&nbsp;000 en 12 cuotas mensuales de 2&nbsp;000 desde el 01/12, con interés de 200 mensuales que se paga con cada cuota. 20/12: depósito de 5&nbsp;000 a un proveedor por una compra de enero. 22/12: préstamo de 1&nbsp;500 a un socio. 28/12: entrega a rendir de 3&nbsp;000 (aún no rinde). Sueldos: 8&nbsp;000, de los que quedan 2&nbsp;000 por pagar. IR 29.5 %, sin reserva legal. ESF al 31/12/2026.',
        sol=paso(1, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(2, 'Impuesto') + '\n' + calc_ir_html(uai, 0.295, un, ir, 0, '') + paso(3, 'El ESF') + '\n' + c.esf('Juegos Andinos S.A.C.', 'al 31 de diciembre de 2026'),
        resp=f'UAI {S(uai)}; impuesto {S(ir)}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    c = case_truchas()
    uai, ir, un, rl, nota = c.calc
    g, gl = G(10)
    out.append(article('ex', 'ex-esf10-1', '10.1', 'Truchas del Lago: venta de acciones y un préstamo a medio año', 3, teo='t-esf-adel t-esf-pas t-esf-ir', goto=g, golabel=gl,
        enun='Saldos al 01/01/2026: Efectivo 20&nbsp;000; Inversiones de CP 8&nbsp;000; Cuentas por cobrar 10&nbsp;000; Estimación (1&nbsp;000); Inmuebles 60&nbsp;000 (10 % anual); Depreciación acumulada (6&nbsp;000); Tributos por pagar 4&nbsp;000; Cuentas por pagar 15&nbsp;000; Capital 60&nbsp;000; Reserva legal 2&nbsp;000; Resultados acumulados 10&nbsp;000. 02/01: se cobran todas las cuentas por cobrar y se pagan los tributos del año anterior. 10/01: mercadería al crédito 50&nbsp;000. 20/01: venta al crédito de mercadería que costó 30&nbsp;000, con 60 % de ganancia. 01/04: seguro de 2 años, 12&nbsp;000. 01/07: préstamo de 36&nbsp;000 en 24 cuotas mensuales de 1&nbsp;500 desde el 01/08, con interés de 100 mensuales pagado con la cuota siguiente. El gasto por cobranza dudosa es el 5 % de las cuentas por cobrar finales. 28/12: se venden todas las acciones en 9&nbsp;500. IR 29.5 % y reserva legal 10 %.',
        sol=paso(1, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' + paso(2, 'Impuesto y reserva legal') + '\n' + calc_ir_html(uai, 0.295, un, ir, rl, nota) + paso(3, 'El ESF') + '\n' + c.esf('Truchas del Lago S.A.C.', 'al 31 de diciembre de 2026'),
        resp=f'UAI {S(uai)}; IR {S(ir)}; reserva legal {S(rl)}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    return out


# =================================================================== SOLUCIONARIOS
def solucionarios():
    out = []
    # 2026-1 P1
    uai = 500000 - 280000
    ir, un, rl, nota = ir_rl(uai, 0.295, 300000, 0)
    ra = 45000 + un - rl
    alfa = [('Efectivo', 'AC', 125000), ('Cuentas por cobrar comerciales', 'AC', 85000), ('Estimación de cuentas de cobranza dudosa', 'AC', -5000), ('Mercadería', 'AC', 140000),
            ('Maquinaria y equipo (costo)', 'ANC', 500000), ('Depreciación acumulada', 'ANC', -90000), ('Intangibles', 'ANC', 30000), ('Amortización acumulada', 'ANC', -5000),
            ('Tributos por pagar', 'PC', ir), ('Cuentas por pagar comerciales', 'PC', 65000), ('Obligaciones financieras (CP)', 'PC', 25000), ('Obligaciones financieras (LP)', 'PNC', 125000),
            ('Capital social', 'PN', 300000), ('Reserva legal', 'PN', rl), ('Resultados acumulados', 'PN', ra)]
    out.append('  <h2 class="ex-group" id="grp-esf-g261">Ciclo 2026-1</h2>\n')
    out.append(article('sl', 'sl-esf-1', '1', 'Alfa & Omega: saldos antes del resultado, impuesto, reserva y reclasificación', 2, '<span class="chip src">PC1 2026-1 · Preg. 1 (10 pts)</span>', teo='t-esf-ir t-esf-pas t-esf-armar', goto='esf3', golabel='Parecido al ejercicio 3 →',
        enun='Al 31 de diciembre de 2026, Corporación Industrial Alfa &amp; Omega S.A.C. presenta estos saldos antes del resultado neto (en soles): Cuentas por cobrar comerciales 85,000; Cuentas por pagar comerciales 65,000; Estimación de cobranza dudosa (5,000); Depreciación acumulada de maquinaria y equipo (90,000); Mercadería 140,000; Efectivo 125,000; Maquinaria y equipo (costo) 500,000; Intangibles 30,000; Obligaciones financieras (largo plazo) 150,000; Capital social 300,000; Amortización acumulada (5,000); Utilidad de ejercicios anteriores 45,000; Ingresos del ejercicio (ventas netas) 500,000; Gastos del ejercicio (costo de ventas, administración, ventas y otros) 280,000. Información adicional: impuesto a la renta 29.5 % sobre la utilidad antes de impuestos; reserva legal: provisionar el incremento del saldo de la cuenta, de corresponder; de los S/&nbsp;150,000 de deuda de largo plazo, S/&nbsp;25,000 vencen en los próximos 12 meses. Se pide el ESF al 31 de diciembre de 2026 (se corrige solo el estado y sus saldos finales).',
        sol=paso(1, 'Leer el enunciado') + '\n<p>Ingresos y gastos <b>no son cuentas del ESF</b>: se convierten en impuesto, reserva legal y resultados acumulados. No hay reserva legal previa, así que la reserva del año es el 10 % completo si no pasa el tope.</p>\n' +
            paso(2, 'Impuesto y reserva legal') + '\n' + calc_ir_html(uai, 0.295, un, ir, rl, nota) +
            paso(3, 'Resultados acumulados y reclasificación') + f'\n<div class="math">\\[\\mo{{\\text{{RA}}}}=45\\,000+{mj(un)}-{mj(rl)}={mj(ra)}\\]</div>\n<p>La deuda de 150&nbsp;000 se parte: 25&nbsp;000 vencen en 12 meses (corriente) y 125&nbsp;000 después (no corriente).</p>\n' +
            paso(4, 'El ESF') + '\n' + esf_list('Corporación Industrial Alfa &amp; Omega S.A.C.', 'al 31 de diciembre de 2026', alfa, hl=('Tributos por pagar', 'Reserva legal', 'Resultados acumulados', 'Obligaciones financieras (CP)')),
        resp=f'Tributos por pagar {S(ir)}; reserva legal {S(rl)}; resultados acumulados {S(ra)}; total activo = pasivo + patrimonio = {S(esf_html.last["ta"])}.'))
    # 2026-0 Parte I
    uai = 12000
    ir, un, rl, nota = ir_rl(uai, 0.295, 180000, 30000)
    pa = -25000 + un - rl
    imp = [('Efectivo', 'AC', 100000), ('Inversiones financieras de corto plazo', 'AC', 51000), ('Cuentas por cobrar comerciales', 'AC', 60000), ('Estimación de cuentas de cobranza dudosa', 'AC', -5000),
           ('Publicidad pagada por adelantado', 'AC', 22000), ('Inversiones financieras de largo plazo', 'ANC', 110000), ('Inmueble, maquinaria y equipo', 'ANC', 150000), ('Depreciación acumulada de IME', 'ANC', -40000),
           ('Sobregiro bancario', 'PC', 5000), ('Tributos por pagar', 'PC', 70000 + ir), ('Remuneraciones por pagar', 'PC', 50000), ('Cuentas por pagar comerciales CP', 'PC', 54000), ('Cuentas por pagar diversas corto plazo', 'PC', 36000),
           ('Cuentas por pagar comerciales LP', 'PNC', 36000), ('Capital social', 'PN', 180000), ('Reserva legal', 'PN', 30000 + rl), ('Pérdidas acumuladas', 'PN', pa)]
    out.append('  <h2 class="ex-group" id="grp-esf-g260">Ciclo 2026-0</h2>\n')
    out.append(article('sl', 'sl-esf-2', '2', 'Import S.A.C.: sobregiro escondido, deuda en dos partes y pérdidas acumuladas', 2, '<span class="chip src">PC1 2026-0 · Parte I (7 pts)</span>', teo='t-esf-pas t-esf-ir t-esf-pn', goto='esf5', golabel='Parecido al ejercicio 5 →',
        enun='Import S.A.C. (venta de vehículos) presenta estos saldos al 31 de diciembre de 2025, en soles: Efectivo 95,000; Inversiones financieras de corto plazo 269,540 (véase el aviso); Cuentas por cobrar comerciales 60,000; Estimación de cobranza dudosa 5,000; Publicidad pagada por adelantado 22,000; Inmueble, maquinaria y equipo 150,000; Depreciación acumulada de IME 40,000; Inversiones financieras de largo plazo 110,000; Cuentas por pagar comerciales 90,000; Remuneraciones por pagar 50,000; Tributos por pagar (sin IR 2025) 70,000; Cuentas por pagar diversas corto plazo 36,000; Capital social 180,000; Reserva legal 30,000; Pérdidas acumuladas al 01.01.2025 25,000; Utilidad antes del impuesto a la renta 2025 12,000. Información adicional: a) el saldo de Efectivo incluye un sobregiro bancario de S/&nbsp;5,000, que debe reclasificarse; b) del total de cuentas por pagar comerciales, el 60 % es exigible en el corto plazo y el saldo es de largo plazo; c) el IR de 2025 se pagará en marzo de 2026; d) tasa del IR 29.5 %; e) reserva legal 10 %. Elabore el ESF al 31 de diciembre de 2025.',
        warn='<b>Errata del enunciado:</b> dice Inversiones financieras de corto plazo <b>269,540</b>, pero con esa cifra el activo no cuadra con el pasivo y el patrimonio (sobran 218,540, que es justo el total del pasivo corriente). El solucionario usa <b>51,000</b>, la única cifra que cuadra. Usamos 51,000.',
        sol=paso(1, 'Leer el enunciado') + '\n<ul><li>«El efectivo incluye un sobregiro de 5&nbsp;000»: el saldo de 95&nbsp;000 ya tiene restado el sobregiro. Separado: <span class="c-act">Efectivo 100&nbsp;000</span> y <span class="c-pas">Sobregiro bancario 5&nbsp;000</span>.</li>'
            '<li>Cuentas por pagar comerciales: 60 % × 90&nbsp;000 = 54&nbsp;000 corriente y 36&nbsp;000 no corriente.</li><li>Las pérdidas acumuladas restan en el patrimonio.</li></ul>\n' +
            paso(2, 'Impuesto y reserva legal') + '\n' + calc_ir_html(uai, 0.295, un, ir, rl, nota) +
            '<p>El solucionario separa la reserva aunque haya pérdidas acumuladas: es el criterio del curso.</p>\n' +
            paso(3, 'Patrimonio y tributos') + f'\n<div class="math">\\[\\text{{Pérdidas acumuladas}}=-25\\,000+{mj(un)}-{mj(rl)}={mj(pa)}\\qquad \\na{{\\text{{Tributos}}}}=70\\,000+{mj(ir)}={mj(70000 + ir)}\\]</div>\n' +
            paso(4, 'El ESF') + '\n' + esf_list('Import S.A.C.', 'al 31 de diciembre de 2025', imp, hl=('Efectivo', 'Sobregiro bancario', 'Tributos por pagar', 'Reserva legal', 'Pérdidas acumuladas')),
        resp=f'Total activo = pasivo + patrimonio = {S(esf_html.last["ta"])}; pérdidas acumuladas {nf(pa)}; reserva legal {S(30000 + rl)}.'))
    # 2025-2 P1
    rows = [('Edificio', 120000, 12000, '25 años', 4320, 360, 68, 24480), ('Maquinaria', 6800, 500, '20 % anual', 1260, 105, 54, 5670), ('Muebles y enseres', 1200, 0, '10 años', 120, 10, 46, 460)]
    tpp = 404650
    anc = 128460 + 120000 - 24480 + 6800 - 5670 + 1200 - 460
    acc = tpp - anc
    known_ac = 43200 + 25920 - 14400 + 43680 + 1800 + 6600
    cxc = acc - known_ac
    pn = 361978
    rlg = pn - 288000 - 2880 - 22138
    tp = tpp - pn
    trib = tp - 6720 - (2760 + 5280 + 4440 + 12240)
    pc = tp - 6720
    falt = [('Efectivo', 'AC', 43200), ('Inversiones en valores de corto plazo', 'AC', 25920), ('Cuentas por cobrar comerciales', 'AC', cxc), ('Estimación para cuentas de cobranza dudosa', 'AC', -14400), ('Mercadería', 'AC', 43680),
            ('Mercadería en tránsito', 'AC', 1800), ('Seguro pagado por adelantado corto plazo', 'AC', 6600), ('Terrenos', 'ANC', 128460), ('Edificios', 'ANC', 120000), ('Depreciación acumulada edificios', 'ANC', -24480),
            ('Maquinaria y equipo', 'ANC', 6800), ('Depreciación acumulada maquinaria y equipo', 'ANC', -5670), ('Muebles y enseres', 'ANC', 1200), ('Depreciación acumulada muebles y enseres', 'ANC', -460),
            ('Tributos por pagar', 'PC', trib), ('Sueldos por pagar', 'PC', 2760), ('Cuentas por pagar comerciales', 'PC', 5280), ('Publicidad cobrada por adelantado corto plazo', 'PC', 4440), ('Préstamo por pagar corto plazo', 'PC', 12240),
            ('Préstamo por pagar largo plazo', 'PNC', 6720), ('Capital', 'PN', 288000), ('Reserva legal', 'PN', rlg), ('Reserva facultativa', 'PN', 2880), ('Resultados acumulados', 'PN', 22138)]
    out.append('  <h2 class="ex-group" id="grp-esf-g252">Ciclo 2025-2</h2>\n')
    out.append(article('sl', 'sl-esf-3', '3', 'Faltan Datos S.A.C. (2025-2): depreciaciones y saldos que faltan', 2, '<span class="chip src">PC1 2025-2 · Preg. 1 (5 pts)</span>', teo='t-esf-dep t-esf-armar t-esf-adel', goto='ex-t-esf-armar', golabel='Ejemplo parecido (T8) →',
        enun='Se presenta el ESF de Faltan Datos S.A.C. al 31.12.24 con información incompleta. a) Calcule la depreciación acumulada de (i) edificios, (ii) maquinaria y equipo y (iii) muebles y enseres al 31/12/2024 (1 punto cada una). b) Calcule el saldo de Cuentas por cobrar comerciales, Tributos por pagar y Reserva legal (0.5 cada uno). c) Calcule el capital de trabajo (0.5). La estimación de cobranza dudosa final es el 20 % de las cuentas por cobrar. Activos: edificio comprado el 01/05/2019 por 120,000, rescate 10 % del costo, vida útil 25 años; maquinaria comprada el 01/07/2020 por 6,800, rescate S/&nbsp;500, 20 % anual; muebles comprados el 01/03/2021 por 1,200, sin rescate, 10 años. ESF: Efectivo 43,200; Inversiones de corto plazo 25,920; Cuentas por cobrar ?; Estimación (14,400); Mercadería 43,680; Mercadería en tránsito 1,800; Seguro pagado por adelantado CP 6,600; Terrenos 128,460; Edificios 120,000; Maquinaria y equipo 6,800; Muebles y enseres 1,200; depreciaciones ?; Tributos por pagar ?; Sueldos por pagar 2,760; Cuentas por pagar comerciales 5,280; Publicidad cobrada por adelantado CP 4,440; Préstamo CP 12,240; Préstamo LP 6,720; Capital 288,000; Reserva legal ?; Reserva facultativa 2,880; Resultados acumulados 22,138; Total patrimonio 361,978; Total pasivo y patrimonio 404,650.',
        warn='<b>Sobre el enunciado:</b> en el examen impreso decía Resultados acumulados 23,398, total patrimonio 363,238 y total pasivo y patrimonio 405,910; se corrigieron a mano a <b>22,138, 361,978 y 404,650</b>. Solo las cifras corregidas cuadran con el activo calculado: usamos esas.',
        sol=paso(1, 'Depreciaciones acumuladas (a)') + '\n' + dep_table(rows) + '\n<p>Meses: edificio, mayo-diciembre 2019 (8) + 5 años × 12 = 68; maquinaria, julio-diciembre 2020 (6) + 4 × 12 = 54; muebles, marzo-diciembre 2021 (10) + 3 × 12 = 46.</p>\n' +
            paso(2, 'Cuentas por cobrar (b)') + f'\n<div class="math">\\[\\az{{\\text{{ANC}}}}={mj(anc)}\\qquad \\az{{\\text{{AC}}}}=404\\,650-{mj(anc)}={mj(acc)}\\]</div>\n<div class="math">\\[\\text{{CxC}}={mj(acc)}-({mj(known_ac)})={mj(cxc)}\\qquad\\text{{y en efecto }}20\\%\\times{mj(cxc)}=14\\,400\\]</div>\n' +
            paso(3, 'Reserva legal y tributos (b)') + f'\n<div class="math">\\[\\mo{{\\text{{RL}}}}=361\\,978-288\\,000-2\\,880-22\\,138={mj(rlg)}\\]</div>\n<div class="math">\\[\\na{{\\text{{Pasivo}}}}=404\\,650-361\\,978={mj(tp)}\\qquad \\na{{\\text{{Tributos}}}}={mj(tp)}-6\\,720-24\\,720={mj(trib)}\\]</div>\n' +
            paso(4, 'Capital de trabajo (c)') + f'\n<div class="math">\\[{mj(acc)}-{mj(pc)}={mj(acc - pc)}\\]</div>\n' + paso(5, 'El ESF completo') + '\n' + esf_list('Faltan Datos S.A.C.', 'al 31 de diciembre de 2024', falt),
        resp=f'a) 24&nbsp;480; 5&nbsp;670; 460. b) Cuentas por cobrar {S(cxc)}; tributos {S(trib)}; reserva legal {S(rlg)}. c) Capital de trabajo {S(acc - pc)}.'))
    # 2025-1 P1
    rows = [('Edificio', 84000, 8400, '24 años', 3150, 262.5, 66, 17325), ('Maquinaria', 4800, 300, '20 % anual', 900, 75, 29, 2175), ('Muebles y enseres', 720, 0, '10 años', 72, 6, 45, 270)]
    ta = 339750
    anc = 121000 + 84000 - 17325 + 4800 - 2175 + 720 - 270
    acc = ta - anc
    kn = 36000 + 21600 + 60000 + 36400 + 1500 + 5500
    est = kn - acc
    prcp = 35560 - (9360 + 3700 + 5600 + 2300 + 4400)
    rlg = 304190 - 240000 - 20990 - 2400
    pc = 35560 - 5600
    f2 = [('Efectivo', 'AC', 36000), ('Inversiones en valores de corto plazo', 'AC', 21600), ('Cuentas por cobrar comerciales', 'AC', 60000), ('Estimación para cuentas de cobranza dudosa', 'AC', -est), ('Mercadería', 'AC', 36400),
          ('Mercadería en tránsito', 'AC', 1500), ('Seguro pagado por adelantado CP', 'AC', 5500), ('Terrenos', 'ANC', 121000), ('Edificios', 'ANC', 84000), ('Depreciación acumulada edificios', 'ANC', -17325),
          ('Maquinaria y equipo', 'ANC', 4800), ('Depreciación acumulada maquinaria y equipo', 'ANC', -2175), ('Muebles y enseres', 'ANC', 720), ('Depreciación acumulada muebles y enseres', 'ANC', -270),
          ('Tributos por pagar', 'PC', 9360), ('Sueldos por pagar', 'PC', 2300), ('Cuentas por pagar comerciales', 'PC', 4400), ('Publicidad cobrada por adelantado corto plazo', 'PC', 3700), ('Préstamo por pagar corto plazo', 'PC', prcp),
          ('Préstamo por pagar largo plazo', 'PNC', 5600), ('Capital social', 'PN', 240000), ('Reserva legal', 'PN', rlg), ('Reserva facultativa', 'PN', 2400), ('Resultados acumulados', 'PN', 20990)]
    out.append('  <h2 class="ex-group" id="grp-esf-g251">Ciclo 2025-1</h2>\n')
    out.append(article('sl', 'sl-esf-4', '4', 'Faltan Datos S.A.C. (2025-1): la estimación, el préstamo y la reserva', 2, '<span class="chip src">PC1 2025-1 · Preg. 1 (5 pts)</span>', teo='t-esf-dep t-esf-armar', goto='sl-esf-3', golabel='Mismo formato que 2025-2 ↑',
        enun='Información de Faltan Datos S.A.C. al 31 de diciembre de 2024. a) Calcule la depreciación acumulada de (i) edificios, (ii) maquinaria y equipo y (iii) muebles y enseres (1 punto cada una). b) Calcule la Estimación de cobranza dudosa, el Préstamo por pagar de corto plazo y la Reserva legal (0.5 cada uno). c) Calcule el capital de trabajo (0.5). Saldos: Tributos por pagar 9,360; Cuentas por cobrar comerciales 60,000; Terrenos 121,000; Publicidad cobrada por adelantado CP 3,700; Seguro pagado por adelantado CP 5,500; Resultados acumulados 20,990; Préstamo por pagar LP 5,600; Sueldos por pagar 2,300; Total pasivo 35,560; Inversiones de corto plazo 21,600; Muebles y enseres 720; Capital social 240,000; Total activo 339,750; Mercadería 36,400; Cuentas por pagar comerciales 4,400; Mercadería en tránsito 1,500; Maquinaria y equipo 4,800; Reserva facultativa 2,400; Edificios 84,000; Efectivo 36,000; Total patrimonio 304,190; faltan las depreciaciones, la estimación, el préstamo CP y la reserva legal. Activos: edificio comprado el 01/07/2019, rescate 10 % del costo, 24 años; maquinaria comprada el 01/08/2022, rescate S/&nbsp;300, 20 % anual; muebles comprados el 01/04/2021, 10 años.',
        sol=paso(1, 'Depreciaciones acumuladas (a)') + '\n' + dep_table(rows) + '\n<p>Meses: edificio, julio-diciembre 2019 (6) + 5 × 12 = 66; maquinaria, agosto-diciembre 2022 (5) + 2 × 12 = 29; muebles, abril-diciembre 2021 (9) + 3 × 12 = 45.</p>\n' +
            paso(2, 'Estimación (b)') + f'\n<div class="math">\\[\\az{{\\text{{AC}}}}=339\\,750-{mj(anc)}={mj(acc)}\\qquad \\text{{Estimación}}={mj(kn)}-{mj(acc)}={mj(est)}\\]</div>\n' +
            paso(3, 'Préstamo CP y reserva legal (b)') + f'\n<div class="math">\\[\\text{{otros pasivos}}=9\\,360+3\\,700+5\\,600+2\\,300+4\\,400=25\\,360\\qquad \\na{{\\text{{Préstamo CP}}}}=35\\,560-25\\,360={mj(prcp)}\\]</div>\n<div class="math">\\[\\mo{{\\text{{RL}}}}=304\\,190-240\\,000-20\\,990-2\\,400={mj(rlg)}\\]</div>\n' +
            paso(4, 'Capital de trabajo (c)') + f'\n<div class="math">\\[{mj(acc)}-{mj(pc)}={mj(acc - pc)}\\]</div>\n' + paso(5, 'El ESF completo') + '\n' + esf_list('Faltan Datos S.A.C.', 'al 31 de diciembre de 2024', f2),
        resp=f'a) 17&nbsp;325; 2&nbsp;175; 270. b) Estimación {S(est)}; préstamo CP {S(prcp)}; reserva legal {S(rlg)}. c) Capital de trabajo {S(acc - pc)}.'))
    # 2025-0 Parte II
    B = r2((15000 - 1500) / 3 / 12 * 9)
    D = 58546 + 43000 + 22000 + 30000 + 5000 - 155546
    E = r2(15000 - B + 15000 - 26408)
    A = 82121 - (40000 + 800 + 3000 + 20000 + 6321)
    C = 90653 - 33000 - 6600
    tsam = [('Efectivo', 'AC', 58546), ('Inversiones en valores corto plazo', 'AC', 43000), ('Cuentas por cobrar comerciales', 'AC', 22000), ('Estimación para incobrables', 'AC', -D), ('Mercadería', 'AC', 30000),
            ('Alquiler contratado por adelantado corto plazo', 'AC', 5000), ('Equipos', 'ANC', 15000), ('Dep. acum. equipos', 'ANC', -B), ('Vehículos', 'ANC', 15000), ('Dep. acum. vehículos', 'ANC', -E),
            ('Impuesto a la renta por pagar', 'PC', 6321), ('Cuentas por pagar comerciales', 'PC', 40000), ('Sueldos por pagar', 'PC', 3000), ('Intereses por pagar corto plazo', 'PC', 800), ('Préstamo bancario corto plazo', 'PC', 20000),
            ('Anticipo de clientes', 'PC', A), ('Préstamo bancario largo plazo', 'PNC', 9180), ('Capital social', 'PN', 33000), ('Reserva legal', 'PN', 6600), ('Resultados acumulados', 'PN', C)]
    out.append('  <h2 class="ex-group" id="grp-esf-g250">Ciclo 2025-0</h2>\n')
    out.append(article('sl', 'sl-esf-5', '5', 'T. Sam: cinco valores que faltan', 2, '<span class="chip src">PC1 2025-0 · Parte II (10 pts)</span>', teo='t-esf-armar t-esf-dep', goto='ex-t-esf-armar', golabel='Ejemplo parecido (T8) →',
        enun='T. Sam S.A. presenta los saldos de estas partidas al 31 de diciembre de 2024 (en soles). Encuentre los valores A, B, C, D y E (2 puntos cada uno). Total de pasivo + patrimonio neto 181,954; Anticipo de clientes <b>A</b>; Total de pasivos corrientes 82,121; Equipos 15,000; Dep. acum. equipos <b>B</b>; Cuentas por pagar comerciales 40,000; Intereses por pagar corto plazo 800; Vehículos 15,000; Resultados acumulados <b>C</b>; Total de patrimonio neto 90,653; Total de activos 181,954; Estimación para incobrables <b>D</b>; Capital social 33,000; Inversiones en valores corto plazo 43,000; Préstamo bancario largo plazo 9,180; Cuentas por cobrar comerciales 22,000; Mercadería 30,000; Alquiler contratado por adelantado corto plazo 5,000; Total de activos corrientes 155,546; Sueldos por pagar 3,000; Total de pasivos no corrientes 9,180; Efectivo 58,546; Reserva legal 6,600; Dep. acum. vehículos <b>E</b>; Total de activos no corrientes 26,408; Préstamo bancario corto plazo 20,000; Impuesto a la renta por pagar 6,321. Para B: los equipos se compraron el 1 de abril de 2024, con valor residual de S/&nbsp;1,500 y vida útil de 3 años.',
        sol=paso(1, 'B: depreciación de los equipos') + f'\n<div class="math">\\[\\frac{{15\\,000-1\\,500}}{{3}}=4\\,500\\text{{ al año}}\\qquad \\frac{{4\\,500}}{{12}}=375\\text{{ al mes}}\\qquad 375\\times9={mj(B)}\\]</div>\n<p>Abril a diciembre son 9 meses.</p>\n' +
            paso(2, 'D: del total de activos corrientes') + f'\n<div class="math">\\[58\\,546+43\\,000+22\\,000+30\\,000+5\\,000=158\\,546\\qquad D=158\\,546-155\\,546={mj(D)}\\]</div>\n' +
            paso(3, 'E: del total de activos no corrientes') + f'\n<div class="math">\\[15\\,000-{mj(B)}+15\\,000-E=26\\,408\\qquad E={mj(E)}\\]</div>\n<p>E sale de la igualdad, no de una fórmula de depreciación: el enunciado no da datos del vehículo.</p>\n' +
            paso(4, 'A: del total de pasivos corrientes') + f'\n<div class="math">\\[40\\,000+800+3\\,000+20\\,000+6\\,321=70\\,121\\qquad A=82\\,121-70\\,121={mj(A)}\\]</div>\n' +
            paso(5, 'C: del total de patrimonio') + f'\n<div class="math">\\[C=90\\,653-33\\,000-6\\,600={mj(C)}\\]</div>\n' +
            paso(6, 'Comprobar con el ESF completo') + '\n' + esf_list('T. Sam S.A.', 'al 31 de diciembre de 2024', tsam),
        resp=f'A = {S(A)}; B = {S(B)}; C = {S(C)}; D = {S(D)}; E = {S(E)}.'))
    # 2024-2 P1
    rows = [('Edificio', 70000, 7600, '20 años', 3120, 260, 65, 16900), ('Maquinaria', 4000, 400, '20 % anual', 720, 60, 27, 1620), ('Muebles y enseres', 600, 0, '10 años', 60, 5, 44, 220)]
    anc = 100840 + 70000 - 16900 + 4000 - 1620 + 600 - 220
    acc = 281000 - anc
    mer = acc - (30000 + 18000 + 50000 - 10000 + 1300 + 4600)
    pn = 200000 + 34000 + 2000 + 14000
    tp = 281000 - pn
    trib = tp - (3160 + 8560 + 4700 + 1960 + 1100 + 3720)
    pc = tp - 4700
    fr = [('Efectivo', 'AC', 30000), ('Inversiones en valores de corto plazo', 'AC', 18000), ('Cuentas por cobrar comerciales', 'AC', 50000), ('Estimación para cuentas de cobranza dudosa', 'AC', -10000), ('Mercadería', 'AC', mer),
          ('Mercadería en tránsito', 'AC', 1300), ('Seguros pagados por adelantado CP', 'AC', 4600), ('Terrenos', 'ANC', 100840), ('Edificios', 'ANC', 70000), ('Depreciación acumulada edificios', 'ANC', -16900),
          ('Maquinaria y equipo', 'ANC', 4000), ('Depreciación acumulada maquinaria y equipo', 'ANC', -1620), ('Muebles y enseres', 'ANC', 600), ('Depreciación acumulada muebles y enseres', 'ANC', -220),
          ('Tributos por pagar', 'PC', trib), ('Sueldos por pagar', 'PC', 1960), ('Cuentas por pagar comerciales', 'PC', 3720), ('Publicidad cobrada por adelantado corto plazo', 'PC', 3160), ('Otras cuentas por pagar corto plazo', 'PC', 1100),
          ('Préstamo por pagar corto plazo', 'PC', 8560), ('Préstamo por pagar largo plazo', 'PNC', 4700), ('Capital social', 'PN', 200000), ('Reserva legal', 'PN', 34000), ('Reserva facultativa', 'PN', 2000), ('Resultados acumulados', 'PN', 14000)]
    out.append('  <h2 class="ex-group" id="grp-esf-g242">Ciclo 2024-2</h2>\n')
    out.append(article('sl', 'sl-esf-6', '6', 'Freundschaft: depreciaciones, mercadería y tributos', 2, '<span class="chip src">PC1 2024-2 · Preg. 1 (5 pts)</span>', teo='t-esf-dep t-esf-armar', goto='sl-esf-3', golabel='Mismo formato que 2025-2 ↑',
        enun='Información de Freundschaft S.A.C. al 31 de diciembre de 2023. a) Calcule la depreciación acumulada de (i) edificios, (ii) maquinaria y equipo y (iii) muebles y enseres (3 puntos). b) Calcule el activo corriente menos el pasivo corriente (1 punto). c) Calcule el saldo de Mercadería (0.5) y de Tributos por pagar (0.5). Activos fijos: edificio comprado el 01/08/2018 por 70,000, vida útil 20 años, rescate S/&nbsp;7,600; maquinaria comprada el 01/10/2021 por 4,000, 20 % anual, rescate S/&nbsp;400; muebles comprados el 01/05/2020 por 600, vida útil 10 años. Saldos: Tributos por pagar ?; Cuentas por cobrar comerciales 50,000; Terrenos 100,840; Publicidad cobrada por adelantado CP 3,160; Seguros pagados por adelantado CP 4,600; Resultados acumulados 14,000; Préstamo por pagar CP 8,560; Préstamo por pagar LP 4,700; Sueldos por pagar 1,960; Otras cuentas por pagar CP 1,100; Inversiones en valores de CP 18,000; Muebles y enseres 600; Capital social 200,000; Total activo 281,000; Mercadería ?; Reserva legal 34,000; Cuentas por pagar comerciales 3,720; Mercadería en tránsito 1,300; Maquinaria y equipo 4,000; Reserva facultativa 2,000; Estimación de cobranza dudosa 10,000; Edificios 70,000; Efectivo 30,000; las tres depreciaciones acumuladas ?.',
        sol=paso(1, 'Depreciaciones acumuladas (a)') + '\n' + dep_table(rows) + '\n<p>Meses: edificio, agosto-diciembre 2018 (5) + 5 × 12 = 65; maquinaria, octubre-diciembre 2021 (3) + 2 × 12 = 27; muebles, mayo-diciembre 2020 (8) + 3 × 12 = 44.</p>\n' +
            paso(2, 'Mercadería (c)') + f'\n<div class="math">\\[\\az{{\\text{{ANC}}}}={mj(anc)}\\qquad \\az{{\\text{{AC}}}}=281\\,000-{mj(anc)}={mj(acc)}\\]</div>\n<div class="math">\\[\\text{{Mercadería}}={mj(acc)}-93\\,900={mj(mer)}\\]</div>\n<p>93&nbsp;900 son los demás activos corrientes: 30&nbsp;000 + 18&nbsp;000 + 50&nbsp;000 − 10&nbsp;000 + 1&nbsp;300 + 4&nbsp;600.</p>\n' +
            paso(3, 'Tributos por pagar (c)') + f'\n<div class="math">\\[\\mo{{\\text{{PN}}}}={mj(pn)}\\qquad \\na{{\\text{{Pasivo}}}}=281\\,000-{mj(pn)}={mj(tp)}\\qquad \\na{{\\text{{Tributos}}}}={mj(tp)}-23\\,200={mj(trib)}\\]</div>\n' +
            paso(4, 'AC − PC (b)') + f'\n<div class="math">\\[{mj(acc)}-{mj(pc)}={mj(acc - pc)}\\]</div>\n' + paso(5, 'El ESF completo') + '\n' + esf_list('Freundschaft S.A.C.', 'al 31 de diciembre de 2023', fr),
        resp=f'a) 16&nbsp;900; 1&nbsp;620; 220. b) {S(acc - pc)}. c) Mercadería {S(mer)}; tributos por pagar {S(trib)}.'))
    # 2024-1 P1
    e_m = (35000 - 3000) / 30 / 12
    da1 = [r2(e_m * 63), 25 * 26, 2.5 * 45]
    da2 = [r2(e_m * 66), 25 * 29, 2.5 * 48]
    rows1 = [('Edificio', 35000, 3000, '30 años', r2(32000 / 30), r2(e_m), 63, da1[0]), ('Maquinaria', 2000, 500, '20 % anual', 300, 25, 26, da1[1]), ('Muebles y enseres', 300, 0, '10 años', 30, 2.5, 45, da1[2])]
    rows2 = [('Edificio', 35000, 3000, '30 años', r2(32000 / 30), r2(e_m), 66, da2[0]), ('Maquinaria', 2000, 500, '20 % anual', 300, 25, 29, da2[1]), ('Muebles y enseres', 300, 0, '10 años', 30, 2.5, 48, da2[2])]
    rol_ac = 15000 + 9000 + 25000 - 5000 + 15200 + 700 + 2300
    rol_pc = 3900 + 980 + 1860 + 1580 + 550 + 4280
    anc = 50000 + 35000 - da1[0] + 2000 - da1[1] + 300 - da1[2]
    ra_ok = r2(rol_ac + anc - rol_pc - 1910 - 300 - 100000 - 20000 - 1000)
    rol = [('Efectivo', 'AC', 15000), ('Inversiones en valores de corto plazo', 'AC', 9000), ('Cuentas por cobrar comerciales', 'AC', 25000), ('Estimación para cuentas de cobranza dudosa', 'AC', -5000), ('Mercadería', 'AC', 15200),
           ('Mercadería en tránsito', 'AC', 700), ('Seguros pagados por adelantado', 'AC', 2300), ('Terrenos', 'ANC', 50000), ('Edificios', 'ANC', 35000), ('Depreciación acumulada edificios', 'ANC', -da1[0]),
           ('Maquinaria y equipo', 'ANC', 2000), ('Depreciación acumulada maquinaria y equipo', 'ANC', -da1[1]), ('Muebles y enseres', 'ANC', 300), ('Depreciación acumulada muebles y enseres', 'ANC', -da1[2]),
           ('Tributos por pagar', 'PC', 3900), ('Sueldos por pagar', 'PC', 980), ('Cuentas por pagar comerciales', 'PC', 1860), ('Publicidad cobrada por adelantado', 'PC', 1580), ('Otras cuentas por pagar corto plazo', 'PC', 550),
           ('Préstamo por pagar corto plazo', 'PC', 4280), ('Préstamo por pagar largo plazo', 'PNC', 1910), ('Otras cuentas por pagar largo plazo', 'PNC', 300), ('Capital social', 'PN', 100000), ('Reserva legal', 'PN', 20000), ('Reserva facultativa', 'PN', 1000), ('Resultados acumulados', 'PN', ra_ok)]
    out.append('  <h2 class="ex-group" id="grp-esf-g241">Ciclo 2024-1</h2>\n')
    out.append(article('sl', 'sl-esf-7', '7', 'Rolex: depreciación a dos fechas, disponible y realizable', 2, '<span class="chip src">PC1 2024-1 · Preg. 1 (5 pts)</span>', teo='t-esf-dep t-esf-act t-esf-armar', goto='sl-esf-6', golabel='Mismo formato que 2024-2 ↑',
        enun='Información de Rolex S.A.C. al 31 de diciembre de 2023. a) Calcule la depreciación acumulada del edificio, la maquinaria y los muebles y enseres al 31 de diciembre de 2023 y al 31 de marzo de 2024; redondee a 2 decimales (3 puntos). b) Calcule el activo corriente menos el pasivo corriente (1 punto). c) Calcule el activo disponible más el activo realizable (1 punto). Activos fijos: edificio comprado el 01/10/2018 por 35,000, vida útil 30 años, rescate 3,000; maquinaria comprada el 01/11/2021 por 2,000, 20 % anual, rescate 500; muebles comprados el 01/04/2020 por 300, vida útil 10 años. Saldos: Tributos por pagar 3,900; Cuentas por cobrar comerciales 25,000; Terrenos 50,000; Publicidad cobrada por adelantado 1,580; Seguros pagados por adelantado 2,300; Resultados acumulados 6,795; Préstamo por pagar corto plazo 4,280; Préstamo por pagar largo plazo 1,910; Sueldos por pagar 980; Otras cuentas por pagar corto plazo 550; Inversiones en valores de corto plazo 9,000; Muebles y enseres 300; Capital social 100,000; Otras cuentas por pagar largo plazo 300; Mercadería 15,200; Reserva legal 20,000; Cuentas por pagar comerciales 1,860; Mercadería en tránsito 700; Maquinaria y equipo 2,000; Reserva facultativa 1,000; Estimación de cobranza dudosa 5,000; Edificios 35,000; Efectivo 15,000; las tres depreciaciones acumuladas ?.',
        warn=f'<b>Errata del enunciado:</b> dice Resultados acumulados 6,795, pero con las depreciaciones calculadas el ESF solo cuadra con <b>{nf(ra_ok)}</b>, que es la cifra que usa el solucionario. No afecta a lo que se pregunta.',
        sol=paso(1, 'Depreciación al 31/12/2023 (a)') + '\n' + dep_table(rows1) + '\n<p>Meses: edificio, octubre-diciembre 2018 (3) + 5 × 12 = 63; maquinaria, noviembre-diciembre 2021 (2) + 2 × 12 = 26; muebles, abril-diciembre 2020 (9) + 3 × 12 = 45. El solucionario usa el gasto mensual sin redondear para el edificio: \\(1\\,066.67\\div12\\times63=5\\,600\\).</p>\n' +
            paso(2, 'Depreciación al 31/03/2024 (a)') + '\n' + dep_table(rows2) + '\n<p>Tres meses más para cada activo.</p>\n' +
            paso(3, 'AC − PC (b)') + f'\n<div class="math">\\[\\az{{\\text{{AC}}}}={mj(rol_ac)}\\qquad \\na{{\\text{{PC}}}}={mj(rol_pc)}\\qquad \\text{{AC}}-\\text{{PC}}={mj(rol_ac - rol_pc)}\\]</div>\n' +
            paso(4, 'Disponible + realizable (c)') + '\n<div class="math">\\[\\text{Disponible}=15\\,000+9\\,000=24\\,000\\qquad \\text{Realizable}=15\\,200+700=15\\,900\\qquad 24\\,000+15\\,900=39\\,900\\]</div>\n<p>Disponible: efectivo e inversiones de corto plazo. Realizable: mercadería y mercadería en tránsito. Las cuentas por cobrar son <b>exigible</b> y no entran.</p>\n' +
            paso(5, 'El ESF completo') + '\n' + esf_list('Rolex S.A.C.', 'al 31 de diciembre de 2023', rol),
        resp=f'a) Al 31/12/2023: {nf(da1[0])}; {nf(da1[1])}; {nf(da1[2])}. Al 31/03/2024: {nf(da2[0])}; {nf(da2[1])}; {nf(da2[2])}. b) {S(rol_ac - rol_pc)}. c) S/&nbsp;39&nbsp;900.'))
    # 2024-0 P2 y P3-P4
    star = [('Efectivo', 'AC', 49760), ('Inversiones en valores de corto plazo', 'AC', 14400), ('Cuentas por cobrar comerciales', 'AC', 60609), ('Cuentas por cobrar diversas', 'AC', 30279), ('Mercadería', 'AC', 36321),
            ('Alquileres pagados por adelantado', 'AC', 24000), ('Inversiones en valores de largo plazo', 'ANC', 100000), ('Inmuebles, maquinaria y equipo', 'ANC', 299520), ('Depreciación acumulada de IME', 'ANC', -29952),
            ('Intangibles', 'ANC', 81000), ('Amortización acumulada de intangibles', 'ANC', -63950), ('Alquileres pagados por adelantado de largo plazo', 'ANC', 8000),
            ('Tributos por pagar', 'PC', 36618), ('Sueldos por pagar', 'PC', 14928), ('Cuentas por pagar comerciales', 'PC', 104880), ('Cuentas por pagar diversas', 'PC', 99561), ('Porción corriente de la deuda a largo plazo', 'PC', 18000),
            ('Deuda a largo plazo', 'PNC', 72000), ('Capital social', 'PN', 204000), ('Reserva legal', 'PN', 17751), ('Resultados acumulados', 'PN', 42249)]
    out.append('  <h2 class="ex-group" id="grp-esf-g240">Ciclo 2024-0</h2>\n')
    out.append(article('sl', 'sl-esf-8', '8', 'Star 27: dos cuentas que hay que partir', 1, '<span class="chip src">PC1 2024-0 · Preg. 2 (6 pts)</span>', teo='t-esf-pas t-esf-adel t-esf-armar', goto='esf3', golabel='Parecido al ejercicio 3 →',
        enun='Star 27 S.A. presenta estas cuentas al 31 de diciembre de 2023 (en soles). Emita el ESF. Alquileres pagados por adelantado 32,000 (incluye S/&nbsp;8,000 de largo plazo); Amortización acumulada de intangibles 63,950; Capital social 204,000; Cuentas por cobrar comerciales 60,609; Cuentas por cobrar diversas 30,279; Cuentas por pagar comerciales 104,880; Cuentas por pagar diversas 99,561; Depreciación acumulada de inmuebles, maquinaria y equipo 29,952; Efectivo 49,760; Inmuebles, maquinaria y equipo 299,520; Intangibles 81,000; Inversiones en valores de corto plazo 14,400; Inversiones en valores de largo plazo 100,000; Mercadería 36,321; Deuda a largo plazo total 90,000 (incluye S/&nbsp;18,000 a pagarse en los próximos 12 meses); Reserva legal 17,751; Sueldos por pagar 14,928; Tributos por pagar 36,618; Resultados acumulados 42,249.',
        sol=paso(1, 'Partir las dos cuentas') + '\n<ul><li>Alquileres: 32&nbsp;000 = <span class="c-act">24&nbsp;000 corriente</span> + <span class="c-act">8&nbsp;000 no corriente</span>.</li><li>Deuda: 90&nbsp;000 = <span class="c-pas">18&nbsp;000 porción corriente</span> (pasivo corriente) + <span class="c-pas">72&nbsp;000 no corriente</span>.</li></ul>\n' +
            paso(2, 'El ESF') + '\n' + esf_list('Star 27 S.A.', 'al 31 de diciembre de 2023', star, hl=('Alquileres pagados por adelantado', 'Alquileres pagados por adelantado de largo plazo', 'Porción corriente de la deuda a largo plazo', 'Deuda a largo plazo')),
        resp=f'Total activo = total pasivo + patrimonio = {S(esf_html.last["ta"])}; activo corriente {S(esf_html.last["AC"])}; pasivo corriente {S(esf_html.last["PC"])}.'))
    out.append(article('sl', 'sl-esf-9', '9', 'Depreciación, amortización y devengado en cuatro casos', 2, '<span class="chip src">PC1 2024-0 · Preg. 3 y 4 (4 pts)</span>', teo='t-esf-dep t-esf-adel', goto='ex-t-esf-dep', golabel='Ejemplo parecido (T5) →',
        enun='<b>Pregunta 3.</b> Calcule la depreciación (o amortización) anual de 2023 y la acumulada al 31/12/2023: (1) vehículo adquirido el 12 de marzo de 2020 por S/&nbsp;130,000, vida útil 5 años, valor de rescate S/&nbsp;10,000; (2) derecho de marca contratado el 1 de octubre de 2018 por S/&nbsp;600,000, vigencia 10 años. <b>Pregunta 4.</b> Con el principio del devengado, determine ingresos, cobros, gastos y pagos: (1) el 1 de enero de 2023 ABC S.A. alquila un local por S/&nbsp;36,000 por 18 meses, comenzando el 1 de marzo; ¿qué presenta al 30 de abril de 2023? (2) Al 30 de noviembre de 2023 una avícola mantiene ventas diferidas de pavos por S/&nbsp;1,560,000, que entregará en la segunda quincena de diciembre; ¿qué presenta al 30 de noviembre?',
        warn='<b>Sobre el solucionario:</b> el vehículo se compró el 12 de marzo y el solucionario cuenta marzo completo (46 meses). Es el patrón de los solucionarios: una compra hasta el día 15 cuenta ese mes. Si empiezas en abril (45 meses, 90&nbsp;000), escribe el criterio.',
        sol=paso(1, 'Vehículo') + '\n<div class="math">\\[\\frac{130\\,000-10\\,000}{5}=24\\,000\\text{ al año}\\qquad 2\\,000\\text{ al mes}\\qquad \\text{meses: }10+3\\times12=46\\qquad 2\\,000\\times46=92\\,000\\]</div>\n' +
            paso(2, 'Derecho de marca') + '\n<div class="math">\\[\\frac{600\\,000}{10}=60\\,000\\text{ al año}\\qquad 5\\,000\\text{ al mes}\\qquad \\text{meses: }3+5\\times12=63\\qquad 5\\,000\\times63=315\\,000\\]</div>\n' +
            paso(3, 'Alquiler (devengado)') + '\n<p>Se pagó todo el 1 de enero: <b>pago 36&nbsp;000</b>. El gasto es lo consumido hasta el 30/04: marzo y abril, \\(2\\times36\\,000\\div18=\\ma{4\\,000}\\). El resto (32&nbsp;000) sigue como alquiler pagado por adelantado.</p>\n' +
            paso(4, 'Ventas diferidas') + '\n<p>Al 30/11 el dinero ya se cobró (<b>cobro 1&nbsp;560&nbsp;000</b>), pero los pavos se entregan en diciembre: todavía <b>no hay ingreso</b>. Es un pasivo (anticipo de clientes / ventas diferidas).</p>',
        resp='Vehículo: 24&nbsp;000 al año y 92&nbsp;000 acumulada. Marca: 60&nbsp;000 al año y 315&nbsp;000 acumulada. Alquiler: gasto 4&nbsp;000 y pago 36&nbsp;000. Avícola: cobro 1&nbsp;560&nbsp;000 e ingreso 0.'))
    # 2023-2 P1 y P2
    m_maq = r2(80000 * 0.20 / 12)
    rows = [('Edificio', 465000, 105000, '30 años', 12000, 1000, 37, 37000), ('Maquinaria', 94000, 14000, '20 % anual', 16000, m_maq, 45, 60000)]
    out.append('  <h2 class="ex-group" id="grp-esf-g232">Ciclo 2023-2</h2>\n')
    out.append(article('sl', 'sl-esf-10', '10', 'Usted puede aprobar: depreciación al 31 de julio', 1, '<span class="chip src">PC1 2023-2 · Preg. 1 (5 pts)</span>', teo='t-esf-dep', goto='ex-t-esf-dep', golabel='Ejemplo parecido (T5) →',
        enun='Determine la depreciación acumulada de los activos al 31 de julio de 2023. Terreno comprado el 17/03/2016 por S/&nbsp;250,000. Edificio comprado el 16/06/2020 por S/&nbsp;465,000, vida útil 30 años, valor de rescate S/&nbsp;105,000. Maquinaria comprada el 01/11/2019 por S/&nbsp;94,000, tasa 20 %, valor de rescate S/&nbsp;14,000. Deje expresado el cálculo de cada caso.',
        warn='<b>Ojo con el criterio de meses:</b> aquí el edificio se compró el 16 de junio y el solucionario empieza a depreciarlo en <b>julio</b> (6 meses en 2020). En la PC1 2024-0 una compra del 12 de marzo se contó desde marzo. El patrón: hasta el día 15, el mes cuenta; después del 15, se empieza el mes siguiente. Escribe siempre qué meses cuentas.',
        sol=paso(1, 'Terreno') + '\n<p>No se deprecia: no tiene depreciación acumulada.</p>\n' + paso(2, 'Edificio y maquinaria') + '\n' + dep_table(rows) +
            '\n<p>Meses del edificio: julio-diciembre 2020 (6) + 2021 y 2022 (24) + enero-julio 2023 (7) = 37. Maquinaria: noviembre-diciembre 2019 (2) + 2020 a 2022 (36) + enero-julio 2023 (7) = 45; \\(16\\,000\\div12\\times45=60\\,000\\).</p>',
        resp='Terreno: no se deprecia. Edificio: 37&nbsp;000. Maquinaria: 60&nbsp;000.'))
    conf = [('Efectivo y equivalentes de efectivo', 'AC', 18500), ('Inversiones en valores de corto plazo', 'AC', 2600), ('Cuentas por cobrar comerciales', 'AC', 9000), ('Estimación para cuentas de cobranza dudosa', 'AC', -3000),
            ('Mercadería', 'AC', 50000), ('Mercadería en tránsito', 'AC', 2500), ('Alquileres pagados por adelantado corto plazo', 'AC', 6500), ('Terrenos', 'ANC', 48000), ('Vehículos', 'ANC', 10000), ('Depreciación acumulada de vehículos', 'ANC', -3500),
            ('Muebles y enseres', 'ANC', 6800), ('Depreciación acumulada de muebles y enseres', 'ANC', -2000), ('Intangibles', 'ANC', 16500), ('Amortización acumulada de intangibles', 'ANC', -6500),
            ('Tributos por pagar', 'PC', 4500), ('Sueldos por pagar', 'PC', 15000), ('Cuentas por pagar comerciales', 'PC', 36000), ('Otras cuentas por pagar', 'PC', 12000), ('Dividendos por pagar', 'PC', 1580), ('Préstamo por pagar corto plazo', 'PC', 6320),
            ('Préstamo por pagar largo plazo', 'PNC', 4000), ('Capital social', 'PN', 40000), ('Resultados acumulados', 'PN', 36000)]
    out.append(article('sl', 'sl-esf-11', '11', 'Confesiones: clasificar 23 cuentas', 1, '<span class="chip src">PC1 2023-2 · Preg. 2 (3.5 pts)</span>', teo='t-esf-act t-esf-pas', goto='esf1', golabel='Parecido al ejercicio 1 →',
        enun='Clasifique cada partida en activo corriente (AC), activo no corriente (ANC), pasivo corriente (PC), pasivo no corriente (PNC) o patrimonio neto (PN): ' + lista_enun(conf) + ' (En el examen solo se pedía la clasificación; el ESF sirve para comprobar.)',
        sol=paso(1, 'Clasificar') + '\n' + classify_table(conf) + '\n<p>Los dividendos por pagar son una deuda con los accionistas: pasivo corriente, no patrimonio.</p>\n' + paso(2, 'Comprobar con el ESF') + '\n' + esf_list('Confesiones S.A.', 'al cierre', conf),
        resp=f'AC {S(esf_html.last["AC"])}; ANC {S(esf_html.last["ANC"])}; PC {S(esf_html.last["PC"])}; PNC {S(esf_html.last["PNC"])}; total activo = pasivo + patrimonio = {S(esf_html.last["ta"])}.'))
    return out


JUMP_EJ = [('esf1', ''), ('esf2', ''), ('esf3', ''), ('esf4', ''), ('esf5', ''), ('esf6', ''), ('esf7', ''), ('esf8', 'warnc'), ('esf9', 'warnc'), ('esf10', '')]
ERRORES = [('2', 'Operación 5: «se solicitó» un préstamo; ESF inicial con 100,583.33', 'No es error, es la trampa: un préstamo solicitado no se registra (por eso hay sobregiro). El ESF inicial cuadra a ±1 sol por el redondeo.'),
           ('4', 'Encabezado «al 31-12-2023»', 'Los datos son al 31/12/2024.'),
           ('5', 'Encabezado «2023»; acumuladas sin signo en la lista', 'Los datos son de 2024; las acumuladas y la estimación restan.'),
           ('6', 'ESF fechado «2018»; hoja auxiliar con capital 310,000 y reserva 55,000', 'Es 2022; los saldos iniciales son capital 315,000 y reserva 50,000.'),
           ('7', 'Pide el ESF «al 30 de marzo»', 'Los datos y la solución son al 31 de marzo. Diferencia de un centavo por redondeo.'),
           ('8', 'No hay solucionario', 'La solución es nuestra.'),
           ('9', 'Fecha «0/12»; «cobraron por el transporte»; no hay solucionario', 'Es el 01/12; la empresa pagó el transporte. La solución es nuestra.'),
           ('10', 'Operaciones del 01/06 y del 01/05 en desorden; «póliza de S/ 2,000 0000»', 'Erratas de texto sin efecto. El solucionario está bien.')]
