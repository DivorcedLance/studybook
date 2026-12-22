# Análisis de estados financieros: notas para el tutor

Estas notas son para el tutor; el alumno no las ve. En la página, el tema es `data-topic="ratios"` (U5, tema 3). Todas las cifras de la página se calculan en `ratios.py`, `ratios_ex.py` y `ratios_sl.py`, con asserts.

## 1. Repaso exprés: el formulario del curso

El formulario es el del PDF «Ratios financieros» y el anexo de los exámenes. **Úsalo tal cual**: hay diferencias con los libros.

| Grupo | Ratio | Fórmula del curso |
|---|---|---|
| Liquidez | Corriente | AC ÷ PC |
| | **Ácida** | **(Efectivo + Inversiones CP + CxC netas) ÷ PC**. No es «AC − inventarios»: los gastos pagados por anticipado también quedan fuera. |
| | Absoluta | (Efectivo + Inversiones CP) ÷ PC |
| Gestión | Rotación CxC | Ventas **al crédito** ÷ promedio CxC; días = 360 ÷ rotación |
| | Rotación CxP | Compras **al crédito** ÷ promedio CxP; días = 360 ÷ rotación |
| | Rotación de inventarios | Costo de ventas ÷ promedio de inventarios |
| | Rotación de activos | Ventas netas ÷ activo total |
| Solvencia | Endeudamiento patrimonial | Pasivo total ÷ patrimonio |
| | (PC5 2026-1) Endeudamiento total | Pasivo total ÷ activo total |
| | (PC5 2026-1) Cobertura de intereses | EBIT (UO) ÷ gastos financieros |
| Rentabilidad | Márgenes bruto, operativo y neto | UB, UO, UN ÷ ventas netas |
| | ROE | UN ÷ patrimonio |
| | **ROE específico** | **UN ÷ capital social** |
| | ROA | UN ÷ activo total |
| Dupont | ROE | margen neto × rotación de activos × multiplicador (AT ÷ PN) |

Convenciones:
- **Promedios.** Promedio = (saldo inicial + saldo final) ÷ 2. El año tiene 360 días; si los datos son de un mes, se usan 30.
- **CxC netas.** Las CxC se toman netas de la estimación de cobranza dudosa. Así lo hacen el solucionario de la PC5 2025-1 y el del EF 2025-1, también en el promedio de la rotación.
- **Redondeo de días.** Cada enunciado dice cómo redondear:
  - «al entero superior inmediato»: PC5 2026-0, PC5 2025-1 y EF 2025-1;
  - «al entero más cercano»: PC4 2023-2;
  - en los demás, el examen pide trabajar con dos decimales.
- **ROE en la Semana 11.** El material de la Semana 11 (caso Organic) llama «ROE» a UN ÷ capital social, que en el formulario es el ROE específico. En la página se calculan los dos y se avisa.

## 2. Cómo se evaluó

**Formatos:**
- **PC5:** dos formatos.
  - Alternativas múltiples, con 16 preguntas de 1.25 puntos (2026-0 y 2024-2).
  - Desarrollo o caso: la 2026-1 tenía 2 subpreguntas de 2 puntos, y la 2025-1 y la 2024-1 tenían preguntas de 1 a 2 puntos.
  - El tema ocupa entre 3 y 7 preguntas.
- **EF:** siempre alternativas, con 16 preguntas de 1.25 puntos.
  - Ratios entra en 2 a 4 preguntas.
  - En el EF 2026-1, cada respuesta mala resta 0.25.

**Lo que se repite** (ids de la pestaña Solucionarios):
1. **Comparar empresas y elegir «la mejor»:** liquidez con AC y PC sacados por diferencia (`sl-ra-9`, `sl-ra-10`, `sl-ra-23`), endeudamiento (`sl-ra-11`) y ROE (`sl-ra-22`). Los mismos enunciados aparecen con las cifras cambiadas entre ciclos.
2. **Días de cobro y de pago:** el distractor son las ventas al contado y las ventas totales (`sl-ra-6`, `sl-ra-14`, `sl-ra-17`, `sl-ra-25`). En el formato de un mes (`sl-ra-26`, `sl-ra-33`) se divide entre 30.
3. **Reconstruir el estado de resultados desde abajo** (dan el IR y no las ventas) y comparar diferencias entre márgenes: `sl-ra-7` y `sl-ra-32`.
4. **Teoría de afirmaciones** («la incorrecta», «la correcta»), donde se intercambian vertical y horizontal: `sl-ra-8`, `sl-ra-21` y `sl-ra-34`.
5. **Efecto de una operación** en un ratio: aporte de capital (`sl-ra-20`) y capitalización más préstamo (`sl-ra-27`).
6. **Nuevo en 2026-1:** Dupont con dos años y solvencia con cobertura de intereses (`sl-ra-1`, `sl-ra-2`). En el EF 2026-1 hay que leer las tres liquideces sin dar los saldos (`sl-ra-5`).

## 3. Errores típicos y cómo corregirlos

| Error | Corrección |
|---|---|
| Ácida = (AC − inventarios) ÷ PC | Enseñar la fórmula por bloques: efectivo + inversiones + CxC netas. Dejar que el widget `ra-liquidez` lo muestre. |
| Usar las ventas o compras totales en la rotación | Preguntar: «¿la venta al contado genera una cuenta por cobrar?». |
| Usar las CxC brutas | Restar la estimación de cobranza dudosa, que figura entre paréntesis. |
| Usar los montos del año anterior en el numerador | En los cuadros de dos años, el numerador es el del año que se pide y el promedio usa los dos saldos. |
| Redondear la rotación antes de dividir | Trabajar con 4 decimales y redondear solo el resultado final, según lo que diga el enunciado. |
| Confundir el ROE con el ROE específico | Patrimonio total en un caso, capital social en el otro. |
| Leer «incorrecta» como «correcta» | Subrayar la palabra antes de leer las alternativas. |
| Pensar que la capitalización de utilidades cambia el patrimonio | Es un movimiento dentro del patrimonio. |
| Creer que la mayor deuda en soles es la «más endeudada» | Lo que se compara es la proporción PT ÷ PN. |
| Multiplicar los factores de Dupont ya redondeados | No da exactamente el ROE. Verificar con UN ÷ PN. |

