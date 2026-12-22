"""Tema 1 · Ecuación contable (abreviatura ec)."""
from lib import *

T = 'ecuacion'


# =================================================================== TEORÍA
def teoria():
    h = ''
    h += theory_box('t-ec-conta', 't-az', '1. ¿Qué es la contabilidad?',
        '    <p>En el curso se define como <b>el proceso de registrar, clasificar, resumir, interpretar y comunicar información financiera y no financiera de una entidad en reportes orientados a tomar decisiones</b>. Por eso se dice que es «el lenguaje de las empresas»: convierte lo que pasa en el negocio (compras, ventas, préstamos, pagos) en cifras que cualquiera puede leer.</p>\n'
        '    <p><b>¿Para qué sirve?</b> Para decidir (¿a qué precio vender?, ¿producir A o B?, ¿necesitamos un préstamo?), para cumplir con la ley y con los impuestos, para dar confianza a los inversionistas y para evaluar el desempeño.</p>\n'
        '    ' + table(['Usuarios internos', 'Usuarios externos'], [['La gerencia', 'El gobierno (SUNAT)'], ['Los accionistas', 'Los inversionistas'], ['Los trabajadores', 'Las entidades financieras (bancos)']], sticky=False) + '\n'
        '    <p>La contabilidad empresarial se divide en dos:</p>\n'
        '    ' + table(['', 'Contabilidad financiera', 'Contabilidad gerencial'], [
            ['Mira hacia', 'el pasado: cifras reales', 'el futuro: presupuestos'],
            ['¿Es obligatoria?', 'Sí, y sigue normas (NIIF y NIC)', 'No: se usa si el beneficio supera el costo'],
            ['Periodicidad', 'Mensual, trimestral y anual', 'Variada'],
            ['Para quién', 'Usuarios externos', 'Usuarios internos']], sticky=True),
        plan=['En el material del curso los <b>accionistas</b> están entre los usuarios <b>internos</b> (son dueños), y los <b>inversionistas</b> (los que evalúan comprar acciones) entre los externos.',
              'Financiera = obligatoria, pasado, NIIF, para afuera. Gerencial = opcional, futuro, presupuestos, para adentro. Es una pregunta típica de verdadero o falso.',
              'Todo esto se apoya en los <b>principios de contabilidad generalmente aceptados (PCGA)</b>. Dos que se usan desde la primera semana: <b>ente</b> (las cuentas de la empresa no se mezclan con las de los dueños) y <b>devengado</b> (los ingresos y gastos se registran cuando ocurren, no cuando se cobran o se pagan).'],
        ex='ex-t-ec-conta')

    h += theory_box('t-ec-elem', 't-mo', '2. Los elementos y sus cuentas',
        '    <p>Toda cuenta pertenece a uno de cinco elementos. Las definiciones del curso:</p>\n'
        '    <ul><li><b class="c-act">Activo</b>: bienes y derechos de la empresa; un recurso que controla y que le dará beneficios en el futuro.</li>'
        '<li><b class="c-pas">Pasivo</b>: deudas con terceros; obligaciones presentes que vienen de hechos pasados.</li>'
        '<li><b class="c-pn">Patrimonio</b>: «deudas» con los propietarios; lo que queda de los activos después de restar los pasivos.</li>'
        '<li><b class="c-ing">Ingresos</b>: beneficios recibidos por ventas u otros; <b>aumentan</b> el patrimonio.</li>'
        '<li><b class="c-gas">Gastos</b>: recursos usados para generar ingresos; <b>disminuyen</b> el patrimonio.</li></ul>\n'
        '    ' + table([('Activo', 'c-act'), ('Pasivo', 'c-pas'), ('Patrimonio', 'c-pn'), ('Ingresos', 'c-ing'), ('Gastos', 'c-gas')], [[
            'Efectivo · Inversiones de corto plazo · Cuentas por cobrar comerciales · Cuentas por cobrar al personal · Entregas a rendir cuentas · Anticipo a proveedores · Mercadería · Mercadería en tránsito · Suministros · Terrenos · Inmuebles · Maquinaria · Vehículos · Muebles y enseres · Patentes · Marcas · Pagados por adelantado (publicidad, alquiler, seguro) · <i>Depreciación acumulada y Estimación de cobranza dudosa (activos negativos)</i>',
            'Sobregiro bancario · Tributos por pagar · Sueldos por pagar · Cuentas por pagar comerciales · Anticipo de clientes · Préstamos por pagar · Intereses por pagar · Dividendos por pagar · Bonos por pagar · Cobrados por adelantado (alquileres, intereses, ventas)',
            'Capital social · Reserva legal · Reservas estatutaria, contractual y facultativa · Resultados acumulados',
            'Ventas netas · Prestación de servicios · Ingresos financieros · Otros ingresos',
            'Sueldos · Publicidad · Alquileres · Seguros · Luz, agua y teléfono · Asesoría legal · Depreciación · Amortización · Gastos financieros · Otros gastos']], sticky=True),
        steps=['¿La empresa lo <b>tiene</b> o se lo <b>deben</b>? → activo.',
               '¿La empresa lo <b>debe</b> a un tercero (dinero, mercadería o un servicio)? → pasivo.',
               '¿Es aporte de los dueños o ganancia que se quedó en la empresa? → patrimonio.',
               '¿Es algo que pasó <b>en el periodo</b> y cambia la ganancia? → ingreso (la sube) o gasto (la baja).'],
        plan=['«<b>por cobrar</b>» = activo; «<b>por pagar</b>» = pasivo. Sueldos <i>por pagar</i> es pasivo, pero Sueldos (o Sueldos y salarios) es gasto.',
              '<b>Depreciación acumulada</b> es un activo negativo (acompaña al activo fijo y le resta); <b>Depreciación de vehículos</b> (sin «acumulada») es el gasto del periodo. Lo mismo con Amortización acumulada / Amortización de marca.',
              '«<b>Pagado por adelantado</b>» es activo: la empresa ya pagó y tiene derecho a recibir el servicio. «<b>Cobrado por adelantado</b>» y <b>Anticipo de clientes</b> son pasivo: la empresa ya cobró y todavía debe entregar.',
              '<b>Anticipo a proveedores</b> es activo (el proveedor nos debe la mercadería). <b>Alquileres</b>, a secas, es gasto; <b>Ventas</b> es ingreso.',
              'Más adelante, en los asientos, cada cuenta llevará su elemento: Act, Act−, Pas, Pn, Ing, Gas y CCV (costo de ventas). Omitirlo bajaba puntaje en 2026-1: acostúmbrate desde ahora a nombrar el elemento.'],
        ex='ex-t-ec-elem')

    h += theory_box('t-ec-pd', 't-na', '3. La partida doble',
        '    <p>La contabilidad usa el sistema de <b>partida doble</b>: <b>toda operación afecta por lo menos a dos cuentas</b>. Nada aparece ni desaparece: si algo sube, otra cosa sube o baja en la misma cantidad.</p>\n'
        '    <p>Ejemplo: comprar mercadería por S/&nbsp;5&nbsp;000 al contado. Sube <span class="c-act">Mercadería</span> (+5&nbsp;000) y baja <span class="c-act">Efectivo</span> (−5&nbsp;000). Si fuera al crédito, sube <span class="c-act">Mercadería</span> y sube <span class="c-pas">Cuentas por pagar comerciales</span>.</p>',
        plan=['Si en una transacción solo cambiaste una cuenta, te falta la otra.',
              'El «origen» y el «destino» del dinero se ven juntos: el préstamo trae efectivo (activo) y crea la deuda (pasivo).',
              'Una transacción puede tocar tres o más cuentas: una compra 60 % al contado y 40 % al crédito mueve Mercadería, Efectivo y Cuentas por pagar.'],
        ex='ex-t-ec-pd')

    h += theory_box('t-ec-ecu', 't-az', '4. La ecuación contable',
        '    <div class="math">\\[\\az{\\text{Activo}}=\\na{\\text{Pasivo}}+\\mo{\\text{Patrimonio}}\\]</div>\n'
        '    <p>Lo que la empresa <b>tiene</b> (activo) se financió con dinero de <b>terceros</b> (pasivo) o de los <b>dueños</b> (patrimonio). El ejemplo de clase: un auto de US$&nbsp;30&nbsp;000 comprado con un préstamo de US$&nbsp;5&nbsp;000 y un capital de US$&nbsp;25&nbsp;000.</p>\n'
        '    <p>Como los ingresos y los gastos cambian el patrimonio, la ecuación también se escribe «ampliada»:</p>\n'
        '    <div class="math">\\[\\az{A}=\\na{P}+\\mo{\\text{Capital}}§+\\mo{\\text{Resultados acumulados}}§+\\ve{\\text{Ingresos}}-\\ma{\\text{Gastos}}\\]</div>\n'
        '    ' + table(['Tipo de transacción', 'Efecto', 'Ejemplo'], [
            ['Entra un activo y nace una deuda', '<span class="c-act">A ↑</span> <span class="c-pas">P ↑</span>', 'Compra al crédito, préstamo recibido'],
            ['Entra un activo por los dueños o por una venta', '<span class="c-act">A ↑</span> <span class="c-pn">PN ↑</span>', 'Aporte de capital, venta (ingreso)'],
            ['Un activo se cambia por otro', '<span class="c-act">A ↑ A ↓</span> (el total no cambia)', 'Compra al contado, cobro a un cliente'],
            ['Sale un activo para pagar una deuda', '<span class="c-act">A ↓</span> <span class="c-pas">P ↓</span>', 'Pago a proveedores, pago de préstamo'],
            ['Sale un activo por un gasto', '<span class="c-act">A ↓</span> <span class="c-pn">PN ↓</span>', 'Pago de sueldos, costo de la mercadería vendida'],
            ['Gasto que se debe', '<span class="c-pas">P ↑</span> <span class="c-pn">PN ↓</span>', 'Recibo de agua pendiente de pago'],
            ['Se cumple con lo que se cobró antes', '<span class="c-pas">P ↓</span> <span class="c-pn">PN ↑</span>', 'Se entrega la mercadería a un cliente que dio un anticipo']], sticky=True),
        plan=['La ecuación se cumple <b>después de cada transacción</b>. Si al sumar no cuadra, hay un error en alguna fila.',
              'Comprar un activo <b>no</b> es gasto; pagar una deuda <b>no</b> es gasto; cobrar a un cliente <b>no</b> es ingreso (el ingreso se registró al vender); recibir un préstamo o un aporte <b>no</b> es ingreso.',
              'El patrimonio es lo que sobra: \\(\\mo{PN}=\\az A-\\na P\\). Con dos de los tres datos se encuentra el tercero (preguntas de «faltan datos»).'],
        ex='ex-t-ec-ecu')

    h += theory_box('t-ec-plant', 't-mo', '5. La plantilla de la ecuación por transacciones',
        '    <p>Es la hoja que se usa en las prácticas: una <b>columna por cuenta</b>, agrupadas en <span class="c-act">Activo</span> = <span class="c-pas">Pasivo</span> + <span class="c-pn">Patrimonio</span>, y una <b>fila por transacción</b>. Los ingresos y los gastos se anotan en la columna <span class="c-pn">Resultados acumulados</span> (suman o restan). Al final, cada columna se suma y da el saldo de la cuenta; con esos saldos se arma el estado de situación financiera.</p>\n'
        '    <p><b>Una venta son dos filas</b> (criterio de los solucionarios de esta unidad):</p>\n'
        '    <ol><li>La venta: <span class="c-act">+Efectivo</span> (contado) o <span class="c-act">+Cuentas por cobrar</span> (crédito) y <span class="c-ing">+Resultados acumulados</span> por el precio.</li>'
        '<li>El costo de ventas: <span class="c-act">−Mercadería</span> y <span class="c-ccv">−Resultados acumulados</span> por lo que <b>costó</b> la mercadería.</li></ol>\n'
        '    <div class="math">\\[\\text{ganancia de }g\\%\\text{ sobre el costo:}\\quad \\ve{\\text{Precio}}=\\text{Costo}\\times(1+g)\\qquad \\text{Costo}=\\frac{\\ve{\\text{Precio}}}{1+g}\\]</div>',
        steps=['<b>Leer el enunciado</b> y marcar qué cuentas cambian (mínimo dos).',
               'Decidir si cada cuenta sube o baja y cuánto (porcentajes de contado y crédito, costo de lo vendido).',
               'Anotar la fila y comprobar que <b>cambio en activo = cambio en pasivo + cambio en patrimonio</b>.',
               'Sumar cada columna (saldo final). Comprobar <b>total activo = total pasivo + total patrimonio</b>.',
               'Pasar los saldos al estado de situación financiera.'],
        plan=['<b>Devengado</b>: el gasto se registra cuando se recibe el servicio (agua, honorarios, sueldos del mes), aunque se pague después: <span class="c-pas">+Pasivo por pagar</span> y <span class="c-gas">−Resultados acumulados</span>. El ingreso se registra al vender, aunque se cobre después.',
              'Compras de <b>mercadería</b> al crédito → <span class="c-pas">Cuentas por pagar comerciales</span>. Compras al crédito de otras cosas (software, maquinaria, servicios) → <span class="c-pas">Otras cuentas por pagar</span>. Así lo hace el solucionario de la PD1.',
              '<b>Entregas a rendir cuentas</b> (dinero que se da a un trabajador para un viaje) es activo. Cuando rinde, los comprobantes son gasto, lo que devuelve vuelve a Efectivo y lo que no devuelve pasa a <span class="c-act">Cuentas por cobrar al personal</span>.',
              '«Vendió el 30 % de la mercadería de la operación g)»: el costo es el 30 % de lo que costó <b>esa compra</b>. «El 30 % del saldo de la mercadería»: el 30 % de lo que hay en la columna Mercadería <b>en ese momento</b>.',
              'En las PC1 de 2025-1 y 2025-2 la plantilla solo daba puntaje en las columnas <b>Efectivo</b> y <b>Resultados acumulados</b>: son las dos que más se revisan. En 2026-1 la plantilla fue opcional y solo se calificó el estado final.'],
        ex='ex-t-ec-plant')

    h += theory_box('t-ec-ciclo', 't-ve', '6. El ciclo contable y los estados financieros',
        '    <p>El <b>ciclo contable</b> es el camino que sigue cada operación hasta llegar a los reportes:</p>\n'
        '    <p class="flow">Transacción → Documento (factura, recibo) → Libro diario → Libro mayor → Balance de comprobación → Balance constructivo → Estados financieros</p>\n'
        '    <p>Los <b>estados financieros</b> son documentos que presentan la situación financiera y los resultados de una empresa en un periodo, en cantidades de dinero. Son cuatro:</p>\n'
        '    ' + table(['Estado', 'Qué muestra', 'Fecha'], [
            ['Estado de situación financiera (ESF)', 'Activos, pasivos y patrimonio: una «foto»', '«Al 31 de diciembre de 2026» (una fecha)'],
            ['Estado de resultados (ER)', 'Ingresos − gastos = resultado del periodo', '«Del 1 de enero al 31 de diciembre de 2026»'],
            ['Estado de cambios en el patrimonio neto', 'Cómo cambió cada cuenta del patrimonio', 'Un periodo'],
            ['Estado de flujo de efectivo', 'Entradas y salidas de efectivo', 'Un periodo']], sticky=False),
        plan=['En esta unidad se usa un atajo: transacciones → plantilla de la ecuación → ESF. El diario y el mayor vienen en la unidad 3.',
              'El ESF es <b>acumulativo</b>: arrastra los saldos de periodos anteriores. El ER empieza de cero cada periodo.',
              'El resultado del ejercicio (ingresos − gastos) termina dentro del patrimonio, en Resultados acumulados.'],
        ex='ex-t-ec-ciclo')
    return h


