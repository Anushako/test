# Nobody Told Amma: daily post runbook

This branch (`nobodytoldamma`) holds everything the daily drafting agent needs for the Instagram account **@nobodytoldamma**: the drawing code, finished Sithara episodes, and the media for each post. Files under `posts/` are served publicly from `https://raw.githubusercontent.com/Anushako/test/nobodytoldamma/...` so Buffer can fetch them.

## Hard rules

- **Never publish directly.** Create every Buffer post with `saveToDraft: true`. Never use `shareNow` or `shareNext`, and never edit or delete a post that is already scheduled or sent.
- **Weekly flow (Anusha's call, 2026-12-07):** one run a week, **Sunday morning**. Anusha schedules posts in Buffer herself during the week. Anything she leaves in Buffer drafts is approved; the Sunday run schedules those leftovers (see *Weekly flow* below). It never schedules drafts it made in the same run. Anything she deleted stays deleted; any caption she edited is kept as she left it.
- **Two posts per day** (Anusha's call, from 2026-12-04), drawn in the Sunday batch for the coming Monday–Sunday: one for **1:00 p.m. Asia/Kolkata** and one for **8:00 p.m. Asia/Kolkata**. One draft per slot, never more.
- Buffer's plan allows 10 scheduled posts at a time. At two a day that fills up fast if Anusha schedules ahead; if `create_post` fails on a limit, stop and tell her.
- Buffer organization "My organization" `6b0e712df5182f5708fcee84`, Instagram channel `nobodytoldamma` `6b0e72998541f09ecb051a70` (business account).
- Instagram images must be JPEG, 1080×1080. Reels: MP4, 1080×1920, H.264.
- No real people, brands or copyrighted characters. Exception: when Anusha's idea note OKs a brand name (e.g. "Google", 2026-12-12), say the name in the text and caption, but never draw its logo, colours or pages. No medical or sleep-safety advice. Keep it kind: the joke is on the situation, never on the baby or on other moms.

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

**Reels only, two a day (Anusha, 2026-12-20: "Keep reels itself": no switch to carousels on 2026-12-21; the weekday carousel table below is retired).** **Slot times from 2026-12-22 (Anusha, 2026-12-20): 1 p.m. and 5 p.m.** The 8 p.m. slot lost to 1 p.m. two weeks running (avg reach 230 vs 607, 1 share vs 17), so the second slot moves to 5 p.m. as a test; folders for it are `posts/YYYY-MM-DD-5pm/`. Anusha's own ideas take the **1 p.m.** slot (now the strongest). Read "8 p.m." below as "the second slot".

**Was: Launch phase, until Sunday 2026-12-20: Reels only, two a day, for reach.** Every post is a Reel. **Sithara Saturday is paused** (see below), so every slot on every day is a "Nobody told me" comic. Keep the panels too, in the same `posts/` folder. From 2026-12-21, the **8 p.m.** slot switches to the table below and the **1 p.m.** slot stays a "Nobody told me" Reel, unless Anusha has said otherwise; mention the switch in that run's summary along with how Reels performed.

**The two daily slots:**
- **8 p.m.** (prime slot): draw it first; it gets the oldest unused idea. (Saturdays too, while Sithara is paused.)
- **1 p.m.**: a "Nobody told me" Reel from the next idea in line.
- Don't put two posts on the same theme on one day (two bathroom jokes, two 3 a.m. bed jokes, two Nanna-blame jokes). If the next idea clashes with the other slot's idea, take the one after it and leave the clashing one in place for another day.

| Day | Post |
|---|---|
| Sunday | "Nobody told me" comic (carousel) |
| Monday | "Nobody told me" comic (carousel) |
| Tuesday | **Reel** |
| Wednesday | "Nobody told me" comic (carousel) |
| Thursday | "Nobody told me" comic (carousel) |
| Friday | **Reel** |
| Saturday | ~~Sithara Saturday~~ paused: "Nobody told me" comic |

Check `log.md` and Buffer `list_posts` for this channel first, **slot by slot**: if a draft or post already exists for a slot, skip that slot and say so; draw only the missing ones.

### Sithara Saturday: PAUSED
**Anusha, 2026-12-04: "halt on Sithara… we'll just do Nobody Told Amma."** Don't post, draw or schedule any Sithara episode, on any day, until Anusha says to restart; every slot is a "Nobody told me" comic instead. Baby Sithara still appears in the mom comics as an ordinary baby (no superpowers, no cape). Leave `episodes/sithara/` and the Sithara ideas untouched. The notes below apply only once she restarts the series.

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
Draw a new 3–4 panel comic (either kind), then build the silent Reel in the batch folder and add sound into `posts/`:
`python3 /home/claude/sithara/reel.py /home/claude/sithara/batch/<folder>/silent.mp4 "<short title>" p1.png p2.png p3.png --end /home/claude/sithara/nobodytoldamma-profile.png`
`python3 /home/claude/sithara/sound.py /home/claude/sithara/batch/<folder>/silent.mp4 posts/<folder>/reel.mp4 --panels 3 [--per 2.6] [--cue T:EFFECT ...]`
The title sits above the panels. Use `--per 2.6` for quick gags with many panels, and give `sound.py` the same panel count (it works out `--per` from the video length) so the sounds line up. Hook: the first panel must make sense on its own in under 2 seconds.

**Every Reel gets sound (Anusha's pick, 2026-12-13: "Use the music one").** `sound.py` adds an original, synthesised soundtrack: a light ukulele-style tune plus comic effects. By default that's a soft whoosh at each panel change, a "ba-dum-tss" 0.9 s into the last panel and a ding on the follow card. Add 1–2 effects that fit the comic with `--cue T:EFFECT`, timed to the panel where it happens (panel k starts at (k−1) × per seconds). Available effects: `pop` (a word appears), `boing` (stretch or bounce), `clang` (utensils), `tear` (paper rips), `snore`. Don't add music or sounds from anywhere else. Check that `ffprobe` shows both a video and an audio stream before uploading. The ready-made Reels in `posts/spare/` and older posts are silent: when reusing a spare, make a sound version in its new folder with `sound.py` (never overwrite the original).

### Single comics
An idea marked "single comic" is ONE square panel with everything in it, not a strip. During the Reels-only phase, turn it into a Reel with `reel.py` and just that one panel, `--per 4.5` (a slow push-in), then `sound.py` with `--panels 1 --per 4.5`.

### Where ideas come from
1. Anusha's ideas come first, **drawn in her words** (Anusha, 2026-12-12: "I want them to be my ideas more than your inputs"). Keep her structure, lines and punchline, fix spelling only, and build the caption from her own line. Don't add twists, extra panels, new jokes or lines of your own; when she gives only a line, use it as the text and draw the situation plainly. Change only what a rule requires (no medical advice, no logos, nothing exposed, no choking hazards, "No. 1" not "#1" in captions), and name each such change in the Sunday message. **Obvious exaggeration is fine** (Anusha, 2026-12-13: nails "back by evening" is "exaggerated so it's ok to say so"): when her joke overstates something for comic effect, say and draw it as she wrote it. Don't soften it, make it "realistic", or flag it in the message. This doesn't override the safety rules above. If the Projects tool is available, read the project doc `claude/nobodytoldamma-ideas.md` and take the oldest idea under "Your ideas"; when done, move it to "Used" with the date. Otherwise use `ideas.md` in this branch the same way.
2. If she has none, use the backup ideas, then invent new ones. Never repeat a topic already in `log.md`.
3. At two a day the bank empties fast. When fewer than 10 unused ideas are left (hers + backup "Nobody told me" ideas, not counting Sithara), say so in the run message and ask Anusha for more. Invented ideas must still be specific and true-to-life; a generic "moms are tired" joke is not good enough.

## Weekly flow (Sunday run, from 2026-12-13)

Anusha wants to touch this once a week. **One scheduled task** ("Nobody Told Amma Sunday run", 7:35 a.m. Asia/Kolkata every **Sunday**) runs it. Nothing runs Monday–Saturday; Anusha schedules posts in Buffer herself during the week. (History: on 2026-12-06 a planned Sat/Wed scheduler task didn't exist, so both Reels that day stayed drafts and never posted. On 2026-12-07 Anusha scheduled 7–12 Dec herself and moved the weekly run to Sunday.)

Buffer allows **10 scheduled posts at a time**, so a week of 14 can't all be scheduled at once. Anusha tops up midweek. Whatever she leaves in drafts is picked up on Sunday.

**Never schedule a draft that is less than 3 days old** (Anusha hasn't had a chance to review it), even if it is logged as a weekly-batch draft. **2026-12-20:** Anusha started the Sunday run early (00:42 IST) and it finished all three steps; drafts for 22–27 Dec are logged "weekly batch made 2026-12-20 early". The 7:35 a.m. run on 2026-12-20 should do nothing (no scheduling, no review, no drawing, no message). Next normal run: Sunday 2026-12-27.

Each Sunday run does three things, in this order:

**1. Schedule the remaining approved Reels** (Today's slots come first, because 1 p.m. is a few hours away.)
- Match this channel's Buffer drafts against `log.md`. Only drafts logged as weekly-batch drafts from an earlier run (or ones Anusha asked to have scheduled) count. A logged id that's gone from Buffer was deleted by Anusha: append "skipped: deleted by Anusha" and never recreate it.
- Count scheduled posts first; never exceed 10.
- Draft whose slot is still in the future: schedule it at its logged slot time with `edit_post` (`saveToDraft: false`, `mode: "customScheduled"`, `dueAt` = `YYYY-MM-DDT13:00:00+05:30` or `T20:00:00+05:30`). Send no text, assets or metadata, so her edits are kept.
- Draft whose slot has passed ("missed"): move it, oldest first, into the earliest empty slot from today on (today 1 p.m. if still at least 30 minutes away, then today 8 p.m., then Monday…), keeping its text and media, and schedule it there the same way. No two same-theme posts on one day.
- `get_post` to confirm each is `scheduled` at the right time. In `log.md`, append "scheduled YYYY-MM-DD by Sunday run" (or "moved to YYYY-MM-DD 1 p.m./8 p.m.", plus a row under the new date). Commit and push.
- If today's slots are still empty (no approved Reel left), leave them empty and say so in the message.

**2. Review last week's performance** (Engagement loop below). Run it before drawing, so the review steers the new Reels.

**3. Create next week's Reels (Monday–Sunday)**
1. Plan 14 slots, minus any already filled in step 1. Use ready-made Reels first (`posts/spare/`: Anusha asked for these, so put them in this batch). Then Anusha's own ideas take the 8 p.m. slots (oldest first); backups fill the rest, preferring what's working. No two same-theme posts on one day, and keep near-duplicates a few days apart. Sithara stays paused.
2. Draw them (parallel sub-agents are fine: each draws into `/home/claude/sithara/batch/<folder>/` and never touches git or Buffer). Look at every panel yourself before uploading.
3. Copy into `posts/<folder>/`, commit, push, check every media URL returns 200, create one Buffer **draft** per slot (never schedule these), log each id in `log.md` with "weekly batch made YYYY-MM-DD", push again. Move used ideas to "Used" in the ideas doc.
4. Send Anusha ONE message:
   - what step 1 scheduled or moved, and anything she should know;
   - the weekly report (under 12 lines);
   - the week's table (day, slot, title, one-line premise);
   - "These are drafts in Buffer. Delete any you don't want or edit captions, then schedule them (Buffer takes 10 at a time, so top up midweek). Anything still in drafts next Sunday gets scheduled then; a slot that passes unscheduled moves to the next free slot."

   Send all the Reels with SendUserFile, plus one push notification with the headline.
5. If fewer than 14 ideas will be left for the following week, say so and ask for more.

If a step fails, retry once, then stop and notify Anusha with exactly what failed. Never `shareNow`/`shareNext`, never touch any other post or channel, never delete anything.

## Engagement loop: weekly review of what's working and what isn't

- `performance.md` holds the running history. Read its **What's working** section every day before choosing an idea: when two ideas are equally good, pick the one closer to what's working.
- **Every Sunday run, step 2 (after scheduling the leftovers, before drawing):** review the last 7 days (Sunday–Saturday).
  1. `list_posts` for this channel, `status: ["sent"]`, the last 21 days, `includeMetrics: true`; also `get_aggregated_post_metrics` for the last 7 days vs the 7 days before. Metrics refresh about once a day, so posts from the last 24 hours are too new to judge: list them but don't rank them.
  2. Per post, record views, reach, average watch time (Reels), reactions, comments, shares, saves, follows and engagement rate. Tag each post with its traits: time slot (1 p.m. / 8 p.m.), topic, Amma comic vs Sithara, single comic vs strip, number of panels, Reel length, hook (first panel), caption question.
  2b. Compare the 1 p.m. and 8 p.m. slots (average reach, shares, follows), and say whether two a day is growing followers faster than one a day did or just splitting the same reach. If the 1 p.m. slot is clearly weaker after two weeks, suggest a different time or going back to one a day.
  3. Work out **what's working** (top 3 posts and the traits they share, with numbers) and **what isn't** (bottom 3, and the likely reason). Shares, saves and follows count more than likes: they're what spreads a new account. Don't call a pattern until at least 3 posts share the trait; with fewer, call it "early signal".
  4. **Act on it:** in the project doc `claude/nobodytoldamma-ideas.md`, move backup ideas that match the winners to the top and mark them ⭐, add 3 new ideas that build on the winners, and drop or rework ideas like the losers. Never reorder or edit "Your ideas" (Anusha's own); just say which of hers fit the pattern. If a format change would help (shorter Reels, more single comics, a different hook), note it in `performance.md` under **Try next week** and follow it.
  5. Update `performance.md` (metrics table, What's working, What's not, Try next week, follower count trend) and write the same weekly report to the project doc `claude/nobodytoldamma-weekly-report.md`, newest week on top.
  6. Send Anusha the weekly report as a message: followers gained, best and worst post with numbers, what's working, what isn't, and what changes next week. Keep it phone-sized (under 12 lines).
- If metrics can't be read (missing `insights:read` scope or an API error), say so in the message and carry on with drawing.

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

1. Never overwrite or delete anything already under `posts/` (scheduled posts still point at those files). Folders: the **8 p.m.** post goes in `posts/YYYY-MM-DD/`, the **1 p.m.** post in `posts/YYYY-MM-DD-1pm/`. If that folder already exists, add `-b` (e.g. `posts/YYYY-MM-DD-1pm-b/`).
   Save files there (`01.jpg`, `02.jpg`… or `reel.mp4`) plus `caption.txt`.
2. Commit and push to `nobodytoldamma` (`git -C /home/claude/test -c push.negotiate=true push origin nobodytoldamma`).
3. Check each URL returns HTTP 200: `https://raw.githubusercontent.com/Anushako/test/nobodytoldamma/posts/YYYY-MM-DD/01.jpg`.
4. `create_post`: `channelId` above, `schedulingType: "automatic"`, `saveToDraft: true`, `mode: "customScheduled"`, `dueAt: "YYYY-MM-DDT20:00:00+05:30"` (8 p.m. slot) or `"YYYY-MM-DDT13:00:00+05:30"` (1 p.m. slot), `text`: the caption, `metadata.instagram: {type: "post", shouldShareToFeed: true}` for images or `{type: "reel", shouldShareToFeed: true}` for a Reel, `assets`: `[{image: {url, metadata: {altText}}}, …]` or `[{video: {url}}]`. Alt text describes each panel in one sentence.
5. Append a row to `log.md` (date, type with the slot, e.g. "reel (draft for 1 p.m.)", title, Buffer post id) and push. One row per post.

## Caption style

Hook in the first line; 2–4 short lines in Amma's voice (warm, wry, a little sleep-deprived; an occasional Telugu word like *kanna* is fine); end with a question that invites moms to share their own story; then **at most 5 hashtags** (Instagram's limit per post and Reel since December 2025), always including `#nobodytoldamma`, e.g. `#nobodytoldamma #momlife #newmom #momcomics #indianmom`. Never write `#` before a number in captions (Instagram turns "#1" into a hashtag); write "No. 1". Sithara Saturday captions start with "Sithara Saturday 🦸‍♀️" and the episode name. Few emojis.

## Run summary

Sunday: the one message above, plus one push notification. Nothing runs on other days.
