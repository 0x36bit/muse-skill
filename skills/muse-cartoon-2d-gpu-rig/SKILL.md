---
name: muse-cartoon-2d-gpu-rig
description: Produksi video animasi kartun 2D viral vertikal 9:16 (1080x1920) dari naskah, voiceover lip-sync, animasi rig 2D frame-by-frame berbasis kode, hingga render MP4 dengan akselerasi GPU (NVENC/WebGL). Gunakan untuk semua permintaan video kartun 2D agar karakter bergerak mulus, tanpa slideshow gambar diam dan tanpa bergantung pada API AI video 403.
---

# Muse Cartoon 2D (GPU-Accelerated Rig Pipeline)

Alur produksi video kartun 2D vertikal penuh (`1080x1920`, rasio `9:16`, `30/60 fps`) menggunakan **skeletal/cut-out rig animation berbasis kode** dengan dukungan render akselerasi GPU lokal (`h264_nvenc` + WebGL/Canvas GPU).

## ATURAN KERAS (ANTI-SLIDESHOW & ANTI-403)
1. **DILARANG** membuat video dari gambar storyboard statis yang hanya diganti-ganti, di-pan, atau di-zoom pelan (*slideshow*).
2. **DILARANG** memanggil API AI Video Generator yang rawan error `403`. Semua gerakan karakter wajib dirender frame-by-frame lewat kode.
3. **WAJIB** menggunakan kanvas penuh `1080x1920` tanpa border hitam (`setsar=1`, `setdar=9/16`) dengan teks dan elemen penting di dalam *safe area* (atas ≥ 160 px, bawah ≥ 340 px, kanan ≥ 120 px, kiri ≥ 60 px).

---

## Tahap 1: Naskah Viral & Timing (`script.json`)
Susun naskah berdurasi **15–45 detik**:
- **0–3 detik (Hook):** Aksi visual dan konflik langsung bergerak sejak frame ke-1.
- **3–25 detik (Eskalasi):** Ganti aksi/ekspresi atau sudut kamera tiap 3–5 detik.
- **Akhir (Punchline):** Reaksi komedi hiperbolis + CTA singkat.

Simpan struktur adegan ke `script.json` berisi: `scene_id`, `vo_text`, `character_actions`, `emotion`, `camera_rig` (`zoom_punch`, `follow_x`, `shake`), dan `sfx`.

---

## Tahap 2: Audio Voiceover & Data Lip-Sync
1. Render audio voiceover (TTS) per adegan dan ukur durasi presisinya (`exact_duration_sec`) sebagai patokan jumlah frame (`total_frames = ceil(duration * fps)`).
2. Ekstrak amplitudo suara per frame untuk menggerakkan bentuk mulut karakter secara otomatis (*tertutup, kecil, sedang, lebar*).

---

## Tahap 3: Mesin Animasi Rig 2D (HTML5 Canvas / WebGL / PixiJS)
Bangun renderer adegan (`stage.html` + `rig_engine.js`) dengan standar visual kartun 2D modern:
1. **Desain Karakter Halus (Bukan Kotak Kaku):**
   - Gunakan kurva vektor halus (*Bezier/SVG paths*) atau *cut-out puppet parts* (kepala, rambut, badan, lengan atas/bawah, paha/betis terpisah) dengan **outline gelap 3–5 px** dan pewarnaan *cel-shading* (warna dasar + bayangan + highlight).
2. **Sendi Hierarkis & Fisika Gerak:**
   - Hubungkan sendi `pelvis -> torso -> head`, `shoulder -> elbow -> hand`, `hip -> knee -> foot`.
   - Terapkan *walk cycle* mulus, ayunan tangan berlawanan, *squash-and-stretch* saat lompat/kaget, serta transisi *spring easing*.
3. **Ekspresi & Latar Hidup:**
   - Kedipan mata otomatis tiap 2,5–4 detik, perubahan alis/pupil mengikuti emosi, efek garis gerak (*motion lines*), dan latar belakang **parallax minimal 3 lapis** (langit/awan, latar tengah, elemen depan).

---

## Tahap 4: Strategi Render GPU (Otomatis Lokal vs Cloud)
Periksa ketersediaan GPU sebelum merender:

### Mode A: Berjalan di PC Lokal dengan GPU NVIDIA
1. Cek ketersediaan NVENC lewat `ffmpeg -hide_banner -encoders | findstr h264_nvenc`.
2. Jalankan headless browser (Playwright/Puppeteer) dengan akselerasi GPU aktif:
   - Flags: `--enable-webgl --ignore-gpu-blocklist --use-gl=angle --use-angle=d3d11`
3. Pipe frame mentah atau urutan PNG langsung ke FFmpeg menggunakan hardware encoder GPU:
   ```powershell
   ffmpeg -y -framerate 30 -i frames/frame_%05d.png -i audio_mix.wav `
     -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setdar=9/16,ass=subtitles.ass" `
     -c:v h264_nvenc -preset p4 -rc vbr -cq 19 -b:v 0 -pix_fmt yuv420p `
     -c:a aac -b:a 192k -af "loudnorm=I=-14:TP=-1.5:LRA=11" `
     -shortest output_final_9x16.mp4
   ```

---

## Asal & pengembangan produksi kita

Basis skill ini disuplai pemilik repo pada 2026-12-12, lalu dikembangkan dalam
produksi nyata (rig petani minapadi dan episode kartun 2D berikutnya). Aturan
berikut adalah hasil upgrade dari review frame-by-frame produksi tersebut dan
mengikat di atas basis di atas:

### Mode B: render di VM/cloud tanpa GPU
- NVENC tidak tersedia di VM Linux tanpa GPU (`libcuda` tidak ada); render
  final memakai CPU `libx264`, bukan memaksakan NVENC.
- Browser headless untuk WebGL/Canvas memakai Chrome Headless Shell dengan
  SwiftShader (`--no-sandbox --disable-dev-shm-usage`); hasil frame tetap
  di-QC dari MP4 final, bukan dari screenshot panggung.

### Aturan rig hasil review produksi
1. **Latar bersih tanpa karakter.** Jangan menempelkan lengan/kaki kode di atas
   gambar statis yang sudah punya karakter. Latar bebas karakter, tiap bagian
   tubuh layer transparan terpisah.
2. **Satu rig terkunci di semua adegan.** Ciri tokoh (rambut/kumis/pakaian/
   proporsi) tidak berubah antaradegan.
3. **Gerak nyata tiap adegan:** lip-sync hanya mulut pembicara, kedip, gerak
   tangan; tidak ada adegan gambar diam yang hanya di-zoom/pan, tidak ada
   garis hitam glitch di tepi frame.
4. **Overlay kedip geometris dilarang** bila tidak menempel persis di mata;
   kedip digambar sebagai bagian rig, bukan tempelan kotak di wajah.
5. **Timing terkunci TTS terukur per adegan (ms).** Jangan bagi rata, jangan
   `atempo`, jangan potong kata; teks punchline tidak tampil sebelum VO.
6. **Audio final AAC 48 kHz stereo**, sekitar -14 LUFS, true peak ≤ -1 dB;
   file mono/96 kHz pernah senyap di pemutar pemilik, jadi tidak dipakai.
7. **Kirim preview ringan (~7 MB) di samping master** agar bisa dibuka dan
   direview di HP sebelum APPROVE; belum APPROVE berarti belum upload.
