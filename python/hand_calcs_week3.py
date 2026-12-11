"""Concentradora Andina - week 3 hand calculations (reference values).

Academic project with assumed data. Reproduces the reference numbers used in
excel/calculos_semana3.xlsx:
  1) IEC 60909 check of the ETAP short-circuit results (K_T factors).
  2) Exact load flow of the radial system (fixed-point iteration), with and
     without the 1.2 Mvar capacitor bank at B1.
Run: python hand_calcs_week3.py   (standard library only)
"""
import math

# ---- System data (Guia Maestra A3 + ETAP week-2 model)
U1, U2 = 4.16, 0.48            # kV
SCC, XR_Q = 250.0, 10.0        # MVA, utility
S_T1, Z_T1, XR_T1 = 7.5, 0.07, 13.0   # X/R 13 assumed (ETAP typical)
S_T2, Z_T2, XR_T2 = 2.0, 0.06, 6.0    # X/R 6 assumed


def z(zmag, xr):
    r = zmag / math.sqrt(1 + xr ** 2)
    return complex(r, r * xr)


def iec_check():
    zq = z(U1 ** 2 / SCC, XR_Q)
    zt1 = z(Z_T1 * U1 ** 2 / S_T1, XR_T1)
    zt2 = z(Z_T2 * U2 ** 2 / S_T2, XR_T2)
    x1 = Z_T1 * XR_T1 / math.sqrt(1 + XR_T1 ** 2)
    x2 = Z_T2 * XR_T2 / math.sqrt(1 + XR_T2 ** 2)
    kt1 = 0.95 * 1.10 / (1 + 0.6 * x1)   # cmax of 4.16 kV side
    kt2 = 0.95 * 1.05 / (1 + 0.6 * x2)   # cmax of 480 V side
    r = (U2 / U1) ** 2
    ik_b1 = U1 / (math.sqrt(3) * abs(zq + kt1 * zt1))
    ik_b2 = U2 / (math.sqrt(3) * abs((zq + kt1 * zt1) * r + kt2 * zt2))
    ik_b2_nokt = U2 / (math.sqrt(3) * abs((zq + zt1) * r + zt2))
    ir = 2 * 1500 / (math.sqrt(3) * U1 * 0.96 * 0.88) + 2 * 400 / (math.sqrt(3) * U1 * 0.95 * 0.87)
    print(f"K_T1 = {kt1:.4f}   K_T2 = {kt2:.4f}")
    print(f"IEC c=1, no motors: B1 = {ik_b1:.3f} kA (ETAP 10.39) | B2 = {ik_b2:.3f} kA (ETAP 28.48) | B2 without K_T = {ik_b2_nokt:.3f} kA (guide 27.8)")
    print(f"IEC motor contribution to B1 = 1.1 x 6.5 x {ir:.1f} A = {1.1 * 6.5 * ir / 1000:.3f} kA (ETAP 4.48)")
    print(f"T1 contribution expected with c=1.1 = {1.1 * ik_b1:.3f} kA (ETAP 11.09)")


def load_flow(cap_mvar, sb=10.0):
    zq = z(sb / SCC, XR_Q)
    zt1 = z(Z_T1 * sb / S_T1, XR_T1)
    zt2 = z(Z_T2 * sb / S_T2, XR_T2)
    s_m1 = 1500 * 0.85 / (0.96 * 0.88)
    s_m3 = 400 * 0.80 / (0.95 * 0.87)
    s_mot = 2 * complex(s_m1 * 0.88, s_m1 * math.sin(math.acos(0.88))) + \
        2 * complex(s_m3 * 0.87, s_m3 * math.sin(math.acos(0.87)))
    s_ccm = complex(685.3 * 0.86, 685.3 * math.sin(math.acos(0.86)))
    v1 = v2 = 1 + 0j
    for _ in range(100):
        i2 = (s_ccm / 1000 / sb / v2).conjugate()
        s1 = s_mot / 1000 / sb - 1j * cap_mvar / sb * abs(v1) ** 2
        i1 = (s1 / v1).conjugate() + i2
        v23 = 1.0 - zq * i1
        v1 = v23 - zt1 * i1
        v2 = v1 - zt2 * i2
    s23 = v23 * i1.conjugate()
    st1 = abs(s23) * sb * 1000
    st2 = abs(v1 * i2.conjugate()) * sb * 1000
    loss = (abs(i1) ** 2 * zt1.real + abs(i2) ** 2 * zt2.real) * sb * 1000
    print(f"cap={cap_mvar:.1f} Mvar: V23={abs(v23):.4f}  VB1={abs(v1):.4f}  VB2={abs(v2):.4f} pu | "
          f"T1 {st1:.0f} kVA ({st1 / 7500:.1%}) | T2 {st2:.0f} kVA ({st2 / 2000:.1%}) | "
          f"PF23={s23.real / abs(s23):.3f} | Cu losses {loss:.1f} kW")


if __name__ == "__main__":
    iec_check()
    load_flow(1.2)
    load_flow(0.0)
