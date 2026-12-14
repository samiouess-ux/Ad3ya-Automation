# Development Log

## 2026-12-13 — Repository access and project baseline
- Rechecked main before writing; the repository initially contained .gitignore, LICENSE, and README.md only.
- GitHub write access succeeded on this attempt.
- Added PROJECT_STATUS.md and fetched it back from main to verify the committed content.
- No production workflow, Telegram credentials, schedule, rendering code, or external project was changed.
- Added docs/INITIAL_ARCHITECTURE.md with the proposed content-to-Telegram pipeline, licensing checks, audio-preservation rules, validation gates, and initial folder layout.

## 2026-12-13 — Phase 1 foundation
- Added standard-library catalogue validation for dua attribution/source requirements, human-only audio, preservation rules, and explicit reuse permissions.
- Added empty JSON catalogues for duas, reciters, and scenes; left them empty rather than inventing religious content or using unverified recordings/visuals.
- Added unit tests and a GitHub Actions test workflow.
- Expanded README with project constraints and local test command.

## 2026-12-13 — Publishing metadata validation
- Added ad3ya/metadata.py to reject non-9:16 dimensions, missing captions, hashtag counts other than five, duplicate/invalid hashtags, and any music flag.
- Fixed Unicode hashtag validation and corrected the 9:16 ratio formula after CI exposed the defect.

## 2026-12-13 — Phase 2 initial renderer and source review
- Added ad3ya/render.py with FFmpeg command construction and post-render checks. It maps the supplied human audio and stream-copies it; no audio filters, speed changes, fades, or music are added.
- Background loops/crops to 1080x1920; Arabic text is supplied as a transparent PNG rather than FFmpeg drawtext.
- Reviewed OpenDua: 249 MP3 tracks for 230 recitable entries, all one voice (Muhammad Jumah), under CC BY 4.0 with attribution. No audio was downloaded/imported; no second distinct dua reciter is approved.
- Documented source/licence boundaries in docs/ASSET_SOURCES.md and docs/RECITER_RESEARCH.md.

## 2026-12-13 — CI repair and successful test run
- Added Git SHA-256 object-format configuration before checkout, required by this repository's object format.
- Run 49175682479 completed successfully on commit ee3664f9070610e1990403ea9d76b1c96b895666df8ee896d3fa2aa61abe02f0. The checkout, Python setup, and unit-test steps all passed.
- Earlier run found two failures in the 9:16 ratio check; corrected the equation and confirmed the fix in the successful run.

## 2026-12-13 — Arabic overlay generator
- Added ad3ya/overlay.py to create centered transparent PNG overlays using Pillow.
- Added word-boundary wrapping and explicit overflow rejection to avoid clipped Arabic text.
- Added requirements.txt and unit tests for empty text, missing font, and invalid dimensions.
- Updated docs/RENDERING.md with installation and CLI instructions.

## 2026-12-14 — Official Amiri font and first Arabic render
- Added scripts/render_sample_overlay.py to render the Quranic supplication using official Amiri at 1080x1920.
- Extended GitHub Actions to install overlay dependencies, fetch the official Amiri font and OFL text, generate the PNG, and upload both as an artifact.
- First render attempt exposed a Python module import-path issue; fixed the script by adding the repository root to sys.path.
- Run 49176269989 passed: all 14 unit tests, font/licence retrieval, PNG generation, and artifact upload. Visual inspection then exposed incorrect line order in the first PNG.

## 2026-12-14 — Arabic RTL layout correction
- Replaced manual arabic-reshaper/python-bidi pre-processing with Pillow RAQM layout, keeping Arabic in logical Unicode order and letting the layout engine handle shaping and RTL together.
- Run 49176417434 passed on commit 07308762e159c90a0e471b2c236468ec9dcdfca61240274ec8c5bae49aaa917d. All 14 unit tests, font/licence retrieval, real Arabic PNG rendering, and artifact upload succeeded.
- Downloaded and visually inspected the new 1080x1920 PNG. Arabic reading order is now correct across the two wrapped lines.
- Updated PROJECT_STATUS.md to record the visual correction and the remaining release blockers.
- No actual dua recitation audio, licensed motion background, full video render, Telegram delivery, secrets, or daily schedule was added.

