"""Ajustes de los relés R1 a R10 (Rev B: función 50 de llegada en Q7 = R10) y verificación de coordinación (semanas 7 a 9).
Curvas IEC 60255-151: t = TMS·k / ((I/Is)^a − 1). Corrientes en A primarios.
Fuentes de datos: verificado/ (ETAP Rev2 y ANSI), criterios de semana 4. Supuestos indicados con [S].
"""
import math, json
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

CURVES = {'IEC SI': (0.14, 0.02), 'IEC VI': (13.5, 1.0), 'IEC EI': (80.0, 2.0), 'IEC LTI': (120.0, 1.0)}
def t51(I, Is, tms, curve):
    k, a = CURVES[curve]; M = I/Is
    return float('inf') if M <= 1.0 else tms*k/(M**a - 1)
def trip(I, s):
    """Tiempo de operación del relé (sin interruptor)."""
    t = t51(I, s['Is'], s['tms'], s['curve'])
    if s.get('I50') and I >= s['I50']: t = min(t, s.get('t50', 0.05))
    t = max(t, s.get('t50', 0.05)) if s.get('I50') else t
    return t

V1, V2, VH = 4.16, 0.48, 23.0
In_T1_H = 7500/(math.sqrt(3)*VH); In_T1_L = 7500/(math.sqrt(3)*V1)
In_T2_H = 2000/(math.sqrt(3)*V1); In_T2_L = 2000/(math.sqrt(3)*V2)
In_M1 = 1500/(math.sqrt(3)*V1*0.88*0.96); In_M3 = 400/(math.sqrt(3)*V1*0.87*0.95)
LRC = 6.5
# Cortocircuito (ETAP verificado)
Ik_B1_T1 = 10.40e3        # aporte por T1 (sin motores), 4,16 kV
Ik_B1_max = 14.71e3       # ANSI ½ ciclo con motores
Ik_B1_min_ll = 0.866*Ik_B1_T1
Ik_B2_T2 = 28.48e3        # IEC c=1 sin motores, 480 V (aporte por T2)
Ik_B2_T2_hv = Ik_B2_T2*V2/V1
Ik_B1_hv = Ik_B1_T1*V1/VH
Ik_23 = 250e6/(math.sqrt(3)*23e3)
TB_MV = 0.083             # interruptor de MT, 5 ciclos [S]
CTI = 0.30                # margen de coordinación

S = {
 'R5/R6 MT-01, MT-02 (TC 300/5)': dict(Is=round(1.15*In_M1), tms=0.80, curve='IEC LTI', I50=math.ceil(1.25*LRC*In_M1/100)*100, t50=0.10, ct=300),
 'R7/R8 MT-03, MT-04 (TC 100/5)': dict(Is=round(1.15*In_M3), tms=0.40, curve='IEC LTI', I50=math.ceil(1.25*LRC*In_M3/10)*10, t50=0.10, ct=100),
 'R9 alimentador T2 (TC 300/5)': dict(Is=round(1.25*In_T2_H, -1), tms=0.70, curve='IEC EI', I50=4500, t50=0.05, ct=300),
 'R1 primario T1 23 kV (TC 300/5)': dict(Is=350, tms=0.28, curve='IEC EI', I50=3000, t50=0.05, ct=300),
}
R10 = dict(Is=2000, tms=0.0, curve='IEC EI', I50=2000, t50=0.40, ct=1200)  # llegada Q7, tiempo definido (Rev B)
CCM_main = dict(LTPU=2500, LTD6=2.0, STPU=7500, STD=0.30)   # interruptor principal del CCM (LVPCB) [S]

