"""Genera cad/CA-E-002_Malla.dxf: planta de la malla de tierra (unidades mm, escala real; plotear a 1:250 en A3)."""
import ezdxf, sys
from ezdxf.enums import TextEntityAlignment
L1, L2, nx, ny = 50000, 40000, 16, 13
out = sys.argv[1] if len(sys.argv) > 1 else 'CA-E-002_Malla.dxf'
doc = ezdxf.new('R2018', setup=True); doc.units = ezdxf.units.MM
for name, color, lw in (('E-MALLA', 3, 50), ('E-JABALINA', 1, 35), ('E-EQUIPOS', 8, 25), ('E-COTAS', 4, 18), ('E-TEXTO', 7, 18), ('E-CERCO', 5, 35)):
    doc.layers.add(name, color=color, lineweight=lw)
doc.layers.get('E-CERCO').dxf.linetype = 'DASHED'
msp = doc.modelspace()
dx = L1/(nx-1); dy = L2/(ny-1)
for i in range(nx):
    msp.add_line((i*dx, 0), (i*dx, L2), dxfattribs={'layer': 'E-MALLA'})
for j in range(ny):
    msp.add_line((0, j*dy), (L1, j*dy), dxfattribs={'layer': 'E-MALLA'})
# 20 jabalinas: 4 esquinas + 16 repartidas en el perímetro
rods = [(0,0),(L1,0),(L1,L2),(0,L2)]
for k in range(1,6): rods += [(k*L1/6,0),(k*L1/6,L2)]
for k in range(1,4): rods += [(0,k*L2/4),(L1,k*L2/4)]
for x,y in rods:
    msp.add_circle((x,y), 400, dxfattribs={'layer':'E-JABALINA'})
    msp.add_line((x-400,y),(x+400,y), dxfattribs={'layer':'E-JABALINA'}); msp.add_line((x,y-400),(x,y+400), dxfattribs={'layer':'E-JABALINA'})
# Cerco a 1 m fuera de la malla
msp.add_lwpolyline([(-1000,-1000),(L1+1000,-1000),(L1+1000,L2+1000),(-1000,L2+1000)], close=True, dxfattribs={'layer':'E-CERCO'})
# Huellas de equipos (referenciales)
def box(x,y,w,h,txt):
    msp.add_lwpolyline([(x,y),(x+w,y),(x+w,y+h),(x,y+h)], close=True, dxfattribs={'layer':'E-EQUIPOS'})
    msp.add_text(txt, height=700, dxfattribs={'layer':'E-TEXTO'}).set_placement((x+w/2,y+h/2), align=TextEntityAlignment.MIDDLE_CENTER)
box(5000,26000,10000,8000,'PATIO 23 kV (S1, Q1)'); box(20000,24000,8000,8000,'T1 7,5 MVA'); box(31000,25000,3000,3000,'NGR1')
box(8000,6000,22000,7000,'TABLERO 4,16 kV (B1)'); box(35000,6000,8000,7000,'T2 + CCM'); box(36000,24000,8000,6000,'CAP1')
# Cotas
OV = {'dimtxt': 600, 'dimasz': 500, 'dimexe': 300, 'dimexo': 300, 'dimgap': 150}
for p1,p2,base in (((0,0),(L1,0),(0,-4000)), ((0,0),(0,L2),(-4000,0))):
    txt = f'{(p2[0]-p1[0] or p2[1]-p1[1])/1000:g} m'
    msp.add_linear_dim(base=base, p1=p1, p2=p2, angle=0 if p2[1]==0 else 90, text=txt, dimstyle='EZDXF', override=OV, dxfattribs={'layer':'E-COTAS'}).render()
msp.add_linear_dim(base=(0,L2+3000), p1=(0,L2), p2=(dx,L2), text='3,33 m', dimstyle='EZDXF', override=OV, dxfattribs={'layer':'E-COTAS'}).render()
# Notas
notas = ['MALLA DE PUESTA A TIERRA - SUBESTACION 23/4,16 kV (IEEE Std 80-2013)',
 'Conductor: Cu desnudo 4/0 AWG (107 mm2), enterrado a 0,6 m. Reticula 16 x 13 conductores, 3,33 x 3,33 m.',
 'Jabalinas: 20 de Cu-acero, 6 m, en esquinas y perimetro. Longitud total de conductor 1290 m.',
 'Superficie: piedra chancada 0,15 m (5000 ohm-m). Suelo uniforme 300 ohm-m (SUPUESTO: medir con Wenner).',
 'Resultados: Rg = 3,13 ohm; GPR = 12,1 kV; Em = 1029 V < Etoque adm. 1128 V; Es = 1327 V < Epaso adm. 4018 V (50 kg, 0,5 s).',
 'Uniones exotermicas. Cerco perimetral a 1 m de la malla, conectado a la malla.',
 'Proyecto academico con datos supuestos. Ver memoria: python/malla_ieee80.py']
for k,t in enumerate(notas):
    msp.add_text(t, height=600 if k else 900, dxfattribs={'layer':'E-TEXTO'}).set_placement((0, -8000-k*1300))
doc.saveas(out); print('ok', out)
