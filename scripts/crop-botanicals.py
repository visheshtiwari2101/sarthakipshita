from PIL import Image
from pathlib import Path
root=Path('public/art')
im=Image.open(root/'garden-elements.webp').convert('RGBA')
for name,box in {'jasmine':(600,0,950,500),'garland':(640,500,900,1024),'parrots':(1040,510,1536,1024)}.items():
    crop=im.crop(box)
    bounds=crop.getchannel('A').point(lambda p: 255 if p>48 else 0).getbbox()
    if bounds: crop=crop.crop(bounds)
    crop.save(root/(name+'.webp'),'WEBP',quality=92,method=3)

spray=Image.open(root/'bougainvillea.webp').convert('RGBA')
spray.thumbnail((240,240))
spray.save(root/'flower-spray.webp','WEBP',quality=92,method=3)
