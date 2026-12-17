---
name: reel-hook-check
description: Score the first 3 seconds of a Reel, TikTok or Short before you post it. Give it a video file or just the hook line and on-screen text. It pulls the opening frames, checks them against 8 points, and rewrites the weak parts. Use for "check my hook", "why did this reel flop", "score my first 3 seconds", or before posting any short video.
---

# Reel Hook Check

Most short videos are won or lost before second 3. This skill checks the opening the way a stranger sees it: sound off, thumb already moving.

## What you need from the user

One of:
- a video file (mp4 or mov), or
- the hook line, the on-screen text, and a one-line description of what is on screen at second 0.

If they give a video, run the frame script first. It needs ffmpeg (free). If ffmpeg is missing, say so and carry on from a description.

```
python scripts/first_frames.py <video> <out_dir>
```

It saves frames at 0.0, 0.5, 1.0, 2.0 and 3.0 seconds plus `info.txt` (length, size, frame rate, loudness of the first 3 seconds). Look at every frame before you score anything.

## The 8 points

Score each point PASS, WEAK or FAIL, with one sentence of evidence from the frames or the script. Never score a point you could not check: write "not checked" and say what you would need.

1. **Frame 0 is not empty.** The very first frame already shows the subject. No black frame, no logo, no fade in, no "hey guys".
2. **One big thing.** The main subject fills at least about 40% of the frame for the first 3 seconds. Small things in a big empty frame get scrolled past.
3. **Words on screen by second 1.** A short headline (7 words or fewer) is readable with sound off, inside the safe area (not under the right-hand buttons or the bottom caption strip).
4. **It is about the viewer.** The hook says "you" or "your", or names the viewer's problem, before it says anything about the maker.
5. **One clear promise or open question.** After 3 seconds a stranger can say what they will get by staying. One idea, not three.
6. **Something happens before second 3.** A visible change: a reveal, a number locking in, a cut to the result, an object moving. Not a still picture with a voice.
7. **Proof is specific.** Any number is exact and true ("139,766 views", not "millions"). If there is no real proof, the hook does not pretend there is.
8. **Sound starts at once.** Voice or sound begins inside the first 0.3 seconds, and the first 3 seconds are not much quieter than the rest.

## Output

1. A table: point, score, evidence.
2. **Score out of 8** (PASS = 1, WEAK = 0.5, FAIL = 0).
3. **The one fix that matters most**, in one sentence.
4. **Three rewritten hooks** that keep the user's real topic and facts. Each is a spoken line of 12 words or fewer plus the on-screen headline. Do not invent numbers, results or testimonials. If the original has no proof, write hooks that work without it.
5. If a video was given: say exactly what should be on screen at 0.0, 1.0 and 3.0 seconds in the fixed version.

## Rules

- Judge only what is in the frames, the audio numbers and the script. No guessing about the algorithm, no promised view counts.
- Plain words. No hype.
- If the hook makes a claim that could mislead (fake scarcity, made-up results, health or income promises), flag it as a FAIL on point 7 and rewrite without it.

---
Free skill from Hipersas AI, an independent shop. Not made or endorsed by Anthropic.
The paid skills that make the whole reel for you (script, render, captions, voice) are at https://hipersas.myshopify.com/gh
