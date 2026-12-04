from pathlib import Path
import cadquery as cq, json,math,csv,itertools,sys
from math import sin,cos,pi
src=Path(__file__).resolve().parent
out=src.parent
p=json.loads((src/'parameters.json').read_text())
globals().update(p)
C={'dark':'263745','rail':'a5bbc6','light':'d3dce0','blue':'2874a3','gold':'e69730','red':'d34339','green':'07887f','tool':'46576a','black':'192431','orange':'ffd684'}
def vec(x,y,z):return cq.Vector(x,y,z)
def B(w,d,h,x,y,z):return cq.Solid.makeBox(w,d,h,vec(x-w/2,y-d/2,z))
def Z(d,h,x,y,z):return cq.Solid.makeCylinder(d/2,h,vec(x,y,z))
def Y(d,l,x,y,z):return cq.Solid.makeCylinder(d/2,l,vec(x,y,z),vec(0,1,0))
def X(d,l,x,y,z):return cq.Solid.makeCylinder(d/2,l,vec(x,y,z),vec(1,0,0))
def slot(l,w,x,y,z,h):return cq.Workplane('XY',origin=(x,y,z)).slot2D(l,w).extrude(h).val()
M=[]
def add(name,s,col,grp='fixed'):
 assert s.isValid() and len(s.Solids())==1,name
 M.append((name,s,C[col],grp))
