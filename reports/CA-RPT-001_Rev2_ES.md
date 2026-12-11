---
title: "Concentradora Andina — Estudio del Sistema Eléctrico"
subtitle: "Informe CA-RPT-001 · Rev 2 (FINAL) · Estudio del sistema eléctrico: demanda, cortocircuito, conductores, arranque de motores, flujo de carga, arco eléctrico, seguridad, coordinación de protecciones, puesta a tierra y armónicos"
date: "11 de diciembre de 2026"
---

> **Proyecto académico de portafolio con datos supuestos.** Concentradora Andina es una planta concentradora minera ficticia de 23 kV / 4,16 kV / 480 V. El estudio sigue métodos profesionales, pero la planta, sus datos y sus resultados no corresponden a una instalación real.

| Rev | Fecha | Descripción | Elaboró | Revisó |
|---|---|---|---|---|
| 0 (borrador) | 08-dic-2026 | Primera emisión para revisión. Incluye flujo de carga y cortocircuito IEC en ETAP (modelo Rev2). ANSI en ETAP pendiente. | J. (estudiante) | Claude (auditoría) |
| 0 (borrador b) | 10-dic-2026 | Se agrega y verifica el cortocircuito ANSI en ETAP. Se revisan la Regla 050-102 y la Tabla 2 del CNE-U. | J. (estudiante) | Claude (auditoría) |
| 0 (borrador c) | 10-dic-2026 | Se agrega el estudio de arranque de motores en ETAP (Sección 8.2), verificado. | J. (estudiante) | Claude (auditoría) |
| 1 (borrador) | 10-dic-2026 | Se agregan arco eléctrico IEEE 1584-2018 (Sección 10), validación con pandapower (Sección 11) y seguridad eléctrica (Sección 12). Arco pendiente de comparar con ETAP. | J. (estudiante) | Claude (auditoría) |
| 2 | 11-dic-2026 | Emisión final. Se agregan coordinación de protecciones R1 a R10 (Sección 13), malla de tierra IEEE 80 (Sección 14) y armónicos IEEE 519 e IEC 61850 (Sección 15). Arco eléctrico con relés Rev B verificado en ETAP. | J. (estudiante) | Claude (auditoría) |

**Etiquetas de estado usadas en este informe.** Cada número lleva una etiqueta de fuente del Anexo A.
**[V]** verificado por auditoría independiente · **[H]** cálculo a mano, a la espera de la comparación con ETAP · **[P]** pendiente.

# 1. Objetivo y alcance

Este informe documenta la primera ronda de estudios en régimen permanente del sistema eléctrico de Concentradora Andina:

1. Demanda de carga y corrección del factor de potencia.
2. Corrientes de cortocircuito trifásico según IEC 60909 y ANSI/IEEE C37 (ETAP y cálculo a mano).
3. Dimensionamiento de conductores según el Código Nacional de Electricidad – Utilización (CNE-U) y caída de tensión en régimen permanente.
4. Arranque de MT-01 y MT-02 (molinos de 1500 kW): directo, simultáneo y con arrancador suave (cálculo a mano y ETAP estático).
5. Flujo de carga con y sin el banco de condensadores.

6. Arco eléctrico según IEEE 1584-2018 en B1 y B2, con mitigación.
7. Validación independiente del flujo de carga y del cortocircuito con pandapower.
8. Seguridad eléctrica: NFPA 70E, bloqueo y señalización (LOTO) y DS 024-2016-EM.

9. Coordinación de protecciones de R1 a R10 (50/51, 50N/51N, 87T, 27/59) con curvas TCC.
10. Malla de puesta a tierra de la subestación según IEEE 80-2013.
11. Estimación de armónicos según IEEE 519-2022 y nota técnica de IEC 61850.

Fuera del alcance: arranque dinámico de motores y estudio de armónicos detallado en ETAP.

# 2. Descripción del sistema y datos de entrada

La red entrega 23 kV al transformador T1 (23/4,16 kV), que alimenta el tablero de 4,16 kV B1. B1 alimenta cuatro motores de media tensión, un banco de condensadores de 1,2 Mvar y el transformador T2 (4,16/0,48 kV), que alimenta el centro de control de motores (CCM) de 480 V, B2. El diagrama unifilar es el plano CA-E-001.

**Tabla 1. Datos de entrada**

| Elemento | Datos | Fuente |
|---|---|---|
| Red | 23 kV, 60 Hz, 250 MVA de cortocircuito, X/R = 10 | [D1] |
| T1 | 23/4,16 kV, 7,5 MVA, Z = 7 %, X/R = 13 (supuesto), Dyn1, NGR 200 A (12,0 Ω) | [D1], [D2] |
| MT-01, MT-02 | 1500 kW cada uno, FP 0,88, rendimiento 96 %, carga 85 % | [D1], [D2] |
| MT-03, MT-04 | 400 kW cada uno, FP 0,87, rendimiento 95 %, carga 80 % | [D1], [D2] |
| CAP1 | 1,2 Mvar en 4,16 kV (4 × 300 kvar), en B1 | [D3] |
| T2 | 4,16/0,48 kV, 2 MVA, Z = 6 % (supuesto), X/R = 6 (supuesto), Dyn1 con neutro sólido a tierra | [D1], [D2] |
| CCM (B2) | 14 salidas a motores (15 a 110 kW) + 60 kW de alumbrado y servicios; en ETAP, carga concentrada de 685 kVA, FP 0,86, cerca de 99 % motores | [D1], [D3], [D2] |

**Supuestos principales** (todos listados en la hoja *Supuestos* de [C1]):

