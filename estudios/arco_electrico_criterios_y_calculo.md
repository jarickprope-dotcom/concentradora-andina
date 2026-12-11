# Semana 5: criterios de arco eléctrico (IEEE 1584-2018) y valores a mano (10/12/2026)

## Supuestos (preliminares; se revisan con la coordinación de las semanas 7 a 9)
| Barra | Equipo (Tabla 8 IEEE 1584) | Electrodos | Gap | Distancia de trabajo | Envolvente (alto × ancho × prof.) | Ibf (ETAP ANSI ½ ciclo) | Tiempo de despeje |
|---|---|---|---|---|---|---|---|
| B1 4,16 kV | Tablero de 5 kV | VCB | 104 mm | 914,4 mm | 914,4 × 914,4 × 914,4 mm | 14,71 kA con motores; 10,40 kA sin motores | 0,483 s (relé 51 de 0,40 s + interruptor de 5 ciclos) |
| B2 480 V | CCM de BT | VCB | 25 mm | 457,2 mm | 355,6 × 304,8 × 250 mm | 33,98 kA con motores; 27,77 kA sin motores | 0,35 s (interruptor principal con retardo corto 0,30 s + 0,05 s) |

Mitigación propuesta: modo mantenimiento (disparo instantáneo). B1: 0,05 s de relé + 0,083 s de interruptor = 0,133 s. B2: 0,05 s.
Supuesto conservador: el aporte de los motores no decae durante el arco.

## Valores a mano (python: entregables/semana5/python/arc_flash_ieee1584.py, validado con el Anexo D.1 y D.2)
| Caso | Iarc (completa / reducida) | E máx. | Límite de arco (AFB) |
|---|---|---|---|
| B1 normal (0,483 s) | 12,73 / 12,43 kA | **7,24 cal/cm²** | 2,87 m |
| B1 sin motores | 9,07 kA | 5,20 cal/cm² | 2,33 m |
| B1 modo mantenimiento (0,133 s) | 12,73 kA | **1,99 cal/cm²** | 1,26 m |
| B2 normal (0,35 s) | 24,33 / 21,33 kA | **20,79 cal/cm²** | 2,72 m |
| B2 sin motores | 20,65 kA | 17,38 cal/cm² | 2,44 m |
| B2 modo mantenimiento (0,05 s) | 24,33 kA | **2,97 cal/cm²** | 0,81 m |

Factor de envolvente: B1 CF = 1,240 (EES 34,7 in), B2 CF = 1,000 (EES 20 in, típica).
Categoría EPP según NFPA 70E (con la energía calculada): B1 normal ≥ 8 cal/cm² (EPP de 8 cal); B2 normal ≥ 25 cal/cm² (categoría 3 / 25 cal); con modo mantenimiento, ambas bajan a 8 cal/cm².
Criterio de auditoría para ETAP: Iarc y E dentro de ±5 % si ETAP usa el mismo Ibf, gap, distancia, envolvente y tiempo.
