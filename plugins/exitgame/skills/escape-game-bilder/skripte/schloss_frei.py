# Beispiel aus Bildtest A (Skill escape-game-bilder, Schritt 4): frei gezeichnete Fenster aus SAM-Masken messen.
# Feste Dateinamen des Bildtests (basis_4zu3.jpg, frei1_1280.jpg, sam/m*.png); vor Gebrauch anpassen.
# Ecken nach Schritt 4.3 (Zeilenrichtung als Median über alle Fenster, Winkel um den Mittelpunkt).
# koffer_frei.png (fürs Spiel) enthält keine Zeichen; die Zeichen in mock_frei.jpg sind nur Vorschau,
# im Spiel setzt sie das Programm (Feste Regel 1).
import numpy as np, cv2, glob, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def nach_winkel(q):
  # im Bild (y nach unten) im Uhrzeigersinn
  q=np.asarray(q,float); c=q.mean(0); return q[np.argsort(np.arctan2(q[:,1]-c[1],q[:,0]-c[0]))]

def waagrechteste_kante(q):
  # Richtung der waagrechteren Kante eines Fensters, nach rechts zeigend
  k=[q[(i+1)%4]-q[i] for i in range(4)]; v=max(k,key=lambda d:abs(d[0])/np.linalg.norm(d))
  return v if v[0]>=0 else -v

def ecken_ordnen(q, richtung):
  """ol, or, ur, ul: Beginn mit der Kante, die am stärksten in Zeilenrichtung zeigt (Schritt 4.3)."""
  q=nach_winkel(q); r=np.asarray(richtung,float); r=r/np.linalg.norm(r)
  i=int(np.argmax([np.dot(q[(j+1)%4]-q[j],r)/np.linalg.norm(q[(j+1)%4]-q[j]) for j in range(4)]))
  return np.roll(q,-i,axis=0)

S=1280/2400
base=np.asarray(Image.open('basis_4zu3.jpg').convert('RGB')).astype(float)
ed=np.asarray(Image.open('frei1_1280.jpg').convert('RGB')).astype(float)
quads=[]
for f in sorted(glob.glob('sam/m*.png')):
  m=(np.asarray(Image.open(f).convert('L'))>127).astype(np.uint8)
  cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); c=max(cs,key=cv2.contourArea)
  hull=cv2.convexHull(c); peri=cv2.arcLength(hull,True)
  for e in np.linspace(0.01,0.1,40):
    ap=cv2.approxPolyDP(hull,e*peri,True)
    if len(ap)==4: break
  quads.append(nach_winkel(ap.reshape(4,2).astype(float)*S))
# Zeilenrichtung: Median der Richtung der waagrechteren Kante über alle Fenster
w=np.median([np.arctan2(*waagrechteste_kante(q)[::-1]) for q in quads])
quads=[ecken_ordnen(q,(np.cos(w),np.sin(w))) for q in quads]
cent=np.array([q.mean(0) for q in quads])
# Raster 3x3 bestimmen: nach y in Zeilen (Achse entlang der Zeilen ist schräg) -> Zeilen über Projektion auf Normale
order=np.argsort(cent[:,1]+0*cent[:,0])
# robuster: Hauptrichtung der Zeilen aus PCA der Punkte nach Entfernen der Spaltenverschiebung
rows=[]; rest=list(range(9))
for _ in range(3):
  # obere Zeile: 3 Punkte mit kleinstem (y - k*x), k aus Gesamtneigung
  k=np.polyfit(cent[:,0],cent[:,1],1)[0]
  rest.sort(key=lambda i:cent[i,1]-k*cent[i,0]); row=sorted(rest[:3],key=lambda i:cent[i,0]); rows.append(row); rest=rest[3:]
grid=[i for r in rows for i in r]
# Homographie: ideale Ebene (Fenster 70x60, Abstand 170/90) -> Bild, aus allen 36 Ecken
ideal=[]; img=[]
for r in range(3):
  for c in range(3):
    x=c*170; y=r*90; ideal+= [[x,y],[x+70,y],[x+70,y+60],[x,y+60]]; img+=quads[grid[r*3+c]].tolist()
H,_=cv2.findHomography(np.float32(ideal),np.float32(img))
err=np.linalg.norm(cv2.perspectiveTransform(np.float32([ideal]),H)[0]-np.float32(img),axis=1)
print('Raster passt: mittl. Eckfehler %.1f px, max %.1f px'%(err.mean(),err.max()))
# Plattenbereich übernehmen (Differenz), Rest Original
diff=np.abs(ed-base).sum(2).astype(np.float32); pm=(cv2.GaussianBlur(diff,(15,15),0)>80).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(pm,cv2.MORPH_OPEN,np.ones((15,15),np.uint8)))
k=1+np.argmax(st[1:,4]); mk=(lab==k).astype(np.uint8)*255; mk=cv2.dilate(mk,np.ones((21,21),np.uint8)); mk=cv2.GaussianBlur(mk,(21,21),0)[...,None]/255.
out=(ed*mk+base*(1-mk)).astype(np.uint8)
Image.fromarray(out).save('koffer_frei.png')
# Gravur-Ebene in idealen Koordinaten (Ursprung verschoben), Zeichen in den Lücken
OX,OY,W,Hh=60,40,170*2+70+120,90*2+60+80
lay=Image.new('RGBA',(W,Hh),(0,0,0,0)); d=ImageDraw.Draw(lay); fnt='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
F=ImageFont.truetype(fnt,46); Sm=ImageFont.truetype(fnt,24); L=ImageFont.truetype(fnt,44)
ops=[('−','='),('+','=')  ,('+','=')]
def eng(xy,t,f,anchor='mm',col=(55,38,12,245)):
  d.text((xy[0]+1,xy[1]+2),t,font=f,fill=(245,220,160,140),anchor=anchor); d.text(xy,t,font=f,fill=col,anchor=anchor)
for r in range(3):
  for c in range(3):
    x=OX+c*170; y=OY+r*90
    eng((x+73,y-4),'2',Sm,'la')
    if c<2: eng((x+70+50+4,y+30),ops[r][c],F)
d.rounded_rectangle((OX-2,OY-2,OX+72,OY+62),6,outline=(255,215,120,255),width=5)
d.text((OX+35,OY+30),'z',font=L,fill=(250,240,215,255),anchor='mm'); d.text((OX+170+35,OY+30),'x',font=L,fill=(250,240,215,255),anchor='mm')
T=np.array([[1,0,-OX],[0,1,-OY],[0,0,1]],float); M=H@T
warp=cv2.warpPerspective(np.array(lay),M,(out.shape[1],out.shape[0]),flags=cv2.INTER_CUBIC)
al=warp[...,3:4]/255.; res=(warp[...,:3]*al+out*(1-al)).astype(np.uint8)
Image.fromarray(res).save('mock_frei.jpg',quality=92)
zones=[quads[grid[i]].round(1).tolist() for i in range(9)]
json.dump({'felder':zones,'homographie':H.tolist()},open('zonen_frei.json','w'))
print('Fenstergröße (px, ca.):',[round(np.ptp(np.array(z)[:,0])) for z in zones])
