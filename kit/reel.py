"""Turn square comic panels into a vertical, silent motion-comic Reel.

usage: python3 reel.py OUT.mp4 TITLE panel1.png panel2.png ... [--end /path/profile.png]
Each panel: 3.2 s with a slow push-in, 0.4 s crossfade. Ends on a 2.5 s follow card.
"""
import sys, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PAPER = (251, 248, 241)
INK = (42, 42, 42)
FONTS = "/home/claude/fonts/node_modules/@fontsource"


def font(size, sketch=False):
    import glob
    pat = "cabin-sketch/files/cabin-sketch-latin-700-normal.woff" if sketch else "patrick-hand/files/patrick-hand-latin-400-normal.woff"
    for f in glob.glob(f"{FONTS}/{pat}"):
        try:
            return ImageFont.truetype(f, size)
        except Exception:
            pass
    return ImageFont.load_default()


def base(title):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    f = font(64, sketch=True)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 150), title, font=f, fill=INK)
    h = "@nobodytoldamma"
    f2 = font(40)
    d.text(((W - d.textlength(h, font=f2)) / 2, 1700), h, font=f2, fill=(92, 92, 92))
    return im


def frame_with(panel, t, title):
    im = base(title)
    s = 1.0 + 0.05 * t
    size = int(1000 * s)
    p = panel.resize((size, size), Image.LANCZOS)
    off = (size - 1000) // 2
    p = p.crop((off, off, off + 1000, off + 1000))
    im.paste(p, (40, 440))
    ImageDraw.Draw(im).rectangle((40, 440, 1039, 1439), outline=INK, width=4)
    return im


def end_card(profile):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    if profile and os.path.exists(profile):
        pr = Image.open(profile).convert("RGB").resize((560, 560), Image.LANCZOS)
        m = Image.new("L", (560, 560), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 559, 559), fill=255)
        im.paste(pr, (260, 520), m)
    for txt, y, f in [("Nobody told you either?", 1180, font(64, True)), ("Follow @nobodytoldamma", 1290, font(56))]:
        d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=INK)
    return im


def main():
    args = sys.argv[1:]
    profile = None
    per_s = 3.2
    if "--per" in args:
        i = args.index("--per")
        per_s = float(args[i + 1])
        args = args[:i] + args[i + 2:]
    if "--end" in args:
        i = args.index("--end")
        profile = args[i + 1]
        args = args[:i] + args[i + 2:]
    out, title, panels = args[0], args[1], args[2:]
    tmp = tempfile.mkdtemp()
    imgs = [Image.open(p).convert("RGB") for p in panels]
    per, fade = int(per_s * FPS), int(0.4 * FPS)
    n = 0
    prev_last = None
    for k, pnl in enumerate(imgs):
        for i in range(per):
            fr = frame_with(pnl, i / per, title)
            if prev_last is not None and i < fade:
                fr = Image.blend(prev_last, fr, i / fade)
            fr.save(f"{tmp}/{n:05d}.jpg", quality=92)
            n += 1
        prev_last = frame_with(pnl, 1.0, title)
    ec = end_card(profile)
    for i in range(int(2.5 * FPS)):
        fr = Image.blend(prev_last, ec, min(1, i / fade)) if i < fade else ec
        fr.save(f"{tmp}/{n:05d}.jpg", quality=92)
        n += 1
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%05d.jpg",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", out], check=True)
    print(out, n / FPS, "s")


if __name__ == "__main__":
    main()
