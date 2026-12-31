# "2027 video" (YouTube, 16:9, 5:55 after cuts)

Source: "2027 video.mov" on Google Drive (iPhone HDR/HLG, 7:01). Not stored in git.

Edit:
- Long pauses removed (`keep.json`, snapped to frames in `keep_snap.json`).
- Voice denoised (arnndn cb.rnnn + afftdn), synthesized premium music bed ducked under speech, SFX (whoosh, cash, pop, rise) on graphics.
- Captions start to end, motion-graphics panels on the right (income, 7 Days Workshop, AI, Jaipur event, subscribe, Happy New Year 2027).
- No colour grading: graphics are rendered as a transparent overlay and composited onto the untouched HLG footage.

## Rebuild
```bash
# transcript (chunked) -> w2.json        tools/tr2.py
python3 build.py                          # index.html + sfx.json
npx hyperframes@0.9.89 render --format mov --workers 4 -o overlay.mov   # ProRes 4444 with alpha
python3 tools/sfx.py && python3 tools/music.py 356 audio/music.wav && python3 tools/mix.py
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 mix_ln.wav
ffmpeg -i src.mov -i overlay.mov -i mix_ln.wav -filter_complex_script tools/cut_overlay_filter.txt \
  -map "[v]" -map 2:a -c:v libx265 -preset fast -crf 18 -pix_fmt yuv420p10le -tag:v hvc1 \
  -color_primaries bt2020 -color_trc arib-std-b67 -colorspace bt2020nc -c:a aac -b:a 192k final.mp4
```
(Paths inside tools/*.py point at the working folder used when this was made; adjust before reuse.)

## v2 (reference-reel style)
- Captions: black pill, bold caps, one yellow keyword; short 2-4 word phrases.
- Big Anton words behind the person (`back/` layer + person mask from MediaPipe selfie segmenter, `tools/mask.py`).
- Fluent Emoji 3D icons (MIT) and white chips/cards on the front layer; front is rendered in 4 slices (`front_p*.html`).
- SFX: Kenney Interface Sounds (CC0) in `assets/sfx/`. Layers composited with `tools/composite_filter.txt`.
