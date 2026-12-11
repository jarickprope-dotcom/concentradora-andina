# Validación con pandapower 3.5.6 (semana 5), 10/12/2026

Script: python/validacion_pandapower.py. Es el mismo modelo que ETAP Rev2: red como Z1 (250 MVA, X/R 10), T1 y T2 con Z y X/R del modelo, motores de MT con FP y η constantes, CCM como motor equivalente y CAP1 de 1,2 Mvar.

| Magnitud | pandapower | ETAP | Diferencia |
|---|---|---|---|
| LF con banco: 23 kV / B1 / B2 | 99,36 / 98,03 / 96,64 % | 99,36 / 98,03 / 96,64 % | 0,00 |
| LF sin banco: 23 kV / B1 / B2 | 98,87 / 96,41 / 95,00 % | 98,87 / 96,41 / 95,00 % | 0,00 |
| Carga de T1 con / sin banco | 4109 / 4602 kVA | 4108 / 4601 kVA | < 0,1 % |
| SC IEC con motores B1 (I"k / ip) | 16,36 / 40,73 kA | 16,43 / 40,35 kA | −0,4 % / +0,9 % |
| SC IEC con motores B2 (I"k / ip) | 37,52 / 85,61 kA | 37,82 / 85,81 kA | −0,8 % / −0,2 % |
| SC sin motores (c = 1) B1 / B2 | 10,39 / 28,90 kA | 10,38 / 28,48 kA | +0,1 % / +1,5 % |

Veredicto: todas las diferencias están por debajo del 5 % que pide la guía (máx. 1,5 %). Las pequeñas diferencias en cortocircuito vienen del modelo de motores (pandapower usa LRC y R/X por motor; ETAP usa X"d por tipo) y de la forma de aplicar el factor K_T en el caso c = 1.