## 2026-12-14 — Motion-background licensing research
- Reviewed the official Pexels licence and terms. Documented its permitted use/modification, non-standalone redistribution restriction, and need to review depicted third-party rights.
- Reviewed the official Pixabay Content License summary. Documented free adaptation/use subject to prohibited-use and third-party-rights checks.
- Added both as candidate sources in docs/ASSET_SOURCES.md. No specific video clip was selected, downloaded, or added to the scenes catalogue.
- Rechecked OpenDua's official audio licence and downloads: its current recordings are by Muhammad Jumah under CC BY 4.0 with the required credit. No second distinct dua reciter with verified rights has been approved.
- Kept dua and scene catalogues empty: a specific dua still needs source-reference validation, and each background clip needs individual URL/licence evidence before import.
- Updated PROJECT_STATUS.md. No production schedule, Telegram integration, or production enablement was added.

## 2026-12-14 — Second dua-reciter rights investigation
- Rechecked OpenDua's current official dataset and audio licence: 249 tracks / 230 recitable entries, all by Muhammad Jumah, CC BY 4.0. This remains one cleared voice.
- Investigated an OpenAthan audio-rights register as a possible lead. Its “Dua after Athan” audio is attributed to AlAdhan / Islamic Network, but the reciter and exact upstream variant are unidentified; the stated permission basis is limited to a free app without ads or in-app purchases and does not clearly cover our short-form video use or possible monetization. Rejected for now.
- The other named voices in that register are Adhan/Fajr Adhan recordings, not dua recordings; not repurposed.
- Updated docs/RECITER_RESEARCH.md. No audio was downloaded or imported, no catalogue entries were added, and production remains disabled.

## 2026-12-14 — Qunut voice lead rejected after user listening
- The Wikimedia Commons Doa Qunut.ogg file from PeaceSeekers had initially been recorded only as a provisional CC0 lead because its reciter was unnamed and the media could not be inspected in the review environment.
- The user listened to the sent recording and confirmed it is not a proper reciter/recitation suitable for the project.
- Rejected the recording. It must not be imported, added to the reciter catalogue, or counted as a second voice. The related Qunut Nazilah file from the same uploader is not accepted either.
- Updated the research register and project status to reflect the user's direct listening feedback. No audio was imported; no catalogue, production schedule, Telegram integration, or other project was changed.

## 2026-12-14 — Additional dua-audio lead screening
- Rechecked OpenAthan's audio-rights register. Its supplied 21.45-second AlAdhan/Islamic Network dua recording has no independently identified reciter or exact upstream variant; the recorded permission basis is limited to bundling in a free app without ads or in-app purchases. It does not clearly cover social-video distribution or potential monetization. Not approved.
- Read the linked Islamic Network forum clarification: platform-side permission does not transfer copyright owned by individual reciters. No blanket clearance for this project's video use was established.
- Screened Masmaa archive results: CC0 devotional supplication recordings are described as public loudspeaker/field soundscapes, not clean identified solo recitations. Not suitable for the required reciter voice.
- Reaffirmed the Qunut file rejection based on the user's listening feedback. Muhammad Jumah remains the only identified, source-level-cleared dua reciter.
- Updated docs/RECITER_RESEARCH.md and PROJECT_STATUS.md. No audio was downloaded or imported; no catalogue, renderer, Telegram integration, or production schedule was changed.


