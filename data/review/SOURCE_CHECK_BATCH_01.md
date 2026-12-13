# Source check batch 01 — waking-up entries

Date: 2026-12-14  
Scope: OpenDua v0.0.5 entries `entry-000001` to `entry-000004` only.

> This is a preliminary source-check record, not a religious ruling and not a production approval. No review state in `data/review/opendua-v0.0.5-review.json` has been changed. All four entries remain pending and `production_eligible: false`.

## Findings

### entry-000001 / dua-000001 — الحمد لله الذي أحيانا بعد ما أماتنا

- Candidate reference: Hisn al-Muslim 1; the displayed reference cites Al-Bukhari (with Fath al-Bari 11/113) and Muslim 4/2083.
- Evidence: Sunnah.com Hisn al-Muslim, chapter “When waking up”, item 1; Casa del Islam Hisn al-Muslim item 1.
- Source links:
  - https://sunnah.com/hisn
  - https://www.casadelislam.com/hadices/hisn/1
- Preliminary result: wording and attribution locator corroborated by two accessible Hisn al-Muslim editions. The exact hadith numbering should be resolved against the selected Arabic/English hadith edition before final approval.
- Still pending: exact Arabic orthography/diacritics comparison, translation review, audio audition.

### entry-000002 / dua-000002 — لا إله إلا الله وحده لا شريك له...

- Candidate reference: Sunan Ibn Majah 3878 (Book 34, Hadith 52); Sunnah.com displays grade “Sahih (Darussalam)”. Hisn al-Muslim 2 identifies its wording as from Ibn Majah 2/335 and cites the associated virtue report.
- Evidence: https://sunnah.com/ibnmajah:3878
- Important context: the Arabic chapter title is “What one says when waking from the night” and the narration begins `مَنْ تَعَارَّ مِنَ اللَّيْلِ` (one who wakes during the night). Do not describe this as exclusively a morning remembrance. The source also contains a narrator's alternate wording concerning whether the supplication is answered.
- Preliminary result: source and core wording are corroborated; context should be labeled “waking during the night”.
- Still pending: exact text/variant comparison, translation review, audio audition.

### entry-000003 / dua-000003 — الحمد لله الذي عافاني في جسدي...

- Candidate reference: Jami` at-Tirmidhi, cited in Hisn al-Muslim as 5/473; also cross-referenced there to Al-Albani, Sahih al-Tirmidhi 3/144.
- Evidence:
  - https://www.casadelislam.com/hadices/hisn/1
  - https://sunnah.com/tirmidhi/48/32 (Jami` at-Tirmidhi 3401 includes this waking remembrance in its narration)
- Preliminary result: wording and source trail corroborated. Keep the book/page reference from Hisn al-Muslim alongside the modern hadith number; do not silently replace one numbering system with another.
- Still pending: precise variant/chain grading review, exact Arabic comparison, translation review, audio audition.

### entry-000004 / dua-000004 — Āl `Imrān 3:190–200

- Candidate Qur'anic reference: Surah Āl `Imrān, verses 190–200.
- Evidence: Sunnah.com Hisn al-Muslim 4 explicitly identifies Qur'an 3:190–200 and also cites the Bukhari/Muslim report about reciting the last ten verses of Āl `Imrān. Quranic Arabic Corpus identifies chapter 3 and verse 190; a second Quran text source displays the Arabic of the passage.
- Source links:
  - https://sunnah.com/hisn
  - https://corpus.quran.com/translation.jsp?chapter=3&verse=190
  - https://www.quranwithismail.com/quran/3/190
- Important distinction: the Qur'an reference verifies the passage as Qur'anic text; the hadith context supports the practice of reciting the last verses after waking, not a claim that every word is a separate prophetic supplication.
- Preliminary result: Qur'anic passage identified, but the imported text is a single long block with separators and orthographic/diacritic differences. It must be compared verse-by-verse against the chosen Uthmani mushaf before any text approval.
- Still pending: verse-by-verse Arabic verification, translation check, recitation/audio completeness and audition.

## Gate status

| Entry | Candidate source located | Text verified | Audio reviewed | Production eligible |
|---|---|---|---|---|
| entry-000001 | Yes | Pending | Pending | No |
| entry-000002 | Yes | Pending | Pending | No |
| entry-000003 | Yes | Pending | Pending | No |
| entry-000004 | Yes | Pending | Pending | No |

No entry was promoted. Do not change this gate based only on the presence of a source URL.
