from lib import *
def panel():
    return ('<div class="panel" id="pn-patrimonio-interactivo" role="tabpanel" hidden>\n  ' + (LEG % NOTE) + '''
  <div class="box"><h3>Para explorar</h3><p>Mueve los controles y mira cómo cambian la reserva legal y el estado de cambios en el patrimonio. Puedes probar cuanto quieras; las prácticas del final generan preguntas nuevas cada vez.</p></div>

  <section class="iw" data-iw="pn-reserva" id="iw-pn-reserva">
    <h2 class="t-mo">1. La reserva legal y su tope</h2>
    <p class="iw-lead">La reserva del año es el 10 % de la utilidad neta, pero el saldo no puede pasar del 20 % del capital al cierre. «Aumentos de capital» son los aportes y capitalizaciones del año. Prueba con una reserva inicial alta o con aportes grandes y mira quién manda.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="pn-ecpn" id="iw-pn-ecpn">
    <h2 class="t-az">2. Un ECPN que se arma solo</h2>
    <p class="iw-lead">Saldos iniciales fijos: capital 300 000, reserva legal 40 000 y resultados acumulados 150 000. Cambia la utilidad, los aportes (en efectivo o en bienes), la capitalización y los dividendos declarados (en efectivo o en acciones) y mira qué columnas se mueven y cuáles filas suman cero en el total.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="pn-quiz-mov" id="iw-pn-quiz-mov">
    <h2>3. Práctica: ¿sube, baja o no cambia el patrimonio?</h2>
    <p class="iw-lead">Cada vez sale un movimiento distinto. Decide qué le pasa al patrimonio total; después de responder verás el porqué.</p>
    <div class="iw-body"></div>
  </section>

  <section class="iw" data-iw="pn-quiz-rl" id="iw-pn-quiz-rl">
    <h2>4. Práctica: calcula la reserva legal del año</h2>
    <p class="iw-lead">Datos nuevos en cada pregunta. Las alternativas incorrectas son los errores típicos: olvidar el tope, usar el capital inicial o no restar lo que ya había.</p>
    <div class="iw-body"></div>
  </section>
</div>
''')
