# Ajustes de relés R1 a R10, Rev B (11/12/2026)

**Cambios Rev B (auditoría de ETAP_AF_coordinado.pdf):** se agrega R10 en la llegada Q7 (TC2 1200/5) y R1 pasa a TMS 0,28. Motivo: en una falla en B1 solo el aporte de T1 (≈ 70 %) pasa por R1; con la Rev A, R1 despejaba en 0,78 s y B1 llegaba a 11,4 cal/cm². Se debe modelar además el interruptor principal del CCM.

Estado: **preparado por Claude, verificado con el script entregables/semana7_9/python/ajustes_reles.py** (17 verificaciones de coordinación en la Rev B, todas cumplen). La auditoría final es la comparación con las curvas TCC de ETAP.
Curvas IEC 60255-151: t = TMS·k / ((I/Is)^a − 1). SI k = 0,14, a = 0,02; VI 13,5 / 1; EI 80 / 2; LTI 120 / 1.
Interruptores de MT: 5 ciclos (0,083 s). Margen de coordinación: 0,3 s.

## Fases (50/51)
| Relé | Ubicación | TC | 51: pickup (prim. / sec.) | Curva | TMS | 50: pickup (prim. / sec.) | Retardo 50 |
|---|---|---|---|---|---|---|---|
| R1 | Primario T1, 23 kV (Q1) | 300/5 | 350 A / 5,83 A (1,86 In) | IEC EI | **0,28** (Rev A: 0,17) | 3000 A / 50,0 A | 0,05 s |
| **R10 (nuevo)** | Llegada 4,16 kV (Q7) | TC2 1200/5 | — | — | — | 50 de tiempo definido: 2000 A / 8,33 A | **0,40 s** |
| R5, R6 | MT-01, MT-02 (Q2, Q3) | 300/5 | 283 A / 4,72 A (1,15 In) | IEC LTI | 0,80 | 2100 A / 35,0 A (1,31 × LRC) | 0,10 s |
| R7, R8 | MT-03, MT-04 (Q4, Q5) | 100/5 | 77 A / 3,85 A (1,15 In) | IEC LTI | 0,40 | 550 A / 27,5 A (1,26 × LRC) | 0,10 s |
| R9 | Alimentador T2 (Q6) | 300/5 | 350 A / 5,83 A (1,26 In) | IEC EI | 0,70 | 4500 A / 75,0 A | 0,05 s |
| Principal CCM | Secundario T2, 480 V (LVPCB) [S] | — | LTPU 2500 A, LTD 2 s a 6× | — | — | STPU 7500 A, STD 0,30 s (I²t OFF), instantáneo OFF | — |

Datos base: In T1 = 188,3 A (23 kV) / 1040,9 A (4,16 kV); In T2 = 277,6 A (4,16 kV) / 2405,6 A (480 V); In MT-01/02 = 246,4 A; In MT-03/04 = 67,2 A; LRC 6,5 × In.
Corrientes de falla usadas: B1 por T1 10,40 kA (ANSI sin motores); falla mínima en B1 (bifásica) 9,01 kA; falla en B2 referida a 4,16 kV 3,29 kA; falla en 23 kV 6,28 kA.

## Resultados de coordinación (script)
- R5/R6 a corriente de arranque: 20,6 s, mayor que 1,2 × 15 s.
- R7/R8 a corriente de arranque: 10,3 s, mayor que 1,2 × 8 s (tiempo de arranque supuesto [S]).
- R9 vs principal del CCM, falla máx. en B2: 0,64 s frente a 0,30 s (margen 0,34 s).
- R1 vs 50 de alimentadores (falla en salida): 0,49 s frente a 0,18 s (margen 0,31 s).
- R1 vs R9 (falla en B2): 7,2 s frente a 0,64 s.
- R1 no opera con inrush de T1 (12 In, 0,1 s): 0,33 s. Arranque directo de MT-01: 303 A por R1, bajo el pickup de 350 A.
- Rev B: R10 vs 50 de alimentadores 0,40 s frente a 0,18 s; R1 vs R10 0,80 s frente a 0,48 s; R10 no opera con el arranque directo (1674 A < 2000 A); R1 con inrush 0,55 s.
- Arco en B1 con los relés reales (Rev B): despeje por R10 + Q7 = 0,483 s → ≈ 7,2 cal/cm². (Rev A daba 0,78 s y 11,4 cal/cm², confirmado por ETAP.)

