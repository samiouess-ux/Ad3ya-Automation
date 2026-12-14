# Ad3ya Automation — Project Status

## Current phase
Phase 2 — Arabic overlay generation and render pipeline validation. Muhammad Jumah is the first user-approved reciter by voice quality; production generation is not enabled.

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
- User approved Muhammad Jumah's voice quality and, separately, listened to and approved the exact OD-113 track on 2026-12-14. OpenDua's separate data and audio CC BY 4.0 licence scopes and full attribution block are documented.

## Not implemented / not verified
- Imported and verified the complete pinned OpenDua v0.0.5 raw source snapshot at `data/sources/opendua-v0.0.5.json` (GitHub Actions run 49180298281 succeeded; snapshot commit c0c60a1ba3cb52a34f1b92af267e9885fca2b9fe28fa581c19f2149249b5a1ee; file SHA 88a13afe83d530243548abc9878ca29987d637c69b1f6639ca0eaa1332315707). The downloaded JSON is 656,144 characters and contains the verified source inventory: 132 chapters, 267 entries, 262 canonical dua records, and 249 recordings (audio on 230 entries).
- Created and re-fetched `data/review/opendua-v0.0.5-review.json`; structural checks passed for 267 entries, 262 canonical duas, and 249 recording occurrences. All entries/duas remain `pending` and `production_eligible: false`; this review queue is not the production catalogue.
- Structural audit found 230 invocation, 21 instruction, and 16 narration entries; no entry or canonical dua has a populated references array. `sourceReference` is a collection locator only. One canonical dua (`dua-000239`) is not linked from an entry; 249 recording occurrences correspond to 248 unique recording IDs due to one repeated reference. All anomalies are preserved for manual verification.
- The bulk source is stored as a raw, versioned source asset and a separate review queue only. It has NOT been promoted to `data/duas/catalog.json` or production. Every dua still requires independent Quran/Sunnah reference validation and audio audition; only no. 113 / OD-113 is individually recorded and user-auditioned. Intake policy and the separate data/audio CC BY 4.0 licence scopes are documented in `docs/DUA_LIBRARY.md`.
- First dua metadata is now recorded in `data/duas/catalog.json`: Hisn al-Muslim no. 113 (sleep-fright supplication), with verified text/source references and the OpenDua OD-113 audio URL.
- The user listened to the exact OD-113 Muhammad Jumah recording and approved its sound quality on 2026-12-14. The MP3 itself has not yet been downloaded into the repository; no local hash or measured duration is recorded. No motion background has been imported.
- OpenDua has 249 MP3 recordings for 230 recitable entries, all by Muhammad Jumah, under CC BY 4.0. Only OD-113 has been individually selected and user-auditioned so far; approval does not extend to other tracks.
- The Wikimedia Commons Qunut recording from PeaceSeekers was rejected after the user listened and confirmed it is not a proper reciter/recitation for this project.
- OpenAthan's short AlAdhan dua lead is not approved: actual reciter is unidentified and the documented permission basis does not clearly cover video/social-media use or potential monetization.
- Masmaa CC0 supplication field recordings are ambient public loudspeaker soundscapes, not suitable solo reciter performances.
- Athkar API probe found only Hamad Al-Durayhim; all 243 entries were draft and none had references. Not suitable for production now.
- Yahya Hawwa remains an unapproved lead because no reuse licence for video adaptation/redistribution was established.
- No second distinct, suitable dua reciter with verified reuse rights has been approved. Add further voices gradually only after quality and rights review.
- No real FFmpeg video render or sample-level audio comparison has been completed.
- Telegram bot/delivery, deduplication, and daily scheduling are not implemented.
- No production workflow, Telegram secrets/bot, or daily schedule is configured.

## Release gate
Do not enable the daily schedule until an end-to-end test verifies content/source, intact audio, 1080x1920 render, Arabic visual layout, no music, caption plus five hashtags, and Telegram delivery.

## Orchestration rule
Record each actual change and test in DEVELOPMENT_LOG.md. Never report a change or test as successful unless the tool/run result confirms it.


## Topic navigation (2026-12-14)
- Added `data/review/TOPIC_INDEX.md`, a navigation index covering all 267 entries across the 19 OpenDua topic tags. Every entry is represented; entries may appear in multiple topics.
- The index is explicitly non-authoritative: topic placement and OpenDua source locators do not verify Qur'anic/hadith attribution, authenticity, Arabic wording, translation, or audio. All review states remain pending and production eligibility remains false.
- Next review work must verify each candidate against an identifiable Qur'anic reference or hadith source, then separately audition the exact recording. No bulk auto-approval.


## Preliminary source review (2026-12-14)
- Added `data/review/SOURCE_CHECK_BATCH_01.md` for the first four waking-up entries. Candidate references were located for all four: Hisn al-Muslim 1, Sunan Ibn Majah 3878, the At-Tirmidhi waking remembrance, and Qur'an Āl `Imrān 3:190–200.
- Key context captured: entry 2 is specifically about waking during the night; entry 4 is a Qur'anic passage whose hadith context concerns recitation of the final verses, not a separately worded prophetic dua.
- This is preliminary reference research only. Exact Arabic/variant checks, translation review, and audio audition remain pending for all four; no review status changed and no item became production eligible.


## Morning/evening source review batch 02 (2026-12-14)
- Added `data/review/SOURCE_CHECK_BATCH_02.md` covering OpenDua entries 75–86 (12 records). Located candidate Qur'anic references for Ayat al-Kursi and the three Quls, plus Hisn al-Muslim/Hadith source trails for the remaining adhkar.
- Recorded key content constraints: preserve separate surah boundaries and three-times recitation for entry 76; handle morning/evening wording substitutions for entries 77, 78, 80, and 81; retain explicit source/verifier attribution for hadith gradings.
- All 12 remain pending for exact Arabic/variant verification, translation review, and individual audio audition. No queue statuses changed; none are production eligible.


## Morning/evening source review batch 03 (2026-12-14)
- Added `data/review/SOURCE_CHECK_BATCH_03.md` for OpenDua entries 87–98 (12 records), with candidate Hisn al-Muslim references, repetition counts, time-of-day conditions, and editorial cautions.
- Flagged entry 87's Arabic wording difference for exact variant comparison; entries 89–90 have distinct morning/evening wordings; entries 96–97 are daytime/evening-specific rather than generic morning/evening invocations; entry 98 has a morning-and-evening condition.
- All 12 remain pending exact Arabic/variant review, translation review, and individual audio audition. No queue statuses changed and none are production eligible.
