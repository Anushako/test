# Nobody Told Amma: daily post runbook

This branch (`nobodytoldamma`) holds everything the daily drafting agent needs for the Instagram account **@nobodytoldamma**: the drawing code, finished Sithara episodes, and the media for each post. Files under `posts/` are served publicly from `https://raw.githubusercontent.com/Anushako/test/nobodytoldamma/...` so Buffer can fetch them.

## Hard rules

- **Never publish.** Create every Buffer post with `saveToDraft: true`. Anusha reviews each draft in Buffer and schedules it herself. Never use `shareNow` or `shareNext`, and never edit a post that is already scheduled or sent.
- One post per day, drafted for **8:00 p.m. Asia/Kolkata** that same day.
- Buffer organization "My organization" `6b0e712df5182f5708fcee84`, Instagram channel `nobodytoldamma` `6b0e72998541f09ecb051a70` (business account).
- Instagram images must be JPEG, 1080×1080. Reels: MP4, 1080×1920, H.264.
- No real people, brands or copyrighted characters. No medical or sleep-safety advice. Keep it kind: the joke is on the situation, never on the baby or on other moms.

## Setup at the start of each run

```bash
# after add_repo Anushako/test (push) and cloning to /home/claude/test
git -C /home/claude/test fetch --depth=1 origin nobodytoldamma && git -C /home/claude/test checkout nobodytoldamma
mkdir -p /home/claude/sithara && cp /home/claude/test/kit/*.py /home/claude/sithara/
cp /home/claude/test/assets/profile.png /home/claude/sithara/nobodytoldamma-profile.png
mkdir -p /home/claude/fonts && cd /home/claude/fonts && npm init -y >/dev/null && npm install @fontsource/patrick-hand @fontsource/cabin-sketch
```

The code expects to live in `/home/claude/sithara` and renders with headless Chrome at `/usr/bin/google-chrome` through Python Playwright. Pillow, reportlab and ffmpeg are used too; install any that are missing.

## What to post: by weekday (Asia/Kolkata)

