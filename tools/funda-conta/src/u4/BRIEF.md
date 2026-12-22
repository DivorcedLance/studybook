# Brief común para los módulos de contenido de la Unidad 4 (Fundamentos de Contabilidad)

Página: `docs/funda-conta/unidad-4.html`, generada por `tools/funda-conta/src/u4/build.py` (lo escribe el agente
principal). Tú escribes **un módulo Python** en esta carpeta que expone cadenas HTML con artículos; build.py las inserta.
Lee antes: `tools/funda-conta/KIT.md` (formato y criterios), `tools/funda-conta/src/u4/lib.py` (funciones: `art`,
`asiento`, `ws`, `eeff`, `tabla`, `calc`, `paso`, `lect`, `plan`, `nota`, `group`, `fmt`, `S`) y un artículo de
ejemplo en `docs/mate-nive/unidad-5.html` (busca `id="mp1"` y `id="sl-mp-1"`).

## Público y tono
Alumna que recién empieza contabilidad (UP, curso 160092). Español con tildes y ñ. Explicaciones cortas: el **porqué**
de cada paso, la fórmula del cálculo con números, y cuando hay una trampa, dila. Sin nombres de docentes, alumnos ni
personas reales del enunciado (si el enunciado nombra a una persona, cámbiala por «el vendedor», «la contadora», etc.).

## Estructura de cada artículo
- Primer paso: `paso(1, 'Leer el enunciado')` + `lect(...)` con el enunciado (o la parte clave) marcado con
  `<span class="u u-az">…</span>` (activo), `u-na` (pasivo), `u-mo` (patrimonio), `u-ve` (ingreso), `u-ma` (gasto).
- Luego pasos con el cálculo (usa `calc([...])` o MathJax `\(...\)` / `<div class="math">\[...\]</div>`; macros de
  color `\az{} \na{} \mo{} \ve{} \ma{}`; cifras en MathJax con `12\,500`) y el asiento con `asiento([...])`.
- `resp=` respuesta corta (el asiento o el monto clave). Si el ítem **no requiere ajuste**, dilo expresamente y explica por qué.
- Enunciados con tabla de saldos: cópiala completa como `tabla(...)`.
- Un examen con varios ítems independientes: un artículo por pregunta (o por grupo de 2–3 ítems cortos), no uno gigante.

## Criterios del curso (obligatorios; salen de los solucionarios 2026-1)
- Elemento en cada cuenta del asiento: Act, Act-, Pas, Pn, Ing, Ing-, Gas, CCV. Act- = depreciación/amortización
  acumulada y estimación de cobranza dudosa. Ing- = devoluciones/rebajas sobre ventas. «Resultado del ejercicio» va sin elemento ('').
- Sistema periódico: Compras, Fletes sobre compras, Devoluciones/rebajas sobre compras y descuentos por pronto pago
  obtenidos = CCV. Ajuste de costo de ventas: Costo de ventas (Gas) al debe, Devoluciones s/compras (CCV) al debe,
  Compras y Fletes (CCV) al haber, y Mercadería (Act) al debe o al haber por la diferencia (inventario final − inicial).
  CV = II + Compras + Fletes − Devoluciones − Descuentos obtenidos − IF.
- Pagado por adelantado = Act; cobrado por adelantado / ingresos diferidos / anticipos de clientes = Pas.
- Depreciación: (costo − valor residual) / vida útil × meses/12. Mes de compra: si se compra el día 1 cuenta ese mes;
  si es otro día, sigue lo que haga el solucionario del examen y dilo (2026-1 contó desde el mes siguiente a una compra del 25).
- Errores de años anteriores (depreciación o amortización no registradas en años pasados, gasto de otro año): se
  corrigen contra **Resultados acumulados (Pn)**, no contra el gasto del año.
- Cobranza dudosa: ajuste = estimación requerida − saldo actual de la estimación (si sobra, se revierte con
  Ingreso por recupero). Cobro de una cuenta provisionada el mismo año: revierte el gasto; de otro año: Ingreso por
  recupero (Ing). Castigo: Estimación (Act-) al debe, Cuentas por cobrar (Act) al haber. Cobro de una cuenta ya castigada: Efectivo / Ingreso por recupero.
- Rendición de cuentas (entregas a rendir): gasto aceptado al debe, lo rechazado (personal) a Cuentas por cobrar al
  personal, lo devuelto a Efectivo, y si gastó de más, Cuentas por pagar al personal; Entregas a rendir cuenta (Act) al haber.
- Cierre (orden del curso): impuesto a la renta → cierre de gastos → cierre de ingresos → resultado del ejercicio a
  Resultados acumulados → dividendos → reserva legal → cierre de cuentas de balance. Reserva legal: 10 % de la
  utilidad neta con tope de 20 % del capital. IR: la tasa del enunciado (29.5 % o 30 %).
- ER: ingresos por alquiler y ganancia por venta de activo en la parte operativa; intereses en financieros.

## Chips y erratas
- Ejercicios (`kind='ej'`): `chip='ok'` si el solucionario está bien, `'bad'` si tiene errores (y `err=` explica qué
  dice y qué es lo correcto), `'warnc'` si no hay solucionario (la solución es tuya).
- Solucionarios (`kind='sl'`): `chip='PC4 2025-1 · Preg. 3'` (origen). Si el solucionario oficial tiene un error,
  resuélvelo bien, pon `extra_chip='<span class="chip bad">Error en el solucionario</span>'` y `err=`.
  Si no había solucionario: `extra_chip='<span class="chip warnc">Sin solucionario</span>'`.
- Erratas típicas a señalar: elemento equivocado (Efectivo «Pas», Reserva legal «Pas», Estimación «Act» en vez de Act-),
  montos mal calculados, meses mal contados, criterio distinto al del curso.

## Ids (únicos en todo el curso; solo [a-z0-9-])
Abreviaturas: ajustes `aj`, balance constructivo `bk`, cierre `ci`. Teoría disponible para `teo=`:
- aj: `t-aj-que` (qué es un ajuste), `t-aj-cv` (costo de ventas), `t-aj-acum` (gastos e ingresos acumulados, intereses no
  registrados), `t-aj-dif` (pagos y cobros por adelantado), `t-aj-dep` (depreciación y amortización), `t-aj-cd`
  (cobranza dudosa), `t-aj-rend` (rendición de cuentas), `t-aj-err` (operaciones no registradas o mal registradas,
  errores de años anteriores), `t-aj-no` (casos sin ajuste).
- bk: `t-bk-que`, `t-bk-pasos`, `t-bk-dist` (a qué columna va cada cuenta), `t-bk-ir` (impuesto a la renta y resultado),
  `t-bk-res` (dividendos y reserva legal), `t-bk-ef` (de la hoja al ER y al ESF).
- ci: `t-ci-que`, `t-ci-orden`, `t-ci-res` (ingresos y gastos contra resultado del ejercicio; resultado a resultados
  acumulados), `t-ci-dist` (dividendos y reserva legal), `t-ci-bal` (cierre de cuentas de balance y reapertura).

## Verificación
Tu módulo debe importarse sin errores (`python -X utf8 -c "import sys;sys.path.insert(0,'.');import <modulo>"` desde
esta carpeta): `asiento` y `ws` hacen assert de que todo cuadre. Usa `data-check` (parámetro `check=` de `eeff`/`tabla`)
en todo ESF (`ta=tpp`). No edites lib.py ni otros archivos del repo (si te falta algo en lib, defínelo en tu módulo).
No hagas commit, no corras tools/sync.py, no modifiques la carpeta de fuentes del curso (fuera del repo).
