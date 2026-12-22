"""Piezas comunes del generador de la Unidad 1 (Fundamentos de Contabilidad).
Todo lo que es cifra se calcula aquí (saldos, subtotales, totales) para que los estados cuadren por construcción."""
import re
from collections import OrderedDict

NB = '&nbsp;'
MINUS = '−'


def r2(v):
    return round(v + 0.0, 2)


def nf(v, paren=True, dec=None):
    """12&nbsp;500 · (3&nbsp;000) · 1&nbsp;234.50"""
    v = r2(v)
    neg = v < -0.004
    a = abs(v)
    if dec is None:
        dec = 0 if abs(a - round(a)) < 0.005 else 2
    s = f"{a:,.{dec}f}".replace(',', NB)
    if neg:
        return f"({s})" if paren else MINUS + s
    return s


def sd(v):
    """cambio con signo: +12&nbsp;000 / −3&nbsp;500"""
    return ('+' if v > 0 else MINUS) + nf(abs(v))


def mj(v):
    """cifra para MathJax: 12\\,500"""
    v = r2(v)
    a = abs(v)
    dec = 0 if abs(a - round(a)) < 0.005 else 2
    s = f"{a:,.{dec}f}".replace(',', '\\,')
    return ('-' if v < 0 else '') + s


def S(v):
    """S/ 12 500 en el texto"""
    return 'S/' + NB + nf(v, paren=False)


# ---------------------------------------------------------------- dificultad, chips, artículos
DIF = {1: ('d1', 'básico', 'Básico'), 2: ('d2', 'intermedio', 'Intermedio'), 3: ('d3', 'avanzado', 'Avanzado')}


def dif(n):
    c, t, T = DIF[n]
    return f'<span class="dif {c}" title="Dificultad: {t}" aria-label="Dificultad: {t}"><i></i><i></i><i></i>{T}</span>'


DIF_LEG = ('<p class="dif-leg"><span class="dif-leg-t">Dificultad:</span><span class="it">' + dif(1) +
           ' un solo procedimiento, directo</span><span class="it">' + dif(2) +
           ' varios pasos o hay que clasificar y calcular</span><span class="it">' + dif(3) +
           ' caso completo con muchas transacciones y ajustes</span></p>')

CHIPS = {'ok': '<span class="chip ok">Solucionario correcto</span>',
         'bad': '<span class="chip bad">Error en el solucionario</span>',
         'warnc': '<span class="chip warnc">Sin solucionario</span>'}

LEGEND = ('<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span>'
          '<span><i class="dot" style="background:var(--orange)"></i>pasivo</span>'
          '<span><i class="dot" style="background:var(--purple)"></i>patrimonio</span>'
          '<span><i class="dot" style="background:var(--green)"></i>ingresos</span>'
          '<span><i class="dot" style="background:var(--magenta)"></i>gastos</span>'
          '<span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span>'
          '<span class="note">{note}</span></div>')


def legend(note='En «Leer el enunciado», cada color une una frase con el elemento que afecta.'):
    return LEGEND.format(note=note)


def lect(text):
    """mini-marcado: {az|texto} → <span class="u u-az">texto</span>. Devuelve (plano, coloreado)."""
    plain = re.sub(r'\{(?:az|na|mo|ve|ma)\|([^{}]*)\}', r'\1', text)
    col = re.sub(r'\{(az|na|mo|ve|ma)\|([^{}]*)\}', r'<span class="u u-\1">\2</span>', text)
    return plain, col


def paso(n, t):
    return f'<p class="paso">Paso {n} · {t}</p>'


def article(kind, id, num, title, d, chip='', teo='', goto=None, golabel='', enun='', sol='', resp='', err='', warn=''):
    cls = {'ej': 'ej', 'ex': 'ej ex', 'teo': 'ej ex ex-teo', 'sl': 'ej sl'}[kind]
    chip_html = CHIPS.get(chip, chip)
    btns = ''
    if teo:
        btns += f'<button class="teo-btn" type="button" data-teo="{teo}" aria-expanded="false">Teoría</button>'
    if goto:
        btns += f'<button class="sim-btn" type="button" data-goto="{goto}">{golabel}</button>'
    h = (f'  <article class="{cls}" id="{id}">\n'
         f'    <div class="ej-head"><span class="num">{num}</span><h3>{title}</h3>{dif(d)}{chip_html}'
         f'<span class="head-btns">{btns}</span></div>\n')
    if enun:
        h += f'    <div class="enun">{enun}</div>\n'
    if warn:
        h += f'    <div class="warn">{warn}</div>\n'
    h += f'    <div class="sol">\n{sol}\n    </div>\n'
    if resp:
        h += f'    <div class="resp"><b>Respuesta</b>{resp}</div>\n'
    if err:
        h += f'    <div class="err">{err}</div>\n'
    h += '  </article>\n'
    return h