## 2026-12-14 — Athkar API candidate reviewed
- Read the provider's official overview, quick-start, audio guide, pagination, and stability documentation.
- Confirmed the documented no-key API base is `https://athkar-api.thkeecdn.com/v1`; adhkar expose `recordings[]` with reader slugs and audio file URLs, and `GET /v1/readers` is documented for listing voices. The example identifies Hamad Al-Durayhim.
- The provider states its audio is trimmed and loudness-matched to -16 LUFS, and the API is in beta with per-entry review status. This means an audio audition and independent reference check are mandatory; only `published` entries with verified references can be candidates.
- The provider makes a broad free-for-any-use statement, but no separate per-recording licence identifier/text was found in the reviewed documentation. The source is recorded as a promising candidate, not approved production audio.
- Updated docs/RECITER_RESEARCH.md and PROJECT_STATUS.md. No API audio was downloaded, no catalogue entry or new reciter was added, no renderer/Telegram/schedule was changed, and production remains disabled.


## 2026-12-14 — Live Athkar API probe and production decision
- Added `scripts/probe_athkar_api.py` and a read-only GitHub Actions workflow, with no API key or secrets. The workflow queries the reader endpoint and all cursor-paginated adhkar metadata; it never downloads or modifies audio.
- First probe run 49177706494 succeeded and confirmed the API is reachable; it returned one reader, Hamad Al-Durayhim.
- Expanded the probe to inspect the full catalogue. Run 49177767190 successfully queried the live API and uploaded the JSON report (artifact 16702393408). It scanned 243 entries across 3 pages: all 243 are `draft`, none contain references, 242 have audio, and all recording slugs identify the same reader.
- The data therefore has zero published + referenced + audio candidates and is not suitable for project content yet. A sample audio URL is retained for optional voice-quality listening only; its entry is draft and unreferenced, so it must not be imported or used.
- The first full-catalogue workflow's summary step failed because its Markdown summary still expected the previous report keys; corrected the workflow summary in commit e9feba967a29799b30ac03643e23c8287e6dc73d2321a7fa72511c4ff6c5cd4d. The actual API query and artifact upload succeeded.
- Updated docs/RECITER_RESEARCH.md and PROJECT_STATUS.md with the measured result and rejection. No audio/catalogue/production schedule/Telegram changes were made.


## 2026-12-14 — Yahya Hawwa dua-audio lead
- Found a separate Hisn al-Muslim audio production attributed to Hafiz Shaykh Yahya Hawwa, published as an Angelwing production; public pages describe the two-volume Arabic recitation with English introductions and a current page exposes continuous parts.
- This confirms a distinct human voice candidate, but no public licence for downloading, editing into per-dua tracks, rehosting, or adapting for TikTok/YouTube videos was found. A public listening/player page is not a reuse licence; pages ask users to support the publisher.
- Decision: retain as an unapproved research lead only. Do not import or use. No contact or permission request was made. No production or catalogue changes.
- Updated docs/RECITER_RESEARCH.md and PROJECT_STATUS.md.


## 2026-12-14 — Initial reciter selected by user
- The user listened to the Muhammad Jumah sample from OpenDua and approved the voice quality.
- Recorded Muhammad Jumah as the project's first selected reciter. The selection is voice-level only; it does not approve all 249 OpenDua tracks automatically.
- Reaffirmed the per-track gate: verify the dua wording and Quran/Sunnah reference, listen for complete wording and natural pauses, preserve the original audio, and record the exact asset URL, duration, CC BY 4.0 attribution and SHA-256 before import.
- Additional reciters will be added gradually only after suitability and reuse rights are verified. No second reciter is approved yet.
- No audio file was downloaded/imported in this step. No video render, Telegram delivery, daily schedule, secrets, or production enablement was changed.


