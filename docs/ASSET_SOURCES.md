# Asset sourcing and licensing notes

This document records candidate sources and the checks required before an asset
is added to a production catalogue. A source website being free to browse or
download is not enough: retain the exact asset URL and its applicable licence.

## Human dua recordings: OpenDua

- Source: https://opendua.org/
- Audio licence: https://opendua.org/licence/audio
- Downloads and dataset: https://opendua.hdfund.org/downloads/
- Current published recording set: Muhammad Jumah, MP3 recordings.
- The audio licence page states CC BY 4.0 and permits redistribution, hosting,
  inclusion in applications, adaptation/setting to picture, and commercial use.
- Required credit: "Recitation by Muhammad Jumah for OpenDua."
- Include a link to the CC BY 4.0 licence and do not imply endorsement by OpenDua,
  Ihsan Labs, or the Human Development Fund.
- The audio licence does not grant rights in the underlying Quran, hadith, or
  supplication wording. Verify each text and its religious source independently.
- This is one candidate voice only. Do not represent it as multiple reciters or
  as a substitute for the requested reciter variety.
- Pin a versioned audio URL and record the exact entry id, source reference,
  duration, licence URL, attribution, and downloaded file checksum before use.

## Natural-motion backgrounds: Pexels candidate source

- Source: https://www.pexels.com/videos/
- Terms: https://www.pexels.com/terms-of-service/
- Pexels grants a broad royalty-free licence for content marked with the Pexels
  licence, including modification and commercial/non-commercial use.
- Do not redistribute a clip as a standalone stock file. The terms distinguish
  a combined new creative work from standalone redistribution.
- Review the exact clip page and any depicted-person/property rights before use.
  Save the exact clip URL, contributor, download date, licence type, and checksum.
- No Pexels clip has yet been selected or added to the project.

## Arabic font: Amiri

- Source: https://github.com/aliftype/amiri
- Licence: SIL Open Font Licence (OFL), as listed by CTAN:
  https://ctan.org/pkg/amiri
- Candidate for shaping Arabic text into transparent PNG overlays.
- Keep the font licence and copyright notice with any redistributed font files.
- Proper Arabic shaping and right-to-left layout must be tested visually before
  using an overlay in production.

## Current decision

OpenDua is a documented, potentially usable human recording source, not yet an
imported production asset. The audio catalogue remains empty until individual
entries and their religious references are checked. The scenes catalogue also
remains empty until exact clips and licences are reviewed. No assets are
downloaded or bundled by this change.

## Natural-motion backgrounds: Pixabay candidate source

- Source: https://pixabay.com/videos/
- Licence summary: https://pixabay.com/service/license-summary/
- Pixabay permits free use and adaptation without required attribution, including
  commercial use, subject to its prohibited-use rules.
- Do not redistribute content as a standalone stock file. Check trademarks,
  recognizable people, privacy/publicity rights, and any additional rights.
- For every chosen clip, retain the exact asset page URL, creator, download date,
  licence evidence, and file checksum.
- No Pixabay clip has yet been selected or added to the project.

## 2026-12-14 — Individual motion-background candidates (not imported)

The following exact Pexels pages identify the clips as free under the Pexels
licence. They are candidates only; no file has been downloaded, visually
reviewed frame-by-frame, or added to the scene catalogue.

1. Ocean waves, aerial, vertical:
   - https://www.pexels.com/video/serene-ocean-waves-aerial-view-36852907/
   - Creator: Siarhei Nester; 2160x3840 (9:16), 17 seconds, 60 fps.
2. Forest waterfall, vertical:
   - https://www.pexels.com/video/serene-forest-waterfall-cascading-in-sunlight-31194458/
   - Creator: Engin Akyurt; 2160x3840 (9:16), 59 seconds, 29.97 fps.

Before import, download the exact source file and inspect it for visible people,
brands, overlays, audio tracks, and suitability behind Arabic text. Preserve
the source page, creator, date, licence evidence and SHA-256 checksum in the
scene manifest. Do not treat a search result or a free-download label as a
substitute for checking the current Pexels licence and the actual clip.

## Dua recording candidate — Wikimedia Commons Qunut (pending verification)

- File page: https://commons.wikimedia.org/wiki/File:Doa_Qunut.ogg
- The page describes a 27-second Qunut dua recording, uploaded as own work by
  PeaceSeekers on 2024-04-04, and lists CC0 1.0.
- This is a dua-specific candidate, not a Quran recitation or adhan.
- The actual reciter is not named. The audio has not yet been listened to or
  checked word-for-word against an authoritative Qunut text. Do not import or
  count it as a second identified reciter until those checks are complete.
- Commons file SHA-1 shown on the page:
  8ac026dfdc2fb338902000a7a6262fd0c57f5489

- Related second recording: https://commons.wikimedia.org/wiki/File:Qunut_Nazilah.ogg
  (31 seconds, uploaded by the same Commons user PeaceSeekers, also marked
  CC0 1.0). This is another Qunut recording, not proof of another reciter:
  the actual speaker is unnamed and may be the same voice. Both recordings
  remain unverified and unimported until the original media can be listened to
  and compared word-for-word with a reliable text.
- The current inspection environment could verify the file pages and licence
  metadata but could not retrieve the original Ogg media. Do not infer audio
  quality, voice identity, or wording from the page metadata.
