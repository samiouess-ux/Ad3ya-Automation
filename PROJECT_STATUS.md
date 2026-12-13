# Ad3ya Automation — Project Status

## Current phase
Phase 2 — Arabic overlay generation and render pipeline validation. Production generation is not enabled.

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
- Catalogue validation for dua attribution/source requirements, human-only audio, audio integrity rules, and explicit asset reuse permission.
- Publishing metadata validation for 9:16 dimensions, exactly five unique hashtags, non-empty captions, and no music.
- Initial FFmpeg renderer: 1080x1920 background loop/crop, transparent Arabic PNG overlay, supplied audio stream-copy; no audio filters, speed changes, or intentional trimming.
- Arabic overlay generator using Pillow RAQM for Arabic shaping and RTL layout, centered transparent PNG, word-boundary wrapping, and overflow rejection. The previous manual reshaper/bidi pass was visually inspected and replaced after line order was found wrong.
- CI unit tests and Git SHA-256 checkout setup.
- Latest verified sample render passed in GitHub Actions run 49176417434 on commit 07308762e159c90a0e471b2c236468ec9dcdfca61240274ec8c5bae49aaa917d. All 14 unit tests passed; official Amiri font and OFL licence downloaded during CI; Arabic PNG generated and uploaded. The downloaded PNG was opened and visually inspected: line order now follows Arabic reading order.
- Source/licence review documented in docs/ASSET_SOURCES.md and docs/RECITER_RESEARCH.md. Two exact vertical Pexels motion clips are now documented as candidates (ocean aerial and forest waterfall); neither has been downloaded or imported.
- A 27-second Qunut dua recording on Wikimedia Commons marked CC0 1.0 is documented as a provisional second-voice lead. Its actual reciter is unnamed and its audio/text have not been verified, so it is not approved or counted as a second identified reciter.

## Not implemented / not verified
- No actual dua recitation audio or licensed motion background has been imported; catalogues remain empty.
- One source-level-cleared and identified dua reciter: Muhammad Jumah via OpenDua CC BY 4.0 (249 tracks/230 entries, one voice). A Qunut recording is a promising CC0 dua-specific lead, but remains pending listening, word-for-word text verification and identification of the actual voice; it is not yet an approved second reciter.
- No real FFmpeg video render or sample-level audio comparison has been completed.
- Telegram bot/delivery, deduplication, and daily scheduling are not implemented.
- No production workflow, Telegram secrets/bot, or daily schedule is configured.

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 1080x1920 render, Arabic visual layout, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.
