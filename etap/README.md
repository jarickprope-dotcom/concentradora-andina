# ETAP 19.0.1: resultados del modelo CA_Concentradora

Todos los resultados están auditados contra cálculos independientes (Excel, Python o pandapower). Ver `estudios/` y el reporte `reports/CA-RPT-001_Rev2_ES.pdf`.

| Carpeta | Estudio | Resultado clave |
|---|---|---|
| `01_flujo_carga/` | Flujo de carga con y sin banco de 1,2 Mvar | B1 98,03 / 96,41 %, B2 96,64 / 95,00 %, T1 54,8 / 61,3 % |
| `02_cortocircuito/` | Cortocircuito IEC 60909 y ANSI C37 | IEC con motores: B1 16,43 kA, B2 37,82 kA. ANSI primer ciclo: B1 14,71 kA, B2 33,98 kA |
| `03_arranque_motores/` | Arranque estático: directo MT-01, MT-02, simultáneo, arrancador suave | B1 85,2 % (directo), 76,2 % (simultáneo), 91,4 % (suave) |
| `04_arco_electrico/` | IEEE 1584-2018: tiempo fijo, modo mantenimiento y relés coordinados (Rev B) | B1 7,2 cal/cm², B2 21,4 cal/cm², llegada del CCM 81,2 cal/cm² |
| `05_protecciones/` | Modelo de protecciones y curvas TCC por zona (Star) | 10 relés coordinados, márgenes ≥ 0,3 s |

`ETAP_AF_coordinado.pdf` corresponde a los ajustes Rev A (B1 11,4 cal/cm²) y se conserva como evidencia de la corrección; el válido es `ETAP_AF_coordinado_RevB.pdf`. Lo mismo con `TCC_zona_T1.pdf` frente a `TCC_zona_T1_RevB.pdf`.
