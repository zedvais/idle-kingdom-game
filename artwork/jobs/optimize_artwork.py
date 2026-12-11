from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path('/Users/rafidchairullah/Work/Roblox/idle-kingdom-game/artwork')
OUT = ROOT / 'optimized'
PREVIEWS = ROOT / 'previews'
PREVIEWS.mkdir(exist_ok=True)

try:
    FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 14)
except OSError:
    FONT = ImageFont.load_default()


def source_files(folder):
    return sorted(p for p in (ROOT / folder).glob('*.png') if p.is_file())


def save_scene(path, folder):
    image = Image.open(path).convert('RGB')
    image.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
    target = OUT / folder / f'{path.stem}.jpg'
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, 'JPEG', quality=88, optimize=True, progressive=True)


def save_portrait(path):
    image = Image.open(path).convert('RGB')
    image = image.resize((512, 512), Image.Resampling.LANCZOS)
    target = OUT / 'portraits' / f'{path.stem}.jpg'
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, 'JPEG', quality=89, optimize=True, progressive=True)


def transparent_derivative(path, folder):
    image = Image.open(path).convert('RGBA')
    if folder in {'items', 'icons'}:
        alpha = image.getchannel('A')
        bounds = alpha.getbbox()
        if bounds and alpha.getextrema()[0] < 250:
            # Keep a small safety margin around generated transparent art.
            left, top, right, bottom = bounds
            mx = max(2, int((right - left) * 0.025))
            my = max(2, int((bottom - top) * 0.025))
            bounds = (max(0, left - mx), max(0, top - my), min(image.width, right + mx), min(image.height, bottom + my))
            image = image.crop(bounds)
        image.thumbnail((238, 238), Image.Resampling.LANCZOS)
        canvas = Image.new('RGBA', (256, 256), (0, 0, 0, 0))
        canvas.alpha_composite(image, ((256 - image.width) // 2, (256 - image.height) // 2))
        image = canvas
    else:
        image.thumbnail((256, 256), Image.Resampling.LANCZOS)
    target = OUT / folder / path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, 'PNG', optimize=True)


def contact_sheet(folder, columns, cell, suffix='.png'):
    paths = source_files(folder)
    image_w, image_h, label_h = cell
    rows = (len(paths) + columns - 1) // columns
    sheet = Image.new('RGB', (columns * image_w, rows * (image_h + label_h)), (18, 20, 20))
    draw = ImageDraw.Draw(sheet)
    for index, path in enumerate(paths):
        x = (index % columns) * image_w
        y = (index // columns) * (image_h + label_h)
        source = Image.open(path).convert('RGBA')
        source.thumbnail((image_w - 8, image_h - 8), Image.Resampling.LANCZOS)
        tile = Image.new('RGBA', source.size, (29, 31, 30, 255))
        tile.alpha_composite(source)
        px = x + (image_w - source.width) // 2
        py = y + (image_h - source.height) // 2
        sheet.paste(tile.convert('RGB'), (px, py))
        label = path.stem.replace('-', ' ')
        draw.text((x + 7, y + image_h + 3), label, fill=(211, 198, 164), font=FONT)
    target = PREVIEWS / f'{folder}-contact.jpg'
    sheet.save(target, 'JPEG', quality=88, optimize=True)
    return target


for name in source_files('scenes'):
    save_scene(name, 'scenes')
for name in source_files('portraits'):
    save_portrait(name)
for folder in ('items', 'icons', 'effects'):
    for name in source_files(folder):
        transparent_derivative(name, folder)

sheets = [
    contact_sheet('scenes', 5, (240, 160, 24)),
    contact_sheet('portraits', 5, (180, 180, 24)),
    contact_sheet('items', 6, (140, 140, 24)),
    contact_sheet('icons', 6, (140, 140, 24)),
]
optimized = [p for p in OUT.rglob('*') if p.is_file()]
print(f'Optimized files: {len(optimized)}')
print(f'Optimized size: {sum(p.stat().st_size for p in optimized) / 1048576:.1f} MB')
for path in sheets:
    print(f'Preview: {path} ({path.stat().st_size} bytes)')
