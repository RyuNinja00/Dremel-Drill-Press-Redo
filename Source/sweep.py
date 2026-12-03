import json,csv,math
from pathlib import Path
here=Path(__file__).resolve().parent
p=json.loads((here/'parameters.json').read_text())
with (here.parent/'Review'/'Index-clearance.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Angle deg','Jaw opening mm','Min plan clearance to screw or knob mm','Screen result for centered table'])
 for angle in range(0,360,15):
  a=math.radians(angle);x=p['throat']*math.sin(a);y=p['throat']*math.cos(a)
  for gap in (5,30,63):
   h=p['vise_length']-p['jaw_datum']+p['screw_overhang_closed']+gap/2
   def dist(lo,hi,r):return math.hypot(max(0,lo-x,x-hi),max(0,abs(y)-r))-p['column_diameter']/2
   d=min(dist(h-8,h+8,13),dist(gap/2+12,h-8,4.5))
   w.writerow([angle,gap,round(d,2),'Possible interference' if d<=0 else 'Clear in this screen'])
