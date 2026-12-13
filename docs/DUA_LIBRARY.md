# Dua library source and bulk intake

## Selected source

OpenDua's version-pinned Hisn al-Muslim dataset is the first bulk source for the project's dua library.

- Dataset: `v0.0.5`, released 2026-11-21
- Pinned JSON: https://opendua.hdfund.org/v0.0.5/catalogue.json
- API documentation: https://opendua.org/developers
- Collection: Hisn al-Muslim
- Dataset inventory: 132 chapters, 267 entries, 262 canonical dua records, 249 audio recordings
- Audio coverage: 230 entries have audio; the recording set is by Muhammad Jumah
- Audio URL pattern is supplied per recording; do not construct or guess a URL if the source record is missing it.

## Licence and credit

OpenDua states that its dataset/editorial material and recordings are CC BY 4.0. Preserve the source's attribution and licence notice when redistributing the data or audio. Required audio credit:

`Recitation by Muhammad Jumah for OpenDua.`

Licence: https://opendua.org/licence/audio

The dataset is based on Hisn al-Muslim by Sa'id ibn Ali ibn Wahf al-Qahtani. OpenDua does not claim ownership of the underlying Quranic, hadith, or supplication texts. Credit the underlying collection and keep OpenDua's own attribution distinct.

## Bulk intake policy

The full dataset is the library source, not an automatic production approval. Import the complete source snapshot as a versioned source asset before mapping it into `data/duas/catalog.json`. Preserve stable entry IDs, chapter IDs, Arabic text, tags, variations, source references, recording IDs, exact audio URLs, and published durations.

Every imported item starts as `candidate`, never production-ready by default. The intake process must:
1. Keep instructions, narrations, and contextual notes separate from words intended to be recited.
2. Preserve each variation and the order of recitation steps; do not merge separate duas or silently omit words.
3. Classify Quranic text separately from Sunnah supplications. Do not infer a hadith grading or a specific hadith citation from a Hisn al-Muslim entry number alone.
4. Require a traceable Quran reference or hadith/source reference before setting `attribution_verified: true`.
5. Keep entries with missing references in the review queue; do not render or publish them as verified prophetic duas.
6. Carry the exact audio URL, reciter identity, source duration, CC BY 4.0 licence, and attribution. User approval of OD-113 is approval of that exact recording only, not every track.
7. Listen to each candidate recording before production to confirm it is the intended recitation, complete, intelligible, and has natural pauses. Never speed it up or cut words.
8. Preserve source version and IDs so future corrections can be traced without silently changing a previously reviewed dua.

## Important boundary

The OpenDua source contains a large, useful library, but it is not the whole dua universe and it has one reciter. Additional Quranic dua sources and other reciters can be added later only with independently checked references, voice quality, and reuse rights.

## Current state

The source and its counts/licence have been verified from OpenDua's official download, developer, and licence pages. The full 729 KB JSON has not yet been committed to this repository, and the 267 entries have not yet been imported into the production catalogue. Only Hisn al-Muslim no. 113 / OD-113 is individually recorded and user-auditioned. No daily publishing or Telegram delivery is enabled.
