# Memoria de cálculo: malla de puesta a tierra, subestación 23/4,16 kV (IEEE Std 80-2013)

Proyecto académico con datos supuestos. Script: python/malla_ieee80.py. Plano: cad/CA-E-002_Malla.dxf.

## Datos y supuestos
| Dato | Valor | Fuente |
|---|---|---|
| Resistividad del suelo | 300 Ω·m, uniforme | [S] Debe medirse con el método de Wenner |
| Capa superficial | Piedra chancada húmeda 5000 Ω·m, 0,15 m | [S] |
| Falla a tierra en 23 kV (3I0) | 6,28 kA (igual a la trifásica de la red, X0 ≈ X1) | [S] Red de 250 MVA (modelo ETAP) |
| Factor de división Sf | 0,60 | [S] Cables de guarda de la línea de 23 kV |
| Factor de decremento Df | 1,026 (X/R 10, 0,5 s) | IEEE 80 ec. 79 |
| Corriente de malla IG | 3,86 kA | Df × Sf × 3I0 |
| Duración para el cuerpo | 0,5 s (despeje de respaldo) | [S] |
| Persona | 50 kg | Criterio conservador |
Las fallas a tierra en 4,16 kV no se usan: el NGR las limita a 200 A y vuelven por el neutro de T1, no por el suelo. T1 es Dyn1: el delta de 23 kV no aporta corriente de secuencia cero.

## Conductor
Sección mínima (ec. 37, Cu estirado en frío, Kf 7,06, 1 s): 44,3 kcmil (22,5 mm²). Se usa 4/0 AWG (107 mm²) por resistencia mecánica.

## Diseño
Malla de 50 × 40 m, retícula de 16 × 13 conductores (3,33 m), profundidad 0,6 m, 1290 m de conductor y 20 jabalinas de 6 m en el perímetro.

## Resultados
| Magnitud | Valor | Límite | Resultado |
|---|---|---|---|
| Resistencia de malla Rg (Sverak) | 3,13 Ω | — | — |
| GPR | 12,1 kV | > E toque adm.: hay que verificar Em y Es | — |
| Tensión de malla Em | 1029 V | E toque adm. 1128 V | Cumple (margen 9 %) |
| Tensión de paso Es | 1327 V | E paso adm. 4018 V | Cumple |

## Iteración
| Espaciamiento | Em | Es | Resultado |
|---|---|---|---|
| 5,0 m | 1415 V | 1227 V | No cumple toque |
| 4,0 m | 1203 V | 1278 V | No cumple toque |
| 3,33 m | 1029 V | 1327 V | Cumple |

## Observaciones
- El margen de toque es de solo 9 % y depende de dos supuestos: la resistividad (300 Ω·m) y Sf (0,6). Si la medición da más de 330 Ω·m, hay que achicar la retícula o agregar jabalinas.
- Con un GPR de 12,1 kV hay que tratar los potenciales transferidos: aislar las comunicaciones con transformadores de aislamiento y conectar el cerco a la malla (a 1 m del borde).
- Pendiente: verificar el toque en el exterior del cerco y en las puertas, y medir la resistencia de la malla después de construida.

## Validación del script
Con el ejemplo 1 del Anexo B de IEEE 80-2013 (malla de 70 × 70 m sin jabalinas, 400 Ω·m, IG 1908 A, D = 7 m), el script da Rg = 2,78 Ω, Km = 0,89, Ki = 2,272 y Em = 1001,6 V. Coinciden con los valores publicados (2,78 Ω y ≈ 1002 V). La tensión de paso sigue las ecuaciones 92 a 94 del estándar.
