# Daily "In this town..." Shorts — runbook

Every day: one NEW two-part story. Part 1 posts at 12:00 and Part 2 at 18:00 (Europe/Vienna) as public YouTube Shorts on the
user's channel "buildly" (Composio connection `youtube`). Everything is in English. The user asked for this on 2026-12-08 and
explicitly approved public posting without review. There is **no background music** (user's request). Voice: free local Kokoro.

Repo: `prcicarmin-netizen/buildly`
- branch `shorts-engine`: this engine plus `STORIES.md` (log of stories already made, never repeat one)
- branch `shorts-videos`: today's finished files `part1.mp4`, `part2.mp4`, `meta.json` (force-replaced every day)

Public file links used by the upload tasks:
`https://raw.githubusercontent.com/prcicarmin-netizen/buildly/shorts-videos/<file>`

## A. Make the videos (render task, ~10:30)

1. **Get the engine.** If the repo isn't in this session yet, call the `add_repo` tool (owner `prcicarmin-netizen`, repo
   `buildly`, access `push`). Then:
   `git clone --depth 1 -b shorts-engine https://github.com/prcicarmin-netizen/buildly /home/claude/shorts-engine`
   and `cd /home/claude/shorts-engine && ./setup.sh` (downloads Kokoro from github.com, about 1 min).
2. **Invent the story** (read `STORIES.md` first; pick a rule and cast not used before). Format:
   - "In this town..." world with ONE weird, funny, visual rule. Original cast only: a first-person hero (narrator), a cute
     sidekick with a short catchphrase, and a villain who shows up in the middle. No existing characters, brands or creators.
   - Warm, empathic tone with real jokes. Part 1: hook line, rule explained fast, three escalating funny moments, villain
     arrives, big comeback, cliffhanger last line. Part 2: one-line recap, continues the cliffhanger, escalation, emotional turn,
     win, new cliffhanger.
   - **Never count or label the beats.** No "Joke one/two/three", "Plan one", "Clue one", "Step one", "Problem one", "First...
     Second... Third..." and the like (the user finds it makes the videos worse). Tell each moment directly, as a little scene:
     "So I tried a hat... now my hat has a pond." / "At school, my desk grew a mushroom." Keep the build-up through
     escalation and timing, not through numbering.
   - 20 to 24 short lines per part, first person, "..." for pauses, no ALL-CAPS words, numbers written as words.
     The sidekick's catchphrase appears as its own line at least three times per part.
   - Write `/home/claude/today/stories.py` with `P1 = [("hero", "..."), ("side", "Catchphrase!"), ...]` and `P2 = [...]`
     (see `examples/rain-cloud/stories.py`).
3. **Pronunciation check**: `cd /home/claude/shorts-engine && python3 -c "import sys; sys.path.insert(0,'/home/claude/today'); from tts import g2p; from stories import P1,P2; [g2p(t) for s,t in P1+P2]"`.
   For each KeyError, add the word to `OVERRIDE` in `tts.py` (lower-case key, misaki IPA; copy the style of similar words
   from `$KOKORO_DIR/misaki/misaki/data/us_gold.json`). Prefer common words for names.
4. **Voice**: `python3 build_voice.py /home/claude/today` (about 2 min). It writes `p1/` and `p2/` with `voice.wav`,
   `timing.json`, `script.py`. Each part must come out 55 to 90 s (the end card adds 3.7 s). Too long: cut lines. Too short: add lines.
5. **Cast and props**: write `/home/claude/today/cast.py` with new, original sprites built from `toy.py` primitives
   (`rrect`, `ellipse`, `poly`, `custom`, `shade`, `paste`). Glossy, soft-lit, blocky toy look with bright colors. See `chars3.py`
   (Noa, Drizzle, Mildew) and `chars.py` (Milo, Pip, Crackerton, teacher, mayor, houses, bus...). Backgrounds, `kid()`,
   effects (`poof`, `spray`, `sparkles`, `confetti`, `shockwave`, rain, snow) and the camera live in `engine.py` / `rainlib.py`.
   Render a test sheet of the cast and look at it with the Read tool before going on.
