"""Estimación de armónicos (IEEE 519-2022) con VFD de 6 pulsos en MT-01 y MT-02 (semana 11, opcional).
Modelo de barra única en B1: fuente (red + T1) como inductancia, banco CAP1 en paralelo, VFD como fuentes de corriente.
Supuestos [S]: espectro típico de 6 pulsos con reactor de línea del 3 %; resistencia de la red ignorada (conservador en la resonancia, salvo amortiguamiento de cargas: R de cargas lineales en paralelo).
"""
import math, cmath
V = 4.16e3; f = 60
Isc_B1 = 10.40e3                        # ANSI sin motores (aporte por T1)
Ssc = math.sqrt(3)*V*Isc_B1             # VA
Xs = V**2/Ssc                           # Ω a 60 Hz
Qc = 1.2e6; Xc = V**2/Qc                # Ω a 60 Hz
P_lin = 2*336.8e3 + 589e3               # cargas lineales restantes (MT-03/04 y CCM), amortiguamiento [S]
R_load = V**2/P_lin
P_vfd = 1500e3*0.85/0.96                # por accionamiento
I1 = P_vfd/(math.sqrt(3)*V*0.95)        # corriente fundamental por VFD (FP de desplazamiento ≈ 0,95 [S])
spec = {5: .32, 7: .11, 11: .06, 13: .04, 17: .03, 19: .02, 23: .015, 25: .012}  # [S]
def run(cap, tuned_h=None):
    Vh = {}; Ih_tot = {}
    for h, pu in spec.items():
        Ih = 2*I1*pu                    # 2 VFD en fase (conservador)
        Zs = 1j*h*Xs; Zr = R_load
        Y = 1/Zs + 1/Zr
        if cap:
            Zc = -1j*Xc/h
            if tuned_h:                 # banco desintonizado: reactor en serie que sintoniza a tuned_h
                Zc = 1j*h*Xc/tuned_h**2 - 1j*Xc/h
            Y += 1/Zc
        Vh[h] = abs(Ih/Y)/(V/math.sqrt(3))*100
        Ih_tot[h] = Ih
    thd = math.sqrt(sum(v**2 for v in Vh.values()))
    return thd, Vh
IL = 4.6e6/(math.sqrt(3)*23e3)          # demanda máxima en el PCC (23 kV) [S]
Isc_pcc = 250e6/(math.sqrt(3)*23e3)
TDD = math.sqrt(sum((2*I1*pu*4.16/23)**2 for pu in spec.values()))/IL*100
if __name__ == '__main__':
    print(f'Ssc en B1 = {Ssc/1e6:.1f} MVA; armónica de resonancia con CAP1: h = {math.sqrt(Ssc/Qc):.2f}')
    for lab, cap, th in (('Sin banco', False, None), ('Con banco 1,2 Mvar', True, None), ('Banco desintonizado a 4,7', True, 4.7)):
        thd, Vh = run(cap, th)
        print(f'{lab}: THDv = {thd:.2f} %; individuales: ' + ', '.join(f'h{h} {v:.2f} %' for h, v in Vh.items()))
    print(f'PCC 23 kV: Isc/IL = {Isc_pcc/IL:.0f}; TDD estimada = {TDD:.1f} % (límite IEEE 519 para 50 < Isc/IL < 100: 12 %)')
    # Alternativa: VFD de 18 pulsos (espectro típico [S])
    spec.clear(); spec.update({5: .02, 7: .015, 11: .01, 13: .01, 17: .04, 19: .03, 23: .005, 25: .005})
    thd, _ = run(True, 4.7)
    TDD18 = math.sqrt(sum((2*I1*pu*4.16/23)**2 for pu in spec.values()))/IL*100
    print(f'VFD de 18 pulsos + banco desintonizado: THDv = {thd:.2f} %, TDD en el PCC = {TDD18:.1f} %')
