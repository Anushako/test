import asyncio
from playwright.async_api import async_playwright
names = "Main P2-Drive P3-Careful P4-Door P5-Bonk P6-Apologize P7-Police P8-Proud".split()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1080}, device_scale_factor=2)
        for n in names:
            await pg.goto(f"file:///home/claude/sithara/preview/{n}.html")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/sithara/hires/{n}.png")
        await b.close()
asyncio.run(main())