- Corriente de rotor bloqueado 6,5 × In, factor de potencia de arranque 0,25. FP y rendimiento de los motores de MT constantes a carga parcial (sin datos de fabricante).
- Longitudes de cable (Tabla 6) supuestas. Todavía no hay plano de disposición de planta.
- Temperatura ambiente 30 °C, cables en bandeja tipo escalera. Cable de MT: XAT 5 kV, aislamiento 133 %, Cu/XLPE (el sistema de 4,16 kV está puesto a tierra por resistencia).
- En ETAP la red es una barra de referencia (swing) detrás de una impedancia fija (3,98 + j39,80 % en base 100 MVA, equivalente a 250 MVA y X/R 10).

# 3. Métodos y criterios de aceptación

**Tabla 2. Métodos y criterios**

| Estudio | Método / norma | Criterio de aceptación |
|---|---|---|
| Demanda | Suma de potencia aparente por barra, diversidad por carga | Carga de transformadores < 100 % |
| Cortocircuito | IEC 60909-0 y ANSI/IEEE C37.010 / C37.13 (ETAP 19.0.1), ambos verificados a mano | Diferencia con el método MVA de la guía < 5 % o explicada |
| Conductores | CNE-U Regla 160-106: 125 % de la corriente a plena carga del motor; tablas de capacidad (ver Sección 6) | Capacidad corregida ≥ corriente de diseño; el cable de MT soporta térmicamente la falla |
| Caída de tensión | ΔV = √3·I·L·(R cos φ + X sen φ) | ≤ 2,5 % por alimentador o circuito derivado, ≤ 4 % total (CNE-U Regla 050-102) |
| Arranque de motores | Método de impedancias (IEEE 399), impedancia de rotor bloqueado | Caída < 15 % en bornes del motor; B1 ≥ 80 % durante el arranque |
| Flujo de carga | Newton-Raphson en ETAP; referencia a mano por iteración | Tensiones de barra entre 95 y 105 %; sin sobrecarga de equipos |

# 4. Demanda de carga

**Tabla 3. Resultados de demanda**

| Magnitud | Valor | Etiqueta |
|---|---|---|
| Demanda del CCM (B2) | 685,3 kVA → T2 al 34,3 % | [V] [C2] |
| Barra de 4,16 kV (B1) | 4490,5 kVA → T1 al 59,9 % | [V] [C2] |
| En 23 kV | 4623,2 kVA, FP 0,859 | [V] [C2] |
| Reactiva para llegar a FP 0,95 | 1060,9 kvar → banco de 1200 kvar (4 × 300) | [V] [C2] |
| FP en 23 kV con el banco | 0,959 | [V] [C2] |

La auditoría verificó estos valores de forma independiente: la demanda de los motores (3792,8 kVA) más la potencia que pasa por T2 con sus pérdidas (695,1 kVA) da 4487,9 kVA, un 0,06 % por debajo de la planilla. T2 está poco cargado (34 %). Se mantiene en 2 MVA como reserva para el crecimiento del CCM y para el arranque de los motores más grandes del CCM.

# 5. Estudio de cortocircuito

## 5.1 IEC 60909 (ETAP)

**Tabla 4. Corriente inicial simétrica I"k según IEC 60909 (modelo ETAP Rev2)**

| Caso | B1 (4,16 kV) | B2 (480 V) | Guía (método MVA) | Etiqueta |
|---|---|---|---|---|
| SC-SinMot (c = 1, sin motores) | 10,38 kA | 28,48 kA | 10,4 kA / 27,8 kA | [V] [E1], [C1] |
| SC (c = 1,1 / 1,05, motores de MT y CCM) | 16,43 kA (ip 40,35 kA) | 37,82 kA (ip 85,81 kA) | — | [V] [E1] |

La auditoría recalculó a mano el caso sin motores y coincidió con ETAP dentro del 0,1 %. El +2,5 % en B2 frente a la guía no es un error. IEC 60909 aplica el factor de corrección K_T = 0,95·c_max/(1 + 0,6·x_T). Para T2 el lado de baja tensión es de 480 V, así que c_max = 1,05 y K_T2 = 0,963. Esto reduce la impedancia de T2 en 3,7 %. Sin K_T el resultado a mano es 27,78 kA, igual que la guía.

Aportes a una falla en B1 (caso SC): red a través de T1 11,42 kA, MT-01/02 1,76 kA cada uno, MT-03/04 0,48 kA cada uno, motores del CCM a través de T2 0,56 kA. En B2: 32,81 kA a través de T2 y 5,14 kA de los motores del CCM. El aporte de los motores de MT coincide con c × 6,5 × ΣIn = 1,1 × 6,5 × 627 A. En ETAP la red es una impedancia fija, por lo que no se escala con c_Q; esto hace que el aporte de la red sea cerca de 3 % mayor (conservador).

## 5.2 ANSI/IEEE C37 (cálculo a mano y ETAP)

ANSI usa una tensión de prefalla de 1,0 p.u., sin factor de tensión ni K_T. Las reactancias subtransitorias de los motores se multiplican por 1,0 (primer ciclo) y 1,5 (interrupción) para MT-01/02 (> 1000 hp), y por 1,2 y 3,0 para MT-03/04 (50 a 1000 hp).

**Tabla 5. Corrientes de falla trifásica ANSI, cálculo a mano [H] [C1]**

| Barra / red | I sim (kA) | X/R | Pico (kA) | Ajuste por X/R de ensayo del interruptor |
|---|---|---|---|---|
| B1, sin motores | 10,41 | 11,9 | 26,0 | — |
| B1, primer ciclo (con motores de MT) | 14,34 | 16,4 | 37,0 | Comparar el pico con la capacidad de cierre del interruptor |
| B1, interrupción (interruptor de 5 ciclos) | 12,83 | 15,1 | — | MF = 1,00 (X/R < 17) |
| B2, sin motores | 27,78 | 7,1 | 64,5 | LVPCB 28,13 kA |
| B2, primer ciclo (motores de MT a través de T2) | 30,34 | 7,1 | 70,5 | LVPCB 30,74 kA; MCCB 32,64 kA |

