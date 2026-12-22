from common import *
import gamma as G
d = G.d
A = r'''  <article class="ej" id="int1">
    @@HEAD@@
    <div class="enun">
      <p>GA.MMA S.A.C. es una empresa dedicada a la comercialización de electrodomésticos con más de 5 años en el rubro. A finales del año 2023, el gerente general le solicita su ayuda en la preparación del (i) Estado de Situación Financiera, (ii) Estado de Resultados, (iii) Estado de flujo de efectivo y (iv) Estado de Cambios en el Patrimonio neto, basándose en las transacciones mostradas a continuación.</p>
      <p>Información 2023:</p>
      <p>1. La empresa GA.MMA presenta los siguientes saldos al 31/12/2022:</p>
      @@INI@@
      <p>2. El 01/03 se compraron, al contado, activos fijos por un valor de S/&nbsp;50&nbsp;000. Estos cuentan con un valor de rescate del 5&nbsp;% y una vida útil de 8 años.</p>
      <p>3. El 01/06 la gerencia decidió pagar por adelantado S/&nbsp;15&nbsp;000 para el alquiler de un local por 2 años.</p>
      <p>4. El 01/07 los accionistas acordaron realizar un aporte de capital con el fin de aumentar su capacidad de ventas. Para ello, decidieron aportar S/&nbsp;20&nbsp;000 en efectivo y S/&nbsp;50&nbsp;000 en mercadería.</p>
      <p>5. El 10/07 se envió a uno de los gerentes en representación de la empresa a un congreso internacional y se le proporcionó S/&nbsp;15&nbsp;000.</p>
      <p>6. El 31/08 los accionistas acordaron repartir dividendos por S/&nbsp;25&nbsp;000 que serán pagados en marzo de 2024.</p>
      <p>7. El 01/09 se recibió un préstamo del banco por S/&nbsp;72&nbsp;000 pagadero en 36 cuotas iguales mensuales a partir del 1 de octubre. El préstamo genera un interés del 10&nbsp;% anual sobre el capital inicial, el cual se paga junto con el préstamo los primeros días del mes siguiente.</p>
      <p>Información adicional:</p>
      <p>a) Durante el año 2023 se realizaron ventas al contado por S/&nbsp;475&nbsp;000 y S/&nbsp;30&nbsp;000 al crédito obteniendo un margen de ganancia del 60&nbsp;% sobre el costo.</p>
      <p>b) Los gastos mensuales por (i) luz, agua y teléfono y (ii) sueldos ascienden a S/&nbsp;1&nbsp;500 y S/&nbsp;8&nbsp;000, respectivamente. Asimismo, se sabe que dichos conceptos presentan diferentes políticas de pago. En el caso de los conceptos de LAT se sabe que son pagados el primer día del mes siguiente. Por otro lado, los sueldos son pagados a fin de cada mes.</p>
      <p>c) La tasa del impuesto a la renta es de 29.5&nbsp;% y la reserva legal es del 10&nbsp;%.</p>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado</p>
      <div class="lect">2. Se compraron, <span class="u u-az">al contado, activos fijos por 50 000</span>, con <span class="u u-ma">valor de rescate del 5 % y vida útil de 8 años</span>. 3. <span class="u u-az">Pagar por adelantado 15 000 para el alquiler de un local por 2 años</span>. 4. <span class="u u-mo">Aporte de capital</span>: <span class="u u-az">20 000 en efectivo y 50 000 en mercadería</span>. 5. <span class="u u-ma">Se le proporcionó 15 000</span> para un congreso. 6. <span class="u u-mo">Dividendos por 25 000</span> que <span class="u u-na">serán pagados en marzo de 2024</span>. 7. <span class="u u-na">Préstamo de 72 000 en 36 cuotas</span> desde el 1 de octubre, <span class="u u-ma">interés del 10 % anual sobre el capital inicial</span> que <span class="u u-na">se paga el mes siguiente</span>. a) <span class="u u-ve">Ventas al contado 475 000 y al crédito 30 000</span> con <span class="u u-ma">margen del 60 % sobre el costo</span>. b) <span class="u u-ma">Luz, agua y teléfono 1 500 y sueldos 8 000 al mes</span>; LAT <span class="u u-na">se paga el primer día del mes siguiente</span>, sueldos a fin de mes. c) <span class="u u-ma">Impuesto a la renta 29.5 %</span>, <span class="u u-mo">reserva legal 10 %</span>.</div>
      <p>Es un caso de <b>un año completo</b> (enero a diciembre de 2023). No hay datos de compras de mercadería ni de cobranzas de las cuentas por cobrar iniciales: lo que no se menciona se queda igual que al inicio (inversiones, cuentas por pagar comerciales, tributos iniciales).</p>

      <p class="paso">Paso 2 · Tabla de trabajo: ER, EFE y lo que queda en el ESF</p>
      <div class="tbl"><table>
        <thead><tr><th>Dato</th><th>ER (devengado)</th><th>EFE (efectivo)</th><th>ESF al 31/12/2023</th></tr></thead>
        <tbody>
          <tr><td>Ventas</td><td>475 000 + 30 000 = <b>505 000</b></td><td>Cobro 475 000 (operación)</td><td>CxC: 40 000 + 30 000 = 70 000</td></tr>
          <tr><td>Costo de ventas (margen 60 % sobre el costo)</td><td>505 000 ÷ 1.6 = <b>315 625</b></td><td>—</td><td>Mercadería: 330 000 + 50 000 − 315 625 = 64 375</td></tr>
          <tr><td>Activo fijo (01/03)</td><td>Depreciación: (50 000 − 2 500) ÷ 8 = 5 937.5 al año × 10/12 = <b>4 948</b></td><td>Pago 50 000 (inversión)</td><td>Activo fijo 50 000; depreciación acumulada (4 948)</td></tr>
          <tr><td>Alquiler adelantado (01/06, 24 meses)</td><td>625 al mes × 7 meses = <b>4 375</b></td><td>Pago 15 000 (operación)</td><td>Quedan 17 meses: 7 500 corriente (12 meses) y 3 125 no corriente (5 meses)</td></tr>
          <tr><td>Aporte (01/07)</td><td>—</td><td>Entra 20 000 (financiamiento)</td><td>Capital + 70 000; la mercadería ya está en el costo de ventas</td></tr>
          <tr><td>Congreso (10/07)</td><td>Gasto de viaje <b>15 000</b></td><td>Pago 15 000 (operación)</td><td>—</td></tr>
          <tr><td>Dividendos (31/08)</td><td>— (no es gasto)</td><td>— (se pagan en 2024)</td><td>Dividendos por pagar 25 000</td></tr>
          <tr><td>Préstamo (01/09)</td><td>Intereses: 72 000 × 10 % ÷ 12 = 600 al mes × 4 meses = <b>2 400</b></td><td>Entra 72 000; cuotas oct., nov. y dic.: 3 × 2 000 = 6 000; intereses pagados (sept., oct., nov.): 1 800 (financiamiento)</td><td>Préstamo: 66 000 → 24 000 corto plazo y 42 000 largo plazo; intereses por pagar 600 (diciembre)</td></tr>
          <tr><td>Luz, agua y teléfono</td><td>1 500 × 12 = <b>18 000</b></td><td>Pago 1 500 (dic. 2022) + 11 × 1 500 = 18 000</td><td>Otras CxP: 1 500 (diciembre 2023)</td></tr>
          <tr><td>Sueldos</td><td>8 000 × 12 = <b>96 000</b></td><td>Pago 96 000 (operación)</td><td>—</td></tr>
        </tbody>
      </table></div>
      <p>Tres detalles que suelen fallar:</p>
      <ul>
        <li><b>Margen sobre el costo</b>: precio = costo × 1.6, así que costo = ventas ÷ 1.6. No es 40 % de las ventas.</li>
        <li><b>Las «Otras cuentas por pagar» iniciales (1 500)</b> son la luz de diciembre de 2022, que se paga el 1 de enero de 2023. Por eso en 2023 se pagan 12 recibos (diciembre 2022 a noviembre 2023) y queda por pagar el de diciembre 2023.</li>
        <li>El <b>préstamo</b> empieza el 01/09: en 2023 corren 4 meses de interés (septiembre a diciembre), pero el de diciembre se paga en enero de 2024.</li>
      </ul>
      <p>El dinero entregado al gerente se tomó como <b>gasto de viaje</b> (el enunciado no dice que deba rendir cuentas ni devolver nada).</p>

      <p class="paso">Paso 3 · Estado de resultados</p>
      @@ER@@
      <p>Impuesto: 48 652 × 29.5 % = 14 352.34; con enteros, <b>14 352</b>. La utilidad neta es 48 652 − 14 352 = <b>34 300</b>.</p>

      <p class="paso">Paso 4 · Reserva legal y estado de cambios en el patrimonio</p>
      <div class="math">\[\text{Reserva legal}=10\%\times\ve{34\,300}=3\,430\]</div>
      <div class="math">\[\text{Tope}=20\%\times\mo{504\,000}=100\,800\qquad 3\,000+3\,430=6\,430<100\,800\ \checkmark\]</div>
      <p>El capital del tope es el de cierre: 434 000 + 20 000 + 50 000 = 504 000.</p>
      @@ECPN@@

      <p class="paso">Paso 5 · Estado de flujo de efectivo (método directo)</p>
      @@EFE@@
      <p>Las cuotas y los intereses pagados van en <b>financiamiento</b> (criterio del curso). El pago del alquiler adelantado es de operación: es un gasto del negocio pagado antes.</p>

      <p class="paso">Paso 6 · Estado de situación financiera</p>
      @@ESF@@
      <p>Tributos por pagar: 13 500 (saldo inicial, no se dice que se pagó) + 14 352 (impuesto de 2023) = 27 852. El efectivo es el saldo final del EFE y el patrimonio son los saldos finales del ECPN.</p>
      <p class="paso">Paso 7 · Comprobar</p>
      <div class="math">\[\az{815\,252}=\na{158\,952}+\mo{656\,300}\ \checkmark\]</div>
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;34&nbsp;300; reserva legal S/&nbsp;3&nbsp;430; patrimonio final S/&nbsp;656&nbsp;300; efectivo final S/&nbsp;615&nbsp;200; total activo = total pasivo y patrimonio = S/&nbsp;815&nbsp;252.</div>
  </article>'''
ART = fill(A, HEAD=head('1', 'GA.MMA: los cuatro estados de un año', 3, '<span class="chip warnc">Sin solucionario</span>', 't-int-orden t-int-ajustes', 'ex-int1-1', 'Ver ejemplos similares →'),
           INI=d['ini'], ER=d['er'], ECPN=d['ecpn'], EFE=d['efe'], ESF=d['esf'])
