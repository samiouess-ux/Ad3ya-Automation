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
The first code foundation is in place: catalogue validation, empty catalogue files, unit tests, and a GitHub Actions test workflow. The catalogues are intentionally empty until reliable content, voice, and visual sources are verified.

## Run tests locally
```bash
python -m unittest discover -s tests -v
```

See [PROJECT_STATUS.md](PROJECT_STATUS.md), [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md), and [initial architecture](docs/INITIAL_ARCHITECTURE.md).