**Launch phase, until Sunday 2026-12-20: Reels only, every day, for reach.** Every post is a Reel, including Sithara Saturday (turn the episode's panels into a Reel with `reel.py`, `--per 2.6`). Keep the panels too, in the same `posts/` folder. From 2026-12-21, switch to the table below unless Anusha has said otherwise, and mention the switch in that run's summary along with how Reels performed.

| Day | Post |
|---|---|
| Sunday | "Nobody told me" comic (carousel) |
| Monday | "Nobody told me" comic (carousel) |
| Tuesday | **Reel** |
| Wednesday | "Nobody told me" comic (carousel) |
| Thursday | "Nobody told me" comic (carousel) |
| Friday | **Reel** |
| Saturday | **Sithara Saturday**: next unused episode |

Check `log.md` first. If today already has a draft, stop and report that.

### Sithara Saturday
Post the next episode folder under `episodes/sithara/` that is not in `log.md` and not on hold, in folder-number order. Upload its JPEGs in order as a carousel.

**On hold until Anusha confirms (skip them):**
- `01-the-car-door`: may need redrawing with Sithara in a car seat in the back.
- `03-nap-time`: shows a crib; she co-sleeps, so it may need the big bed instead.
- `05-the-bank-call`, `06-nannas-famous-pappu`: early drafts she hasn't approved.

When nothing is left that isn't on hold, draw a new 6-panel episode (cover from `panel1(pid, "<Episode name>", width)` + 5 story panels) using an idea tagged Sithara from the inbox, and mention the held episodes in the run summary.

Sithara rules: 18-month-old who can't talk; secret superhero nobody knows about; she always saves the day on purpose; every episode ends with her smirking at the reader (`eyes="smirk", brows="smirk", mouth="smirk"`) while Amma/Nanna are baffled or unaware. Set up a small visual clue early that shows she knew.

### "Nobody told me" comics
3–5 square panels about the funny, true, unglamorous side of new motherhood, from Amma's point of view. Panel 1 caption starts with "Nobody told me…"; the last panel is the punchline. `kit/launch.py` is the template (night tint, captions, handle tag on every panel). Amma, Nanna and baby Sithara appear as an ordinary family here (no superpowers).

### Reels
Draw a new 3–4 panel comic (either kind), then:
`python3 /home/claude/sithara/reel.py posts/YYYY-MM-DD/reel.mp4 "<short title>" p1.png p2.png p3.png --end /home/claude/sithara/nobodytoldamma-profile.png`
Reels are silent (Buffer can't add Instagram music); the title sits above the panels. Use `--per 2.6` for quick gags with many panels. Hook: the first panel must make sense on its own in under 2 seconds.

### Single comics
An idea marked "single comic" is ONE square panel with everything in it, not a strip. During the Reels-only phase, turn it into a Reel with `reel.py` and just that one panel, `--per 7` (a slow push-in), so the whole joke stays on screen long enough to read.

### Where ideas come from
1. Anusha's ideas come first. If the Projects tool is available, read the project doc `claude/nobodytoldamma-ideas.md` and take the oldest idea under "Your ideas"; when done, move it to "Used" with the date. Otherwise use `ideas.md` in this branch the same way.
2. If she has none, use the backup ideas, then invent new ones. Never repeat a topic already in `log.md`.

## Engagement loop: learn what works

- `performance.md` holds what's working. Read it before choosing today's idea: when two ideas are equally good, pick the one closer to a topic or format that's working.
- **Every Sunday run** (before drawing): `list_posts` for this channel, `status: ["sent"]`, the last 14 days, `includeMetrics: true`. For each post record reactions, comments, shares, saves, reach/impressions and plays where available, and an engagement rate ((reactions + comments + shares + saves) / reach). Update `performance.md`: the metrics table, **What's working** (top 3 topics/formats/hooks, with numbers), **What's not**, and **Try next week** (3 concrete ideas building on the winners). Lean the coming week toward winners, but never use the same topic more than twice in a week.
- Put a 3-line version of the findings in that run's summary for Anusha.
- If metrics need the `insights:read` scope and it's missing, say so in the summary and carry on.

## Characters (must stay on model)

- **Amma**: loose white T-shirt with a small heart, jeans, ponytail with hair tie, small bindi, hoop earrings. `amma_head`, `amma_bust`, `amma_body`, `amma_ponytail`, `amma_hold` (holding Sithara). Tired look: `eyes="tired"` plus messy hair strands (`launch.messy()`).
- **Nanna**: dark grey ringer T-shirt with white neck and sleeve trims, jeans, glasses, moustache, stubble. `tha_head`, `nanna_bust`, `nanna_full`.
- **Sithara**: 18-month-old, top-knot tuft, small bindi, white onesie with a star. She co-sleeps with Amma in the big bed (no crib) in the mom comics. `sithara_head`, `sithara_seated`, `sithara_lying`, `sithara_hero` (cape).
- Props in `kit.py` / `kit2.py`: sofa, window, TV, kitchen, high chair, crib, phone, balcony, monkey, tanker, vegetable cart and more. `eps.py` / `eps2.py` show full episodes built from them.

## Drawing and checking

- Each panel is a function returning `(svg_wrap(pid, inner), html)`; text lives in HTML overlays (`caption`, `balloon`, `pballoon`, `sfx`, `burst2`, `label`). Add `launch.handle_tag()` to every panel.
- Render previews with Playwright (see `build_launch.py`), then **look at every panel image** (Read the PNG) and fix: text cut off or overlapping, speech tails pointing at the wrong person, faces hidden, floating limbs, characters off model. Up to 3 fix rounds; if still not right, say so in the summary.
- Final images: render at 2× and downscale to 1080×1080 JPEG (quality 90).

## Publishing media and creating the draft

1. Never overwrite or delete anything already under `posts/` (scheduled posts still point at those files). If today's folder already exists, use `posts/YYYY-MM-DD-b/` instead.
   Save files to `posts/YYYY-MM-DD/` (`01.jpg`, `02.jpg`… or `reel.mp4`) plus `caption.txt`.
2. Commit and push to `nobodytoldamma` (`git -C /home/claude/test -c push.negotiate=true push origin nobodytoldamma`).
3. Check each URL returns HTTP 200: `https://raw.githubusercontent.com/Anushako/test/nobodytoldamma/posts/YYYY-MM-DD/01.jpg`.
4. `create_post`: `channelId` above, `schedulingType: "automatic"`, `saveToDraft: true`, `mode: "customScheduled"`, `dueAt: "YYYY-MM-DDT20:00:00+05:30"`, `text`: the caption, `metadata.instagram: {type: "post", shouldShareToFeed: true}` for images or `{type: "reel", shouldShareToFeed: true}` for a Reel, `assets`: `[{image: {url, metadata: {altText}}}, …]` or `[{video: {url}}]`. Alt text describes each panel in one sentence.
5. Append a row to `log.md` (date, type, title, Buffer post id) and push.

## Caption style

Hook in the first line; 2–4 short lines in Amma's voice (warm, wry, a little sleep-deprived; an occasional Telugu word like *kanna* is fine); end with a question that invites moms to share their own story; then 8–12 hashtags such as `#nobodytoldamma #newmom #momlife #motherhood #momcomics #parentinghumor #indianmom #firsttimemom #momsofinstagram`. Never write `#` before a number in captions (Instagram turns "#1" into a hashtag); write "No. 1". Sithara Saturday captions start with "Sithara Saturday 🦸‍♀️" and the episode name. Few emojis.

## Run summary

End each run with a short summary: what was drafted, for which time, the Buffer post id, and anything Anusha should check.
