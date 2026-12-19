from PIL import Image
from pathlib import Path
root = Path('public/art')
im = Image.open(root / 'ceremonies.webp').convert('RGBA')
for name, box in {
    'kalash': (20, 70, 505, 500),
    'haldi': (515, 95, 1015, 490),
    'dhol': (15, 515, 520, 1005),
    'fire': (1025, 500, 1535, 1018),
    'rings': (1025, 90, 1535, 495),
    'feast': (535, 560, 1015, 970),
}.items():
    crop = im.crop(box)
    alpha = crop.getchannel('A')
    bounds = alpha.point(lambda p: 255 if p > 48 else 0).getbbox()
    if bounds:
        crop = crop.crop(bounds)
    crop.save(root / f'{name}.webp', 'WEBP', quality=94, method=6)
im = Image.open(root / 'garden-accents.webp').convert('RGBA')
for name, box in {'bougainvillea': (0,0,885,887), 'parrot': (885,0,1774,887)}.items():
    crop = im.crop(box)
    bounds = crop.getchannel('A').point(lambda p: 255 if p > 48 else 0).getbbox()
    if bounds:
        crop = crop.crop(bounds)
    crop.save(root / f'{name}.webp', 'WEBP', quality=94, method=6)
