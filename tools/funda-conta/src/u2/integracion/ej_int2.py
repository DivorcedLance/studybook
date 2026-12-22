from common import *
from lib import table, f
import euni as EU
d = EU.d
E = 'Editora Unión S.A.'
pesf = '''<div class="ctab-wrap"><table class="ctab eeff"><caption>Editora Unión S.A.<small>Estado de situación financiera preliminar · al 31 de diciembre de 2024 · en soles</small></caption><tbody>
<tr class="grp"><td colspan="2">Activos</td></tr>
<tr><td class="i1 c-act">Efectivo</td><td class="n">23&nbsp;400</td></tr><tr><td class="i1 c-act">Cuentas por cobrar comerciales</td><td class="n">76&nbsp;500</td></tr><tr><td class="i1 c-act">Inventarios</td><td class="n">144&nbsp;920</td></tr>
<tr class="sub"><td>Total activo corriente</td><td class="n">244&nbsp;820</td></tr>
<tr><td class="i1 c-act">Propiedad, planta y equipo</td><td class="n">1&nbsp;633&nbsp;500</td></tr><tr><td class="i1 c-act">Depreciación acumulada</td><td class="n">(436&nbsp;790)</td></tr><tr><td class="i1 c-act">Intangibles</td><td class="n">74&nbsp;000</td></tr><tr><td class="i1 c-act">Amortización acumulada</td><td class="n">(6&nbsp;000)</td></tr>
<tr class="sub"><td>Total activo no corriente</td><td class="n">1&nbsp;264&nbsp;710</td></tr><tr class="tot"><td>Total activo</td><td class="n">1&nbsp;509&nbsp;530</td></tr>
<tr class="grp"><td colspan="2">Pasivos</td></tr>
<tr><td class="i1 c-pas">Tributos por pagar</td><td class="n">??</td></tr><tr><td class="i1 c-pas">Cuentas por pagar comerciales</td><td class="n">336&nbsp;554</td></tr><tr><td class="i1 c-pas">Remuneraciones por pagar</td><td class="n">23&nbsp;630</td></tr><tr><td class="i1 c-pas">Cuentas por pagar diversas</td><td class="n">??</td></tr><tr><td class="i1 c-pas">Préstamo bancario CP</td><td class="n">120&nbsp;000</td></tr>
<tr class="sub"><td>Total pasivo corriente</td><td class="n"></td></tr><tr><td class="i1 c-pas">Préstamo bancario LP</td><td class="n">145&nbsp;000</td></tr><tr class="sub"><td>Total pasivo no corriente</td><td class="n">145&nbsp;000</td></tr>
<tr class="grp"><td colspan="2">Patrimonio</td></tr>
<tr><td class="i1 c-pn">Capital social</td><td class="n">??</td></tr><tr><td class="i1 c-pn">Reserva legal</td><td class="n">??</td></tr><tr><td class="i1 c-pn">Resultados acumulados</td><td class="n">??</td></tr>
<tr class="sub"><td>Total patrimonio</td><td class="n"></td></tr><tr class="tot"><td>Total pasivo y patrimonio</td><td class="n"></td></tr>
</tbody></table></div>'''
per = '''<div class="ctab-wrap"><table class="ctab eeff"><caption>Editora Unión S.A.<small>Estado de resultados preliminar · por el año 2024 · en soles</small></caption><tbody>
<tr><td class="c-ing">Ventas netas</td><td class="n">4&nbsp;043&nbsp;260</td></tr><tr><td class="c-ccv">Costo de ventas</td><td class="n">(3&nbsp;547&nbsp;900)</td></tr><tr class="sub"><td>Utilidad bruta</td><td class="n">495&nbsp;360</td></tr>
<tr><td class="c-gas">Gastos operativos</td><td class="n">(250&nbsp;900)</td></tr><tr><td class="c-ing">Utilidad en venta de PPE</td><td class="n">145&nbsp;600</td></tr><tr class="sub"><td>Utilidad operativa</td><td class="n"></td></tr>
<tr><td class="c-gas">Gastos financieros</td><td class="n">??</td></tr><tr class="sub"><td>Utilidad antes de impuesto</td><td class="n"></td></tr><tr><td class="c-gas">Impuesto a la renta</td><td class="n">??</td></tr><tr class="tot"><td>Utilidad neta</td><td class="n"></td></tr>
</tbody></table></div>'''
sal = '''<div class="ctab-wrap"><table class="ctab eeff"><caption>Editora Unión S.A.<small>Algunos saldos al 01.01.2024 · en soles</small></caption><tbody>
<tr><td class="c-act">Efectivo</td><td class="n">13&nbsp;560</td></tr><tr><td class="c-pn">Capital social</td><td class="n">440&nbsp;000</td></tr><tr><td class="c-pn">Reserva legal</td><td class="n">6&nbsp;500</td></tr><tr><td class="c-pn">Resultados acumulados</td><td class="n">276&nbsp;840</td></tr><tr><td class="c-pas">Tributos por pagar</td><td class="n">33&nbsp;916</td></tr>
</tbody></table></div>'''
A = r'''  <article class="ej" id="int2">
    @@HEAD@@
    <div class="enun">
      <p>La empresa Editora Unión S.A., que se dedica a comercializar textos universitarios, ha presentado la siguiente información para elaborar los estados financieros al cierre del ejercicio 2024.</p>
      @@SAL@@
      <p>Los gastos operativos ya registrados en el Estado de Resultados están compuestos de la siguiente manera: sueldos S/&nbsp;145&nbsp;600 y otros gastos operativos S/&nbsp;105&nbsp;300 (total S/&nbsp;250&nbsp;900).</p>
      <p>Los gastos de depreciación por S/&nbsp;200&nbsp;000 y amortización por S/&nbsp;5&nbsp;000 aún no han sido presentados en el Estado de Resultados.</p>
      <p>Del total de gastos operativos registrados se pagó durante el año el importe de S/&nbsp;241&nbsp;870 por concepto de sueldos (S/&nbsp;145&nbsp;600) y otros gastos operativos (S/&nbsp;96&nbsp;270).</p>
      <p>Durante el año 2024, se han realizado los siguientes movimientos en efectivo: pago a proveedores S/&nbsp;3&nbsp;842&nbsp;302; cobranza de clientes S/&nbsp;4&nbsp;058&nbsp;100.</p>
      <ul>
        <li>Se realizó la capitalización de utilidades de años anteriores por S/&nbsp;80&nbsp;000.</li>
        <li>Se declararon y pagaron dividendos en efectivo por S/&nbsp;130&nbsp;000.</li>
        <li>Se recibió el aporte de un accionista de un activo fijo por un valor de S/&nbsp;100&nbsp;000.</li>
        <li>Durante el año se obtuvo un préstamo por S/&nbsp;95&nbsp;000 del Banco Majesty; además se pagó S/&nbsp;12&nbsp;200 por intereses financieros correspondientes al período.</li>
        <li>Aún no se calcula el impuesto a la renta (tasa 29.5&nbsp;%) y el incremento de la reserva legal correspondiente.</li>
        <li>Se realizó el pago de tributos pendientes a SUNAT por S/&nbsp;24&nbsp;800.</li>
        <li>Se compró al contado activos fijos por un valor de S/&nbsp;167&nbsp;900 e intangibles (software contable) por un valor de S/&nbsp;3&nbsp;000.</li>
        <li>En este mismo año se vendió un terreno al contado. Usted debe hallar el valor del efectivo recibido.</li>
      </ul>
      <p>En función de las operaciones presentadas, se pide preparar el Estado de Cambios en el Patrimonio Neto y el Estado de Flujo de Efectivo por el año 2024. Además, se le pide completar el Estado de Situación Financiera y el Estado de Resultados por el año 2024 que se presentan a continuación. Todas las cifras presentadas en ambos estados son correctas.</p>
      @@PESF@@
      @@PER@@
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado</p>
      <div class="lect"><span class="u u-ma">Depreciación 200 000 y amortización 5 000 aún no presentados</span> en el ER. Se pagó <span class="u u-az">sueldos 145 600 y otros gastos 96 270</span> de los <span class="u u-ma">105 300</span> registrados. <span class="u u-mo">Capitalización de utilidades 80 000</span>. <span class="u u-mo">Dividendos declarados y pagados 130 000</span>. <span class="u u-mo">Aporte de un activo fijo 100 000</span>. <span class="u u-na">Préstamo 95 000</span> y <span class="u u-ma">se pagó 12 200 por intereses</span>. <span class="u u-ma">Impuesto a la renta 29.5 %</span> y <span class="u u-mo">reserva legal</span> por calcular. <span class="u u-na">Pago de tributos pendientes 24 800</span>. <span class="u u-az">Compra al contado de activo fijo 167 900 e intangibles 3 000</span>. <span class="u u-az">Venta de un terreno al contado: hallar el efectivo</span>.</div>
      <p>Aquí no se arma todo desde cero: el ER y el ESF ya vienen casi completos y «todas las cifras son correctas». El trabajo es encontrar los <b>??</b> usando las conexiones entre estados. El orden es el de siempre: ER → reserva y ECPN → ESF → EFE.</p>

      <p class="paso">Paso 2 · Completar el estado de resultados</p>
      <p>Faltan tres cosas: la depreciación y la amortización (gastos que «aún no han sido presentados»), los gastos financieros (los intereses del periodo, 12 200) y el impuesto.</p>
      <div class="math">\[\text{Gastos operativos}=250\,900+\ma{200\,000}+\ma{5\,000}=455\,900\]</div>
      @@ER@@
      <p>Impuesto: 172 860 × 29.5 % = 50 993.70; con enteros, <b>50 994</b>. La utilidad en venta de PPE es un ingreso de la parte operativa (criterio del curso).</p>

      <p class="paso">Paso 3 · Reserva legal y estado de cambios en el patrimonio</p>
      <div class="math">\[\text{Capital final}=440\,000+\mo{100\,000}\ (\text{aporte en activo fijo})+\mo{80\,000}\ (\text{capitalización})=620\,000\]</div>
      <div class="math">\[\text{Reserva legal}=10\%\times\ve{121\,866}=12\,186.6\approx12\,187\qquad\text{tope}=20\%\times620\,000=124\,000\]</div>
      <p>6 500 + 12 187 = 18 687 no llega al tope: se registra completa. La capitalización pasa 80 000 de resultados acumulados a capital: el total del patrimonio no cambia por ella.</p>
      @@ECPN@@

      <p class="paso">Paso 4 · Completar el estado de situación financiera</p>
      <ul>
        <li><b>Tributos por pagar</b> = saldo inicial − pagado + impuesto del año = 33 916 − 24 800 + 50 994 = <b>60 110</b>.</li>
        <li><b>Cuentas por pagar diversas</b>: de los otros gastos operativos (105 300) se pagaron 96 270; quedan <b>9 030</b> por pagar.</li>
        <li>El <b>patrimonio</b> son los saldos finales del ECPN.</li>
      </ul>
      @@ESF@@

      <p class="paso">Paso 5 · Estado de flujo de efectivo y la venta del terreno «por diferencia»</p>
      <p>Se conocen el saldo inicial (13 560) y el final (23 400, el efectivo del ESF). El único flujo desconocido es la venta del terreno:</p>
      <div class="math">\[\text{Venta del terreno}=23\,400-13\,560-(-50\,872)-(-47\,200)-(-167\,900-3\,000)=\am{278\,812}\]</div>
      @@EFE@@
      <p>Los intereses (12 200) y los dividendos (130 000) pagados van en <b>financiamiento</b>; el pago de tributos (24 800), en <b>operación</b>. La depreciación, la amortización, el aporte en activo fijo y la capitalización <b>no</b> aparecen: no movieron efectivo.</p>
    </div>
    <div class="resp"><b>Respuesta</b>Gastos financieros S/&nbsp;12&nbsp;200; impuesto a la renta S/&nbsp;50&nbsp;994; utilidad neta S/&nbsp;121&nbsp;866; tributos por pagar S/&nbsp;60&nbsp;110; cuentas por pagar diversas S/&nbsp;9&nbsp;030; capital S/&nbsp;620&nbsp;000; reserva legal S/&nbsp;18&nbsp;687; resultados acumulados S/&nbsp;176&nbsp;519; efectivo recibido por el terreno S/&nbsp;278&nbsp;812.</div>
    <div class="err"><b>En el solucionario:</b> el aumento de la reserva legal figura como 12&nbsp;186.43, pero el 10&nbsp;% de 121&nbsp;866.30 es 12&nbsp;186.63 (por eso sus resultados acumulados, 176&nbsp;519.87, están 0.20 por encima). Además trabaja el impuesto con decimales (50&nbsp;993.70) pero pone los tributos por pagar redondeados (60&nbsp;110), y su ESF queda descuadrado en 0.30 (1&nbsp;509&nbsp;530 contra 1&nbsp;509&nbsp;530.30). Trabajando con enteros todo cuadra exacto.</div>
  </article>'''
ART = fill(A, HEAD=head('2', 'Editora Unión: completar los estados y hallar la venta del terreno', 3, '<span class="chip bad">Error en el solucionario</span>', 't-int-cuadre t-int-mapa', 'ex-int2-1', 'Ver ejemplos similares →'),
           SAL=sal, PESF=pesf, PER=per, ER=d['er'], ECPN=d['ecpn'], ESF=d['esf'], EFE=d['efe'])
