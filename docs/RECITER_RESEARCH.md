# Reciter research — reuse approval register

Research date: 2026-12-14

This register is intentionally conservative. A freely playable/downloadable file is not automatically cleared for redistribution, editing, or use in a monetized short-form video. The voice must also be a suitable solo human dua recitation, not merely ambient devotional audio.

## Approved candidate: Muhammad Jumah (dua recordings)

- Source: OpenDua audio release v0.0.3.
- Source page: https://opendua.hdfund.org/downloads/
- Licence: CC BY 4.0, explicitly covering the recordings by Muhammad Jumah.
- Licence text: https://opendua.org/licence/audio
- Scope: redistribution, hosting, app inclusion, adaptation/setting to picture, and commercial use are expressly permitted.
- Required credit: "Recitation by Muhammad Jumah for OpenDua."
- Include the CC BY 4.0 licence link and do not imply endorsement.
- OpenDua reports 249 tracks covering 230 recitable entries, all by this one reciter.
- Text rights are separate: OpenDua does not grant rights in the underlying Quran, hadith, or dua wording. Verify text and source independently.
- Approval status: source-level licence verified; individual tracks still need to be selected, downloaded, checked for completeness/quality, hashed, and entered into the catalogue. No track is currently imported.

## Rejected: Wikimedia Commons Qunut recordings from PeaceSeekers

- Doa Qunut.ogg: https://commons.wikimedia.org/wiki/File:Doa_Qunut.ogg
- Qunut Nazilah.ogg: https://commons.wikimedia.org/wiki/File:Qunut_Nazilah.ogg
- The file pages mark the recordings CC0 1.0, but the actual reciter is not identified.
- The user listened to the sent Qunut recording and confirmed it is not a proper reciter/recitation suitable for this project's voice requirement.
- Decision: reject this candidate; do not download, import, catalogue, or count it as a second reciter. The related Qunut Nazilah file is also not accepted as evidence of another voice: it is from the same uploader and has no identified reciter.
- A permissive licence does not make an unsuitable recording acceptable.

## Not approved: OpenAthan / AlAdhan dua recording

- OpenAthan rights register: https://github.com/OpenAthan-Project/openathan/blob/main/AUDIO-LICENSES.md
- It records approval of a supplied 21.45-second "Dua" MP3 from AlAdhan / Islamic Network for the OpenAthan project, but says the reciter and exact upstream variant are not independently identified.
- The permission basis recorded there is for redistribution/bundling in a free application without ads or in-app purchases. It does not expressly establish permission for public social-media video use or possible monetization.
- The recording's on-device listening/qualification is also separate from the rights register's text check.
- Decision: do not import or count as a second reciter. Could be reconsidered only after direct written permission for our intended video use, clarity on the actual voice, and listening review.

## Not approved: Masmaa field recordings

- Masmaa archive: https://www.masmaa.org/en/archive/4
- Search surfaced CC0 recordings described as public devotional supplication broadcasts / mosque soundscapes. These are ambient field recordings, not identified solo reciter performances.
- They do not meet the requested clean, beautiful, standalone reciter voice. Do not use as a reciter track.

## Not approved as a dua voice: Copyright Free Sadaqah

- Source: https://copyright-free-sadaqah.github.io/
- The page describes Quran recitation recordings under CC0 1.0, not a verified collection of dua recordings. It does not meet the current dua-reciter need.
- Do not add these Quran tracks to the dua catalogue or relabel them as duas.

## Not approved for redistribution: general Quran audio aggregators

- Projects such as Quranic Universal Audio explicitly state that their own metadata/alignment licence does not relicense third-party recitation audio.
- Islamic Network / AlQuran.cloud terms and forum replies distinguish permission from the platform from copyright retained by individual reciters. Do not treat a platform reply as a blanket licence for every recording or for social-video/monetized use.
- A website or API making audio accessible is not sufficient evidence of redistribution rights.

## Current decision

Only one source-level-cleared and identified dua reciter has been found: Muhammad Jumah via OpenDua. No second distinct, suitable dua reciter has been approved. Do not invent a multi-voice catalogue, scrape arbitrary MP3s, or import audio with unclear rights. Continue searching for recordings whose rights holder explicitly permits redistribution and setting the recording to video, including commercial use if the project may later be monetized.


## Candidate API: Athkar API (free, no key)

- Official API site: https://athkar.thkee.com/en/
- Quick start: https://athkar.thkee.com/en/quickstart/
- Audio guide: https://athkar.thkee.com/en/guides/audio/
- API base: https://athkar-api.thkeecdn.com/v1
- The provider states that the API needs no key or sign-up, has no fixed quota for normal use, and is free for any use. Its site also states that the content and audio are open for use in free or paid apps.
- Audio is exposed per dhikr under `recordings[]`; each recording identifies a reader slug and one or more audio files. `GET /v1/readers` lists available reader voices. The docs' example identifies `hamad-aldurayhim` (Hamad Al-Durayhim), but the complete reader list and the actual number of distinct voices have not yet been independently retrieved.
- Audio files are documented as AAC in MP4 containers. The provider says recordings were trimmed and loudness-matched to -16 LUFS. This requires listening checks against the Arabic text: verify no words or meaningful natural pauses were cut. Do not speed up, time-stretch, or further trim them in our renderer.
- The API is explicitly marked beta. Each dhikr has a `status` value (`draft`, `in_review`, or `published`) and structured Quran/hadith references. Only use `published` entries with a complete, independently checked source reference; do not treat every returned entry as religiously approved.
- Provider's public pages make a broad "free for any use" statement, but no separate per-recording Creative Commons identifier or downloadable licence text was located in the documentation reviewed. Preserve the provider's exact terms and re-check them before importing or redistributing any audio file.
- Decision: promising API source and suitable for a no-key technical integration test, but no audio is approved yet. First retrieve the actual reader list and a published dua with references, download one sample without modifying it, and have the user listen for voice quality, complete wording, and natural pauses. Do not count it as a second approved reciter or add it to the production catalogue until that review passes.
- Example documented sample (ID 1): https://athkar-audio.thkeecdn.com/hamad-aldurayhim/1.84509ed8.m4a . This is an API documentation example, not yet a project-approved asset.


