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

OpenDua publishes its own English translation, transliteration, editorial metadata, and dataset structure under CC BY 4.0. Its recordings by Muhammad Jumah are separately published under CC BY 4.0. The underlying Quranic, hadith, and supplication words are not claimed or relicensed by OpenDua; cite and verify those texts independently. Credit Hisn al-Muslim as the collection and do not imply endorsement by OpenDua, Ihsan Labs, or the Human Development Fund.

For the dataset and its editorial material, reproduce the official attribution block:

```text
OpenDua dataset v0.0.5 (https://opendua.org), by Ihsan Labs at the Human Development Fund. Based on Hisn al-Muslim by Sa'id ibn Ali ibn Wahf al-Qahtani. OpenDua editorial text, dataset structure and the recitation by Muhammad Jumah are licensed CC BY 4.0. OpenDua makes no ownership claim over the underlying religious texts.
```

- Data licence: https://opendua.org/licence/data
- Audio licence: https://opendua.org/licence/audio
- Required concise audio credit: `Recitation by Muhammad Jumah for OpenDua.`

## Bulk intake policy

The full dataset is the library source, not an automatic production approval. Import the complete source snapshot as a versioned source asset before mapping it into `data/duas/catalog.json`. Preserve stable entry IDs, chapter IDs, Arabic text, tags, variations, source references, recording IDs, exact audio URLs, and published durations.

Every imported item starts as `pending`, never production-ready by default. The intake process must:
1. Keep instructions, narrations, and contextual notes separate from words intended to be recited.
2. Preserve each variation and the order of recitation steps; do not merge separate duas or silently omit words.
3. Classify Quranic text separately from Sunnah supplications. Do not infer a hadith grading or a specific hadith citation from a Hisn al-Muslim entry number alone.
4. Require a traceable Quran reference or hadith/source reference before setting `attribution_verified: true`.
5. Keep entries with missing references in the review queue; do not render or publish them as verified prophetic duas.
6. Carry the exact audio URL, reciter identity, source duration, applicable CC BY 4.0 licence, and attribution. User approval of OD-113 is approval of that exact recording only, not every track.
7. Listen to each candidate recording before production to confirm it is the intended recitation, complete, intelligible, and has natural pauses. Never speed it up or cut words.
8. Preserve source version and IDs so future corrections can be traced without silently changing a previously reviewed dua.

## Important boundary

The OpenDua source contains a large, useful library, but it is not the whole dua universe and it has one reciter. Additional Quranic dua sources and other reciters can be added later only with independently checked references, voice quality, and reuse rights.

## Current state

The official v0.0.5 source snapshot is committed at `data/sources/opendua-v0.0.5.json`. A separate review queue is committed at `data/review/opendua-v0.0.5-review.json`; it preserves all 267 entries, 262 canonical dua records, all 249 recording occurrences, chapter/tag metadata, variation and step order, and exact audio URLs. Every record is marked pending and `production_eligible: false`.

Initial structural audit: 230 invocation entries, 21 instruction entries, 16 narration entries; zero entry-level or dua-level reference arrays are populated. The numbered `sourceReference` values are collection locators and must not be treated as hadith citations or authenticity grades. Of the 262 canonical dua records, 261 are linked from entries; `dua-000239` is preserved but currently unlinked. The source declares 249 recording occurrences, represented by 248 unique recording IDs because one ID is referenced twice. These anomalies are retained for review, not silently corrected.

Only Hisn al-Muslim no. 113 / OD-113 is individually recorded and user-auditioned. No bulk item is approved for production. No daily publishing or Telegram delivery is enabled.
