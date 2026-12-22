LEG = '<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span><span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span><span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span><span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">%s</span></div>'
DIFLEG = '<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it"><span class="dif d1" title="Dificultad: básico" aria-label="Dificultad: básico"><i></i><i></i><i></i>Básico</span> un solo estado o una sola conexión</span><span class="it"><span class="dif d2" title="Dificultad: intermedio" aria-label="Dificultad: intermedio"><i></i><i></i><i></i>Intermedio</span> dos o tres estados conectados</span><span class="it"><span class="dif d3" title="Dificultad: avanzado" aria-label="Dificultad: avanzado"><i></i><i></i><i></i>Avanzado</span> el caso completo con los cuatro estados</span></p>'
DIF = {1: '<span class="dif d1" title="Dificultad: básico" aria-label="Dificultad: básico"><i></i><i></i><i></i>Básico</span>',
       2: '<span class="dif d2" title="Dificultad: intermedio" aria-label="Dificultad: intermedio"><i></i><i></i><i></i>Intermedio</span>',
       3: '<span class="dif d3" title="Dificultad: avanzado" aria-label="Dificultad: avanzado"><i></i><i></i><i></i>Avanzado</span>'}
def head(num, title, dif, chip, teo, goto, golabel):
    return ('<div class="ej-head"><span class="num">%s</span><h3>%s</h3>%s%s<span class="head-btns"><button class="teo-btn" type="button" data-teo="%s" aria-expanded="false">Teoría</button>'
            '<button class="sim-btn" type="button" data-goto="%s">%s</button></span></div>') % (num, title, DIF[dif], chip, teo, goto, golabel)
def fill(tpl, **kw):
    for k, v in kw.items(): tpl = tpl.replace('@@%s@@' % k, v)
    assert '@@' not in tpl, tpl[tpl.index('@@'):tpl.index('@@') + 40]
    return tpl
