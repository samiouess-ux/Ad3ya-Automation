# Ad3ya Automation — Project Status

## Current phase
Phase 1 — foundation and catalogue validation. Production generation is not enabled.

## Confirmed requirements
- Independent project; do not modify IslamicTikTokAutomation or any Quran project.
- Produce three vertical 9:16 dua/reminder videos per day.
- Use verified Quran/Sunnah supplications with references; clearly label general authored duas and never attribute them to the Prophet ﷺ.
- Use human recordings only, preserve the original recitation without speeding, cutting words, or removing natural pauses.
- Use varied natural-motion backgrounds with verified reuse licenses; no music.
- Include a caption and exactly five hashtags per video.
- Deliver videos to a separate Telegram bot for manual review; TikTok publishing remains manual.
- Prefer free/open-source tools and free-tier automation.

## Not implemented yet
- Populate content catalogue only with verified duas and references.
- Populate reciter/audio catalogue with human recordings and documented permissions.
- Populate scene catalogue with verified reuse licenses.
- Rendering, Telegram delivery, deduplication, and scheduling.

## Implemented
- Standard-library catalogue validation for attribution, source references, human recordings, audio integrity rules, and explicit asset reuse permission.
- Publishing metadata validation for vertical 9:16 dimensions, exactly five unique hashtags, non-empty captions, and no music.
- Empty JSON catalogues for duas, reciters, and scenes; no unverified content/assets were added.
- Unit tests and GitHub Actions test workflow (first run is being checked).

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 9:16 render, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.