## 4. Erratas de los solucionarios oficiales y de los materiales

- **EF 2026-0, preg. 15 (Marcus y Normic):**
  - El solucionario calcula con otras cifras (ventas 136 400 y 142 000, ventas netas 132 200 y 137 000, UB 66 640 y 84 200) y obtiene rotaciones de 1.08 y 1.34.
  - Con los datos del examen: VN = UB + CV = 148 100 y 144 300, y AT = PT + PN = 122 000 y 102 000. Las rotaciones son 1.21 y 1.41.
  - La alternativa b sigue siendo la correcta.
- **PC5 2024-1, preg. 2:** redondea las rotaciones a enteros antes de dividir y obtiene 15, 5, 4 y 8 días. Sin redondear salen 15.71, 5.00, 4.06 y 7.06. Las conclusiones no cambian.
- **PC5 2024-1, preg. 5:** el archivo de solución trae otro juego de alternativas (otra versión). Con las del examen, la respuesta es b (MO 2024 = 0.133). La a es falsa: el MN de 2023 es 0.0987.
- **EF 2024-1, preg. 9:**
  - La alternativa b dice «ROE específico» y no se da el capital social; el solucionario usa el patrimonio.
  - La c dice «(rotación CxC)», pero se mide con gastos operativos ÷ ventas.
  - El IR de Otros S.A. figura como 95 279 en el examen y como 92 579 (29.5 %) en el solucionario.
  - La respuesta d no cambia.
- **EF 2023-2, preg. 13 y 14:** el ESF dice «en dólares» y el ER «en soles». Además, en el ER se repite la etiqueta «Utilidad financiera».
- **Semana 13 (New York y Los Angeles, ejercicio `ra4`):**
  - Ácida de NY: dice 0.78 y es 1.14.
  - Absoluta de NY: dice 0.58 y es 0.85.
  - ROE específico de LA: dice 0.85 y es 1.55.
  - Hay etiquetas de fechas inconsistentes.
- **Semana 11 (tendencias, `ra2`):** el costo de ventas de 2020 (21 000) parece un error de tipeo, porque los años anteriores van de 57 000 a 85 000. Se trabajó con el dato tal cual y se avisa en el ejercicio.
- **EF 2026-1:** no tiene solucionario. Las respuestas de la página son propias:
  - preg. 11: c;
  - preg. 12: a;
  - preg. 13: c.

## 5. Plan de sesión (100 a 110 min)

| Min | Qué | Ids |
|---|---|---|
| 0–10 | Formulario y bloques de liquidez, con el widget en vivo | `t-ra-liquidez`, `iw-ra-liquidez` |
| 10–20 | Vertical y horizontal: un ejemplo corto | `ex-t-ra-vertical`, `ex-t-ra-horizontal` |
| 20–35 | Días de cobro y de pago (distractores) | `sl-ra-6`, `sl-ra-14`, luego `sl-ra-17` solo |
| 35–50 | Comparar empresas: liquidez, endeudamiento y ROE | `sl-ra-10`, `sl-ra-11`, `sl-ra-22` |
| 50–65 | Reconstruir el ER y los márgenes | `sl-ra-7`, luego `sl-ra-13` (ROA y ROE) |
| 65–85 | Dupont y solvencia (formato PC5 2026-1) | `t-ra-dupont`, `sl-ra-1`, `sl-ra-2`, `iw-ra-dupont` |
| 85–95 | Interpretación del EF 2026-1 | `sl-ra-3`, `sl-ra-4`, `sl-ra-5` |
| 95–105 | Quiz rápido y errores típicos | `iw-ra-quiz` |
| tarea | Caso completo | `ra3` (Organic 2020) y `ex-ra3-1` |

## 6. Preguntas rápidas

1. **AC 300; inventarios 120; gastos pagados por anticipado 30; PC 200. ¿Liquidez ácida según el curso?**
   (300 − 120 − 30) ÷ 200 = **0.75**. Con «AC − inventarios» saldría 0.90.
2. **Ventas al contado 200 000 y al crédito 800 000; CxC inicial 150 000 y final 170 000. ¿Días de cobro, al entero superior?**
   Promedio 160 000; rotación 5; **72 días**.
3. **Se capitalizan utilidades por 50 000. ¿Cambia el endeudamiento patrimonial?**
   **No.** El patrimonio total no cambia; solo se mueve de resultados acumulados a capital.
4. **MN 5 %, rotación 1.5 y multiplicador 2. ¿ROE? Si la empresa toma deuda y el multiplicador sube a 2.5, ¿qué pasa?**
   ROE = **15 %**. Con 2.5 sube a 18.75 %, pero el riesgo es mayor.

## 7. Si hay poco tiempo

Prioriza:
1. La fórmula de la ácida.
2. Los días de cobro con ventas al crédito y el redondeo que pida el enunciado.
3. Comparar empresas: liquidez, PT ÷ PN y ROE.
4. Dupont (formato PC5 2026-1).

Vertical y horizontal son las más fáciles: basta un ejemplo. Las afirmaciones teóricas se resuelven con la definición de cada grupo de ratios.
