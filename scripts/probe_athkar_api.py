#!/usr/bin/env python3
"""Read-only probe of the public Athkar API; never downloads or alters audio."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = "https://athkar-api.thkeecdn.com/v1"
AUDIO_HOST = "athkar-audio.thkeecdn.com"


def get_json(path: str) -> object:
    request = Request(
        f"{BASE}{path}",
        headers={"User-Agent": "Ad3ya-Automation/athkar-read-only-probe"},
    )
    try:
        with urlopen(request, timeout=25) as response:
            if response.status != 200:
                raise RuntimeError(f"{path}: HTTP {response.status}")
            return json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"{path}: {exc}") from exc


def rows(payload: object, *keys: str) -> list[dict]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    if isinstance(payload, dict):
        for key in keys:
            value = payload.get(key)
            if isinstance(value, list):
                return [item for item in value if isinstance(item, dict)]
    return []


def main() -> int:
    readers_payload = get_json("/readers")
    adhkar_payload = get_json("/adhkar?limit=100")

    readers = rows(readers_payload, "readers", "data", "items")
    adhkar = rows(adhkar_payload, "data", "adhkar", "items")

    reader_names: dict[str, str] = {}
    for reader in readers:
        slug = str(reader.get("id") or reader.get("slug") or reader.get("reader") or "").strip()
        name = str(reader.get("name") or reader.get("display_name") or slug).strip()
        if slug:
            reader_names[slug] = name

    candidates = []
    for dhikr in adhkar:
        if dhikr.get("status") != "published":
            continue
        references = dhikr.get("references")
        if not isinstance(references, list) or not references:
            continue
        recordings = dhikr.get("recordings")
        if not isinstance(recordings, list):
            continue
        for recording in recordings:
            if not isinstance(recording, dict):
                continue
            reader = str(recording.get("reader") or "").strip()
            files = recording.get("files")
            if not reader or not isinstance(files, list):
                continue
            audio_url = next(
                (
                    str(item.get("url"))
                    for item in files
                    if isinstance(item, dict)
                    and item.get("url")
                    and str(item["url"]).startswith("https://")
                    and __import__("urllib.parse", fromlist=["urlparse"]).urlparse(
                        str(item["url"])
                    ).hostname == AUDIO_HOST
                ),
                None,
            )
            if audio_url:
                candidates.append(
                    {
                        "dhikr_id": dhikr.get("id"),
                        "text_ar": dhikr.get("text_ar"),
                        "status": dhikr.get("status"),
                        "references": references,
                        "reader": reader,
                        "reader_name": reader_names.get(reader, reader),
                        "duration_ms": recording.get("duration_ms"),
                        "audio_url": audio_url,
                    }
                )

    unique_readers = sorted({item["reader"] for item in candidates})
    report = {
        "api_base": BASE,
        "reader_endpoint_count": len(readers),
        "reader_endpoint_slugs": sorted(reader_names),
        "first_page_adhkar_count": len(adhkar),
        "published_referenced_audio_candidates_first_page": len(candidates),
        "candidate_reader_slugs": unique_readers,
        "sample": candidates[0] if candidates else None,
        "note": (
            "Read-only metadata probe. Audio has not been listened to or approved. "
            "Provider documentation says recordings are trimmed and loudness-matched; "
            "human review must confirm words and natural pauses."
        ),
    }
    Path("artifacts").mkdir(exist_ok=True)
    Path("artifacts/athkar-api-probe.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not readers:
        print("WARNING: reader endpoint response shape was not recognized.", file=sys.stderr)
    if not adhkar:
        print("WARNING: adhkar endpoint response shape was not recognized.", file=sys.stderr)
    if not candidates:
        print("WARNING: no published, referenced audio candidate found in first page.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
