"""IEEE 1584-2018: corriente de arco y energía incidente (cálculo a mano, semana 5).

Coeficientes de las Tablas 1 a 7 del estándar, transcritos del crate MIT `arcflash` 0.1.1
(Li-aung Yip / rwl) y comprobados con los ejemplos del Anexo D.1 (4,16 kV) y D.2 (480 V).
Unidades: kV, kA, mm, ms, J/cm² (1 cal/cm² = 4,184 J/cm²).
"""
import math

T1 = {  # Tabla 1: k1..k10 por configuración y tensión
 ('VCB',600):(-0.04287,1.035,-0.083,0,0,-4.783e-9,1.962e-6,-0.000229,0.003141,1.092),
 ('VCB',2700):(0.0065,1.001,-0.024,-1.557e-12,4.556e-10,-4.186e-8,8.346e-7,5.482e-5,-0.003191,0.9729),
 ('VCB',14300):(0.005795,1.015,-0.011,-1.557e-12,4.556e-10,-4.186e-8,8.346e-7,5.482e-5,-0.003191,0.9729),
}
T2 = {'VCB':(0,-0.0000014269,0.000083137,-0.0019382,0.022366,-0.12645,0.30226)}
T345 = {  # Tablas 3, 4 y 5 (VCB): k1..k13
 600:(0.753364,0.566,1.752636,0,0,-4.783e-9,1.962e-6,-0.000229,0.003141,1.092,0,-1.598,0.957),
 2700:(2.40021,0.165,0.354202,-1.557e-12,4.556e-10,-4.186e-8,8.346e-7,5.482e-5,-0.003191,0.9729,0,-1.569,0.9778),
 14300:(3.825917,0.11,-0.999749,-1.557e-12,4.556e-10,-4.186e-8,8.346e-7,5.482e-5,-0.003191,0.9729,0,-1.568,0.99),
}
T7 = {('Typical','VCB'):(-0.000302,0.03441,0.4325), ('Shallow','VCB'):(0.002222,-0.02556,0.6222)}

def enclosure_cf(V, h, w, d, ec='VCB'):
    shallow = V < 0.6 and h < 508 and w < 508 and d <= 203.2
    typ = 'Shallow' if shallow else 'Typical'
    a, b = 4.0, 20.0
    eq = lambda x: (660.4 + (x - 660.4) * (V + a) / b) / 25.4
    def dim(x, is_h):
        if x < 508: return 0.03937 * x if shallow else 20.0
        if x <= 660.4: return 0.03937 * x
        if is_h: return 0.03937 * x if x <= 1244.6 else 49.0
        return eq(min(x, 1244.6))
    ees = (dim(h, True) + dim(w, False)) / 2
    b1, b2, b3 = T7[(typ, ec)]
    x = b1 * ees**2 + b2 * ees + b3
    return (1 / x if shallow else x), ees

def iarc_int(vn, ibf, g, ec='VCB'):
    k = T1[(ec, vn)]
    x1 = k[0] + k[1]*math.log10(ibf) + k[2]*math.log10(g)
    x2 = sum(k[3+i]*ibf**(6-i) for i in range(6)) + k[9]
    return 10**x1 * x2

def e_int(vn, iarc, ibf, t, g, D, cf, iarc600=None):
    k = T345[vn]
    x3 = k[2]*(iarc600 if iarc600 else iarc) / sum(k[3+i]*ibf**(7-i) for i in range(7))
    x = k[0] + k[1]*math.log10(g) + x3 + k[10]*math.log10(ibf) + k[12]*math.log10(iarc) + math.log10(1/cf) + k[11]*math.log10(D)
    return 12.552/50*t*10**x

def afb_from_e(vn, E, D):
    k12 = T345[vn][11]
    return (5.0208 / (E / D**k12))**(1/k12)

def interp(V, x600, x2700, x14300):
    a = (x2700 - x600)/2.1*(V - 2.7) + x2700
    b = (x14300 - x2700)/11.6*(V - 14.3) + x14300
    return a*(2.7 - V)/2.1 + b*(V - 0.6)/2.1 if V <= 2.7 else b

def var_cf(V, ec='VCB'):
    k = T2[ec]; return sum(k[i]*V**(6-i) for i in range(7))

def arc_flash(V, ibf, g, D, h, w, d, t_full, t_red=None):
    """Devuelve dict con Iarc (completa y reducida), E (J/cm², cal/cm²) y AFB (mm). t en ms."""
    cf, ees = enclosure_cf(V, h, w, d)
    vcf = var_cf(V)
    t_red = t_red if t_red is not None else t_full
    res = {'cf': cf, 'ees_in': ees, 'var_cf': vcf}
    for case, red, t in (('max', False, t_full), ('min', True, t_red)):
        f = (1 - 0.5*vcf) if red else 1.0
        if V > 0.6:
            ia = {vn: iarc_int(vn, ibf, g)*f for vn in (600, 2700, 14300)}
            E = {vn: e_int(vn, ia[vn], ibf, t, g, D, cf) for vn in ia}
            A = {vn: afb_from_e(vn, E[vn], D) for vn in E}
            iarc = interp(V, *ia.values()); e = interp(V, *E.values()); afb = interp(V, *A.values())
        else:
            i600 = iarc_int(600, ibf, g)
            iarc = 1/math.sqrt((0.6/V)**2*(1/i600**2 - (0.6**2 - V**2)/(0.6**2*ibf**2))) * f
            e = e_int(600, iarc, ibf, t, g, D, cf, iarc600=i600)
            afb = afb_from_e(600, e, D)
        res[case] = dict(iarc=iarc, t=t, E=e, cal=e/4.184, afb=afb)
    return res

if __name__ == '__main__':
    # Validación con el Anexo D del estándar
    d1 = arc_flash(4.16, 15, 104, 914.4, 1143, 762, 508, 197, 223)
    assert abs(d1['max']['iarc']-12.979)<2e-3 and abs(d1['max']['E']-12.152)<2e-3 and abs(d1['min']['E']-13.343)<2e-3 and abs(d1['max']['afb']-1606)<1, d1
    d2 = arc_flash(0.48, 45, 32, 609.6, 610, 610, 254, 61.3, 319)
    assert abs(d2['max']['iarc']-28.793)<2e-3 and abs(d2['max']['E']-11.585)<2e-3 and abs(d2['min']['E']-53.156)<5e-3 and abs(d2['min']['afb']-2669)<1, d2
    print('Anexo D.1 y D.2: OK')