6. **Scenes**: write `/home/claude/today/p1.py` and `p2.py`, modelled on `examples/rain-cloud/p1.py` / `p2.py`: one scene
   function per line plus `CARD`, `E.SCENES[:] = [...]` (number of lines + 1), and `events()` returning
   `(list of (time, sfx, gain), mutes)`. Land every action on its word with `wt(line, 'word')`. Camera: wide, close-up,
   low-angle for the villain. Sound effect names: sneeze, bigsneeze, poof, pop, whoosh, boom, rumble, flash, sparkle, munch,
   tick, cheer, trombone, wind, tickle, stinger, rolling. Copy `rainlib.py` helpers into p1.py if you need variants for the new hero.
7. **Check**: `MODE=contact ./make_part.sh /home/claude/today 1 "Part 2"` (and part 2 with "Part 3"), then Read each
   `contact.jpg`. Fix anything broken: faces covered, characters cut off, empty frames, wrong scene for the caption.
8. **Render** in the background (each part takes 6 to 9 min):
   `nohup bash -c './make_part.sh /home/claude/today 1 "Part 2" && ./make_part.sh /home/claude/today 2 "Part 3"' > /home/claude/build.log 2>&1 &`
   and poll the log. Grab 3 or 4 frames of each `final.mp4` with ffmpeg and Read them as a final check.
9. **Publish the files** to branch `shorts-videos`. Make a fresh orphan commit holding `part1.mp4`, `part2.mp4` and
   `meta.json`, then `git push -f origin shorts-videos`. `meta.json`:
   `{"date": "YYYY-MM-DD", "parts": {"1": {"file": "part1.mp4", "title": "...", "description": "...", "tags": [...]}, "2": {...}}}`.
   **Title, description and hashtags** follow `HASHTAGS.md` (rules from an analysis of 37 top story Shorts in this genre on
   2026-12-10). Short version: the title is the hook, "In This Town, <rule>" + an emoji, then " (Part 1) #shorts". The description is
   a one-line hook caption, a blank line, then exactly 5 hashtags in this order: #inthistown #animation #storytime
   #<one story-topic tag> #shorts. Tags: 8 to 12 search phrases (see HASHTAGS.md). Never #roblox, #rblx or other brand,
   game or creator tags. These videos aren't Roblox content, and misleading tags break YouTube's spam rules.
10. Append today's story to `STORIES.md` (date, title, rule, cast, catchphrase) on branch `shorts-engine` and push.
11. If anything fails and can't be fixed, don't push half-finished files. Tell the user what broke with `PushNotification`
    or `SendUserMessage`.

## B. Upload a part (upload tasks, 12:00 = part 1, 18:00 = part 2)

With Composio (session from `COMPOSIO_SEARCH_TOOLS` for "upload a YouTube Shorts video"), run in `COMPOSIO_REMOTE_WORKBENCH`:

```python
import requests, json, datetime
base = "https://raw.githubusercontent.com/prcicarmin-netizen/buildly/shorts-videos/"
meta = requests.get(base + "meta.json", timeout=60).json()
today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).date().isoformat()  # Vienna, winter time
assert meta["date"] == today, f"meta is for {meta['date']}, not {today}: do not post"
p = meta["parts"][PART]
r = requests.get(base + p["file"], timeout=170); r.raise_for_status()
open("/tmp/v.mp4", "wb").write(r.content)
up, err = upload_local_file("/tmp/v.mp4"); assert not err, err
res, err = run_composio_tool("YOUTUBE_MULTIPART_UPLOAD_VIDEO", {"title": p["title"], "description": p["description"],
    "tags": p["tags"], "categoryId": "1", "privacyStatus": "public",
    "videoFile": {"name": p["file"], "mimetype": "video/mp4", "s3key": up["s3key"]}})
print(err or res["data"]["video"]["id"])
```

In summer (CEST) use `hours=2`. If the date doesn't match, or the upload fails, post nothing and notify the user.
Never upload the same part twice: first list the channel's latest videos if you're unsure.