La Tabla 5 no incluye los motores del CCM. Con ellos (carga concentrada de ETAP, X"d 0,17 × 1,2), B2 sube a unos 34,3 kA en el primer ciclo y B1 aumenta cerca de 0,4 kA. Con motores, ANSI da corrientes menores que IEC (B1 −10 %, B2 −10 %), porque IEC aplica c = 1,1 / 1,05 a todas las fuentes y, en este modelo, no escala la impedancia de la red con c_Q.

**Tabla 5b. Resultados ANSI de ETAP comparados con el cálculo a mano [V] [E3]**

| Barra / caso | ETAP ANSI I sim (kA) | X/R ETAP | Pico ETAP (kA) | A mano (kA) | Diferencia |
|---|---|---|---|---|---|
| B1, sin motores | 10,40 | 11,9 | 26,0 | 10,41 | +0,1 % |
| B2, sin motores | 27,77 | 7,1 | 64,5 | 27,78 | 0,0 % |
| B1, primer ciclo, todos los motores | 14,71 | 16,1 | 37,9 | 14,73* | +0,2 % |
| B1, interrupción (1,5 a 4 ciclos), todos los motores | 13,00 | 13,6 | — | 13,01* | +0,1 % |
| B2, primer ciclo, todos los motores | 33,98 | 6,6 | 77,8 | 34,34 | +1,0 % |

\*Valor a mano más el aporte del CCM a través de T2 tomado de ETAP (0,397 kA en primer ciclo, 0,178 kA en interrupción).

Todas las diferencias están dentro de la banda de aceptación de ±5 %, por lo que los resultados ANSI quedan verificados. ETAP da 1,60 kA para cada uno de MT-01 y MT-02 en B1, igual a In / X"d = 246,4 A / 0,154. La corriente asimétrica momentánea en B1 es 22,6 kA rms (MF 1,535). Las tablas de duty de dispositivos en ETAP están vacías porque los interruptores no están modelados como dispositivos; por eso la verificación de duty siguiente se hace a mano.

**Verificación de duty (preliminar).** Tablero de 4,16 kV, clase 25 kA: duty de interrupción 13,0 kA y pico 37,9 kA, frente a 25 kA y 65 kA (2,6 × 25). Cumple. CCM de 480 V, clase 50 kA: 34,0 kA con X/R 6,6. El X/R de ensayo del LVPCB es 6,6, así que MF = 1,0; con el factor del MCCB para X/R de ensayo 4,9 resultan unos 36,6 kA. Cumple.

# 6. Dimensionamiento de conductores

**Corriente de diseño.** Para motores, 125 % de la corriente a plena carga (CNE-U Regla 160-106). Para motores de MT, In = P/(√3·V·η·FP). Para motores de 480 V, la corriente a plena carga se toma de la tabla del código (NEC Tabla 430.250, 460 V). Los alimentadores de transformadores y las cargas continuas usan 125 % de la corriente nominal. El alimentador del banco de condensadores usa 135 % (NEC 460.8).

**Capacidad de corriente.** MT: catálogo Cablec/Prysmian XAT 5 kV 133 %, al aire libre, con factor de instalación 0,95 (un circuito en trébol) o 0,85 (tres circuitos en paralelo). BT: NEC Tabla 310.16, columna de 75 °C. Los conductores unipolares en bandeja usan NEC Tabla 310.17 × 0,65 (NEC 392.80). La Tabla 2 del CNE-U no es la tabla NEC. Sigue la IEC 60364-5-52 (NTP 370.301): secciones métricas, métodos de instalación A1 a D y 30 °C de ambiente. Cada calibre AWG se comparó con la sección métrica inmediata superior de la Tabla 2 (PVC 70 °C, método C, tres conductores cargados, una elección conservadora), y todos los alimentadores de BT cumplen. Ejemplo: C-11 necesita 120 mm² (259 A ≥ 225 A). Todavía no se aplica el factor de agrupamiento para cables en bandeja (CNE-U Tabla 5C). Podría subir un calibre a C-11, C-12 y C-20/23 cuando se conozca el recorrido de bandejas.

**Resistencia al cortocircuito (MT).** La sección mínima es S = I·√t/k = 16,43 kA × √0,2 s / 143 = 51,4 mm². Esto fija 1/0 AWG (53,5 mm²) como sección mínima de MT. Por eso MT-03/04 usan 1/0 AWG, aunque 4 AWG bastaría para la corriente.

**Tabla 6. Planilla de cables [H] [C1]**

| Circuito | Desde → Hasta | In (A) | I diseño (A) | Cable (por fase) | Capacidad corregida (A) | L (m)* | ΔV (%) |
|---|---|---|---|---|---|---|---|
| C-01 | T1 → B1 | 1040,9 | 1301,1 | 3 × 500 kcmil, 5 kV | 1479 | 25 | 0,05 |
| C-02 | B1 → MT-01 | 246,4 | 308,0 | 1 × 4/0 AWG, 5 kV | 318 | 180 | 0,46 |
| C-03 | B1 → MT-02 | 246,4 | 308,0 | 1 × 4/0 AWG, 5 kV | 318 | 160 | 0,41 |
| C-04/05 | B1 → MT-03/04 | 67,2 | 84,0 | 1 × 1/0 AWG, 5 kV | 204 | 250 | 0,31 |
| C-06 | B1 → T2 | 277,6 | 347,0 | 1 × 350 kcmil, 5 kV | 442 | 20 | 0,04 |
| C-07 | B1 → CAP1 | 166,5 | 224,8 | 1 × 2/0 AWG, 5 kV | 238 | 15 | −0,01 |
| C-08 | T2 → B2 | 2405,6 | 3007,0 | 8 × 500 kcmil, 600 V (o ducto de barras de 3200 A) | 3224 | 10 | 0,15 |
| C-11 | B2 → CCM-01 (110 kW) | 180 | 225 | 4/0 AWG | 230 | 120 | 1,90 |
| C-12 | B2 → CCM-02 (90 kW) | 156 | 195 | 3/0 AWG | 200 | 100 | 1,62 |
| C-13/18 | B2 → CCM-03/08 (55 kW) | 96 | 120 | 1 AWG | 130 | 80 / 70 | 1,38 / 1,21 |
| C-14/16/17 | B2 → CCM-04/06/07 (75 kW) | 124 | 155 | 2/0 AWG | 175 | 150 / 90 / 90 | 2,37 / 1,42 / 1,42 |
| C-15 | B2 → CCM-05 (37 kW) | 65 | 81,3 | 4 AWG | 85 | 60 | 1,33 |
| C-19/24 | B2 → CCM-09/14 (45 kW) | 77 | 96,3 | 3 AWG | 100 | 70 / 100 | 1,51 / 2,16 |
| C-20/23 | B2 → CCM-10/13 (30 kW) | 52 | 65 | 6 AWG | 65 | 50 / 80 | 1,36 / 2,18 |
| C-21 | B2 → CCM-11 (15 kW) | 27 | 33,8 | 10 AWG | 35 | 40 | 1,34 |
| C-22 | B2 → CCM-12 (22 kW) | 40 | 50 | 8 AWG | 50 | 60 | 1,96 |
| C-25 | B2 → CCM-15 (alumbrado 60 kW) | 80,2 | 100,2 | 2 AWG | 115 | 60 | 1,09 |

\*Longitudes supuestas. Los cables C-20 a C-23 no tienen margen de capacidad: si la instalación real requiere algún factor de corrección (agrupamiento, mayor temperatura ambiente), hay que subir un calibre.

# 7. Caída de tensión en régimen permanente

Todos los alimentadores cumplen los límites de la Regla 050-102 del CNE-U: 2,5 % por alimentador y 4 % en total [H] [C1]. El peor alimentador de MT es C-02 a MT-01, con 0,46 %. El peor de BT es C-14 a CCM-04, con 2,37 %. Estas caídas se suman a las tensiones de barra del flujo de carga (Sección 9) para obtener la tensión en bornes de los motores. En el caso sin banco de condensadores, B2 queda en 95,0 % (ETAP), así que un motor al final de C-14 vería cerca de 92,6 %. Es una razón más para mantener el banco en servicio o fijar el tap de T1 en +2,5 %.

# 8. Arranque de motores

## 8.1 Cálculo a mano, arranque directo de MT-01

El método de impedancias usa una fuente de Thévenin en B1 (red + T1) con la tensión previa al arranque en B1 de 98,0 %. El motor se representa con su impedancia de rotor bloqueado (6,5 × In, FP 0,25), en serie con el cable C-02.

**Tabla 7. Arranque directo de MT-01 [H] [C1]**

| Magnitud | Valor | Criterio | Resultado |
|---|---|---|---|
| Corriente de arranque | 1339 A (5,4 × In) | — | — |
| Tensión en B1 durante el arranque | 85,4 % (caída 14,6 %) | ≥ 80 % (guía B8) | Cumple |
| Tensión en bornes del motor | 83,6 % (caída 16,4 %) | caída < 15 % (guía B7) | **No cumple** |
| Sensibilidad, LRC = 7 × In | caída de 17,3 % en bornes | caída < 15 % | No cumple |

La mayor parte de la caída viene de la fuente (red + T1 = 14,6 %), y el cable C-02 solo agrega 1,8 %. Un cable más grande no lo resuelve. El cálculo a mano no incluye las demás cargas en marcha, así que la caída real será algo mayor. **Recomendación:** arrancar MT-01 y MT-02 a tensión reducida (arrancador suave o variador de frecuencia; en molinos SAG lo usual es un variador) y confirmarlo con el estudio de arranque de motores en ETAP (Sección 8.2).

## 8.2 Estudio de arranque en ETAP (estático)

ETAP 19.0.1, Static Motor Starting. El motor arranca en t = 1 s con las demás cargas en servicio. Modelo: LRC 650 %, FP de rotor bloqueado 25 % y tiempo de aceleración de 15 s (supuesto, sin modelo de par de carga). El modelo de ETAP no incluye los cables de MT, así que en arranque directo la tensión en bornes es igual a la de B1. La caída de C-02 (1,8 puntos, Sección 8.1) se suma a mano. Tensión en B1 antes del arranque: 98,9 % (MT-01 detenido).

**Tabla 7b. Arranque de motores en ETAP comparado con el cálculo a mano [V] [E4], [C4]**

| Caso | B1 (4,16 kV) | B2 (480 V) | Barra 23 kV | Corriente de T1 (4,16 kV) | B1 a mano | Resultado |
|---|---|---|---|---|---|---|
| Directo MT-01 | 85,2 % | 83,6 % | 95,5 % | 1674 A | 85,4 % | Bornes ≈ 83,4 % con C-02: **no cumple** caída < 15 % |
| Directo MT-02 | 85,2 % | 83,6 % | 95,5 % | 1674 A | 85,3 % | Igual que MT-01 |
| Directo simultáneo MT-01 + MT-02 | 76,2 % | 74,4 % | 92,8 % | 2545 A | 75,6 % | **No cumple** B1 ≥ 80 % |
| Arrancador suave MT-01, límite 300 % In | 91,4 % | 89,9 % | 97,4 % | 1001 A | 91,1 % | Cumple |

Todas las tensiones de B1 están a menos de 1 punto del cálculo a mano. Con arranque directo, la barra de 480 V baja a 83,6 %, debajo de 85 %, y los contactores del CCM quedan en riesgo. Con el arrancador suave, B1 y B2 cumplen. Al terminar el arranque (t = 20 s), B1 vuelve a 97,4 %.

**Limitación.** Con el arrancador suave, el motor recibe 46,2 % de tensión, así que su par es ≈ 0,462² ≈ 21 % del par de rotor bloqueado. El estudio estático no verifica que el motor acelere con la carga del molino. Para eso hace falta un estudio dinámico, con modelo de par de carga e inercia. Por eso se mantiene la recomendación de un variador de frecuencia para MT-01 y MT-02, que limita la corriente a ≈ 1,5 × In con par nominal (B1 ≈ 96,7 % a mano). MT-01 y MT-02 nunca deben arrancar a la vez: se requiere un enclavamiento de arranque secuencial.

# 9. Flujo de carga

Newton-Raphson en ETAP, taps en 0 %, dos casos: LF-ConCap (banco en servicio) y LF-SinCap (banco fuera de servicio). La auditoría comparó ETAP con una iteración a mano independiente [C3]; todos los valores coinciden dentro del 0,1 %.

**Tabla 8. Resultados del flujo de carga [V] [E2], [C3]**

| Magnitud | LF-ConCap | LF-SinCap | Referencia a mano (con / sin) |
|---|---|---|---|
| Barra de 23 kV | 99,36 % | 98,87 % | 99,4 % / 98,9 % |
| B1 (4,16 kV) | 98,03 % | 96,41 % | 98,0 % / 96,4 % |
| B2 (480 V) | 96,64 % | 95,00 % | 96,6 % / 95,0 % |
| Carga de T1 | 4108 kVA (54,8 %) | 4601 kVA (61,3 %) | 54,8 % / 61,4 % |
| Carga de T2 | 694 kVA (34,7 %) | 694 kVA (34,7 %) | 34,8 % |
| FP en 23 kV | 0,957 | 0,856 | 0,957 / 0,856 |
| Pérdidas en transformadores | 14,7 kW | 18,1 kW | 14,7 / 18,1 kW |

Los resultados coinciden con la planilla de demanda: T1 al 61,3 % frente a 59,9 %, y FP 0,856 frente a 0,859 sin el banco. Sin el banco, B2 queda justo en el límite de 95 %.


# 10. Arco eléctrico (IEEE 1584-2018)

Modelo IEEE 1584-2018 completo (corriente de arco con interpolación entre 600, 2700 y 14 300 V, factor de envolvente y corriente de arco reducida), programado en Python y validado con los ejemplos D.1 (4,16 kV) y D.2 (480 V) del Anexo D del estándar [C5]. Corriente de falla franca: ETAP ANSI ½ ciclo con motores (Tabla 5b). Los tiempos de despeje salen de los ajustes de relés Rev B (función 50 de llegada en Q7 a 0,40 s; R1 en 23 kV, IEC EI, TMS 0,28; principal del CCM con retardo corto de 0,30 s) [C6].

**Tabla 9. Datos de arco**

| Barra | Equipo | Electrodos | Gap | Distancia de trabajo | Envolvente |
|---|---|---|---|---|---|
| B1 4,16 kV | Tablero de 5 kV | VCB | 104 mm | 914 mm | 914 × 914 × 914 mm |
| B2 480 V | CCM | VCB | 25 mm | 457 mm | 356 × 305 × 250 mm |

**Tabla 9b. Comparación con ETAP (tiempo de despeje fijo) [V] [E5], [C5]**

| Caso | Python | ETAP 19.0.1 | Diferencia |
|---|---|---|---|
| B1, 0,483 s: Iarc / energía / límite | 12,73 kA / 7,24 cal/cm² / 2,87 m | 12,73 kA / 7,24 cal/cm² / 2,87 m | 0,0 % |
| B2, 0,35 s: Iarc / energía / límite | 24,33 kA / 20,79 cal/cm² / 2,72 m | 24,33 kA / 20,80 cal/cm² / 2,72 m | < 0,1 % |
| B1, modo mantenimiento 0,133 s | 1,99 cal/cm² / 1,26 m | 1,99 cal/cm² / 1,26 m | 0,0 % |
| B2, modo mantenimiento 0,05 s | 2,97 cal/cm² / 0,81 m | 2,97 cal/cm² / 0,81 m | 0,0 % |

El modelo en Python reproduce a ETAP. La corrida de ETAP con los relés coordinados (Tabla 10) confirma de nuevo el modelo: B1 11,41 frente a 11,33 cal/cm² con los ajustes Rev A y 7,24 cal/cm² con la Rev B.

**Tabla 10. Energía incidente con los ajustes de relés Rev B [V] [E6]; modo mantenimiento [H] [C5]**

| Ubicación | Iarc | Despeje | Energía | Límite de arco | EPP |
|---|---|---|---|---|---|
| B1 barra y salidas, R10 + Q7 | 12,7 kA | 0,48 s | 7,2 cal/cm² | 2,9 m | 8 cal/cm² |
| B1 lado de línea de Q7, R1 + Q1 | 12,4 kA | 1,23 s | 18,0 cal/cm² | 5,1 m | 25 cal/cm² |
| B1, modo mantenimiento | 12,7 kA | 0,13 s | 2,0 cal/cm² | 1,3 m | 4 cal/cm² |
| B2 barra, principal del CCM | 24,3 kA | 0,36 s | 21,4 cal/cm² | 2,8 m | 25 cal/cm² |
| B2, modo mantenimiento | 24,3 kA | 0,05 s | 3,0 cal/cm² | 0,8 m | 4 cal/cm² |
| Llegada del CCM (lado de línea), despeja R9 | 21,3 kA | 1,55 s | **81,2 cal/cm²** | 6,4 m | **Ninguno: prohibido trabajar energizado** |
| Llegada del CCM, R9 en modo mantenimiento | 24,3 kA | 0,13 s | 7,9 cal/cm² | 1,5 m | 8 cal/cm² |

Auditoría de la corrida coordinada: con los ajustes Rev A, ETAP dio 11,4 cal/cm² en B1 porque solo el aporte de T1 (≈ 70 % de la corriente de arco) pasa por R1; los motores alimentan el arco directo. El cálculo a mano lo había omitido. La Rev B agrega una función 50 de tiempo definido en la llegada Q7 (2000 A, 0,40 s, en el relé conectado a TC2) y sube R1 a TMS 0,28. Con eso B1 vuelve a 7,2 cal/cm². En ETAP se desmarcó "Consider Main PD Isolation" en B2 (se supone que el principal del CCM está en un compartimiento separado); la llegada se evalúa aparte. Si TC2 está del lado de la barra de Q7, el lado de línea de Q7 queda dentro de la zona del 87T y en la práctica despejaría en ≈ 0,1 s; ETAP no considera el 87T en el cálculo de arco, así que se rotula con el valor conservador de 18,0 cal/cm².

El caso más severo es el compartimiento de llegada del CCM: solo lo despeja R9, en el lado de 4,16 kV de T2, y la energía supera los 40 cal/cm². La mitigación es un grupo de ajustes de mantenimiento en R9 (50 a 1,5 kA instantáneo), R1 y el principal del CCM, activado por selector solo durante los trabajos. Con la selectividad lógica por GOOSE (IEC 61850), la barra B1 bajaría a ≈ 2,7 cal/cm² sin modo mantenimiento.

# 11. Validación con pandapower

El flujo de carga y el cortocircuito IEC 60909 se repitieron en pandapower 3.5.6 con el mismo modelo [C7]. Las tensiones del flujo de carga coinciden con ETAP en los dos casos (con y sin banco) y la carga de T1 difiere < 0,1 %. En cortocircuito con motores, B1 da 16,36 kA (ETAP 16,43; −0,4 %) y B2 37,52 kA (ETAP 37,82; −0,8 %). Sin motores (c = 1), 10,39 y 28,90 kA (ETAP 10,38 y 28,48; máx. +1,5 %). Todas las diferencias están por debajo del 5 %.

# 12. Seguridad eléctrica

- **NFPA 70E-2024:** límites de aproximación por choque (B1: limitada 1,5 m a parte fija y restringida 0,66 m; B2: 1,07 m y 0,3 m), checklist de 12 puntos y etiquetas de arco según 130.5(H) [S1].
- **LOTO:** procedimientos para B1 (aislar Q1 + S1, Q7 y el banco CAP1, descarga ≥ 5 min) y B2 (aislar Q6 y el principal del CCM; Q6 también desenergiza la llegada de 81,2 cal/cm²) [S2].
- **DS 024-2016-EM:** tabla de cumplimiento con los artículos de bloqueo y señalización, PETAR, PETS, IPERC, EPP y electricidad [S3]. Los números de artículo vienen del índice de 2016 y deben confirmarse con el texto vigente.

# 13. Coordinación de protecciones

Curvas IEC 60255-151, interruptores de MT de 5 ciclos y margen de coordinación de 0,3 s. Los ajustes se calcularon y verificaron en Python (17 verificaciones) [C6] y se cargaron en ETAP (vistas Star por zona) [E7].

**Tabla 11. Ajustes de fase (Rev B)**

| Relé | Ubicación | TC | 51 (pickup / curva / TMS) | 50 (pickup / retardo) |
|---|---|---|---|---|
| R1 | Primario de T1, 23 kV (Q1) | 300/5 | 350 A / IEC EI / 0,28 | 3000 A / 0,05 s |
| R10 | Llegada de 4,16 kV (Q7), función en el relé de TC2 | 1200/5 | — | 2000 A / 0,40 s (tiempo definido) |
| R5, R6 | MT-01, MT-02 | 300/5 | 283 A / IEC LTI / 0,80 | 2100 A / 0,10 s |
| R7, R8 | MT-03, MT-04 | 100/5 | 77 A / IEC LTI / 0,40 | 550 A / 0,10 s |
| R9 | Alimentador de T2 (Q6) | 300/5 | 350 A / IEC EI / 0,70 | 4500 A / 0,05 s |
| Principal del CCM | Secundario de T2 (LVPCB) | — | LTPU 2500 A, LTD 2 s a 6× | STPU 7500 A / 0,30 s |

**Tabla 12. Verificaciones principales**

| Verificación | Resultado | Criterio |
|---|---|---|
| R5/R6 con la corriente de arranque (6,5 In) | 20,6 s | ≥ 1,2 × 15 s |
| R9 frente al principal del CCM (falla máxima en B2) | 0,64 s frente a 0,30 s | margen ≥ 0,3 s |
| R10 frente a los 50 de las salidas | 0,40 s frente a 0,18 s | margen ≥ 0,2 s (tiempo definido) |
| R1 frente a R10 (falla en B1) | 0,80 s frente a 0,48 s | margen ≥ 0,3 s |
| R1 con el inrush de T1 (12 In, 0,1 s) | 0,55 s | > 0,1 s |
| R1 y R10 con el arranque directo de MT-01 | 303 A y 1674 A | bajo los pickups (350 A y 2000 A) |

**Diferencial de T1 (R3, 87T).** Compensación Dyn1, Idiff mínima 0,30 pu, pendientes 25 % y 50 % (quiebre en 2,0 pu), bloqueo por 2.º armónico 15 % y 5.º 35 %, 87H en 10 pu.
**Tierra (NGR de 200 A).** Salidas: residual 20 A, 0,10 s. R2 en el neutro de T1: 40 A, 0,50 s a Q7 y 1,0 s a Q1 (respaldo). El NGR soporta 200 A por 10 s.
**Tensión (R4).** 27 a 80 % y 2,0 s; 59 a 110 % y 2,0 s; 59-2 a 120 % y 0,10 s.
**Modo mantenimiento.** R9 50 a 1500 A, R1 50 a 1000 A y el principal del CCM con instantáneo, todos activados por selector solo durante trabajos (Sección 10).

# 14. Malla de puesta a tierra (IEEE 80-2013)

Malla para la falla a tierra en 23 kV: 3I0 = 6,28 kA, Sf = 0,6 y Df = 1,026, lo que da IG = 3,86 kA. Suelo uniforme de 300 Ω·m (supuesto) y piedra chancada de 0,15 m (5000 Ω·m). Persona de 50 kg y 0,5 s [C8]. Plano CA-E-002 [D4].

**Tabla 13. Diseño y resultados de la malla**

| Magnitud | Valor | Límite | Resultado |
|---|---|---|---|
| Malla | 50 × 40 m, retícula 3,33 m, Cu 4/0 AWG a 0,6 m, 20 jabalinas de 6 m | — | — |
| Resistencia Rg | 3,13 Ω | — | — |
| GPR | 12,1 kV | — | Requiere verificar toque y paso |
| Tensión de malla (toque) | 1029 V | 1128 V | Cumple (margen 9 %) |
| Tensión de paso | 1327 V | 4018 V | Cumple |

El script se validó con el ejemplo 1 del Anexo B de IEEE 80 (Rg 2,78 Ω, Em ≈ 1002 V). El margen de toque es chico y depende de la resistividad y del factor Sf: con más de 330 Ω·m medidos hay que achicar la retícula.

# 15. Armónicos (IEEE 519-2022) e IEC 61850

Con la recomendación de VFD para MT-01 y MT-02 [C9]:

**Tabla 14. Distorsión estimada [H]**

| Caso | THDv en B1 | TDD en el PCC (23 kV) |
|---|---|---|
| VFD de 6 pulsos, banco de 1,2 Mvar sin reactor | 15,6 % (resonancia en h = 7,9) | 21,2 % |
| VFD de 6 pulsos, banco desintonizado a 4,7 | 3,8 % | 21,2 % |
| VFD de 18 pulsos, banco desintonizado a 4,7 | 2,4 % | 3,5 % |
| Límite IEEE 519-2022 | ≤ 5 % | ≤ 12 % |

**IEC 61850.** La nota técnica [S4] mapea las funciones a nodos lógicos (PTOC, PIOC, PDIF, PTUV/PTOV, XCBR) y propone tres esquemas GOOSE: bloqueo de barra en B1 (bajaría el arco de 7,2 a ≈ 2,7 cal/cm²), disparo transferido del 87T y enclavamiento de arranque secuencial de MT-01 y MT-02.

# 16. Conclusiones y recomendaciones

1. La demanda está dentro de la capacidad de los transformadores: T1 al 60 % y T2 al 34 %. El banco de 1200 kvar en B1 eleva el FP en 23 kV de 0,86 a 0,96.
2. Los resultados de cortocircuito IEC de ETAP están verificados: 10,38 kA en B1 y 28,48 kA en B2 sin motores, y 16,43 kA y 37,82 kA con todos los motores. ETAP ANSI da 14,71 kA (B1) y 33,98 kA (B2) en el primer ciclo con todos los motores, a menos de 1 % del cálculo a mano.
3. Duty de tableros (preliminar): tablero de 4,16 kV en la clase de 25 kA (I"k 16,4 kA, ip 40,4 kA); CCM de 480 V en la clase de 50 kA (I"k 37,8 kA, ip 85,8 kA). El duty ANSI de ETAP (B1: 13,0 kA de interrupción y 37,9 kA de pico; B2: 34,0 kA) confirma ambas clases.
4. Las secciones de la Tabla 6 cumplen capacidad de corriente, resistencia al cortocircuito (MT) y la caída de tensión de 2,5 % del CNE-U con las longitudes supuestas. Falta aplicar el factor de agrupamiento en bandeja (CNE-U Tabla 5C).
5. ETAP confirma el cálculo a mano del arranque: el arranque directo de MT-01 deja B1 en 85,2 % y los bornes en ≈ 83,4 %, así que no cumple la caída de 15 %. El arranque simultáneo baja B1 a 76,2 %. Con arrancador suave al 300 %, B1 queda en 91,4 % y cumple. Se recomienda un variador de frecuencia para MT-01 y MT-02 (el par del arrancador suave no está verificado) y un enclavamiento de arranque secuencial.
6. El flujo de carga verifica todas las tensiones de barra entre 95 y 105 %. Sin el banco de condensadores, B2 baja a 95,00 %. Mantener el banco en servicio y considerar el tap de T1 en +2,5 %.
7. Arco eléctrico (ETAP, relés Rev B): B1 7,2 cal/cm² y B2 21,4 cal/cm². La llegada del CCM llega a 81,2 cal/cm² y no admite trabajo energizado; se requiere modo mantenimiento en R9, R1 y el principal del CCM.
8. pandapower confirma el flujo de carga y el cortocircuito de ETAP con diferencias ≤ 1,5 %.
9. El banco de 1,2 Mvar resuena con la red cerca de la 7.ª armónica (h = 7,9). Con VFD, el banco debe ser desintonizado (reactor del 7 %) y los VFD de 18 pulsos o AFE.
10. Los 10 relés coordinan con márgenes ≥ 0,3 s (≥ 0,2 s en tiempo definido). Se agrega la función 50 de llegada en Q7 (R10) para bajar el arco en B1.
11. La malla de 50 × 40 m cumple toque y paso con 9 % de margen. Hay que medir la resistividad con Wenner antes de construirla.

# 17. Pendientes

| # | Pendiente | Responsable |
|---|---|---|
| 4 | Aplicar el factor de agrupamiento de la Tabla 5C del CNE-U cuando exista el recorrido de bandejas, y confirmar la Tabla 2 con el código impreso | Estudiante |
| 5 | Reemplazar las longitudes de cable supuestas cuando exista el plano de disposición | Estudiante |
| 6 | Estudio de arranque dinámico (par de carga e inercia del molino) o modelo de variador en ETAP, y agregar los cables de MT al modelo | Estudiante |
| 7 | Incorporar R10 y el principal del CCM en el plano CA-E-001 | Estudiante |
| 9 | Medir la resistividad del suelo (Wenner) y recalcular la malla | Estudiante |
| 10 | Estudio de armónicos en ETAP con el espectro real del VFD elegido | Estudiante |
| 8 | Confirmar los artículos del DS 024-2016-EM con el texto vigente | Estudiante |

# 18. Referencias

- CNE-Utilización (Perú, RM 037-2006-MEM/DM), Sección 160 (motores), Regla 050-102 (caída de tensión), Tabla 2 y Tablas 5A a 5D (capacidad de corriente y factores de corrección).
- NTP 370.301 / IEC 60364-5-52, capacidad de corriente de canalizaciones.
- IEC 60909-0:2016, corrientes de cortocircuito en sistemas trifásicos de corriente alterna.
- IEEE C37.010 (interruptores de MT, aplicación) e IEEE C37.13 (interruptores de potencia de BT).
- IEEE Std 551 (Violet Book) e IEEE Std 399 (Brown Book).
- IEEE Std 1584-2018, guía para el cálculo del arco eléctrico.
- NFPA 70E-2024, seguridad eléctrica en lugares de trabajo.
- DS 024-2016-EM, Reglamento de Seguridad y Salud Ocupacional en Minería (Perú).
- IEEE Std 80-2013, seguridad en puesta a tierra de subestaciones de CA.
- IEEE Std 519-2022, control de armónicos.
- IEC 60255-151 (relés de sobrecorriente) e IEC 61850 (comunicación en subestaciones).
- pandapower 3.5.6 (Thurner et al., IEEE Trans. Power Systems, 2018).
- NEC (NFPA 70) 2023, Tablas 310.16, 310.17, 430.250, Capítulo 9 Tabla 9, Secciones 392.80 y 460.8 (tablas de referencia).
- Cablec / Prysmian Ecuador, catálogo de productos, cable unipolar XAT 5 kV.

# Anexo A. Trazabilidad

Las rutas son relativas al repositorio. Los PDF de ETAP están en etap/, en una subcarpeta por estudio.

| Etiqueta | Documento | Ubicación |
|---|---|---|
| [D1] | Guía Maestra Concentradora Andina, v1 (23-nov-2026) | Sección A3 |
| [D2] | Modelo ETAP CA_Concentradora (ETAP 19.0.1) | Editores de elementos |
| [D3] | Decisión de diseño, semana 2 (banco en B1, 4 × 300 kvar) | estado_proyecto_y_continuacion.md |
| [C1] | excel/calculos_semana3.xlsx, Rev B | Hojas Conductores, CaidaTension, Arranque_MT01, CC_ANSI, Auditoria_IEC, Ref_FlujoCarga |
| [C2] | excel/planilla_demanda.xlsx, Rev1 | Hoja Demanda |
| [C3] | python/hand_calcs_week3.py | Funciones iec_check, load_flow |
| [E1] | ETAP_SC_con_motores.pdf, ETAP_SC_sin_motores.pdf (ETAP 19.0.1, modelo Rev2, 08-dic-2026) | Tablas de barras y aportes |
| [E2] | ETAP_LF_con_cap.pdf, ETAP_LF_sin_cap.pdf (modelo Rev2, 08-dic-2026) | Tablas de barras y ramas |
| [E3] | ETAP_SC_ANSI.pdf (caso SC-SinMot1) y ETAP_SC_ANSI_con_motores.pdf (caso SC), ETAP 19.0.1, 10-dic-2026 | Tablas de aportes, Momentary Duty Summary |
| [E4] | ETAP_MS_DOL_MT01.pdf, ETAP_MS_DOL_MT02.pdf, ETAP_MS_DOL_SIMUL.pdf, ETAP_MS_SS_MT01.pdf (ETAP 19.0.1, 10-dic-2026) | Load Flow Report @ T = 1,000+ y Alert Reports |
| [C4] | python/hand_calcs_week4.py | Funciones dol, soft |
| [C5] | python/arc_flash_ieee1584.py (validado con el Anexo D de IEEE 1584-2018) | Función arc_flash |
| [C6] | python/ajustes_reles.py y estudios/ajustes_reles_R1-R10.md, Rev B | Ajustes y verificaciones |
| [C7] | python/validacion_pandapower.py | Salida completa en validacion_pandapower.md |
| [E5] | ETAP_AF_normal.pdf (caso AF-Normal), ETAP_AF_mantenimiento.pdf (AF-Mant), ETAP_AF_etiquetas.pdf; ETAP 19.0.1, 10-dic-2026 | Arc Flash Summary |
| [E6] | ETAP_AF_coordinado_RevB.pdf (caso AF-Coord, relés Rev B, 11-dic-2026) | Arc Flash Summary |
| [E7] | TCC_zona_T1_RevB.pdf, TCC_zona_motores.pdf, TCC_zona_T2.pdf, TCC_tierra.pdf (ETAP Star, 11-dic-2026) | Vistas Star |
| [C8] | python/malla_ieee80.py y estudios/memoria_malla_IEEE80.md | Validado con IEEE 80 Anexo B |
| [C9] | python/armonicos_ieee519.py y estudios/estudio_armonicos_IEEE519.md | — |
| [D4] | cad/CA-E-002_Malla.dwg / .pdf (A3, 1:250) | — |
| [S4] | estudios/nota_IEC61850.md | — |
| [S1] | safety/checklist_NFPA70E.md y safety/etiquetas_arco.md | — |
| [S2] | safety/LOTO_B1_B2.md | — |
| [S3] | safety/DS024-2016-EM_cumplimiento.md | — |
| [N1] | CNE-U Regla 050-102 y Tabla 2, revisadas el 10-dic-2026 con transcripciones secundarias; por confirmar con el código impreso | knowledge/claude/2026-12-10_verificacion_CNE-U_Tabla2_050-102.md |
