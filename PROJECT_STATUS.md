# Ad3ya Automation — Project Status

## Current phase
Phase 2 — initial FFmpeg rendering implementation and asset-source review. Production generation is not enabled.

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
- Fixed a regex escaping defect that rejected valid Arabic and Latin hashtags; added explicit Arabic/Latin hashtag tests.
- Initial FFmpeg renderer in ad3ya/render.py: loops/crops a background to 1080x1920, overlays a prepared transparent Arabic PNG, maps the supplied audio stream, and uses audio stream-copy (no audio filters, speed changes, or intentional audio trimming).
- Renderer checks required input files, presence of source/output audio, output dimensions, and unchanged audio codec.
- Unit tests cover renderer command construction and absence of audio processing.
- Rendering instructions documented in docs/RENDERING.md.
- Added docs/ASSET_SOURCES.md documenting OpenDua as a candidate human recording source under CC BY 4.0, Pexels as a candidate background source subject to per-clip checks, and Amiri as an OFL Arabic font candidate.
- Stabilized GitHub Actions checkout: push runs target current main head to avoid stale queued commit checkout failures; concurrency cancels superseded runs.

## Not implemented / not verified
- No real dua, reciter, audio, overlay, or licensed scene assets have been imported; catalogues remain empty.
- OpenDua currently documents recordings by one reciter (Muhammad Jumah); additional distinct reciters still need individually verified permissions.
- Arabic overlay generation/shaping and visual font tests.
- Full duration/sample-level audio comparison, Telegram delivery, deduplication, and daily scheduling.
- Latest CI run is pending; earlier renderer commit run failed during checkout because the commit had been superseded and was no longer fetchable. Python tests were not reached in that run.
- No production workflow, Telegram secrets/bot, or daily schedule is configured.

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 1080x1920 render, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.
