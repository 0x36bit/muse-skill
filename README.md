# Muse Skill Video

Paket produksi video vertikal (Facebook Reels / YouTube Shorts / TikTok)
siap clone: skill SOP + toolkit render + template. Diperbarui 18 Desember 2026.

## Clone & langsung coba

```bash
git clone https://github.com/0x36bit/muse-skill.git  # nama target: muse-skill-video
cd muse-skill
python3 -m venv .venv && . .venv/bin/activate
pip install -r toolkit/requirements.txt   # butuh juga ffmpeg di PATH
python3 toolkit/render_episode.py toolkit/examples/clipsbox_episode.json --out out/contoh --scale 0.5
python3 toolkit/qc_video.py out/contoh/final_upload.mp4
```

Hasilnya di `out/contoh/`: `final_upload.mp4` (1080x1920), `preview_light.mp4`,
`thumbnail.jpg`, `contact_sheet.jpg`, `qc.json`. Detail: [toolkit/README.md](toolkit/README.md).
Contoh memakai audio senyap penanda; produksi wajib mengisi VO per adegan
(lihat toolkit README).

## Isi repo

- `skills/<nama>/SKILL.md` — SOP dan standar produksi tiap format.
- `toolkit/` — renderer episode (ClipsBox + Lampu Kuning), QC, contoh config.
- `templates/` — naskah, metadata, sumber footage, cek anti-template, QC checklist.

## Skill & asal-usulnya

Kebijakan repo: hanya karya kita sendiri, atau karya orang lain yang sudah
kita upgrade substansial dalam produksi dengan atribusi jujur. Copy mentah
tanpa upgrade kita tidak dimasukkan.

| Skill | Isi | Asal |
|---|---|---|
| [clipsbox-daily-production](skills/clipsbox-daily-production/SKILL.md) | SOP harian ClipsBox: simulasi bisnis lokal + dialog, horor malam Jumat, anti-template, label AI, gerbang APPROVE | Buatan kita |
| [lampu-kuning-shorts](skills/lampu-kuning-shorts/SKILL.md) | SOP Lampu Kuning: editorial Bahasa Indonesia, footage stok nyata, analisis orisinal, anti-template, thumbnail + komentar pin | Buatan kita; subfolder `kinetic-black/` adaptasi gaya dari [satyaxbt/reel-skills](https://github.com/satyaxbt/reel-skills) (MIT, lisensi disertakan), ditulis ulang untuk aturan Lampu Kuning |
| [animasi-25d](skills/animasi-25d/SKILL.md) | Mesin stickman 2.5D toon: latar bertekstur, parallax, subtitle, audio | Buatan kita |
| [muse-viral-animation-studio](skills/muse-viral-animation-studio/SKILL.md) | Pipeline dual-mode drama kartun 2D + simulasi 3D | Basis disuplai pemilik 2026-12-12, dikembangkan kita: standar terkunci Warung Kopi Final + Dibuntuti Malam Final v2 |
| [muse-cartoon-2d-gpu-rig](skills/muse-cartoon-2d-gpu-rig/SKILL.md) | Rig kartun 2D frame-by-frame, lip-sync, render GPU/CPU | Basis disuplai pemilik 2026-12-12, dikembangkan kita dalam produksi rig minapadi (aturan rig + Mode B VM di file) |
| [cartoon-2d-dunia-3d-video](skills/cartoon-2d-dunia-3d-video/SKILL.md) | Karakter 2D kepala bulat di dunia 3D stylized | Buatan kita |
| [dynamic-cartoon-video-maker](skills/dynamic-cartoon-video-maker/SKILL.md) | Generator kartun vertikal fleksibel | Buatan kita |
| [3d-engineering-video](skills/3d-engineering-video/SKILL.md) | Video 3D penjelasan mesin/sistem teknik | Buatan kita |
| [higgsfield-blender-render](skills/higgsfield-blender-render/SKILL.md) | Render Blender Cycles di GPU sewaan + QC | Buatan kita |
| [video-clipper](skills/video-clipper/SKILL.md) | Klip vertikal transformatif dari video panjang | Buatan kita |
| [reference-short-teardown](skills/reference-short-teardown/SKILL.md) | Bedah referensi jadi angka gaya terukur | Buatan kita |
| [video_preview_qc_gate](skills/video_preview_qc_gate/SKILL.md) | Gerbang QC preview sebelum kirim | Buatan kita |
| [social_distribution_approval_guard](skills/social_distribution_approval_guard/SKILL.md) | Konfirmasi APPROVE sebelum distribusi | Buatan kita |
| [prinsip-kerja-agent](skills/prinsip-kerja-agent/SKILL.md) | Standar cara kerja agent | Adaptasi kita dari prinsip 5 agent skills GitHub populer (atribusi di dalam file); bukan memasang repo orang |

## Catatan

- ID suara, handle akun, dan path lokal pemilik sudah diredaksi jadi
  placeholder `<...>`; ganti dengan nilai lingkunganmu sendiri.
- Media besar, font, footage berlisensi, kredensial, cache, dan
  `node_modules` tidak disertakan.