def theory_box(id, color, title, body, steps=None, plan=None, ex=None, extitle='Ver ejemplos de esta parte →'):
    h = f'  <div class="box" id="{id}">\n    <h2 class="{color}">{title}</h2>\n{body}\n'
    if steps:
        h += '    <div class="steps-box"><ol>' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol></div>\n'
    if plan:
        h += '    <div class="plan-box"><p class="plan-t">Lo que hay que entender</p><ul>' + ''.join(f'<li>{p}</li>' for p in plan) + '</ul></div>\n'
    if ex:
        h += f'    <button class="sim-btn box-link" type="button" data-goto="{ex}">{extitle}</button>\n'
    h += '  </div>\n'
    return h


def table(head, rows, cls='ctab', sticky=None, caption=''):
    """tabla simple dentro de ctab-wrap. head: lista de (texto, clase) o texto. rows: lista de listas de (texto, clase) o texto."""
    ncol = len(head)
    if sticky is None:
        sticky = ncol > 3
    c = cls + (' sticky' if sticky else '')
    def cell(tag, x):
        if isinstance(x, tuple):
            t, k = x
            return f'<{tag} class="{k}">{t}</{tag}>' if k else f'<{tag}>{t}</{tag}>'
        return f'<{tag}>{x}</{tag}>'
    h = f'<div class="ctab-wrap"><table class="{c}">'
    if caption:
        h += f'<caption>{caption}</caption>'
    h += '<thead><tr>' + ''.join(cell('th', x) for x in head) + '</tr></thead><tbody>'
    for r in rows:
        if isinstance(r, str):
            h += r
        else:
            h += '<tr>' + ''.join(cell('td', x) for x in r) + '</tr>'
    h += '</tbody></table></div>'
    if sticky:
        h += '\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>'
    return h


# ---------------------------------------------------------------- cuentas
# clave: (nombre, grupo). Grupos: AC, ANC, PC, PNC, PN. El orden de este registro es el orden del ESF.
REG = OrderedDict([
    ('ef', ('Efectivo', 'AC')),
    ('inv', ('Inversiones en valores de corto plazo', 'AC')),
    ('cxc', ('Cuentas por cobrar comerciales', 'AC')),
    ('est', ('Estimación para cuentas de cobranza dudosa', 'AC')),
    ('cxcp', ('Cuentas por cobrar al personal', 'AC')),
    ('ocxc', ('Otras cuentas por cobrar', 'AC')),
    ('earc', ('Entregas a rendir cuentas', 'AC')),
    ('antp', ('Anticipo a proveedores', 'AC')),
    ('mer', ('Mercadería', 'AC')),
    ('mert', ('Mercadería en tránsito', 'AC')),
    ('util', ('Suministros (útiles de oficina)', 'AC')),
    ('alqcp', ('Alquiler pagado por adelantado CP', 'AC')),
    ('segcp', ('Seguro pagado por adelantado CP', 'AC')),
    ('pubcp', ('Publicidad pagada por adelantado CP', 'AC')),
    ('servcp', ('Servicios contratados por adelantado', 'AC')),
    ('invlp', ('Inversiones en valores de largo plazo', 'ANC')),
    ('ter', ('Terrenos', 'ANC')),
    ('inm', ('Inmuebles', 'ANC')),
    ('da_inm', ('Depreciación acumulada de inmuebles', 'ANC')),
    ('ime', ('Edificios, maquinaria y equipo', 'ANC')),
    ('da_ime', ('Depreciación acumulada de edificios, maquinaria y equipo', 'ANC')),
    ('maq', ('Maquinaria y equipo', 'ANC')),
    ('da_maq', ('Depreciación acumulada de maquinaria y equipo', 'ANC')),
    ('mue', ('Muebles y enseres', 'ANC')),
    ('da_mue', ('Depreciación acumulada de muebles y enseres', 'ANC')),
    ('veh', ('Vehículos', 'ANC')),
    ('da_veh', ('Depreciación acumulada de vehículos', 'ANC')),
    ('eqc', ('Equipos de cómputo', 'ANC')),
    ('da_eqc', ('Depreciación acumulada de equipos de cómputo', 'ANC')),
    ('marca', ('Derecho de marca', 'ANC')),
    ('am_marca', ('Amortización acumulada de derecho de marca', 'ANC')),
    ('soft', ('Software', 'ANC')),
    ('alqlp', ('Alquiler pagado por adelantado LP', 'ANC')),
    ('seglp', ('Seguro pagado por adelantado LP', 'ANC')),
    ('publp', ('Publicidad pagada por adelantado LP', 'ANC')),
    ('sob', ('Sobregiro bancario', 'PC')),
    ('trib', ('Tributos por pagar', 'PC')),
    ('sue', ('Sueldos por pagar', 'PC')),
    ('cxp', ('Cuentas por pagar comerciales', 'PC')),
    ('ocxp', ('Otras cuentas por pagar', 'PC')),
    ('antc', ('Anticipo de clientes', 'PC')),
    ('prcp', ('Préstamo por pagar de corto plazo', 'PC')),
    ('intcp', ('Intereses por pagar de corto plazo', 'PC')),
    ('prlp', ('Préstamo por pagar de largo plazo', 'PNC')),
    ('intlp', ('Intereses por pagar de largo plazo', 'PNC')),
    ('cap', ('Capital social', 'PN')),
    ('rl', ('Reserva legal', 'PN')),
    ('rf', ('Reserva facultativa', 'PN')),
    ('ra', ('Resultados acumulados', 'PN')),
])
SIDE = {'AC': 'A', 'ANC': 'A', 'PC': 'P', 'PNC': 'P', 'PN': 'PN'}
CCLS = {'A': 'c-act', 'P': 'c-pas', 'PN': 'c-pn'}


