# gold flash at the start of the collider, in the exact colour the pond ends with
import numpy as np
from PIL import Image
g=np.array([254,217,150.])
for f in range(1287,1308):
    a=np.asarray(Image.open(f'/tmp/fx/kst/s{f:04d}.jpg').convert('RGB'),float);w=max(0,1-(f-1287)/21)**1.4
    Image.fromarray((a+(g-a)*w).round().clip(0,255).astype('uint8')).save(f'/tmp/fx/fr57/s{f:04d}.jpg',quality=97,subsampling=0)
