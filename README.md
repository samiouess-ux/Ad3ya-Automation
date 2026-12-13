# Ad3ya Automation

An independent, free-first automation project for Arabic dua and Islamic reminder videos.

## Non-negotiable rules
- Three vertical 9:16 videos per day is the target; scheduling stays disabled until end-to-end validation passes.
- Quran and Sunnah content must carry a checked source and verified attribution. General wording must never be presented as prophetic.
- Human voice recordings only. Preserve the recording: no speeding, word cuts, or removal of natural pauses.
- Use natural-motion visuals only when reuse permission is explicitly documented.
- No music. Every video receives a caption and exactly five hashtags.
- Send completed videos to a separate Telegram review bot. TikTok publishing remains manual.
- This repository must remain separate from all Quran-video projects.

## Current development
The code foundation, Arabic overlay renderer, and CI validation are in place. The dua library now has a documented bulk source: OpenDua v0.0.5 (267 entries / 262 dua records / 249 recordings across 132 chapters). The complete v0.0.5 source snapshot and a separate 267-entry review queue are committed; every item remains pending and requires independent reference and audio review before production. See [Dua library intake](docs/DUA_LIBRARY.md).

## Run tests locally
```bash
python -m unittest discover -s tests -v
```

See [PROJECT_STATUS.md](PROJECT_STATUS.md), [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md), and [initial architecture](docs/INITIAL_ARCHITECTURE.md).
