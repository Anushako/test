"""Render episodes 2-4: previews, contact sheets, hi-res PNGs and PDFs.
usage: build2.py preview [EP ...] | pdf [EP ...]"""
import sys, os, asyncio
sys.path.insert(0, "/home/claude/sithara")
from eps import EPISODES
from eps2 import EPISODES2
EPISODES = {**EPISODES, **EPISODES2}
from playwright.async_api import async_playwright
from PIL import Image

FONTS = "/home/claude/fonts/node_modules/@fontsource"
OUT = "/home/claude/sithara/ep"
os.makedirs(OUT, exist_ok=True)
CSS = f"""<style>
@font-face{{font-family:'Patrick Hand';src:url('{FONTS}/patrick-hand/files/patrick-hand-latin-400-normal.woff2');}}
@font-face{{font-family:'Cabin Sketch';font-weight:400;src:url('{FONTS}/cabin-sketch/files/cabin-sketch-latin-400-normal.woff2');}}
@font-face{{font-family:'Cabin Sketch';font-weight:700;src:url('{FONTS}/cabin-sketch/files/cabin-sketch-latin-700-normal.woff2');}}
body{{margin:0}}
</style>"""

mode = sys.argv[1] if len(sys.argv) > 1 else "none"
eps = sys.argv[2:] or list(EPISODES)


def write(ep):
    files = []
    for i, (name, fn) in enumerate(EPISODES[ep]):
        pid = f"{ep[:2].lower()}{name.lower()}"
        svg, html = fn(pid)
        root = (f'<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; '
                f'background: #fbf8f1">{svg}{html}</div>')
        f = f"{OUT}/{ep}-{name}.html"
        open(f, "w").write(f"<!doctype html><html><head><meta charset='utf-8'>{CSS}</head><body>{root}</body></html>")
        files.append(f)
    return files


async def shoot(files, scale):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1080}, device_scale_factor=scale)
        for f in files:
            await pg.goto("file://" + f)
            await pg.wait_for_timeout(350)
            await pg.screenshot(path=f.replace(".html", f"@{scale}.png"))
        await b.close()


if __name__ == "__main__":
  for ep in eps:
      files = write(ep)
      if mode == "preview":
          asyncio.run(shoot(files, 1))
          ims = [Image.open(f.replace(".html", "@1.png")).resize((540, 540)) for f in files]
          sheet = Image.new("RGB", (1620, 1080), "white")
          for i, im in enumerate(ims):
              sheet.paste(im, ((i % 3) * 540, (i // 3) * 540))
          sheet.save(f"{OUT}/{ep}-sheet.png")
      else:
          from reportlab.pdfgen import canvas
          asyncio.run(shoot(files, 2))
          titles = {"E2-Rain-Check": "Rain Check", "E3-The-Bank-Call": "The Bank Call",
                    "E4-Nannas-Famous-Pappu": "Nanna's Famous Pappu", "E5-Nap-Time": "Nap Time",
                    "E6-Monkey-Business": "Monkey Business"}
          pdf = f"/home/claude/sithara/Sithara-{ep}.pdf"
          c = canvas.Canvas(pdf, pagesize=(540, 540))
          c.setTitle(f"Sithara the Secret Superhero – {titles[ep]}")
          for f in files:
              im = Image.open(f.replace(".html", "@2.png")).convert("RGB").resize((1800, 1800), Image.LANCZOS)
              jp = f.replace(".html", ".jpg")
              im.save(jp, quality=85, optimize=True)
              c.drawImage(jp, 0, 0, 540, 540)
              c.showPage()
          c.save()
          print(pdf, os.path.getsize(pdf) // 1024, "KB")
  print("done")
