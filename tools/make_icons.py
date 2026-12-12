"""Generate PWA icon PNGs at deploy time (repo itself stays text-only)."""
import glob
import os
from PIL import Image, ImageDraw, ImageFont


def find_font(size):
    for pat in ('/usr/share/fonts/**/NotoSansCJK-Bold*', '/usr/share/fonts/**/NotoSerifCJK-Bold*',
                '/usr/share/fonts/**/NotoSansTC*'):
        for c in sorted(glob.glob(pat, recursive=True)):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                continue
    return None


def make_icon(size, path):
    img = Image.new('RGB', (size, size), (11, 114, 133))
    d = ImageDraw.Draw(img)
    d.polygon([(0, size), (size, size), (size, int(size * 0.55))], fill=(20, 120, 79))
    font = find_font(int(size * 0.52))
    if font:
        d.text((size / 2, size * 0.44), '雅', font=font, fill='white', anchor='mm')
        small = find_font(int(size * 0.13))
        if small:
            d.text((size / 2, size * 0.80), 'IELTS', font=small, fill='white', anchor='mm')
    else:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(size * 0.22))
        d.text((size / 2, size / 2), 'IELTS', font=f, fill='white', anchor='mm')
    img.save(path, 'PNG')
    print('wrote', path)


if __name__ == '__main__':
    make_icon(192, 'icon-192.png')
    make_icon(512, 'icon-512.png')
    make_icon(512, 'icon-maskable-512.png')
    make_icon(180, 'apple-touch-icon.png')
