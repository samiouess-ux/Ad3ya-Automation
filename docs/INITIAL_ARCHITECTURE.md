# Initial Architecture

The project is independent from all Quran-video repositories and workflows.

## Proposed pipeline
1. Select a dua/reminder from a reviewed catalogue.
2. Validate the Arabic text, meaning, source, and attribution category (Quran, authenticated Sunnah, or general authored wording).
3. Select a human voice recording with documented reuse permission. Preserve the source audio exactly: no speed changes, word cuts, or removal of natural pauses.
4. Select a licensed natural-motion visual and record its source and license. Rotate scenes to avoid repetitive backgrounds.
5. Render a vertical 9:16 MP4 with no music.
6. Validate dimensions, audio integrity, text completeness, and absence of music.
7. Generate a caption and exactly five relevant hashtags.
8. Send the finished MP4 to the project's separate Telegram review bot.
9. Record content/audio/scene identifiers and delivery outcome to prevent accidental repeats.

## Operating constraints
- Prefer free and open-source tools; keep cloud use within free tiers where possible.
- TikTok upload is manual; Telegram is for review and download.
- No daily production schedule until the full pipeline passes an end-to-end test.
- Never use a recording or background solely because it is downloadable for free; verify its reuse license first.
- Keep secrets out of Git and never place tokens in logs.

## Initial repository layout
```text
.github/workflows/
ad3ya/content/
ad3ya/audio/
ad3ya/visuals/
ad3ya/render/
ad3ya/validation/
ad3ya/delivery/
data/duas/
data/reciters/
data/scenes/
tests/
docs/
README.md
PROJECT_STATUS.md
DEVELOPMENT_LOG.md
```