## Diferencial de T1 (R3, 87T)
- TC1 300/5 (23 kV) y TC2 1200/5 (4,16 kV). Grupo Dyn1: compensación de 30° y filtro de secuencia cero del lado estrella en el relé.
- Taps: 3,14 A (TC1) y 4,34 A (TC2) a 7,5 MVA (en relé numérico, valores por unidad de In de T1).
- Idiff mín. 0,30 pu; pendiente 1 25 % hasta 2,0 pu de restricción; pendiente 2 50 %.
- Bloqueo por 2.º armónico 15 %; por 5.º armónico 35 %.
- Diferencial sin restricción (87H): 10 pu (falla interna en 23 kV ≈ 33 pu; inrush ≈ 12 pu de pico, bloqueado por armónicos).

## Tierra (50N/51N), neutro de T1 con NGR de 200 A (12,0 Ω, 10 s)
| Relé | Medición | Pickup | Retardo | Dispara |
|---|---|---|---|---|
| R5 a R8, R9 | Residual de los TC de fase | 20 A (10 % del NGR) | Tiempo definido 0,10 s | Su interruptor |
| R2 etapa 1 | TC 100/5 en el neutro de T1 | 40 A (20 % del NGR) / 2,0 A sec. | Tiempo definido 0,50 s | Q7 (llegada 4,16 kV) |
| R2 etapa 2 | Mismo TC | 40 A | Tiempo definido 1,0 s | Q1 (23 kV), respaldo |
El NGR soporta 200 A por 10 s; el despeje más lento (1,0 s) queda muy por debajo.
Nota: el lado de 480 V (T2 Dyn1, sólido) tiene su propia protección de tierra en el principal del CCM (GFPU 1200 A, 0,2 s [S]); no coordina con 4,16 kV porque el delta de T2 la aísla.

## Tensión (R4, 27/59), TP1 4160/120 V
- 27: 80 % (96 V sec.), 2,0 s. Con el arranque más severo permitido (secuencial, B1 85,2 %) no opera.
- 59-1: 110 % (132 V), 2,0 s. 59-2: 120 % (144 V), 0,10 s.

## Pendiente para ETAP (sesión 3 del hilo manual)
Cargar estos valores, armar las vistas TCC por zona y exportar: TCC_zona_T1.pdf, TCC_zona_motores.pdf, TCC_zona_T2.pdf, TCC_tierra.pdf. Luego correr Arc Flash sin Fixed FCT: ETAP_AF_coordinado.pdf.
Referencia para comparar: entregables/semana7_9/python/TCC_fases_python.png.

## Modo mantenimiento (mitigación de arco, agregado 10/12/2026)
El arco en el compartimiento de llegada del CCM (lado de línea del principal) solo lo despeja R9: 1,55 s y 81,2 cal/cm² según ETAP (> 40). Por eso se agregan grupos de ajuste de mantenimiento, que se activan con un selector solo durante trabajos:
| Relé | Ajuste en modo mantenimiento | Efecto |
|---|---|---|
| R9 | 50 en 1500 A primario (25,0 A sec.), instantáneo | Llegada del CCM: 81,2 → 7,9 cal/cm² |
| R1 | 50 en 1000 A primario en 23 kV (16,7 A sec.), instantáneo | B1: 7,2 → 2,0 cal/cm² |
| Principal del CCM | Instantáneo ON a 5 × LTPU | B2: 20,8 → 3,0 cal/cm² |
Condición: no energizar T2 ni T1 con el modo mantenimiento activo (el inrush supera esos ajustes). En ETAP se cargan como un segundo grupo de ajustes (Setting Group 2) para la corrida ETAP_AF_mantenimiento.
