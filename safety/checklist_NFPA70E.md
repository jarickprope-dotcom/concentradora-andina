# Checklist NFPA 70E (edición 2024): Concentradora Andina

Proyecto académico con datos supuestos. Las energías incidentes vienen de ETAP 19.0.1 (caso AF-Coord, ajustes de relés Rev B, auditado el 11/12/2026); los casos de modo mantenimiento, del modelo en Python validado con ETAP.

## 1. Límites de aproximación por choque eléctrico (Tabla 130.4(E)(a))
| Equipo | Tensión | Límite de aproximación limitada (conductor móvil / parte fija) | Límite de aproximación restringida |
|---|---|---|---|
| Patio de 23 kV | 23 kV | 3,0 m / 1,8 m | 0,78 m |
| Tablero B1 | 4,16 kV | 3,0 m / 1,5 m | 0,66 m |
| CCM B2 | 480 V | 3,0 m / 1,07 m | 0,3 m |

## 2. Arco eléctrico (IEEE 1584-2018, peor caso entre la corriente de arco completa y la reducida)
| Ubicación | Tiempo de despeje | Distancia de trabajo | Energía incidente | Límite de arco | EPP (por energía) |
|---|---|---|---|---|---|
| B1 4,16 kV, barra y salidas (R10 + Q7, coordinado) | 0,48 s | 914 mm | 7,2 cal/cm² | 2,9 m | Ropa AR ≥ 8 cal/cm² |
| B1, lado de línea de Q7 (despeja R1 + Q1) | 1,23 s | 914 mm | 18,0 cal/cm² | 5,1 m | Traje AR ≥ 25 cal/cm² |
| B1 en modo mantenimiento (50 rápido) | 0,133 s | 914 mm | 2,0 cal/cm² | 1,3 m | Ropa AR ≥ 4 cal/cm² |
| B2 480 V, barra del CCM (principal, STD 0,3 s) | 0,36 s | 457 mm | 21,4 cal/cm² | 2,8 m | Traje AR ≥ 25 cal/cm² |
| B2 en modo mantenimiento (principal instantáneo) | 0,05 s | 457 mm | 3,0 cal/cm² | 0,8 m | Ropa AR ≥ 4 cal/cm² |
| **Lado de línea del principal del CCM (despeja R9)** | 1,55 s | 457 mm | **81,2 cal/cm²** | 6,4 m | **Prohibido trabajar energizado (> 40 cal/cm²)** |
| Lado de línea del principal con R9 en modo mantenimiento | 0,133 s | 457 mm | 7,9 cal/cm² | 1,5 m | Ropa AR ≥ 8 cal/cm² |

Hallazgo principal: el compartimiento de llegada del CCM (lado de línea del interruptor principal) supera los 40 cal/cm². Mitigación obligatoria: interruptor de mantenimiento en R9 (50 a 1,5 kA instantáneo, activado solo durante el trabajo) o trabajo siempre desenergizado.

## 3. Checklist antes de cualquier trabajo en B1 o B2
| # | Punto (artículo NFPA 70E) | Sí / No |
|---|---|---|
| 1 | ¿Se puede desenergizar? Condición de trabajo eléctricamente seguro como primera opción (110.3, 120.5) | |
| 2 | Permiso de trabajo energizado firmado si no se puede desenergizar (130.2(B)) | |
| 3 | Evaluación de riesgo de choque y de arco vigentes; estudio con menos de 5 años (130.4, 130.5(G)) | |
| 4 | Etiqueta de arco visible en el equipo y coincide con este estudio (130.5(H)) | |
| 5 | Persona calificada y capacitada para la tarea y la tensión (110.6) | |
| 6 | EPP según la energía de la etiqueta: ropa AR, careta o capucha, guantes de cuero sobre guantes dieléctricos, calzado dieléctrico (130.7) | |
| 7 | Guantes dieléctricos clase 0 (480 V) o clase 1 o superior (4,16 kV) con prueba vigente (130.7(C)(7)) | |
| 8 | Herramientas aisladas y detector de tensión verificado antes y después (110.8, 120.6) | |
| 9 | Barreras y señalización del límite de arco y del límite de aproximación limitada (130.7(E)) | |
| 10 | Modo mantenimiento activado (si existe) y verificado en el relé antes de abrir puertas | |
| 11 | Procedimiento LOTO aplicado (ver LOTO_B1_B2.md) | |
| 12 | Plan de rescate y segunda persona presente en trabajos de MT | |

## 4. Etiquetas de ejemplo
Ver etiquetas_arco.md.
