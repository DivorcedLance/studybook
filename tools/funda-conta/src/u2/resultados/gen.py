"""Genera los paneles de «resultados»: python -X utf8 gen.py  (escribe ../resultados-<pestaña>.html)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teoria import teoria
from ejercicios import ejercicios
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
parts = {'teoria': teoria, 'ejercicios': ejercicios}
for mod in ('ejemplos', 'solucionarios', 'interactivo'):
    try:
        m = __import__(mod); parts[mod] = getattr(m, mod)
    except ImportError:
        pass
for k, fn in parts.items():
    open(os.path.join(OUT, 'resultados-%s.html' % k), 'w', encoding='utf-8', newline='\n').write(fn())
print('ok', list(parts))
