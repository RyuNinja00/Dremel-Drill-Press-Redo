from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
c=Canvas('Vise-Centering-Guide.pdf',pagesize=(612,792))
c.scale(mm,mm)
ink='#142F44'; teal='#006E69'; gray='#456173'
def t(x,y,s,n=10,b=False,col=ink,center=False):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',n/mm);c.setFillColor(col);(c.drawCentredString if center else c.drawString)(x,279.4-y,s)
def line(x,y,X,Y,w=.16,col=ink):
 c.setLineWidth(w);c.setStrokeColor(col);c.line(x,279.4-y,X,279.4-Y)
def box(x,y,w,h):
 c.setStrokeColor('#91A6B0');c.setLineWidth(.14);c.rect(x,279.4-y-h,w,h)
def section(y,s):
 line(16,y,199,y,.32,teal);t(16,y+7,s,12,True)
t(16,16,'DREMEL 220-01    /    ARTYMASTER MINI VISE                                     FIT TEST     01',9,True,teal)
t(16,29,'Manual centering scales',23,True)
t(16,37,'Print on US Letter at 100% or Actual Size. Disable Fit. Check the line below with calipers.',10)
line(16,46,116,46,.22)
for x in [16,116]:line(x,44,x,48,.22)
t(122,47,'100 mm between end marks',9,True)
section(55,'1    Across the jaws    /    read the gripping width directly')
t(16,69,'Pick the strip whose numbers increase from the fixed jaw toward the moving jaw. Each small tick')
t(16,74,'represents 1 mm of jaw opening and takes up 0.5 mm on paper. Use one strip and one pointer.')
for x,d in [(16,1),(81,-1)]:
 box(x,80,55,17)
 for i in range(64):
  a=x+11.75+(i if d==1 else 63-i)*.5
  line(a,80,a,80+(6 if i%10==0 else 4 if i%5==0 else 2.3),.13)
  if i%10==0:t(a,89,str(i),6.5,True,ink,True)
 t(x+27.5,94,'OPENING   /   mm',7,True,teal,True)
box(149,80,22,17);line(160,89,160,97,.14);t(160,86,'INDEX',7,True,teal,True)
t(16,105,'Attach the strip to the sliding vise plate. Put the pointer on the rotating plate beside the strip.',10)
t(16,110,'Both must turn together. Only the strip moves when you slide the vise.',10)
t(16,119,'Calibrate with a known-width rectangular block and the tool unplugged. Align its marked midpoint',10)
t(16,124,'with the rotation axis, then set the pointer to the block width. For a 30 mm block, read 30.',10)
t(16,129,'Try a second width to verify direction. Recheck zero whenever jaw pads or contact faces change.',10)
section(138,'2    Along the jaws    /    match the two edge readings')
t(16,152,'Place the zero at the midpoint of the usable jaw face. Align it with the rotation axis during setup.')
t(16,157,'Slide a rectangular part along the jaw until both ends read the same distance from zero.')
box(16,163,74,17)
for i in range(-30,31):
 a=53+i;line(a,163,a,163+(6 if i%10==0 else 4 if i%5==0 else 2.5),.2 if i==0 else .13)
 if i%5==0:t(a,173,str(abs(i)),6.5,True,teal if i==0 else ink,True)
t(53,178,'DISTANCE FROM CENTER   /   mm',7,True,teal,True)
t(97,169,'Trim both ends equally to fit the jaw.',9,True)
t(97,175,'Keep paper clear of gripping surfaces.',9)
section(188,'3    Check the result before drilling')
for y,s in [(202,'With the tool unplugged, align a stationary point over a fine center mark on the workpiece.'),(207,'Lock the slide. Turn the platform 180 degrees if clearance permits, then relock and compare.'),(212,'If the mark moves, correct half the displacement toward its original position. Repeat the check.'),(221,'This test checks centering on the pivot. The pivot itself must also line up with the spindle.'),(226,'If the mark stays still but misses the point, adjust the base alignment or the optional XY stage.')]:t(16,y,s)
line(16,235,199,235,.3,teal)
t(16,243,'LIMITS OF THE GUIDE',9,True,teal)
t(16,250,'Assumes one fixed jaw and parallel, flat contact faces. For pins, V-grooves, uneven soft pads or',10)
t(16,255,'irregular parts, use a marked target and the rotation check. Paper scales are setup aids only.',10)
t(16,264,'Remove loose paper and the setup point before use. Check clearance and secure all clamps.',9,True)
c.save()