def mk():
 t=throat;R=column_diameter/2;H=rail_bottom;u=rail_pitch/2;by=t-22;fy=by-20;face=fy-10;back=face-8
 assert t>95 and R<17 and 20<tool_radius<31 and rail_pitch>=80
 tab=B(table_width,table_depth,14,0,0,-14).cut(Z(26,18,0,0,-16))
 for i in range(4):tab=tab.cut(slot(58,table_slot_width,55,0,-16,18).rotate((0,0,0),(0,0,1),45+i*90))
 add('Table envelope - illustrative slots',tab,'dark')
 add('Column socket envelope',B(54,t+R+8-table_depth/2,14,0,(t+R+8+table_depth/2)/2,-14),'dark')
 add('Stock column envelope',Z(2*R,column_height,0,t,0),'rail')
 for i,z in enumerate([H+12,H+12+clamp_spacing]):
  q=B(2*u+20,44,24,0,t,z).cut(Z(2*R+.3,28,0,t,z-2))
  for x in [-25,25]:q=q.cut(Y(5.5,50,x,t-24,z+12))
  for x in [-u,u]:q=q.cut(Y(5.5,25,x,t-23,z+12))
  for j,sgn in enumerate([-1,1]):
   l=2*u+20 if j==0 else 70
   add(['Lower','Upper'][i]+[' bridge',' clamp cap'][j],q.intersect(B(l,21.6,26,0,t+sgn*11.2,z-1)),'green','tower')
 for i in [-1,1]:
  x=i*u;k='Left ' if i<0 else 'Right '
  ex=B(20,20,rail_length,x,by-10,H).cut(Z(4.2,rail_length+2,x,by-10,H-1))
  for j in range(4):
   g=B(6,2.2,rail_length+2,x,by-1,H-1).fuse(B(9,2.8,rail_length+2,x,by-3.5,H-1))
   ex=ex.cut(g.rotate((x,by-10,0),(x,by-10,1),j*90))
  add(k+'2020 proxy',ex,'dark','tower')
  r=B(9,6.5,rail_length,x,fy-3.25,H)
  for n in range(int((rail_length-2*rail_first_hole)/20)+1):
   z=H+rail_first_hole+20*n;r=r.cut(Y(3.5,10,x,fy-8,z),Y(6,3.6,x,fy-6.6,z))
  add(k+'MGN9 rail proxy',r,'rail','tower')
  for j in [H,H+rail_length-6]:add(k+'travel stop '+str(j),B(20,6,6,x,fy-9.5,j),'gold','tower')
 tip=tip_rest;low=tip+bit_projection;zc=low+cup_center_above_chuck
 bottom=zc-cup_height/2;top=bottom+cup_height
 # Factory envelopes. Pinion, return spring and rack teeth remain inside.
 housing=B(54,46,head_height,0,ram_y+4,head_bottom).cut(Z(18.6,head_height+2,0,ram_y,head_bottom-1),Z(6.8,head_height+2,-19,41,head_bottom-1))
 add('OEM 220 housing with enclosed feed',housing,'blue','tower')
 add('OEM height clamp envelope',B(44,2*(t-ram_y-27),58,0,t,head_bottom+16).cut(Z(2*R+.2,61,0,t,head_bottom+15)),'tool','tower')
 add('OEM height lock',Y(9,21,0,t+(t-ram_y-27),head_bottom+42),'blue','tower')
 add('OEM plunge ram',Z(18,head_bottom+head_height+stroke+9-top,0,ram_y,top),'rail','head')
 add('OEM depth rod',Z(6,head_bottom+head_height+stroke+4-top,-19,41,top),'rail','head')
 add('OEM depth stop',Z(14,7,-19,41,head_bottom+head_height+stroke).cut(Z(6.1,10,-19,41,head_bottom+head_height+stroke-1)),'dark','head')
 add('OEM cup neck',B(44,35,cup_height,0,42, bottom).cut(Z(cup_diameter,cup_height+2,0,0,bottom-1)),'black','head')
 add('OEM tool cup',Z(cup_diameter,cup_height,0,0,bottom).cut(Z(2*tool_radius+.6,cup_height+2,0,0,bottom-1)),'dark','head')
 add('OEM threaded retainer proxy',Z(35,7,0,0,bottom-7).cut(Z(18,10,0,0,bottom-8)),'black','head')
 add('OEM nose shoulder',Z(2*tool_radius,low+20-bottom,0,0,bottom),'tool','head') if bottom<low+20 else None
 add('OEM handle pivot',X(13,handle_x-31,27,handle_y,handle_z),'rail','tower')
 def angle(a):return a.rotate((0,handle_y,handle_z),(1,handle_y,handle_z),-handle_start_deg)
 add('OEM lever arm',angle(B(8,85,11,handle_x,handle_y-37.5,handle_z-5.5)),'rail','lever')
 add('OEM hand grip',angle(Y(24,39,handle_x,handle_y-119,handle_z)),'blue','lever')
 # Rear cutout straddles the cup neck. The holder transfers motion via the front pin.
 collar=B(86,72,14,0,0,zc-7).cut(Z(cup_diameter+.4,18,0,0,zc-9),B(46,26,18,0,35,zc-9))
 for x in (-37,37):collar=collar.cut(Y(4.4,76,x,-38,zc))
 collar=collar.cut(Y(drive_diameter+.15,5.5,0,-37,zc))
 for n,y0,y1 in [('Front cup shoe',-36,-.4),('Left rear ear',.4,36),('Right rear ear',.4,36)]:
  a=collar.intersect(B(90,y1-y0,18,0,(y1+y0)/2,zc-9))
  if 'rear' in n:a=a.intersect(B(44,40,18,22 if 'Right' in n else -22,19,zc-9))
  add(n,a,'green','head')
 add('Cup follower pin',Y(drive_diameter,24,0,-56,zc),'gold','head')
 tie=B(2*u+20,8,16,0,-48,zc-8)
 cut=B(8,10,slot_height,0,-48,zc-slot_height/2).fuse(*[Y(slot_height,10,x,-53,zc) for x in [-4,4]])
 tie=tie.cut(cut)
 for i in [-1,1]:
  x=i*u;k='Left ' if i<0 else 'Right '
  block=B(20,10,39.9,x,face+5,zc-19.95).cut(B(9.2,7,42,x,fy-3.2,zc-21))
  shoe=B(24,8,40,x,face-4,zc-20)
  for a in [-7.5,7.5]:
   for b in [-8,8]:
    block=block.cut(Y(3,3.1,x+a,face-.1,zc+b))
    shoe=shoe.cut(Y(3.4,10,x+a,back-1,zc+b))
  add(k+'MGN9H proxy',block,'blue','guide')
  add(k+'block plate',shoe,'green','guide')
  # Each side beam extends from the rail to the removable crossbar.
  beam=B(14,back+44,16,x,(back-44)/2,zc-8)
  beam=beam.fuse(B(u-7-47,20,14,i*(u-7+47)/2,0,zc-7))
  for y in [-26,25]:beam=beam.cut(slot(11,8,x,y,zc-10,20))
  for a in (-3.5,3.5):
   tie=tie.cut(Y(3.4,10,x+a,-53,zc));beam=beam.cut(Y(2.6,13,x+a,-45,zc))
  for b in [-4,4]:
   shoe=shoe.cut(Y(3.4,10,x,back-1,zc+b));beam=beam.cut(Y(2.6,13,x,back-12,zc+b))
  add(k+'guide arm',beam,'green','guide')
  add(k+'lateral wear pad',B(4-pad_gap,16,12,i*(45+pad_gap/2),0,zc-6),'gold','guide')
 add('Slotted follower crossbar',tie,'green','guide')
 add('4300 tool proxy',Z(tool_radius*2,tool_length-20,0,0,low+20),'tool','head')
 add('Chuck envelope',Z(17,bottom-low,0,0,low),'dark','head')
 add('Spindle pointer',Z(3,bit_projection,0,0,tip),'gold','head')
 # XY is a removable space reservation under the common mounting plate
 for i in range(2):
  add(['X travel envelope','Y travel envelope'][i],B(148,148,xy_lift/2,0,0,i*xy_lift/2).cut(Z(64,xy_lift+2,0,0,-1)),'blue' if i==0 else 'gold',['xstage','ystage'][i])
 rad=rotor_radius
 base=B(150,150,6,0,0,0).cut(Z(24,10,0,0,-1),Z(5.2,10,0,-61,-1))
 for i in range(4):
  base=base.cut(slot(18,8.5,83,0,-1,9).rotate((0,0,0),(0,0,1),45+i*90))
 add('Stationary receiver',base,'rail','base')
 add('Hollow pilot ring',Z(30,7.9,0,0,6).cut(Z(24,9,0,0,5.5)),'gold','base')
 disc=Z(2*rad,8,0,0,6).cut(Z(30.3,10,0,0,5))
 for i in range(24):disc=disc.cut(Z(5.2,10,61*cos(i*pi/12),61*sin(i*pi/12),5))
 for x in [-32,32]:
  for y in [-34,34]:disc=disc.cut(Z(4.2,10,x,y,5))
 disc=disc.cut(B(.35,6,.55,0,-43.5,13.55))
 add('24 position rotor',disc,'green','rot')
 add('Index pin - engaged',Z(5,13,0,-61,0),'gold','base')
 g=opening;dx=16-g/2;cx=vise_length/2-jaw_datum-g/2
 slide=B(132,80,6,dx,0,14).cut(slot(58,22,dx,0,13,8))
 for x in [-32,32]:
  for y in [-34,34]:slide=slide.cut(slot(39,5.5,x+dx,y,13,8))
 for x in [cx-22,cx+22]:
  for y in [-slot_pitch/2,slot_pitch/2]:slide=slide.cut(Z(4.2,8,x,y,13))
 ticks=[B(.18,3 if i%10==0 else 2 if i%5==0 else 1, .45,dx-16+i/2,-38.4,19.65) for i in range(64)]
 slide=slide.cut(*ticks)
 add('Manual slide and removable carrier',slide,'light','slide')
 for i in [-1,1]:
  for j in [-1,1]:
   x=i*32;y=j*34
   add('Slide lock '+str(i)+' '+str(j),Z(10,3,x,y,20).fuse(Z(4,13,x,y,7)),'gold','rot')
 # Non-dimensioned jaw profiles are fit envelopes
 v=B(vise_length,vise_width,8,cx,0,20).cut(slot(vise_length-12,19,cx,0,19,10))
 for y in [-slot_pitch/2,slot_pitch/2]:v=v.cut(slot(slot_length,slot_width,cx,y,19,10))
 add('ARTYMASTER base proxy',v,'dark','slide')
 for x,j in [(-g/2-6,'Fixed'),(g/2+6,'Moving')]:
  jaw=B(12,vise_width,vise_height-8,x,0,28)
  if j=='Fixed':jaw=jaw.cut(*[B(8 if i==0 else 5 if i%10==0 else 3 if i%5==0 else 1.5,.2,.45,x+1,i,20+vise_height-.35) for i in range(-27,28)])
  add(j+' jaw proxy',jaw,'tool' if j=='Fixed' else 'blue','slide' if j=='Fixed' else 'moving')
 end=cx+vise_length/2;knob=end+screw_overhang_closed+g
 add('Vise screw support',B(10,22,19,end-5,0,28).cut(X(10,12,end-11,0,38)),'black','slide')
 add('Lead screw envelope',X(9,knob-8-g/2-12,g/2+12,0,38),'rail','moving')
 add('Red handle envelope',X(26,16,knob-8,0,38),'red','moving')
 add('Sample workpiece',B(g,34,26,0,0,29),'orange','sample')
