"""Render the chapter's original timeline. Requires Pillow; run from any folder."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FONT_DIR = Path('C:/Windows/Fonts')
def font(size, bold=False):
    return ImageFont.truetype(str(FONT_DIR / ('segoeuib.ttf' if bold else 'segoeui.ttf')), size)

ERAS = [
    ('01 / LIGHT BECOMES AN IMAGE', '#95602C', '#F5EBDD', [
        ('Before 1800', 'Optics and chemistry', 'Camera obscura and light-sensitive materials lay the foundations.'),
        ('1826–1827', 'Niépce preserves a camera image', 'The earliest surviving camera photograph; its exact date is debated.'),
        ('1839', 'Daguerreotype announced', 'A detailed, unique image on a silver-plated copper surface.'),
        ('1841', 'Talbot patents the calotype', 'One paper negative can produce many positive prints.'),
        ('1843', 'Anna Atkins begins British Algae', 'Cyanotypes bring photography into scientific book illustration.'),
        ('1851', 'Wet-collodion glass negatives', 'Fine detail and reproducible prints, with processing on the spot.'),
        ('1861', 'Three-colour demonstration', 'Maxwell and Sutton demonstrate a principle for recording colour.'),
        ('1870s–1880s', 'Gelatin dry plates', 'Prepared plates make photographic work easier to organise.'),
    ]),
    ('02 / PHOTOGRAPHY REACHES MORE PEOPLE', '#17685E', '#E3F1EC', [
        ('1888–1900', 'Kodak, roll film and the Brownie', 'Simpler cameras, processing services and lower entry costs.'),
        ('1907', 'Autochrome reaches the market', 'The Lumière brothers offer practical colour transparencies.'),
        ('1925', 'Leica I enters production', 'Compact 35 mm photography makes cameras easier to carry.'),
    ]),
    ('03 / COLOUR AND QUICKER RESULTS', '#9A3F57', '#F7E8ED', [
        ('1935–1936', 'Kodachrome', '1935: motion-picture film. 1936: 35 mm still-photography film.'),
        ('1947–1948', 'Instant photography', '1947: Land’s demonstration. 1948: the first Polaroid camera on sale.'),
    ]),
    ('04 / IMAGES BECOME DIGITAL AND CONNECTED', '#4D509C', '#ECECF8', [
        ('1975', 'Sasson’s digital-camera prototype', 'An experimental self-contained camera, not a consumer launch.'),
        ('1990s', 'Digital cameras reach buyers', 'Professional and consumer systems turn images into reusable files.'),
        ('2000', 'Sharp J-SH04 camera phone', 'An early example of photography joined to mobile communication.'),
        ('Late 2000s–2010s', 'The smartphone workflow', 'Capture, view, edit and share photographs on one handheld device.'),
    ]),
]

W, TOP, ROW, BAND = 1440, 255, 116, 58
H = TOP + sum(BAND + ROW * len(rows) + 28 for _, _, _, rows in ERAS) + 116
im = Image.new('RGB', (W, H), '#FAF9F5')
d = ImageDraw.Draw(im)
navy, muted = '#1C2C38', '#4B5B66'
d.text((72, 38), 'HISTORY OF PHOTOGRAPHY', font=font(21, True), fill='#17685E')
d.text((68, 77), 'From light to everyday life', font=font(58, True), fill=navy)
d.text((72, 161), 'A selective timeline of inventions, access and communication', font=font(28), fill=muted)
d.text((72, 207), 'Read down the arrow • Milestones are equally spaced, not to scale', font=font(21), fill=muted)
y = TOP
for label, colour, pale, rows in ERAS:
    d.rounded_rectangle((56, y, W - 56, y + BAND - 8), radius=12, fill=pale)
    d.text((78, y + 9), label, font=font(24, True), fill=colour)
    y += BAND
    for date, title, desc in rows:
        cx, cy = 337, y + 45
        d.line((cx, y - 8, cx, y + ROW + 8), fill=colour, width=5)
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=colour, outline='#FAF9F5', width=3)
        d.text((78, y + 27), date, font=font(23 if len(date) > 15 else 27, True), fill=colour)
        d.text((380, y + 15), title, font=font(30, True), fill=navy)
        d.text((380, y + 60), desc, font=font(22), fill=muted)
        y += ROW
    d.polygon([(326, y - 2), (348, y - 2), (337, y + 14)], fill=colour)
    y += 28
d.line((72, y + 15, W - 72, y + 15), fill='#D8DDD8', width=2)
d.text((72, y + 34), 'Processes overlap; adoption varies between places and communities.', font=font(23), fill=navy)
d.text((72, y + 71), 'Original graphic for Chapter 2 • Historical sources and full descriptions accompany the timeline.', font=font(20), fill=muted)
im.save(ROOT / 'photography-history-timeline.png', optimize=True)
print(f'Timeline: {W} × {H} pixels')

if __name__ == '__main__':
    import tempfile
    sheet = Image.new('RGB', (1200, 640), '#FAF9F5')
    for i, name in enumerate(['cameron-julia-jackson-1867.jpg', 'hine-little-spinner-1908.jpg', 'atkins-dictyota-atomaria-ca1853.jpg']):
        photo = Image.open(ROOT / name).convert('RGB')
        photo.thumbnail((380, 560))
        sheet.paste(photo, (i * 400 + (400 - photo.width) // 2, 25))
        ImageDraw.Draw(sheet).text((i * 400 + 18, 590), name.split('-')[0].title(), font=font(25), fill=navy)
    preview = Path(tempfile.gettempdir()) / 'chapter02-photo-preview.jpg'
    sheet.save(preview)
    print(f'Photo preview: {preview}')