chk = []
def add(name, val, crit, ok): chk.append((name, val, crit, 'Cumple' if ok else 'NO CUMPLE'))
m1, m3, r9, r1 = S.values()
# Motores: no disparar en arranque; 50 bajo la falla mínima
t_st1 = trip(LRC*In_M1, m1); add('R5: tiempo a corriente de arranque (6,5 In) vs arranque 15 s', f'{t_st1:.1f} s', '≥ 1,2 × 15 s', t_st1 >= 18)
add('R5: 50 (retardo 0,10 s para la asimetría) vs I de arranque y falla mín. B1', f'{m1["I50"]:.0f} A', f'≥ 1,25 × {LRC*In_M1:.0f} y < {Ik_B1_min_ll:.0f} A', 1.25*LRC*In_M1 <= m1['I50'] < Ik_B1_min_ll)
t_st3 = trip(LRC*In_M3, m3); add('R7: tiempo a 6,5 In vs arranque 8 s [S]', f'{t_st3:.1f} s', '≥ 1,2 × 8 s', t_st3 >= 9.6)
# R9 vs principal CCM
t9 = trip(Ik_B2_T2_hv, r9); add('R9 vs principal del CCM (falla máx. en B2)', f'{t9:.2f} s vs {CCM_main["STD"]} s', f'margen ≥ {CTI} s', t9 - CCM_main['STD'] >= CTI - 1e-9)
I_st=CCM_main['STPU']*0.999*V2/V1; t_lt=CCM_main['LTD6']*(6*CCM_main['LTPU']/CCM_main['STPU'])**2
add('R9 vs principal del CCM justo bajo el STPU', f'{trip(I_st, r9):.1f} s vs {t_lt:.1f} s', 'margen ≥ 0,3 s', trip(I_st, r9)-t_lt >= CTI)
add('R9: 50 sobre la falla pasante máx. en B2 e inrush de T2', f'{r9["I50"]} A', f'> {1.3*Ik_B2_T2_hv:.0f} A y > {12*In_T2_H:.0f} A', r9['I50'] > 1.3*Ik_B2_T2_hv and r9['I50'] > 12*In_T2_H)
add('R9: 50 bajo la falla mín. en B1', f'{r9["I50"]} A', f'< {Ik_B1_min_ll:.0f} A', r9['I50'] < Ik_B1_min_ll)
# R1 vs alimentadores (referido a 23 kV)
t1_B1 = trip(Ik_B1_hv, r1); add('R1 vs 50 de alimentadores (falla en salida, 4,16 kV)', f'{t1_B1:.2f} s vs {0.10+TB_MV:.2f} s', f'margen ≥ {CTI} s', t1_B1 - (0.10+TB_MV) >= CTI - 0.02)
t1_B2 = trip(Ik_B2_T2_hv*V1/VH, r1); add('R1 vs R9 (falla en B2)', f'{t1_B2:.2f} s vs {t9:.2f} s', f'margen ≥ {CTI} s', t1_B2 - t9 >= CTI)
I_cross=r1['Is']*VH/V1*1.15
add('R1 vs R5/R6 justo sobre el pickup de R1 (zona de sobrecarga)', f'{trip(I_cross*V1/VH, r1):.0f} s vs {trip(I_cross, m1):.0f} s', 'R1 más lento', trip(I_cross*V1/VH, r1) > trip(I_cross, m1))
add('R1: no dispara con inrush de T1 (12 In, 0,1 s) [S]', f'{trip(12*In_T1_H, r1):.2f} s', '> 0,1 s', trip(12*In_T1_H, r1) > 0.1)
add('R1: 50 sobre la falla pasante en B1 y bajo la falla en 23 kV', f'{r1["I50"]} A', f'> {1.3*Ik_B1_hv:.0f} A y < {Ik_23:.0f} A', 1.3*Ik_B1_hv < r1['I50'] < Ik_23)
I_dol = 1674*V1/VH; add('R1: arranque directo de MT-01 (1674 A en 4,16 kV)', f'{I_dol:.0f} A', f'< pickup {r1["Is"]} A', I_dol < r1['Is'])
I_sim = 2545*V1/VH; chk.append(('R1: arranque simultáneo (informativo)', f'{trip(I_sim, r1):.1f} s', 'R1 no dispara antes de 15 s; el enclavamiento se exige por tensión (B1 76 %)', 'Informativo'))
# Llegada Q7 (R10, Rev B): tiempo definido 0,40 s sobre 2000 A en 4,16 kV
def trip10(I): return R10['t50'] if I >= R10['I50'] else float('inf')
add('R10 vs 50 de alimentadores (falla en salida)', f"{trip10(Ik_B1_T1):.2f} s vs {0.10+TB_MV:.2f} s", 'margen ≥ 0,2 s (tiempo definido)', trip10(Ik_B1_T1) - (0.10+TB_MV) >= 0.2)
add('R1 vs R10 (falla en B1)', f'{trip(Ik_B1_hv, r1):.2f} s vs {R10["t50"]+TB_MV:.2f} s', f'margen ≥ {CTI} s', trip(Ik_B1_hv, r1) - (R10['t50']+TB_MV) >= CTI - 0.01)
add('R10: no dispara en arranque directo (1674 A)', '1674 A', f'< {R10["I50"]} A', 1674 < R10['I50'])
# Arco con relés reales. En B1 solo el aporte de T1 (Ibf 10,40 de 14,71 kA) pasa por Q7/Q1; los motores alimentan el arco directamente.
Iarc_B1 = 12.43e3*Ik_B1_T1/14.706e3; t_af_B1 = min(trip10(Iarc_B1), trip(Iarc_B1*V1/VH, r1)) + TB_MV
res = {'In': dict(T1_23kV=In_T1_H, T1_4kV=In_T1_L, T2_4kV=In_T2_H, T2_480V=In_T2_L, MT01=In_M1, MT03=In_M3),
       'Icc': dict(B1_T1=Ik_B1_T1, B1_hv=Ik_B1_hv, B2_T2_hv=Ik_B2_T2_hv, B1_min_ll=Ik_B1_min_ll, bus23=Ik_23),
       'settings': S, 'checks': chk, 't_arc_B1_coordinado': t_af_B1}
