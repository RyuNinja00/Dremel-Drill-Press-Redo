"""Run with CadQuery 2.x. A mating blank for ManniAT's adapter, not a stock Dremel part. Units mm."""
import cadquery as cq
from pathlib import Path
import math
base=Path(__file__).resolve().parent
side,pitch=38.,30. # Thingiverse 6827217
thickness,bore=4.,3.4 # editable design choices, clearance only
assert pitch>bore and side>pitch+bore
centers=[(x*pitch/2,y*pitch/2) for x in (-1,1) for y in (-1,1)]
part=cq.Workplane('XY').box(side,side,thickness,centered=(True,True,False)).faces('>Z').workplane().pushPoints(centers).hole(bore)
cq.exporters.export(part,str(base/'Mating-blank.step'))
cq.exporters.export(cq.Workplane('XY').add(part.val()).section(thickness/2),str(base/'Mating-blank.dxf'))
check=cq.importers.importStep(str(base/'Mating-blank.step')).val()
assert check.isValid() and abs(check.Volume()-(side**2-math.pi*bore**2)*thickness)<1e-5
import ezdxf
doc=ezdxf.readfile(base/'Mating-blank.dxf')
assert len(doc.modelspace().query('CIRCLE'))==4 and len(doc.modelspace().query('LINE'))==4
print(check.Volume(),doc.units)
