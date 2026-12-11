# Estudio breve de armónicos (IEEE 519-2022), semana 11 (opcional)

Proyecto académico. Estimación a mano con el script python/armonicos_ieee519.py. Se confirma con ETAP Harmonic Analysis si se corre la sesión 5 del hilo manual.

**Caso.** Se aplica la recomendación de la semana 4: MT-01 y MT-02 con variador de frecuencia. Cada VFD de 6 pulsos (reactor del 3 %) inyecta ≈ 32 % de 5.ª y 11 % de 7.ª armónica [S]. El banco CAP1 de 1,2 Mvar está en B1, y la potencia de cortocircuito en B1 es de 74,9 MVA.

| Caso | THDv en B1 | Peor armónica individual | TDD en el PCC (23 kV) |
|---|---|---|---|
| VFD de 6 pulsos, sin banco | 7,8 % | h5 6,0 % | 21,2 % |
| VFD de 6 pulsos, con banco de 1,2 Mvar | **15,6 %** | **h7 11,7 % (resonancia)** | 21,2 % |
| VFD de 6 pulsos, banco desintonizado a 4,7 | 3,8 % | h7 1,7 % | 21,2 % |
| **VFD de 18 pulsos, banco desintonizado a 4,7** | **2,4 %** | < 2 % | **3,5 %** |
| Límites IEEE 519-2022 (1 a 69 kV; Isc/IL = 54) | ≤ 5 % | ≤ 3 % | ≤ 12 % |

**Hallazgos**
1. El banco de 1,2 Mvar resuena con la red en h = √(74,9 / 1,2) = 7,9, muy cerca de la 7.ª armónica. Con VFD de 6 pulsos, la tensión armónica se dispara a 15,6 %. **No se debe instalar el banco sin reactor de desintonía** (tipo 7 % → sintonía en 4,7, o 189 Hz).
2. Los VFD de 6 pulsos no cumplen la TDD en el punto de conexión (21 % frente a 12 %). Se recomiendan VFD de 18 pulsos (con transformador desfasador) o de frente activo (AFE).
3. Con VFD de 18 pulsos y banco desintonizado se cumple todo: THDv 2,4 % y TDD 3,5 %.

**Supuestos [S].** Espectros típicos (no de un fabricante); los dos VFD en fase (conservador); resistencia de la red despreciada; cargas lineales como amortiguamiento resistivo. El reactor de desintonía baja la potencia reactiva efectiva del banco; hay que verificar el FP con ETAP.
