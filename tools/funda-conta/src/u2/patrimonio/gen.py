"""Genera los paneles de «patrimonio»: python -X utf8 tools/funda-conta/src/u2/patrimonio/gen.py"""
import os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.path.dirname(HERE)
for tab in ('teoria', 'ejercicios', 'ejemplos', 'solucionarios', 'interactivo'):
    if not os.path.exists(os.path.join(HERE, tab + '.py')): continue
    m = importlib.import_module(tab)
    html = m.panel()
    open(os.path.join(OUT, 'patrimonio-%s.html' % tab), 'w', encoding='utf-8', newline='\n').write(html)
    print('ok', tab, len(html))
