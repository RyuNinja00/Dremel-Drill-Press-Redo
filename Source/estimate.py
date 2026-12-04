from pathlib import Path
import csv,math,json
root=Path(__file__).resolve().parents[1]
p=json.loads((root/'Source/parameters.json').read_text())
vols={r[0]:float(r[1]) for r in list(csv.reader((root/'Review/Moving-volumes.csv').open()))[1:]}
v=sum(v for k,v in vols.items() if not any(x in k for x in ['MGN9H','pad','pin']))
with (root/'Review/Return-budget.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Scenario','Frame cm3','Assumed effective density g/cm3','Assumed two blocks g','Assumed pads pin and screws g','Added mass g','Gravity only N','With 1 N example resistance N'])
 for label,rho in [('Light print envelope',.60),('Dense polymer envelope',1.05),('Solid aluminum envelope',2.70)]:
  m=v*rho+60+25;F=m*.00980665
  w.writerow([label,round(v,2),rho,60,25,round(m,1),round(F,2),round(F+1,2)])
with (root/'Review/Alignment-budget.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Relative tilt deg','Lateral drift over modeled stroke mm','Remaining one sided gap at far end mm if aligned at rest'])
 for angle in [0,.05,.1,.15,.2,.3,.5]:
  d=p['stroke']*math.tan(math.radians(angle));w.writerow([angle,round(d,4),round(p['pad_gap']-d,4)])
