from lib import *

def panel():
    B = []
    B.append('''  <div class="box"><p>El <b>estado de cambios en el patrimonio neto</b> (ECPN) cuenta qué le pasó durante el periodo a lo que es de los dueños: cuánto aportaron, cuánto ganó la empresa, cuánto se repartió y cuánto se guardó en reservas. Se arma <b>después</b> del estado de resultados (necesita la utilidad neta) y su saldo final es el patrimonio del estado de situación financiera.</p></div>''')

    B.append('''  <div class="box" id="t-pn-elementos">
    <h2 class="t-mo">1. Qué hay dentro del patrimonio</h2>
    <p>El patrimonio neto es lo que queda para los dueños cuando a los activos se les restan las deudas:</p>
    <div class="math">\\[\\mo{\\text{Patrimonio neto}}=\\az{\\text{Activo}}-\\na{\\text{Pasivo}}\\]</div>
    <p>Se divide en cuentas según <b>de dónde salió</b> ese patrimonio:</p>
    <ul>
      <li><b class="c-pn">Capital social</b>: los aportes de los socios para formar o agrandar la empresa. En una S.A. (o S.A.C.) se representa con <b>acciones</b>; en una S.R.L. o S.C.R.L., con <b>participaciones</b>.</li>
      <li><b class="c-pn">Excedente de revaluación</b>: el mayor valor que se le reconoce a un activo fijo (un inmueble, por ejemplo) cuando una tasación dice que vale más. No es una ganancia del año: va directo al patrimonio.</li>
      <li><b class="c-pn">Reservas</b>: utilidades que se «separan» y no se reparten: la <b>legal</b> (obligatoria), la <b>estatutaria</b>, la <b>contractual</b> y la <b>facultativa</b> o voluntaria.</li>
      <li><b class="c-pn">Resultados acumulados</b> (también llamados utilidades retenidas, utilidades no distribuidas o utilidades acumuladas): las utilidades de este año y de años anteriores a las que los dueños todavía no les han dado un destino.</li>
    </ul>
    <div class="steps-box"><ol><li>Busca el <b>saldo inicial</b> de cada cuenta del patrimonio (es el saldo final del año anterior).</li><li>Para cada hecho del enunciado, pregúntate: ¿qué cuenta del patrimonio sube y cuál baja? ¿Entra o sale algo de la empresa?</li><li>Al final, el patrimonio total debe coincidir con activo menos pasivo del estado de situación financiera.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>
      <li>Hay movimientos que <b>cambian el total</b> del patrimonio (la utilidad o la pérdida del año, los aportes, la declaración de dividendos en efectivo) y movimientos que solo <b>pasan plata de una columna a otra</b> (constituir reservas, capitalizar utilidades, dar dividendos en acciones). Los segundos no hacen más rica ni más pobre a la empresa.</li>
      <li>La utilidad neta del año <b>entra a resultados acumulados</b>. Desde ahí se reparte (dividendos), se guarda (reservas) o se convierte en capital (capitalización).</li>
      <li>«Dividendos por pagar» <b>no es patrimonio</b>: es una deuda con los accionistas, un <span class="c-pas">pasivo</span>. Trampa frecuente en las preguntas de opción múltiple.</li>
      <li>Un resultado acumulado <b>negativo</b> (pérdidas de años anteriores) resta dentro del patrimonio; se escribe entre paréntesis.</li>
    </ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pn-elementos">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-pn-reservas">
    <h2 class="t-mo">2. Las reservas y la reserva legal con su tope</h2>
    <p>Una reserva es una parte de las utilidades que la empresa <b>decide (o está obligada a) no repartir</b>. Sale de resultados acumulados y pasa a una columna propia: el total del patrimonio no cambia.</p>
    <ul>
      <li><b>Reserva legal</b>: la exige la Ley General de Sociedades (art. 229). Un mínimo del 10 % de la utilidad de cada ejercicio, después del impuesto a la renta, se destina a la reserva legal hasta que ella alcance la <b>quinta parte (20 %) del capital</b>. Lo que pase de ese límite ya no es reserva legal.</li>
      <li><b>Reserva estatutaria</b>: la que mandan los estatutos de la empresa (por ejemplo, «8 % de la utilidad neta»).</li>
      <li><b>Reserva contractual</b>: la que obliga un contrato (por ejemplo, un banco que pide guardar utilidades mientras dure el préstamo).</li>
      <li><b>Reserva facultativa o voluntaria</b>: la que deciden los accionistas en junta, sin que nadie los obligue.</li>
    </ul>
    <p>Criterio del curso para la reserva legal:</p>
    <p>La reserva legal del año es <b>la menor</b> de estas dos cifras:</p>
    <div class="math">\\[\\text{(a)}\\quad10\\%\\times\\ve{\\text{utilidad neta}}\\]</div>
    <div class="math">\\[\\text{(b)}\\quad20\\%\\times\\mo{\\text{capital al cierre}}-\\mo{\\text{reserva inicial}}\\]</div>
    <div class="steps-box"><ol><li>Calcula el <b>10 % de la utilidad neta</b> (después del impuesto a la renta). Si hubo pérdida, no hay reserva.</li><li>Calcula el <b>capital social al cierre</b>: capital inicial + aportes + capitalizaciones + dividendos en acciones del periodo.</li><li><b>Tope</b> = 20 % de ese capital. <b>Espacio</b> = tope − reserva legal que ya había.</li><li>La reserva del año es lo <b>menor</b> entre el 10 % y el espacio (si el espacio es 0, no se reserva nada).</li><li>Asiento: se carga <span class="c-pn">resultados acumulados</span> y se abona <span class="c-pn">reserva legal</span>.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>
      <li>El 10 % se calcula sobre la utilidad <b>neta</b>, no sobre la utilidad antes de impuestos. Error clásico.</li>
      <li>El tope se mide con el capital <b>al cierre del periodo</b>, incluidos los aportes y las capitalizaciones del año. Así lo resuelven los solucionarios de PC2 2026-0 y 2025-2 y la pregunta 9 del parcial 2025-0 (donde una alternativa trampa usa el capital inicial).</li>
      <li>El tope es para el <b>saldo</b> de la reserva, no para el aumento: hay que restar lo que ya estaba guardado. Si la reserva ya llegó al 20 %, este año no se reserva nada.</li>
      <li>Aunque el enunciado no diga «reserva legal», el curso la constituye siempre que haya utilidad (en la PC2 2026-1 valía 1 punto de 5 y el enunciado no la mencionaba). Si dicen «reserva legal 10 %» sin tope, igual se revisa el tope.</li>
      <li>Las otras reservas (estatutaria, facultativa) se calculan como diga el enunciado y <b>no tienen</b> el tope del 20 %.</li>
    </ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pn-reservas">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-pn-dividendos">
    <h2 class="t-na">3. Dividendos: declarados, pagados y en acciones</h2>
    <p>Un dividendo es la parte de las utilidades que se reparte a los accionistas. Hay que separar <b>dos momentos</b>:</p>
    <ul>
      <li><b>Declaración</b> (la junta de accionistas acuerda repartir): baja <span class="c-pn">resultados acumulados</span> y nace una deuda, <span class="c-pas">dividendos por pagar</span>. Aquí el patrimonio <b>disminuye</b>, y esto es lo que va en el ECPN.</li>
      <li><b>Pago</b> (se entrega el dinero): baja <span class="c-pas">dividendos por pagar</span> y baja <span class="c-act">efectivo</span>. El patrimonio ya no cambia; va al estado de flujo de efectivo, en <b>financiamiento</b>.</li>
    </ul>
    <p>Un <b>dividendo en acciones</b> no entrega dinero: los accionistas reciben acciones nuevas. Resultados acumulados baja y capital social sube por el mismo monto; el total del patrimonio no cambia (es como una capitalización).</p>
    <div class="steps-box"><ol><li>¿Se declaró en este periodo? Entonces va en el ECPN con signo negativo en resultados acumulados.</li><li>¿Se pagó? La parte pagada sale del efectivo (EFE, financiamiento). La parte que falta pagar queda como pasivo en el ESF.</li><li>¿Es en acciones? Pasa de resultados acumulados a capital social, sin efectivo.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>
      <li>«Declarar» y «pagar» no son lo mismo. «Se declararon dividendos que se pagarán en marzo» va completo al ECPN y completo a dividendos por pagar.</li>
      <li>Si te dan el saldo inicial de dividendos por pagar (declarados el año anterior) y se pagan este año, ese pago <b>no</b> vuelve a aparecer en el ECPN: ya se restó el año anterior.</li>
      <li>Pagar dividendos <b>no</b> es una disminución del patrimonio (parcial 2025-0, pregunta 6): lo que disminuye el patrimonio es la declaración.</li>
      <li>Asientos (con elemento, obligatorio en el curso): declaración, «Resultados acumulados (Pn) a Dividendos por pagar (Pas)»; pago, «Dividendos por pagar (Pas) a Efectivo (Act)»; en acciones, «Resultados acumulados (Pn) a Capital social (Pn)».</li>
    </ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pn-dividendos">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-pn-aportes">
    <h2 class="t-az">4. Aportes y capitalización de utilidades</h2>
    <p>El capital social sube de tres maneras:</p>
    <ul>
      <li><b>Aporte en efectivo</b>: los socios ponen dinero. Sube <span class="c-act">efectivo</span> y sube <span class="c-pn">capital social</span>. El patrimonio aumenta y entra dinero (EFE, financiamiento).</li>
      <li><b>Aporte en bienes</b> (un inmueble, mercadería, una máquina): sube ese <span class="c-act">activo</span> y sube <span class="c-pn">capital social</span>. El patrimonio aumenta, pero <b>no entra efectivo</b>: no va al estado de flujo de efectivo.</li>
      <li><b>Capitalización de utilidades</b>: los accionistas deciden convertir resultados acumulados en capital. Baja <span class="c-pn">resultados acumulados</span> y sube <span class="c-pn">capital social</span>. El total del patrimonio <b>no cambia</b> y no hay efectivo.</li>
    </ul>
    <div class="steps-box"><ol><li>Identifica si entra algo nuevo a la empresa (aporte) o si solo cambia de nombre lo que ya era de los dueños (capitalización).</li><li>Si es aporte, mira si es en efectivo o en bienes: eso decide si aparece en el EFE.</li><li>Suma todo al capital social: ese capital al cierre es el que se usa para el tope de la reserva legal.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>
      <li>En el ECPN la capitalización ocupa <b>una sola fila con dos cifras</b>: positiva en capital y negativa en resultados acumulados. En la columna Total da cero.</li>
      <li>«Los accionistas aportaron capital con inmuebles por S/ 250 000» (PC2 2026-1) es un aumento de capital igual que uno en efectivo: va en el ECPN. Lo único distinto es que no va al EFE.</li>
      <li>Cuando el enunciado dice «se capitalizó el 15 % de la utilidad neta», primero calcula la utilidad neta y luego el porcentaje.</li>
    </ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pn-aportes">Ver ejemplos de esta parte →</button>
  </div>''')

    B.append('''  <div class="box" id="t-pn-ecpn">
    <h2 class="t-mo">5. Cómo se arma el estado de cambios en el patrimonio neto</h2>
    <p><b>Encabezado</b>: nombre de la empresa, «Estado de cambios en el patrimonio neto», el periodo («Del 01 de enero al 31 de diciembre de 2025», porque muestra lo que pasó durante un periodo) y la moneda («Expresado en soles»). En los solucionarios el encabezado tiene puntaje.</p>
    <p><b>Columnas</b>: una por cada cuenta del patrimonio (capital social, reserva legal, otras reservas, resultados acumulados) y una de total. <b>Filas</b>: saldo inicial, un renglón por cada movimiento y saldo final.</p>
    <div class="steps-box"><ol><li>Fila «Saldo inicial» con los saldos al inicio del periodo.</li><li>«Utilidad neta (o resultado) del ejercicio», en resultados acumulados (pérdida: entre paréntesis).</li><li>Aportes de capital (en efectivo o en bienes).</li><li>Capitalización de utilidades y dividendos en acciones (dos cifras en la misma fila).</li><li>Dividendos en efectivo declarados (negativo en resultados acumulados).</li><li>Reservas: la legal al final, cuando ya conoces el capital al cierre; también las estatutarias o facultativas.</li><li>Fila «Saldo final»: suma cada columna de arriba abajo, y suma la fila de lado a lado para el total.</li><li>Comprueba: total final = total inicial + utilidad neta + aportes − dividendos en efectivo. Ese total es el patrimonio del ESF.</li></ol></div>
    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>
      <li>Cada fila de traspaso (reserva, capitalización, dividendo en acciones) suma cero en la columna Total. Si no suma cero, te olvidaste del signo en una columna.</li>
      <li>El ECPN no muestra efectivo: un aporte en inmuebles y uno en efectivo se ven iguales. El dinero se ve en el EFE (<i>ver «Flujo de efectivo»</i>).</li>
      <li>El orden de las filas puede variar entre solucionarios (el de 2026-1 pone la reserva después de los dividendos); lo que se califica es que cada movimiento esté en su columna, con su signo y su cifra.</li>
      <li>El saldo final de resultados acumulados también se puede obtener directo: inicial + utilidad neta − capitalización − dividendos − reservas. Úsalo para revisar.</li>
    </ul></div>
    <button class="sim-btn box-link" type="button" data-goto="ex-t-pn-ecpn">Ver ejemplos de esta parte →</button>
  </div>''')

    return ('<div class="panel" id="pn-patrimonio-teoria" role="tabpanel" hidden>\n  ' + (LEG % NOTE) + '\n  <!-- video:patrimonio -->\n\n'
            + '\n\n'.join(B) + '\n</div>\n')