### Live probe result — 2026-12-14
- Added and ran a read-only GitHub Actions probe against the live API. The reader endpoint returned exactly one reader: Hamad Al-Durayhim (`hamad-aldurayhim`).
- The complete cursor-paginated catalogue returned 243 adhkar across 3 pages. All 243 currently report `status: draft`; 0 entries contain references; 242 have audio; all recording slugs found belong to the same one reader.
- Therefore there are currently 0 entries meeting the minimum gate of published + referenced + audio. The API is not a usable verified-content source for this project yet, despite the provider's broad free-use statement.
- A sample audio URL is available for listening to voice quality only (not for production use): https://athkar-audio.thkeecdn.com/hamad-aldurayhim/3.924d0f5e.m4a . Its matching entry is draft and has no source reference. The sample must not be imported or used in a video.
- Decision: reject Athkar for production at this time. Reconsider only after the provider publishes entries with complete references and adds suitable additional readers or another verified source supplies them. The API probe is read-only and has not modified or downloaded audio.


### Additional reciter candidate — Shaykh Yahya Hawwa (2026-12-14)
- A full Arabic/English-introduction Hisn al-Muslim audio production recited by Hafiz Shaykh Yahya Hawwa is documented by multiple pages identifying the publisher as Angelwing. It covers the book in two volumes; a current web page also exposes the full recording as two continuous parts.
- Evidence: Google Play app description identifies the reciter and says the app includes the audio; publisher/distributor descriptions identify the Angelwing production. A public player page embeds Part One, but explicitly asks users to support/buy from the publisher.
- This is a genuinely different named voice from Muhammad Jumah and Hamad Al-Durayhim, and is a promising voice-quality candidate. However, no public licence authorizing copying, editing, rehosting, or placing the recording into monetizable TikTok/YouTube videos was found. Public availability and free listening are not redistribution rights.
- Decision: do not download/import, cut into per-dua clips, or use in production. Do not count as an approved second reciter. Keep as an unapproved candidate unless the publisher provides an explicit reuse licence or a verified open-licensed release is located.
- No contact was made and no permission request was sent. This research does not change the approved catalogue: Muhammad Jumah remains the only source-level-cleared dua reciter; individual audio/text pairs still require review.


## User voice-quality selection — 2026-12-14
- The user listened to an OpenDua sample attributed to Muhammad Jumah and explicitly approved the voice quality for the project.
- Decision: start the project with Muhammad Jumah as the first selected reciter. The approval concerns the voice quality and does not automatically approve every one of the 249 tracks.
- The OpenDua audio release remains licensed CC BY 4.0 for redistribution, adaptation/setting to picture, and commercial use, with the required credit: "Recitation by Muhammad Jumah for OpenDua." Include the licence link and do not imply endorsement.
- Next import gate: choose one actual dua track, independently verify the Arabic text and its Quran/Sunnah reference, listen/check completeness and natural pauses, record exact source URL, duration and SHA-256, then add only that reviewed file to the catalogue.
- Do not enable daily production yet. Continue adding additional well-known reciters only when the voice is suitable and the exact audio rights cover video reuse.


## Track-level selection — OpenDua OD-113 (2026-12-14)
- Selected dua: "دعاء الفزع في النوم ومن بُلِيَ بالوحشة", Hisn al-Muslim no. 113.
- Arabic text verified against the published Hisn al-Muslim text: "أعوذ بكلمات الله التامات من غضبه وعقابه، وشر عباده، ومن همزات الشياطين وأن يحضرون".
- Source references: Sunan Abi Dawud 3893 and Jami' al-Tirmidhi 3528; cited in Hisn al-Muslim with reference to Sahih al-Tirmidhi 3/171. Verification pages: https://d1.islamhouse.com/data/ar/ih_books/single_01/ar_Hisn_Almuslim1436.pdf#page=78 and https://www.arabic-keyboard.info/books/ar/read-book/حصن-المسلم-من-أذكار-الكتاب-والسنة .
- Audio: https://audio.opendua.org/hisn/v0.0.3/OD-113.mp3 ; OpenDua audio release v0.0.3; source-level CC BY 4.0 permission applies, with required credit "Recitation by Muhammad Jumah for OpenDua." Licence: https://opendua.org/licence/audio .
- The user listened to this exact OD-113 recording and confirmed it sounds good on 2026-12-14. This is the user’s audio-quality audition, not a claim that the project downloaded or technically measured the file.
- Status: first selected dua and user-auditioned recording; metadata is in data/duas/catalog.json. The MP3 has NOT yet been downloaded into the repository; local path, duration re-check, SHA-256, and audio-asset catalogue entry remain pending. No video render or production enablement.
