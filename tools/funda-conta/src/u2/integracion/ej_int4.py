from common import *
import rider as R
d = R.d
gp = '''<div class="tbl"><table><thead><tr><th>Concepto</th><th>Monto (en soles)</th></tr></thead><tbody><tr><td>Sueldos</td><td>8&nbsp;000 (mensuales)</td></tr><tr><td>Agua, luz y teléfono</td><td>12&nbsp;000 (anual)</td></tr></tbody></table></div>'''
A = r'''  <article class="ej" id="int4">
    @@HEAD@@
    <div class="enun">
      <p>La compañía Rider S.A.C. se dedica a la comercialización de bicicletas. El Gerente General le encarga a usted la elaboración de los siguientes estados financieros: Estado de Situación Financiera al 31-12-2023, Estado de Resultados Integrales del 01-01-2023 al 31-12-2023, Estado de Cambios en el Patrimonio Neto del 01-01-2023 al 31-12-2023 y Estado de Flujo de Efectivo del 01-01-23 al 31-12-23. Para lo cual se le proporciona la siguiente información:</p>
      <p>Saldos al 31 de diciembre de 2022:</p>
      @@INI@@
      <ul>
        <li>Durante el año 2023 la empresa ha vendido 3&nbsp;115 bicicletas a un precio de S/&nbsp;200 cada una, bajo las siguientes condiciones: 70&nbsp;% al contado y 30&nbsp;% al crédito. De las ventas al crédito los clientes devolvieron 15 bicicletas por encontrarse defectuosas.</li>
        <li>El Gerente Financiero informó que hasta el 31 de diciembre no se ha cobrado el 10&nbsp;% de las ventas realizadas al crédito.</li>
        <li>Las comisiones que se les paga a los vendedores equivalen al 2&nbsp;% sobre las ventas netas del período. Al 31 de diciembre, se tiene pendiente de pago S/&nbsp;3&nbsp;000 por este concepto.</li>
        <li>Las compras del año fueron de S/&nbsp;269&nbsp;500, de los cuales S/&nbsp;69&nbsp;500 corresponden a compras realizadas al crédito. Además, se pagaron fletes y seguros relacionados con las compras por S/&nbsp;10&nbsp;500. De las compras al crédito se devolvieron 15 bicicletas a un costo de S/&nbsp;80 cada una porque presentaban defectos de fabricación.</li>
        <li>El 1 de enero, la empresa puso en alquiler el quinto piso de su inmueble por un periodo de tres años. Por esta operación recibió en efectivo S/&nbsp;18&nbsp;000 por todo el periodo pactado.</li>
        <li>El 1 de enero, se contrató un seguro por un año contra robo e incendio por el que se desembolsó S/&nbsp;24&nbsp;000.</li>
        <li>Por sugerencia del departamento de marketing, el 01/09/2023 se contrató y canceló publicidad en periódicos y revistas por S/&nbsp;54&nbsp;000. El periodo pactado para el lanzamiento de la publicidad es del 01/09/2023 al 30/09/2023.</li>
        <li>Las cuentas bancarias de la empresa generaron intereses por S/&nbsp;2&nbsp;000 que ya fueron depositados por los bancos. Además, los bancos cobraron S/&nbsp;100 por concepto de mantenimiento de cuentas corrientes.</li>
        <li>En abril la empresa adquirió acciones de CNC por S/&nbsp;5&nbsp;000 debido a su exceso de liquidez y estima venderlas en el corto plazo.</li>
        <li>El 1 de mayo, la empresa recibió un préstamo del banco por S/&nbsp;28&nbsp;000. Este préstamo lo pagará en dos años, en cuatro cuotas semestrales (la primera cuota se pagará el 01 de octubre). Dicha deuda genera un interés mensual de S/&nbsp;500. Los intereses se pagarán junto con cada cuota.</li>
        <li>El 30 de junio, se efectuó un aporte de capital de S/&nbsp;10&nbsp;000 en efectivo.</li>
        <li>El inventario al 31/12/2022 [sic] mostró un stock de 1&nbsp;900 bicicletas a un costo de S/&nbsp;80 cada una.</li>
        <li>Gastos pagados en efectivo: ver la tabla.</li>
        <li>El gasto por incobrables es equivalente al 5&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>
        <li>Los inmuebles, maquinarias y equipos se deprecian a razón de 10&nbsp;% anual, y los muebles y enseres tienen un valor de rescate de S/&nbsp;4&nbsp;000 y se deprecian 20&nbsp;% anual.</li>
        <li>La tasa del impuesto a la renta es del 29.5&nbsp;% y la tasa de la reserva legal es del 10&nbsp;%.</li>
        <li>El 31 de diciembre se acordó efectuar una reserva estatutaria equivalente al 5&nbsp;% de las utilidades netas del ejercicio, repartir dividendos por S/&nbsp;50&nbsp;000 (serán pagados en enero de 2024) y capitalizar el 12&nbsp;% de las utilidades netas del periodo.</li>
      </ul>
      @@GP@@
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado (y revisar los saldos)</p>
      <div class="lect"><span class="u u-ve">3 115 bicicletas a 200</span>, <span class="u u-az">70 % al contado y 30 % al crédito</span>; <span class="u u-ve">devolvieron 15</span>; <span class="u u-az">no se ha cobrado el 10 % de las ventas al crédito</span>. <span class="u u-ma">Comisiones 2 % de las ventas netas</span>, <span class="u u-na">pendiente 3 000</span>. <span class="u u-ma">Compras 269 500</span>, <span class="u u-na">69 500 al crédito</span>, <span class="u u-ma">fletes y seguros 10 500</span>, <span class="u u-na">devolución de 15 × 80</span>. <span class="u u-na">Alquiler cobrado por 3 años: 18 000</span>. <span class="u u-ma">Seguro de un año 24 000</span>. <span class="u u-ma">Publicidad de septiembre 54 000</span>. <span class="u u-ve">Intereses ganados 2 000</span>; <span class="u u-ma">mantenimiento 100</span>. <span class="u u-az">Acciones de corto plazo 5 000</span>. <span class="u u-na">Préstamo 28 000 en 4 cuotas semestrales</span>, <span class="u u-ma">interés 500 al mes</span>. <span class="u u-mo">Aporte 10 000</span>. <span class="u u-az">Inventario final 1 900 × 80</span>. <span class="u u-ma">Incobrables 5 % de las cuentas por cobrar</span>. <span class="u u-ma">Depreciación 10 % y (muebles − 4 000) × 20 %</span>. <span class="u u-mo">Reserva estatutaria 5 %, dividendos 50 000, capitalizar 12 %</span>.</div>
      <p>Dos datos del enunciado están mal escritos y hay que darse cuenta:</p>
      <ul>
        <li>Con muebles y enseres de 8&nbsp;000, el activo inicial suma 478&nbsp;000 y el patrimonio 490&nbsp;000: no cuadra. Con <b>20&nbsp;000</b> (lo que usa el solucionario) cuadra exacto, y además la depreciación con valor de rescate de 4&nbsp;000 tiene sentido. Se toma 20&nbsp;000.</li>
        <li>El inventario «al 31/12/2022» es el <b>final</b>, al 31/12/2023: el inicial ya está en los saldos (121&nbsp;200).</li>
      </ul>

      <p class="paso">Paso 2 · Cálculos</p>
      <div class="tbl"><table>
        <thead><tr><th>Dato</th><th>ER</th><th>EFE</th><th>ESF al 31/12/2023</th></tr></thead>
        <tbody>
          <tr><td>Ventas</td><td>623 000 − 3 000 = <b>620 000</b></td><td>Contado 436 100; crédito (186 900 − 3 000) × 90 % = 165 510</td><td>CxC 18 390; estimación (920)</td></tr>
          <tr><td>Comisiones</td><td>2 % × 620 000 = <b>12 400</b></td><td>Pagadas 9 400</td><td>Por pagar 3 000</td></tr>
          <tr><td>Compras</td><td>Costo de ventas: 121 200 + 269 500 + 10 500 − 1 200 − 152 000 = <b>248 000</b></td><td>Contado 200 000 + fletes 10 500</td><td>CxP: 69 500 − 1 200 = 68 300</td></tr>
          <tr><td>Alquiler cobrado (3 años)</td><td>Ingreso <b>6 000</b> (un año)</td><td>Cobro 18 000 (operación)</td><td>Alquiler cobrado por adelantado: 6 000 corto plazo y 6 000 largo plazo (es un <b>pasivo</b>: se debe el uso del piso)</td></tr>
          <tr><td>Préstamo 28 000 (4 cuotas de 7 000)</td><td>Intereses: mayo a diciembre, 8 × 500 = <b>4 000</b></td><td>Cuota del 01/10: 7 000; intereses de mayo a septiembre: 2 500</td><td>Intereses por pagar 1 500; préstamo 21 000: cuotas de abril y octubre de 2024 (14 000) corto plazo; abril de 2025 (7 000) largo plazo</td></tr>
          <tr><td>Depreciación</td><td>10 % × 320 000 = 32 000; (20 000 − 4 000) × 20 % = 3 200</td><td>—</td><td>Acumuladas: 48 667 y 11 200</td></tr>
          <tr><td>Incobrables</td><td>5 % × 18 390 = 919.50 ≈ <b>920</b></td><td>—</td><td>Estimación (920)</td></tr>
        </tbody>
      </table></div>

      <p class="paso">Paso 3 · Estado de resultados</p>
      @@ER@@
      <p>Impuesto: 141 380 × 29.5 % = 41 707.1 ≈ 41 707. Trabajamos con enteros.</p>

      <p class="paso">Paso 4 · Reservas, capitalización y ECPN</p>
      <p>Las tres salen de la utilidad neta (99 673): reserva legal 10 % = 9 967; reserva estatutaria 5 % = 4 984; capitalización 12 % = 11 961 (pasa de resultados acumulados a capital). Tope de la reserva legal: 20 % × 231 961 = 46 392; 18 000 + 9 967 = 27 967, no se pasa.</p>
      @@ECPN@@

      <p class="paso">Paso 5 · Estado de flujo de efectivo</p>
      @@EFE@@
      <p>Siguiendo el solucionario, los intereses cobrados y pagados (y el cargo bancario) se ponen en financiamiento. El alquiler cobrado por adelantado es de operación: es un ingreso del negocio cobrado antes.</p>

      <p class="paso">Paso 6 · Estado de situación financiera</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Utilidad neta S/&nbsp;99&nbsp;673; patrimonio S/&nbsp;549&nbsp;673; efectivo final S/&nbsp;292&nbsp;577; total activo = pasivo + patrimonio = S/&nbsp;747&nbsp;180.</div>
    <div class="err"><b>En el material:</b> (1) el enunciado pone muebles y enseres en 8&nbsp;000 (el solucionario usa 20&nbsp;000, que es lo que hace cuadrar los saldos) y fecha el inventario final como 31/12/2022. (2) El solucionario no registra el cargo bancario de 100: su utilidad antes de impuesto es 141&nbsp;480.50 y su efectivo final 292&nbsp;677 (100 de más). (3) Clasifica el préstamo al revés (7&nbsp;000 corto plazo y 14&nbsp;000 largo plazo): las cuotas de abril y octubre de 2024 vencen en los 12 meses siguientes y son corrientes. (4) Los títulos del ECPN y del EFE dicen «del 01 de junio»; el periodo es todo 2023.</div>
  </article>'''
ART = fill(A, HEAD=head('4', 'Rider: comisiones, alquiler cobrado por adelantado y capitalización', 3, '<span class="chip bad">Error en el solucionario</span>', 't-int-ajustes t-int-cuadre', 'ex-int4-1', 'Ver ejemplos similares →'),
           INI=d['ini'], GP=gp, ER=d['er'], ECPN=d['ecpn'], EFE=d['efe'], ESF=d['esf'])
