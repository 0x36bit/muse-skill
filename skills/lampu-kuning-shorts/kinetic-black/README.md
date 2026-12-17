# Kinetic-black — variasi Lampu Kuning

Adaptasi gaya `kinetic-black` dari repo [satyaxbt/reel-skills](https://github.com/satyaxbt/reel-skills)
(lisensi MIT, lihat `LICENSE-reel-skills.txt`): kanvas hitam, tipografi raksasa
yang mendarat per beat mengikuti VO, satu warna aksen, push-in lambat 2%.
Ditulis ulang untuk aturan Lampu Kuning: aksen amber, Plus Jakarta Sans,
subtitle sentence case, **tanpa progress bar**, angka selalu sans-serif.
Tidak ada video showcase/story contoh dari repo yang disalin.

## Kapan dipakai
Segmen data/angka/kinetic typography di dalam episode berita: hook angka gila,
perbandingan nilai, hitung naik (count-up), punchline satu kata. Bukan pengganti
footage — footage nyata 40–50% episode tetap wajib, kinetic-black adalah
cutaway full-frame 2–4 detik per beat (maks ~2 beat per episode kecuali hook).

## Cara pakai
```bash
cd <workspace>/custom-skills/lampu-kuning-shorts/kinetic-black
python3 kinetic_black.py example.json /tmp/tes.mp4
```
Config JSON: `duration`, `fps` (30), `beats[]` berisi `start`/`end` detik
(terkunci ke timing frasa TTS), `kicker`, `lines[]` (`text`, `accent`, `size`),
`number` count-up (`from`, `to`, `decimals`, `prefix`, `suffix`, `label`),
dan `subtitle` sentence case. Format angka otomatis Indonesia (115,8 / 1.074).

Output segmen 1080×1920 H.264 + AAC 48kHz stereo senyap; VO, SFX, dan
loudnorm −14 LUFS dikerjakan di render utama episode. Sisipkan segmen ini
sebagai cutaway di timeline episode, kotak judul hook tetap di atasnya bila
segmen bukan outro.

## Aturan wajib (dari SOP Lampu Kuning)
- Tanpa progress bar. Subtitle Raymond Chin: sentence case, pop-in ≤80ms,
  tanpa pill abu di latar hitam, angka sans-serif.
- Timing beat terkunci ke ucapan VO; teks punchline jangan bocor duluan.
- Footage tidak berulang antarvideo; kartu kliping kecil hanya aksen.
- Outro subscribe padat maks 3 detik tetap format baku, bukan kinetic-black.
- QC frame per frame sebelum preview: nol overlap judul/teks/subtitle.

## Batasan
- Render CPU PIL per frame: segmen 6 detik ±8 detik di VM; pakai untuk
  cutaway pendek, bukan full episode.
- Font: Plus Jakarta Sans (variabel, ExtraBold) + Playfair Display Italic
  di folder `fonts/` (keduanya lisensi OFL).
- Subtitle satu baris per beat; pecahan 1–3 kata fluid tetap dikerjakan
  renderer subtitle utama bila segmen digabung ke episode.
