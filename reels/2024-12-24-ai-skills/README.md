# 24 Dec skill reel (AI skills, 1:40, 9:16)

Source: "24 dec skill.mov" on Google Drive (iPhone HDR). Not stored in git.

Edit:
- Top hook (whole video, white): "ये छोटा सा बच्चा भी Degree और Skills का फर्क समझ गया..."
- Bottom captions start to end: one line, one size, plain white.
- Under the face: skills growth graph (57-70 s), 7 Days Live Workshop card (80-91 s), Follow / Comment "YES" / Save / Send (92 s-end).
- No colour grading (HDR kept as is), no music. Dev's part (from 49.85 s) denoised.

## Rebuild

```bash
# 1. source video -> assets/main.mp4 (HDR stream copied, untouched)
ffmpeg -i src.mov -map 0:v:0 -c copy -tag:v hvc1 assets/main.mp4

# 2. audio: original until 49.85 s, then denoised (cb.rnnn from github.com/richardpl/arnndn-models)
ffmpeg -i src.mov -map 0:a:0 -ac 2 -ar 48000 a48s.wav
ffmpeg -i a48s.wav -filter_complex "[0]atrim=0:49.85,asetpts=N/SR/TB[a];[0]atrim=start=49.75,asetpts=N/SR/TB,highpass=f=80,arnndn=m=cb.rnnn,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=80[b];[a][b]acrossfade=d=0.1,loudnorm=I=-14:TP=-1.2:LRA=11[o]" -map "[o]" audio_final.wav

# 3. build and render (HyperFrames 0.9.89), keep HDR
python3 build.py
npx hyperframes@0.9.89 render --hdr --workers 3 -o vid.mp4

# 4. mux
ffmpeg -i vid.mp4 -i audio_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart reel.mp4
```
