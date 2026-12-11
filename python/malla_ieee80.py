"""Malla de puesta a tierra de la subestación 23/4,16 kV según IEEE Std 80-2013 (semana 10).
Supuestos marcados [S]. Ecuaciones: 27 (Cs), 32/33 (tensiones admisibles 50 kg), 52 (Rg Sverak),
85-94 (Em, Km, Ki, Kii, Kh), 92-99 (Es, Ks), 37 (conductor), Df ec. 79.
"""
import math, json

# Datos
rho = 300.0      # resistividad del suelo, Ω·m (perfil uniforme) [S]
rho_s = 5000.0   # piedra chancada (grava) húmeda, Ω·m [S]
hs = 0.15        # espesor de grava, m [S]
ts = 0.50        # duración de la falla para el cuerpo, s (despeje de respaldo) [S]
tc = 1.0         # duración para dimensionar el conductor, s [S]
If_3I0 = 6276.0  # falla monofásica a tierra en 23 kV = falla trifásica de la red (X0 ≈ X1) [S]
Sf = 0.60        # factor de división de corriente (cables de guarda y neutros de la red) [S]
XR = 10.0        # X/R de la red en 23 kV (modelo ETAP)
L1, L2 = 50.0, 40.0  # dimensiones de la malla, m [S]
h = 0.6          # profundidad de enterramiento, m
d_cond = 0.01341 # diámetro 4/0 AWG Cu (107 mm²), m
nrods, Lr = 20, 6.0  # jabalinas de 6 m en el perímetro y esquinas, longitud m

def calc(D):
    nx = int(round(L1/D)) + 1; ny = int(round(L2/D)) + 1
    Lc = nx*L2 + ny*L1; LR = nrods*Lr; LT = Lc + LR; A = L1*L2; Lp = 2*(L1+L2)
    # Corriente de malla
    Ta = XR/(2*math.pi*60); Df = math.sqrt(1 + Ta/ts*(1 - math.exp(-2*ts/Ta)))
    IG = Df*Sf*If_3I0
    # Resistencia (Sverak, ec. 52)
    Rg = rho*(1/LT + 1/math.sqrt(20*A)*(1 + 1/(1 + h*math.sqrt(20/A))))
    GPR = IG*Rg
    # Tensiones admisibles (50 kg)
    Cs = 1 - 0.09*(1 - rho/rho_s)/(2*hs + 0.09)
    Et_adm = (1000 + 1.5*Cs*rho_s)*0.116/math.sqrt(ts)
    Es_adm = (1000 + 6.0*Cs*rho_s)*0.116/math.sqrt(ts)
    # Tensión de malla (Em)
    na = 2*Lc/Lp; nb = math.sqrt(Lp/(4*math.sqrt(A))); n = na*nb
    Kii = 1.0 if nrods > 0 else 1/(2*n)**(2/n)  # 1,0 con jabalinas en el perímetro (ec. 87)
    Kh = math.sqrt(1 + h/1.0)
    Km = 1/(2*math.pi)*(math.log(D**2/(16*h*d_cond) + (D + 2*h)**2/(8*D*d_cond) - h/(4*d_cond)) + Kii/Kh*math.log(8/(math.pi*(2*n - 1))))
    Ki = 0.644 + 0.148*n
    LM = Lc + (1.55 + 1.22*(Lr/math.sqrt(L1**2 + L2**2)))*LR
    Em = rho*Km*Ki*IG/LM
    # Tensión de paso (Es)
    Ks = 1/math.pi*(1/(2*h) + 1/(D + h) + 1/D*(1 - 0.5**(n - 2)))
    LS = 0.75*Lc + 0.85*LR
    Es = rho*Ks*Ki*IG/LS
    return dict(D=D, nx=nx, ny=ny, Lc=Lc, LT=LT, A=A, Df=Df, IG=IG, Rg=Rg, GPR=GPR, Cs=Cs,
                Et_adm=Et_adm, Es_adm=Es_adm, n=n, Km=Km, Ki=Ki, Em=Em, Ks=Ks, Es=Es,
                ok_GPR=GPR <= Et_adm, ok_Em=Em <= Et_adm, ok_Es=Es <= Es_adm)

# Conductor (IEEE 80 ec. 37, Cu estirado en frío, Tm 1084 °C ... tabla 2: Kf = 7,06)
A_kcmil = If_3I0/1000*7.06*math.sqrt(tc)
if __name__ == '__main__':
    print(f'Sección mínima del conductor: {A_kcmil:.1f} kcmil ({A_kcmil*0.5067:.1f} mm²) -> se usa 4/0 AWG (211,6 kcmil, 107 mm²) por resistencia mecánica')
    for D in (5.0, 4.0, 3.33):
        r = calc(D)
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, ensure_ascii=False))
