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
- Added ad3ya/overlay.py to create centered transparent PNG overlays with Arabic reshaping and bidirectional text handling, using Pillow, arabic-reshaper, and python-bidi.
- Added word-boundary wrapping and explicit overflow rejection to avoid clipped Arabic text.
- Added requirements.txt and unit tests for empty text, missing font, and invalid dimensions.
- Updated docs/RENDERING.md with installation and CLI instructions.
- Latest fix avoids applying bidi processing twice.

## 2026-12-14 — Arabic overlay CI verification and font clearance
- Verified GitHub Actions run 49175809887 on commit 6f15c283928416b831f6e2332f422b3ff790d8999e27e6b6b2f96030bf00c789: job, checkout, Python setup, and all unit tests completed successfully.
- Confirmed the official Amiri project publishes the typeface under the SIL Open Font License. No font binary has been downloaded or committed yet; real Arabic PNG rendering and visual inspection remain pending.
- Updated PROJECT_STATUS.md to reflect the confirmed run and remaining release blockers.
- No real audio/background assets, Telegram integration, secrets, or daily schedule were added.
