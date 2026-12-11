# Nota técnica: IEC 61850 aplicada a los relés R1 a R10 (semana 11, sin simulación)

Proyecto académico. Explica cómo se integrarían las protecciones de la Concentradora Andina en un sistema de automatización de subestación con IEC 61850.

## 1. Modelo de datos
Cada relé es un IED (dispositivo electrónico inteligente) descrito en SCL (archivos ICD/CID). Las funciones se modelan como nodos lógicos:
| Relé | Función | Nodos lógicos |
|---|---|---|
| R1, R5 a R9 | 50/51 | PIOC (instantáneo), PTOC (temporizado) |
| R2 y alimentadores | 50N/51N | PIOC, PTOC (neutro / residual) |
| R3 | 87T | PDIF, con PHAR (bloqueo por armónicos) |
| R4 | 27/59 | PTUV, PTOV |
| Todos | Disparo e interruptor | PTRC (condicionamiento del disparo), XCBR (interruptor), CSWI (mando) |
| Todos | Medidas | MMXU |

El archivo de la subestación (SCD) junta todos los IED, la red y los enlaces; lo genera la herramienta de configuración del sistema.

## 2. Servicios de comunicación
- **MMS (cliente-servidor, TCP/IP):** el SCADA de planta lee medidas, estados y eventos de cada IED y envía mandos de apertura y cierre (CSWI/XCBR) con "seleccionar antes de operar". No es crítico en tiempo.
- **GOOSE (publicador-suscriptor, capa 2 Ethernet):** mensajes rápidos entre IED (tipo 1A, < 3 ms de transferencia en la red; IEC 61850-5 pide ≤ 10 ms para disparos). Se repiten con más frecuencia tras un cambio y luego cada 1 s o más como señal de vida.
- **Sampled Values (IEC 61850-9-2):** no se usan en esta etapa (TC y TP convencionales cableados).

## 3. Aplicaciones GOOSE en el proyecto
1. **Selectividad lógica en B1 (bloqueo de barra):** cuando R5 a R9 detectan una falla en su salida, publican un GOOSE de "arranque 50". R1 (o un relé en Q7) usa un elemento 50 rápido de 0,10 s que se bloquea si recibe ese mensaje. Una falla en la barra B1 (nadie aguas abajo arranca) se despeja en ≈ 0,18 s en vez de 0,48 s. **Esto baja la energía de arco de B1 de 7,2 a ≈ 2,7 cal/cm² sin modo mantenimiento.**
2. **Disparo transferido del 87T:** R3 dispara Q1 (23 kV) y Q7 (4,16 kV) por GOOSE además del cableado.
3. **Enclavamiento de arranque secuencial (semana 4):** los relés de MT-01 y MT-02 publican "motor arrancando"; el mando de cierre del otro motor se bloquea mientras dure el arranque.
4. **Disparo del banco CAP1 por sobretensión:** R4 (59) publica GOOSE al interruptor Q8.

## 4. Red y ciberseguridad
- Red de estación en anillo redundante con PRP o HSR (IEC 62439-3) para no perder GOOSE ante la falla de un switch.
- Segmentación por VLAN y prioridad 802.1Q para GOOSE; reloj por PTP (IEC 61588) o SNTP para la estampa de tiempo de eventos.
- Seguridad según IEC 62351 e IEC 62443: cuentas por rol, registro de cambios de ajuste y sin acceso remoto directo a los IED.

## 5. Pruebas
Pruebas de aceptación en fábrica y en sitio con un equipo de inyección que publica y suscribe GOOSE, para verificar los tiempos de bloqueo de barra y del disparo transferido.
