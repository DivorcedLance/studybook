"""Piezas para escribir la Unidad 6 (PCGA y repaso del final) de Fundamentos de Contabilidad.
En los textos, 150_000 se convierte en 150&nbsp;000 al final (ver fix())."""
import re, json

LET = 'abcde'
DIFN = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}


BANK = []


def fix(s):
    s = s.replace('S/ ', 'S/&nbsp;').replace('US$ ', 'US$&nbsp;').replace('$ ', '$&nbsp;')
    s = re.sub(r'(\d)_(?=\d{3})', r'\1&nbsp;', s)
    s = re.sub(r'(\d)_(?=\d{3})', r'\1&nbsp;', s)
    return s


def dif(d):
    c, t, T = DIFN[d]
    return f'<span class="dif {c}" title="Dificultad: {t}" aria-label="Dificultad: {t}"><i></i><i></i><i></i>{T}</span>'


def chip(kind, txt):
    return f'<span class="chip {kind}">{txt}</span>'


def head(num, title, d, chips='', teo='', btns=''):
    tb = f'<button class="teo-btn" type="button" data-teo="{teo}" aria-expanded="false">Teoría</button>' if teo else ''
    return (f'<div class="ej-head"><span class="num">{num}</span><h3>{title}</h3>{dif(d)}{chips}'
            f'<span class="head-btns">{tb}{btns}</span></div>')


def goto(target, label):
    return f'<button class="sim-btn" type="button" data-goto="{target}">{label}</button>'


def alts(opts):
    return '<ol class="alts u6-alts" type="a">' + ''.join(f'<li>{o}</li>' for o in opts) + '</ol>'


def review(opts, ok, why):
    """why: lista con la razón de cada alternativa (mismo orden)."""
    li = []
    for i, (o, w) in enumerate(zip(opts, why)):
        cls = 'ok' if i in (ok if isinstance(ok, (list, tuple)) else [ok]) else 'no'
        li.append(f'<li class="{cls}"><b>{LET[i]})</b> {w}</li>')
    return '<ul class="alt-rev">' + ''.join(li) + '</ul>'


def paso(n, t):
    return f'<p class="paso">Paso {n} · {t}</p>'


def lect(html):
    return f'<div class="lect">{html}</div>'


def M(tex):
    # una ecuación por línea: las partes separadas con \qquad van en bloques distintos (se leen mejor en el celular)
    parts = [p.strip() for p in re.split(r'\\q?quad(?![a-z])', tex) if p.strip()]
    return ''.join(f'<div class="math">\\[{p}\\]</div>' for p in parts)


def plan(items, title='Lo que hay que entender'):
    return f'<div class="plan-box"><p class="plan-t">{title}</p><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul></div>'


def steps(items):
    return '<div class="steps-box"><ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol></div>'


def tbl(headers, rows, k=True):
    h = ''.join(f'<th>{x}</th>' for x in headers)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl{" tbl-k" if k else ""}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def nf(x, dec=0):
    neg = x < 0
    s = f'{abs(x):,.{dec}f}'.replace(',', '&nbsp;')
    return f'({s})' if neg else s


EL = {'Act': 'act', 'Act-': 'act', 'Pas': 'pas', 'Pn': 'pn', 'Ing': 'ing', 'Ing-': 'ing', 'Gas': 'gas', 'CCV': 'ccv'}


def asiento(entries):
    """entries: [(num, [(cuenta, elem, debe, haber), ...], glosa)]"""
    out = ['<div class="ctab-wrap"><table class="ctab asiento sticky">',
           '<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead><tbody>']
    for num, lines, glosa in entries:
        first = True
        for cta, el, d, h in lines:
            n = f'<td class="num-a">{num}</td>' if first else '<td></td>'
            first = False
            cc = ' class="hc"' if h else ''
            out.append(f'<tr>{n}<td{cc}>{cta}</td><td><span class="el {EL[el]}">{el}</span></td>'
                       f'<td class="d">{nf(d, 2 if d and d % 1 else 0) if d else ""}</td><td class="h">{nf(h, 2 if h and h % 1 else 0) if h else ""}</td></tr>')
        out.append(f'<tr class="glosa"><td></td><td colspan="4">{glosa}</td></tr>')
    out.append('</tbody></table></div><p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>')
    return ''.join(out)


def eeff(caption, sub, rows, check=None):
    """rows: (tipo, texto, valor, clase_color, k) tipo: grp|row|sub|tot"""
    ck = f' data-check="{check}"' if check else ''
    out = [f'<div class="ctab-wrap"><table class="ctab eeff"{ck}><caption>{caption}<small>{sub}</small></caption><tbody>']
    for r in rows:
        t, txt = r[0], r[1]
        v = r[2] if len(r) > 2 else None
        c = r[3] if len(r) > 3 else ''
        k = r[4] if len(r) > 4 else ''
        kk = f' data-k="{k}"' if k else ''
        if t == 'grp':
            out.append(f'<tr class="grp"><td colspan="2">{txt}</td></tr>')
        elif t == 'row':
            out.append(f'<tr{kk}><td class="i1 {c}">{txt}</td><td class="n">{nf(v, 2 if v % 1 else 0)}</td></tr>')
        else:
            out.append(f'<tr class="{t}"{kk}><td>{txt}</td><td class="n">{nf(v, 2 if v % 1 else 0)}</td></tr>')
    out.append('</tbody></table></div>')
    return ''.join(out)


def article(kind, id, hd, enun, sol, resp, extra=''):
    cls = {'ej': 'ej', 'ex': 'ej ex', 'ext': 'ej ex ex-teo', 'sl': 'ej sl'}[kind]
    return (f'\n  <article class="{cls}" id="{id}">\n    {hd}\n    <div class="enun">{enun}</div>\n'
            f'    <div class="sol">\n{sol}\n    </div>\n    <div class="resp"><b>Respuesta</b>{resp}</div>{extra}\n  </article>\n')


def mcq(kind, id, num, title, d, chips, teo, btns, stem, opts, ok, why, pre_sol='', post='', extra='', resp=None, blk=None):
    """Pregunta de opción múltiple: enunciado + alternativas; solución = pre_sol + revisión de alternativas."""
    enun = stem + alts(opts)
    n = pre_sol.count('<p class="paso">') + 1
    sol = pre_sol + paso(n, 'Revisar cada alternativa') + review(opts, ok, why) + post
    oks = ok if isinstance(ok, (list, tuple)) else [ok]
    if blk:
        m = re.search(r'<span class="chip src">([^<]+)</span>', chips)
        BANK.append({'id': id, 'b': blk, 's': m.group(1) if m else 'Práctica', 'q': stem, 'o': opts, 'a': oks[0], 'e': why[oks[0]]})
    r = resp or ' · '.join(f'{LET[i]}) {opts[i]}' for i in oks)
    return article(kind, id, head(num, title, d, chips, teo, btns), enun, sol, r, extra)


def legend(note='En «Leer el enunciado», cada color une una frase con el elemento que afecta.'):
    return ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
            '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
            '<span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
            f'<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">{note}</span></div>')


DIFLEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it">' + dif(1) + ' un solo concepto o un cálculo directo</span>'
          '<span class="it">' + dif(2) + ' varios pasos o hay que distinguir conceptos parecidos</span><span class="it">' + dif(3) + ' varias ideas juntas o una trampa de examen</span></p>')


def u(c, t):
    return f'<span class="u u-{c}">{t}</span>'


def strip_tags(s):
    s = re.sub(r'<[^>]+>', '', s)
    return s
