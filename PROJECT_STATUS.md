# Ad3ya Automation — Project Status

## Current phase
Phase 2 — Arabic overlay generator, initial FFmpeg rendering, and source/licence research. Production generation is not enabled.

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
- Arabic and Latin hashtag validation; corrected 9:16 ratio formula.
- Initial FFmpeg renderer in ad3ya/render.py: loops/crops a background to 1080x1920, overlays a prepared transparent Arabic PNG, maps supplied audio, and stream-copies it without audio filters, speed changes, or intentional trimming.
- Arabic overlay generator in ad3ya/overlay.py using Pillow, arabic-reshaper, and python-bidi; centered transparent PNG, word-boundary wrapping, and overflow rejection. Bidi processing is applied once.
- Renderer and overlay input/command unit tests.
- CI Git SHA-256 checkout setup. Latest Actions run 49175809887 completed successfully on commit 6f15c283928416b831f6e2332f422b3ff790d8999e27e6b6b2f96030bf00c789; checkout, Python setup, and all unit tests passed.
- docs/ASSET_SOURCES.md and docs/RECITER_RESEARCH.md record asset/licence review.

## Not implemented / not verified
- No real dua, reciter, audio, overlay, or licensed scene assets have been imported; catalogues remain empty.
- Only one source-level-cleared dua reciter has been found: Muhammad Jumah via OpenDua CC BY 4.0. It covers 249 tracks/230 recitable entries but remains one voice. No second distinct dua reciter is approved.
- Amiri is confirmed as a suitable open font under SIL Open Font License, but no font file has yet been added and no real Arabic PNG has been visually inspected.
- No real FFmpeg render or sample-level audio comparison has been completed.
- Telegram bot/delivery, deduplication, and daily scheduling are not implemented.
- No production workflow, Telegram secrets/bot, or daily schedule is configured.

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 1080x1920 render, Arabic visual layout, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.
