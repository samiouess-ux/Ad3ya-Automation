# Development Log

## 2026-12-13 — Repository access and project baseline
- Rechecked main before writing; the repository initially contained .gitignore, LICENSE, and README.md only.
- GitHub write access succeeded on this attempt.
- Added PROJECT_STATUS.md and fetched it back from main to verify the committed content.
- No production workflow, Telegram credentials, schedule, rendering code, or external project was changed.
- Added docs/INITIAL_ARCHITECTURE.md with the proposed content-to-Telegram pipeline, licensing checks, audio-preservation rules, validation gates, and initial folder layout.

## 2026-12-13 — Phase 1 foundation
- Added a standard-library catalogue validator for dua attribution/source requirements, human-only audio, preservation rules, and explicit reuse permissions.
- Added empty JSON catalogues for duas, reciters, and scenes; left them empty rather than inventing religious content or using unverified recordings/visuals.
- Added unit tests and a GitHub Actions test workflow.
- Expanded README with project constraints and local test command.
- CI was previously observed in progress; successful completion was not confirmed.

## 2026-12-13 — Publishing metadata validation
- Added ad3ya/metadata.py to reject non-9:16 dimensions, missing captions, hashtag counts other than five, duplicate/invalid hashtags, and any music flag.
- Added unit tests for valid metadata and the main rejection cases.
- CI result for this stage was not confirmed by the available workflow lookup.

## 2026-12-13 — Phase 2 initial renderer
- Added ad3ya/render.py with FFmpeg command construction and post-render checks.
- Background video is looped/cropped to 1080x1920; Arabic text is supplied as a transparent PNG prepared with proper RTL shaping, rather than relying on FFmpeg drawtext.
- The supplied human audio stream is mapped directly and stream-copied. No audio filter, speed change, fade, or music track is added. Unsupported MP4 audio codecs fail rather than being silently converted.
- Added renderer command tests and docs/RENDERING.md.
- GitHub accepted the three new files. The Python tests and a real FFmpeg render have not yet been executed/confirmed; no real assets are in the repository.
- Updated project status to distinguish implemented code from unverified runtime behavior.
- No Telegram integration, production schedule, or changes to any other repository.

## 2026-12-13 — Asset source review and Arabic hashtag fix
- Reviewed OpenDua's published audio licence: its Muhammad Jumah recordings are offered under CC BY 4.0, with attribution and a licence link required; the licence does not cover the underlying religious text.
- Documented OpenDua, Pexels per-asset review requirements, and Amiri OFL in docs/ASSET_SOURCES.md. No assets were downloaded or added; catalogues remain empty.
- Found and corrected over-escaped Unicode regex in ad3ya/metadata.py, which rejected Arabic and Latin hashtags. Added tests for mixed Arabic/Latin hashtags and invalid whitespace.
- The first renderer workflow run failed before setup-python/tests: checkout could not fetch its superseded commit SHA. This was a checkout/ref race, not a Python test failure.
- Updated the workflow to test current main on push, keep exact SHA on pull requests, and cancel superseded runs. Latest workflow result is pending.
- No new reciter beyond the one documented candidate is claimed; no Telegram integration or schedule was added.
