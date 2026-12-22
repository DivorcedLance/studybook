"""Genera tools/funda-conta/src/u2/integracion-solucionarios.html (pestaña Solucionarios del tema «Los cuatro estados»).
Uso: python -X utf8 tools/funda-conta/src/u2/integracion-sol/gen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import LEGEND, DIFLEG
import importlib

GROUPS = [  # (módulo, id de grupo, título, nota, etiqueta del botón)
    ('p261', 'grp-integracion-p261', 'Examen parcial 2026-1', 'Completo: Parte I (opción múltiple, 6 puntos) y Parte II (caso ABC S.A. con los cuatro estados, 14 puntos). Venía con solucionario en Excel y las respuestas marcadas en Word.', 'Parcial 2026-1'),
    ('p260', 'grp-integracion-p260', 'Examen parcial 2026-0', 'Completo: Parte I (caso Rommel S.A.C. con los cuatro estados de un trimestre, 15 puntos) y Parte II (opción múltiple, 5 puntos). Venía con solucionario en Excel y rúbrica.', 'Parcial 2026-0'),
    ('pc2', 'grp-integracion-pc2', 'Prácticas calificadas 2: casos integrados', 'Preguntas de PC2 que piden varios estados o los saldos finales de un mismo caso. Las preguntas de un solo estado están en su tema.', 'PC2'),
    ('pant', 'grp-integracion-pant', 'Parciales anteriores', 'Casos integrados de los parciales 2025-2, 2025-1, 2024-2, 2024-1 y 2023-2, y las preguntas de esta unidad de los parciales 2025-0, 2024-2, 2024-0 y 2023-2 (opción múltiple).', 'Parciales anteriores'),
]
here = os.path.dirname(os.path.abspath(__file__))
out_path = os.path.normpath(os.path.join(here, '..', 'integracion-solucionarios.html'))
N = 1; body = []; jumps_g = []; ids = []
for mod, gid, title, note, lab in GROUPS:
    if not os.path.exists(os.path.join(here, mod + '.py')): continue
    M = importlib.import_module(mod)
    arts, N2 = M.build(N)
    if not arts: continue
    ids += list(range(N, N2)); N = N2
    jumps_g.append('<button class="jump-g" data-go="%s">%s</button>' % (gid, lab))
    body.append('  <h2 class="ex-group" id="%s">%s</h2>\n  <p class="grp-note">%s</p>\n\n%s' % (gid, title, note, '\n\n'.join(arts)))
html = ['<div class="panel" id="pn-integracion-solucionarios" role="tabpanel" hidden>', '  ' + LEGEND,
        '  <div class="box"><h3>Solucionarios de evaluaciones anteriores</h3><p>Los exámenes parciales del curso son, sobre todo, un caso con los cuatro estados financieros de una misma empresa. '
        'Aquí están resueltos paso a paso, empezando por los más recientes. Cada caso largo está partido en varios problemas (un estado por problema); el primero trae el enunciado completo. '
        'Orden recomendado para resolver: estado de resultados → cambios en el patrimonio → flujo de efectivo → situación financiera, y al final las comprobaciones.</p>' + DIFLEG + '</div>',
        '  <div class="jump" aria-label="Ir al problema">' + ''.join(jumps_g) + ''.join('<button data-go="sl-int-%d">%d</button>' % (i, i) for i in ids) + '</div>', ''] + body + ['</div>']
open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(html) + '\n')
print('ok', out_path, len(ids), 'artículos')
