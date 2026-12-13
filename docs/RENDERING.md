# Rendering stage

The renderer is asset-driven: it does not download, invent, or select religious
text, recordings, or background footage.

## Arabic overlay

Install Python dependencies with `pip install -r requirements.txt`. Provide a
licensed Arabic TTF/OTF font (Amiri is a candidate under OFL; keep its licence
with the font asset). Create a transparent, centered 1080x1920 PNG:

```bash
python -m ad3ya.overlay --text "اللَّهُمَّ اغْفِرْ لِي" \
  --font assets/fonts/Amiri-Bold.ttf --output build/dua.png
```

The overlay uses Arabic reshaping and the Unicode bidirectional algorithm.
Long text wraps on word boundaries; text that exceeds the canvas is rejected
rather than clipped. Review the generated image visually before production.

## Inputs to video rendering

- A licensed natural-motion background video.
- A human dua recording in an MP4-compatible audio codec.
- The transparent PNG overlay generated above.
- An output MP4 path.

## Audio integrity

The FFmpeg command maps only the supplied recording's audio stream and uses
`-c:a copy`. It adds no music, audio filters, speed changes, fades, or silence
removal. If the source codec cannot be copied into MP4, rendering fails rather
than silently re-encoding or altering it. The background loops/crops to
1080x1920; the output ends with the audio.

```bash
python -m ad3ya.render --background assets/scenes/scene.mp4 \
  --audio assets/audio/dua.m4a --overlay build/dua.png \
  --output build/dua.mp4
```

Install FFmpeg (including ffprobe) locally. The renderer checks input files,
source/output audio, output dimensions, and unchanged audio codec. Full
duration/sample-level comparison, visual review, and Telegram delivery remain
release gates.
