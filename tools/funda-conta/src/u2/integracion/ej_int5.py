from common import *
import kid as K
d = K.d
A = r'''  <article class="ej" id="int5">
    @@HEAD@@
    <div class="enun">
      <p>La empresa Kid se dedica a la compra y venta de juguetes para niños. El contador de la empresa lo contrata a usted para que lo ayude a elaborar los estados financieros al 30 de junio del 2023.</p>
      <p>Saldos al 01 de enero del 2023:</p>
      @@INI@@
      <p>Operaciones del primer semestre del 2023:</p>
      <ul>
        <li>El 01 de enero, la empresa recibe un préstamo de S/&nbsp;700&nbsp;000. Este préstamo se paga los primeros de cada mes y durante 5 años, a partir del 01 de febrero. Se sabe que genera un interés de S/&nbsp;2&nbsp;000 mensuales.</li>
        <li>El 05 de enero, se cobran todas las cuentas por cobrar que no se encontraban provisionadas.</li>
        <li>El 07 de enero, se pagan todas las obligaciones de corto plazo del año anterior.</li>
        <li>El 15 de marzo se declaran y pagan dividendos a los accionistas por S/&nbsp;22&nbsp;000.</li>
        <li>El 30 de marzo los accionistas deciden capitalizar utilidades por S/&nbsp;50&nbsp;000.</li>
        <li>Las ventas del semestre ascendieron a S/&nbsp;600&nbsp;000. La forma de pago se realizó de la siguiente manera: S/&nbsp;40&nbsp;000 con un saldo a favor de un cliente, y al final del periodo queda pendiente de cobro de estas ventas S/&nbsp;60&nbsp;000. Se sabe que la empresa otorgó descuentos o rebajas por ventas al contado por S/&nbsp;15&nbsp;000.</li>
        <li>Las compras del periodo de mercadería ascendieron a S/&nbsp;180&nbsp;000. De este monto queda pendiente de pago S/&nbsp;18&nbsp;000. La empresa recibió rebajas sobre compras de S/&nbsp;1&nbsp;800.</li>
        <li>Se pagaron fletes y seguros sobre compras por S/&nbsp;5&nbsp;000.</li>
        <li>El 17 de abril, se adquirió al contado un vehículo por S/&nbsp;30&nbsp;000.</li>
        <li>Los sueldos mensuales ascendieron a S/&nbsp;5&nbsp;000. Al 30 de junio, se encuentra pendiente de pago S/&nbsp;1&nbsp;290 de sueldos.</li>
        <li>Se recibieron donaciones de mercadería por S/&nbsp;3&nbsp;500. Se otorgaron donaciones de mercadería por S/&nbsp;1&nbsp;000.</li>
        <li>Durante el semestre, se adquirieron acciones por S/&nbsp;25&nbsp;000 con el propósito de especular en su cotización. Al 30 de junio, se vendieron la mitad de ellas obteniéndose una ganancia del 50&nbsp;%.</li>
        <li>Durante el semestre, se vendieron acciones de largo plazo valorizadas en S/&nbsp;66&nbsp;000 con una ganancia del 60&nbsp;%. Además, al 30 de junio se recibieron dividendos por la participación en dichas empresas por S/&nbsp;14&nbsp;000.</li>
        <li>El jefe de almacenes reportó un robo de mercadería por S/&nbsp;12&nbsp;500.</li>
        <li>La empresa otorgó descuentos por pronto pago por S/&nbsp;8&nbsp;900 y recibió descuentos por pronto pago por S/&nbsp;2&nbsp;000.</li>
        <li>Los alquileres pagados por adelantado se amortizan a razón de S/&nbsp;3&nbsp;000 mensuales.</li>
        <li>La tasa de depreciación de los vehículos es del 10&nbsp;% anual. Los muebles y enseres tienen un valor de rescate de S/&nbsp;5&nbsp;000 y una tasa de depreciación del 20&nbsp;%. Las maquinarias y equipos tienen un valor de rescate de S/&nbsp;4&nbsp;000 y una tasa de depreciación de 25&nbsp;%.</li>
        <li>El jefe de tesorería reportó un robo de dinero por S/&nbsp;500.</li>
        <li>En el semestre los accionistas hicieron un aporte de capital de S/&nbsp;32&nbsp;500 en efectivo.</li>
        <li>La cuenta estimación para cuentas de cobranza dudosa es equivalente al 25&nbsp;% del saldo final de las cuentas por cobrar comerciales.</li>
        <li>El inventario final físico de mercadería es de S/&nbsp;23&nbsp;200.</li>
        <li>La tasa del impuesto a la renta es del 29.5&nbsp;% y la reserva legal del 10&nbsp;%.</li>
      </ul>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado</p>
      <div class="lect"><span class="u u-na">Préstamo 700 000 en 60 cuotas mensuales</span> desde el 01/02, <span class="u u-ma">interés 2 000 al mes</span>. <span class="u u-az">Se cobran las cuentas por cobrar no provisionadas</span>. <span class="u u-na">Se pagan las obligaciones de corto plazo de 2022</span>. <span class="u u-mo">Dividendos declarados y pagados 22 000</span>; <span class="u u-mo">capitalización 50 000</span>. <span class="u u-ve">Ventas 600 000</span>: <span class="u u-na">40 000 con el saldo a favor de un cliente</span>, <span class="u u-az">60 000 por cobrar</span>; <span class="u u-ve">rebajas 15 000</span>. <span class="u u-ma">Compras 180 000</span>, <span class="u u-na">18 000 por pagar</span>, <span class="u u-ma">rebajas 1 800, fletes 5 000</span>. <span class="u u-az">Vehículo 30 000</span>. <span class="u u-ma">Sueldos 5 000 al mes</span>, <span class="u u-na">1 290 pendientes</span>. <span class="u u-ve">Donación recibida 3 500</span>, <span class="u u-ma">otorgada 1 000</span>. <span class="u u-az">Acciones para especular 25 000</span>, <span class="u u-ve">venta de la mitad con 50 % de ganancia</span>. <span class="u u-ve">Venta de acciones de largo plazo de 66 000 con 60 % de ganancia</span>, <span class="u u-ve">dividendos 14 000</span>. <span class="u u-ma">Robos de 12 500 en mercadería y 500 en dinero</span>. <span class="u u-ve">Pronto pago concedido 8 900</span>, <span class="u u-ma">obtenido 2 000</span>. <span class="u u-ma">Alquiler 3 000 al mes</span>. <span class="u u-mo">Aporte 32 500</span>. <span class="u u-ma">Estimación 25 % de las cuentas por cobrar</span>. <span class="u u-az">Inventario final 23 200</span>.</div>
      <p>El periodo es un <b>semestre</b>. Hay muchos datos, pero cada uno es de un tipo que ya conoces. Lo nuevo de este caso:</p>
      <ul>
        <li>El <b>anticipo de clientes</b> (60 000 en el pasivo inicial) es dinero que un cliente pagó antes de recibir la mercadería. Cuando se le vende, 40 000 de la venta se «pagan» con ese saldo: no entra efectivo y el pasivo baja a 20 000.</li>
        <li>«Se cobran las cuentas por cobrar <b>no provisionadas</b>»: de 106 000, la parte dudosa (18 600) no se cobra; se cobran 87 400.</li>
        <li>Criterio del curso para el pronto pago: el <b>concedido</b> resta de las ventas brutas y el <b>obtenido</b> resta en el costo de ventas.</li>
      </ul>

      <p class="paso">Paso 2 · Cálculos</p>
      <div class="tbl"><table>
        <thead><tr><th>Dato</th><th>ER</th><th>EFE</th><th>ESF al 30/06/2023</th></tr></thead>
        <tbody>
          <tr><td>Ventas</td><td>600 000 − 15 000 − 8 900 = <b>576 100</b></td><td>87 400 + (600 000 − 40 000 − 60 000) − 15 000 − 8 900 = 563 500</td><td>CxC 18 600 + 60 000 = 78 600; anticipos 20 000</td></tr>
          <tr><td>Estimación (25 %)</td><td>Incobrables: 19 650 − 18 600 = <b>1 050</b></td><td>—</td><td>Estimación (19 650)</td></tr>
          <tr><td>Compras</td><td>En el costo de ventas</td><td>155 500 (de 2022) + 162 000 − 1 800 + 5 000 − 2 000 = 318 700</td><td>CxP 18 000</td></tr>
          <tr><td>Préstamo (60 cuotas de 11 666.67)</td><td>Intereses 2 000 × 6 = <b>12 000</b></td><td>+700 000; 5 cuotas (58 333.33); intereses de enero a mayo (10 000)</td><td>Intereses por pagar 2 000; préstamo 140 000 corto plazo (12 cuotas) y 501 666.67 largo plazo</td></tr>
          <tr><td>Acciones para especular</td><td>Ganancia: 50 % × 12 500 = <b>6 250</b></td><td>(25 000) y +18 750 (inversión)</td><td>Quedan 12 500</td></tr>
          <tr><td>Inversiones de largo plazo</td><td>Ganancia 60 % × 66 000 = <b>39 600</b>; dividendos <b>14 000</b></td><td>+105 600 y +14 000 (inversión)</td><td>166 000 − 66 000 = 100 000</td></tr>
          <tr><td>Depreciación</td><td>Vehículo 30 000 × 10 % × 2/12 = 500; muebles (20 000 − 5 000) × 20 % ÷ 2 = 1 500; maquinarias (24 000 − 4 000) × 25 % ÷ 2 = 2 500</td><td>—</td><td>Acumuladas: 500, 6 500 y 12 500</td></tr>
          <tr><td>Alquiler adelantado</td><td>3 000 × 6 = <b>18 000</b></td><td>—</td><td>26 000 − 18 000 = 8 000</td></tr>
        </tbody>
      </table></div>
      <p>El vehículo se compró el 17 de abril; como en el solucionario, se deprecia desde mayo (2 meses).</p>

      <p class="paso">Paso 3 · Estado de resultados</p>
      @@ER@@
      <p>La mercadería robada y la donada salen de la mercadería disponible (se restan en el costo de ventas) y además se muestran como pérdida y gasto; la recibida en donación entra a la mercadería y es un ingreso.</p>

      <p class="paso">Paso 4 · Reserva legal y ECPN</p>
      <div class="math">\[\text{Capital final}=174\,000+50\,000+32\,500=256\,500\qquad\text{tope}=20\%\times256\,500=51\,300\]</div>
      <p>El 10 % de la utilidad (27 628.95) pasaría el tope: solo se agregan 51 300 − 31 296.75 = <b>20 003.25</b>.</p>
      @@ECPN@@

      <p class="paso">Paso 5 · Estado de flujo de efectivo</p>
      @@EFE@@
      <p>Como en el solucionario, las compras y ventas de acciones y los dividendos cobrados van en inversión; los intereses y los dividendos pagados, en financiamiento (criterio del curso).</p>

      <p class="paso">Paso 6 · Estado de situación financiera</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Ventas netas S/&nbsp;576&nbsp;100; utilidad neta S/&nbsp;276&nbsp;289.50; reserva legal +S/&nbsp;20&nbsp;003.25 (llega al tope de 51&nbsp;300); patrimonio S/&nbsp;589&nbsp;757; efectivo final S/&nbsp;1&nbsp;131&nbsp;174.17; total activo S/&nbsp;1&nbsp;388&nbsp;324.17.</div>
    <div class="err"><b>En el solucionario:</b> los descuentos por pronto pago concedido (8&nbsp;900) y obtenido (2&nbsp;000) están en partidas financieras, y la ganancia por venta de acciones de corto plazo también. Con el criterio del curso, el concedido resta de las ventas brutas (ventas netas 576&nbsp;100, no 585&nbsp;000) y el obtenido resta en el costo de ventas (168&nbsp;000, no 170&nbsp;000). La utilidad antes de impuesto (391&nbsp;900) y todo lo demás no cambian. El cuadro de saldos iniciales no viene en el texto del enunciado (es una imagen); se reconstruyó con el solucionario.</div>
  </article>'''
ART = fill(A, HEAD=head('5', 'Kid: un semestre con anticipos de clientes, acciones y robos', 3, '<span class="chip bad">Error en el solucionario</span>', 't-int-ajustes t-er-ventas t-er-costo', 'ex-int5-1', 'Ver ejemplos similares →'),
           INI=d['ini'], ER=d['er'], ECPN=d['ecpn'], EFE=d['efe'], ESF=d['esf'])
ERRS = '''        <tr><td>5</td><td>Pronto pago concedido (8 900) y obtenido (2 000) en partidas financieras (también la ganancia por venta de acciones de corto plazo); ventas netas 585 000 y costo de ventas 170 000</td><td>Criterio del curso: concedido resta de ventas brutas (ventas netas 576 100), obtenido resta del costo de ventas (168 000) y la ganancia va en la parte operativa; la utilidad no cambia</td></tr>
'''
