# Teile auf flachem, einfarbigem Grund freistellen (Farbabstand in Lab, weicher Rand, Hintergrund aus den Rändern geschätzt).
# Aufruf: python3 teile_freistellen.py staender balken schale  ->  <name>.png wird zu <name>_frei.png (zugeschnitten).
# Aus der Probeseite Bewegung des Gegentranks (16.11.2026). Für feine Ketten und Löcher besser als ein Freistell-Modell.
import sys, numpy as np, cv2
from PIL import Image
def key(src, dst, t1=10, t2=26):
    im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    h, w, _ = im.shape
    rand = np.concatenate([im[:20].reshape(-1,3), im[-20:].reshape(-1,3), im[:, :20].reshape(-1,3), im[:, -20:].reshape(-1,3)])
    bg = np.median(rand, axis=0)
    lab = cv2.cvtColor((im/255).astype(np.float32), cv2.COLOR_RGB2LAB)
    bgl = cv2.cvtColor((bg.reshape(1,1,3)/255).astype(np.float32), cv2.COLOR_RGB2LAB)[0,0]
    # lokaler Hintergrund (Verlauf) per starkem Blur der Hintergrundpixel
    d = np.linalg.norm(lab - bgl, axis=2)
    a = np.clip((d - t1) / (t2 - t1), 0, 1)
    # Farbe entsättigen am Rand: Hintergrund herausrechnen
    al = a[..., None]
    fg = np.where(al > 0.01, (im - (1 - al) * bg) / np.maximum(al, 0.01), im)
    fg = np.clip(fg, 0, 255)
    out = np.dstack([fg, a * 255]).astype(np.uint8)
    o = Image.fromarray(out, 'RGBA')
    o = o.crop(o.getbbox())
    o.save(dst)
    print(dst, o.size, 'bg', bg.round())
for n in sys.argv[1:]:
    key(n + '.png', n + '_frei.png')
