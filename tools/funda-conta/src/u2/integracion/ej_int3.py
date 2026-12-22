from common import *
import claro as C
d = C.d
af = '''<div class="tbl"><table><thead><tr><th>Activo fijo</th><th>Fecha de adquisición</th><th>Costo</th><th>Vida útil o tasa</th></tr></thead><tbody>
<tr><td>Terreno</td><td>01/01/2024</td><td>S/&nbsp;500&nbsp;000</td><td>—</td></tr><tr><td>Edificio</td><td>01/01/2024</td><td>S/&nbsp;1&nbsp;000&nbsp;000</td><td>25 años</td></tr></tbody></table></div>'''
gp = '''<div class="tbl"><table><thead><tr><th>Concepto</th><th>Monto (en soles)</th></tr></thead><tbody>
<tr><td>Sueldo</td><td>1&nbsp;720&nbsp;000 (por mes y se pagan a fin de mes)</td></tr><tr><td>Agua, luz y teléfono</td><td>11&nbsp;200 (por el periodo)</td></tr><tr><td>Servicio de limpieza</td><td>5&nbsp;600 (por el periodo)</td></tr><tr><td>Servicio de seguridad</td><td>22&nbsp;800 (por el periodo)</td></tr></tbody></table></div>'''
A = r'''  <article class="ej" id="int3">
    @@HEAD@@
    <div class="enun">
      <p>La compañía Claro Parcial S.A.C. se dedica a la comercialización de celulares. El Gerente General le encarga a usted la elaboración de los siguientes estados financieros por el periodo del 01-01-2025 al 30-06-2025 (en adelante «periodo»): Estado de Resultados, Estado de Cambios en el Patrimonio Neto, Estado de Flujo de Efectivo y Estado de Situación Financiera. Para lo cual, se le proporciona la siguiente información:</p>
      <p>1. Saldos al 31 de diciembre de 2024 (no hay cuentas pendientes de cobro ni de pago):</p>
      @@INI@@
      <p>2. Durante el periodo la empresa ha vendido 125&nbsp;000 celulares a un precio de S/&nbsp;500 cada uno. De las ventas al crédito los clientes devolvieron 3&nbsp;000 celulares por encontrarse defectuosos. Al cierre del periodo solo se encuentra pendiente de cobro el 10&nbsp;% del total de las ventas netas.</p>
      <p>3. Las compras del periodo fueron de S/&nbsp;45&nbsp;000&nbsp;000 y se pagaron fletes y seguros relacionados con las compras por S/&nbsp;70&nbsp;000 y S/&nbsp;30&nbsp;500, respectivamente. Al cierre del periodo se conoce que las cuentas por pagar comerciales que la empresa mantenía con sus proveedores de mercadería fueron iguales al 5&nbsp;% del total de las compras del periodo. El inventario al 30/06/2025 mostró un stock de 4&nbsp;500 celulares a un costo de S/&nbsp;300 cada uno. Además, se sabe que durante el periodo por extrañas razones se perdieron celulares por S/&nbsp;10&nbsp;000 y se recibieron celulares en donación por S/&nbsp;5&nbsp;000.</p>
      <p>4. Los activos fijos de la compañía están conformados por:</p>
      @@AF@@
      <p>5. El 1 de enero de 2025 se contrató un seguro anual contra robo e incendio por el que se desembolsó S/&nbsp;240&nbsp;000.</p>
      <p>6. Por sugerencia del departamento de marketing, el 01/04/2025 se contrató y canceló publicidad en televisión, periódicos y revistas por S/&nbsp;540&nbsp;000. El periodo pactado para el lanzamiento de la publicidad en dichos medios es por un año (hasta el 31/03/2026).</p>
      <p>7. El 1 de enero de 2025 la empresa recibió un préstamo del banco por S/&nbsp;1&nbsp;500&nbsp;000. Este monto lo pagará en 2 años con cuotas trimestrales. Dicha deuda genera un interés trimestral del 5&nbsp;%. Los intereses se pagarán junto con cada cuota.</p>
      <p>8. En marzo de 2025 se efectuó un aporte de capital de S/&nbsp;10&nbsp;000 en efectivo. Además, se acordó efectuar una reserva estatutaria equivalente al 5&nbsp;% de las utilidades netas del periodo y repartir dividendos por S/&nbsp;2&nbsp;800&nbsp;000 que serán pagados en agosto de 2025.</p>
      <p>9. Los gastos pagados en efectivo:</p>
      @@GP@@
      <p>Información adicional: la tasa del impuesto a la renta es 29.5&nbsp;%. En el periodo se realizaron otros pagos de operación por S/&nbsp;2&nbsp;920&nbsp;000.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado (y revisar los saldos iniciales)</p>
      <div class="lect">2. <span class="u u-ve">125 000 celulares a 500</span>; <span class="u u-ve">devolvieron 3 000</span>; <span class="u u-az">pendiente de cobro el 10 % de las ventas netas</span>. 3. <span class="u u-ma">Compras 45 000 000, fletes 70 000 y seguros 30 500</span>; <span class="u u-na">cuentas por pagar = 5 % de las compras</span>; <span class="u u-az">inventario final 4 500 × 300</span>; <span class="u u-ma">se perdieron 10 000</span>, <span class="u u-ve">donación 5 000</span>. 5. <span class="u u-az">Seguro anual pagado 240 000</span> el 1 de enero. 6. <span class="u u-az">Publicidad pagada 540 000 por un año desde el 01/04</span>. 7. <span class="u u-na">Préstamo 1 500 000 en 2 años con cuotas trimestrales</span>, <span class="u u-ma">interés trimestral del 5 %</span>. 8. <span class="u u-mo">Aporte 10 000</span>, <span class="u u-mo">reserva estatutaria 5 % de la utilidad neta</span>, <span class="u u-na">dividendos 2 800 000 pagados en agosto</span>. 9. <span class="u u-ma">Sueldos por mes</span>, luz, limpieza y seguridad. <span class="u u-ma">Impuesto 29.5 %</span>. <span class="u u-na">Otros pagos de operación 2 920 000</span>.</div>
      <p>El periodo es un <b>semestre</b> (enero a junio). Antes de empezar, suma los saldos iniciales: el activo es 260 000 + 2 120 000 + 500 000 + 1 000 000 − 40 000 = <b>3 840 000</b>, pero el patrimonio es 100 000 + 18 000 + 802 000 = <b>920 000</b>, y «no hay cuentas pendientes de pago». ¡No cuadra! Faltan exactamente <b>2 920 000</b>, la misma cifra de los «otros pagos de operación». La forma coherente de leerlo: al 31/12/2024 la empresa debía 2 920 000 de operación (otras cuentas por pagar) y en el semestre los pagó. Ese pago va en el EFE y no en el ER (el gasto ya era de 2024).</p>
      <p>Otro dato raro: un sueldo de 1 720 000 <b>por mes</b> daría 10 320 000 en el semestre y el efectivo terminaría negativo. El solucionario usa 720 000 por mes, que es lo que tiene sentido; aquí también.</p>

      <p class="paso">Paso 2 · Cálculos de lo devengado</p>
      <div class="tbl"><table>
        <thead><tr><th>Dato</th><th>ER (enero a junio)</th><th>EFE</th><th>ESF al 30/06/2025</th></tr></thead>
        <tbody>
          <tr><td>Ventas</td><td>125 000 × 500 = 62 500 000 − devoluciones 1 500 000 = <b>61 000 000</b></td><td>Cobro 90 %: 54 900 000</td><td>CxC 10 %: 6 100 000</td></tr>
          <tr><td>Compras</td><td>En el costo de ventas</td><td>Pago 95 %: 42 750 000; fletes y seguros 100 500</td><td>CxP 5 %: 2 250 000</td></tr>
          <tr><td>Seguro (01/01, 12 meses)</td><td>240 000 × 6/12 = <b>120 000</b></td><td>Pago 240 000</td><td>Seguro por adelantado 120 000</td></tr>
          <tr><td>Publicidad (01/04, 12 meses)</td><td>540 000 × 3/12 = <b>135 000</b></td><td>Pago 540 000</td><td>Publicidad por adelantado 405 000</td></tr>
          <tr><td>Edificio (25 años)</td><td>1 000 000 ÷ 25 ÷ 2 = <b>20 000</b></td><td>—</td><td>Depreciación acumulada 40 000 + 20 000 = 60 000</td></tr>
          <tr><td>Préstamo: 8 cuotas de 187 500</td><td>Intereses: 1.er trimestre 5 % × 1 500 000 = 75 000; 2.º trimestre 5 % × 1 312 500 = 65 625; total <b>140 625</b></td><td>Entra 1 500 000; cuotas 375 000 e intereses 140 625 (financiamiento)</td><td>Saldo 1 125 000: 750 000 corto plazo (4 cuotas) y 375 000 largo plazo (2 cuotas)</td></tr>
          <tr><td>Sueldos</td><td>720 000 × 6 = <b>4 320 000</b></td><td>Pago 4 320 000</td><td>—</td></tr>
        </tbody>
      </table></div>
      <p>El interés se calcula sobre lo que <b>se debe</b> en cada trimestre: después de pagar la primera cuota (31 de marzo), la deuda baja a 1 312 500, y por eso el segundo interés es menor.</p>

      <p class="paso">Paso 3 · Estado de resultados</p>
      <p>La mercadería perdida y la donada cambian la mercadería disponible: la perdida sale (no se vendió) y la donada entra. Por eso se restan y suman en el costo de ventas, y además se muestran como pérdida (gasto) e ingreso en la parte operativa, igual que en el solucionario.</p>
      @@ER@@
      <p>Impuesto: 10 354 275 × 29.5 % = 3 054 511.125; con enteros, <b>3 054 511</b>.</p>

      <p class="paso">Paso 4 · Reservas y estado de cambios en el patrimonio</p>
      <div class="math">\[\text{Tope de la reserva legal}=20\%\times\mo{110\,000}=22\,000\qquad\text{falta para el tope}=22\,000-18\,000=4\,000\]</div>
      <p>El 10 % de la utilidad (729 976) es mucho mayor: la reserva legal solo sube <b>4 000</b>. La reserva estatutaria no tiene tope: 5 % × 7 299 764 = 364 988.2 ≈ <b>364 988</b>.</p>
      @@ECPN@@

      <p class="paso">Paso 5 · Estado de flujo de efectivo</p>
      @@EFE@@

      <p class="paso">Paso 6 · Estado de situación financiera</p>
      @@ESF@@
      <p>Las «otras cuentas por pagar» de 2 920 000 ya no están: se pagaron en el semestre. Los dividendos se pagan en agosto, así que al 30 de junio siguen como pasivo.</p>
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;7&nbsp;299&nbsp;764; reserva legal +S/&nbsp;4&nbsp;000 (llega al tope de 22&nbsp;000); reserva estatutaria S/&nbsp;364&nbsp;988; patrimonio final S/&nbsp;5&nbsp;429&nbsp;764; efectivo final S/&nbsp;5&nbsp;244&nbsp;275; total activo = total pasivo y patrimonio = S/&nbsp;14&nbsp;659&nbsp;275.</div>
    <div class="err"><b>En el material:</b> (1) los saldos iniciales del enunciado no cuadran (activo 3&nbsp;840&nbsp;000 y patrimonio 920&nbsp;000); el solucionario lo compensa con «otros pagos de operación» de 2&nbsp;920&nbsp;000 que salen del efectivo sin ser gasto ni pagar ninguna deuda registrada. (2) El enunciado dice sueldo de 1&nbsp;720&nbsp;000 por mes; el solucionario usa 720&nbsp;000. (3) El solucionario calcula los intereses como 5&nbsp;% de las cuotas pagadas (18&nbsp;750); el interés trimestral de la deuda es 75&nbsp;000 + 65&nbsp;625 = 140&nbsp;625. (4) Clasifica el préstamo al revés (375&nbsp;000 corto plazo y 750&nbsp;000 largo plazo): las 4 cuotas que vencen en los 12 meses siguientes (750&nbsp;000) son corrientes. Por (3) cambian la utilidad neta (7&nbsp;385&nbsp;685.75 en el solucionario), la reserva estatutaria, los tributos por pagar y el efectivo final (5&nbsp;366&nbsp;150 en el solucionario).</div>
  </article>'''
ART = fill(A, HEAD=head('3', 'Claro Parcial: un semestre con préstamo en cuotas y reservas', 3, '<span class="chip bad">Error en el solucionario</span>', 't-int-ajustes t-int-cuadre t-er-reserva', 'ex-int3-1', 'Ver ejemplos similares →'),
           INI=d['ini'], AF=af, GP=gp, ER=d['er'], ECPN=d['ecpn'], EFE=d['efe'], ESF=d['esf'])
