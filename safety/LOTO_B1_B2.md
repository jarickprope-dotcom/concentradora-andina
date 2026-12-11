# Procedimiento de bloqueo y señalización (LOTO): barras B1 (4,16 kV) y B2 (480 V)

Base: NFPA 70E Artículo 120 (condición de trabajo eléctricamente seguro) y DS 024-2016-EM, Capítulo "Sistema de Bloqueo y Señalización". Proyecto académico.
Cada trabajador coloca su propio candado y tarjeta. Nadie retira el candado de otro.

## A. Barra B2 (CCM 480 V)
1. Planificar: PETS y PETAR firmados; IPERC de la tarea; avisar a operaciones de planta.
2. Detener las cargas del CCM en forma ordenada desde sala de control.
3. Abrir el interruptor principal del CCM y **Q6** (alimentador de T2 en 4,16 kV). Q6 también quita la energía del lado de línea del principal (81,2 cal/cm² si está energizado).
4. Extraer Q6 a posición de prueba o desconectado (racking remoto si existe) y cerrar su seccionador de puesta a tierra, si lo tiene.
5. Colocar candados y tarjetas en Q6 y en el principal del CCM (caja de bloqueo grupal si hay varios trabajadores).
6. Disipar energías almacenadas: esperar la descarga de capacitores de los VFD (≥ 5 min o lo que indique el fabricante).
7. Verificar ausencia de tensión en B2 con un detector de 1000 V CAT IV probado antes y después en una fuente conocida (prueba viva-muerta-viva), fase-fase y fase-tierra.
8. Instalar tierras temporales en B2 si hay riesgo de reenergización o tensión inducida.
9. Recién entonces el trabajo se considera eléctricamente seguro.
10. Al terminar: retirar herramientas y tierras temporales, contar personal, retirar candados (cada dueño el suyo) y reenergizar con aviso.

## B. Barra B1 (tablero 4,16 kV)
1. Planificar: PETS, PETAR e IPERC; coordinación con el operador de la red de 23 kV si se abre Q1.
2. Detener y desconectar MT-01 a MT-04 (Q2 a Q5), T2 (Q6) y el banco CAP1 (Q8).
3. Abrir **Q7** (llegada de 4,16 kV) y **Q1** (23 kV, primario de T1). Abrir el seccionador S1.
4. Extraer Q7 y Q1 a posición desconectado. Bloquear S1 en abierto.
5. Candados y tarjetas en Q1, S1, Q7 y Q8.
6. Esperar la descarga del banco CAP1 (≥ 5 min, IEC 60831) y verificar.
7. Verificar ausencia de tensión con un detector de MT para 4,16 kV (pértiga), probado antes y después.
8. Instalar tierras temporales trifásicas en B1, del lado de la fuente del área de trabajo.
9. Trabajo seguro. Al terminar: retirar tierras, contar personal, retirar candados y reenergizar en orden (Q1, Q7, cargas).

## Puntos de aislamiento (resumen)
| Barra | Aislar | Energías almacenadas |
|---|---|---|
| B2 | Principal del CCM y Q6 | Capacitores de VFD del CCM |
| B1 | Q1 + S1 (23 kV), Q7, Q2 a Q6, Q8 | Banco CAP1 de 1,2 Mvar |