## 2026-12-14 — First dua and recording selected
- Verified the Arabic wording of Hisn al-Muslim no. 113, "دعاء الفزع في النوم ومن بُلِيَ بالوحشة", against the published Hisn al-Muslim PDF; confirmed references to Sunan Abi Dawud 3893 and Jami' al-Tirmidhi 3528 (Sahih al-Tirmidhi 3/171).
- Selected the OpenDua v0.0.3 recording OD-113 by Muhammad Jumah. The user listened to this exact recording and confirmed its sound quality is good.
- Recorded the dua text, references, exact audio URL, CC BY 4.0 licence, and required attribution in data/duas/catalog.json; updated the reciter research and project status.
- The MP3 has not yet been downloaded into the repository, so no local asset path, measured duration, or SHA-256 is claimed. No video was rendered, and no Telegram integration or daily production schedule was enabled.


## 2026-12-14 — Bulk dua library source selected
- Verified the official OpenDua v0.0.5 download and developer documentation: 132 chapters, 267 entries, 262 canonical dua records, and 249 audio recordings; 230 entries have audio. The recordings are by Muhammad Jumah and the source publishes CC BY 4.0 terms and required attribution.
- Added docs/DUA_LIBRARY.md with the pinned dataset URL, source/licence credit, bulk-intake mapping requirements, and strict per-entry reference/audio review gates.
- Updated README.md and PROJECT_STATUS.md to distinguish a verified source inventory from an imported/approved production catalogue.
- The complete JSON snapshot has not been imported; no claim is made that 267 entries are production-ready. OD-113 remains the only individually auditioned recording. No video, Telegram, schedule, or production workflow was enabled.


## 2026-12-14 — Automated bulk source import prepared
- Added `.github/workflows/import-opendua-catalogue.yml` on main. It downloads the pinned official OpenDua v0.0.5 JSON, checks the expected inventory (132 chapters, 267 entries, 262 unique dua IDs, 249 recordings), rejects duplicate entry IDs, and commits the complete raw source snapshot to `data/sources/opendua-v0.0.5.json`.
- The workflow definition is committed (commit 46bfb118950f3947515ccfb6d8977d9b915fe905071f3f65349b22e428cd504a). The GitHub connector has not yet returned a workflow run for that commit; therefore the downloaded snapshot and validation are pending and are not claimed as complete.
- No production catalogue promotion, video render, Telegram integration, or schedule was enabled.


## 2026-12-14 — OpenDua raw source snapshot imported and verified
- First import attempt failed at checkout because the repository uses Git SHA-256 object format and the checkout action's SHA-1 client reported `mismatched algorithms: client sha1; server sha256`.
- Replaced checkout/push with a direct GitHub Contents API upload using the workflow's scoped `GITHUB_TOKEN`, avoiding a local Git clone and preserving the repository's object format.
- Corrected validation against the actual v0.0.5 schema: the inventory includes a `collections` count in addition to the four tracked counts, and the canonical 262 dua records live in the top-level `duas` array rather than being safely countable by traversing entry steps.
- Corrected the data/audio licence description in `docs/DUA_LIBRARY.md`: OpenDua's editorial translation/metadata/dataset structure and its Muhammad Jumah recordings are separately licensed CC BY 4.0; the underlying religious texts are not relicensed. Added the exact official attribution block and separate licence links.
- GitHub Actions import run 49180298281 completed successfully. It validated v0.0.5, 132 chapters, 267 entries, 262 unique canonical dua IDs, and 249 recordings, then committed the raw JSON snapshot as commit c0c60a1ba3cb52a34f1b92af267e9885fca2b9fe28fa581c19f2149249b5a1ee.
- Fetched the resulting repository file back from main and verified it exists at `data/sources/opendua-v0.0.5.json` (blob SHA 88a13afe83d530243548abc9878ca29987d637c69b1f6639ca0eaa1332315707; 656,144 characters).
- This is a raw source snapshot only, not a production catalogue import. No entries were promoted, no other recording was auditioned or approved, and no video, Telegram delivery, or daily schedule was enabled.


