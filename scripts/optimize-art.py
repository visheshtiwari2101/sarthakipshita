from pathlib import Path
from PIL import Image
root=Path('public/art')
for name,width in [('canopy',820),('grove',480),('meadow',800)]:
    image=Image.open(root/(name+'.webp')).convert('RGBA')
    image.thumbnail((width,round(image.height*width/image.width)),Image.Resampling.LANCZOS)
    image.save(root/(name+'-small.webp'),'WEBP',quality=90,method=4)