class Case:
    """Saldos iniciales + transacciones. Cada transacción: (n, texto, {cuenta: cambio}, {cuenta: 'ing'|'gas'|'ccv'})."""

    def __init__(self, names=None, extra=None):
        self.reg = OrderedDict(REG)
        if extra:  # cuentas nuevas: lista de (clave, nombre, grupo, después_de)
            items = list(self.reg.items())
            for k, nm, g, after in extra:
                i = [x[0] for x in items].index(after) + 1
                items.insert(i, (k, (nm, g)))
            self.reg = OrderedDict(items)
        if names:
            for k, nm in names.items():
                self.reg[k] = (nm, self.reg[k][1])
        self.bal = OrderedDict()
        self.ops = []

    def name(self, k):
        return self.reg[k][0]

    def side(self, k):
        return SIDE[self.reg[k][1]]

    def ini(self, **kw):
        for k, v in kw.items():
            self.bal[k] = self.bal.get(k, 0) + v
        self._check(kw, 'saldo inicial')
        self.ops.append(('SI', 'Saldos iniciales', dict(kw), {}))

    def _check(self, d, label):
        a = sum(v for k, v in d.items() if self.side(k) == 'A')
        p = sum(v for k, v in d.items() if self.side(k) != 'A')
        assert abs(a - p) < 0.005, f'{label}: activo {a} ≠ pasivo + patrimonio {p}  {d}'

    def op(self, n, text, tags=None, **d):
        d = {k: r2(v) for k, v in d.items()}
        self._check(d, f'op {n}')
        for k, v in d.items():
            self.bal[k] = r2(self.bal.get(k, 0) + v)
        self.ops.append((n, text, d, tags or {}))

    def __getitem__(self, k):
        return self.bal.get(k, 0)

    def totals(self):
        a = sum(v for k, v in self.bal.items() if self.side(k) == 'A')
        p = sum(v for k, v in self.bal.items() if self.side(k) == 'P')
        pn = sum(v for k, v in self.bal.items() if self.side(k) == 'PN')
        return r2(a), r2(p), r2(pn)

    # ---- efectos por transacción (formato compacto, sirve para casos con muchas cuentas)
    def effects(self, show_ini=True):
        rows = []
        for n, text, d, tags in self.ops:
            if n == 'SI' and not show_ini:
                continue
            cols = {'A': [], 'P': [], 'PN': []}
            for k, v in d.items():
                s = self.side(k)
                t = tags.get(k)
                cc = {'ing': 'c-ing', 'gas': 'c-gas', 'ccv': 'c-ccv'}.get(t, CCLS[s])
                lab = self.name(k)
                if t == 'ing': lab += ' <small>(ingreso)</small>'
                if t == 'gas': lab += ' <small>(gasto)</small>'
                if t == 'ccv': lab += ' <small>(costo de ventas)</small>'
                val = nf(v) if n == 'SI' else sd(v)
                cols[s].append(f'<span class="fx"><span class="{cc}">{lab}</span> <b>{val}</b></span>')
            num = 'SI' if n == 'SI' else n
            rows.append(f'<tr><td class="num-a">{num}</td><td>{"".join(cols["A"])}</td><td>{"".join(cols["P"])}</td><td>{"".join(cols["PN"])}</td></tr>')
            if text:
                rows.append(f'<tr class="glosa"><td></td><td colspan="3">{text}</td></tr>')
        head = ['N.º', ('Activo', 'c-act'), ('Pasivo', 'c-pas'), ('Patrimonio', 'c-pn')]
        return table(head, rows, cls='ctab efx', sticky=True)

    # ---- plantilla en columnas (como la de clase)
    def plantilla(self, keys=None, notes=True):
        if keys is None:
            keys = [k for k in self.reg if k in self.bal or any(k in o[2] for o in self.ops)]
        A = [k for k in keys if self.side(k) == 'A']
        P = [k for k in keys if self.side(k) == 'P']
        PN = [k for k in keys if self.side(k) == 'PN']
        order = A + P + PN
        h = '<div class="ctab-wrap"><table class="ctab plant sticky"><thead>'
        h += (f'<tr><th></th><th colspan="{len(A)}" class="c-act g-a">Activo</th>' +
              (f'<th colspan="{len(P)}" class="c-pas g-p">= Pasivo</th>' if P else '') +
              (f'<th colspan="{len(PN)}" class="c-pn g-pn">+ Patrimonio</th>' if PN else '') +
              ('<th></th>' if notes else '') + '</tr>')
        h += '<tr><th>N.º</th>' + ''.join(f'<th class="n {CCLS[self.side(k)]}">{self.name(k)}</th>' for k in order) + ('<th>Qué pasó</th>' if notes else '') + '</tr></thead><tbody>'
        for n, text, d, tags in self.ops:
            tds = ''
            for k in order:
                v = d.get(k)
                if v is None:
                    tds += '<td class="n"></td>'
                else:
                    t = tags.get(k)
                    cc = {'ing': ' c-ing', 'gas': ' c-gas', 'ccv': ' c-ccv'}.get(t, '')
                    tds += f'<td class="n{cc}">{nf(v, paren=False)}</td>'
            h += f'<tr><td class="num-a">{n}</td>{tds}' + (f'<td class="nota">{text}</td>' if notes else '') + '</tr>'
        h += '<tr class="sub"><td>Saldo</td>' + ''.join(f'<td class="n">{nf(self.bal.get(k, 0), paren=False)}</td>' for k in order) + ('<td></td>' if notes else '') + '</tr>'
        h += '</tbody></table></div>\n<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>'
        return h

    def check_table(self):
        a, p, pn = self.totals()
        assert abs(a - p - pn) < 0.005, (a, p, pn)
        return ('<div class="ctab-wrap"><table class="ctab eeff mini" data-check="ta=tpp"><tbody>'
                f'<tr class="tot" data-k="ta"><td class="c-act">Total activo</td><td class="n">{nf(a)}</td></tr>'
                f'<tr><td class="i1 c-pas">Total pasivo</td><td class="n">{nf(p)}</td></tr>'
                f'<tr><td class="i1 c-pn">Total patrimonio</td><td class="n">{nf(pn)}</td></tr>'
                f'<tr class="tot" data-k="tpp"><td>Total pasivo y patrimonio</td><td class="n">{nf(p + pn)}</td></tr>'
                '</tbody></table></div>')

    def esf(self, empresa, fecha, moneda='Expresado en soles', hl=(), keep=(), sob=True):
        """ESF desde los saldos. Si Efectivo es negativo y sob=True, se presenta Efectivo 0 y Sobregiro bancario en PC."""
        bal = OrderedDict(self.bal)
        if sob and bal.get('ef', 0) < 0:
            bal['sob'] = bal.get('sob', 0) - bal['ef']
            bal['ef'] = 0
            keep = tuple(keep) + ('ef',)
        groups = OrderedDict((g, []) for g in ['AC', 'ANC', 'PC', 'PNC', 'PN'])
        for k, (nm, g) in self.reg.items():
            if k in bal and (abs(bal[k]) > 0.004 or k in keep):
                groups[g].append((k, nm, bal[k]))
        return esf_html(empresa, fecha, groups, moneda, hl)


