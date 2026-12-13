#!/usr/bin/env python3
"""Read-only probe of the public Athkar API; never downloads or alters audio."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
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
    readers = rows(readers_payload, "readers", "data", "items")

    reader_names: dict[str, str] = {}
    for reader in readers:
        slug = str(reader.get("id") or reader.get("slug") or reader.get("reader") or "").strip()
        name = str(reader.get("name") or reader.get("display_name") or slug).strip()
        if slug:
            reader_names[slug] = name

    # Read the complete cursor-paginated catalogue, capped defensively at 50 pages.
    adhkar: list[dict] = []
    cursor: str | None = None
    pages = 0
    while pages < 50:
        query = {"limit": "100"}
        if cursor:
            query["cursor"] = cursor
        payload = get_json("/adhkar?" + urlencode(query))
        page_rows = rows(payload, "data", "adhkar", "items")
        if not page_rows:
            break
        adhkar.extend(page_rows)
        pages += 1
        cursor_value = payload.get("next_cursor") if isinstance(payload, dict) else None
        cursor = str(cursor_value) if cursor_value is not None else None
        if cursor is None:
            break

    status_counts = Counter(str(item.get("status") or "missing") for item in adhkar)
    with_references = [item for item in adhkar if isinstance(item.get("references"), list) and item["references"]]
    with_audio = [item for item in adhkar if isinstance(item.get("recordings"), list) and item["recordings"]]

    examples = []
    all_recording_readers: set[str] = set()
    candidates = []
    for dhikr in adhkar:
        recordings = dhikr.get("recordings")
        if not isinstance(recordings, list):
            continue
        for recording in recordings:
            if not isinstance(recording, dict):
                continue
            reader = str(recording.get("reader") or "").strip()
            if reader:
                all_recording_readers.add(reader)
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
                    and urlparse(str(item["url"])).hostname == AUDIO_HOST
                ),
                None,
            )
            if not audio_url:
                continue
            example = {
                "dhikr_id": dhikr.get("id"),
                "text_ar": dhikr.get("text_ar"),
                "status": dhikr.get("status"),
                "references": dhikr.get("references") or [],
                "reader": reader,
                "reader_name": reader_names.get(reader, reader),
                "duration_ms": recording.get("duration_ms"),
                "audio_url": audio_url,
            }
            if len(examples) < 5:
                examples.append(example)
            if dhikr.get("status") == "published" and example["references"]:
                candidates.append(example)

    report = {
        "api_base": BASE,
        "reader_endpoint_count": len(readers),
        "reader_endpoint": [
            {
                "slug": str(item.get("id") or item.get("slug") or item.get("reader") or ""),
                "name": str(item.get("name") or item.get("display_name") or ""),
            }
            for item in readers
        ],
        "reader_slugs_found_in_recordings": sorted(all_recording_readers),
        "pages_read": pages,
        "total_adhkar_read": len(adhkar),
        "status_counts": dict(status_counts),
        "entries_with_references": len(with_references),
        "entries_with_audio": len(with_audio),
        "published_referenced_audio_candidates": len(candidates),
        "audio_examples": examples,
        "approved_candidate": candidates[0] if candidates else None,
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