# =================================================================== EJERCICIOS
CLASIF = [  # (cuenta, elemento, por qué)
    ('Ventas netas', 'Ing', 'lo que se cobra o se cobrará por vender en el periodo'),
    ('Maquinaria y equipos', 'Act', 'bien de la empresa (activo fijo)'),
    ('Depreciación acumulada de vehículos', 'Act−', 'activo negativo: resta al costo del vehículo'),
    ('Inversiones de corto plazo', 'Act', 'acciones o valores que se venderán pronto'),
    ('Servicios contratados por anticipado', 'Act', 'ya se pagó: derecho a recibir el servicio'),
    ('Remuneraciones por pagar', 'Pas', 'sueldos que se deben a los trabajadores'),
    ('Cuentas por pagar comerciales', 'Pas', 'deuda con proveedores de mercadería'),
    ('Cuentas por cobrar diversas', 'Act', 'derecho a cobrar (no por ventas)'),
    ('Sueldos por pagar', 'Pas', '«por pagar»: deuda'),
    ('Sueldos y salarios', 'Gas', 'el gasto del periodo por el trabajo recibido'),
    ('Reserva legal', 'Pn', 'utilidades que la ley obliga a guardar'),
    ('Cuentas por cobrar comerciales', 'Act', 'clientes que compraron al crédito'),
    ('Reserva facultativa', 'Pn', 'utilidades guardadas por decisión de los socios'),
    ('Capital social', 'Pn', 'aportes de los socios'),
    ('Alquiler pagado por adelantado', 'Act', 'ya se pagó: derecho a usar el local'),
    ('Anticipo de clientes', 'Pas', 'el cliente pagó antes: se le debe la mercadería'),
    ('Alquileres', 'Gas', 'el alquiler consumido en el periodo'),
    ('Venta de servicios (prestación de servicios)', 'Ing', 'ingreso por servicios'),
    ('Préstamo por pagar corto plazo', 'Pas', 'deuda con el banco'),
    ('Publicidad pagada por adelantado', 'Act', 'derecho a recibir la publicidad'),
    ('Publicidad', 'Gas', 'la publicidad consumida'),
    ('Tributos por pagar', 'Pas', 'deuda con el Estado'),
    ('Terrenos', 'Act', 'bien de la empresa (no se deprecia)'),
    ('Depreciación de vehículos', 'Gas', 'el desgaste del periodo (sin «acumulada»)'),
    ('Amortización de marca', 'Gas', 'el desgaste del intangible en el periodo'),
    ('Cuentas por cobrar al personal y accionistas', 'Act', 'préstamos o adelantos a trabajadores y socios'),
    ('Luz, agua y teléfonos (LAT)', 'Gas', 'servicios consumidos'),
    ('Anticipo a proveedores', 'Act', 'se pagó antes: el proveedor nos debe mercadería'),
    ('Intereses por pagar', 'Pas', 'intereses que se deben'),
    ('Resultados acumulados', 'Pn', 'ganancias de los ejercicios que se quedan en la empresa'),
    ('Mercadería', 'Act', 'bienes para vender'),
    ('Derechos de marca', 'Act', 'intangible'),
]
ELC = {'Act': 'act', 'Act−': 'act', 'Pas': 'pas', 'Pn': 'pn', 'Ing': 'ing', 'Gas': 'gas'}


def clasif_table(items):
    rows = [[str(i + 1), c, (f'<span class="el {ELC[e]}">{e}</span>', ''), w] for i, (c, e, w) in enumerate(items)]
    return table(['N.º', 'Cuenta', 'Elemento', 'Por qué'], rows, sticky=True)


def case_primera():
    c = Case(names={'ra': 'Resultados acumulados', 'soft': 'Software', 'prcp': 'Préstamo por pagar', 'maq': 'Maquinaria y equipos'})
    c.op('a', 'Aporte de los accionistas: efectivo, maquinaria y mercadería.', ef=120000, maq=80000, mer=15000, cap=215000)
    c.op('b', 'Compra de mercadería al contado.', mer=60000, ef=-60000)
    c.op('c', 'Software al crédito: no es mercadería → Otras cuentas por pagar.', soft=26000, ocxp=26000)
    c.op('d', 'Préstamo bancario a un año, sin intereses.', ef=60000, prcp=60000)
    c.op('e', 'Publicidad recibida en julio, se paga en agosto: gasto devengado.', {'ra': 'gas'}, ocxp=4200, ra=-4200)
    c.op('f', 'Dinero entregado al gerente para un viaje: entrega a rendir cuentas.', earc=10500, ef=-10500)
    c.op('g', 'Compra de mercadería al crédito.', mer=36000, cxp=36000)
    c.op('h₁', 'Venta al contado del 50 % de la compra b).', {'ra': 'ing'}, ef=55000, ra=55000)
    c.op('h₂', 'Costo de lo vendido: 50 % × 60 000.', {'ra': 'ccv'}, mer=-30000, ra=-30000)
    c.op('i₁', 'Venta de 20 000: 50 % al contado y 50 % al crédito.', {'ra': 'ing'}, ef=10000, cxc=10000, ra=20000)
    c.op('i₂', 'Costo: 30 % × 36 000.', {'ra': 'ccv'}, mer=-10800, ra=-10800)
    c.op('j', 'Cobro del 50 % de la cuenta por cobrar de i).', ef=5000, cxc=-5000)
    c.op('k₁', 'Sueldos del mes pagados.', {'ra': 'gas'}, ef=-20000, ra=-20000)
    c.op('k₂', 'Agua del mes, pendiente de pago (devengado).', {'ra': 'gas'}, ocxp=1400, ra=-1400)
    mer_l = c['mer'] * 0.30
    c.op('l₁', 'Venta del 30 % del saldo de mercadería con 60 % de margen sobre el costo: 70 % contado, 30 % crédito.', {'ra': 'ing'}, ef=mer_l * 1.6 * 0.7, cxc=mer_l * 1.6 * 0.3, ra=mer_l * 1.6)
    c.op('l₂', 'Costo: 30 % × 70 200.', {'ra': 'ccv'}, mer=-mer_l, ra=-mer_l)
    c.op('m', 'Multa por arbitrios pagada: gasto.', {'ra': 'gas'}, ef=-300, ra=-300)
    c.op('n₁', 'Internet y telefonía pagados.', {'ra': 'gas'}, ef=-380, ra=-380)
    c.op('n₂', 'Honorarios legales, se pagan el mes siguiente.', {'ra': 'gas'}, ocxp=2700, ra=-2700)
    return c


def case_holler():
    c = Case(names={'inm': 'Inmueble (local)', 'cxp': 'Cuentas por pagar'})
    c.op('01', 'Aporte del dueño en efectivo.', ef=59000, cap=59000)
    c.op('02', 'Útiles de oficina al crédito (se usarán varios meses: activo).', util=200, cxp=200)
    c.op('03', 'Local comprado al contado.', inm=40000, ef=-40000)
    c.op('06', 'Consultorías cobradas en efectivo: ingreso.', {'ra': 'ing'}, ef=2000, ra=2000)
    c.op('09', 'Pago de parte de la deuda del día 2.', ef=-100, cxp=-100)
    c.op('17', 'Consultorías al crédito: ingreso aunque no se cobró.', {'ra': 'ing'}, cxc=1600, ra=1600)
    c.op('23', 'Cobro a un cliente del día 17: no es ingreso nuevo.', ef=1200, cxc=-1200)
    c.op('31', 'Sueldos (1 200) y alquiler (500) pagados.', {'ra': 'gas'}, ef=-1700, ra=-1700)
    return c


def case_abc():
    c = Case(names={'veh': 'Vehículo (moto)', 'ocxp': 'Otras cuentas por pagar'})
    c.op(1, 'Aporte de capital en efectivo.', ef=60000, cap=60000)
    c.op(2, 'Prendas por 30 000: 50 % contado, 50 % crédito.', mer=30000, ef=-15000, cxp=15000)
    c.op(3, 'Publicidad pagada.', {'ra': 'gas'}, ef=-1500, ra=-1500)
    c.op(4, 'Muebles y moto al crédito: no son mercadería → Otras cuentas por pagar.', mue=20000, veh=8000, ocxp=28000)
    c.op('5a', 'Venta al contado.', {'ra': 'ing'}, ef=42000, ra=42000)
    c.op('5b', 'Costo: las prendas de la operación 2.', {'ra': 'ccv'}, mer=-30000, ra=-30000)
    c.op(6, 'Pago de parte de la deuda de la operación 2.', ef=-10000, cxp=-10000)
    c.op(7, 'Sueldos pagados.', {'ra': 'gas'}, ef=-3500, ra=-3500)
    c.op(8, 'Compra de prendas al contado.', mer=20000, ef=-20000)
    c.op(9, 'Luz, agua y teléfono pagados.', {'ra': 'gas'}, ef=-2800, ra=-2800)
    c.op('10a', 'Venta de 28 000: mitad contado, mitad crédito.', {'ra': 'ing'}, ef=14000, cxc=14000, ra=28000)
    c.op('10b', 'Costo: las prendas de la operación 8.', {'ra': 'ccv'}, mer=-20000, ra=-20000)
    c.op(11, 'Alquiler del local pagado.', {'ra': 'gas'}, ef=-3200, ra=-3200)
    c.op(12, 'Cobro de parte de la venta 10.', ef=4000, cxc=-4000)
    return c


def case_comercial():
    c = Case(names={'mue': 'Muebles de oficina'})
    c.op('01', 'Aporte en efectivo.', ef=150000, cap=150000)
    c.op('02', 'Alquiler del mes pagado: gasto (no es por adelantado, es el mes en curso).', {'ra': 'gas'}, ef=-3500, ra=-3500)
    c.op('03', 'Computadoras y muebles al contado.', eqc=15000, mue=4500, ef=-19500)
    c.op('06', 'Polos por 60 000: 50 % contado, 50 % crédito.', mer=60000, ef=-30000, cxp=30000)
    c.op('12', 'Publicidad pagada.', {'ra': 'gas'}, ef=-6000, ra=-6000)
    c.op('15a', 'Venta al crédito del 30 % de los polos con 40 % de ganancia sobre el costo: 18 000 × 1.40.', {'ra': 'ing'}, cxc=25200, ra=25200)
    c.op('15b', 'Costo: 30 % × 60 000.', {'ra': 'ccv'}, mer=-18000, ra=-18000)
    c.op('17', 'Pago de parte de la deuda del día 6.', ef=-10000, cxp=-10000)
    c.op('23', 'Cobro del 50 % de la venta del día 15.', ef=12600, cxc=-12600)
    c.op('28a', 'Venta al contado del 50 % de los polos con 35 % sobre el costo: 30 000 × 1.35.', {'ra': 'ing'}, ef=40500, ra=40500)
    c.op('28b', 'Costo: 50 % × 60 000.', {'ra': 'ccv'}, mer=-30000, ra=-30000)
    c.op('30', 'Sueldos (7 000) y luz, agua y teléfono (2 000) pagados.', {'ra': 'gas'}, ef=-9000, ra=-9000)
    return c


def case_onlycats():
    c = Case(names={'ocxp': 'Otras cuentas por pagar'})
    c.op('01/03', 'Aporte de las socias.', ef=50000, cap=50000)
    c.op('01/03', 'Muebles, escritorios y estantes al contado.', mue=8500, ef=-8500)
    c.op('02/03', 'Equipos de cómputo al crédito: Otras cuentas por pagar.', eqc=5000, ocxp=5000)
    c.op('03/03', 'Mercadería al contado.', mer=8000, ef=-8000)
    c.op('05/03', 'Mercadería al crédito.', mer=4000, cxp=4000)
    c.op('10/03', 'Pago de la deuda por los equipos.', ef=-5000, ocxp=-5000)
    c.op('12/03', 'Primera venta al contado.', {'ra': 'ing'}, ef=500, ra=500)
    c.op('12/03', 'Costo de esa venta.', {'ra': 'ccv'}, mer=-150, ra=-150)
    c.op('13/03', 'Venta al crédito a una amiga de las socias.', {'ra': 'ing'}, cxc=1000, ra=1000)
    c.op('13/03', 'Costo de esa venta.', {'ra': 'ccv'}, mer=-250, ra=-250)
    c.op('15/03', 'La amiga paga la mitad.', ef=500, cxc=-500)
    c.op('20/03', 'Pago de la mitad de la compra del 05/03.', ef=-2000, cxp=-2000)
    return c