mk()
def export():
 for xy in [False,True]:
  ass=cq.Assembly(name='Hybrid 02');count=0
  for n,s,c,k in M:
   if k in ['xstage','ystage'] and not xy:continue
   dz=xy_lift if xy and k not in ['fixed','xstage','ystage'] else 0
   ass.add(s.translate((0,0,dz)),name=n,color=cq.Color(*[int(c[i:i+2],16)/255 for i in [0,2,4]]));count+=1
  f=out/'CAD'/('Hybrid-XY.step' if xy else 'Hybrid-Direct.step')
  ass.export(str(f));re=cq.importers.importStep(str(f));assert len(re.solids().vals())==count and all(s.isValid() for s in re.solids().vals())
  print(f.name,count,flush=True)
 data=[]
 for n,s,c,k in M:
  vs,fs=s.tessellate(.08,.2)
  data.append([n,c,k,[round(i,4) for v in vs for i in v.toTuple()],[i for f in fs for i in f]])
 with (out/'Review'/'Moving-volumes.csv').open('w',newline='') as file:
  w=csv.writer(file);w.writerow(['Component','Net proxy volume cm3','Group'])
  for n,s,c,k in M:
   if k=='guide' or any(x in n for x in ['cup shoe','rear ear','follower pin']):w.writerow([n,round(s.Volume()/1000,3),k])
 (out/'mesh.json').write_text(json.dumps(data,separators=(',',':')))
 html=(src/'template.html').read_text().replace('@CONFIG@',json.dumps(p)).replace('@GEOM@',json.dumps(data,separators=(',',':'))).replace('@THREE@',(src/'three.min.js').read_text())
 (out/'Preview.html').write_text(html)
if __name__=='__main__':export()
