# Kit de Fundamentos de Contabilidad (Studybook)

Guía para escribir las páginas de `docs/funda-conta/`. Copia la estructura de `docs/mate-nive/unidad-5.html`
(cabecera, `sb:units`, botones de tema, pestañas, paneles, `teo-card` y scripts al final) y cambia solo el contenido.

## Curso

- Fundamentos de Contabilidad (160092), Universidad del Pacífico. Material más reciente: 2026-1 (y verano 2026-0).
- Carpeta del material: la carpeta local del curso (fuera del repo; no se versiona) (texto extraído en `_fuentes\txt\`, solucionarios `.xlsx`
  se leen con `python -X utf8 _fuentes\py\xl.py archivo.xlsx`; PDF/DOCX/PPTX con pymupdf, python-docx, python-pptx; `.jpg` hay que mirarlos).
- Criterios del curso (salen de los solucionarios 2026-1; están en `HANDOFF.md` de esa carpeta). Respétalos siempre:
  - Elemento de cada cuenta en los asientos: Act, Act-, Pas, Pn, Ing, Ing-, Gas, CCV. En 2026-1 omitirlo bajaba 20 % del puntaje.
  - Pronto pago concedido: cuenta de gasto en el asiento; en el ER resta de las ventas brutas. Pronto pago obtenido: CCV; resta en el costo de ventas.
  - Inventario: sistema periódico. Venta al contado: primero cuentas por cobrar y luego efectivo.
  - ER: alquileres y ganancia por venta de activo en la parte operativa; intereses en partidas financieras.
  - EFE (método directo): intereses y dividendos pagados en financiamiento; tributos en operación.
  - Cierre: impuesto a la renta, gastos, ingresos, resultado, dividendos, reserva legal y cuentas de balance.
  - Reserva legal: 10 % de la utilidad neta, con tope de 20 % del capital. Tasa de IR: la que diga el enunciado (29.5 % o 30 %).
  - Los solucionarios tienen erratas (por ejemplo, Efectivo etiquetado «Pas»). No las copies: señálalas.

## Colores (iguales en todo el curso)

| Rol | CSS | MathJax | Leyenda |
|---|---|---|---|
| Activo | `c-act` / `u u-az` | `\az{}` | azul |
| Pasivo | `c-pas` / `u u-na` | `\na{}` | naranja |
| Patrimonio | `c-pn` / `u u-mo` | `\mo{}` | morado |
| Ingresos | `c-ing` / `u u-ve` | `\ve{}` | verde |
| Gastos | `c-gas` / `u u-ma` | `\ma{}` | magenta |
| Costo de ventas y cuentas CCV | `c-ccv` | — | ámbar |

Etiqueta de elemento (criterio de la PC4 2026-1 y la Presentación 7): la cuenta **Costo de ventas** es **Gas**; **CCV** es para
las cuentas que forman el costo en el sistema periódico: Compras, fletes sobre compras, devoluciones y descuentos sobre compras,
descuento por pronto pago obtenido. El color ámbar sigue marcando el costo de ventas en los estados.
| Lo que se pide | `\am{}` (resaltado amarillo) | | |

Leyenda de cada panel (pon la misma en los cinco paneles del tema, adaptando la nota):

```html
<div class="legend" aria-label="Colores"><span><i class="dot" style="background:var(--blue)"></i>activo</span><span><i class="dot" style="background:var(--orange)"></i>pasivo</span><span><i class="dot" style="background:var(--purple)"></i>patrimonio</span><span><i class="dot" style="background:var(--green)"></i>ingresos</span><span><i class="dot" style="background:var(--magenta)"></i>gastos</span><span><i class="dot" style="background:var(--amber)"></i>costo de ventas</span><span class="note">En «Leer el enunciado», cada color une una frase con el elemento que afecta.</span></div>
```

## Cifras

- Separador de miles: espacio duro (`&nbsp;`), sin decimales si no hacen falta: `12&nbsp;500`. Decimales con punto: `1&nbsp;234.50`.
- Negativos en los estados: entre paréntesis `(3&nbsp;000)`. En el texto: «S/&nbsp;12&nbsp;500».
- En MathJax: `12\,500`.

## Tablas

Siempre dentro de `<div class="ctab-wrap">`. Si la tabla tiene más de 3 columnas, añade la clase `sticky` y después
`<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>`.

### Asiento (libro diario)

Columnas: N.º, Cuenta, Elemento, Debe, Haber. Las cuentas del haber van con `td class="hc"` (sangradas). Cada asiento
termina con una fila `glosa`. `tools/funda-conta/check.py` suma `td.d` y `td.h` entre glosas: tienen que cuadrar.

```html
<div class="ctab-wrap"><table class="ctab asiento sticky">
<thead><tr><th>N.º</th><th>Cuenta</th><th>Elemento</th><th class="n">Debe</th><th class="n">Haber</th></tr></thead>
<tbody>
<tr><td class="num-a">1</td><td>Mercaderías</td><td><span class="el act">Act</span></td><td class="d">8&nbsp;000</td><td class="h"></td></tr>
<tr><td></td><td class="hc">Cuentas por pagar comerciales</td><td><span class="el pas">Pas</span></td><td class="d"></td><td class="h">8&nbsp;000</td></tr>
<tr class="glosa"><td></td><td colspan="4">Por la compra de mercadería al crédito.</td></tr>
</tbody></table></div>
<p class="ctab-hint">Desliza la tabla para ver todas las columnas.</p>
```

Con sistema periódico, la compra de mercadería va a la cuenta **Compras** (CCV) y el inventario se ajusta al cierre:
usa la cuenta y el elemento que use el solucionario 2026-1 del tema y dilo en la teoría.

### Estado financiero

```html
<div class="ctab-wrap"><table class="ctab eeff" data-check="ta=tpp">
<caption>Comercial Andina S.A.C.<small>Estado de situación financiera al 31 de diciembre de 2026 · en soles</small></caption>
<tbody>
<tr class="grp"><td colspan="2">Activo corriente</td></tr>
<tr><td class="i1 c-act">Efectivo y equivalentes de efectivo</td><td class="n">15&nbsp;000</td></tr>
<tr class="sub"><td>Total activo corriente</td><td class="n">40&nbsp;000</td></tr>
<tr class="tot" data-k="ta"><td>Total activo</td><td class="n">120&nbsp;000</td></tr>
<tr class="tot" data-k="tpp"><td>Total pasivo y patrimonio</td><td class="n">120&nbsp;000</td></tr>
</tbody></table></div>
```

`data-check="a=b,c=d"` hace que `check.py` compare la última cifra de las filas `data-k="a"` y `data-k="b"`.
Úsalo en todo ESF (total activo = total pasivo y patrimonio) y donde haya otra igualdad que comprobar
(efectivo final del EFE = efectivo del ESF, saldos del balance de comprobación).

### Cuentas T (mayor)

```html
<div class="ctas-t">
  <div class="cta-t"><div class="t-nom c-act">Efectivo</div><div class="t-dh"><span>Debe</span><span>Haber</span></div>
    <div class="t-cuerpo"><div class="t-d"><span><small>(1)</small>20&nbsp;000</span></div><div class="t-h"><span><small>(3)</small>5&nbsp;000</span></div></div>
    <div class="t-saldo"><span>15&nbsp;000</span><span></span></div></div>
</div>
```

(saldo deudor en el primer `span` de `t-saldo`; acreedor en el segundo).

## Artículos

Igual que Mate Nive (`article class="ej"`, `ej ex`, `ej ex ex-teo`, `ej sl`). Cada uno con `ej-head` (num, h3, dificultad
d1/d2/d3, chip, `head-btns` con `teo-btn data-teo="t-..."` y `sim-btn data-goto="..."`), `enun`, `sol` con
`<p class="paso">Paso N · …</p>`, `resp` y, si corresponde, `err`.

- Chip de los ejercicios: `chip ok` «Solucionario correcto», `chip bad` «Error en el solucionario», `chip warnc` «Sin solucionario»
  (si el material no lo trae y la solución es tuya).
- Chip de los solucionarios: `<span class="chip src">PC1 2026-1 · Preg. 2</span>`. Primero 2026-1, luego 2026-0, 2025-2…
- Ids: solo `[a-z0-9-]`, únicos en todo el curso. Tema: ids de `data-topic` solo con letras y guiones (sin dígitos).
  Usa la abreviatura del tema: teoría `t-<abr>-…`, ejercicios `<abr>N`, ejemplos `ex-<abr>N-1`, teoría de ejemplo `ex-t-<abr>-…`,
  solucionarios `sl-<abr>-N`, interactivos `iw-<abr>-…`.
- Primer paso de los problemas de texto: «Leer el enunciado» con `<div class="lect">` y `<span class="u u-az">…</span>`
  (u-az activo, u-na pasivo, u-mo patrimonio, u-ve ingreso, u-ma gasto).
- Los enunciados largos de casos (estados con muchos saldos) se copian completos; si tienen una tabla de saldos, va como `ctab`.

## Teoría

Cajas `<div class="box" id="t-<abr>-…">` con `h2` coloreado (`t-az`, `t-na`, `t-mo`, `t-ve`, `t-ma`), explicación corta,
`steps-box` con el procedimiento, `plan-box` «Lo que hay que entender» (errores típicos, trampas de examen, criterio del curso)
y `<button class="sim-btn box-link" type="button" data-goto="ex-t-…">Ver ejemplos de esta parte →</button>`.
Al inicio del panel de teoría de cada tema, justo después de la leyenda, deja este marcador (los videos se insertan después):

```html
<!-- video:<id-del-tema> -->
```

## Interactivo

`docs/js/funda-conta/uN-int.js`, con `SB.widget('<abr>-nombre', body=>{…})` y las piezas de `SB.ui`
(`controls`, `quiz`, `num`, `h`, `rnd`, `pick`, `shuffle`) y `SB.plot`. Mira `docs/js/mate-nive/u5-int.js`.
En la página: `<section class="iw" data-iw="<abr>-nombre" id="iw-<abr>-nombre"><h2>…</h2><p class="iw-lead">…</p><div class="iw-body"></div></section>`.
Al menos una práctica (`SB.ui.quiz`) por tema con datos que cambian y explicación tras responder.

## Al terminar una página

```powershell
cd <raíz del repo studybook>
python -X utf8 tools\funda-conta\check.py docs\funda-conta\unidad-N.html
python -X utf8 tools\sync.py
```

y ábrela en Chrome sin interfaz (360 px y 1200 px) para ver que no haya errores de JavaScript ni desborde horizontal fuera de `.ctab-wrap`.