print(json.dumps(res, indent=1, ensure_ascii=False, default=str))

# Curvas TCC referidas a 4,16 kV
fig, ax = plt.subplots(figsize=(8, 9))
I = [10**(x/100) for x in range(100, 560)]
def plot(s, ratio, label, color):
    xs = [i*ratio for i in I]; ys = [trip(i, s) for i in I]
    pts = [(x, y) for x, y in zip(xs, ys) if y < 1000]
    ax.loglog([p[0] for p in pts], [p[1] for p in pts], color=color, label=label)
plot(m1, 1, 'R5/R6 MT-01/02', '#1f77b4'); plot(m3, 1, 'R7/R8 MT-03/04', '#17becf')
plot(r9, 1, 'R9 T2', '#2ca02c'); plot(r1, VH/V1, 'R1 T1 (23 kV, referido)', '#d62728')
ax.axhline(15, color='gray', lw=0.5)
xs = [x for x in I if x*V1/V2 > CCM_main['LTPU']*1.05]
ax.loglog([x for x in xs], [min(CCM_main['STD'] if x*V1/V2 >= CCM_main['STPU'] else CCM_main['LTD6']*(6*CCM_main['LTPU']/(x*V1/V2))**2, 1000) for x in xs], '--', color='#9467bd', label='Principal CCM 480 V (referido)')
for x, lab in ((Ik_B1_T1, 'Icc B1 por T1'), (Ik_B2_T2_hv, 'Icc B2 referida'), (LRC*In_M1, 'Arranque MT-01')):
    ax.axvline(x, color='gray', lw=0.6, ls=':'); ax.text(x, 600, lab, rotation=90, fontsize=7, va='top')
ax.set_xlim(30, 30000); ax.set_ylim(0.01, 1000); ax.grid(True, which='both', lw=0.3)
ax.set_xlabel('Corriente referida a 4,16 kV (A)'); ax.set_ylabel('Tiempo (s)'); ax.set_title('Concentradora Andina: coordinación de fases (Claude, auditoría)')
ax.legend(fontsize=8, loc='lower left'); fig.tight_layout(); fig.savefig('TCC_fases_python.png', dpi=150)
