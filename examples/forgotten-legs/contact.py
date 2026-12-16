"""contact.py <part> [perscene] : several frames per scene, 10 wide."""
import sys, os
P = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
only = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
os.chdir(f'/home/claude/today/p{P}')
sys.path[:0] = [os.getcwd(), '/home/claude/today', '/home/claude/shorts-engine']
import importlib
m = importlib.import_module('p' + P)
import engine as E, traceback
from PIL import Image, ImageDraw
from multiprocessing import Pool
def f(a):
    k, t = a
    try: im = E.frame(t)
    except Exception: traceback.print_exc(); im = Image.new('RGB', (1080, 1920), (255, 0, 0))
    im = im.resize((270, 480)); ImageDraw.Draw(im).text((6, 4), f'S{k} {t:.1f}', fill=(255, 0, 0)); return im
ts = []
for k in (only or range(1, len(E.SCENES) + 1)):
    a, b = E.BOUNDS[k - 1], E.BOUNDS[k]
    ts += [(k, a + (b - a) * (i + 0.5) / n) for i in range(n)]
with Pool(2) as p: ims = p.map(f, ts, chunksize=n)
cols = 7; per = cols * 4
for s in range(0, len(ims), per):
    part = ims[s:s + per]
    sh = Image.new('RGB', (cols * 270, (len(part) + cols - 1) // cols * 480))
    for i, im in enumerate(part): sh.paste(im, (i % cols * 270, i // cols * 480))
    sh.save(f'/tmp/c{P}_{s // per}.jpg', quality=85)
print(len(ims), 'frames', (len(ims) + per - 1) // per, 'sheets')
