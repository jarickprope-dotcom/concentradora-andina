"""Validación independiente en pandapower: flujo de carga y cortocircuito IEC 60909 (semana 5).
Mismo modelo que ETAP Rev2 (verificado/2026-12-08_ETAP_Rev2_LF_y_SC.md). Criterio: diferencia < 5 %.
"""
import math, warnings
warnings.filterwarnings('ignore')
import pandapower as pp
import pandapower.shortcircuit as sc

def build(cap=True, motors=True):
    net = pp.create_empty_network(sn_mva=100)
    b23 = pp.create_bus(net, 23, name='Bus1-23kV'); b1 = pp.create_bus(net, 4.16, name='B1-4.16kV'); b2 = pp.create_bus(net, 0.48, name='B2-480V')
    # Red como en ETAP Rev2: barra infinita + Z1 = 3,98 + j39,80 % en 100 MVA (250 MVAcc, X/R 10, sin factor c_Q)
    bsw = pp.create_bus(net, 23, name='Bus-Swing')
    pp.create_ext_grid(net, bsw, vm_pu=1.0, s_sc_max_mva=1e6, s_sc_min_mva=1e6, rx_max=0.1, rx_min=0.1)
    pp.create_impedance(net, bsw, b23, rft_pu=0.0398, xft_pu=0.3980, sn_mva=100, name='Z1')
    def tr(hv, lv, sn, vn_hv, vn_lv, z, xr, name):
        vkr = z/math.sqrt(1 + xr**2)
        pp.create_transformer_from_parameters(net, hv, lv, sn_mva=sn, vn_hv_kv=vn_hv, vn_lv_kv=vn_lv, vk_percent=z, vkr_percent=vkr,
                                              pfe_kw=0, i0_percent=0, vector_group='Dyn', vk0_percent=z, vkr0_percent=vkr, mag0_percent=100, mag0_rx=0, si0_hv_partial=0.9, name=name)
    tr(b23, b1, 7.5, 23, 4.16, 7.0, 13, 'T1'); tr(b1, b2, 2.0, 4.16, 0.48, 6.0, 6, 'T2')
    # Motores de MT: potencia de entrada con FP y η constantes (igual que ETAP)
    for name, kw, load, pf, eff in (('MT-01', 1500, .85, .88, .96), ('MT-02', 1500, .85, .88, .96), ('MT-03', 400, .80, .87, .95), ('MT-04', 400, .80, .87, .95)):
        if motors:
            pp.create_motor(net, b1, pn_mech_mw=kw/1000, cos_phi=pf, efficiency_percent=eff*100, loading_percent=load*100,
                            cos_phi_n=pf, efficiency_n_percent=eff*100, lrc_pu=6.5, rx=0.1, vn_kv=4.16, name=name)
        else:
            p = kw*load/eff/1000; pp.create_load(net, b1, p_mw=p, q_mvar=p*math.tan(math.acos(pf)), name=name)
    # CCM: carga concentrada 685 kVA FP 0,86 (≈ 99 % motores)
    if motors:
        pp.create_motor(net, b2, pn_mech_mw=0.685*0.86*0.95, cos_phi=0.86, efficiency_percent=95, loading_percent=100,
                        cos_phi_n=0.86, efficiency_n_percent=95, lrc_pu=1/0.17/1.2, rx=0.42, vn_kv=0.48, name='CCM-480V')
    else:
        pp.create_load(net, b2, p_mw=0.685*0.86, q_mvar=0.685*math.sin(math.acos(0.86)), name='CCM-480V')
    if cap: pp.create_shunt(net, b1, q_mvar=-1.2, p_mw=0, name='CAP1')
    return net

ETAP_LF = {True: (99.36, 98.03, 96.64), False: (98.87, 96.41, 95.00)}
print('FLUJO DE CARGA (Newton-Raphson)')
for cap in (True, False):
    net = build(cap, motors=True); pp.runpp(net)
    v = net.res_bus.vm_pu.values[[0, 1, 2]]*100
    s_t1 = math.hypot(net.res_trafo.p_hv_mw[0], net.res_trafo.q_hv_mvar[0])
    print(f" {'Con' if cap else 'Sin'} banco: 23 kV {v[0]:.2f} % (ETAP {ETAP_LF[cap][0]}), B1 {v[1]:.2f} % (ETAP {ETAP_LF[cap][1]}), B2 {v[2]:.2f} % (ETAP {ETAP_LF[cap][2]}), T1 {s_t1*1000:.0f} kVA")

print('CORTOCIRCUITO IEC 60909, trifásico, caso max')
ETAP_SC = {'con motores': (16.43, 37.82)}
net = build(True, motors=True); sc.calc_sc(net, case='max', ip=True)
print(f" Con motores: B1 {net.res_bus_sc.ikss_ka[1]:.2f} kA (ETAP 16,43), ip {net.res_bus_sc.ip_ka[1]:.2f} (ETAP 40,35); B2 {net.res_bus_sc.ikss_ka[2]:.2f} kA (ETAP 37,82), ip {net.res_bus_sc.ip_ka[2]:.2f} (ETAP 85,81)")
net = build(True, motors=False); sc.calc_sc(net, case='max')
# ETAP SC-SinMot1 usa c = 1 (con K_T de cmax). Se divide el resultado de pandapower entre cmax (1,10 en MT, 1,05 en BT).
print(f" Sin motores, referido a c = 1: B1 {net.res_bus_sc.ikss_ka[1]/1.10:.2f} kA (ETAP 10,38), B2 {net.res_bus_sc.ikss_ka[2]/1.05:.2f} kA (ETAP 28,48)")