## 2026-12-14 — Bulk OpenDua review queue generated
- Created `data/review/opendua-v0.0.5-review.json` from the verified pinned source snapshot. It preserves 267 entries, 262 canonical dua records, all 249 recording occurrences, source chapter/tag/reciter metadata, exact audio URLs/durations, and original variation/step order.
- Added per-entry and per-dua review gates with default `pending` status and `production_eligible: false`; no item is automatically approved or promoted into `data/duas/catalog.json`.
- Re-fetched and parsed the committed review file. Structural checks passed: 267 entries, 262 canonical duas, 249 recording occurrences, all review gates pending, and 261 dua records linked to entries.
- Audit findings retained for review: 230 invocation entries, 21 instruction entries, 16 narration entries; no entry or dua has a populated references array; `sourceReference` values are collection locators, not verified hadith citations. Canonical `dua-000239` is currently unlinked. The 249 recording occurrences contain 248 unique recording IDs because one ID is referenced twice.
- Updated README, PROJECT_STATUS, and DUA_LIBRARY documentation to distinguish the imported source/review queue from production-approved content. OD-113 remains the only individually user-auditioned recording. No production schedule, Telegram delivery, or publishing was enabled.


## 2026-12-14 — Dua topic index added
- Generated `data/review/TOPIC_INDEX.md` from the committed OpenDua review queue. It indexes all 267 entries under 19 topic tags and includes entry IDs, titles, entry types, chapter IDs, and source locators. All 267 entries have at least one tag; entries can appear in multiple topics.
- Added explicit review guidance: topic labels/source locators are not proof of religious attribution; Qur'anic items require surah/ayah checks, hadith items require identifiable references, and audio audition is a separate gate.
- Confirmed this is navigation only. No source/text/audio status was changed, no dua was promoted, and `production_eligible` remains false throughout the review queue.


## 2026-12-14 — Preliminary source check batch 01
- Researched the first four waking-up entries against accessible Hadith/Qur'an sources and recorded candidate references, context, and unresolved checks in `data/review/SOURCE_CHECK_BATCH_01.md`.
- Located: Hisn al-Muslim 1 (Bukhari/Muslim locator) for entry 1; Sunan Ibn Majah 3878 for entry 2; At-Tirmidhi waking remembrance cross-reference for entry 3; Qur'an Āl `Imrān 3:190–200` for entry 4.
- Flagged entry 2's specific night-awakening context and entry 4's distinction between Qur'anic wording and the hadith about reciting the final verses.
- No reference status, text-review status, audio-review status, or production eligibility was changed. All four remain pending pending exact text/variant comparison, translation review, and individual audio audition.


## 2026-12-14 — Morning/evening source review batch 02
- Added `data/review/SOURCE_CHECK_BATCH_02.md` for entries 75–86 (12 records). Located Qur'anic references for Ayat al-Kursi and Al-Ikhlas/Al-Falaq/An-Nas, and source trails in Hisn al-Muslim and cited hadith collections for the remaining entries.
- Recorded context/production cautions for evening wording variants, repetition counts, source-specific hadith grading attribution, and separation of Qur'anic wording from hadith virtue reports.
- This remains preliminary source research. Exact Arabic/variant and translation review and individual recording audition remain pending for all 12. No JSON review status or production eligibility was changed.


## 2026-12-14 — Morning/evening source review batch 03
- Added `data/review/SOURCE_CHECK_BATCH_03.md` covering entries 87–98 (12 records), based on the corresponding Hisn al-Muslim morning/evening entries and their cited source trails.
- Recorded repetition counts and context distinctions, including entry 96's daytime condition, entry 97's evening-only condition, and the separate morning/evening variants for entries 89–90.
- Flagged entry 87 for exact Arabic variant comparison because the OpenDua string includes an inserted blessing phrase not present in the concise Hisn wording displayed on the consulted page.
- All 12 remain pending exact text/variant and translation review and individual audio audition. No review JSON state or production eligibility was changed.
