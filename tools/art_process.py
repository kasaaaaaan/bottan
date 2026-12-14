"""art/raw/ の がぞうを アプリ用に する： しろい はいけいを ぬく → きりぬく → 256px の WebP → img/<ID>.webp
つかいかた： python3 tools/art_process.py   （そのあと art.js と PROMPTS.md も こうしんされる）
ファイル名は ID（goods-apple.png）か、ほかと かぶらない 日本語名（りんご.png）。
"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import art_catalog as C

ROOT = C.ROOT; RAW = ROOT / 'art' / 'raw'; OUT = ROOT / 'img'
SIZE, PAD, THRESH = 256, 0.06, 40
KEY = (1, 254, 3)  # うめる いろ（えに つかわれない いろ）


def name_to_id():
    ids = {fid for rows in C.CATALOG.values() for _, fid, _ in rows}
    jp = {}
    for rows in C.CATALOG.values():
        for n, fid, _ in rows:
            jp.setdefault(n.replace(' ', ''), set()).add(fid)
    return ids, {n: next(iter(s)) for n, s in jp.items() if len(s) == 1}


def cut_background(img):
    rgb = img.convert('RGB'); w, h = rgb.size
    if img.mode in ('RGBA', 'LA') and img.getchannel('A').getextrema()[0] < 250:
        return img.convert('RGBA')  # もう すけている
    filled = rgb.copy()
    step = max(1, min(w, h) // 40)
    seeds = [(x, 0) for x in range(0, w, step)] + [(x, h - 1) for x in range(0, w, step)] + \
            [(0, y) for y in range(0, h, step)] + [(w - 1, y) for y in range(0, h, step)]
    for s in seeds:  # ふちから つながっている しろっぽい ところだけ ぬく（えの なかの しろは のこる）
        px = filled.getpixel(s)
        if px != KEY and min(px) > 200:
            ImageDraw.floodfill(filled, s, KEY, thresh=THRESH)
    key = Image.new('RGB', (w, h), KEY)
    diff = ImageChops.difference(filled, key).convert('L')
    alpha = diff.point(lambda v: 255 if v > 0 else 0)
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))  # ふちの しろい すじを けずって なめらかに
    out = img.convert('RGBA'); out.putalpha(alpha)
    return out


def fit(img):
    bbox = img.getchannel('A').point(lambda v: 255 if v > 16 else 0).getbbox()
    if bbox: img = img.crop(bbox)
    w, h = img.size; s = (SIZE * (1 - 2 * PAD)) / max(w, h)
    img = img.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    canvas = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    canvas.paste(img, ((SIZE - img.width) // 2, (SIZE - img.height) // 2), img)
    return canvas


def bump_sw():
    import re
    sw = ROOT / 'sw.js'; t = sw.read_text(encoding='utf-8')
    t = re.sub(r"const VERSION = 'v(\d+)';", lambda m: f"const VERSION = 'v{int(m.group(1)) + 1}';", t, count=1)
    sw.write_text(t, encoding='utf-8')


def main():
    ids, jp = name_to_id(); OUT.mkdir(exist_ok=True)
    done, skipped = [], []
    for f in sorted(RAW.iterdir()):
        if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'): continue
        stem = f.stem.strip()
        fid = stem if stem in ids else jp.get(stem.replace(' ', '').replace('　', ''))
        if not fid: skipped.append(f.name); continue
        img = fit(cut_background(Image.open(f)))
        img.save(OUT / f'{fid}.webp', 'WEBP', quality=86, method=6)
        done.append(f'{f.name} → img/{fid}.webp')
    ready = C.write_js(); C.write_md(ready)
    if done: bump_sw()
    print('\n'.join(done) or '(あたらしい がぞう なし)')
    if skipped: print('ID が わからない ファイル:', ', '.join(skipped))
    print(f'アプリで つかえる え: {len(ready)} 枚')


if __name__ == '__main__':
    main()
