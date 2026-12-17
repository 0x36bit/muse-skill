---
name: animasi-25d
description: MASTER SOP Stickman 2.5D Toon Storytelling — dunia 3D toon-shaded black outline + rig stickman komik lentur tanpa leher + 1 narator pria, Three.js+Chromium. Reset total dikunci user 2026-12-15 dari video referensi, menggantikan rig/template lama. Gunakan untuk SEMUA episode animasi ClipsBox.
---

# Animasi 2.5D — MASTER SOP Stickman Toon Storytelling

Dikunci user 2026-12-15 (reset total, menggantikan rig/template warung lama).
Rig lama diarsipkan di `archive_rig_lama_2026-12-15/`, jangan dipakai lagi.
Benchmark: `<workspace>/projects/benchmark_stickman25d/`.

## Engine
- Three.js 0.187 + Chromium headless shell (SwiftShader/ANGLE), Playwright capture per frame.
- Render internal 720x1280 AA -> upscale bersih 1080x1920, 30fps, full-bleed, tanpa banner judul.
- Font subtitle: Poppins Black (extra-bold). Blender TIDAK wajib: toon+outline dicapai
  native di Three.js; Blender headless tidak terpasang di VM dan render CPU-nya jauh lebih
  lambat untuk hasil setara. Jangan pasrah: kalau library/font kurang, instal dulu.

## 1. Dunia 3D toon-shaded + black outline
- Semua objek/ruangan: `MeshToonMaterial` + gradientMap 3-4 step (cel-shading tegas).
- Garis tepi hitam: inverted-hull (clone mesh, material hitam `side:BackSide`, scale +~0.03-0.06
  per sumbu) untuk prop utama + `EdgesGeometry` untuk kotak/plank.
- Tekstur ilustrasi komik: plank kayu beda tone, pola titik/garis sederhana, bukan foto PBR.
- Warna & cahaya latar dan karakter satu keluarga: palet hangat malam (cokelat kayu, teal,
  marun, kuning lampu), karakter tidak boleh terlihat stiker tempelan.
- Pencahayaan dinamis: lampu gantung hangat, glow monitor biru dingin, lilin flicker,
  blackout gelap biru. Bayangan kontak elips di bawah karakter.

## 2. Rig stickman komik lentur (buang rig lama)
- Kepala bulat sempurna, outline hitam tebal konsisten (~7-9px pada 720px), cel-shading tipis.
- TANPA LEHER: kepala langsung menempel di bahu baju.
- Badan trapesium/kapsul simpel + atribut pembeda (handuk di bahu, kerudung, peci, pola baju).
- Lengan & kaki: kurva Bezier 1 tarikan, garis tebal hitam ujung bulat polos. HARAM bahu balon,
  siku patah kaku, telapak mitten. Pose wajib luwes: sedekap, pegang dagu mikir, menunjuk,
  mengintip, pegang barang/lilin, tutup mulut kaget, melambai.
- Ekspresi komik swappable (tanpa lip-sync):
  - ramah/lega: mata `^ ^` + senyum tipis
  - curiga/kesal: alis menukik + mata menyipit + mulut gelombang `~~~`
  - kaget maksimal: mata putih bulat besar + pupil kecil + mulut `O` lebar
  - takut: alis naik miring + mulut gelombang + tetes keringat dingin + garis tegang dahi
- Skala tinggi konsisten antar karakter, Y-axis billboarding (clamp ±0.65 rad), bob jalan,
  ayunan kaki saat berjalan, napas/idle sway halus. Karakter tidak pernah gepeng/teleport.

## 3. Format 100% narator storyteller
- 1 narator pria (TTS lokal Indonesia pria, tempo bercerita dramatis, jeda napas).
- Karakter TIDAK lip-sync; akting tubuh + gestur + ekspresi sinkron narasi.
- Timing visual dikunci ke durasi narasi terukur, bukan dibagi rata.

