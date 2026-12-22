from common import *
import park as P
d = P.d
A = r'''  <article class="ej" id="int7">
    @@HEAD@@
    <div class="enun">
      <p>La empresa Park City se encarga de la compra y venta de artículos para jardines. El contador de la empresa le solicita que elabore los 4 estados financieros al 30 de junio del 2023. Los saldos iniciales al 01 de enero del 2023 son:</p>
      @@INI@@
      <ul>
        <li>En el mes de enero se logran cobrar todas las cuentas por cobrar comerciales. Se otorgan descuentos por pronto pago por S/&nbsp;5&nbsp;000.</li>
        <li>En el mes de febrero se pagan los tributos, las cuentas por pagar comerciales y los sueldos pendientes de pago. Por el pago anticipado de las cuentas por pagar comerciales se obtiene un descuento por pronto pago de S/&nbsp;2&nbsp;400.</li>
        <li>El 01 de marzo, la empresa pagó S/&nbsp;48&nbsp;000 por el alquiler de una tienda. Este pago le da derecho a usar la tienda por un periodo de 4 años.</li>
        <li>El 1 de abril, la empresa recibe un préstamo bancario de S/&nbsp;180&nbsp;000. Este préstamo se pagará todos los primeros días de cada mes, comenzando el 1 de mayo y durante un período de 3 años. Este préstamo genera un interés mensual de S/&nbsp;350, el cual se paga junto con el préstamo.</li>
        <li>El 14 de mayo se adquiere un vehículo al contado para el transporte de la mercadería. El vehículo tuvo un valor de S/&nbsp;55&nbsp;000, con un valor de rescate de S/&nbsp;5&nbsp;000 y una vida útil de 10 años.</li>
        <li>El 1 de junio se vendieron acciones de corto plazo valoradas en S/&nbsp;30&nbsp;000, obteniendo una ganancia del 45&nbsp;% en la venta.</li>
        <li>El 01 de junio se adquirieron al contado acciones de un competidor por S/&nbsp;200&nbsp;000, con la finalidad de tener mayor participación en el mercado.</li>
        <li>Las ventas brutas del semestre ascendieron a S/&nbsp;800&nbsp;000. Se realizaron rebajas sobre ventas por S/&nbsp;5&nbsp;000, y al 31 de diciembre [sic] queda pendiente por cobrar un total de S/&nbsp;25&nbsp;000.</li>
        <li>Las compras de mercadería del año ascendieron a S/&nbsp;150&nbsp;000. Se pagaron S/&nbsp;10&nbsp;000 en fletes y seguros por estas compras, y se recibieron rebajas por S/&nbsp;1&nbsp;000. Al 31 de diciembre [sic] todavía se mantiene una deuda con el proveedor de S/&nbsp;21&nbsp;000.</li>
        <li>El jefe de almacenes reportó un robo de mercadería por S/&nbsp;6&nbsp;000. Se recibieron donaciones de mercadería por S/&nbsp;2&nbsp;000.</li>
        <li>Los inmuebles, maquinarias y equipos tienen una tasa de depreciación de 10&nbsp;%.</li>
        <li>Los gastos de servicios LAT ascendieron a S/&nbsp;21&nbsp;000. Al 30 de junio queda pendiente de pago S/&nbsp;1&nbsp;000.</li>
        <li>El gasto por incobrables es equivalente al 5&nbsp;% del saldo final de las cuentas por cobrar comerciales. El inventario físico de mercadería arrojó S/&nbsp;35&nbsp;000.</li>
        <li>La tasa del impuesto a la renta es de 29.5&nbsp;% y la tasa de la reserva legal es de 10&nbsp;%.</li>
        <li>Los accionistas deciden hacer una inyección de capital de S/&nbsp;65&nbsp;000, capitalizar el 30&nbsp;% de las utilidades netas y repartir utilidades equivalentes al 15&nbsp;% de la utilidad neta (al 30 de junio ya se repartieron los dividendos).</li>
      </ul>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado</p>
      <div class="lect"><span class="u u-az">Se cobran las cuentas por cobrar</span> con <span class="u u-ve">pronto pago concedido 5 000</span>. <span class="u u-na">Se pagan tributos, proveedores y sueldos de 2022</span>, con <span class="u u-ma">pronto pago obtenido 2 400</span>. <span class="u u-az">Alquiler pagado por 4 años: 48 000</span>. <span class="u u-na">Préstamo 180 000 en 36 cuotas</span> desde mayo, <span class="u u-ma">interés 350 al mes</span>. <span class="u u-az">Vehículo 55 000</span>. <span class="u u-ve">Venta de acciones con 45 % de ganancia</span>. <span class="u u-az">Acciones de un competidor 200 000 (largo plazo)</span>. <span class="u u-ve">Ventas 800 000</span>, <span class="u u-az">25 000 por cobrar</span>. <span class="u u-ma">Compras 150 000</span>, <span class="u u-na">deuda 21 000</span>. <span class="u u-ma">LAT 21 000</span>, <span class="u u-na">1 000 pendiente</span>. <span class="u u-mo">Aporte 65 000, capitalización 30 % y dividendos 15 % pagados</span>.</div>
      <p>El periodo es un semestre (enero a junio); donde el enunciado dice «31 de diciembre» debe leerse 30 de junio.</p>
      <p class="paso">Paso 2 · Cálculos</p>
      <ul>
        <li>Alquiler: 48 000 ÷ 48 meses = 1 000 al mes; gasto de marzo a junio = 4 000; quedan 12 000 corto plazo y 32 000 largo plazo.</li>
        <li>Préstamo: 36 cuotas de 5 000; pagadas mayo y junio (10 000); quedan 170 000: 60 000 corto plazo y 110 000 largo plazo. Intereses: abril a junio = 1 050; pagados 700; por pagar 350.</li>
        <li>Vehículo: (55 000 − 5 000) ÷ 10 = 5 000 al año; mayo y junio ≈ 833. Inmuebles: 150 000 × 10 % ÷ 2 = 7 500.</li>
        <li>Venta de acciones: 30 000 × 1.45 = 43 500; ganancia 13 500.</li>
        <li>Pronto pago: el concedido (5 000) resta de las ventas; el obtenido (2 400) resta del costo de ventas.</li>
      </ul>
      <p class="paso">Paso 3 · Estado de resultados</p>
      @@ER@@
      <p class="paso">Paso 4 · ECPN</p>
      <p>Con la utilidad neta 437 993: reserva legal 43 799; capitalización 131 398; dividendos 65 699. Tope: 20 % × 496 398 = 99 280; 4 140 + 43 799 = 47 939, no se pasa.</p>
      @@ECPN@@
      <p class="paso">Paso 5 · EFE</p>
      @@EFE@@
      <p class="paso">Paso 6 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Ventas netas S/&nbsp;790&nbsp;000; utilidad neta S/&nbsp;437&nbsp;993; patrimonio S/&nbsp;778&nbsp;694; efectivo final S/&nbsp;612&nbsp;401; total activo S/&nbsp;1&nbsp;154&nbsp;318.</div>
    <div class="err"><b>En el material:</b> el solucionario registra el pronto pago concedido (5&nbsp;000) como gasto y el obtenido (2&nbsp;400) como ingreso; con el criterio del curso, el concedido resta de las ventas (790&nbsp;000) y el obtenido del costo de ventas (142&nbsp;600). La utilidad antes de impuesto no cambia (621&nbsp;267 con enteros). El enunciado dice «al 31 de diciembre» y «compras del año» en un caso que cierra el 30 de junio.</div>
  </article>'''
ART = fill(A, HEAD=head('7', 'Park City: pronto pago, alquiler de 4 años y capitalización', 3, '<span class="chip bad">Error en el solucionario</span>', 't-int-ajustes t-er-ventas t-er-costo', 'ex-int7-1', 'Ver ejemplos similares →'),
           INI=d['ini'], ER=d['er'], ECPN=d['ecpn'], EFE=d['efe'], ESF=d['esf'])
ERRS = '''        <tr><td>7</td><td>Pronto pago concedido (5 000) como gasto y obtenido (2 400) como ingreso; enunciado: «al 31 de diciembre» en un semestre</td><td>Ventas netas 790 000 y costo de ventas 142 600 (la utilidad no cambia); leer 30 de junio</td></tr>
'''
