"""Genera los paneles de «integracion» (teoría la escribe a mano: integracion-teoria.html)."""
import os, importlib
from common import *
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def w(name, s):
    open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(s.strip() + '\n'); print('escrito', name)

EJ = [m for m in ('ej_int1', 'ej_int2', 'ej_int3', 'ej_int4', 'ej_int5', 'ej_int6', 'ej_int7') if os.path.exists(m + '.py')]
arts = [importlib.import_module(m).ART for m in EJ]
chips = {'ej_int1': 'warnc', 'ej_int2': 'bad', 'ej_int3': 'bad', 'ej_int4': 'bad', 'ej_int5': 'bad', 'ej_int6': 'bad', 'ej_int7': 'bad'}
jump = ''.join('<button%s data-go="int%d">%d</button>' % ((' class="%s"' % chips[m]) if chips[m] else '', i + 1, i + 1) for i, m in enumerate(EJ))
ej = '''<div class="panel" id="pn-integracion-ejercicios" role="tabpanel" hidden>
  @@LEG@@
  @@DIF@@
  <div class="box"><p>Los casos integrados de las prácticas dirigidas y del material «para practicar»: con los saldos iniciales y lo que pasó en el periodo se arman los cuatro estados. En cada uno, el primer paso es leer el enunciado marcando cada dato con el color del elemento que afecta, y el segundo, una tabla de trabajo que separa lo devengado (ER), lo cobrado o pagado (EFE) y lo que queda (ESF).</p></div>
  <div class="box">
    <h3>Errores encontrados</h3>
    <div class="tbl"><table>
      <thead><tr><th>Ejercicio</th><th>El material dice</th><th>Lo correcto</th></tr></thead>
      <tbody>
        <tr><td>1</td><td>Sin solucionario</td><td>Solución propia: utilidad neta 34 300; efectivo final 615 200; total activo 815 252</td></tr>
        <tr><td>2</td><td>Aumento de la reserva legal 12 186.43; ESF descuadrado en 0.30</td><td>12 186.63 con decimales (12 187 con enteros); con enteros el ESF cuadra en 1 509 530</td></tr>
        <tr><td>3</td><td>Saldos iniciales descuadrados en 2 920 000 («otros pagos de operación» sin contrapartida)</td><td>Se toma como una deuda de operación de 2024 que se paga en el semestre</td></tr>
        <tr><td>3</td><td>Enunciado: sueldo 1 720 000 por mes</td><td>720 000 por mes (como usa el solucionario; con 1 720 000 el efectivo sería negativo)</td></tr>
        <tr><td>3</td><td>Intereses 18 750 (5 % de las cuotas pagadas)</td><td>5 % trimestral sobre la deuda: 75 000 + 65 625 = 140 625</td></tr>
        <tr><td>3</td><td>Préstamo: 375 000 corto plazo y 750 000 largo plazo</td><td>750 000 corto plazo (4 cuotas en los próximos 12 meses) y 375 000 largo plazo</td></tr>
        <tr><td>4</td><td>Enunciado: muebles y enseres 8 000; inventario final «al 31/12/2022»</td><td>20 000 (así cuadran los saldos iniciales); inventario al 31/12/2023</td></tr>
        <tr><td>4</td><td>No registra el cargo bancario de 100; efectivo final 292 677</td><td>Gasto financiero de 100; efectivo final 292 577</td></tr>
        <tr><td>4</td><td>Préstamo: 7 000 corto plazo y 14 000 largo plazo</td><td>14 000 corto plazo (2 cuotas de 2024) y 7 000 largo plazo</td></tr>
@@ERR5@@
      </tbody>
    </table></div>
  </div>
  <div class="jump" aria-label="Ir al ejercicio">@@JUMP@@</div>

@@ARTS@@
</div>'''
ej = fill(ej, ERR5=''.join(getattr(importlib.import_module(m), 'ERRS', '') for m in EJ), LEG=LEG % 'En «Leer el enunciado», cada color une una frase con el elemento que afecta. En los estados, el color de cada cuenta es el de su elemento.', DIF=DIFLEG, JUMP=jump, ARTS='\n\n'.join(arts))
w('integracion-ejercicios.html', ej)

EX = [m for m in ('ex_teo', 'ex_int1', 'ex_int2', 'ex_int3', 'ex_int4', 'ex_int5', 'ex_int6', 'ex_int7') if os.path.exists(m + '.py')]
if EX:
    mods = [importlib.import_module(m) for m in EX]
    teo = [m for m in mods if m.__name__ == 'ex_teo']
    rest = [m for m in mods if m.__name__ != 'ex_teo']
    jumpx = ('<button data-go="grp-integracion-teo">Teoría</button>' if teo else '') + ''.join('<button data-go="ex-int%s-1">%s</button>' % (m.__name__[-1], m.__name__[-1]) for m in rest)
    body = ''
    if teo: body += '  <h2 class="ex-group" id="grp-integracion-teo">Ejemplos de la teoría</h2>\n' + teo[0].ART + '\n\n'
    if rest: body += '  <h2 class="ex-group" id="grp-integracion-ej">Parecidos a los ejercicios</h2>\n' + '\n\n'.join(m.ART for m in rest)
    exs = '''<div class="panel" id="pn-integracion-ejemplos" role="tabpanel" hidden>
  %s
  %s
  <div class="box"><h3>Ejemplos de práctica</h3><p>Primero están los ejemplos de la teoría. Después hay un ejemplo parecido a cada ejercicio (por ejemplo, 2.1 se parece al ejercicio 2), más corto y con cifras nuevas que cuadran.</p></div>
  <div class="jump" aria-label="Ir a los ejemplos">%s</div>

%s
</div>''' % (LEG % 'En los estados, el color de cada cuenta es el de su elemento.', DIFLEG, jumpx, body)
    w('integracion-ejemplos.html', exs)