## 4. Penyutradaraan & efek komik
- Multi-kamera tiap 2-4 detik: wide, medium, close-up reaksi, two-shot, whip-pan,
  dolly-zoom/push-in, framing kreatif mengintip celah papan/pintu, over-shoulder.
- Elemen komik dalam ruang: balon teriak `?!`, thought bubble berisi ilustrasi singkat,
  partikel (debu, aroma, cahaya, glitch, keringat), teks bunyi TOK TOK.
- Bukti cerita tampil di layar in-world (monitor CCTV/TV/HP), terbaca, kontinuitas sinkron adegan.

## 5. Subtitle & audio
- Subtitle 2-3 kata/layar, safe-area bawah-tengah (>=340px dari bawah pada 1080x1920),
  Poppins Black putih, outline hitam tebal + drop shadow, uppercase.
- Highlight KUNING = kata kunci fakta/misteri, MERAH = konflik/seram. Tanpa label pembicara,
  tanpa ejaan fonetik TTS.
- Audio: 1 narator + SFX komik/lingkungan (pop balon, whoosh, jepret lampu, derit pintu,
  sting tegang), TANPA BGM, normalisasi pas -14 LUFS, TP <= -1 dB, AAC 48kHz stereo.
- Preview WhatsApp wajib versi ringan <10MB; master 1080x1920 disimpan untuk upload.

## ATURAN KERAS 2026-12-15 16.07 WIB (benchmark 20 detik DITOLAK TOTAL)
- Benchmark stickman Three.js 20 detik (`benchmark_stickman25d/`) ditolak total user:
  latar masih tumpukan Box/Cylinder murahan, ngintip celah pintu cuma 2 batang cokelat,
  karakter kardus mengambang, tangan abu kaku, siluet CCTV kayak bidak catur.
  Tahap 2 render penuh DIBATALKAN — jangan lanjutkan.
- HARAM menggambar ruangan/rak/meja/properti pakai primitif kode polos
  (BoxGeometry/CylinderGeometry dsb di Three.js). Dua jalur sah saja:
  - **Jalur A (prioritas, dipilih):** gambar latar 3D-toon/komik bertekstur hasil
    image generator (ada & jalan di VM, terverifikasi 2026-12-15) per sudut kamera
    + layer foreground transparan, karakter stickman 2D dianimasikan di atasnya
    dengan parallax + lighting.
  - **Jalur B:** Blender headless / model .glb CC0 detail tinggi + cel-shading.
    Blender tidak terpasang, render CPU lambat, aset warung Indonesia langka.
- GATE STILL FRAME: sebelum render video apa pun, tunjukkan dulu 1 still PNG
  1080x1920 (warung + 1 stickman) setara referensi; user ketok OK dulu, baru
  susun rencana animasi/render. Still Jalur A pertama terkirim 2026-12-15 ~16.08 WIB
  (`<workspace>/projects/stillframe_stickman25d/still_warung_cctv_1080x1920.png`),
  menunggu QC user; cacat diakui: label toples gibberish kecil, jarum jam belum
  persis 23:10, lengan menunjuk masih berjari (wajib ujung bulat polos).
- Episode 1 versi rig lama (V2 76,5 detik) juga tidak di-APPROVE; jangan upload.

## ART STYLE TERKUNCI PERMANEN — Still Jalur A APPROVE 100% (2026-12-15 16:33 WIB)
- Still `<workspace>/projects/stillframe_stickman25d/still_warung_cctv_1080x1920.png`
  APPROVE 100% user: outline hitam tebal, toon shading, gelap biru malam vs cahaya
  hangat lilin + glow layar CCTV, Pak Hendra batik + handuk bahu TANPA leher.
  Kekurangan kecil (label toples gibberish, jarum jam, tangan berjari) diterima user,
  terlihat natural/ekspresif — jangan jadikan blocker.
