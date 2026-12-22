"""Comprueba las tablas contables de las páginas de Fundamentos de Contabilidad.

- table.ctab.asiento: en cada asiento (filas entre dos <tr class="glosa">, o la tabla entera si no hay glosas)
  la suma de td.d (debe) es igual a la suma de td.h (haber).
- table.ctab con data-check="a=b": la fila con data-k="a" y la fila con data-k="b" tienen la misma cifra (última td.n).
- Cifras: espacios (normales o duros) como separador de miles, paréntesis = negativo, "—" o vacío = 0.
Uso: python tools/funda-conta/check.py docs/funda-conta/unidad-1.html [...]
"""
import re, sys, html as H

def val(s):
    s = H.unescape(re.sub(r'<[^>]+>', '', s)).strip().replace('\u00a0', '').replace('\u202f', '').replace(' ', '').replace('S/', '')
    if s in ('', '—', '-', '–'): return 0.0
    neg = s.startswith('(') and s.endswith(')')
    s = s.strip('()').replace(',', '')
    s = s.replace('−', '-')
    try: v = float(s)
    except ValueError: return None
    return -v if neg else v

bad = 0
for path in sys.argv[1:]:
    src = open(path, encoding='utf-8').read()
    n_as = n_ck = 0
    for m in re.finditer(r'<table class="ctab([^"]*)"([^>]*)>(.*?)</table>', src, re.S):
        cls, attrs, body = m.group(1), m.group(2), m.group(3)
        line = src[:m.start()].count('\n') + 1
        rows = re.findall(r'<tr([^>]*)>(.*?)</tr>', body, re.S)
        if 'asiento' in cls:
            d = h = 0.0; first = True; label = ''
            def close():
                global bad
                if abs(d - h) > 0.005:
                    bad += 1; print('%s:%d asiento %s no cuadra: debe %.2f, haber %.2f' % (path, line, label, d, h))
            for ra, rb in rows:
                if 'glosa' in ra:
                    close(); n_as += 1; d = h = 0.0; continue
                num = re.search(r'<td class="num-a"[^>]*>(.*?)</td>', rb, re.S)
                if num: label = H.unescape(re.sub(r'<[^>]+>', '', num.group(1))).strip()
                for c in re.findall(r'<td class="d"[^>]*>(.*?)</td>', rb, re.S):
                    v = val(c); d += v or 0
                for c in re.findall(r'<td class="h"[^>]*>(.*?)</td>', rb, re.S):
                    v = val(c); h += v or 0
            if d or h: close(); n_as += 1
        ck = re.search(r'data-check="([^"]+)"', attrs)
        if ck:
            for pair in ck.group(1).split(','):
                a, b = pair.split('=')
                def fig(k):
                    for ra, rb in rows:
                        if 'data-k="%s"' % k in ra:
                            ns = re.findall(r'<td class="n[^"]*"[^>]*>(.*?)</td>', rb, re.S)
                            return val(ns[-1]) if ns else None
                    return None
                va, vb = fig(a), fig(b); n_ck += 1
                if va is None or vb is None or abs(va - vb) > 0.005:
                    bad += 1; print('%s:%d data-check %s: %s ≠ %s' % (path, line, pair, va, vb))
    print('%s: %d asientos, %d comprobaciones' % (path, n_as, n_ck))
sys.exit(1 if bad else 0)
