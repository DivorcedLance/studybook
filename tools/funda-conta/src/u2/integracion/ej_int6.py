from common import *
import xtrack as X
d = X.d
A = r'''  <article class="ej" id="int6">
    @@HEAD@@
    <div class="enun">
      <p>El contador de la empresa X Track le solicita que elabore el Estado de Resultados de junio a diciembre del 2022, el Estado de Situación Financiera al 31 de diciembre del 2022, el Estado de Cambios en el Patrimonio Neto de junio a diciembre del 2022 y el Estado de Flujo de Efectivo de junio a diciembre del 2022.</p>
      <p>El 01 de junio se constituye la empresa con efectivo S/&nbsp;2&nbsp;300&nbsp;000, mercadería S/&nbsp;98&nbsp;000 y equipos S/&nbsp;50&nbsp;000.</p>
      <ul>
        <li>El 1 de junio se adquieren acciones de la empresa Z por S/&nbsp;100&nbsp;000 al contado con el objetivo de aumentar la participación en el mercado.</li>
        <li>El 14 de junio se le entrega S/&nbsp;14&nbsp;000 al proveedor Necaxa para ser utilizado en una futura compra.</li>
        <li>Las ventas del semestre fueron de S/&nbsp;1&nbsp;750&nbsp;000. Se realizaron rebajas sobre ventas por S/&nbsp;25&nbsp;000 y de estas ventas permanecen pendientes de cobro S/&nbsp;50&nbsp;000.</li>
        <li>Durante el semestre, los clientes realizan devoluciones por S/&nbsp;10&nbsp;000 y se les devolvió el dinero correspondiente.</li>
        <li>Los descuentos por pronto pago otorgados a los clientes ascendieron a S/&nbsp;9&nbsp;000.</li>
        <li>Durante el semestre se realizaron compras de mercadería por S/&nbsp;250&nbsp;000. Se utilizó la mitad del saldo a favor que se tenía con el proveedor Necaxa, y se pagó el 80&nbsp;% del saldo restante, quedando una deuda pendiente.</li>
        <li>De las compras al contado, se recibieron rebajas por S/&nbsp;5&nbsp;100 y se recibieron descuentos por pronto pago de S/&nbsp;2&nbsp;140.</li>
        <li>El 01 de julio, la empresa paga por adelantado la suma de S/&nbsp;36&nbsp;000 por concepto de alquiler de una oficina por un periodo de 3 años.</li>
        <li>El 01 de agosto se adquiere al contado un vehículo por S/&nbsp;35&nbsp;000.</li>
        <li>El 1 de agosto se recibe un préstamo por S/&nbsp;480&nbsp;000 por 4 años. Este préstamo será pagado en cuotas iguales todos los 1 de cada mes a partir del 1 de setiembre. El préstamo genera un interés de S/&nbsp;500 mensuales.</li>
        <li>El 12 de setiembre, el jefe de almacenes devuelve mercadería al proveedor de una compra al contado por S/&nbsp;4&nbsp;000 (se deja el dinero como un saldo a favor de la empresa).</li>
        <li>El 25 de setiembre se roban de los almacenes mercadería valorizada en S/&nbsp;2&nbsp;000. El 30 de setiembre se recibe la donación de mercadería por S/&nbsp;6&nbsp;000.</li>
        <li>El 12 de octubre la empresa adquiere acciones en la bolsa de valores para especular con las cotizaciones por S/&nbsp;90&nbsp;000.</li>
        <li>El 01 de noviembre se le otorga al gerente de ventas y al gerente de operaciones la suma de S/&nbsp;10&nbsp;000, a cada uno, para que lo utilicen en un viaje de negocios. El 20 de noviembre retorna del viaje el gerente de ventas y presenta gastos sustentables por S/&nbsp;8&nbsp;000. El resto del dinero quedó pendiente de pago.</li>
        <li>El 15 de diciembre el banco deposita S/&nbsp;1&nbsp;500 por concepto de intereses generados por las cuentas de ahorros de la empresa.</li>
        <li>El 27 de diciembre la empresa vende la mitad de los valores negociables en S/&nbsp;80&nbsp;000.</li>
        <li>El 28 de diciembre se recibe el pago de S/&nbsp;56&nbsp;000 de un cliente para ser utilizado en una futura venta.</li>
        <li>Los sueldos mensuales ascienden a S/&nbsp;3&nbsp;000; los de noviembre y diciembre no han sido pagados. Los servicios de luz, agua y teléfono mensuales ascienden a S/&nbsp;1&nbsp;200; el recibo de diciembre no ha sido pagado.</li>
        <li>Los equipos tienen un valor de rescate de S/&nbsp;5&nbsp;000 y una vida útil de 5 años. Los vehículos tienen un valor de rescate de S/&nbsp;5&nbsp;000 y una tasa de depreciación de 20&nbsp;% anual.</li>
        <li>Se reciben dividendos por las acciones en la empresa Z por S/&nbsp;12&nbsp;900.</li>
        <li>El gasto de provisión del periodo es equivalente al 2&nbsp;% del saldo final de las cuentas por cobrar comerciales. El inventario final de mercadería es de S/&nbsp;25&nbsp;000.</li>
        <li>El impuesto a la renta es de 29.5&nbsp;% y la reserva legal del 10&nbsp;% de la utilidad neta. Se declaran dividendos equivalentes al 20&nbsp;% de la utilidad neta, que serán pagados en marzo del próximo año, y se capitalizan utilidades equivalentes al 25&nbsp;% de la utilidad neta.</li>
      </ul>
    </div>
    <div class="sol">
      <p class="paso">Paso 1 · Leer el enunciado</p>
      <div class="lect"><span class="u u-mo">Se constituye la empresa</span> con <span class="u u-az">efectivo, mercadería y equipos</span>. <span class="u u-az">Acciones de Z (largo plazo) 100 000</span>. <span class="u u-az">Entrega de 14 000 a un proveedor para una futura compra</span>. <span class="u u-ve">Ventas 1 750 000</span>, <span class="u u-ve">rebajas 25 000, devoluciones 10 000, pronto pago 9 000</span>, <span class="u u-az">50 000 por cobrar</span>. <span class="u u-ma">Compras 250 000</span>, <span class="u u-na">deuda pendiente</span>. <span class="u u-az">Alquiler adelantado por 3 años</span>. <span class="u u-na">Préstamo 480 000 en 48 cuotas</span>, <span class="u u-ma">interés 500 al mes</span>. <span class="u u-az">Devolución a proveedor como saldo a favor</span>. <span class="u u-az">Entregas a rendir 20 000</span>, <span class="u u-ma">gastos sustentados 8 000</span>. <span class="u u-ve">Intereses ganados 1 500</span>, <span class="u u-ve">ganancia en venta de valores</span>, <span class="u u-na">anticipo de un cliente 56 000</span>. <span class="u u-na">Sueldos y luz pendientes</span>. <span class="u u-mo">Reserva 10 %, dividendos 20 % y capitalización 25 % de la utilidad neta</span>.</div>
      <p>El periodo va del 1 de junio al 31 de diciembre: <b>7 meses</b>. La empresa empieza ese día, así que no hay saldos anteriores: el capital inicial es lo aportado (2 300 000 + 98 000 + 50 000 = 2 448 000).</p>
      <p class="paso">Paso 2 · Las cuentas «raras» de este caso</p>
      <div class="tbl"><table>
        <thead><tr><th>Dato</th><th>Qué es</th><th>ESF al 31/12</th></tr></thead>
        <tbody>
          <tr><td>Entrega al proveedor Necaxa (14 000) y devolución a proveedor como saldo a favor (4 000)</td><td><span class="c-act">Anticipo a proveedores</span>: un derecho a recibir mercadería. Se usa la mitad (7 000) en la compra.</td><td>14 000 − 7 000 + 4 000 = 11 000</td></tr>
          <tr><td>20 000 a los gerentes</td><td><span class="c-act">Entregas a rendir cuenta</span>. El de ventas sustenta 8 000 (gasto de viáticos) y debe devolver 2 000 (otra cuenta por cobrar).</td><td>Entregas 10 000 (gerente de operaciones); otras CxC 2 000</td></tr>
          <tr><td>Cobro de 56 000 para una futura venta</td><td><span class="c-pas">Anticipo de clientes</span>: aún no hay venta, así que no es ingreso.</td><td>56 000 en el pasivo</td></tr>
          <tr><td>Compras: 250 000 − 7 000 = 243 000; se paga el 80 %</td><td>Pago 194 400</td><td>CxP 48 600</td></tr>
          <tr><td>Préstamo: 48 cuotas de 10 000 desde setiembre</td><td>4 cuotas pagadas; interés 500 × 5 meses = 2 500, pagados 2 000</td><td>Corto plazo 120 000, largo plazo 320 000, intereses por pagar 500</td></tr>
        </tbody>
      </table></div>
      <p>Depreciación: equipos (50 000 − 5 000) ÷ 5 × 7/12 = 5 250; vehículo (35 000 − 5 000) × 20 % × 5/12 = 2 500. Alquiler: 36 000 ÷ 36 = 1 000 al mes, 6 meses de gasto; quedan 12 000 corto plazo y 18 000 largo plazo.</p>
      <p class="paso">Paso 3 · Estado de resultados</p>
      @@ER@@
      <p>Con enteros: impuesto 1 388 990 × 29.5 % = 409 752.05 ≈ 409 752.</p>
      <p class="paso">Paso 4 · ECPN</p>
      <p>Con la utilidad neta 979 238: reserva legal 97 924; dividendos 195 848; capitalización 244 810. Tope de la reserva: 20 % × 2 692 810 = 538 562, no se pasa.</p>
      @@ECPN@@
      <p class="paso">Paso 5 · EFE</p>
      @@EFE@@
      <p>Igual que el solucionario: los intereses (cobrados y pagados) van en financiamiento; las compras y ventas de acciones y los dividendos cobrados, en inversión.</p>
      <p class="paso">Paso 6 · ESF</p>
      @@ESF@@
    </div>
    <div class="resp"><b>Respuesta</b>Ventas netas S/&nbsp;1&nbsp;706&nbsp;000; utilidad neta S/&nbsp;979&nbsp;238; patrimonio S/&nbsp;3&nbsp;231&nbsp;390; efectivo final S/&nbsp;4&nbsp;040&nbsp;040; total activo S/&nbsp;4&nbsp;389&nbsp;290.</div>
    <div class="err"><b>En el solucionario:</b> el pronto pago concedido (9&nbsp;000) y el obtenido (2&nbsp;140) están en partidas financieras. Con el criterio del curso, el concedido resta de las ventas brutas (ventas netas 1&nbsp;706&nbsp;000, no 1&nbsp;715&nbsp;000) y el obtenido resta del costo de ventas (315&nbsp;760, no 317&nbsp;900). La utilidad antes de impuesto (1&nbsp;388&nbsp;990) no cambia; las diferencias de céntimos en el impuesto y la reserva son porque aquí se trabaja con enteros. También pone la ganancia en la venta de valores negociables (35&nbsp;000) en partidas financieras; aquí va en la parte operativa, como las demás ganancias por venta de activos. Además, el enunciado llama «semestre» a un periodo de 7 meses.</div>
  </article>'''
ART = fill(A, HEAD=head('6', 'X Track: empresa nueva con anticipos, entregas a rendir y préstamo', 3, '<span class="chip bad">Error en el solucionario</span>', 't-int-ajustes t-er-ventas', 'ex-int6-1', 'Ver ejemplos similares →'),
           ER=d['er'], ECPN=d['ecpn'], EFE=d['efe'], ESF=d['esf'])
ERRS = '''        <tr><td>6</td><td>Pronto pago concedido (9 000) y obtenido (2 140) en partidas financieras (también la ganancia por venta de valores, 35 000); ventas netas 1 715 000 y costo de ventas 317 900</td><td>Ventas netas 1 706 000, costo de ventas 315 760 y la ganancia en la parte operativa; la utilidad no cambia</td></tr>
'''
