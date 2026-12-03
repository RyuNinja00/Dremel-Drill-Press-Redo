from build import *
def check(ang,g,stroke,xy,ox,oy):
 shapes=[]
 for name,s,c,k in M:
  if k in ['xstage','ystage'] and not xy:continue
  if k in ['rot','slide','moving','sample']:
   if k=='sample':s=B(g,34,26,0,0,29)
   dx=(g-opening)*{'slide':-.5,'moving':.5}.get(k,0)
   s=s.translate((dx,0,0)).rotate((0,0,0),(0,0,1),ang)
  x=ox if k in ['ystage','base','rot','slide','moving','sample'] else 0
  y=oy if k in ['base','rot','slide','moving','sample'] else 0
  z=xy_lift if xy and k not in ['fixed','xstage','ystage'] else 0
  if k=='head':z-=stroke
  if k=='lever':
   py=throat-24;pz=tip_rest+bit_projection+86-p['stroke']/2
   s=s.rotate((0,py,pz),(1,py,pz),math.degrees(math.atan2(p['stroke']/2,32)-math.atan2(p['stroke']/2-stroke,32)))
  if k=='spring':
   b=s.BoundingBox();s=Z(9,b.zlen+stroke,(b.xmax+b.xmin)/2,(b.ymax+b.ymin)/2,b.zmin-stroke)
  s=s.translate((x,y,z));shapes.append((name,s,s.BoundingBox(),k))
 hits=[]
 for (a,s,b,k),(d,r,e,m) in itertools.combinations(shapes,2):
  if any(min(getattr(b,i+'max'),getattr(e,i+'max'))-max(getattr(b,i+'min'),getattr(e,i+'min'))<1e-5 for i in 'xyz'):continue
  vol=s.intersect(r).Volume()
  if vol>.0001:hits.append((a,d,round(vol,3)))
 print(ang,g,stroke,xy,ox,oy,hits,flush=True)
 return hits
with (out/'Review'/'Overlap-checks.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['Angle deg','Opening mm','Plunge mm','XY fitted','X mm','Y mm','Solid overlaps in cubic mm including intentional tool contact'])
 for case in [(0,30,0,0,0,0),(0,30,50,0,0,0),(180,63,0,0,0,0),(90,30,0,0,0,0),(270,5,0,0,0,0),(45,30,25,1,0,0),(0,63,0,1,15,15),(90,63,0,1,0,15)]:
  w.writerow([*case,str(check(*case))])
