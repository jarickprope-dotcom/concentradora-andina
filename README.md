# Concentradora Andina: estudio del sistema eléctrico de una planta minera

> **Proyecto académico de portafolio con metodología profesional. La planta y todos sus datos son supuestos (planta ficticia).** No es un diseño para construcción.
> Autor: estudiante de Ingeniería Eléctrica.

**English summary.** Complete power system study of a fictional 23/4.16/0.48 kV mining concentrator: single-line diagram (AutoCAD), load demand, load flow, short circuit (IEC 60909 and ANSI C37), cable sizing to the Peruvian code (CNE-U), motor starting, arc flash (IEEE 1584-2018), NFPA 70E safety and LOTO, protection coordination of 10 relays, substation grounding grid (IEEE 80) and harmonics (IEEE 519). Every ETAP 19 result was audited against independent hand calculations, Python scripts or pandapower (differences ≤ 1.5 %). Reports and notes are in Spanish.

## Sistema
**Red 23 kV → T1 7,5 MVA → barra B1 de 4,16 kV → T2 2 MVA → CCM de 480 V (B2).**

| Equipo | Datos |
|---|---|
| Red | 23 kV, 60 Hz, 250 MVA de cortocircuito, X/R = 10 |
| T1 | 23/4,16 kV, 7,5 MVA, Z = 7 %, Dyn1, neutro con NGR de 200 A |
| Motores de MT | MT-01 molino SAG 1500 kW, MT-02 molino de bolas 1500 kW, MT-03 y MT-04 bombas 400 kW |
| T2 | 4,16/0,48 kV, 2 MVA, Z = 6 %, Dyn1 |
| CCM 480 V | 14 salidas de motor + alumbrado y servicios (685 kVA) |
| Banco de condensadores | 1,2 Mvar en B1 (4 × 300 kvar) |

## Resultados principales
| Estudio | Resultado | Verificación |
|---|---|---|
| Flujo de carga (con banco) | B1 98,03 %, B2 96,64 %, T1 al 54,8 %, FP 0,957 en 23 kV | ETAP = pandapower = cálculo a mano |
| Cortocircuito IEC 60909 (con motores) | B1 16,43 kA, B2 37,82 kA → equipos de 25 kA y 50 kA | ETAP vs. pandapower (≤ 1,5 %) |
| Cortocircuito ANSI (primer ciclo) | B1 14,71 kA, B2 33,98 kA | ETAP vs. cálculo a mano (≤ 1 %) |
| Conductores y caída de tensión | Caída máxima 0,46 % en MT y 2,37 % en BT (CNE-U 050-102) | Excel auditado |
| Arranque de MT-01 | Directo: B1 85,2 %, no cumple en bornes. Arrancador suave: B1 91,4 %. Simultáneo prohibido (76,2 %) | ETAP vs. cálculo a mano |
| Arco eléctrico IEEE 1584-2018 | B1 7,2 cal/cm²; B2 21,4 cal/cm²; llegada del CCM 81,2 cal/cm² → modo mantenimiento | ETAP vs. modelo propio en Python (≤ 0,7 %) |
| Protecciones | 10 relés (50/51, 50N/51N, 87T, 27/59), 17 verificaciones, márgenes ≥ 0,3 s | ETAP Star vs. Python |
| Malla de tierra IEEE 80 | 50 × 40 m, retícula de 3,33 m, Rg 3,13 Ω, toque 1029 V < 1128 V | Script validado con el Anexo B |
| Armónicos IEEE 519 | El banco resuena en h = 7,9 → banco desintonizado y VFD de 18 pulsos | Estimación a mano |

## Estructura del repositorio
| Carpeta | Contenido |
|---|---|
| `reports/` | **Reporte final CA-RPT-001 Rev2** (PDF, Word, Markdown) e historial de revisiones |
| `cad/` | Unifilar CA-E-001, plano de malla CA-E-002, plantilla A3 y rutinas AutoLISP |
| `etap/` | Reportes y capturas de ETAP 19.0.1, por estudio |
| `excel/` | Planilla de demanda y cálculos de conductores, caída de tensión y cortocircuito |
| `python/` | Cálculos independientes: IEEE 1584, IEEE 80, IEEE 519, ajustes de relés, pandapower |
| `estudios/` | Notas técnicas: ajustes de relés, arco eléctrico, malla, armónicos, IEC 61850, pandapower |
| `safety/` | Checklist NFPA 70E, etiquetas de arco, LOTO y cumplimiento del DS 024-2016-EM |

## Cómo reproducir los cálculos
```bash
pip install pandapower matplotlib ezdxf
python python/arc_flash_ieee1584.py      # valida el modelo con el Anexo D de IEEE 1584
python python/validacion_pandapower.py   # flujo de carga y cortocircuito vs. ETAP
python python/ajustes_reles.py           # 17 verificaciones de coordinación + curva TCC
python python/malla_ieee80.py            # malla de tierra
python python/armonicos_ieee519.py       # THDv y TDD
```

## Supuestos y limitaciones
- Todos los datos de planta, longitudes de cable, tiempos de aceleración y la resistividad del suelo (300 Ω·m) son supuestos.
- El modelo de ETAP no incluye los cables de MT; la caída de los cables se suma a mano.
- El arranque se estudió en modo estático (sin modelo de par de carga).
- Armónicos estimados con espectros típicos, sin corrida de ETAP.
- Tabla 2 y Regla 050-102 del CNE-U revisadas con fuentes secundarias; el factor de agrupamiento (Tabla 5C) queda pendiente. Los artículos del DS 024-2016-EM vienen del índice de 2016 y hay que confirmarlos con el texto vigente.

## Normas
CNE-Utilización (Perú) · DS 024-2016-EM · IEC 60909 · IEEE C37.010 / C37.13 · IEEE 1584-2018 · NFPA 70E-2024 · IEC 60255-151 · IEEE 80-2013 · IEEE 519-2022 · IEC 61850.

## Software
AutoCAD 2027 (AutoLISP) · ETAP 19.0.1 · Excel · Python 3 (pandapower 3.5.6, ezdxf, matplotlib).

## Licencia
MIT (ver `LICENSE`).