def esf_html(empresa, fecha, groups, moneda='Expresado en soles', hl=()):
    """groups: OrderedDict AC/ANC/PC/PNC/PN → lista de (clave, nombre, monto)."""
    def rows(g, cc):
        out = ''
        for k, nm, v in groups.get(g, []):
            cls = ' class="hl"' if k in hl or nm in hl else ''
            out += f'<tr{cls}><td class="i1 {cc}">{nm}</td><td class="n">{nf(v)}</td></tr>'
        return out
    s = {g: r2(sum(v for _, _, v in groups.get(g, []))) for g in ['AC', 'ANC', 'PC', 'PNC', 'PN']}
    ta = r2(s['AC'] + s['ANC'])
    tp = r2(s['PC'] + s['PNC'])
    tpp = r2(tp + s['PN'])
    assert abs(ta - tpp) < 0.005, f'ESF {empresa}: activo {ta} ≠ pasivo + patrimonio {tpp}'
    h = f'<div class="ctab-wrap"><table class="ctab eeff" data-check="ta=tpp"><caption>{empresa}<small>Estado de situación financiera {fecha} · {moneda.lower()}</small></caption><tbody>'
    h += '<tr class="grp"><td colspan="2">Activo corriente</td></tr>' + rows('AC', 'c-act')
    h += f'<tr class="sub"><td>Total activo corriente</td><td class="n">{nf(s["AC"])}</td></tr>'
    if groups.get('ANC'):
        h += '<tr class="grp"><td colspan="2">Activo no corriente</td></tr>' + rows('ANC', 'c-act')
        h += f'<tr class="sub"><td>Total activo no corriente</td><td class="n">{nf(s["ANC"])}</td></tr>'
    h += f'<tr class="tot" data-k="ta"><td>Total activo</td><td class="n">{nf(ta)}</td></tr>'
    h += '<tr class="grp"><td colspan="2">Pasivo corriente</td></tr>' + rows('PC', 'c-pas')
    h += f'<tr class="sub"><td>Total pasivo corriente</td><td class="n">{nf(s["PC"])}</td></tr>'
    if groups.get('PNC'):
        h += '<tr class="grp"><td colspan="2">Pasivo no corriente</td></tr>' + rows('PNC', 'c-pas')
        h += f'<tr class="sub"><td>Total pasivo no corriente</td><td class="n">{nf(s["PNC"])}</td></tr>'
    h += f'<tr class="sub"><td>Total pasivo</td><td class="n">{nf(tp)}</td></tr>'
    h += '<tr class="grp"><td colspan="2">Patrimonio</td></tr>' + rows('PN', 'c-pn')
    h += f'<tr class="sub"><td>Total patrimonio</td><td class="n">{nf(s["PN"])}</td></tr>'
    h += f'<tr class="tot" data-k="tpp"><td>Total pasivo y patrimonio</td><td class="n">{nf(tpp)}</td></tr>'
    h += '</tbody></table></div>'
    esf_html.last = dict(s, ta=ta, tp=tp, tpp=tpp)
    return h


def esf_list(empresa, fecha, items, moneda='Expresado en soles', hl=()):
    """items: lista de (nombre, grupo, monto) en el orden de presentación."""
    groups = OrderedDict((g, []) for g in ['AC', 'ANC', 'PC', 'PNC', 'PN'])
    for nm, g, v in items:
        groups[g].append((nm, nm, v))
    return esf_html(empresa, fecha, groups, moneda, hl)


def dep_table(rows):
    """rows: (activo, costo, rescate, vida_txt, anual, mensual, meses, acumulada)"""
    head = ['Activo', ('Costo', 'n'), ('Rescate', 'n'), 'Vida útil / tasa', ('Gasto anual', 'n'), ('Gasto mensual', 'n'), ('Meses', 'n'), ('Acumulada', 'n')]
    body = [[r[0], (nf(r[1]), 'n'), (nf(r[2]), 'n'), r[3], (nf(r[4]), 'n'), (nf(r[5]), 'n'), (str(r[6]), 'n'), (nf(r[7]), 'n')] for r in rows]
    return table(head, body, sticky=True)
