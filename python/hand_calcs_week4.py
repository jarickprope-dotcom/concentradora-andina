"""Semana 4: arranque de motores MT-01/MT-02, valores de referencia a mano (método de impedancias, IEEE 399).
Datos tomados de calculos_semana3.xlsx, hoja Arranque_MT01 (auditada). Referencia para comparar con ETAP Motor Starting."""
import cmath, math
V = 4160.0; Vf = V/math.sqrt(3); Vpre = 0.9803
Zs = complex(0.0068878862395592 + 0.0123879366902639, 0.068878862395592 + 0.161043176973431)  # red + T1 (ohm)
In = 246.424223013765; LRC = 6.5; pf_lr = 0.25
Zlr = V/(math.sqrt(3)*LRC*In); Zm = Zlr*complex(pf_lr, math.sin(math.acos(pf_lr)))
r_km = 0.038329506/0.180; x_km = 0.0225369565423869/0.180   # 4/0 AWG 5 kV, ohm/km (de C-02, 180 m)
def cable(L): return complex(r_km*L/1000, x_km*L/1000)
def dol(branches):
    """branches: list of cable lengths for motors starting at the same time (DOL)."""
    Zb = [cable(L)+Zm for L in branches]
    Ypar = sum(1/z for z in Zb); Zeq = 1/Ypar
    E = Vpre*Vf
    Itot = E/(Zs+Zeq); Vb1 = Itot*Zeq
    out = {'B1_pu': abs(Vb1)/Vf, 'I_total_A': abs(Itot)}
    for i,(L,z) in enumerate(zip(branches,Zb)):
        Ii = Vb1/z; out[f'Vt{i+1}_pu'] = abs(Ii*Zm)/Vf; out[f'I{i+1}_A'] = abs(Ii)
    return out
def soft(k, pf=0.30):
    """Arrancador suave con límite de corriente k·In. Caída en B1 = I·Zs (tensión en bornes la fija el arrancador)."""
    I = k*In*cmath.exp(-1j*math.acos(pf)); E = Vpre*Vf
    Vb1 = E - I*Zs
    return {'B1_pu': abs(Vb1)/Vf, 'I_A': k*In}
res = {
 'MT-01 DOL (180 m)': dol([180]),
 'MT-02 DOL (160 m)': dol([160]),
 'MT-01 + MT-02 DOL simultáneo': dol([180,160]),
 'Soft starter 3,0·In': soft(3.0),
 'Soft starter 3,5·In': soft(3.5),
 'Soft starter 4,0·In': soft(4.0),
 'VFD 1,5·In, FP 0,95': soft(1.5, 0.95),
}
if __name__ == '__main__':
    for k,v in res.items():
        print(k, {a: round(b,4) for a,b in v.items()})
