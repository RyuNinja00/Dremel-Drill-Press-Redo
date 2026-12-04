from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
d=Path(__file__).resolve().parents[1]
c=canvas.Canvas(str(d/'Review'/'Hybrid-measurements.pdf'),pagesize=(612,792))
ink='#183348';teal='#00766E';grey='#486073';light='#E9F3F2';gold='#B25321'
def t(x,y,s,sz=10,col=ink,b=False):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',sz);c.setFillColor(HexColor(col));c.drawString(x,792-y,s)
def l(x,y,X,Y,col=grey,w=1):
 c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.line(x,792-y,X,792-Y)
def box(x,y,w,h,col=light):
 c.setFillColor(HexColor(col));c.rect(x,792-y-h,w,h,stroke=0,fill=1)
def cir(x,y,r,col):
 c.setFillColor(HexColor(col));c.circle(x,792-y,r,stroke=0,fill=1)
def dim(x,y,X,Y,s):
 l(x,y,X,Y,gold,1.5)
 for a,b in [(x,y),(X,Y)]:
  if x==X:l(a-5,b,a+5,b,gold,1.5)
  else:l(a,b-5,a,b+5,gold,1.5)
 t((x+X)/2+(7 if x==X else -4),(y+Y)/2+(-6 if y==Y else 3),s,11,gold,True)
def header(n,title,sub):
 t(36,39,'DREMEL 220-01    /    HYBRID 02                                           MEASUREMENT SHEET     '+n,10,teal,True)
 t(36,72,title,23,ink,True);t(36,94,sub,10,grey);l(36,111,576,111,teal,1.5)
def entry(y,name,sub):
 t(36,y,name,11,ink,True);t(36,y+16,sub,9.5,grey);l(457,y+4,549,y+4);t(554,y+5,'mm',9,grey)
def end():
 l(36,742,576,742,teal);t(36,759,'Concept inspection only    /    All drawings schematic    /    Record measured values, not CAD estimates.',9,grey);c.showPage()
header('1 of 2','Will the cup accept a removable shoe?','Unplug the 4300 and remove the bit. Keep the stock head assembled. Take photos with a ruler in the same plane.')
t(39,136,'BOTTOM VIEW   /   rear toward column',10,teal,True)
box(120,168,62,90,grey);cir(151,278,69,ink);cir(151,278,53,light);cir(151,278,30,grey);cir(151,278,19,'#FFFFFF')
dim(82,363,220,363,'A');dim(120,157,182,157,'B');dim(121,278,181,278,'C')
t(316,136,'SIDE VIEW   /   front at left',10,teal,True)
box(358,161,65,105,grey);box(469,154,60,83,ink);box(489,237,20,72,grey);box(410,279,106,28,grey);box(338,260,105,59,ink);box(366,319,49,15,grey);box(379,334,22,21,ink)
dim(324,260,324,319,'D');dim(452,237,452,279,'E');dim(390,368,499,368,'F')
entry(409,'A    Cup outside diameter','Measure left to right at the proposed contact band. Repeat near both edges.')
entry(456,'B    Rear neck width','Include ribs, lugs and projecting fasteners that the rear ears must clear.')
entry(503,'C    Retainer outside diameter','Include the tool access needed for the factory wrench in a separate note.')
entry(550,'D    Usable band height','Record the continuous band between cutouts. Photograph both side windows.')
entry(597,'E    Smallest gap above the moving neck','At rest, measure up to the fixed head. Note any obstruction through the stroke.')
entry(644,'F    Tool axis to ram axis','Measure between centers. If using an outside span, subtract both radii.')
box(36,684,540,42);t(46,701,'Priority photos',10,teal,True);t(46,717,'Underside, front, handle side and depth-stop side. Record taper and cutouts before sizing the shoe.',9.5)
end()
header('2 of 2','Will the rails clear the original head?','Measure at the intended working height. Z zero is the flat work surface. Keep the press unpowered.')
box(50,347,224,14,ink);box(225,142,20,205,grey);box(148,197,106,70,ink);box(163,267,14,44,grey);box(88,287,95,25,teal);box(100,158,30,129,grey);box(105,312,20,14,ink)
dim(225,130,245,130,'G');dim(262,142,262,197,'H');dim(262,267,262,347,'I');dim(115,378,235,378,'J')
t(304,148,'STOCK FEED CHECK',11,teal,True)
for i,s in enumerate(['With the tool installed and the bit removed,','guide the lever by hand. Check that the head','returns smoothly near the top, middle and','bottom. Record any sticking before adding load.','','If you have a dial indicator, record side travel','at the cup and then at the tool nose. Use the','same gentle reversing force each time.','','Check for movement of the entire head on','the column separately. Do not open the spring','housing or suspend weights from the tool.']):t(304,171+15*i,s,10,grey)
entry(415,'G    Main column diameter','Measure the main tube at each support position, across two directions.')
entry(460,'H    Clear upper tube length','From the highest fixed head feature to the tray or other obstruction.')
entry(505,'I    Clear lower tube length','Exclude the bottom socket, locks and any ribs under the head.')
entry(550,'J    Throat','Tool center to column center. Add the tube radius to the nearest-face distance.')
entry(595,'K    Handle sweep','Largest distance from spindle center plane to outer grip. Add hand room separately.')
entry(640,'L    Opposite-side clearance','Repeat on the depth stop side. Include the knobs in their operating positions.')
entry(685,'M    Actual available stroke','Measure one feature on the moving cup at both endpoints, relative to the table.')
end();c.save()
