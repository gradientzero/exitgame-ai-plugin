# Beispiel aus Bildtest A (Skill escape-game-bilder, Schritt 4): Felder in eine vorgegebene Platte einpassen.
# Feste Dateinamen des Bildtests (basis_4zu3.jpg, seedream3.png, diffmask.png); vor Gebrauch anpassen.
# Ecken nach Schritt 4.3 (Winkel um den Mittelpunkt, Beginn mit der Kante in Zeilenrichtung).
# Die Zeichen (Hochzahl, Rechenzeichen) zeichnet Pillow hier nur in die Vorschau; das Bild fürs Spiel
# (koffer_schloss3.png) enthält keine Zeichen, im Spiel setzt sie das Programm (Feste Regel 1).
import cv2, numpy as np, json
from PIL import Image, ImageDraw, ImageFont

def ecken_ordnen(q, richtung=(1.0, 0.0)):
  """Ecken ol, or, ur, ul: nach Winkel um den Mittelpunkt sortieren (im Bild im Uhrzeigersinn),
  dann mit der Kante beginnen, die am stärksten in Zeilenrichtung zeigt (Schritt 4.3)."""
  q = np.asarray(q, float); c = q.mean(0)
  q = q[np.argsort(np.arctan2(q[:, 1] - c[1], q[:, 0] - c[0]))]
  r = np.asarray(richtung, float); r = r / np.linalg.norm(r)
  kanten = [q[(i + 1) % 4] - q[i] for i in range(4)]
  i = int(np.argmax([np.dot(k, r) / np.linalg.norm(k) for k in kanten]))
  return np.roll(q, -i, axis=0)

base=np.array(Image.open('basis_4zu3.jpg').convert('RGB')); ed=np.array(Image.open('seedream3.png').convert('RGB'))
# 1) Platte finden: Unterschiedsmaske zwischen Ergebnis und Ausgangsbild (Schritt 3, „bearbeiten“)
m=cv2.imread("diffmask.png",0)
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); c=max(cs,key=cv2.contourArea)
hull=cv2.convexHull(c); peri=cv2.arcLength(hull,True)
for eps in np.linspace(0.01,0.08,30):
  ap=cv2.approxPolyDP(hull,eps*peri,True)
  if len(ap)==4: break
quad=ecken_ordnen(ap.reshape(4,2)).astype(np.float32)  # ol, or, ur, ul
print('Ecken der Platte:',quad.round().tolist(), 'Fläche',cv2.contourArea(c))
# 2) Nur Plattenbereich aus KI-Bild, Rest Original
mask=np.zeros(m.shape,np.uint8); cv2.fillConvexPoly(mask,cv2.convexHull(quad.astype(np.int32)).reshape(-1,2),255)
mask=cv2.dilate(mask,np.ones((25,25),np.uint8)); mask=cv2.GaussianBlur(mask,(21,21),0)[...,None]/255.
out=(ed*mask+base*(1-mask)).astype(np.uint8)
# 3) Flache Ebene 540x270: Fenster (Bild) und, getrennt davon, Zeichen (nur Vorschau)
W,H=540,270; lay=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(lay)
zei=Image.new('RGBA',(W,H),(0,0,0,0)); dz=ImageDraw.Draw(zei)
fnt='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; F=ImageFont.truetype(fnt,40); S=ImageFont.truetype(fnt,22)
rows=[('−','='),('+','='),('+','=')]; fw,fh=70,58; xs=[45,235,425]; ys=[30,105,180]; felder=[]
for r,(o1,o2) in enumerate(rows):
  for ci,x in enumerate(xs):
    y=ys[r]; dr.rounded_rectangle((x,y,x+fw,y+fh),7,fill=(22,16,10,255)); felder.append((x,y,fw,fh))
    dr.rounded_rectangle((x,y,x+fw,y+fh),7,outline=(70,50,25,255),width=4)
    dz.text((x+fw+6,y-2),'2',font=S,fill=(70,48,18,235))
  for ci,o in enumerate((o1,o2)):
    cx=(xs[ci]+fw+xs[ci+1])/2+12; dz.text((cx,ys[r]+fh/2),o,font=F,fill=(70,48,18,235),anchor='mm')
def gravur(ebene):
  # Gravur-Licht: helle Kante versetzt
  a=np.array(ebene.copy()); a[...,:3]=[235,205,140]; a[...,3]=(a[...,3]*0.45).astype(np.uint8); hi=Image.fromarray(a)
  L=Image.new('RGBA',(W,H),(0,0,0,0)); L.alpha_composite(hi,(1,2)); L.alpha_composite(ebene); return L
# auf Plattenfläche einpassen (Platte = ganze Ebene, mit 7 % Innenrand)
mg=0.07; src=np.float32([[-W*mg,-H*mg],[W*(1+mg),-H*mg],[W*(1+mg),H*(1+mg)],[-W*mg,H*(1+mg)]])
M=cv2.getPerspectiveTransform(src,quad)
def einpassen(ebene,grund):
  warp=cv2.warpPerspective(np.array(ebene),M,(grund.shape[1],grund.shape[0]),flags=cv2.INTER_CUBIC)
  al=warp[...,3:4]/255.; return (warp[...,:3]*al+grund*(1-al)).astype(np.uint8)
res=einpassen(gravur(lay),out)
Image.fromarray(res).save('koffer_schloss3.png')   # fürs Spiel: ohne Zeichen
vor=einpassen(gravur(zei),res)                     # nur Vorschau: mit Zeichen
# 4) Felder als Eingabeflächen in Bildkoordinaten (Vierecke) für flaechen.json
zones=[cv2.perspectiveTransform(np.float32([[[x,y],[x+w,y],[x+w,y+h],[x,y+h]]]),M)[0].round(1).tolist() for x,y,w,h in felder]
json.dump({'platte':quad.tolist(),'felder':zones},open('zonen.json','w'))
# Vorschau mit Eingabe-Beispiel
pv=Image.fromarray(vor).convert('RGBA'); d2=ImageDraw.Draw(pv); LF=ImageFont.truetype(fnt,36)
z=np.array(zones[0]); d2.polygon([tuple(p) for p in z],outline=(255,215,120,255),width=4)
d2.text(tuple(z.mean(0)),'z',font=LF,fill=(240,225,190,255),anchor='mm')
pv.convert('RGB').save('mock3.jpg',quality=92); print('ok')
