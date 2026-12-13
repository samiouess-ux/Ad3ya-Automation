"""Validate content and media catalogue records before rendering.

This module intentionally uses only the Python standard library.
"""
from __future__ import annotations

from typing import Any

CONTENT_TYPES = {"quran", "sunnah", "general"}


def validate_dua(item: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in ("id", "text_ar"):
        if not isinstance(item.get(field), str) or not item[field].strip():
            errors.append(f"missing or empty {field}")
    kind = item.get("type")
    if kind not in CONTENT_TYPES:
        errors.append("type must be quran, sunnah, or general")
    if kind in {"quran", "sunnah"}:
        if not isinstance(item.get("source"), str) or not item["source"].strip():
            errors.append("Quran/Sunnah entries require a source reference")
        if item.get("attribution_verified") is not True:
            errors.append("Quran/Sunnah attribution must be verified")
    if kind == "general" and item.get("attributed_to_prophet") is True:
        errors.append("general wording must not be attributed to the Prophet")
    return errors


def validate_asset(item: dict[str, Any], label: str) -> list[str]:
    errors: list[str] = []
    for field in ("id", "path", "license", "source_url"):
        if not isinstance(item.get(field), str) or not item[field].strip():
            errors.append(f"{label}: missing or empty {field}")
    if item.get("reuse_allowed") is not True:
        errors.append(f"{label}: reuse permission must be explicitly confirmed")
    return errors


def validate_catalogues(duas: list[dict[str, Any]], audio: list[dict[str, Any]], scenes: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for item in duas:
        errors.extend(validate_dua(item))
        identifier = item.get("id")
        if isinstance(identifier, str) and identifier in seen:
            errors.append(f"duplicate dua id: {identifier}")
        elif isinstance(identifier, str):
            seen.add(identifier)
    for item in audio:
        errors.extend(validate_asset(item, "audio"))
        if item.get("human_recording") is not True:
            errors.append("audio: only human recordings are allowed")
        if item.get("speed_modified") is True or item.get("words_cut") is True:
            errors.append("audio: speed changes and word cuts are forbidden")
    for item in scenes:
        errors.extend(validate_asset(item, "scene"))
    return errors
