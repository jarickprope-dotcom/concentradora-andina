# Scripts de Python

| Script | Qué hace | Validación |
|---|---|---|
| `hand_calcs_week3.py` | Cortocircuito IEC/ANSI y flujo de carga a mano | Contra ETAP (≤ 1 %) |
| `hand_calcs_week4.py` | Arranque de motores por el método de impedancias | Contra ETAP (≤ 1 punto) |
| `arc_flash_ieee1584.py` | Modelo IEEE 1584-2018 completo (Iarc, energía, límite de arco) | Anexo D.1 y D.2 del estándar |
| `validacion_pandapower.py` | Flujo de carga y cortocircuito IEC 60909 en pandapower | Contra ETAP (≤ 1,5 %) |
| `ajustes_reles.py` | Ajustes 50/51 de R1 a R10, 17 verificaciones de coordinación (Rev B) y curva TCC | — |
| `malla_ieee80.py` | Malla de tierra IEEE 80-2013 (Rg, Em, Es, admisibles) | Anexo B, ejemplo 1 |
| `plano_malla_dxf.py` | Genera el plano CA-E-002 de la malla en DXF | — |
| `armonicos_ieee519.py` | THDv y TDD con VFD de 6 y 18 pulsos, resonancia del banco | — |

Requisitos: `pip install pandapower matplotlib ezdxf`.
