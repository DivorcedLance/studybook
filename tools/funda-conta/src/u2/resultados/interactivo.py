from lib import *


def interactivo():
    S = lambda k, cls, t, lead: ('  <section class="iw" data-iw="%s" id="iw-%s">\n    <h2%s>%s</h2>\n    <p class="iw-lead">%s</p>\n    <div class="iw-body"></div>\n  </section>' % (k, k, (' class="%s"' % cls) if cls else '', t, lead))
    secs = [S('er-cascada', 't-ve', '1. El estado de resultados en cascada', 'Mueve las ventas brutas, las devoluciones y el pronto pago (en % de las ventas brutas), el costo de ventas (en % de las ventas netas), los gastos operativos y el neto de las partidas financieras. Mira cómo cada utilidad sale de la anterior y cuánto se lleva el impuesto.'),
            S('er-reserva', 't-mo', '2. La reserva legal y su tope', 'La reserva del periodo es el 10&nbsp;% de la utilidad neta, pero nunca pasa del 20&nbsp;% del capital. Sube la reserva inicial y mira cuándo manda el tope.'),
            S('er-devengado', 't-ma', '3. Lo devengado, mes a mes', 'Un seguro, una publicidad o un alquiler pagado por adelantado: al estado de resultados va solo la parte de los meses del periodo.'),
            S('er-quiz', '', '4. Práctica: ¿dónde va esta partida?', 'Cada vez sale una partida distinta. Elige en qué parte del estado de resultados va, o si no va.'),
            S('er-quiz-cv', '', '5. Práctica: el costo de ventas', 'Datos nuevos en cada pregunta. Cuidado con lo que no entra en el costo.')]
    return ('<div class="panel" id="pn-resultados-interactivo" role="tabpanel" hidden>\n  ' + LEG % 'En los estados, verde son ingresos, ámbar el costo de ventas y magenta los gastos.' +
            '\n  <div class="box"><h3>Para explorar</h3><p>Mueve los controles y mira cómo cambian las cifras al mismo tiempo. Puedes probar cuanto quieras; aquí nada se califica.</p></div>\n\n' + '\n\n'.join(secs) + '\n</div>\n')
