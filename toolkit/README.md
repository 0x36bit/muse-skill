# Toolkit render siap pakai

Pipeline render kita: satu `episode.json` menjadi MP4 vertikal 1080x1920
30fps + preview ringan + thumbnail + contact sheet + `qc.json`.

## Install

Butuh Python 3.10+, ffmpeg/ffprobe di PATH, dan Pillow:

```bash
python3 -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r toolkit/requirements.txt
ffmpeg -version   # pastikan terpasang: https://ffmpeg.org/download.html
```

Font bold sistem dipakai otomatis (DejaVu/Liberation di Linux). Di Windows/
macOS tanpa font itu, renderer jatuh ke font bawaan Pillow — pasang font
sans bold untuk hasil produksi.

## Render contoh (smoke test)

```bash
python3 toolkit/render_episode.py toolkit/examples/clipsbox_episode.json --out out/contoh-clipsbox --scale 0.5
python3 toolkit/render_episode.py toolkit/examples/lampu_kuning_episode.json --out out/contoh-lampu --scale 0.5
python3 toolkit/qc_video.py out/contoh-clipsbox/final_upload.mp4
```

`--scale 0.5` merender separuh resolusi lalu menaikkan ke 1080x1920, hanya
untuk smoke test cepat. Produksi: tanpa `--scale`.

## Struktur output

```
out/<episode>/
  final_upload.mp4    # master 1080x1920, AAC 48kHz stereo, -14 LUFS
  preview_light.mp4   # <10 MB untuk review di HP
  thumbnail.jpg       # 1080x1920
  contact_sheet.jpg   # frame tengah tiap adegan untuk QC visual
  qc.json             # hasil cek otomatis
```

## Format episode.json

Lihat `examples/`. Field per adegan: `duration` (detik, terkunci durasi VO
terukur), `narration` (subtitle potongan 1-3 kata dibuat otomatis),
`dialogue` (opsional, mulut karakter bergerak + balon dialog),
`sign`/`badge`/`shirt`/`bg_top`/`bg_bottom` (clipsbox),
`news`/`bars`/`stamp` (lampu-kuning), dan `vo` (path file audio VO adegan).

**VO wajib untuk produksi.** Tanpa `vo` di semua adegan, audio diisi senyap
penanda dan renderer memberi peringatan — file seperti itu bukan file final.
Render VO per adegan dengan TTS pilihanmu, ukur durasinya, kunci `duration`
ke angka itu. Jangan bagi rata, jangan atempo, jangan potong kata.

## Standar yang dijaga renderer

- 1080x1920 30fps full-bleed, subtitle di atas safe area bawah 340px,
  tanpa label nama pembicara di layar.
- Karakter bergerak per frame (jalan, gestur, kedip, mulut), bukan slideshow.
- Audio AAC 48 kHz stereo, loudnorm -14 LUFS / TP -1 dB, faststart.
- Preview ringan <10 MB selalu ikut; QC otomatis menolak file yang melanggar
  resolusi/audio/preview.

Aturan editorial (hook, anti-template, APPROVE, distribusi) ada di skill
`skills/clipsbox-daily-production` dan `skills/lampu-kuning-shorts`, template
ceknya di `../templates/`.
