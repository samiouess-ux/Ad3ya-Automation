# Ad3ya Automation — Project Status

## Current phase
Phase 2 — initial FFmpeg rendering implementation. Production generation is not enabled.

## Confirmed requirements
- Independent project; do not modify IslamicTikTokAutomation or any Quran project.
- Produce three vertical 9:16 dua/reminder videos per day.
- Use verified Quran/Sunnah supplications with references; clearly label general authored duas and never attribute them to the Prophet ﷺ.
- Use human recordings only, preserve the original recitation without speeding, cutting words, or removing natural pauses.
- Use varied natural-motion backgrounds with verified reuse licenses; no music.
- Include a caption and exactly five hashtags per video.
- Deliver videos to a separate Telegram bot for manual review; TikTok publishing remains manual.
- Prefer free/open-source tools and free-tier automation.

## Implemented
- Standard-library catalogue validation for attribution/source requirements, human recordings, audio integrity rules, and explicit asset reuse permission.
- Publishing metadata validation for vertical 9:16 dimensions, exactly five unique hashtags, non-empty captions, and no music.
- Initial FFmpeg renderer in `ad3ya/render.py`: loops/crops a background to 1080x1920, overlays a prepared transparent Arabic PNG, maps the supplied audio stream, and uses audio stream-copy (no audio filters, speed changes, or intentional audio trimming).
- Renderer checks required input files, presence of source/output audio, output dimensions, and unchanged audio codec.
- Unit tests cover renderer command construction and absence of audio processing.
- Rendering instructions documented in `docs/RENDERING.md`.

## Not implemented / not verified
- Real dua, reciter, audio, overlay, or licensed scene assets; catalogues remain empty.
- Arabic overlay generation/shaping and font licensing.
- Full duration/sample-level audio comparison, Telegram delivery, deduplication, and daily scheduling.
- CI test results for the latest commits are not yet confirmed.
- No production workflow, Telegram secrets/bot, or daily schedule is configured.

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 1080x1920 render, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.
