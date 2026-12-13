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
- Arabic overlay generator using Pillow RAQM for Arabic shaping and RTL layout, centered transparent PNG, word-boundary wrapping, and overflow rejection.
- CI unit tests and Git SHA-256 checkout setup.
- Latest verified sample render passed in GitHub Actions run 49176417434 on commit 07308762e159c90a0e471b2c236468ec9dcdfca61240274ec8c5bae49aaa917d. All 14 unit tests passed; official Amiri font and OFL licence downloaded during CI; Arabic PNG generated and uploaded. The downloaded PNG was opened and visually inspected: line order now follows Arabic reading order.
- Source/licence review documented in docs/ASSET_SOURCES.md and docs/RECITER_RESEARCH.md. Two exact vertical Pexels motion clips are documented as candidates; neither has been downloaded or imported.

## Not implemented / not verified
- No actual dua recitation audio or licensed motion background has been imported; catalogues remain empty.
- One source-level-cleared and identified dua reciter: Muhammad Jumah via OpenDua CC BY 4.0 (249 tracks/230 entries, one voice).
- The Wikimedia Commons Qunut recording from PeaceSeekers was rejected after the user listened and confirmed it is not a proper reciter/recitation for this project.
- OpenAthan's short AlAdhan dua lead is not approved: actual reciter is unidentified and the documented permission basis does not clearly cover video/social-media use or potential monetization.
- Masmaa CC0 supplication field recordings are ambient public loudspeaker soundscapes, not suitable solo reciter performances.
- No second distinct, suitable dua reciter with verified reuse rights has been approved.
- No real FFmpeg video render or sample-level audio comparison has been completed.
- Telegram bot/delivery, deduplication, and daily scheduling are not implemented.
- No production workflow, Telegram secrets/bot, or daily schedule is configured.

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 1080x1920 render, Arabic visual layout, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.


## New source lead — Athkar API (2026-12-14)
- Official documentation confirms a free, no-key API with recorded adhkar audio, reader identifiers, and structured references: https://athkar.thkee.com/en/ .
- The documented example identifies Hamad Al-Durayhim; `GET /v1/readers` is the documented way to retrieve the full voice list. The full live list and actual API responses have not yet been verified in this run.
- Provider states recordings were trimmed and loudness-matched; one sample must be listened to for complete wording and preserved natural pauses before acceptance.
- API is beta; only `published` entries with independently checked Quran/hadith references may be considered.
- Status: promising technical source, not yet approved for production. No audio downloaded/imported and no reciter added to the catalogue. OpenDua/Muhammad Jumah remains the only approved-at-source candidate pending individual track review.


## Athkar API — live probe decision (2026-12-14)
- Read-only probe completed against the live API: exactly one reader (Hamad Al-Durayhim); 243 adhkar scanned across 3 pages; all 243 are currently `draft`; zero have references; 242 have audio; all audio belongs to the same reader.
- Result: zero entries pass the minimum published + referenced + audio gate. Athkar is not approved for project content or production yet.
- A direct sample URL is documented only for voice-quality audition; it is not approved for use: https://athkar-audio.thkeecdn.com/hamad-aldurayhim/3.924d0f5e.m4a .
- Read-only probe workflow and JSON artifact are available. No audio was imported, no reciter was added, and daily production remains disabled.


## Additional dua-reciter lead — Yahya Hawwa (2026-12-14)
- Found a full Hisn al-Muslim Arabic audio production attributed to Hafiz Shaykh Yahya Hawwa and published by Angelwing. This is a distinct voice from Muhammad Jumah and Hamad Al-Durayhim.
- Reuse rights for TikTok/YouTube video adaptation and redistribution were not established; available pages ask users to support the publisher. It remains an unapproved lead and must not be imported or used.
- No contact was made. Production remains disabled; only Muhammad Jumah remains source-level-cleared, pending individual track review.
