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
- Added scripts/render_sample_overlay.py to render the Quranic supplication "رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ" using official Amiri at 1080x1920.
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

## 2026-12-14 — Qunut voice lead and exact scene candidates
- Found a dua-specific 27-second Qunut recording on Wikimedia Commons, uploaded as the uploader's own work by PeaceSeekers and marked CC0 1.0. This is a promising lead, but the actual reciter is unnamed and the audio/text have not yet been verified; it remains provisional and was not imported.
- Identified two exact vertical Pexels background candidates: Siarhei Nester's 17-second 9:16 ocean aerial (2160x3840) and Engin Akyurt's 59-second 9:16 forest waterfall (2160x3840). Both pages show the Pexels free licence. They remain candidates pending download, visual/audio inspection, and manifest checksums.
- Updated docs/RECITER_RESEARCH.md and docs/ASSET_SOURCES.md. No audio/video assets were downloaded or added to catalogues; no production schedule or Telegram delivery was enabled.

## 2026-12-14 — Second Commons Qunut file and media-inspection limitation
- Verified a second dua-specific file, Qunut Nazilah.ogg (31 s), also uploaded by PeaceSeekers as own work and marked CC0 1.0. It is a separate recording, but the same uploader and unnamed voice mean it is not evidence of a second distinct reciter.
- Re-opened the first Doa Qunut.ogg page and confirmed its 27-second duration, uploader, CC0 terms, and file checksum. Attempted to retrieve the original Ogg for listening/inspection, but the media host was inaccessible to the current inspection environment. No audio-quality, voice-identity, wording, or completeness claims are made.
- Updated docs/RECITER_RESEARCH.md. Both files remain provisional; no audio was imported and catalogues remain empty.