- Pipeline WAJIB 3 layer terpisah anti-slideshow, 30fps Canvas/Remotion/Chromium+FFmpeg:
  L1 background kosong per sudut kamera (image generator, style identik still; wide
  nyala+gelap, counter+rak+kursi pojok dgn foreground transparan, kursi pojok,
  ngintip celah pintu, close-up monitor layar kosong/transparan);
  L2 karakter modular PNG transparan (Pak Hendra persis still, Bu Sinta kerudung+daster;
  ekspresi `^ ^`/`~~~`/kaget O+keringat; idle napas, bobbing jalan, squash&stretch,
  kepala menoleh, gestur diam/menunjuk/sedekap-pegang dagu) — wajah konsisten semua shot;
  L3 properti dinamis/efek/subtitle (CCTV animasi dlm bingkai: scanline, CAM 01 LIVE
  23:12, REC berkedip, glitch, siluet duduk->berdiri; flicker lilin; blackout; glow
  monitor; balon `?!`; thought bubble; shake; whip-pan blur; dolly zoom).
- HARAM deretan gambar utuh statis zoom/pan (slideshow). Karakter harus benar-benar
  hidup: gerak tubuh/ekspresi/gestur tiap shot, parallax + lighting menyatu latar.
- Gate: tes animasi 15-20 detik di-QC user dulu sebelum render penuh episode.

## Alur produksi
1. Tahap benchmark/style-lock dulu bila gaya berubah; APPROVE user sebelum render penuh.
2. Naskah narator -> TTS per segmen -> ukur durasi -> kunci timeline visual.
3. Render frame -> QC contact sheet titik kunci -> mux audio -> loudnorm -14 LUFS -> preview ringan.
4. Jangan upload/schedule tanpa APPROVE eksplisit. AI label + distribusi mengikuti SOP ClipsBox.

## PIPELINE JALUR A TERKUNCI FINAL — Episode 1 APPROVE 100% (2026-12-15 18:54 WIB)
- Episode 1 "Kursi Pojok Saat Mati Lampu" 86,4 detik APPROVE FINAL user, standar permanen:
  background ilustrasi image-generator per sudut (tanpa karakter) + foreground meja
  perspektif tekstur + sprite karakter modular transparan (Pak Hendra batik+handuk
  tanpa leher, Bu Sinta kerudung+daster) + efek/subtitle layer. Anti-slideshow:
  idle/bobbing/squash-pop tiap ganti pose, kamera ganti 2-4 detik, ngintip celah pintu.
- TANPA CCTV untuk warung kecil (tidak masuk akal + vektor jomplang); misteri dari
  api lilin miring, kursi diseret, pantulan siluet kaca, hantu duduk kursi pojok.
- DILARANG overlay auto-blink geometris (meleset ke pipi); wajah sprite bersih.
  Skala karakter lega (~22% lebih kecil dari tes awal), two-shot tanpa tabrakan bahu.
  Pencahayaan sinkron cerita: terang hangat lilin belum nyala -> flicker -> padam
  gelap biru -> lilin; lampu nyala kembali terang hangat, pojok digelapkan saat twist.
- Audio: 1 narator pria lokal + SFX + BGM horor tipis PROSEDURAL orisinal
  (dark ambient drone + tension pad/piano minor via Python/FFmpeg, bebas copyright),
  -26 s/d -30 dB di bawah narator, dinamika ikut cerita (senyap terang, masuk padam,
  menguat klimaks, fade-out lampu nyala, tegang ending), total -14 LUFS AAC 48kHz stereo.
- ENDING WAJIB: narasi tuntas (tidak gantung), reaksi penutup, JEDA TAIL 500-800ms
  setelah kalimat terakhir tuntas (napas/ekor BGM menggantung), end card 2,5-3 detik,
  BGM fade-out halus sampai senyap di 0,5 detik terakhir. Anti kepotong.
- Subtitle 2-3 kata Poppins Black putih outline hitam, highlight kuning fakta/misteri,
  merah seram/konflik, safe-area bawah, tanpa banner. Thumbnail 1080x1920 gaya sama.
- Preview WhatsApp ringan <10MB; master 1080x1920 untuk upload. APPROVE dulu baru jadwal.
