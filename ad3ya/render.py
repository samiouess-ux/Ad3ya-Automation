"""FFmpeg renderer that preserves the supplied human recording byte-for-byte.

Arabic typography is supplied as a transparent PNG overlay prepared with a
proper Arabic shaping engine. This avoids relying on FFmpeg drawtext for RTL.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


class RenderError(RuntimeError):
    pass


def build_ffmpeg_command(background: str, audio: str, overlay: str, output: str) -> list[str]:
    return [
        "ffmpeg", "-hide_banner", "-y",
        "-stream_loop", "-1", "-i", background,
        "-i", audio,
        "-loop", "1", "-i", overlay,
        "-filter_complex",
        "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920[bg];[bg][2:v]overlay=(W-w)/2:(H-h)/2:shortest=1[v]",
        "-map", "[v]", "-map", "1:a:0",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-shortest", "-movflags", "+faststart",
        output,
    ]


def probe(path: str) -> dict:
    executable = shutil.which("ffprobe")
    if not executable:
        raise RenderError("ffprobe is required; install FFmpeg")
    result = subprocess.run(
        [executable, "-v", "error", "-show_streams", "-show_format",
         "-of", "json", path],
        check=True, capture_output=True, text=True,
    )
    return json.loads(result.stdout)


def render(background: str, audio: str, overlay: str, output: str) -> None:
    for label, path in (("background", background), ("audio", audio), ("overlay", overlay)):
        if not Path(path).is_file():
            raise RenderError(f"{label} file does not exist: {path}")
    if Path(output).resolve() in {Path(background).resolve(), Path(audio).resolve(), Path(overlay).resolve()}:
        raise RenderError("output must not overwrite an input asset")
    source = probe(audio)
    audio_streams = [s for s in source.get("streams", []) if s.get("codec_type") == "audio"]
    if not audio_streams:
        raise RenderError("source recording has no audio stream")
    if not shutil.which("ffmpeg"):
        raise RenderError("ffmpeg is required; install FFmpeg")
    command = build_ffmpeg_command(background, audio, overlay, output)
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as exc:
        raise RenderError(
            "FFmpeg failed. Audio is intentionally stream-copied; use an MP4-compatible "
            "source audio codec rather than allowing an automatic speed/trim conversion."
        ) from exc
    result = probe(output)
    streams = result.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    rendered_audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not video or (video.get("width"), video.get("height")) != (1080, 1920):
        raise RenderError("render validation failed: expected 1080x1920 video")
    if not rendered_audio:
        raise RenderError("render validation failed: audio stream is missing")
    if rendered_audio.get("codec_name") != audio_streams[0].get("codec_name"):
        raise RenderError("render validation failed: audio codec changed; source was not preserved")


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Render a vertical dua video without altering its audio.")
    parser.add_argument("--background", required=True, help="licensed background video")
    parser.add_argument("--audio", required=True, help="human recording with MP4-compatible audio codec")
    parser.add_argument("--overlay", required=True, help="transparent PNG containing correctly shaped Arabic text")
    parser.add_argument("--output", required=True, help="output MP4 path")
    args = parser.parse_args()
    render(args.background, args.audio, args.overlay, args.output)


if __name__ == "__main__":
    main()
