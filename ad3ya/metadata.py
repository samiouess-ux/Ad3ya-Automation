"""Validate publishing metadata before a video can be delivered."""
from __future__ import annotations
import re

# Unicode-aware word characters, including Arabic letters and combining marks.
HASHTAG_RE = re.compile(r"^#[\w\u0600-\u06ff]+$", re.UNICODE)


def validate_publish_metadata(caption: str, hashtags: list[str], width: int, height: int, has_music: bool) -> list[str]:
    errors: list[str] = []
    if not caption.strip():
        errors.append("caption must not be empty")
    if len(hashtags) != 5:
        errors.append("exactly five hashtags are required")
    if any(not isinstance(tag, str) or not HASHTAG_RE.fullmatch(tag) for tag in hashtags):
        errors.append("hashtags must be valid single-token hashtags")
    if len(set(hashtags)) != len(hashtags):
        errors.append("hashtags must be unique")
    # 9:16 means width / height == 9 / 16.
    if width <= 0 or height <= 0 or width * 16 != height * 9:
        errors.append("video must use a 9:16 aspect ratio")
    if has_music:
        errors.append("music is not allowed")
    return errors
