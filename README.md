# Muse Skill Video

Skill pembuatan video hasil pembelajaran produksi kita sendiri — yang
benar-benar dipakai generate video harian ClipsBox (Facebook Reels) dan
Lampu Kuning (YouTube Shorts). Repo ini khusus video dan hanya berisi
karya/pembelajaran kita; skill non-video tidak dimasukkan. Konsep yang
pernah kita pelajari dari repo/video orang lain hanya masuk bila sudah
dirumuskan ulang dengan kata, struktur, dan pipeline kita sendiri dari
pengalaman produksi — teks dan kode orang tidak disalin.

## Clone & langsung coba

```bash
git clone https://github.com/0x36bit/muse-skill.git  # nama target: muse-skill-video
cd muse-skill
python3 -m venv .venv && . .venv/bin/activate
pip install -r toolkit/requirements.txt   # butuh juga ffmpeg di PATH
python3 toolkit/render_episode.py toolkit/examples/clipsbox_episode.json --out out/contoh --scale 0.5
python3 toolkit/qc_video.py out/contoh/final_upload.mp4
```

Hasilnya di `out/contoh/`: `final_upload.mp4` (1080x1920),
`preview_light.mp4`, `thumbnail.jpg`, `contact_sheet.jpg`, `qc.json`.
Detail: [toolkit/README.md](toolkit/README.md). Contoh memakai audio
senyap penanda; produksi wajib mengisi VO per adegan.

## Isi repo

- `skills/<nama>/SKILL.md` — SOP produksi yang kita pakai.
- `toolkit/` — renderer episode ClipsBox + Lampu Kuning buatan kita,
  QC, contoh config.
- `templates/` — naskah, metadata, sumber footage, cek anti-template,
  QC checklist.

## Skill

| Skill | Isi |
|---|---|
| [clipsbox-daily-production](skills/clipsbox-daily-production/SKILL.md) | SOP harian ClipsBox: simulasi bisnis lokal + dialog, horor malam Jumat, anti-template, label AI, gerbang APPROVE |
| [lampu-kuning-shorts](skills/lampu-kuning-shorts/SKILL.md) | SOP Lampu Kuning: editorial Bahasa Indonesia, footage stok nyata, analisis orisinal, anti-template, thumbnail + komentar pin |
| [animasi-25d](skills/animasi-25d/SKILL.md) | Mesin stickman 2.5D toon kita: latar bertekstur, parallax, subtitle, audio |
| [video-clipper](skills/video-clipper/SKILL.md) | Klip vertikal transformatif dari video panjang |
| [reference-short-teardown](skills/reference-short-teardown/SKILL.md) | Bedah video referensi jadi angka gaya terukur |
| [video_preview_qc_gate](skills/video_preview_qc_gate/SKILL.md) | Gerbang QC preview sebelum kirim |

## Catatan

- ID suara, handle akun, dan path lokal pemilik sudah diredaksi jadi
  placeholder `<...>`; ganti dengan nilai lingkunganmu sendiri.
- Media besar, font, footage berlisensi, kredensial, cache, dan
  `node_modules` tidak disertakan.