def ejercicios():
    out = []
    # ---- ec1
    out.append(article('ej', 'ec1', '1', 'Clasificar 32 cuentas por elemento', 1, 'ok', teo='t-ec-elem', goto='ex-ec1-1', golabel='Ver ejemplos similares →',
        enun='<b>PD1 2025-2, ejercicio 1.</b> Clasifique con una X las siguientes cuentas según el elemento contable que corresponda (activo, pasivo, patrimonio neto, ingresos o gastos): ' +
             ', '.join(c for c, _, _ in CLASIF) + '.',
        warn='<b>Sobre el solucionario:</b> en la fila 9 dice «Letras por pagar» en lugar de «Sueldos por pagar», que es lo que trae el enunciado. Las dos son pasivo, así que la respuesta no cambia.',
        sol=paso(1, 'La pregunta que decide') + '\n<p>Para cada cuenta: ¿la empresa lo tiene o se lo deben (activo)?, ¿lo debe (pasivo)?, ¿es de los dueños (patrimonio)?, ¿es un flujo del periodo que sube (ingreso) o baja (gasto) la ganancia?</p>\n' +
            paso(2, 'Clasificación') + '\n' + clasif_table(CLASIF) + '\n' +
            paso(3, 'Las parejas que confunden') + '\n<ul><li>Depreciación <b>acumulada</b> de vehículos (activo negativo) frente a Depreciación de vehículos (gasto).</li><li>Sueldos <b>por pagar</b> (pasivo) frente a Sueldos y salarios (gasto).</li><li>Publicidad <b>pagada por adelantado</b> (activo) frente a Publicidad (gasto).</li><li>Anticipo <b>de clientes</b> (pasivo) frente a Anticipo <b>a proveedores</b> (activo).</li></ul>',
        resp='Activo: 2, 3 (negativo), 4, 5, 8, 12, 15, 20, 23, 26, 28, 31 y 32. Pasivo: 6, 7, 9, 16, 19, 22 y 29. Patrimonio: 11, 13, 14 y 30. Ingresos: 1 y 18. Gastos: 10, 17, 21, 24, 25 y 27.'))

    # ---- ec2
    c = case_primera()
    ec2_c = c
    plain, col = lect('Usted registra las transacciones de julio de 2025 de «La Primera Dirigida S.A.C.»: '
        'a) Los accionistas {mo|aportan} efectivo por S/120,000, maquinarias y equipos por S/80,000 y mercadería por S/15,000. '
        'b) Se compró mercadería por S/60,000 {az|al contado}. '
        'c) Se compraron softwares por S/26,000 {na|a crédito}. '
        'd) Se adquiere un {na|préstamo bancario} por S/60,000, a un año y sin intereses. '
        'e) El 14 de julio se recibió una factura por S/4,200 por {ma|publicidad}; se pagará el próximo mes. '
        'f) Se entregó S/10,500 en efectivo al gerente de finanzas para un viaje de trabajo; regresará el 15 de agosto. '
        'g) Se compró {na|a crédito} mercadería por S/36,000. '
        'h) Se vendió {az|al contado} el 50 % de la mercadería de la operación b) a S/55,000. '
        'i) Se vendió a S/20,000 el 30 % de la mercadería de la operación g); 50 % al contado y 50 % al crédito. '
        'j) Se cobró el 50 % de las cuentas por cobrar comerciales de la operación i). '
        'k) Se pagaron los {ma|sueldos} del mes por S/20,000. El {ma|recibo de agua} del mes fue de S/1,400 y quedó pendiente de pago. '
        'l) Se vendió el 30 % del {az|saldo de la mercadería} con un {ve|margen del 60 % sobre el costo}; 70 % al contado y el resto al crédito. '
        'm) El 20 de julio se paga una {ma|multa} por arbitrios de S/300. '
        'n) Comprobantes del cierre: i. internet y telefonía por S/380, pagado el 27 de julio; ii. honorarios del área legal externa por S/2,700, se pagarán el siguiente mes. '
        '(No se registra depreciación ni amortización.)')
    out.append(article('ej', 'ec2', '2', 'La Primera Dirigida: la ecuación transacción por transacción', 2, 'ok', teo='t-ec-plant t-ec-ecu', goto='ex-ec2-1', golabel='Ver ejemplos similares →',
        enun='<b>PD1 2025-2, ejercicio 2.</b> ' + plain,
        sol=paso(1, 'Leer el enunciado') + f'\n<div class="lect">{col}</div>\n'
            '<p>Las palabras clave: «al contado» mueve Efectivo; «a crédito» crea un pasivo (si es mercadería, Cuentas por pagar comerciales; si es otra cosa, Otras cuentas por pagar); «se pagará el próximo mes» es un gasto que ya ocurrió (devengado).</p>\n' +
            paso(2, 'Las cuentas que hacen falta') + '\n<p>Activo: Efectivo, Cuentas por cobrar comerciales, Entregas a rendir cuentas, Mercadería, Maquinaria y equipos, Software. Pasivo: Cuentas por pagar comerciales, Préstamo por pagar, Otras cuentas por pagar. Patrimonio: Capital social y Resultados acumulados (aquí van los ingresos, el costo de ventas y los gastos).</p>\n' +
            paso(3, 'Los cálculos de las ventas') + '\n<ul><li>h) costo \\(=50\\%\\times60\\,000=30\\,000\\); la venta es 55&nbsp;000.</li><li>i) costo \\(=30\\%\\times36\\,000=10\\,800\\); la venta es 20&nbsp;000 (10&nbsp;000 contado y 10&nbsp;000 crédito).</li>'
            '<li>l) saldo de mercadería antes de vender: \\(15\\,000+60\\,000+36\\,000\\) \\(-\\,30\\,000-10\\,800\\) \\(=70\\,200\\). Costo \\(=30\\%\\times70\\,200=21\\,060\\). Precio \\(=21\\,060\\times1.6=33\\,696\\): contado \\(70\\%=23\\,587.20\\), crédito \\(30\\%=10\\,108.80\\).</li></ul>\n' +
            paso(4, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(5, 'Comprobar la ecuación') + '\n' + c.check_table() + '\n<p>Cada fila cuadra por sí sola (por ejemplo, en f) sube Entregas a rendir cuentas y baja Efectivo: el activo total no cambia). Por eso el total también cuadra.</p>',
        resp=f'Total activo = total pasivo + patrimonio = {S(c.totals()[0])}. Efectivo {S(c["ef"])}, Resultados acumulados {S(c["ra"])}.'))

    # ---- ec3
    out.append(article('ej', 'ec3', '3', 'Preguntas sobre La Primera Dirigida', 1, 'ok', teo='t-ec-plant t-ec-conta', goto='ex-ec3-1', golabel='Ver ejemplos similares →',
        enun='<b>PD1 2025-2, ejercicio 3.</b> En base al ejercicio 2: a) ¿La empresa dispone de efectivo al cierre de julio? b) Si la empresa adquiere un terreno por S/&nbsp;100,000, ¿podría pagarlo al contado el 1 de agosto? c) ¿Las cuentas por cobrar comerciales superan a las cuentas por pagar comerciales? d) ¿Cuál es el sustento para reconocer el gasto aunque no se han pagado los honorarios del área legal externa? e) ¿La empresa hubiera tenido utilidad si vendía la mercadería del punto h) a S/&nbsp;20,000?',
        warn='<b>Sobre el solucionario:</b> la pregunta a) dice «a cierre de febrero»; el caso es de julio. La respuesta no cambia.',
        sol=paso(1, 'Usar los saldos de la plantilla') + f'\n<p>Efectivo = {S(ec2_c["ef"])}; Cuentas por cobrar comerciales = {S(ec2_c["cxc"])}; Cuentas por pagar comerciales = {S(ec2_c["cxp"])}.</p>\n' +
            paso(2, 'Responder') + '\n<ul>'
            f'<li>a) Sí: el saldo de Efectivo es {S(ec2_c["ef"])}, positivo.</li>'
            f'<li>b) Sí: {S(ec2_c["ef"])} alcanza para pagar {S(100000)}.</li>'
            f'<li>c) No: {S(ec2_c["cxc"])} es menos que {S(ec2_c["cxp"])}.</li>'
            '<li>d) El <b>principio de devengado</b>: el gasto se reconoce cuando se recibe el servicio (julio), no cuando se paga (agosto). Por eso aparece como Otras cuentas por pagar.</li>'
            '<li>e) No: esa mercadería costó 30&nbsp;000. Vendida a 20&nbsp;000 daría una <b>pérdida</b> de \\(20\\,000-30\\,000=-10\\,000\\).</li></ul>',
        resp='a) Sí. b) Sí. c) No. d) Principio de devengado. e) No: pérdida de S/&nbsp;10&nbsp;000.'))

    # ---- ec4
    c = case_holler()
    plain, col = lect('Una consultora de servicios de etiqueta social presenta sus operaciones de diciembre de 2022 para que las clasifique con la ecuación contable. '
        'Día 01: el dueño {mo|aportó} S/59,000 en efectivo. Día 02: compró útiles de oficina por S/200 {na|al crédito}. Día 03: compró {az|al contado} un local por S/40,000. '
        'Día 06: realizó {ve|consultorías} y recibió efectivo por S/2,000. Día 09: pagó S/100 de las cuentas por pagar del día 2. '
        'Día 17: realizó {ve|consultorías} por S/1,600 {az|al crédito}. Día 23: {az|cobró} S/1,200 a un cliente del día 17. Día 31: pagó {ma|sueldos} S/1,200 y {ma|alquiler} S/500.')
    out.append(article('ej', 'ec4', '4', 'Consultora Holler: una empresa de servicios', 1, 'warnc', teo='t-ec-ecu t-ec-plant', goto='ex-ec4-1', golabel='Ver ejemplos similares →',
        enun='<b>Presentación 1 (2025-2), ejercicio de clase.</b> ' + plain,
        warn='<b>Sobre el material:</b> la diapositiva de la solución está vacía en el archivo; esta solución es nuestra.',
        sol=paso(1, 'Leer el enunciado') + f'\n<div class="lect">{col}</div>\n<p>Es una empresa de <b>servicios</b>: no tiene mercadería ni costo de ventas. El ingreso se registra cuando presta el servicio (día 6 y día 17), aunque el del 17 se cobre después.</p>\n' +
            paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(3, 'Comprobar') + '\n' + c.check_table() + '\n<p>El día 23 no hay ingreso: solo cambia un activo (Cuentas por cobrar) por otro (Efectivo).</p>',
        resp=f'Efectivo {S(c["ef"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}; resultados del mes {S(c["ra"])}.'))

    # ---- ec5
    c = case_abc()
    plain, col = lect('ABC S.A. comercializa prendas de vestir. En marzo de 2025: 1. Se constituyó con un {mo|aporte} de S/60,000 en efectivo. '
        '2. Compró prendas por S/30,000, 50 % al contado y 50 % {na|al crédito}. 3. Pagó {ma|publicidad} S/1,500. '
        '4. Compró {na|al crédito} muebles por S/20,000 y una moto por S/8,000. 5. {ve|Vendió} al contado prendas por S/42,000 (son las de la operación 2). '
        '6. Pagó S/10,000 de la deuda de la operación 2. 7. Pagó {ma|sueldos} por S/3,500. 8. Compró al contado más prendas por S/20,000. '
        '9. Pagó {ma|luz, agua y teléfono} por S/2,800. 10. {ve|Vendió} prendas por S/28,000, 50 % al contado y 50 % al crédito (son las de la operación 8). '
        '11. Pagó {ma|alquiler} del local S/3,200. 12. Cobró S/4,000 de la operación 10.')
    a, p, pn = c.totals()
    out.append(article('ej', 'ec5', '5', 'ABC S.A.: prendas de vestir', 2, 'ok', teo='t-ec-plant', goto='ex-ec5-1', golabel='Ver ejemplos similares →',
        enun='<b>Ejercicios de ecuación contable 2025-2, ejercicio 1.</b> ' + plain,
        sol=paso(1, 'Leer el enunciado') + f'\n<div class="lect">{col}</div>\n<p>Las ventas 5 y 10 dicen de qué compra salió la mercadería: el costo de ventas es todo lo que costó esa compra (30&nbsp;000 y 20&nbsp;000).</p>\n' +
            paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(3, 'Comprobar y armar el ESF') + '\n' + c.esf('ABC S.A.', 'al 31 de marzo de 2025') + '\n'
            '<p>El solucionario también arma el estado de resultados: ventas 70&nbsp;000 − costo de ventas 50&nbsp;000 = utilidad bruta 20&nbsp;000; menos gastos (1&nbsp;500 + 3&nbsp;500 + 2&nbsp;800 + 3&nbsp;200 = 11&nbsp;000) = utilidad de 9&nbsp;000, que es justo el saldo de Resultados acumulados.</p>',
        resp=f'Total activo {S(a)} = pasivo {S(p)} + patrimonio {S(pn)}. Resultado del mes: {S(c["ra"])}.'))

    # ---- ec6
    c = case_comercial()
    plain, col = lect('Comercial S.A. vende polos y se constituyó en abril de 2025. Día 01: {mo|aporte} de S/150,000 en efectivo. Día 02: alquiló un inmueble y pagó {ma|el mes} S/3,500. '
        'Día 03: compró al contado computadoras por S/15,000 y muebles de oficina por S/4,500. Día 06: compró polos por S/60,000, 50 % al contado y 50 % {na|al crédito}. '
        'Día 12: pagó {ma|publicidad} S/6,000. Día 15: {ve|vendió al crédito el 30 % de los polos} del día 06 {ve|ganando un 40 % sobre el costo}. '
        'Día 17: pagó S/10,000 de la deuda del día 06. Día 23: cobró el 50 % de la venta del día 15. '
        'Día 28: {ve|vende al contado el 50 % de los polos} del día 06 {ve|ganando el 35 % sobre el costo}. Día 30: pagó {ma|sueldos} S/7,000 y {ma|luz, agua y teléfono} S/2,000.')
    out.append(article('ej', 'ec6', '6', 'Comercial S.A.: ventas con ganancia sobre el costo', 2, 'ok', teo='t-ec-plant', goto='ex-ec6-1', golabel='Ver ejemplos similares →',
        enun='<b>Ejercicios de ecuación contable 2025-2, ejercicio 2.</b> ' + plain,
        sol=paso(1, 'Leer el enunciado') + f'\n<div class="lect">{col}</div>\n' +
            paso(2, 'Precio y costo de cada venta') + '\n<div class="math">\\[\\text{Día 15: costo}=30\\%\\times60\\,000=\\ma{18\\,000}\\qquad \\ve{\\text{venta}}=18\\,000\\times1.40=\\ve{25\\,200}\\]</div>\n'
            '<div class="math">\\[\\text{Día 28: costo}=50\\%\\times60\\,000=\\ma{30\\,000}\\qquad \\ve{\\text{venta}}=30\\,000\\times1.35=\\ve{40\\,500}\\]</div>\n<p>«Ganando un 40 % sobre el costo» significa que el precio es el costo más el 40 % del costo.</p>\n' +
            paso(3, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(4, 'Comprobar') + '\n' + c.check_table() + '\n<p>El resultado del mes es una pérdida de 800: las ventas dejaron 25&nbsp;200 + 40&nbsp;500 − 48&nbsp;000 = 17&nbsp;700 de margen, pero los gastos fueron 3&nbsp;500 + 6&nbsp;000 + 9&nbsp;000 = 18&nbsp;500.</p>',
        resp=f'Total activo = pasivo + patrimonio = {S(c.totals()[0])}; Efectivo {S(c["ef"])}; Resultados acumulados {nf(c["ra"])} (pérdida de S/&nbsp;800).'))

    # ---- ec7
    c = case_onlycats()
    plain, col = lect('Dos amigas fundan Only Cats, que compra y vende artículos para gatos. Marzo de 2023: El 01/03 las accionistas {mo|constituyen} la empresa con S/50,000 en efectivo. '
        'El 01/03 se adquiere muebles, escritorios y estantes por S/8,500 al contado. El 02/03 se adquiere {na|al crédito} equipos de cómputo por S/5,000. '
        'El 03/03 se adquiere mercadería al contado por S/8,000. El 05/03 se compra mercadería {na|al crédito} por S/4,000. El 10/03 se paga la deuda de los equipos. '
        'El 12/03 primera {ve|venta} por S/500 al contado; la mercadería costó S/150. El 13/03 una amiga de las dueñas compra productos por S/1,000 {az|al crédito}; la mercadería costó S/250. '
        'El 15/03 la amiga transfiere la mitad de lo que compró. El 20/03 se paga la mitad de la compra del 05/03.')
    out.append(article('ej', 'ec7', '7', 'Only Cats: la primera ecuación', 1, 'warnc', teo='t-ec-plant', goto='ex-ec7-1', golabel='Ver ejemplos similares →',
        enun='<b>Para practicar extra, semanas 1 y 2 (2023-2).</b> ' + plain + ' Elabore la ecuación contable.',
        warn='<b>Sobre el material:</b> este ejercicio no trae solucionario; la solución es nuestra. Cambiamos el nombre de la clienta por «una amiga».',
        sol=paso(1, 'Leer el enunciado') + f'\n<div class="lect">{col}</div>\n<p>Que la venta sea a una amiga no cambia nada: es una venta al crédito (Cuentas por cobrar) y tiene su costo.</p>\n' +
            paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(3, 'Comprobar') + '\n' + c.check_table(),
        resp=f'Total activo = pasivo + patrimonio = {S(c.totals()[0])}; Efectivo {S(c["ef"])}; Mercadería {S(c["mer"])}; Resultados acumulados {S(c["ra"])}.'))
    return out


# =================================================================== EJEMPLOS
def ejemplos():
    out = []
    G = lambda n: (f'ec{n}', f'Parecido al ejercicio {n} ↑')
    # ---- de la teoría
    out.append(article('teo', 'ex-t-ec-conta', 'T1', '¿Usuario interno o externo? ¿Financiera o gerencial?', 1, teo='t-ec-conta', goto='t-ec-conta', golabel='Ver la teoría ↑',
        enun='Clasifique: a) la SUNAT revisa la declaración anual; b) un banco evalúa si presta S/&nbsp;200&nbsp;000; c) el gerente de ventas compara las ventas por tienda; d) un accionista revisa la utilidad; e) una persona piensa comprar acciones de la empresa. Además: f) el presupuesto de ventas de 2027; g) el estado de situación financiera al 31 de diciembre que se presenta a la SUNAT.',
        sol=paso(1, 'Quién está dentro y quién fuera') + '\n<ul><li>a) Externo (gobierno). b) Externo (entidad financiera). c) Interno (gerencia). d) Interno (accionista, según el curso). e) Externo (inversionista).</li></ul>\n' +
            paso(2, 'Pasado obligatorio o futuro opcional') + '\n<ul><li>f) Gerencial: mira al futuro y es de uso interno. g) Financiera: cifras reales del pasado, obligatoria, para usuarios externos.</li></ul>',
        resp='Internos: c y d. Externos: a, b y e. f es gerencial; g es financiera.'))
    ex_el = [('Caja chica', 'Act', 'dinero de la empresa'), ('Bonos por pagar', 'Pas', 'deuda a largo plazo'), ('Dividendos por pagar', 'Pas', 'se debe a los accionistas'),
             ('Reserva estatutaria', 'Pn', 'utilidad guardada por el estatuto'), ('Ingresos financieros', 'Ing', 'intereses ganados'), ('Gastos financieros', 'Gas', 'intereses pagados'),
             ('Amortización acumulada', 'Act−', 'resta al intangible'), ('Alquileres cobrados por adelantado', 'Pas', 'se debe el uso del local')]
    out.append(article('teo', 'ex-t-ec-elem', 'T2', 'Ocho cuentas, cinco elementos', 1, teo='t-ec-elem', goto='t-ec-elem', golabel='Ver la teoría ↑',
        enun='¿A qué elemento pertenece cada cuenta? ' + ', '.join(x for x, _, _ in ex_el) + '.',
        sol=paso(1, 'Clasificar') + '\n' + clasif_table(ex_el),
        resp='Activo: caja chica y amortización acumulada (negativa). Pasivo: bonos, dividendos por pagar, alquileres cobrados por adelantado. Patrimonio: reserva estatutaria. Ingreso: ingresos financieros. Gasto: gastos financieros.'))
    out.append(article('teo', 'ex-t-ec-pd', 'T3', 'Las dos cuentas de cada operación', 1, teo='t-ec-pd', goto='t-ec-pd', golabel='Ver la teoría ↑',
        enun='Indique las cuentas que cambian: a) se compra un vehículo por S/&nbsp;40&nbsp;000 al contado; b) se recibe un préstamo de S/&nbsp;25&nbsp;000; c) se paga S/&nbsp;3&nbsp;000 a un proveedor; d) se compra mercadería por S/&nbsp;10&nbsp;000, 40 % al contado y 60 % al crédito.',
        sol=paso(1, 'Origen y destino') + '\n' + table(['', 'Sube', 'Baja'], [
            ['a)', '<span class="c-act">Vehículos</span> +40&nbsp;000', '<span class="c-act">Efectivo</span> −40&nbsp;000'],
            ['b)', '<span class="c-act">Efectivo</span> +25&nbsp;000 y <span class="c-pas">Préstamo por pagar</span> +25&nbsp;000', '—'],
            ['c)', '—', '<span class="c-act">Efectivo</span> −3&nbsp;000 y <span class="c-pas">Cuentas por pagar comerciales</span> −3&nbsp;000'],
            ['d)', '<span class="c-act">Mercadería</span> +10&nbsp;000 y <span class="c-pas">Cuentas por pagar comerciales</span> +6&nbsp;000', '<span class="c-act">Efectivo</span> −4&nbsp;000']], sticky=False),
        resp='En todas cambian al menos dos cuentas; en d) cambian tres.'))
    out.append(article('teo', 'ex-t-ec-ecu', 'T4', 'El dato que falta en la ecuación', 1, teo='t-ec-ecu', goto='t-ec-ecu', golabel='Ver la teoría ↑',
        enun='a) Una empresa tiene activos por S/&nbsp;250&nbsp;000 y pasivos por S/&nbsp;90&nbsp;000. ¿Cuál es su patrimonio? b) Otra tiene pasivos por 40&nbsp;000, capital 100&nbsp;000, resultados acumulados iniciales 20&nbsp;000, ingresos del periodo 80&nbsp;000 y gastos 55&nbsp;000. ¿Cuánto suman sus activos?',
        sol=paso(1, 'Despejar') + '\n<div class="math">\\[\\mo{PN}=\\az A-\\na P=250\\,000-90\\,000=160\\,000\\]</div>\n' +
            paso(2, 'Ecuación ampliada') + '\n<div class="math">\\[\\az A=\\na{40\\,000}+\\mo{100\\,000}+\\mo{20\\,000}+\\ve{80\\,000}-\\ma{55\\,000}=185\\,000\\]</div>',
        resp='a) S/&nbsp;160&nbsp;000. b) S/&nbsp;185&nbsp;000.'))
    c = Case()
    c.op(1, 'Aporte en efectivo.', ef=40000, cap=40000)
    c.op(2, 'Mercadería al crédito.', mer=12000, cxp=12000)
    c.op('3a', 'Venta al contado.', {'ra': 'ing'}, ef=9000, ra=9000)
    c.op('3b', 'Costo de lo vendido.', {'ra': 'ccv'}, mer=-6000, ra=-6000)
    c.op(4, 'Sueldo pagado.', {'ra': 'gas'}, ef=-1500, ra=-1500)
    c.op(5, 'Recibo de luz pendiente (devengado).', {'ra': 'gas'}, ocxp=300, ra=-300)
    out.append(article('teo', 'ex-t-ec-plant', 'T5', 'Una plantilla de cinco transacciones', 1, teo='t-ec-plant', goto='t-ec-plant', golabel='Ver la teoría ↑',
        enun='1) Los socios aportan S/&nbsp;40&nbsp;000 en efectivo. 2) Se compra mercadería por 12&nbsp;000 al crédito. 3) Se vende al contado por 9&nbsp;000 mercadería que costó 6&nbsp;000. 4) Se paga un sueldo de 1&nbsp;500. 5) Llega el recibo de luz por 300; se pagará el próximo mes.',
        sol=paso(1, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(2, 'Comprobar') + '\n' + c.check_table() + '\n<p>La venta son dos filas: 3a (el ingreso, 9&nbsp;000) y 3b (el costo, 6&nbsp;000). La luz se registra aunque no se pagó.</p>',
        resp=f'Activo {S(c.totals()[0])} = pasivo {S(c.totals()[1])} + patrimonio {S(c.totals()[2])}. Resultado: {S(c["ra"])}.'))
    out.append(article('teo', 'ex-t-ec-ciclo', 'T6', '¿Qué estado responde cada pregunta?', 1, teo='t-ec-ciclo', goto='t-ec-ciclo', golabel='Ver la teoría ↑',
        enun='Ordene el ciclo contable: libro mayor, transacción, estados financieros, libro diario, documento, balance de comprobación, balance constructivo. Luego diga qué estado responde: a) ¿cuánto debe la empresa al 31 de diciembre?; b) ¿cuánto ganó en el año?; c) ¿por qué bajó el efectivo si hubo utilidad?',
        sol=paso(1, 'El orden') + '\n<p class="flow">Transacción → Documento → Libro diario → Libro mayor → Balance de comprobación → Balance constructivo → Estados financieros</p>\n' +
            paso(2, 'El estado de cada pregunta') + '\n<ul><li>a) Estado de situación financiera (pasivos a una fecha).</li><li>b) Estado de resultados (del periodo).</li><li>c) Estado de flujo de efectivo.</li></ul>',
        resp='a) ESF; b) estado de resultados; c) estado de flujo de efectivo.'))

    # ---- uno por ejercicio
    out.append('  <h2 class="ex-group" id="grp-ecuacion-ej">Parecidos a los ejercicios</h2>\n')
    ex1 = [('Bonos por pagar', 'Pas', 'deuda de largo plazo'), ('Mercadería en tránsito', 'Act', 'mercadería comprada que aún no llega'), ('Entregas a rendir cuentas', 'Act', 'dinero que el trabajador debe sustentar'),
           ('Comisiones de ventas', 'Gas', 'gasto de vender'), ('Franquicias', 'Act', 'intangible'), ('Seguro pagado por adelantado', 'Act', 'derecho a la cobertura'),
           ('Estimación de cobranza dudosa', 'Act−', 'resta a las cuentas por cobrar'), ('Beneficios sociales por pagar', 'Pas', 'se debe a los trabajadores'),
           ('Seguros', 'Gas', 'la cobertura consumida'), ('Otros ingresos', 'Ing', 'ingreso que no es la venta principal')]
    g, gl = G(1)
    out.append(article('ex', 'ex-ec1-1', '1.1', 'Diez cuentas más para clasificar', 1, teo='t-ec-elem', goto=g, golabel=gl,
        enun='Clasifique por elemento: ' + ', '.join(x for x, _, _ in ex1) + '.',
        sol=paso(1, 'Clasificar') + '\n' + clasif_table(ex1) + '\n<p>Fíjate en las parejas: Seguro pagado por adelantado (activo) y Seguros (gasto).</p>',
        resp='Activo: mercadería en tránsito, entregas a rendir, franquicias, seguro por adelantado, estimación (negativa). Pasivo: bonos, beneficios sociales por pagar. Gasto: comisiones y seguros. Ingreso: otros ingresos.'))
    c = Case(names={'maq': 'Equipos'})
    c.op('a', 'Aporte: efectivo, equipos y mercadería.', ef=80000, maq=30000, mer=10000, cap=120000)
    c.op('b', 'Mercadería al contado.', mer=40000, ef=-40000)
    c.op('c', 'Software al crédito: Otras cuentas por pagar.', soft=12000, ocxp=12000)
    c.op('d', 'Préstamo a un año sin intereses.', ef=30000, prcp=30000)
    c.op('e', 'Publicidad del mes, se paga el próximo mes.', {'ra': 'gas'}, ocxp=2500, ra=-2500)
    c.op('f', 'Entrega a rendir cuentas al gerente.', earc=4000, ef=-4000)
    c.op('g', 'Mercadería al crédito.', mer=24000, cxp=24000)
    c.op('h₁', 'Venta al contado del 50 % de la compra b).', {'ra': 'ing'}, ef=32000, ra=32000)
    c.op('h₂', 'Costo: 50 % × 40 000.', {'ra': 'ccv'}, mer=-20000, ra=-20000)
    c.op('i₁', 'Venta de 9 000: mitad contado, mitad crédito.', {'ra': 'ing'}, ef=4500, cxc=4500, ra=9000)
    c.op('i₂', 'Costo: 25 % × 24 000.', {'ra': 'ccv'}, mer=-6000, ra=-6000)
    c.op('j', 'Cobro del 50 % de i).', ef=2250, cxc=-2250)
    c.op('k₁', 'Sueldos pagados.', {'ra': 'gas'}, ef=-6000, ra=-6000)
    c.op('k₂', 'Agua pendiente.', {'ra': 'gas'}, ocxp=500, ra=-500)
    ex2 = c
    g, gl = G(2)
    out.append(article('ex', 'ex-ec2-1', '2.1', 'Inversiones Sur: once transacciones de agosto', 2, teo='t-ec-plant', goto=g, golabel=gl,
        enun='a) Los socios aportan efectivo 80&nbsp;000, equipos 30&nbsp;000 y mercadería 10&nbsp;000. b) Compran mercadería por 40&nbsp;000 al contado. c) Compran software por 12&nbsp;000 a crédito. d) Reciben un préstamo de 30&nbsp;000 a un año, sin intereses. e) Llega la factura de publicidad del mes por 2&nbsp;500; se pagará en septiembre. f) Entregan 4&nbsp;000 al gerente para un viaje. g) Compran mercadería por 24&nbsp;000 a crédito. h) Venden al contado el 50 % de la mercadería de b) a 32&nbsp;000. i) Venden a 9&nbsp;000 el 25 % de la mercadería de g), mitad al contado y mitad al crédito. j) Cobran el 50 % de la cuenta por cobrar de i). k) Pagan sueldos por 6&nbsp;000; el agua del mes, 500, queda pendiente.',
        sol=paso(1, 'Costos de las ventas') + '\n<p>h) \\(50\\%\\times40\\,000=20\\,000\\). i) \\(25\\%\\times24\\,000=6\\,000\\).</p>\n' + paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(3, 'Comprobar') + '\n' + c.check_table(),
        resp=f'Total activo = pasivo + patrimonio = {S(c.totals()[0])}; Efectivo {S(c["ef"])}; Resultados acumulados {S(c["ra"])}.'))
    g, gl = G(3)
    out.append(article('ex', 'ex-ec3-1', '3.1', 'Preguntas sobre Inversiones Sur', 1, teo='t-ec-plant', goto=g, golabel=gl,
        enun='Con los saldos del ejemplo 2.1: a) ¿alcanza el efectivo para pagar todo el pasivo hoy? b) ¿Las cuentas por cobrar comerciales superan a las cuentas por pagar comerciales? c) ¿Por qué se registra el agua si no se pagó? d) ¿Habría utilidad en la venta h) si se vendía a 18&nbsp;000?',
        sol=paso(1, 'Saldos') + f'\n<p>Efectivo {S(ex2["ef"])}; pasivo total {S(ex2.totals()[1])}; cuentas por cobrar {S(ex2["cxc"])}; cuentas por pagar comerciales {S(ex2["cxp"])}.</p>\n' +
            paso(2, 'Responder') + f'\n<ul><li>a) Sí: {S(ex2["ef"])} &gt; {S(ex2.totals()[1])}.</li><li>b) No: {S(ex2["cxc"])} &lt; {S(ex2["cxp"])}.</li><li>c) Por el principio de devengado: el agua se consumió en agosto.</li><li>d) No: esa mercadería costó 20&nbsp;000; a 18&nbsp;000 habría una pérdida de 2&nbsp;000.</li></ul>',
        resp='a) Sí. b) No. c) Devengado. d) No, pérdida de S/&nbsp;2&nbsp;000.'))
    c = Case(names={'eqc': 'Equipos de cómputo', 'cxp': 'Cuentas por pagar'})
    c.op(1, 'Aporte en efectivo.', ef=30000, cap=30000)
    c.op(2, 'Útiles de oficina al crédito.', util=400, cxp=400)
    c.op(3, 'Computadora al contado.', eqc=6000, ef=-6000)
    c.op(4, 'Asesorías cobradas.', {'ra': 'ing'}, ef=3500, ra=3500)
    c.op(5, 'Pago parcial de los útiles.', ef=-250, cxp=-250)
    c.op(6, 'Asesorías al crédito.', {'ra': 'ing'}, cxc=2800, ra=2800)
    c.op(7, 'Cobro parcial.', ef=2000, cxc=-2000)
    c.op(8, 'Sueldos 1 800 y alquiler 900 pagados.', {'ra': 'gas'}, ef=-2700, ra=-2700)
    g, gl = G(4)
    out.append(article('ex', 'ex-ec4-1', '4.1', 'Estudio contable: otra empresa de servicios', 1, teo='t-ec-plant', goto=g, golabel=gl,
        enun='1) La dueña aporta 30&nbsp;000 en efectivo. 2) Compra útiles de oficina por 400 al crédito. 3) Compra una computadora al contado por 6&nbsp;000. 4) Presta asesorías y cobra 3&nbsp;500. 5) Paga 250 de la deuda de los útiles. 6) Presta asesorías por 2&nbsp;800 al crédito. 7) Cobra 2&nbsp;000 de esas asesorías. 8) Paga sueldos 1&nbsp;800 y alquiler 900.',
        sol=paso(1, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(2, 'Comprobar') + '\n' + c.check_table(),
        resp=f'Activo = pasivo + patrimonio = {S(c.totals()[0])}; resultado {S(c["ra"])}.'))
    c = Case(names={'mue': 'Muebles (estantes)'})
    c.op(1, 'Aporte.', ef=45000, cap=45000)
    c.op(2, 'Prendas por 24 000: mitad contado, mitad crédito.', mer=24000, ef=-12000, cxp=12000)
    c.op(3, 'Publicidad pagada.', {'ra': 'gas'}, ef=-1200, ra=-1200)
    c.op(4, 'Estantes al crédito: Otras cuentas por pagar.', mue=6000, ocxp=6000)
    c.op('5a', 'Venta al contado.', {'ra': 'ing'}, ef=18000, ra=18000)
    c.op('5b', 'Costo.', {'ra': 'ccv'}, mer=-12000, ra=-12000)
    c.op(6, 'Pago a proveedores.', ef=-8000, cxp=-8000)
    c.op(7, 'Sueldos pagados.', {'ra': 'gas'}, ef=-2500, ra=-2500)
    c.op('8a', 'Venta de 15 000: 60 % contado, 40 % crédito.', {'ra': 'ing'}, ef=9000, cxc=6000, ra=15000)
    c.op('8b', 'Costo.', {'ra': 'ccv'}, mer=-9000, ra=-9000)
    c.op(9, 'Cobro parcial.', ef=3000, cxc=-3000)
    g, gl = G(5)
    out.append(article('ex', 'ex-ec5-1', '5.1', 'Moda Norte: compras, ventas y cobros', 2, teo='t-ec-plant', goto=g, golabel=gl,
        enun='1) Aporte de 45&nbsp;000 en efectivo. 2) Compra de prendas por 24&nbsp;000, 50 % al contado y 50 % al crédito. 3) Publicidad pagada 1&nbsp;200. 4) Estantes por 6&nbsp;000 al crédito. 5) Venta al contado por 18&nbsp;000 de prendas que costaron 12&nbsp;000. 6) Pago de 8&nbsp;000 de la deuda de 2. 7) Sueldos pagados 2&nbsp;500. 8) Venta por 15&nbsp;000 (60 % contado, 40 % crédito) de prendas que costaron 9&nbsp;000. 9) Cobro de 3&nbsp;000.',
        sol=paso(1, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(2, 'ESF') + '\n' + c.esf('Moda Norte S.A.', 'al 31 de mayo de 2026'),
        resp=f'Total activo {S(c.totals()[0])}; resultado {S(c["ra"])}.'))
    c = Case()
    c.op('01', 'Aporte.', ef=80000, cap=80000)
    c.op('02', 'Alquiler del mes pagado.', {'ra': 'gas'}, ef=-2000, ra=-2000)
    c.op('03', 'Computadoras y muebles al contado.', eqc=6000, mue=3000, ef=-9000)
    c.op('06', 'Polos por 40 000: mitad contado, mitad crédito.', mer=40000, ef=-20000, cxp=20000)
    c.op('15a', 'Venta al crédito: 10 000 × 1.30.', {'ra': 'ing'}, cxc=13000, ra=13000)
    c.op('15b', 'Costo: 25 % × 40 000.', {'ra': 'ccv'}, mer=-10000, ra=-10000)
    c.op('17', 'Pago a proveedores.', ef=-8000, cxp=-8000)
    c.op('23', 'Cobro del 40 % de la venta del 15.', ef=5200, cxc=-5200)
    c.op('28a', 'Venta al contado: 20 000 × 1.20.', {'ra': 'ing'}, ef=24000, ra=24000)
    c.op('28b', 'Costo: 50 % × 40 000.', {'ra': 'ccv'}, mer=-20000, ra=-20000)
    c.op('30', 'Sueldos 4 000 y LAT 900 pagados.', {'ra': 'gas'}, ef=-4900, ra=-4900)
    g, gl = G(6)
    out.append(article('ex', 'ex-ec6-1', '6.1', 'Polos del Sur: ganancia del 30 % y del 20 % sobre el costo', 2, teo='t-ec-plant', goto=g, golabel=gl,
        enun='Día 01: aporte de 80&nbsp;000. Día 02: se paga el alquiler del mes, 2&nbsp;000. Día 03: computadoras 6&nbsp;000 y muebles 3&nbsp;000 al contado. Día 06: polos por 40&nbsp;000, mitad al contado y mitad al crédito. Día 15: venta al crédito del 25 % de los polos ganando 30 % sobre el costo. Día 17: pago de 8&nbsp;000 al proveedor. Día 23: cobro del 40 % de la venta del día 15. Día 28: venta al contado del 50 % de los polos ganando 20 % sobre el costo. Día 30: sueldos 4&nbsp;000 y luz, agua y teléfono 900, pagados.',
        sol=paso(1, 'Precios') + '\n<div class="math">\\[\\text{Día 15: }10\\,000\\times1.30=\\ve{13\\,000}\\qquad\\text{Día 28: }20\\,000\\times1.20=\\ve{24\\,000}\\]</div>\n' + paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(3, 'Comprobar') + '\n' + c.check_table(),
        resp=f'Activo = pasivo + patrimonio = {S(c.totals()[0])}; resultado {S(c["ra"])} (casi cero: los gastos se comieron el margen).'))
    c = Case(names={'eqc': 'Equipos de cómputo'})
    c.op(1, 'Aporte.', ef=30000, cap=30000)
    c.op(2, 'Muebles al contado.', mue=5000, ef=-5000)
    c.op(3, 'Equipos al crédito.', eqc=3000, ocxp=3000)
    c.op(4, 'Mercadería al contado.', mer=6000, ef=-6000)
    c.op(5, 'Mercadería al crédito.', mer=2000, cxp=2000)
    c.op(6, 'Pago de los equipos.', ef=-3000, ocxp=-3000)
    c.op('7a', 'Venta al contado.', {'ra': 'ing'}, ef=900, ra=900)
    c.op('7b', 'Costo.', {'ra': 'ccv'}, mer=-400, ra=-400)
    c.op('8a', 'Venta al crédito.', {'ra': 'ing'}, cxc=1200, ra=1200)
    c.op('8b', 'Costo.', {'ra': 'ccv'}, mer=-500, ra=-500)
    c.op(9, 'Cobro de la mitad.', ef=600, cxc=-600)
    c.op(10, 'Pago de la mitad de la compra 5.', ef=-1000, cxp=-1000)
    g, gl = G(7)
    out.append(article('ex', 'ex-ec7-1', '7.1', 'Patitas S.A.C.: el primer mes', 1, teo='t-ec-plant', goto=g, golabel=gl,
        enun='1) Aporte de 30&nbsp;000. 2) Muebles al contado 5&nbsp;000. 3) Equipos de cómputo al crédito 3&nbsp;000. 4) Mercadería al contado 6&nbsp;000. 5) Mercadería al crédito 2&nbsp;000. 6) Se pagan los equipos. 7) Venta al contado por 900; la mercadería costó 400. 8) Venta al crédito por 1&nbsp;200; costó 500. 9) El cliente paga la mitad. 10) Se paga la mitad de la compra 5.',
        sol=paso(1, 'La plantilla') + '\n' + c.plantilla() + '\n' + paso(2, 'Comprobar') + '\n' + c.check_table(),
        resp=f'Activo = pasivo + patrimonio = {S(c.totals()[0])}; Mercadería {S(c["mer"])}; resultado {S(c["ra"])}.'))
    return out


# =================================================================== SOLUCIONARIOS
def solucionarios():
    out = []
    # ---- 2026-1 P2
    c = Case(names={'eqc': 'Equipos informáticos', 'prcp': 'Préstamo por pagar', 'ocxp': 'Cuentas por pagar diversas', 'segcp': 'Seguro pagado por adelantado',
                    'da_eqc': 'Depreciación acumulada de equipos', 'mue': 'Muebles y enseres'})
    c.op(1, 'Aportes: efectivo, muebles, equipos y mercadería.', ef=150000, mue=30000, eqc=50000, mer=20000, cap=250000)
    c.op(2, 'Mercadería por 90 000: 30 % contado (27 000), 70 % pendiente.', mer=90000, ef=-27000, cxp=63000)
    c.op(3, 'Derecho de marca al contado (24 meses).', marca=12000, ef=-12000)
    c.op(4, 'Préstamo a 12 meses: pasivo corriente; intereses recién desde el mes 13.', ef=70000, prcp=70000)
    c.op(5, 'Seguro anual pagado por adelantado.', segcp=12000, ef=-12000)
    c.op(6, 'Entrega a rendir cuentas al gerente comercial.', earc=9500, ef=-9500)
    c.op(7, 'Mercadería al contado.', mer=40000, ef=-40000)
    c.op('8a', 'Venta al crédito.', {'ra': 'ing'}, cxc=65000, ra=65000)
    c.op('8b', 'Costo: 30 % × 90 000.', {'ra': 'ccv'}, mer=-27000, ra=-27000)
    c.op(9, 'Salarios de agosto, se pagan el 2 de septiembre.', {'ra': 'gas'}, sue=16000, ra=-16000)
    c.op(10, 'Recibo de agua pendiente.', {'ra': 'gas'}, ocxp=1350, ra=-1350)
    c.op('11a', 'Depreciación de muebles: (30 000 − 3 000) ÷ 5 ÷ 12.', {'ra': 'gas'}, da_mue=-450, ra=-450)
    c.op('11b', 'Depreciación de equipos: (50 000 − 2 000) × 25 % ÷ 12.', {'ra': 'gas'}, da_eqc=-1000, ra=-1000)
    c.op('11c', 'Amortización de la marca: 12 000 ÷ 24.', {'ra': 'gas'}, am_marca=-500, ra=-500)
    c.op('11d', 'Seguro consumido en agosto: 12 000 ÷ 12.', {'ra': 'gas'}, segcp=-1000, ra=-1000)
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g261">Ciclo 2026-1</h2>\n')
    out.append(article('sl', 'sl-ec-1', '1', 'Universal Pacífico: el primer mes de operaciones', 2, '<span class="chip src">PC1 2026-1 · Preg. 2 (10 pts)</span>', teo='t-ec-plant t-esf-dep t-esf-adel', goto='ec2', golabel='Parecido al ejercicio 2 →',
        enun='Universal Pacífico S.A.C. inició operaciones el 1 de agosto de 2026. 1) Aportes: efectivo S/&nbsp;150,000; muebles y enseres S/&nbsp;30,000; equipos informáticos S/&nbsp;50,000; mercaderías S/&nbsp;20,000. 2) El 2/08 compró mercadería por S/&nbsp;90,000 pagando el 30 % al contado; el saldo quedó pendiente. 3) El 3/08 adquirió al contado un derecho de marca por S/&nbsp;12,000, vigencia 24 meses. 4) El 4/08 obtiene un préstamo bancario por S/&nbsp;70,000 con vencimiento en 12 meses; los intereses se devengan y pagan a partir del décimo tercer mes. 5) El 5/08 pagó por adelantado un seguro anual por S/&nbsp;12,000. 6) Entregó S/&nbsp;9,500 al gerente comercial para evaluar una nueva sucursal; rendirá cuentas el mes siguiente. 7) Compró mercadería por S/&nbsp;40,000 al contado. 8) Vendió al crédito el 30 % de la mercadería del 2 de agosto por S/&nbsp;65,000. 9) Los salarios del mes, S/&nbsp;16,000, se pagarán el 2 de septiembre. 10) Recibo de agua por S/&nbsp;1,350, pendiente. No se calcula impuesto a la renta ni reserva legal. Muebles: 5 años, rescate S/&nbsp;3,000. Equipos: 25 % anual, rescate S/&nbsp;2,000. Marca: 2 años. Se pide el estado de situación financiera.',
        warn='<b>Sobre el enunciado:</b> pide el ESF «al 31 de diciembre del 2026», pero el caso es del primer mes y el solucionario lo arma <b>al 31 de agosto de 2026</b> (un mes de depreciación, de seguro y de marca). Lo resolvemos al 31 de agosto, como el solucionario.',
        sol=paso(1, 'Depreciación, amortización y seguro de un mes') + '\n' + dep_table([
            ('Muebles y enseres', 30000, 3000, '5 años', 5400, 450, 1, 450), ('Equipos informáticos', 50000, 2000, '25 % anual', 12000, 1000, 1, 1000), ('Derecho de marca', 12000, 0, '24 meses', 6000, 500, 1, 500)]) +
            '\n<p>El seguro anual (12&nbsp;000) se consume a 1&nbsp;000 por mes: queda 11&nbsp;000 por adelantado, todo de corto plazo (vence antes de 12 meses).</p>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'El estado de situación financiera') + '\n' + c.esf('Universal Pacífico S.A.C.', 'al 31 de agosto de 2026') +
            '\n<p>El préstamo vence en 12 meses: es <b>pasivo corriente</b>. No hay intereses porque recién se devengan desde el mes 13. La venta fue al crédito: sube Cuentas por cobrar, no Efectivo.</p>',
        resp=f'Efectivo {S(c["ef"])}; Resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))

    # ---- 2026-0 Parte II
    c = Case(names={'invlp': 'Inversión de largo plazo', 'ocxp': 'Otras cuentas por pagar', 'ra': 'Utilidades retenidas', 'eqc': 'Equipos de cómputo'})
    c.op('1', '01/01 Aportes: efectivo, mercaderías, muebles y vehículos.', ef=50000, mer=120000, mue=45000, veh=35000, cap=250000)
    c.op('2', '01/01 Alquiler por 3 años pagado por adelantado (600 por mes).', alqcp=7200, alqlp=14400, ef=-21600)
    c.op('3', 'Alquiler consumido enero-marzo: 3 × 600.', {'ra': 'gas'}, alqlp=-1800, ra=-1800)
    c.op('4', '05/01 Venta de 20 000 unidades a S/ 10: 60 % contado, 40 % crédito.', {'ra': 'ing'}, ef=120000, cxc=80000, ra=200000)
    c.op('5', 'Costo: 20 000 × S/ 6.', {'ra': 'ccv'}, mer=-120000, ra=-120000)
    c.op('6', '15/01 Mercadería por 12 000: 50 % contado, 50 % crédito.', mer=12000, ef=-6000, cxp=6000)
    c.op('7', '25/01 Cobro de toda la cuenta por cobrar.', ef=80000, cxc=-80000)
    c.op('8', '30/01 Computadora al contado.', eqc=3000, ef=-3000)
    c.op('9', '08/02 Acciones como inversión de largo plazo.', invlp=25000, ef=-25000)
    c.op('10', '08/02 Aporte adicional.', ef=20000, cap=20000)
    c.op('11', '01/03 Seguro por 20 meses (200 por mes).', segcp=2400, seglp=1600, ef=-4000)
    c.op('12', 'Seguro consumido en marzo.', {'ra': 'gas'}, seglp=-200, ra=-200)
    c.op('13', '14/03 Entrega a rendir cuentas.', earc=1200, ef=-1200)
    c.op('14', '25/03 Rinde exactamente lo recibido: gasto de viaje.', {'ra': 'gas'}, earc=-1200, ra=-1200)
    c.op('15', '30/03 Honorarios profesionales pagados.', {'ra': 'gas'}, ef=-2400, ra=-2400)
    c.op('16', 'LAT de 120 por mes: enero y febrero pagados, marzo pendiente.', {'ra': 'gas'}, ef=-240, ocxp=120, ra=-360)
    c.op('17', 'Sueldos de 3 500 por mes, pagados.', {'ra': 'gas'}, ef=-10500, ra=-10500)
    c.op('18', 'Depreciación muebles: 45 000 × 10 % × 3/12.', {'ra': 'gas'}, da_mue=-1125, ra=-1125)
    c.op('19', 'Depreciación vehículos: 35 000 × 20 % × 3/12.', {'ra': 'gas'}, da_veh=-1750, ra=-1750)
    c.op('20', 'Depreciación computadora: 3 000 × 25 % × 2/12 (febrero y marzo).', {'ra': 'gas'}, da_eqc=-125, ra=-125)
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g260">Ciclo 2026-0</h2>\n')
    out.append(article('sl', 'sl-ec-2', '2', 'Comercial Far Far: un trimestre con alquiler y seguro adelantados', 3, '<span class="chip src">PC1 2026-0 · Parte II (13 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep', goto='ec2', golabel='Parecido al ejercicio 2 →',
        enun='Comercial Far Far S.A.C. (útiles de oficina) inició operaciones el 01/01/2026. 01/01: los socios aportaron efectivo S/&nbsp;50,000, mercaderías S/&nbsp;120,000, muebles y enseres S/&nbsp;45,000 y vehículos S/&nbsp;35,000. 01/01: alquila un inmueble por 3 años y paga por adelantado S/&nbsp;21,600. 05/01: vende 20,000 unidades a S/&nbsp;10 cada una, 60 % al contado y 40 % al crédito; costo unitario S/&nbsp;6. 15/01: compra mercaderías por S/&nbsp;12,000 (50 % al contado y 50 % al crédito). 25/01: cobra la totalidad de las cuentas por cobrar del 05/01. 30/01: compra una computadora al contado por S/&nbsp;3,000, sin valor de rescate. 08/02: compra acciones como inversión de largo plazo por S/&nbsp;25,000, al contado. 08/02: aporte adicional de S/&nbsp;20,000 en efectivo. 01/03: póliza de seguro por 20 meses, prima S/&nbsp;4,000. 14/03: el gerente de marketing recibe S/&nbsp;1,200 para un viaje; el 25/03 rinde exactamente ese importe con facturas. 30/03: paga al contado servicios profesionales por S/&nbsp;2,400. Además: luz, agua y teléfono S/&nbsp;120 mensuales que se pagan el mes siguiente; sueldos S/&nbsp;3,500 mensuales que se pagan al final del mes; depreciación anual: muebles 10 %, vehículos 20 %, equipos de cómputo 25 %. No hay impuesto a la renta ni reserva legal. El alquiler y el seguro rigen de inmediato. Elabore el ESF al 31 de marzo de 2026, debidamente clasificado.',
        sol=paso(1, 'Los adelantados: cuánto se consume y cuánto queda') + '\n<ul><li>Alquiler: \\(21\\,600\\div36=600\\) por mes. Consumido enero-marzo: 1&nbsp;800. Quedan 19&nbsp;800: los próximos 12 meses (\\(12\\times600=7\\,200\\)) son <b>corto plazo</b> y el resto (12&nbsp;600) <b>largo plazo</b>.</li>'
            '<li>Seguro: \\(4\\,000\\div20=200\\) por mes. Consumido marzo: 200. Quedan 3&nbsp;800: CP \\(12\\times200=2\\,400\\), LP 1&nbsp;400.</li></ul>\n'
            '<p>El solucionario parte el pago en CP y LP desde el inicio y descuenta el gasto de la parte LP; el saldo final es el mismo: 7&nbsp;200 CP y 12&nbsp;600 LP (alquiler), 2&nbsp;400 CP y 1&nbsp;400 LP (seguro).</p>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'El ESF al 31 de marzo') + '\n' + c.esf('Comercial Far Far S.A.C.', 'al 31 de marzo de 2026'),
        resp=f'Efectivo {S(c["ef"])}; Utilidades retenidas {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))

    # ---- 2025-2 P2
    c = Case(names={'inv': 'Inversiones de corto plazo', 'est': 'Estimación de cuentas de cobranza dudosa', 'earc': 'Entregas a rendir cuentas'})
    c.ini(ef=933120, inv=8640, cxc=201600, est=-28800, mer=414720, pubcp=14400, sue=17280, cxp=224640, cap=1055520, rl=41760, ra=204480)
    c.op(1, '07/01 Cobro del 30 % de las cuentas por cobrar: 30 % × 201 600.', ef=60480, cxc=-60480)
    c.op(2, '15/01 Pago del 20 % de las cuentas por pagar: 20 % × 224 640.', ef=-44928, cxp=-44928)
    c.op(3, '01/02 Maquinaria al crédito: Otras cuentas por pagar.', maq=90000, ocxp=90000)
    c.op('3.1', 'Depreciación febrero-junio: 90 000 × 90 % ÷ 10 ÷ 12 × 5.', {'ra': 'gas'}, da_maq=-3375, ra=-3375)
    c.op(4, '16/02 Mercadería 70 000: 40 % contado, 60 % crédito.', mer=70000, ef=-28000, cxp=42000)
    c.op(5, '20/03 Entrega a rendir cuentas al gerente.', earc=6000, ef=-6000)
    c.op(6, '05/04 Rinde 4 500 en comprobantes y devuelve 1 000: faltan 500, que debe a la empresa.', {'ra': 'gas'}, earc=-6000, ef=1000, cxcp=500, ra=-4500)
    c.op(7, '23/04 Acciones para vender en el corto plazo.', inv=4000, ef=-4000)
    c.op(8, '30/05 Adelanto de un cliente: pasivo (se debe la mercadería).', ef=50000, antc=50000)
    c.op(9, 'Publicidad devengada: 600 × 6.', {'ra': 'gas'}, pubcp=-3600, ra=-3600)
    c.op(10, 'Luz, agua y teléfono pagados cada mes: 1 200 × 6.', {'ra': 'gas'}, ef=-7200, ra=-7200)
    c.op(11, 'Pago de los sueldos de diciembre (saldo inicial).', ef=-17280, sue=-17280)
    c.op('11.1', 'Sueldos de enero a junio (6 × 17 280); se pagan enero-mayo, junio queda por pagar.', {'ra': 'gas'}, ef=-86400, sue=17280, ra=-103680)
    c.op(12, 'Ventas del semestre: 60 % contado, 40 % crédito.', {'ra': 'ing'}, ef=360000, cxc=240000, ra=600000)
    c.op('12.1', 'Costo de ventas.', {'ra': 'ccv'}, mer=-250000, ra=-250000)
    est_fin = r2(c['cxc'] * 0.10)
    c.op(13, f'Estimación: 10 % × {nf(c["cxc"])} = {nf(est_fin)}; ya había 28 800, el gasto es la diferencia.', {'ra': 'gas'}, est=-(est_fin - 28800), ra=-(est_fin - 28800))
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g252">Ciclo 2025-2</h2>\n')
    out.append(article('sl', 'sl-ec-3', '3', 'Mi Primera PC: un semestre desde un ESF inicial', 3, '<span class="chip src">PC1 2025-2 · Preg. 2 (15 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep', goto='ec5', golabel='Parecido al ejercicio 5 →',
        enun='Se pide el ESF de Mi Primera PC S.A.C. al 30 de junio de 2025. ESF al 31/12/2024: Efectivo 933,120; Inversiones de CP 8,640; Cuentas por cobrar comerciales 201,600; Estimación de cobranza dudosa (28,800); Mercadería 414,720; Publicidad pagada por adelantado CP 14,400; Sueldos por pagar 17,280; Cuentas por pagar comerciales 224,640; Capital social 1,055,520; Reserva legal 41,760; Resultados acumulados 204,480. Operaciones de enero a junio: 1) 07/01 nos cancelan el 30 % de las cuentas por cobrar. 2) 15/01 se paga el 20 % de las cuentas por pagar. 3) 01/02 maquinaria y equipos por S/&nbsp;90,000 al crédito; vida útil 10 años, rescate 10 %. 4) 16/02 mercadería por S/&nbsp;70,000, 40 % al contado y 60 % al crédito. 5) 20/03 se entregan S/&nbsp;6,000 al gerente general para un viaje. 6) 05/04 el gerente rinde comprobantes por S/&nbsp;4,500 y devuelve S/&nbsp;1,000. 7) 23/04 acciones por S/&nbsp;4,000 para venderlas en el corto plazo. 8) 30/05 adelanto de un cliente por S/&nbsp;50,000 por un pedido que se entregará en julio. 9) La publicidad pagada por adelantado se devenga a S/&nbsp;600 mensuales. 10) Luz, agua y teléfono: S/&nbsp;1,200 mensuales, pagados el último día de cada mes. 11) Sueldos: S/&nbsp;17,280 mensuales, pagados el primer día útil del mes siguiente. 12) Ventas del semestre: S/&nbsp;600,000, 60 % al contado; costo de ventas S/&nbsp;250,000. La estimación de cobranza dudosa final debe ser el 10 % de las cuentas por cobrar finales. (Solo las columnas Efectivo y Resultados acumulados de la plantilla tienen puntaje.)',
        sol=paso(1, 'Leer las trampas') + '\n<ul><li>El gerente recibió 6&nbsp;000, sustentó 4&nbsp;500 y devolvió 1&nbsp;000: \\(6\\,000-4\\,500-1\\,000=500\\) que <b>no</b> devolvió → Cuentas por cobrar al personal.</li>'
            '<li>Los sueldos se pagan al mes siguiente: en enero se paga el sueldo de diciembre (el saldo inicial) y al 30 de junio queda pendiente el de junio.</li>'
            '<li>El adelanto del cliente no es venta todavía: es pasivo (Anticipo de clientes).</li>'
            '<li>Maquinaria al crédito → Otras cuentas por pagar; depreciación de febrero a junio = 5 meses.</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'El ESF al 30 de junio') + '\n' + c.esf('Mi Primera PC S.A.C.', 'al 30 de junio de 2025'),
        resp=f'Efectivo {S(c["ef"])}; Resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))

    # ---- 2025-1 P2
    c = Case(names={'inv': 'Inversiones de corto plazo', 'est': 'Estimación de cuentas de cobranza dudosa'})
    c.ini(ef=777600, inv=7200, cxc=168000, est=-24000, mer=345600, pubcp=12000, sue=14400, cxp=187200, cap=879600, rl=34800, ra=170400)
    c.op(1, '02/10 Cobro del 30 % del saldo inicial de cuentas por cobrar.', ef=50400, cxc=-50400)
    c.op(2, '10/10 Entrega a rendir cuentas al gerente.', earc=5000, ef=-5000)
    c.op(3, '18/10 Mercadería 60 000: 60 % contado, 40 % crédito.', mer=60000, ef=-36000, cxp=24000)
    c.op(4, '01/11 Maquinaria al crédito.', maq=70000, ocxp=70000)
    c.op('4.1', 'Depreciación noviembre-diciembre: 70 000 × 90 % ÷ 10 ÷ 12 × 2.', {'ra': 'gas'}, da_maq=-1050, ra=-1050)
    c.op(5, '04/11 Rinde 4 000 y devuelve 500: faltan 500.', {'ra': 'gas'}, earc=-5000, ef=500, cxcp=500, ra=-4000)
    c.op(6, 'Pago del sueldo de septiembre (saldo inicial).', ef=-14400, sue=-14400)
    c.op('6.1', 'Sueldos oct.-dic. (3 × 15 000): se pagan octubre y noviembre; diciembre queda pendiente.', {'ra': 'gas'}, ef=-30000, sue=15000, ra=-45000)
    c.op(7, 'Luz, agua y teléfono pagados: 900 × 3.', {'ra': 'gas'}, ef=-2700, ra=-2700)
    c.op(8, 'Publicidad devengada: 400 × 3.', {'ra': 'gas'}, pubcp=-1200, ra=-1200)
    c.op(9, 'Ventas del trimestre: 60 % contado, 40 % crédito.', {'ra': 'ing'}, ef=300000, cxc=200000, ra=500000)
    c.op('9.1', 'Costo de ventas.', {'ra': 'ccv'}, mer=-210000, ra=-210000)
    est_fin = r2(c['cxc'] * 0.10)
    c.op(10, f'Estimación: 10 % × {nf(c["cxc"])} = {nf(est_fin)}; el gasto es la diferencia con 24 000.', {'ra': 'gas'}, est=-(est_fin - 24000), ra=-(est_fin - 24000))
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g251">Ciclo 2025-1</h2>\n')
    out.append(article('sl', 'sl-ec-4', '4', 'Mi Primera PC: el último trimestre de 2024', 3, '<span class="chip src">PC1 2025-1 · Preg. 2 (15 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep', goto='sl-ec-3', golabel='Mismo formato que 2025-2 ↑',
        enun='Se pide el ESF de Mi Primera PC S.A.C. al 31 de diciembre de 2024. ESF al 30/09/2024: Efectivo 777,600; Inversiones de CP 7,200; Cuentas por cobrar comerciales 168,000; Estimación (24,000); Mercadería 345,600; Publicidad pagada por adelantado CP 12,000; Sueldos por pagar 14,400; Cuentas por pagar comerciales 187,200; Capital social 879,600; Reserva legal 34,800; Resultados acumulados 170,400. Operaciones de octubre a diciembre: 1) 02/10 nos cancelan el 30 % del saldo inicial de cuentas por cobrar. 2) 10/10 se entregan S/&nbsp;5,000 al gerente para un viaje. 3) 18/10 mercadería por S/&nbsp;60,000, 60 % al contado y 40 % al crédito. 4) 01/11 maquinaria por S/&nbsp;70,000 al crédito; vida útil 10 años, rescate 10 %. 5) 04/11 el gerente presenta comprobantes por S/&nbsp;4,000 y devuelve S/&nbsp;500. 6) Sueldos: S/&nbsp;15,000 mensuales, pagados el primer día útil del mes siguiente. 7) Luz, agua y teléfono: S/&nbsp;900 mensuales, pagados el último día de cada mes. 8) Publicidad pagada por adelantado: se devenga S/&nbsp;400 mensuales. 9) Ventas del trimestre: S/&nbsp;500,000, 60 % al contado; costo de ventas S/&nbsp;210,000. La estimación final debe ser el 10 % de las cuentas por cobrar finales.',
        sol=paso(1, 'Lo mismo que en 2025-2, con otras cifras') + '\n<p>El sueldo de septiembre (14&nbsp;400) se paga en octubre; el de diciembre (15&nbsp;000) queda por pagar. El gerente debe 500. La estimación se ajusta a 10 % del saldo final.</p>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'El ESF al 31 de diciembre') + '\n' + c.esf('Mi Primera PC S.A.C.', 'al 31 de diciembre de 2024'),
        resp=f'Efectivo {S(c["ef"])}; Resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # ---- 2025-0 Parte I
    c = Case(names={'da_inm': 'Depreciación acumulada de inmueble', 'da_mue': 'Depreciación acumulada de muebles y enseres', 'inm': 'Inmueble', 'ter': 'Terreno'})
    c.op(1, '01/01 Aportes de los accionistas: efectivo, terreno e inmueble.', ef=450000, ter=100000, inm=250000, cap=800000)
    c.op(2, '01/01 Muebles y enseres al contado.', mue=50000, ef=-50000)
    c.op(3, '05/01 Mercadería: 20 % al contado, 80 % al crédito.', mer=280000, ef=-56000, cxp=224000)
    c.op('4a', '01/02 Seguro de 2 años (19 200 ÷ 24 = 800 por mes): 12 meses CP y 12 meses LP.', segcp=9600, seglp=9600, ef=-19200)
    c.op('4b', 'Seguro consumido febrero-diciembre: 11 × 800. Lo que queda (10 400) es 9 600 de 2025 (CP) y 800 de enero de 2026 (LP).', {'ra': 'gas'}, seglp=-8800, ra=-8800)
    c.op('5a', '20/02 Venta al contado.', {'ra': 'ing'}, ef=126000, ra=126000)
    c.op('5b', 'Ganancia del 40 % sobre el costo: 126 000 ÷ 1.40.', {'ra': 'ccv'}, mer=-90000, ra=-90000)
    c.op('6a', '01/04 Préstamo de 36 000 en 24 cuotas mensuales de 1 500: 12 cuotas CP y 12 LP.', ef=36000, prcp=18000, prlp=18000)
    c.op('6b', 'Cuotas de abril a diciembre: 9 × 1 500. Las 12 cuotas de 2025 siguen en CP; baja el LP.', ef=-13500, prlp=-13500)
    c.op('6c', 'Intereses abril-diciembre: 9 × 40.', {'ra': 'gas'}, ef=-360, ra=-360)
    c.op('7a', '05/11 Venta: 50 % contado, 50 % crédito.', {'ra': 'ing'}, ef=105000, cxc=105000, ra=210000)
    c.op('7b', 'Costo: 210 000 ÷ 1.40.', {'ra': 'ccv'}, mer=-150000, ra=-150000)
    c.op(8, 'Sueldos: 12 × 15 000; se pagan el mes siguiente, así que se pagaron enero-noviembre y diciembre queda por pagar.', {'ra': 'gas'}, ef=-165000, sue=15000, ra=-180000)
    c.op('9a', 'Depreciación del inmueble: 250 000 ÷ 25.', {'ra': 'gas'}, da_inm=-10000, ra=-10000)
    c.op('9b', 'Depreciación de muebles y enseres: 50 000 ÷ 10.', {'ra': 'gas'}, da_mue=-5000, ra=-5000)
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g250">Ciclo 2025-0</h2>\n')
    out.append(article('sl', 'sl-ec-5', '5', 'V &amp; V: el primer año completo, sin impuesto', 2, '<span class="chip src">PC1 2025-0 · Parte I (10 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep t-esf-pas', goto='ec5', golabel='Parecido al ejercicio 5 →',
        enun='La empresa V &amp; V S.A. comercializa al por mayor rubores líquidos e inició sus operaciones en enero de 2024. Elabore el ESF del periodo 2024 con estas transacciones: 1) 01/01 los accionistas aportan efectivo S/&nbsp;450,000, un terreno de S/&nbsp;100,000 y un inmueble de S/&nbsp;250,000 (vida útil 25 años, sin valor de rescate). 2) 01/01 se compran al contado muebles y enseres por S/&nbsp;50,000 (vida útil 10 años, sin rescate). 3) 05/01 mercadería por S/&nbsp;280,000: 20 % al contado y el resto al crédito. 4) 01/02 se paga por adelantado un seguro de S/&nbsp;19,200 que cubre dos años. 5) 20/02 primera venta por S/&nbsp;126,000, 100 % al contado; el margen de ganancia es del 40 % sobre el costo. 6) 01/04 préstamo bancario de S/&nbsp;36,000, pagadero en cuotas mensuales durante 2 años, al final de cada mes, más un interés mensual de S/&nbsp;40. 7) 05/11 venta por S/&nbsp;210,000, 50 % al contado y 50 % al crédito, con 40 % de ganancia sobre el costo. 8) Los sueldos son S/&nbsp;15,000 mensuales y se pagan el primer día útil del mes siguiente. No se aplica el impuesto a la renta ni la reserva legal.',
        sol=paso(1, 'Leer el enunciado') + '\n<ul><li>Un seguro de 2 años y un préstamo de 2 años: al cierre, cada uno se parte en corto y largo plazo.</li><li>«Se pagan el primer día útil del mes siguiente»: el sueldo de diciembre queda por pagar.</li><li>Ganancia del 40 % sobre el costo: costo = venta ÷ 1.40.</li></ul>\n' +
            paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(3, 'El ESF') + '\n' + c.esf('V &amp; V S.A.', 'al 31 de diciembre de 2024'),
        resp=f'Efectivo {S(c["ef"])}; resultados acumulados {nf(c["ra"])} (pérdida, por los sueldos); total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # ---- 2024-2 P2
    c = Case(names={'est': 'Estimación de cobranza dudosa', 'maq': 'Maquinaria y equipo', 'da_maq': 'Depreciación acumulada de maquinaria y equipo'})
    c.ini(ef=648000, inv=6000, cxc=140000, est=-20000, mer=288000, pubcp=10000, sue=12000, cxp=156000, cap=733000, rl=29000, ra=142000)
    c.op(1, '02/04 Cobro del 40 % del saldo inicial de cuentas por cobrar: 40 % × 140 000.', ef=56000, cxc=-56000)
    c.op(2, '10/04 Entrega a rendir al gerente.', earc=7000, ef=-7000)
    c.op(3, '18/04 Mercadería: 60 % contado, 40 % crédito.', mer=70000, ef=-42000, cxp=28000)
    c.op('4a', '01/05 Maquinaria al crédito (no es mercadería: Otras cuentas por pagar).', maq=50000, ocxp=50000)
    c.op('4b', 'Depreciación mayo-junio: (50 000 − 8 000) ÷ 10 ÷ 12 = 350 por mes × 2.', {'ra': 'gas'}, da_maq=-700, ra=-700)
    c.op(5, '04/05 El gerente rinde 4 000 en comprobantes y devuelve 1 500; los otros 1 500 los debe.', {'ra': 'gas'}, earc=-7000, ef=1500, cxcp=1500, ra=-4000)
    c.op('6a', '01/04 Se paga el sueldo de marzo (saldo inicial).', ef=-12000, sue=-12000)
    c.op('6b', 'Sueldos abril-junio: 3 × 12 000; se pagan abril y mayo, junio queda por pagar.', {'ra': 'gas'}, ef=-24000, sue=12000, ra=-36000)
    c.op(7, 'Luz, agua y teléfono: 3 × 800, pagados cada mes.', {'ra': 'gas'}, ef=-2400, ra=-2400)
    c.op(8, 'Publicidad devengada: 3 × 300.', {'ra': 'gas'}, pubcp=-900, ra=-900)
    c.op('9a', 'Ventas del trimestre: 70 % contado, 30 % crédito.', {'ra': 'ing'}, ef=294000, cxc=126000, ra=420000)
    c.op('9b', 'Costo de ventas.', {'ra': 'ccv'}, mer=-180000, ra=-180000)
    est_fin = r2(c['cxc'] * 0.10)
    c.op(10, f'Estimación: 10 % × {nf(c["cxc"])} = {nf(est_fin)}; había 20 000 → gasto 1 000.', {'ra': 'gas'}, est=-(est_fin - 20000), ra=-(est_fin - 20000))
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g242">Ciclo 2024-2</h2>\n')
    out.append(article('sl', 'sl-ec-6', '6', 'Mi PC 1: el segundo trimestre de 2024', 3, '<span class="chip src">PC1 2024-2 · Preg. 2 (15 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep', goto='sl-ec-4', golabel='Mismo formato que 2025-1 ↑',
        enun='Elabore el ESF de Mi PC 1 S.A.C. al 30 de junio de 2024. ESF al 31/03/2024: Efectivo 648,000; Inversiones de CP 6,000; Cuentas por cobrar comerciales 140,000; Estimación de cobranza dudosa (20,000); Mercadería 288,000; Publicidad pagada por adelantado 10,000; Sueldos por pagar 12,000; Cuentas por pagar comerciales 156,000; Capital social 733,000; Reserva legal 29,000; Resultados acumulados 142,000. Operaciones de abril a junio: 1) 02/04 nos cancelan el 40 % del saldo inicial de cuentas por cobrar comerciales. 2) 10/04 se entregan S/&nbsp;7,000 al gerente general para un viaje. 3) 18/04 mercadería por S/&nbsp;70,000, 60 % al contado y 40 % al crédito. 4) 01/05 maquinaria y equipos diversos por S/&nbsp;50,000 al crédito; vida útil 10 años, valor de rescate S/&nbsp;8,000. 5) 04/05 el gerente presenta comprobantes por S/&nbsp;4,000 y devuelve S/&nbsp;1,500 en efectivo. 6) Los sueldos mensuales son S/&nbsp;12,000 y se pagan el primer día útil del mes siguiente. 7) Luz, agua y teléfono: S/&nbsp;800 mensuales, pagados el último día de cada mes. 8) La publicidad pagada por adelantado se devenga a S/&nbsp;300 mensuales. 9) Ventas del trimestre: S/&nbsp;420,000, 70 % al contado; costo de ventas S/&nbsp;180,000. 10) La estimación final debe ser el 10 % de las cuentas por cobrar finales. No se calcula impuesto a la renta ni reserva legal.',
        sol=paso(1, 'Leer el enunciado') + '\n<ul><li>El gerente recibió 7&nbsp;000, gastó 4&nbsp;000 y devolvió 1&nbsp;500: debe 1&nbsp;500 (Cuentas por cobrar al personal).</li><li>El sueldo de marzo (12&nbsp;000, saldo inicial) se paga en abril; el de junio queda por pagar.</li><li>La maquinaria se compró al crédito: Otras cuentas por pagar.</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'El ESF al 30 de junio') + '\n' + c.esf('Mi PC 1 S.A.C.', 'al 30 de junio de 2024'),
        resp=f'Efectivo {S(c["ef"])}; resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # ---- 2024-1 P2
    c = Case(names={'est': 'Estimación de cobranza dudosa', 'maq': 'Maquinaria y equipo', 'da_maq': 'Depreciación acumulada de maquinaria y equipo', 'alqcp': 'Alquiler pagado por adelantado CP', 'alqlp': 'Alquiler pagado por adelantado LP'})
    c.ini(ef=523100, inv=5000, cxc=116400, est=-23280, mer=240000, alqcp=18000, pubcp=15000, sue=10000, cxp=130300, cap=611250, rl=24200, ra=118470)
    c.op(1, '01/04 Cobro del 30 % del saldo inicial: 30 % × 116 400.', ef=34920, cxc=-34920)
    c.op(2, '08/04 Entrega a rendir al gerente.', earc=9000, ef=-9000)
    c.op(3, '14/04 Mercadería: 75 % contado, 25 % crédito.', mer=62000, ef=-46500, cxp=15500)
    c.op('4a', '01/05 Maquinaria al crédito: Otras cuentas por pagar.', maq=40000, ocxp=40000)
    c.op('4b', 'Depreciación mayo-junio: (40 000 − 10 000) ÷ 10 ÷ 12 = 250 por mes × 2.', {'ra': 'gas'}, da_maq=-500, ra=-500)
    c.op(5, '05/05 Rinde: 5 000 son gasto de la empresa; el paseo familiar (1 200) no lo es, lo debe el gerente; devuelve 2 800.', {'ra': 'gas'}, earc=-9000, ef=2800, cxcp=1200, ra=-5000)
    c.op('6a', 'Alquiler antiguo: los 18 000 cubren abril y mayo (vence el 31/05).', {'ra': 'gas'}, alqcp=-18000, ra=-18000)
    c.op('6b', '31/05 Nuevo contrato de 2 años (6 000 por mes desde junio): 12 meses CP y 12 LP.', alqcp=72000, alqlp=72000, ef=-144000)
    c.op('6c', 'Alquiler de junio consumido; el CP sigue siendo de 12 meses.', {'ra': 'gas'}, alqlp=-6000, ra=-6000)
    c.op('7a', 'Se paga el sueldo de marzo (saldo inicial).', ef=-10000, sue=-10000)
    c.op('7b', 'Sueldos abril-junio: 3 × 10 000; junio queda por pagar.', {'ra': 'gas'}, ef=-20000, sue=10000, ra=-30000)
    c.op(8, 'Luz, agua y teléfono: 3 × 1 200.', {'ra': 'gas'}, ef=-3600, ra=-3600)
    c.op('9a', 'Ventas del trimestre: 80 % contado, 20 % crédito.', {'ra': 'ing'}, ef=280000, cxc=70000, ra=350000)
    c.op('9b', 'Costo de ventas.', {'ra': 'ccv'}, mer=-160000, ra=-160000)
    est_fin = r2(c['cxc'] * 0.20)
    c.op(10, f'Estimación: 20 % × {nf(c["cxc"])} = {nf(est_fin)}; había 23 280.', {'ra': 'gas'}, est=-(est_fin - 23280), ra=-(est_fin - 23280))
    c.op(11, 'Publicidad devengada: 3 × 200.', {'ra': 'gas'}, pubcp=-600, ra=-600)
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g241">Ciclo 2024-1</h2>\n')
    out.append(article('sl', 'sl-ec-7', '7', 'ABC &amp; XYZ: un paseo que no es gasto y un alquiler que se renueva', 3, '<span class="chip src">PC1 2024-1 · Preg. 2 (15 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep', goto='sl-ec-6', golabel='Mismo formato que 2024-2 ↑',
        enun='Elabore el ESF de ABC &amp; XYZ S.A.C. al cierre del segundo trimestre de 2020 (30 de junio). ESF al 31/03/2020: Efectivo 523,100; Inversiones de CP 5,000; Cuentas por cobrar comerciales 116,400; Estimación de cobranza dudosa (23,280); Mercadería 240,000; Alquileres pagados por adelantado CP 18,000; Publicidad pagada por adelantado CP 15,000; Sueldos por pagar 10,000; Cuentas por pagar comerciales 130,300; Capital social 611,250; Reserva legal 24,200; Resultados acumulados 118,470. Operaciones: 1) 01/04 nos cancelan el 30 % del saldo inicial de cuentas por cobrar. 2) 08/04 se entregan S/&nbsp;9,000 al gerente para un viaje. 3) 14/04 mercadería por S/&nbsp;62,000, 75 % al contado y 25 % al crédito. 4) 01/05 maquinaria por S/&nbsp;40,000 al crédito; vida útil 10 años, rescate S/&nbsp;10,000. 5) 05/05 el gerente presenta S/&nbsp;5,000 de pasajes, hospedaje y alimentación en representación de la empresa y S/&nbsp;1,200 de un paseo turístico de su familia, y devuelve S/&nbsp;2,800. 6) 31/05 vence el contrato de alquiler de las oficinas; se firma uno nuevo por 2 años, pagado al contado: S/&nbsp;144,000. 7) Sueldos: S/&nbsp;10,000 mensuales, pagados el primer día útil del mes siguiente. 8) Luz, agua y teléfono: S/&nbsp;1,200 mensuales, pagados el último día de cada mes. 9) La estimación final debe ser el 20 % de las cuentas por cobrar finales. 10) La publicidad pagada por adelantado se devenga a S/&nbsp;200 mensuales. Las ventas del trimestre fueron S/&nbsp;350,000, 80 % al contado; costo de ventas S/&nbsp;160,000. No se calcula impuesto ni reserva legal.',
        sol=paso(1, 'Las dos trampas') + '\n<ul><li>El paseo de la familia del gerente <b>no es un gasto de la empresa</b>: el gerente lo debe (Cuentas por cobrar al personal 1&nbsp;200).</li><li>El alquiler de 18&nbsp;000 que había al 31/03 era de abril y mayo: se gasta completo. El nuevo (6&nbsp;000 por mes desde junio) se parte en 12 meses CP y el resto LP.</li></ul>\n' +
            paso(2, 'Efecto de cada transacción') + '\n' + c.effects() + '\n' +
            paso(3, 'El ESF al 30 de junio') + '\n' + c.esf('ABC &amp; XYZ S.A.C.', 'al 30 de junio de 2020'),
        resp=f'Efectivo {S(c["ef"])}; resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # ---- 2024-0 P1
    c = Case(names={'veh': 'Vehículo', 'da_veh': 'Depreciación acumulada de vehículo', 'segcp': 'Seguro pagado por adelantado', 'ocxp': 'Cuentas por pagar diversas'})
    c.op(1, '01/12 Aportes: efectivo y un vehículo.', ef=100000, veh=85000, cap=185000)
    c.op(2, '03/12 Mercadería al crédito.', mer=48000, cxp=48000)
    c.op('3a', '05/12 Venta de la mitad de la mercadería: 30 % contado, 70 % crédito.', {'ra': 'ing'}, ef=18000, cxc=42000, ra=60000)
    c.op('3b', 'Costo: la mitad de 48 000.', {'ra': 'ccv'}, mer=-24000, ra=-24000)
    c.op(4, '10/12 Se paga la tercera parte de lo que se debe al proveedor: 48 000 ÷ 3.', ef=-16000, cxp=-16000)
    c.op(5, '13/12 Entrega a rendir al vendedor.', earc=5000, ef=-5000)
    c.op(6, '14/12 Seguro de 12 meses que empieza el 01/01/2024: en diciembre no se consume nada.', segcp=12000, ef=-12000)
    c.op(7, '20/12 Rinde 4 000 (de ellos 160 son gastos personales, que se le cobrarán) y devuelve 1 000.', {'ra': 'gas'}, earc=-5000, ef=1000, cxcp=160, ra=-3840)
    c.op(8, 'Sueldos de diciembre, se pagan el 02/01.', {'ra': 'gas'}, sue=15000, ra=-15000)
    c.op(9, 'Luz, agua y teléfono de diciembre, se pagan el 07/01.', {'ra': 'gas'}, ocxp=4500, ra=-4500)
    c.op(10, 'Depreciación de diciembre: (85 000 − 16 000) ÷ 60 meses.', {'ra': 'gas'}, da_veh=-1150, ra=-1150)
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g240">Ciclo 2024-0</h2>\n')
    out.append(article('sl', 'sl-ec-8', '8', 'Sol y Mar: el primer mes, con un seguro que aún no empieza', 2, '<span class="chip src">PC1 2024-0 · Preg. 1 (10 pts)</span>', teo='t-ec-plant t-esf-adel t-esf-dep', goto='ec5', golabel='Parecido al ejercicio 5 →',
        enun='Usted es el contador de Sol y Mar S.A., que inició operaciones el 1 de diciembre de 2023. Operaciones del mes: 1) 01/12 se constituye con aportes en efectivo de S/&nbsp;100,000 y un vehículo de S/&nbsp;85,000. 2) 03/12 mercadería al crédito por S/&nbsp;48,000. 3) 05/12 se vende a un cliente la mitad de la mercadería adquirida por S/&nbsp;60,000, 30 % al contado y 70 % al crédito. 4) 10/12 se cancela la tercera parte del saldo pendiente con los proveedores. 5) 13/12 se entregan S/&nbsp;5,000 a un vendedor para visitar clientes. 6) 14/12 se pagan S/&nbsp;12,000 por un seguro contra incendios de 12 meses; la cobertura empieza el 1 de enero de 2024. 7) 20/12 el vendedor presenta documentos por S/&nbsp;4,000 y devuelve S/&nbsp;1,000; S/&nbsp;160 de esos documentos son gastos personales y se le cobrarán. 8) Sueldos del mes: S/&nbsp;15,000, que se pagan el 2 de enero de 2024. 9) Luz, agua y teléfono del mes: S/&nbsp;4,500, que se pagan el 7 de enero de 2024. 10) El vehículo tiene vida útil de 5 años y valor de rescate de S/&nbsp;16,000. Emita el ESF al 31 de diciembre de 2023.',
        sol=paso(1, 'Leer el enunciado') + '\n<ul><li>El seguro empieza en enero: al 31/12 sigue completo como activo (12 meses, corriente).</li><li>De los 4&nbsp;000 que rinde el vendedor, 160 no son gastos de la empresa: los debe él (el solucionario los registra en dos filas; el efecto neto es el mismo).</li><li>Sueldos y servicios de diciembre se pagan en enero: son pasivos al 31/12.</li><li>Depreciación de un solo mes: \\((85\\,000-16\\,000)\\div60=1\\,150\\).</li></ul>\n' +
            paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(3, 'El ESF') + '\n' + c.esf('Sol y Mar S.A.', 'al 31 de diciembre de 2023'),
        resp=f'Efectivo {S(c["ef"])}; resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    # ---- 2023-2 P3
    c = Case(names={'soft': 'Software (sistema de facturación)', 'ocxp': 'Cuentas por pagar diversas', 'antp': 'Anticipo a proveedores (nota de crédito)'}, extra=[('am_soft', 'Amortización acumulada de software', 'ANC', 'soft')])
    c.op(1, '01/07 Tres socios aportan 50 000 cada uno.', ef=150000, cap=150000)
    c.op(2, '02/07 Mercadería 75 000 más 3 000 de fletes y seguros para dejarla lista para la venta: todo es costo de la mercadería.', mer=78000, ef=-78000)
    c.op(3, '03/07 Sistema de facturación al crédito (no es mercadería: cuentas por pagar diversas).', soft=20000, ocxp=20000)
    c.op('4a', '05/07 Venta de 130 000: 30 % contado, 70 % crédito.', {'ra': 'ing'}, ef=39000, cxc=91000, ra=130000)
    c.op('4b', 'El costo es el 45 % de la venta.', {'ra': 'ccv'}, mer=-58500, ra=-58500)
    c.op(5, '10/07 Dos laptops al contado.', eqc=9000, ef=-9000)
    c.op(6, '11/07 Se devuelve una laptop; el proveedor da una nota de crédito para la próxima compra: es un anticipo a proveedores.', antp=4500, eqc=-4500)
    c.op(7, '13/07 Se cobra el 50 % de la venta al crédito.', ef=45500, cxc=-45500)
    c.op(8, '17/07 Acciones para especular: corto plazo.', inv=65000, ef=-65000)
    c.op(9, '25/07 Mercadería a pagar en 90 días.', mer=80000, cxp=80000)
    c.op('10a', 'Amortización del software de julio: 20 000 ÷ 48 meses.', {'ra': 'gas'}, am_soft=-r2(20000 / 48), ra=-r2(20000 / 48))
    c.op('10b', 'Depreciación de la laptop de julio: 4 500 ÷ 36 meses.', {'ra': 'gas'}, da_eqc=-125, ra=-125)
    out.append('  <h2 class="ex-group" id="grp-ecuacion-g232">Ciclo 2023-2</h2>\n')
    out.append(article('sl', 'sl-ec-9', '9', 'Café Don Salazar: fletes, una devolución y un software', 2, '<span class="chip src">PC1 2023-2 · Preg. 3 (9.5 pts)</span>', teo='t-ec-plant t-esf-act t-esf-dep', goto='ec2', golabel='Parecido al ejercicio 2 →',
        enun='Café Don Salazar S.A. inició operaciones el 1 de julio de 2023. Elabore su primer ESF, al 31 de julio, registrando las transacciones en la ecuación contable: 1) 01/07 los 3 socios aportan S/&nbsp;50,000 en efectivo cada uno. 2) 02/07 se compra mercadería por S/&nbsp;75,000 y, para dejarla lista para la venta, se pagan además fletes y seguros por S/&nbsp;3,000. 3) 03/07 se adquiere al crédito un sistema de facturación por S/&nbsp;20,000. 4) 05/07 primera venta por S/&nbsp;130,000, 30 % al contado y el resto al crédito; el costo es el 45 % de la venta. 5) 10/07 se compran al contado dos laptops para la oficina, a S/&nbsp;4,500 cada una. 6) 11/07 una laptop estaba en mal estado y se devuelve; el proveedor emite una nota de crédito para usarla el mes siguiente, cuando llegue el nuevo lote. 7) 13/07 se cobra el 50 % de la venta al crédito «del día 05/08/2023». 8) 17/07 se compran acciones para especular por S/&nbsp;65,000. 9) 25/07 mercadería por S/&nbsp;80,000, a pagar en 90 días. 10) El software tiene vigencia de cuatro años y las laptops, vida útil de tres años.',
        warn='<b>Errata del enunciado:</b> la operación 7 dice «la venta al crédito del día 05/08/2023»; es la del <b>05/07</b> (la única venta). El solucionario cobra 50 % × 91&nbsp;000 = 45&nbsp;500.',
        sol=paso(1, 'Leer el enunciado') + '\n<ul><li>Fletes y seguros para dejar lista la mercadería: suman a Mercadería (78&nbsp;000), no son gasto.</li><li>La laptop devuelta con nota de crédito no devuelve dinero: es un saldo a favor con el proveedor (anticipo a proveedores 4&nbsp;500).</li><li>Un mes de amortización y de depreciación: \\(20\\,000\\div48=416.67\\) y \\(4\\,500\\div36=125\\).</li></ul>\n' +
            paso(2, 'La plantilla') + '\n' + c.plantilla() + '\n' +
            paso(3, 'El ESF') + '\n' + c.esf('Café Don Salazar S.A.', 'al 31 de julio de 2023'),
        resp=f'Efectivo {S(c["ef"])}; resultados acumulados {S(c["ra"])}; total activo = pasivo + patrimonio = {S(c.totals()[0])}.'))
    return out


JUMP_EJ = [('ec1', ''), ('ec2', ''), ('ec3', ''), ('ec4', 'warnc'), ('ec5', ''), ('ec6', ''), ('ec7', 'warnc')]
ERRORES = [('1', 'Fila 9: «Letras por pagar»', 'El enunciado dice «Sueldos por pagar». Las dos son pasivo: la respuesta no cambia.'),
           ('3', 'Pregunta a): «a cierre de febrero»', 'El caso es de julio.'),
           ('4 y 7', 'No hay solucionario', 'La solución es nuestra (marcada «Sin solucionario»).')]
