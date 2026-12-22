"""Tema 2 · Balance constructivo (abreviatura bk)."""
from lib import *

L = lambda c, t: '<span class="u u-%s">%s</span>' % (c, t)


def C(c, e, sd=0, sa=0, ad=0, ah=0, d=0, h=0, nueva=False, ra=False):
    return dict(c=c, e=e, sd=sd, sa=sa, ad=ad, ah=ah, d=d, h=h, nueva=nueva, ra=ra)


# ----------------------------------------------------------------- mini hoja de la teoría
def mini():
    cu = [C('Efectivo', 'Act', 20000), C('Mercadería', 'Act', 8000, ad=2000), C('Seguro pagado por adelantado', 'Act', 6000, ah=4000),
          C('Capital social', 'Pn', sa=25000), C('Ventas', 'Ing', sa=30000), C('Compras', 'CCV', 18000, ah=18000), C('Gasto por sueldos', 'Gas', 3000),
          C('Costo de ventas', 'Gas', ad=16000, nueva=True), C('Gasto por seguros', 'Gas', ad=4000, nueva=True)]
    return ws('Ejemplo T1', 'Hoja de trabajo al 31 de diciembre · en soles', cu, ir=0.295, reserva=dict(cap=25000), check_id='bkt1')


TEORIA_A = '''
  <div class="box" id="t-bk-que">
    <h2 class="t-mo">1. ¿Qué es el balance constructivo?</h2>
    <p>El <b>balance constructivo</b> (u «hoja de trabajo») es una <b>ampliación del balance de comprobación que incluye los ajustes</b> realizados al final del período. Permite verificar la exactitud de los saldos antes de preparar los estados financieros: si cada par de columnas suma lo mismo, no se perdió nada en el camino.</p>
    <p>Las columnas del curso (en las PC viene la plantilla):</p>
    ''' + tabla(['Columna', 'Qué va', 'Subcolumnas'], [
        ['Balance de sumas', 'Lo que se cargó y se abonó a cada cuenta en el año', 'Debe · Haber'],
        ['Balance de saldos', 'La diferencia de cada cuenta', 'Saldo deudor · Saldo acreedor'],
        ['Ajustes', 'Los asientos de ajuste, cuenta por cuenta', 'Debe · Haber'],
        ['Saldos ajustados', 'Saldo + ajustes', 'Saldo deudor · Saldo acreedor'],
        ['Estado de resultados', 'Los saldos ajustados de ingresos, gastos y costo', 'Debe · Haber'],
        ['Resultados acumulados', 'Saldo inicial, resultado del año, dividendos y reserva', 'Debe · Haber'],
        ['Estado de situación financiera', 'Activos, pasivos y patrimonio', 'Debe · Haber'],
    ], num_cols=[], sticky=False) + plan([
        'En el balance de saldos cada cuenta tiene <b>un solo</b> saldo: deudor o acreedor, nunca los dos.',
        'Las cuentas que no estaban en el balance y aparecen en los ajustes (Costo de ventas, Sueldos por pagar, Depreciación acumulada…) se agregan <b>debajo</b> del primer subtotal, como en los solucionarios.',
        'Si una suma no cuadra, el error está en esa columna o en las anteriores: revisa antes de seguir.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-bk-que">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-bk-pasos">
    <h2 class="t-na">2. Cómo se arma, paso a paso</h2>
    ''' + steps([
        '<b>Transcribir el balance de comprobación</b> (sumas y saldos). Comprobar que deudor = acreedor.',
        '<b>Registrar los ajustes</b>: cada asiento de ajuste se copia en la columna Ajustes, en la fila de cada cuenta. Las cuentas nuevas van debajo. Comprobar que debe = haber.',
        '<b>Saldos ajustados</b>: saldo deudor + ajustes al debe − ajustes al haber (o al revés para las de saldo acreedor). Comprobar que deudor = acreedor.',
        '<b>Pasar cada saldo ajustado a su estado</b>: ingresos y gastos al estado de resultados; activos, pasivos y patrimonio al estado de situación financiera; resultados acumulados (y dividendos) a su columna.',
        '<b>Cerrar el estado de resultados</b>: utilidad antes de impuestos, impuesto a la renta, resultado del ejercicio (pasa a resultados acumulados), dividendos y reserva legal, saldo final de resultados acumulados (pasa al ESF).']) + plan([
        'Una cuenta con saldo deudor y ajuste al haber <b>baja</b>; si el ajuste es mayor que el saldo, cambia de lado.',
        'Las cuentas CCV (Compras, Fletes, Devoluciones) quedan en cero después del ajuste de costo de ventas: no pasan a ningún estado.',
        'Error típico: pasar un saldo deudor a la columna haber (o al revés). El saldo ajustado deudor va <b>siempre</b> al debe del estado que le toca.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-bk-pasos">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-bk-dist">
    <h2 class="t-az">3. A qué columna va cada cuenta</h2>
    ''' + tabla(['Elemento', 'Columna', 'Ejemplos'], [
        [el('Act') + ' ' + el('Act-') + ' ' + el('Pas') + ' ' + el('Pn'), 'Estado de situación financiera', 'Efectivo, Mercadería, Depreciación acumulada, Sueldos por pagar, Capital, Reserva legal'],
        [el('Ing') + ' ' + el('Ing-') + ' ' + el('Gas'), 'Estado de resultados', 'Ventas, Devoluciones sobre ventas, Costo de ventas, Sueldos, Depreciación'],
        [el('CCV'), 'Ninguna (quedan en cero con el ajuste de costo de ventas)', 'Compras, Fletes sobre compras, Devoluciones sobre compras'],
        [el('Pn') + ' de resultados', 'Resultados acumulados', 'Resultados acumulados (saldo inicial), dividendos declarados en el año'],
    ], num_cols=[], sticky=False) + plan([
        'El saldo inicial de <b>Resultados acumulados</b> va a su propia columna (Valentina 2026-0: tenía saldo deudor, es decir, pérdidas acumuladas).',
        'La reserva legal que ya existía va directo al ESF; la del año se calcula al final.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-bk-que">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-bk-ir">
    <h2 class="t-ma">4. Impuesto a la renta y resultado del ejercicio</h2>
    <p>Sumadas las columnas del estado de resultados:</p>
    <div class="math">\\[\\text{Utilidad antes de impuestos}=\\ve{\\text{Haber (ingresos)}}-\\ma{\\text{Debe (gastos)}}\\]</div>
    <div class="math">\\[\\ma{\\text{IR}}=\\text{tasa}\\times\\text{utilidad antes de impuestos}\\qquad \\text{Utilidad neta}=\\text{UAI}-\\text{IR}\\]</div>
    ''' + steps([
        'Fila «Impuesto a la renta»: el IR va al <b>debe</b> del estado de resultados (es un gasto) y al <b>haber</b> del ESF como Impuesto a la renta por pagar (pasivo).',
        'Fila «Resultado del ejercicio»: la utilidad neta va al <b>debe</b> del estado de resultados (para que debe = haber) y al <b>haber</b> de resultados acumulados (aumenta el patrimonio).',
        'Si hay <b>pérdida</b>: no hay impuesto; la pérdida va al haber del estado de resultados y al debe de resultados acumulados.']) + plan([
        'La tasa es la del enunciado: 29.5 % en varias PC, 30 % en la PC4 2026-1. Trabaja con dos decimales.',
        'El IR se calcula sobre la utilidad <b>antes</b> de impuestos, no sobre las ventas ni sobre la utilidad bruta.',
        'Con pérdida no se calcula ni impuesto ni reserva legal.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-bk-ir">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-bk-res">
    <h2 class="t-mo">5. Dividendos y reserva legal</h2>
    <p>La utilidad neta llega a <b>resultados acumulados</b>. De ahí salen los dividendos que se declaran y la reserva legal:</p>
    <div class="math">\\[\\mo{\\text{Reserva legal}}=10\\%\\times\\text{utilidad neta},\\quad\\text{hasta que la reserva llegue al }20\\%\\text{ del capital}\\]</div>
    ''' + steps([
        'Dividendos declarados (por pagar): al <b>debe</b> de resultados acumulados y al <b>haber</b> del ESF (Dividendos por pagar, Pas).',
        'Reserva legal del año: al <b>debe</b> de resultados acumulados y al <b>haber</b> del ESF (Reserva legal, Pn).',
        'Saldo final de resultados acumulados = haber − debe de esa columna. Va al <b>haber</b> del ESF (si es positivo).']) + plan([
        'Tope: si el capital es 105&nbsp;000, la reserva puede llegar a 21&nbsp;000 en total. Si ya hay 20&nbsp;000, este año solo se agregan 1&nbsp;000 aunque el 10 % dé más.',
        '«Se reconoce como dividendos el 10 % de la utilidad del ejercicio»: 10 % de la utilidad <b>neta</b> (después de impuestos).',
        'Los dividendos y la reserva no son gastos: no tocan el estado de resultados.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-bk-res">Ver ejemplos de esta parte →</button>
  </div>

  <div class="box" id="t-bk-ef">
    <h2 class="t-ve">6. De la hoja al estado de resultados y al ESF</h2>
    <p>Las columnas finales ya tienen todo; solo hay que ordenarlo en el formato de cada estado:</p>
    <ul>
      <li><b>Estado de resultados</b>: ventas brutas − devoluciones y descuentos concedidos = ventas netas; − costo de ventas = utilidad bruta; − gastos operativos (los ingresos por alquiler y la ganancia por venta de activos van aquí) = utilidad operativa; ± partidas financieras (intereses) = utilidad antes de impuestos; − IR = utilidad neta.</li>
      <li><b>ESF</b>: las cuentas Act- restan a su activo (cuentas por cobrar − estimación; activo fijo − depreciación acumulada). En patrimonio: capital, reserva legal (la anterior + la del año) y resultados acumulados finales.</li>
    </ul>
    ''' + plan(['El total del ESF de la hoja (columna debe, con las Act- restando) tiene que coincidir con el total del ESF que armas. Es la última comprobación.']) + '''
    <button class="sim-btn box-link" type="button" data-goto="ex-t-bk-ef">Ver ejemplos de esta parte →</button>
  </div>
'''

# ----------------------------------------------------------------- PD6: hoja hasta saldos ajustados
PD6 = [C('Efectivo', 'Act', 179246, ad=6000, ah=14500, d=237871, h=58625), C('Cuentas por cobrar comerciales', 'Act', 44000, ah=8000, d=80000, h=36000),
       C('Estimación para cuentas de cobranza dudosa', 'Act-', sa=8000, ad=8000, ah=6550, h=8000), C('Mercadería', 'Act', 50000, ad=700, ah=47300, d=50000),
       C('Publicidad pagada por adelantado', 'Act', 3600, ah=1500, d=3600), C('Seguros pagados por adelantado', 'Act', 18000, ah=2250, d=18000),
       C('Maquinaria y equipos', 'Act', 25000, d=25000), C('Depreciación acumulada de terrenos', 'Act-', sa=1450, ad=1450, h=1450), C('Intangibles', 'Act', 3000, d=3000),
       C('Cuentas por pagar comerciales', 'Pas', sa=44125, d=4125, h=48250), C('Préstamos por pagar', 'Pas', sa=38000, h=38000), C('Anticipos de clientes', 'Pas', sa=2000, h=2000),
       C('Alquileres cobrados por adelantado', 'Pas', sa=1200, ad=800, h=1200), C('Capital social', 'Pn', sa=105000, h=105000), C('Compras', 'CCV', 15000, ah=15000, d=15000),
       C('Devoluciones y rebajas s/compras', 'CCV', sa=1800, ad=1800, h=1800), C('Fletes y seguros s/compras', 'CCV', 1500, ah=1500, d=1500),
       C('Sueldos', 'Gas', 16500, ad=1500, d=16500), C('Luz, agua y teléfono', 'Gas', 9350, d=9350), C('Ventas', 'Ing', sa=120000, h=120000),
       C('Devoluciones y rebajas s/ventas', 'Ing-', 2000, d=2000), C('Resultados acumulados', 'Pn', sa=45621, ad=750, ah=1450, h=45621, ra=True),
       C('Terrenos', 'Act', ad=14500, nueva=True), C('Pérdida de mercadería', 'Gas', ad=200, nueva=True), C('Donaciones de mercadería recibidas', 'Ing', ah=700, nueva=True),
       C('Costo de ventas', 'Gas', ad=61800, nueva=True), C('Sueldos por pagar', 'Pas', ah=1500, nueva=True), C('Gasto por intereses', 'Gas', ad=1330, nueva=True),
       C('Intereses por pagar', 'Pas', ah=1330, nueva=True), C('Gasto por publicidad', 'Gas', ad=1500, nueva=True), C('Gasto por seguros', 'Gas', ad=2250, nueva=True),
       C('Ingreso por alquileres', 'Ing', ah=800, nueva=True), C('Depreciación de maquinaria', 'Gas', ad=2331.67, nueva=True),
       C('Depreciación acumulada de maquinaria', 'Act-', ah=2331.67, nueva=True), C('Amortización de intangibles', 'Gas', ad=1500, nueva=True),
       C('Amortización acumulada de intangibles', 'Act-', ah=2250, nueva=True), C('Ingreso por recupero de cuentas de cobranza dudosa', 'Ing', ah=6000, nueva=True),
       C('Gasto por cobranza dudosa', 'Gas', ad=6550, nueva=True)]


def bal_tabla(cu, caption, sumas=True):
    rows = []
    for c in cu:
        if c['nueva']:
            continue
        rows.append([c['c']] + ([c['d'] or '', c['h'] or ''] if sumas else []) + [c['sd'] or '', c['sa'] or ''])
    sd = sum(c['sd'] for c in cu); sa = sum(c['sa'] for c in cu)
    tot = ['Totales'] + ([sum(c['d'] for c in cu), sum(c['h'] for c in cu)] if sumas else []) + [sd, sa]
    head = ['Cuenta'] + (['Sumas: debe', 'Sumas: haber'] if sumas else []) + ['Saldo deudor', 'Saldo acreedor']
    return tabla(head, rows + [dict(cells=tot, cls='tot')], caption=caption)


def ej_bk1():
    h, d = ws('Importadora Peruana de Neumáticos S.A.C.', 'Balance constructivo al 31 de diciembre de 2024 (hasta saldos ajustados) · en soles', PD6, sumas=True, solo_ajustados=True, check_id='bk1')
    assert abs(d['T']['ad'] - 112961.67) < 0.01 and abs(d['T']['jd'] - 377307.67) < 0.01, d['T']
    enun = ('<p>Práctica dirigida 6 (2025-2). Con el balance de comprobación al 31 de diciembre de 2024 y los ajustes de los ejercicios 1 a 6 de «Asientos de ajuste», '
            'elabore el balance de comprobación con saldos ajustados (balance constructivo hasta la columna de saldos ajustados).</p>' +
            bal_tabla(PD6, 'Importadora Peruana de Neumáticos S.A.C.<small>Balance de comprobación al 31 de diciembre de 2024 · en soles</small>'))
    sol = (paso(1, 'Transcribir el balance y comprobarlo') + '<p>Sumas: 465&nbsp;946 = 465&nbsp;946. Saldos: 367&nbsp;196 = 367&nbsp;196. Todo bien.</p>' +
           paso(2, 'Copiar los ajustes cuenta por cuenta') + '<p>Los 18 asientos de los ejercicios 1 a 6 de «Asientos de ajuste». Algunas cuentas reciben varios: Efectivo (+6&nbsp;000 del cobro y −14&nbsp;500 del terreno), la estimación (+8&nbsp;000 al debe por el recupero y el castigo, −6&nbsp;550 al haber por las estimaciones nuevas) y Resultados acumulados (750 al debe por la amortización de 2023 y 1&nbsp;450 al haber por la depreciación del terreno).</p>' +
           paso(3, 'Calcular los saldos ajustados') + '<p>Ejemplo, Mercadería: 50&nbsp;000 + 700 − 200 − 47&nbsp;100 = 3&nbsp;400 (el inventario físico). Depreciación acumulada de terrenos: 1&nbsp;450 − 1&nbsp;450 = 0. Compras, Fletes y Devoluciones sobre compras quedan en cero.</p>' + h +
           paso(4, 'Comprobar') + '<p>Ajustes: 112&nbsp;961.67 = 112&nbsp;961.67. Saldos ajustados: 377&nbsp;307.67 = 377&nbsp;307.67.</p>')
    return art('bk1', '1', 'Hoja de trabajo de la PD6 hasta saldos ajustados', 2, enun, sol,
               'Ajustes por S/&nbsp;112&nbsp;961.67; saldos ajustados de S/&nbsp;377&nbsp;307.67 en cada columna.', chip='ok', teo='t-bk-pasos t-bk-que', goto='ex-bk1-1')


ABC = [C('Efectivo', 'Act', 1056500, d=3010000, h=1953500), C('Mercadería', 'Act', 150000, ah=20000, d=150000), C('Muebles y enseres', 'Act', 400000, d=400000),
       C('Edificios', 'Act', 1000000, d=1000000), C('Capital social', 'Pn', sa=1800000, h=1800000), C('Compras', 'CCV', 800000, ah=800000, d=800000),
       C('Fletes sobre compras', 'CCV', 75000, ah=75000, d=75000), C('Otros gastos sobre compras', 'CCV', 25000, ah=25000, d=25000),
       C('Devoluciones y rebajas sobre compras', 'CCV', sa=70000, ad=70000, h=70000), C('Cuentas por pagar', 'Pas', sa=38000, d=190000, h=228000),
       C('Otras cuentas por pagar', 'Pas', sa=250000, ah=20000, d=102000, h=352000), C('Fletes sobre ventas', 'Gas', 100000, d=100000),
       C('Cuentas por cobrar', 'Act', 450000, d=1500000, h=1050000), C('Ventas', 'Ing', sa=2800000, h=2800000),
       C('Descuentos por pronto pago obtenidos (compras)', 'CCV', sa=16000, ad=16000, h=16000), C('Devoluciones y rebajas sobre ventas', 'Ing-', 250000, d=250000),
       C('Descuentos por pronto pago concedidos (ventas)', 'Gas', 40000, d=40000), C('Comisiones sobre ventas', 'Gas', 127500, ad=20000, d=127500),
       C('Préstamos por pagar', 'Pas', sa=500000, h=500000), C('Sueldos administrativos', 'Gas', 210000, d=210000), C('Sueldos de ventas', 'Gas', 90000, d=90000),
       C('Seguros', 'Gas', 200000, ah=150000, d=200000), C('Vehículos', 'Act', 200000, d=200000), C('Luz', 'Gas', 50000, d=50000), C('Agua', 'Gas', 70000, d=70000),
       C('Teléfono', 'Gas', 80000, d=80000), C('Gastos de mantenimiento', 'Gas', 100000, d=100000),
       C('Costo de ventas', 'Gas', ad=834000, nueva=True), C('Gasto por depreciación', 'Gas', ad=150000, nueva=True), C('Depreciación acumulada', 'Act-', ah=150000, nueva=True),
       C('Seguros pagados por adelantado', 'Act', ad=150000, nueva=True), C('Gasto por cobranza dudosa', 'Gas', ad=22500, nueva=True),
       C('Estimación de cuentas de cobranza dudosa', 'Act-', ah=22500, nueva=True)]


def abc_estados(d):
    er = eeff('Compañía ABC S.A.', 'Estado de resultados del 1 de enero al 31 de diciembre de 2024 · en soles', [
        ('Ventas brutas', 2800000, 'i1 c-ing'), ('Devoluciones y rebajas sobre ventas', -250000, 'i1 c-ing'), ('Descuentos por pronto pago concedidos', -40000, 'i1 c-gas'),
        ('Ventas netas', 2510000, 'sub'), ('Costo de ventas', -834000, 'i1 c-gas'), ('Utilidad bruta', 1676000, 'sub'),
        ('Gastos de ventas: fletes 100&nbsp;000, comisiones 147&nbsp;500, sueldos 90&nbsp;000', -337500, 'i1 c-gas'),
        ('Gastos administrativos: sueldos 210&nbsp;000, seguros 50&nbsp;000, luz, agua y teléfono 200&nbsp;000, mantenimiento 100&nbsp;000', -560000, 'i1 c-gas'),
        ('Depreciación', -150000, 'i1 c-gas'), ('Cobranza dudosa', -22500, 'i1 c-gas'), ('Utilidad operativa (= antes de impuestos)', 606000, 'sub'),
        ('Impuesto a la renta (29.5 %)', -178770, 'i1 c-gas'), ('Utilidad neta', 427230, 'tot')])
    esf = eeff('Compañía ABC S.A.', 'Estado de situación financiera al 31 de diciembre de 2024 · en soles', [
        ('Activo corriente', None, 'grp'), ('Efectivo', 1056500, 'i1 c-act'), ('Cuentas por cobrar', 450000, 'i1 c-act'), ('Estimación de cobranza dudosa', -22500, 'i2 c-act'),
        ('Mercadería', 130000, 'i1 c-act'), ('Seguros pagados por adelantado', 150000, 'i1 c-act'), ('Total activo corriente', 1764000, 'sub'),
        ('Activo no corriente', None, 'grp'), ('Muebles y enseres', 400000, 'i1 c-act'), ('Edificios', 1000000, 'i1 c-act'), ('Vehículos', 200000, 'i1 c-act'),
        ('Depreciación acumulada', -150000, 'i2 c-act'), ('Total activo no corriente', 1450000, 'sub'), ('Total activo', 3214000, 'tot', 'ta'),
        ('Pasivo', None, 'grp'), ('Cuentas por pagar', 38000, 'i1 c-pas'), ('Otras cuentas por pagar', 270000, 'i1 c-pas'), ('Impuesto a la renta por pagar', 178770, 'i1 c-pas'),
        ('Dividendos por pagar', 48480, 'i1 c-pas'), ('Préstamos por pagar', 500000, 'i1 c-pas'), ('Total pasivo', 1035250, 'sub'),
        ('Patrimonio', None, 'grp'), ('Capital social', 1800000, 'i1 c-pn'), ('Reserva legal', 42723, 'i1 c-pn'), ('Resultados acumulados', 336027, 'i1 c-pn'),
        ('Total patrimonio', 2178750, 'sub'), ('Total pasivo y patrimonio', 3214000, 'tot', 'tpp')], check='ta=tpp')
    return er + esf


def ej_bk2():
    h, d = ws('Compañía ABC S.A.', 'Balance constructivo al 31 de diciembre de 2024 · en soles', ABC, sumas=True, ir=0.295, reserva=dict(cap=1800000), dividendos=48480, check_id='bk2')
    assert abs(d['uai'] - 606000) < 0.01 and abs(d['ir'] - 178770) < 0.01 and abs(d['res'] - 42723) < 0.01 and abs(d['ra_fin'] - 336027) < 0.01, d
    enun = ('<p>Ejercicio para practicar (2025-2). La Cía. ABC S.A. inició sus operaciones el 01.01.24 y le comparte el balance de comprobación al 31.12.2024:</p>' +
            bal_tabla(ABC, 'Compañía ABC<small>Balance de comprobación al 31 de diciembre de 2024 · en soles</small>') +
            '<p>Adicionalmente, le presenta la siguiente información:</p><ol><li>Del inventario físico realizado el 31.12.24 se obtuvo que la mercadería final valorizada fue de S/&nbsp;130&nbsp;000.</li>'
            '<li>Hay comisiones de venta no pagadas ni registradas en el 2024 que totalizan S/&nbsp;20&nbsp;000.</li><li>La tasa anual de depreciación de activos fijos es del 10 %. Los vehículos fueron comprados el 01.07.2024; el resto de los activos fijos fueron aportes de los accionistas al 01.01.24.</li>'
            '<li>La cuenta seguros representa una póliza sobre los mobiliarios, contratada el 01.10.24 y con vigencia de 1 año.</li><li>Se estima que del saldo de cuentas pendientes de cobro, un 5 % será de cobranza dudosa.</li>'
            '<li>Se declararon dividendos pagaderos en marzo de 2025 por un total de S/&nbsp;48&nbsp;480. Asimismo, se decidió crear una reserva legal.</li></ol>'
            '<p>Se pide: realizar los ajustes correspondientes y elaborar el balance constructivo. IR = 29.5 %.</p>')
    aj = asiento([
        ('1', [('Costo de ventas', 'Gas', 834000, 0), ('Devoluciones y rebajas sobre compras', 'CCV', 70000, 0), ('Descuentos por pronto pago obtenidos', 'CCV', 16000, 0),
               ('Compras', 'CCV', 0, 800000), ('Fletes sobre compras', 'CCV', 0, 75000), ('Otros gastos sobre compras', 'CCV', 0, 25000), ('Mercadería', 'Act', 0, 20000)], 'Por el costo de ventas (Mercadería de 150&nbsp;000 a 130&nbsp;000).'),
        ('2', [('Comisiones sobre ventas', 'Gas', 20000, 0), ('Otras cuentas por pagar', 'Pas', 0, 20000)], 'Por las comisiones devengadas y no pagadas.'),
        ('3', [('Gasto por depreciación', 'Gas', 150000, 0), ('Depreciación acumulada', 'Act-', 0, 150000)], 'Edificios 100&nbsp;000 + muebles 40&nbsp;000 + vehículos 10&nbsp;000.'),
        ('4', [('Seguros pagados por adelantado', 'Act', 150000, 0), ('Seguros', 'Gas', 0, 150000)], 'Por los 9 meses de la póliza que corresponden a 2025.'),
        ('5', [('Gasto por cobranza dudosa', 'Gas', 22500, 0), ('Estimación de cuentas de cobranza dudosa', 'Act-', 0, 22500)], 'Por el 5 % de 450&nbsp;000.')])
    sol = (paso(1, 'Leer el enunciado') + lect('1. ' + L('az', 'Mercadería final S/ 130,000') + '. 2. ' + L('ma', 'Comisiones no pagadas ni registradas S/ 20,000') + '. 3. ' + L('ma', 'Depreciación 10 % anual') + '; ' + L('az', 'vehículos desde el 01.07.2024') + '. 4. ' + L('ma', 'Seguros') + ': póliza de 1 año desde el 01.10.24. 5. ' + L('ma', 'Cobranza dudosa 5 %') + '. 6. ' + L('na', 'Dividendos S/ 48,480') + ' y ' + L('mo', 'reserva legal') + '.') +
           paso(2, 'Costo de ventas') + calc([('Inventario inicial', 150000), ('+ Compras + fletes + otros gastos s/compras', 900000), ('− Devoluciones s/compras', -70000), ('− Descuentos por pronto pago obtenidos', -16000), ('− Inventario final', -130000), ('Costo de ventas', 834000, 'tot')]) +
           paso(3, 'Depreciación') + calc([('Edificios: 1&nbsp;000&nbsp;000 × 10 % (todo el año)', 100000), ('Muebles: 400&nbsp;000 × 10 %', 40000), ('Vehículos: 200&nbsp;000 × 10 % × 6/12', 10000), ('Total', 150000, 'tot')]) +
           paso(4, 'Seguros') + '<p>La cuenta se llama «Seguros» y está entre los gastos: se registró como <b>gasto</b> al pagar. De la póliza de 12 meses (desde octubre), solo 3 meses son de 2024: 200&nbsp;000 × 3/12 = 50&nbsp;000. Los otros 9 meses (150&nbsp;000) se pasan al activo.</p>' +
           nota('Si la cuenta se hubiera registrado como activo (Seguros pagados por adelantado), el ajuste sería al revés: Gasto por seguros / Seguros pagados por adelantado 50&nbsp;000. El efecto en los estados es el mismo: gasto 50&nbsp;000 y activo 150&nbsp;000.') +
           paso(5, 'Los ajustes') + aj +
           paso(6, 'La hoja de trabajo') + h +
           paso(7, 'Impuesto, dividendos y reserva') + calc([('Utilidad antes de impuestos: 2&nbsp;800&nbsp;000 − 2&nbsp;194&nbsp;000', 606000), ('IR: 29.5 % × 606&nbsp;000', 178770), ('Utilidad neta', 427230, 'sub'), ('Dividendos declarados', 48480), ('Reserva legal: 10 % × 427&nbsp;230 (tope: 20 % × 1&nbsp;800&nbsp;000 = 360&nbsp;000)', 42723), ('Resultados acumulados al cierre: 427&nbsp;230 − 48&nbsp;480 − 42&nbsp;723', 336027, 'tot')]) +
           paso(8, 'Los estados financieros') + abc_estados(d))
    return art('bk2', '2', 'Compañía ABC: balance constructivo completo', 3, enun, sol,
               'Utilidad antes de impuestos S/&nbsp;606&nbsp;000; IR S/&nbsp;178&nbsp;770; utilidad neta S/&nbsp;427&nbsp;230; reserva legal S/&nbsp;42&nbsp;723; resultados acumulados S/&nbsp;336&nbsp;027; total activo S/&nbsp;3&nbsp;214&nbsp;000.',
               chip='warnc', teo='t-bk-pasos t-bk-ir t-bk-res t-bk-ef', goto='ex-bk2-1')


# ----------------------------------------------------------------- ejemplos
def ex_teo():
    o = group('grp-constructivo-teo', 'Ejemplos de la teoría')
    h, d = mini()
    o += art('ex-t-bk-que', 'T1', 'Una hoja de trabajo pequeña, de punta a punta', 1,
             '<p>Saldos al 31 de diciembre: Efectivo 20&nbsp;000; Mercadería (inventario inicial) 8&nbsp;000; Seguro pagado por adelantado 6&nbsp;000; Capital social 25&nbsp;000; Ventas 30&nbsp;000; Compras 18&nbsp;000; Gasto por sueldos 3&nbsp;000. Ajustes: inventario físico 10&nbsp;000; seguro devengado 4&nbsp;000. IR 29.5 % y reserva legal.</p>',
             paso(1, 'Los ajustes') + asiento([('1', [('Costo de ventas', 'Gas', 16000, 0), ('Mercadería', 'Act', 2000, 0), ('Compras', 'CCV', 0, 18000)], 'CV = 8&nbsp;000 + 18&nbsp;000 − 10&nbsp;000 = 16&nbsp;000.'),
                                                 ('2', [('Gasto por seguros', 'Gas', 4000, 0), ('Seguro pagado por adelantado', 'Act', 0, 4000)], 'Por el seguro devengado.')]) +
             paso(2, 'La hoja') + h +
             paso(3, 'Lectura de las filas de abajo') + calc([('Ingresos (haber del ER)', 30000), ('Gastos (debe del ER): 3&nbsp;000 + 16&nbsp;000 + 4&nbsp;000', -23000), ('Utilidad antes de impuestos', 7000, 'sub'), ('IR 29.5 %', -2065), ('Utilidad neta', 4935, 'sub'), ('Reserva legal 10 %', -493.5), ('Resultados acumulados al cierre', 4441.5, 'tot')]),
             'Utilidad neta 4&nbsp;935; reserva 493.50; resultados acumulados 4&nbsp;441.50.', kind='ex-teo', teo='t-bk-que t-bk-dist', goto='t-bk-que')
    o += art('ex-t-bk-pasos', 'T2', 'Saldo ajustado que cambia de lado', 1,
             '<p>El balance trae «Gasto por seguros» con saldo deudor de S/&nbsp;12&nbsp;000 (se registró todo el pago como gasto). El ajuste pasa S/&nbsp;9&nbsp;000 al activo. Además, «Alquiler cobrado por adelantado» tiene saldo acreedor de S/&nbsp;5&nbsp;000 y se devengan S/&nbsp;5&nbsp;000. ¿Qué saldo ajustado queda?</p>',
             tabla(['Cuenta', 'Saldo', 'Ajuste debe', 'Ajuste haber', 'Saldo ajustado'], [['Gasto por seguros', '12&nbsp;000 deudor', '', '9&nbsp;000', '3&nbsp;000 deudor'], ['Seguros pagados por adelantado', '—', '9&nbsp;000', '', '9&nbsp;000 deudor'], ['Alquiler cobrado por adelantado', '5&nbsp;000 acreedor', '5&nbsp;000', '', '0'], ['Ingreso por alquileres', '—', '', '5&nbsp;000', '5&nbsp;000 acreedor']], num_cols=[1, 2, 3, 4]) +
             '<p>Regla: saldo deudor + debe − haber. Si el resultado es negativo, el saldo es acreedor. Una cuenta que queda en 0 no pasa a ningún estado.</p>',
             'Gasto por seguros 3&nbsp;000; seguros pagados por adelantado 9&nbsp;000; alquiler cobrado 0; ingreso 5&nbsp;000.', kind='ex-teo', teo='t-bk-pasos', goto='t-bk-pasos')
    o += art('ex-t-bk-ir', 'T3', 'Impuesto a la renta y pérdida', 2,
             '<p>(a) Las columnas del estado de resultados suman: debe 84&nbsp;000 y haber 120&nbsp;000. IR 30 %. (b) En otra empresa suman: debe 130&nbsp;000 y haber 110&nbsp;000.</p>',
             paso(1, '(a) Hay utilidad') + calc([('Utilidad antes de impuestos: 120&nbsp;000 − 84&nbsp;000', 36000), ('IR: 30 % × 36&nbsp;000', 10800), ('Utilidad neta', 25200, 'tot')]) +
             '<p>Fila IR: 10&nbsp;800 al debe del ER y al haber del ESF. Fila resultado: 25&nbsp;200 al debe del ER y al haber de resultados acumulados. El ER cierra: 84&nbsp;000 + 10&nbsp;800 + 25&nbsp;200 = 120&nbsp;000.</p>' +
             paso(2, '(b) Hay pérdida') + '<p>110&nbsp;000 − 130&nbsp;000 = −20&nbsp;000. No hay IR ni reserva. Los 20&nbsp;000 van al <b>haber</b> del ER (para cuadrarlo) y al <b>debe</b> de resultados acumulados (baja el patrimonio).</p>',
             '(a) IR 10&nbsp;800 y utilidad neta 25&nbsp;200. (b) Pérdida de 20&nbsp;000, sin IR.', kind='ex-teo', teo='t-bk-ir', goto='t-bk-ir')
    o += art('ex-t-bk-res', 'T4', 'Reserva legal con tope', 2,
             '<p>Capital social S/&nbsp;200&nbsp;000; reserva legal acumulada S/&nbsp;36&nbsp;000; utilidad neta del año S/&nbsp;70&nbsp;000. Se declaran dividendos de S/&nbsp;20&nbsp;000.</p>',
             calc([('10 % de la utilidad neta', 7000), ('Tope: 20 % × 200&nbsp;000', 40000), ('Lo que falta para el tope: 40&nbsp;000 − 36&nbsp;000', 4000), ('Reserva legal del año (la menor)', 4000, 'tot'), ('Resultados acumulados del año: 70&nbsp;000 − 20&nbsp;000 − 4&nbsp;000', 46000, 'tot')]),
             'Reserva del año S/&nbsp;4&nbsp;000 (no 7&nbsp;000).', kind='ex-teo', teo='t-bk-res', goto='t-bk-res')
    cu = [C('Efectivo', 'Act', 15000), C('Cuentas por cobrar', 'Act', 9000), C('Estimación de cobranza dudosa', 'Act-', sa=500, ah=400), C('Equipos', 'Act', 24000),
          C('Depreciación acumulada', 'Act-', sa=4800, ah=2400), C('Cuentas por pagar', 'Pas', sa=6000), C('Capital social', 'Pn', sa=30000),
          C('Resultados acumulados', 'Pn', sa=2700, ra=True), C('Ventas', 'Ing', sa=40000), C('Costo de ventas', 'Gas', 26000), C('Gasto por sueldos', 'Gas', 10000),
          C('Gasto por depreciación', 'Gas', ad=2400, nueva=True), C('Gasto por cobranza dudosa', 'Gas', ad=400, nueva=True)]
    h2, d2 = ws('Ejemplo T5', 'Hoja de trabajo al 31 de diciembre · en soles', cu, ir=0.295, reserva=dict(cap=30000), check_id='bkt5')
    un = d2['un']; res = d2['res']; raf = d2['ra_fin']
    o += art('ex-t-bk-ef', 'T5', 'De la hoja al ESF', 2,
             '<p>Con la hoja de trabajo de abajo (IR 29.5 %, reserva legal), arme el estado de situación financiera.</p>',
             h2 + calc([('Utilidad antes de impuestos: 40&nbsp;000 − 38&nbsp;800', 1200), ('IR 29.5 %', -354), ('Utilidad neta', un, 'sub'), ('Reserva legal 10 %', -res), ('Resultados acumulados: 2&nbsp;700 + 846 − 84.60', raf, 'tot')]) +
             eeff('Ejemplo T5', 'Estado de situación financiera al 31 de diciembre · en soles', [
                 ('Activo', None, 'grp'), ('Efectivo', 15000, 'i1 c-act'), ('Cuentas por cobrar', 9000, 'i1 c-act'), ('Estimación de cobranza dudosa', -900, 'i2 c-act'),
                 ('Equipos', 24000, 'i1 c-act'), ('Depreciación acumulada', -7200, 'i2 c-act'), ('Total activo', 39900, 'tot', 'ta'),
                 ('Pasivo', None, 'grp'), ('Cuentas por pagar', 6000, 'i1 c-pas'), ('Impuesto a la renta por pagar', 354, 'i1 c-pas'), ('Total pasivo', 6354, 'sub'),
                 ('Patrimonio', None, 'grp'), ('Capital social', 30000, 'i1 c-pn'), ('Reserva legal', res, 'i1 c-pn'), ('Resultados acumulados', raf, 'i1 c-pn'),
                 ('Total patrimonio', 30000 + res + raf, 'sub'), ('Total pasivo y patrimonio', 6354 + 30000 + res + raf, 'tot', 'tpp')], check='ta=tpp'),
             'Total activo S/&nbsp;39&nbsp;900 = total pasivo y patrimonio.', kind='ex-teo', teo='t-bk-ef t-bk-dist', goto='t-bk-ef')
    return o


def ex_sim():
    o = group('grp-constructivo-sim', 'Ejemplos parecidos a los ejercicios', 'Con cifras nuevas que cuadran.')
    cu = [C('Efectivo', 'Act', 42000, ah=5000), C('Cuentas por cobrar', 'Act', 18000), C('Estimación de cobranza dudosa', 'Act-', sa=600, ah=300),
          C('Mercadería', 'Act', 12000, ah=3000), C('Seguro pagado por adelantado', 'Act', 4800, ah=1200), C('Equipos', 'Act', 30000, ad=5000),
          C('Cuentas por pagar', 'Pas', sa=9500), C('Capital social', 'Pn', sa=60000), C('Ventas', 'Ing', sa=85000), C('Compras', 'CCV', 40000, ah=40000),
          C('Gasto por sueldos', 'Gas', 11000, ad=1000), C('Resultados acumulados', 'Pn', sa=2700, ra=True),
          C('Costo de ventas', 'Gas', ad=43000, nueva=True), C('Gasto por seguros', 'Gas', ad=1200, nueva=True), C('Gasto por depreciación', 'Gas', ad=3000, nueva=True),
          C('Depreciación acumulada', 'Act-', ah=3000, nueva=True), C('Sueldos por pagar', 'Pas', ah=1000, nueva=True), C('Gasto por cobranza dudosa', 'Gas', ad=300, nueva=True)]
    h, d = ws('Ejemplo 1.1', 'Balance constructivo al 31 de diciembre (hasta saldos ajustados) · en soles', cu, solo_ajustados=True, check_id='bkx11')
    o += art('ex-bk1-1', '1.1', 'Hoja hasta saldos ajustados con siete ajustes', 2,
             '<p>Balance de saldos: Efectivo 42&nbsp;000; Cuentas por cobrar 18&nbsp;000; Estimación 600; Mercadería 12&nbsp;000; Seguro pagado por adelantado 4&nbsp;800; Equipos 30&nbsp;000; Cuentas por pagar 9&nbsp;500; Capital 60&nbsp;000; Ventas 85&nbsp;000; Compras 40&nbsp;000; Sueldos 11&nbsp;000; Resultados acumulados 2&nbsp;700 (acreedor). Ajustes: inventario físico 9&nbsp;000; seguro devengado 1&nbsp;200; depreciación 10 % de los equipos (3&nbsp;000); sueldo de diciembre 1&nbsp;000 no pagado; estimación requerida 900; compra al contado de un equipo de 5&nbsp;000 el 31 de diciembre no registrada.</p>',
             paso(1, 'Los ajustes, cuenta por cuenta') + '<p>CV = 12&nbsp;000 + 40&nbsp;000 − 9&nbsp;000 = 43&nbsp;000 (Mercadería baja 3&nbsp;000). Estimación: 900 − 600 = 300. El equipo nuevo se compró el 31 de diciembre: no se deprecia este año.</p>' +
             paso(2, 'La hoja') + h,
             'Ajustes por %s; saldos ajustados de %s en cada columna.' % (S(d['T']['ad']), S(d['T']['jd'])), kind='ex', teo='t-bk-pasos')
    cu2 = [C('Efectivo', 'Act', 64000), C('Cuentas por cobrar', 'Act', 36000), C('Mercadería', 'Act', 20000, ad=4000), C('Vehículos', 'Act', 80000),
           C('Depreciación acumulada', 'Act-', sa=16000, ah=8000), C('Cuentas por pagar', 'Pas', sa=22000, ah=1500), C('Capital social', 'Pn', sa=100000),
           C('Reserva legal', 'Pn', sa=8000), C('Resultados acumulados', 'Pn', sa=14000, ra=True), C('Ventas', 'Ing', sa=210000), C('Compras', 'CCV', 120000, ah=120000),
           C('Gasto por sueldos', 'Gas', 38000), C('Gasto por alquiler', 'Gas', 12000, ad=1500),
           C('Costo de ventas', 'Gas', ad=116000, nueva=True), C('Gasto por depreciación', 'Gas', ad=8000, nueva=True)]
    h2, d2 = ws('Ejemplo 2.1', 'Balance constructivo al 31 de diciembre · en soles', cu2, ir=0.295, reserva=dict(cap=100000, previa=8000), dividendos=lambda u: round(u * 0.2, 2), check_id='bkx21')
    o += art('ex-bk2-1', '2.1', 'Hoja completa con IR, dividendos y reserva', 3,
             '<p>Balance de saldos: Efectivo 64&nbsp;000; Cuentas por cobrar 36&nbsp;000; Mercadería 20&nbsp;000; Vehículos 80&nbsp;000; Depreciación acumulada 16&nbsp;000; Cuentas por pagar 22&nbsp;000; Capital 100&nbsp;000; Reserva legal 8&nbsp;000; Resultados acumulados 14&nbsp;000; Ventas 210&nbsp;000; Compras 120&nbsp;000; Sueldos 38&nbsp;000; Alquiler 12&nbsp;000. Ajustes: inventario físico 24&nbsp;000; depreciación 10 % de los vehículos; alquiler de diciembre 1&nbsp;500 no pagado. IR 29.5 %; dividendos del 20 % de la utilidad neta; reserva legal.</p>',
             paso(1, 'Ajustes') + '<p>CV = 20&nbsp;000 + 120&nbsp;000 − 24&nbsp;000 = 116&nbsp;000 (Mercadería sube 4&nbsp;000). Depreciación 8&nbsp;000. Alquiler 1&nbsp;500 por pagar.</p>' + h2 +
             paso(2, 'Las filas de abajo') + calc([('Utilidad antes de impuestos', d2['uai']), ('IR 29.5 %', -d2['ir']), ('Utilidad neta', d2['un'], 'sub'), ('Dividendos 20 %', -d2['div']), ('Reserva legal 10 % (tope 20&nbsp;000; hay 8&nbsp;000)', -d2['res']), ('Resultados acumulados al cierre: 14&nbsp;000 + utilidad − dividendos − reserva', d2['ra_fin'], 'tot')]),
             'Utilidad neta %s; resultados acumulados al cierre %s.' % (S(d2['un']), S(d2['ra_fin'])), kind='ex', teo='t-bk-ir t-bk-res')
    return o


# ----------------------------------------------------------------- solucionarios
BICA = [C('Efectivo', 'Act', 129575, ad=1200, d=185800, h=56225), C('Mercadería', 'Act', 10000, ad=5000, d=15000, h=5000), C('Muebles y enseres', 'Act', 25000, d=25000),
        C('Capital social', 'Pn', sa=105000, h=105000), C('Compras', 'CCV', 15000, ah=15000, d=15000), C('Fletes sobre compras', 'CCV', 1500, ah=1500, d=1500),
        C('Cuentas por pagar', 'Pas', sa=4125, d=4125, h=8250), C('Cuentas por cobrar', 'Act', 36000, d=72000, h=36000), C('Ventas', 'Ing', sa=120000, h=120000),
        C('Seguro pagado por adelantado', 'Act', 18000, ah=15000, d=18000), C('Devoluciones y rebajas sobre compras', 'CCV', sa=1800, ad=1800, h=1800),
        C('Préstamo por pagar', 'Pas', sa=35000, h=35000), C('Devoluciones y rebajas sobre ventas', 'Ing-', 2000, d=2000), C('Anticipo de clientes', 'Pas', sa=2000, h=2000),
        C('Luz, agua y teléfono', 'Gas', 9350, ad=850, d=9350), C('Sueldos', 'Gas', 16500, ad=1500, d=16500), C('Donaciones otorgadas', 'Gas', 5000, d=5000),
        C('Seguros', 'Gas', ad=15000, nueva=True), C('Intereses', 'Gas', ad=4900, nueva=True), C('Intereses por pagar', 'Pas', ah=4900, nueva=True),
        C('Costo de ventas', 'Gas', ad=9700, nueva=True), C('Otras cuentas por pagar', 'Pas', ah=850, nueva=True), C('Sueldos por pagar', 'Pas', ah=1500, nueva=True),
        C('Depreciación', 'Gas', ad=2500, nueva=True), C('Depreciación acumulada', 'Act-', ah=2500, nueva=True), C('Ingreso por alquileres', 'Ing', ah=1200, nueva=True),
        C('Cobranza dudosa', 'Gas', ad=1800, nueva=True), C('Estimación de cobranza dudosa', 'Act-', ah=1800, nueva=True)]

VAL = [C('Efectivo', 'Act', 100700, d=119700, h=19000), C('Inversiones en valores de corto plazo', 'Act', 30000, d=35000, h=5000),
       C('Cuentas por cobrar comerciales', 'Act', 280000, d=300000, h=20000), C('Estimación de cuentas de cobranza dudosa', 'Act-', sa=4000, ah=10000, h=4000),
       C('Mercaderías', 'Act', 90000, ad=75000, d=90000), C('Seguros pagados por adelantado', 'Act', 80000, ah=12000, d=80000), C('Terrenos', 'Act', 218000, d=218000),
       C('Inmuebles', 'Act', 700000, d=700000), C('Depreciación acumulada de inmuebles', 'Act-', sa=72000, ah=2000, h=72000),
       C('Cuentas por pagar comerciales', 'Pas', sa=645000, d=55000, h=700000), C('Otras cuentas por pagar', 'Pas', sa=10000, h=10000), C('Capital social', 'Pn', sa=870000, h=870000),
       C('Reserva legal', 'Pn', sa=2000, h=2000), C('Resultados acumulados', 'Pn', 38800, d=38800, ra=True), C('Ventas', 'Ing', sa=1104400, h=1104400),
       C('Compras', 'CCV', 1026100, ah=1026100, d=1026100), C('Fletes y seguros sobre compras', 'CCV', 15000, ah=15000, d=15000),
       C('Devoluciones sobre compras', 'CCV', sa=24200, ad=24200, h=24200), C('Descuentos por pronto pago obtenidos', 'CCV', sa=10500, ad=10500, h=10500),
       C('Gasto por sueldos', 'Gas', 158100, ad=9000, d=158100), C('Gastos de luz, agua y teléfono', 'Gas', 5400, d=5400),
       C('Costo de ventas', 'Gas', ad=931400, nueva=True), C('Gasto por depreciación de inmuebles', 'Gas', ad=2000, nueva=True), C('Gasto por seguros', 'Gas', ad=12000, nueva=True),
       C('Gasto por cobranza dudosa', 'Gas', ad=10000, nueva=True), C('Sueldos por pagar', 'Pas', ah=9000, nueva=True)]


def sl():
    o = group('grp-constructivo-c261', 'Ciclo 2026-1', 'PC4 2026-1, pregunta 3 (7.5 puntos): terminar el balance constructivo (3 puntos) y los asientos de cierre (4.5 puntos, en el tema «Cierre contable»).')
    h, d = ws('La Bica S.A.', 'Balance constructivo al 31 de diciembre de 2025 · en soles', BICA, sumas=True, ir=0.30, reserva=dict(cap=105000), dividendos=lambda u: round(u * 0.10, 2), check_id='slbk1')
    assert abs(d['ir'] - 15630) < 0.01 and abs(d['un'] - 36470) < 0.01 and abs(d['ra_fin'] - 29176) < 0.01 and abs(d['fin']['esd'] - 209775) < 0.01, d
    av = ''.join('<li>%s</li>' % t for t in ['Muebles y enseres, Capital social, Cuentas por pagar, Cuentas por cobrar, Ventas, Préstamo por pagar, Anticipo de cliente y Donaciones otorgadas no tienen ajustes.',
                                             'Ajustes que ya trae la plantilla: costo de ventas 9&nbsp;700 (Mercadería +5&nbsp;000; Compras, Fletes y Devoluciones a cero), seguro devengado 15&nbsp;000, intereses 4&nbsp;900 por pagar, luz, agua y teléfono 850 por pagar, sueldos 1&nbsp;500 por pagar, depreciación 2&nbsp;500, ingreso por alquileres 1&nbsp;200 (cobrado en efectivo) y cobranza dudosa 1&nbsp;800.'])
    o += art('sl-bk-1', '1', 'La Bica: terminar el balance constructivo', 3,
             '<p>La empresa La Bica S.A. se dedica a la fabricación de textos escolares. Después de registrar las operaciones del año 2025, elaborar el balance de comprobación al 31.12.25 y registrar los asientos de ajuste, se tiene el avance del balance constructivo (hasta la columna de ajustes). Considerar: tasa de impuesto a la renta 30 %; aplicar la reserva legal; se reconoce como dividendos en efectivo, por pagar en el año 2026, el 10 % de la utilidad del ejercicio. Se pide: terminar el balance constructivo al 31 de diciembre de 2025.</p><ul>' + av + '</ul>',
             paso(1, 'Leer el enunciado') + lect(L('ma', 'IR 30 %') + '; ' + L('mo', 'reserva legal') + '; ' + L('na', 'dividendos del 10 % de la utilidad del ejercicio') + ', por pagar en 2026.') +
             paso(2, 'Saldos ajustados y distribución') + '<p>Cada saldo ajustado se pasa a su columna: ingresos y gastos al estado de resultados; activos, pasivos y patrimonio al ESF. Compras, Fletes y Devoluciones sobre compras quedan en cero.</p>' + h +
             paso(3, 'Las filas de abajo') + calc([('Haber del ER: ventas 120&nbsp;000 + alquileres 1&nbsp;200', 121200), ('Debe del ER (devoluciones s/ventas y gastos)', -69100), ('Utilidad antes de impuestos', 52100, 'sub'), ('IR: 30 % × 52&nbsp;100', -15630), ('Utilidad neta', 36470, 'sub'), ('Dividendos: 10 % × 36&nbsp;470', -3647), ('Reserva legal: 10 % × 36&nbsp;470 (tope 21&nbsp;000)', -3647), ('Resultados acumulados al cierre', 29176, 'tot')]) +
             '<p>El ESF de la hoja suma 209&nbsp;775 en el debe y en el haber.</p>',
             'IR S/&nbsp;15&nbsp;630; utilidad neta S/&nbsp;36&nbsp;470; dividendos y reserva S/&nbsp;3&nbsp;647 cada uno; resultados acumulados S/&nbsp;29&nbsp;176; ESF 209&nbsp;775.',
             kind='sl', chip='PC4 2026-1 · Preg. 3a', teo='t-bk-ir t-bk-res t-bk-dist')
    o += group('grp-constructivo-c260', 'Ciclo 2026-0 (verano)', 'PC4 2026-0, pregunta 1 (10 puntos): completar el balance constructivo de Valentina S.A.C. Venía con solucionario.')
    h2, d2 = ws('Valentina S.A.C.', 'Balance constructivo al 31 de diciembre de 2025 · en soles', VAL, sumas=True, ir=0.295, reserva=dict(cap=870000, previa=2000), check_id='slbk2')
    assert abs(d2['un'] + 23500) < 0.01 and abs(d2['ra_fin'] + 62300) < 0.01 and abs(d2['fin']['esd'] - 1624000) < 0.01, d2
    o += art('sl-bk-2', '2', 'Valentina: balance constructivo con pérdida', 3,
             '<p>Completar el balance constructivo adjunto de la empresa Valentina S.A.C. La plantilla trae el balance de sumas y saldos y los ajustes: cobranza dudosa 10&nbsp;000; costo de ventas (Mercaderías +75&nbsp;000); seguro devengado 12&nbsp;000; depreciación de inmuebles 2&nbsp;000; sueldos por pagar 9&nbsp;000.</p>',
             paso(1, 'Leer el enunciado (la plantilla)') + lect('Ojo con ' + L('mo', 'Resultados acumulados: 38,800 en la columna deudora') + ': la empresa tiene pérdidas acumuladas. Los ' + L('ma', 'descuentos por pronto pago (10,500 acreedor)') + ' son obtenidos: CCV.') +
             paso(2, 'Costo de ventas de la plantilla') + calc([('Inventario inicial', 90000), ('+ Compras + fletes', 1041100), ('− Devoluciones − descuentos obtenidos', -34700), ('− Inventario final (90&nbsp;000 + 75&nbsp;000)', -165000), ('Costo de ventas', 931400, 'tot')]) +
             paso(3, 'La hoja') + h2 +
             paso(4, 'Resultado') + calc([('Haber del ER (ventas)', 1104400), ('Debe del ER (gastos)', -1127900), ('Pérdida del ejercicio', -23500, 'tot')]) +
             '<p>Con pérdida <b>no hay impuesto a la renta ni reserva legal</b>. La pérdida va al haber del ER y al debe de resultados acumulados. Resultados acumulados termina con saldo <b>deudor</b> de 38&nbsp;800 + 23&nbsp;500 = 62&nbsp;300, que va al debe del ESF (en el ESF se muestra restando en el patrimonio).</p>',
             'Pérdida de S/&nbsp;23&nbsp;500; sin IR ni reserva; resultados acumulados deudor S/&nbsp;62&nbsp;300; ESF 1&nbsp;624&nbsp;000.', kind='sl', chip='PC4 2026-0 · Preg. 1', teo='t-bk-ir t-bk-dist')
    return o


INTER = '''  <div class="box"><h3>Para explorar</h3><p>Mueve los controles y mira cómo se arma el final de la hoja de trabajo. Puedes probar cuanto quieras; aquí nada se califica.</p></div>

  <section class="iw" data-iw="bk-final" id="iw-bk-final">
    <h2 class="t-ma">1. Las filas de abajo: impuesto, resultado, dividendos y reserva</h2>
    <p class="iw-lead">Cambia los totales de las columnas del estado de resultados, la tasa de IR, el capital, la reserva que ya existe y el porcentaje de dividendos (sobre la utilidad neta). Mira qué va en cada columna y cuándo la reserva llega al tope.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="bk-quiz" id="iw-bk-quiz">
    <h2>2. Práctica: ¿a qué columna va?</h2>
    <p class="iw-lead">Sale una cuenta con su saldo ajustado. Elige la columna de la hoja de trabajo a la que pasa.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="bk-quiz-ir" id="iw-bk-quiz-ir">
    <h2>3. Práctica: impuesto, reserva y resultados acumulados</h2>
    <p class="iw-lead">Con los totales del estado de resultados, calcula lo que se pide. Las cifras cambian cada vez.</p>
    <div class="iw-body"></div>
  </section>
'''


def panels():
    return dict(teoria=TEORIA_A, ejercicios=ej_bk1() + ej_bk2(), ejemplos=ex_teo() + ex_sim(), solucionarios=sl(), interactivo=INTER,
                intro_ej='La hoja de trabajo de la práctica dirigida 6 y los ejercicios para practicar de balance constructivo (2025-2 y semana 10). La hoja es ancha: en el celular, deslízala; la primera columna se queda fija.',
                errores=[])
