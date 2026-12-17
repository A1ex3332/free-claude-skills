# Free Claude skills for short video

Free skills from Hipersas, a small shop that makes Claude skills for Reels, Shorts and YouTube.

## Reel Hook Check

Most short videos are won or lost before second 3. Give this skill a video file, or just your hook line, and it:

1. pulls the frames at 0, 0.5, 1, 2 and 3 seconds,
2. scores the opening against 8 points (sound-off readability, first-frame motion, the promise, text size and more),
3. rewrites the weak parts.

### Install

Claude Code, as a plugin:

```
/plugin marketplace add A1ex3332/free-claude-skills
/plugin install reel-hook-check@hipersas-free-skills
```

Or with the skills CLI:

```
npx skills add A1ex3332/free-claude-skills
```

Or by hand: copy `skills/reel-hook-check` into `~/.claude/skills/` (Claude Code) or zip that folder and upload it in Claude under Settings, Capabilities, Skills.

### Use

Say "check my hook" and attach the video, or paste the hook line and on-screen text.

Needs Python 3 and ffmpeg for the frame grab. Without them it still scores the text you paste.

## More skills

The paid skills (Faceless Reel Studio, Caption Studio, Thumbnail Maker and others, from £5) are at
https://hipersas.myshopify.com/gh

## Licence

MIT. Independent shop. Not made or endorsed by Anthropic.
