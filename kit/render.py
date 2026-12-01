"""Render preview HTML files to PNG with headless Chrome."""
import sys, asyncio
from playwright.async_api import async_playwright


async def main(pairs):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1080})
        for src, out in pairs:
            await pg.goto("file://" + src)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=out, full_page=True)
        await b.close()

args = sys.argv[1:]
asyncio.run(main(list(zip(args[0::2], args[1::2]))))
