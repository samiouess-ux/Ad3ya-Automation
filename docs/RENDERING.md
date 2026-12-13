# Rendering stage

The first renderer is deliberately asset-driven: it does not download, invent, or
select religious text, recordings, or background footage.

## Inputs

- A licensed natural-motion background video.
- A human dua recording in an MP4-compatible audio codec.
- A transparent PNG overlay containing the approved Arabic text, rendered by a
  proper Arabic shaping/RTL engine and a licensed font.
- An output MP4 path.

## Audio integrity

The FFmpeg command maps only the supplied recording's audio stream and uses
`-c:a copy`. It adds no music, audio filters, speed changes, fades, or silence
removal. If the source codec cannot be copied into MP4, rendering fails rather
than silently re-encoding or altering it. The background loops/crops to 1080x1920;
the output ends with the audio.

## Example

```bash
python -m ad3ya.render --background assets/scenes/scene.mp4 \
  --audio assets/audio/dua.m4a --overlay assets/overlays/dua.png \
  --output build/dua.mp4
```

Install FFmpeg (including ffprobe) locally. No third-party Python packages are
required. The renderer checks for an audio stream, 1080x1920 output, and matching
audio codec after rendering. Full duration/sample-level verification and Telegram
delivery remain later release gates.
