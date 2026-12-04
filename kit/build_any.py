"""usage: python3 build_any.py MODULE SCALE  -> renders MODULE.PANELS to /home/claude/sithara/<MODULE>out/"""
import sys, os, asyncio, importlib
sys.path.insert(0, "/home/claude/sithara")
mod = sys.argv[1]
scale = int(sys.argv[2]) if len(sys.argv) > 2 else 1
PANELS = importlib.import_module(mod).PANELS
from build2 import CSS
from playwright.async_api import async_playwright
from PIL import Image
OUT = f"/home/claude/sithara/{mod}out"
os.makedirs(OUT, exist_ok=True)
files = []
for name, fn in PANELS:
    svg, html = fn(f"{mod[:3]}{name}")
    root = (f'<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; '
            f'background: #fbf8f1">{svg}{html}</div>')
    f = f"{OUT}/{name}.html"
    open(f, "w").write(f"<!doctype html><html><head><meta charset='utf-8'>{CSS}</head><body>{root}</body></html>")
    files.append(f)


async def shoot():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1080}, device_scale_factor=scale)
        for f in files:
            await pg.goto("file://" + f)
            await pg.wait_for_timeout(350)
            await pg.screenshot(path=f.replace(".html", f"@{scale}.png"))
        await b.close()
asyncio.run(shoot())
ims = [Image.open(f.replace(".html", f"@{scale}.png")).resize((540, 540)) for f in files]
rows = (len(ims) + 1) // 2
sheet = Image.new("RGB", (1080, 540 * rows), "white")
for i, im in enumerate(ims):
    sheet.paste(im, ((i % 2) * 540, (i // 2) * 540))
sheet.save(f"{OUT}/sheet.png")
if scale == 2:
    for k, f in enumerate(files, 1):
        im = Image.open(f.replace(".html", "@2.png")).convert("RGB").resize((1080, 1080), Image.LANCZOS)
        im.save(f"{OUT}/{k:02d}.png")
        im.save(f"{OUT}/{k:02d}.jpg", quality=90)
print("ok", OUT)
