# Semana 4: resultados de arranque de motores en ETAP (auditoría en curso)

## Caso 1: arranque directo de MT-01 (ETAP_MS_DOL_MT01.pdf, 10/12/2026, Static Motor Starting)
- Datos de ETAP: LRC 650 %, FP de rotor bloqueado 25 %, aceleración 8 s en vacío y 15 s a plena carga. Arranque en t = 1 s. Antes del arranque, MT-01 está detenido y los demás motores en servicio.
- Tensión previa en B1: 98,90 % (mayor que el 98,03 % del flujo de carga porque MT-01 está detenido).
- Durante el arranque (t = 1,0+): B1 85,17 %, B2 83,57 %, barra de 23 kV 95,47 %. Corriente T1 → B1: 1674 A. Duración 14,98 s.
- Después del arranque (t = 20 s): B1 97,40 %, B2 96,01 %.
- **Observación:** el modelo de ETAP no tiene los cables de MT (el editor de MT-01 dice "Cable Info not available"). Por eso la tensión en bornes que da ETAP es igual a la de B1 (85,2 %). Si se suma la caída de C-02 a mano (1,8 puntos), los bornes quedan en ≈ 83,4 %: **no cumple** la caída < 15 %, igual que en el cálculo a mano (83,6 %).
- Comparación con el cálculo a mano en B1: 85,4 % a mano frente a 85,2 % en ETAP (−0,2 puntos). Cumple el ±5 %. ETAP incluye las cargas en marcha.

## Caso 2: arranque directo de MT-02 (MS-DOL-MT02)
- B1 85,2 % y B2 83,6 % durante 14,98 s, igual que MT-01. Es lo esperado: los motores son idénticos y el modelo no tiene cables.

## Caso 3: arranque simultáneo de MT-01 y MT-02 (MS-DOL-SIMUL)
- B1 76,2 % (a mano 75,6 %, +0,6 puntos); B2 74,4 %; barra de 23 kV 92,8 %; bornes de MT-01 y MT-02 76,2 % (sin cable). Duración 14,98 s.
- **No cumple** B1 ≥ 80 % ni B2 ≥ 80 %. Se requiere un enclavamiento de arranque secuencial.

## Caso 4: MT-01 con arrancador suave, límite de corriente 300 % (ETAP_MS_SS_MT01.pdf)
- Arrancador: Start Dev de tipo "Current Limit", 300 % de FLA fijo desde 0 % Ws y retiro al 100 % Ws. Arranque en t = 1 s, duración 14,98 s (mismo tiempo de aceleración supuesto).
- Durante el arranque (t = 1,0+): **B1 91,43 %**, B2 89,95 %, barra de 23 kV 97,39 %, bornes de MT-01 46,2 %. Corriente T1 → B1: 1001 A (con arranque directo eran 1674 A).
- Después del arranque (t = 20 s): B1 97,40 %, B2 96,01 %, iguales al caso 1.
- Comparación con el cálculo a mano a 3×In: B1 91,1 % a mano frente a 91,4 % en ETAP (+0,3 puntos). **Cumple** la caída < 15 % en B1 y B2 ≥ 85 %. ETAP marca B2 como alerta crítica porque su ajuste para barras de BT es 90 %; no es el criterio del proyecto.
- **Limitación:** con 46,2 % de tensión, el par es ≈ 0,462² ≈ 21 % del par de rotor bloqueado. El estudio estático no verifica que el motor acelere con la carga, porque no hay modelo de par de carga. Eso queda para un estudio dinámico o para la elección final (VFD recomendado).
- Nota de modelo: en la primera corrida el arrancador se retiraba al 95 % Ws. El modelo estático mantiene la impedancia de rotor bloqueado hasta el final, así que aparecía una caída falsa a 85,2 % durante 0,72 s. Se corrigió retirándolo al 100 % Ws.
- El reporte salió con el caso de estudio "MS" y sobrescribió la salida MS-DOL-MT01 en ETAP. El PDF del caso 1 ya estaba exportado y auditado.

## Auditoría Claude (10/12/2026)
Casos 2, 3 y 4 revisados en los PDF: MT-02 (B1 85,17 %, B2 83,57 %, 1674 A), simultáneo (B1 76,19 %, B2 74,38 %, 23 kV 92,78 %, 2545 A) y arrancador suave (arriba). Todos están dentro de ±1 punto del cálculo a mano. **Aprobados.**
