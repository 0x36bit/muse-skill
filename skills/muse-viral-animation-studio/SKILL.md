---
name: muse-viral-animation-studio
description: Pipeline produksi video animasi viral vertikal 9:16 (1080x1920) dengan 2 mode resmi: Mode A (Drama Cerita Kartun 2D kepala bulat putih + lengan garis hitam di atas latar ilustrasi lokal) dan Mode B (Simulasi Edukasi 3D Three.js low-poly + diagram jalur + badge status + karakter 2D cut-out). Wajib dipakai dari penulisan naskah hingga render MP4 akselerasi GPU tanpa API AI video 403.
---

# Muse Viral Animation Studio (Dual-Mode Pipeline)

Pipeline end-to-end untuk membuat video vertikal `1080x1920` (`30 fps`, rasio `9:16`) tanpa border hitam dan tanpa API AI video eksternal (anti-403).

> **Asal & pengembangan:** basis skill ini disuplai pemilik repo pada
> 2026-12-12, lalu dikembangkan substansial dalam produksi: standar baku
> terkunci Warung Kopi Final (Mode A) dan Dibuntuti Malam Final v2 (Mode B)
> di bagian bawah file ini adalah parameter hasil produksi dan review
> pemilik, bukan bagian dari basis awal.

## ATURAN WAJIB SEMUA MODE
1. **DILARANG** membuat slideshow gambar statis atau menggambar karakter kapsul polos.
2. **DILARANG** menimpa rig di atas gambar latar yang sudah berisi karakter (anti-ghosting). Latar dan karakter wajib terpisah 100%.
3. **TIMING TERKUNCI AUDIO:** Render audio TTS per kalimat terlebih dahulu, ukur durasi asli (ms), lalu kunci seluruh animasi, transisi kamera, dan subtitle 100% mengikuti timestamp audio.
4. **SUBTITLE VIRAL (1–2 KATA):** Font Sans-Serif Black/Bold besar, outline hitam tebal (`6–8 px`), drop shadow, TANPA kotak latar hitam, di dalam *safe area* (bawah ≥ 340 px). Gunakan warna **kuning** (Mode A) atau **putih kapital** (Mode B).

---

## MODE A: Drama Cerita Lokal 2D (Gaya Kepala Putih & Stick-Arm)
Gunakan untuk cerita naratif/komedi/moral lokal durasi 45–160 detik.

### 1. Arsitektur Layer Terpisah
- **Layer 1 (Background Bersih):** Ilustrasi lingkungan lokal bernuansa hangat (warung, ruko, trotoar, pohon pisang, pencahayaan sore) yang 100% **tanpa karakter**.
- **Layer 2 (Character Rig SVG/Canvas):**
  - **Kepala:** Bulat/oval putih bersih dengan outline hitam tebal (`4–5 px`), rambut/peci/hijab rapi, wajah minimalis sangat ekspresif (mata titik/bulat, alis tebal, kumis/pipi memerah, keringat dingin).
  - **Badan & Pakaian:** Proporsi kartun rapi bergaya pakaian lokal (kemeja, batik, gamis, sarung) dengan garis lipatan dan bayangan 1 lapis.
  - **Lengan & Kaki (*Stick-Limb IK*):** Garis hitam tebal halus (*rounded cap*) menggunakan kurva Bezier 2-segmen (bahu-siku-tangan) agar gerak menunjuk, melambai, membawa barang, dan berjalan terasa luwes.
- **Layer 3 (Insert Close-Up Properti):** Buat adegan *extreme close-up* objek kunci yang dianimasikan penuh (misal: jarum timbangan berputar, tulisan muncul di papan kapur, papan diskon diangkat).

### 2. Koreografi Shot
- Bergantian tiap 3–5 detik antara: *Wide shot* lingkungan, *Medium shot* interaksi 2 karakter, *Close-up* ekspresi wajah (kaget/tertawa/malu), dan *Insert shot* properti bergerak.
- Mulut karakter **hanya bergerak** saat dialog karakter itu sendiri; saat narator bercerita, fokus pada kedipan mata, gerakan alis, dan gestur tangan.

---

## MODE B: Simulasi Edukasi 3D + 2D Hybrid (Gaya Three.js Explainer)
Gunakan untuk tips keselamatan, edukasi praktis, fakta ilmiah, atau simulasi rute durasi 30–65 detik.

### 1. Dunia 3D Stylized (`Three.js` WebGL)
- **Lingkungan 3D Low-Poly:** Jalan aspal + marka putus-putus, trotoar, bangunan lokal (rumah joglo/limasan, kantor polisi, minimarket, warung), lampu jalan menyala, pencahayaan siang cerah atau malam hari dengan partikel atmosfer.
- **Objek 3D & Karakter 2D Cut-Out:** Kendaraan/properti utama berupa model 3D dengan lampu & roda berputar; karakter manusia (polisi, pejalan kaki) berupa sprite/mesh kartun 2D ber-outline hitam tegas berdiri di koordinat 3D.

### 2. Visualisasi Diagram & UI Melayang (Wajib Ada)
- **Diagram 3D di Jalan/Lantai:** Garis panah jalur kuning tebal menyala di aspal, kotak/lingkaran merah pengunci target di bawah objek bahaya, atau kubah zona bahaya/aman.
- **Floating Status Badges:** Pill/kotak label rapi berikon yang mengikuti objek 3D (merah: `BERBAHAYA` / `MEMBUNTUTI` / `JANGAN PULANG`, kuning: `BELOK KIRI 4 KALI`, hijau: `AMAN` / `HANYA SEARAH`, angka urutan bulat `1` `2` `3` `4`).

### 3. Kamera 3D Sinematik
- Wajib berpindah sudut tiap 3–5 detik menggunakan *cubic easing*:
  - *Chase cam* / *side tracking* mengikuti objek bergerak.
  - *Top-down bird's-eye view* untuk memperlihatkan rute/pola/diagram secara utuh.
  - *Low-angle reveal* saat mencapai lokasi aman atau klimaks.

---

## KUNCI ENVIRONMENT — Mode B 3D/2.5D Explainer (Three.js) (2026-12-12)

Konfigurasi environment ini TERBUKTI JALAN di VM ini (tes WebGL 2026-12-12: kubus 3D ke-render, `test_webgl.png` 1080x1920, mean brightness 69,4). KUNCI dan pakai persis seperti di bawah — jangan ubah tanpa tes ulang.

- **Browser WebGL:** Playwright dengan `executablePath` menuju Chrome for Testing **159** headless shell (`<workspace>/remotion-studio/browsers/chrome-headless-shell-linux64/chrome-headless-shell`) + flag SwiftShader `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`. JANGAN panggil `<chrome-sistem>` (gagal start: "Hatch WebGL domain policy is required") dan JANGAN download Chromium lagi (`npx playwright install chromium` gagal: Microsoft gateway 400 ErrorCode 20012).
- **Renderer:** Three.js `three@0.187.0` + GSAP `gsap@3.15.1` di kanvas `1080x1920` (9:16), import lokal via importmap (TANPA CDN). Karena rasio vertikal punya horizontal FOV sempit, atur kamera **FOV 50–55** dan tarik jarak kamera cukup mundur supaya objek utama TIDAK kepotong tepi kiri/kanan. Pelajaran tes kubus: objek terlalu besar/dekat = meluber keluar frame.
- **Audio TTS:** Pakai `<tts-cli>`. JANGAN pakai `edge-tts` (ke-install 7.4.2 tapi sintesis gagal di VM ini: SSL WRONG_VERSION_NUMBER ke `speech.platform.bing.com`).
- **Subtitle:** Pakai **`Poppins-Black`** (bukan Montserrat variable agar tidak gagal bold di libass) — file di `<workspace>/remotion-studio/fonts/Poppins-Black.ttf`. Teks 1–2 kata per tampil, warna putih kapital / kuning, outline hitam tebal, drop shadow, TANPA kotak hitam, di dalam safe area (bawah ≥ 340 px).
- **Font lain (sudah di `<workspace>/remotion-studio/fonts/`):** Montserrat-Black (variable wght — butuh `wght=900` untuk Black), Caveat, PatrickHand-Regular (tulisan tangan/kapur).
- **Python (venv `<workspace>/remotion-studio/.venv`):** edge-tts 7.4.2, pydub 0.25.1, numpy 2.5.5, mutagen 1.48.1, pillow 13.0.0. Node: v24.22.1, npm 10.9.4, Python 3.12.3, FFmpeg 8.1.2, sharp@0.35.6, playwright@1.66.0.
- **Video Encoder:** Render di VM ini WAJIB `libx264` (`-crf 19 -pix_fmt yuv420p`). Siapkan skrip opsional **`render_gpu.ps1`** (`h264_nvenc`, preset p4, cq 19) di folder proyek untuk render di PC lokal ber-GPU NVIDIA — JANGAN dijalankan di VM ini.

---

## Tahap Akhir: Render GPU Lokal (`FFmpeg NVENC`)
1. Tangkap urutan frame `1080x1920` via headless Chromium (WebGL aktif: `--enable-webgl --ignore-gpu-blocklist --use-gl=angle --use-angle=d3d11`).
2. Campurkan audio (`Voiceover + BGM ducking -18 dB + SFX kontekstual`) dengan `loudnorm=I=-14:TP=-1.5:LRA=11`.
3. Encode memakai GPU NVIDIA (`h264_nvenc`):
   ```powershell
   ffmpeg -y -framerate 30 -i frames/frame_%05d.png -i audio_mix.wav `
     -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setdar=9/16,ass=subtitles.ass" `
     -c:v h264_nvenc -preset p4 -rc vbr -cq 19 -b:v 0 -pix_fmt yuv420p `
     -c:a aac -b:a 192k -shortest output_final_9x16.mp4
   ```
   CATATAN VM INI: `h264_nvenc` terdaftar di FFmpeg tapi gagal di VM ini (`Cannot load libcuda.so.1`, tidak ada `nvidia-smi`) — render di sini WAJIB fallback ke `libx264` CPU dengan hasil MP4 yang sama. NVENC hanya untuk PC lokal dengan GPU NVIDIA.

---

## STANDAR BAKU TERKUNCI — Warung Kopi Final (2026-12-12, Mode A)

Standar ini dikunci dari video `warung_kopi_final.mp4` (15,53 detik, 1080x1920, 30fps, 466 frame, `<workspace>/projects/vid_2026-12-12_viral_test_15s/warung_kopi_final.mp4`) yang disetujui user sebagai 100% setara video viral profesional. Episode berikutnya WAJIB memakai semua parameter di bawah ini sebagai default, kecuali user mengubahnya secara eksplisit.

### A. Background ilustrasi AI bersih + layer terpisah
- Layer 1: ilustrasi 2D hangat hasil `media.generate_image`, 100% TANPA karakter/orang, tanpa teks/angka. Contoh terverifikasi: `assets/<gambar-latar>.webp` (1152x2048, warung kayu, papan kapur kosong di dinding atas, rak toples kopi, pohon pisang, cahaya sore).
- Meja/konter depan adalah layer FOREGROUND terpisah: crop dari gambar background itu sendiri (contoh warung: counter src x330-1050, y1400-1770), dipaste SETELAH karakter yang berdiri di belakangnya dan SEBELUM karakter yang berdiri di depannya. Tidak boleh ada sambungan/jahitan yang terlihat.
- Karakter di belakang meja: kakinya TIDAK digambar, tertutup layer meja. Karakter di depan meja: posisi 3/4 saling menghadap saat mengobrol (bukan berjejer hadap kamera lurus seperti foto KTP). Kaki menapak mantap di lantai saat berdiri diam — gerakan jalan HANYA saat karakter benar-benar berjalan masuk, lalu kaki menancap dan diam.

### B. Rig karakter kepala putih stick-arm (Mode A)
- Kepala bulat/oval warna dasar krem hangat **`#FFF6E8` (255,246,232)** — BUKAN putih terang `#FFFFFF`. Mata putih dengan pupil bergerak; pupil melirik ke lawan bicara saat berdialog (penanya melirik ke penjawab, penjawab menoleh ke penanya).
- Badan: leher terlihat, bahu melengkung, kerah + kancing, lipatan baju sederhana, celemek mengikuti lekuk badan dengan tali ikat. Outline hitam konsisten 4-5 px. 1 lapis shading hangat tipis pada baju/celemek: band `(255,228,190)` lebar 12 px + busur pipi hangat.
- Tangan: DILARANG titik jari terpisah yang melayang. Ujung tangan adalah telapak oval yang menyatu rapi dengan lengan, atau tangan 3 jari yang tersambung rapat ke ujung lengan. Saat memegang gelas, jari HARUS melingkar di gagang (jari digambar DI DEPAN gagang).
- Contact shadow: oval blur **240x34 px, hitam alpha 110, GaussianBlur radius 7**, ditempel di lantai tepat di bawah sepatu karakter SEBELUM karakter digambar, supaya kaki terlihat benar-benar menapak.
- Satu rig per karakter dipakai ulang di semua adegan (kunci desain: topi/peci, kumis, warna baju tidak boleh berubah antar adegan).

### C. Font kapur & papan tulis
- Tidak ada font tulisan tangan/kapur terinstal di VM ini (hanya DejaVu/Liberation/Noto) — maka teks kapur = glyph DejaVuSans-Bold digambar satu per satu dengan wobble (rotasi ±3°, jitter y ±2 px, seed rng 1234), layer di-skew **-1,2°** mengikuti kemiringan bingkai kayu, grain kapur alpha 0,82-1,0, opacity keseluruhan **88% (alpha 225/255)**.
- Papan kapur diposisikan tinggi/ke tengah dinding supaya teksnya tidak pernah tertutup kepala karakter. Insert close-up memakai tekstur papan ASLI yang di-crop dari gambar background (bukan hijau flat polos).
- Di insert, ujung kapur bergerak halus mengikuti arah tulisan: posisi x ujung kapur = lebar persis prefix yang sudah terungkap, bergerak kontinu kiri-ke-kanan mengikuti tiap huruf (bukan melompat kaku per baris). Daftar/angka di papan HARUS berurutan (contoh: 1 -> 2 -> 3 -> 4 -> 5), jangan loncat.

### D. Cangkir kopi + asap
- Cangkir 2D rapi: badan trapesium (atas lebih lebar), oval bibir gelas, permukaan kopi hitam elips `(60,35,15)`, gagang busur di kanan. BUKAN kotak putih polos.
- Asap tipis: 2 helai asap sinus melengkung naik ~90 px, putih alpha 62/40, fase animasi t*2,2, di-overlay dengan alpha compositing. Ada di cangkir di atas meja DAN di cangkir yang dipegang karakter.

### E. Kamera & efek komik
- Kamera virtual (render scene lebih besar dari 1080x1920 lalu crop) — crop TIDAK BOLEH keluar dari batas scene (tanpa garis hitam). Contoh terverifikasi: close-up tertawa zoom **1,30** (bukan 1,45) dengan centre **(550, 990)** supaya teks papan tidak terpotong setengah di tepi kiri; menggeser fokus ke KANAN justru makin memotong tepi kiri, jadi pakai zoom lebih lembut + centre sedikit kiri/bawah.
- "HAHA": kuning terang **(255,240,130)**, outline hitam stroke 10, animasi bounce skala 1,0 ±0,12 pada 7 rad/s + bounce y sampai 12 px.
- Efek lain yang dipertahankan: cipratan air, kilau (sparkle) di objek panen, garis kejut saat karakter kaget, keringat dingin/tanda seru.

### F. Subtitle viral (Mode A)
- 1-2 kata per layar, font Sans-Serif Black/Bold besar (contoh: 64 px), warna KUNING, outline hitam tebal 8 px + drop shadow, TANPA kotak latar hitam, di dalam safe area (contoh: y=1470, margin bawah 370 px). Timing kata mengikuti timestamp audio per kalimat.

### G. Audio multi-voice & SFX (timing tetap terkunci TTS)
- TTS per kalimat dulu, ukur durasi asli (ms) dengan ffprobe, kunci animasi/kamera/subtitle 100% ke timestamp itu. JANGAN atempo untuk memaksa durasi total.
- Narator = suara TTS default, speed 100. Dialog karakter = suara BERBEDA yang lebih ringan/santai — contoh terverifikasi: Budi = **`<voice-id-tts-lokal>`, speed 108, language id** (median spectral centroid 937 Hz vs narator 1180 Hz). Beri jeda hening **0,15 detik** sebelum dialog karakter masuk (silence di-prepend ke file audio dialog, RMS 0,0 di 0,15 detik pertama).
- SFX tawa singkat natural di saat karakter tertawa: contoh terverifikasi = "ha-ha-ha-ha" sintetis 5 suku kata, fundamental 190 Hz meluncur ke 154 Hz, harmonik 2x/3x + breath noise, ditempatkan di awal adegan tawa +0,3 detik dan +1,2 detik (bukan rekaman — sebutkan dengan jujur bila sintetis).
- BGM ringan ducking -18 dB di bawah voiceover, SFX kontekstual (denting gelas, tawa, tulisan kapur, chime punchline), encode dengan `loudnorm=I=-14:TP=-1.5:LRA=11`.
- Contoh timing terkunci yang terverifikasi: S1 4440 ms / S2 3682 ms (0,15 detik jeda + 3,532 detik ronan) / S3 4200 ms / S4 3160 ms = total 15,53 detik, 466 frame.

---

## STANDAR BAKU TERKUNCI — Dibuntuti Malam Final v2 (2026-12-12, Mode B, TEMPLATE UTAMA)

Standar ini dikunci dari `dibuntuti_malam_final_v2.mp4` (19,0 detik, 1080x1920, 30fps, H.264+AAC) yang disetujui user ("KEREN BANGET") dan sudah diposting ke ClipsBox sebagai Reel (post_id `122141267786736077`, https://facebook.com/reel/1160130720217115/). Ini adalah **template utama Mode B** untuk episode edukasi/simulasi berikutnya, kecuali user mengubahnya secara eksplisit. Durasi default video berikutnya: **60 detik** (aturan user 2026-12-12); video 19 detik ini adalah pengecualian yang sudah disetujui.

### A. Arsitektur produksi (terbukti jalan)
- Satu panggung web deterministik (`stage_video.html`): Three.js low-poly + GSAP lokal (importmap, tanpa CDN), kanvas 1080x1920, adegan digerakkan murni oleh parameter waktu `t` (bukan real-time), sehingga frame yang sama selalu menghasilkan gambar yang sama.
- Tangkap frame satu per satu via Playwright pada 30fps (total frame = 30 x durasi audio terukur), lalu encode dengan FFmpeg. Di VM ini: Chrome for Testing 159 headless shell + flag SwiftShader (lihat KUNCI ENVIRONMENT), encoder `libx264 -crf 19 -pix_fmt yuv420p`. Di PC lokal ber-GPU NVIDIA: paket GPU terpisah (`capture_gpu.mjs` tanpa SwiftShader + `render_gpu.ps1` `h264_nvenc`), dijalankan dengan `powershell -ExecutionPolicy Bypass -File .\run_all_gpu.ps1`.
- File `.ps1` WAJIB ASCII murni + UTF-8 BOM (PowerShell 5.1 membaca .ps1 tanpa BOM sebagai ANSI; karakter non-ASCII seperti em-dash merusak parsing). Script batch WAJIB memeriksa `$LASTEXITCODE` dan memverifikasi semua frame ada sebelum encode; jangan lanjut encode kalau capture gagal. Cek keberadaan `chrome.exe` Playwright itu sendiri, bukan hanya folder `ms-playwright`.
- Timing terkunci TTS per kalimat: generate TTS dulu (`<tts-cli>`), ukur durasi asli per kalimat, kunci animasi/kamera/badge/subtitle 100% ke durasi itu. Jangan atempo, jangan bagi rata, jangan potong kata.

### B. Visual & kamera yang disetujui (jangan diubah)
- Langit senja biru gradasi (contoh `#16213e` -> `#0f172a`) dengan cahaya Ambient/Hemisphere cukup terang supaya rumah, trotoar, pohon, dan jalan terbaca jelas di malam hari, termasuk dari top-down.
- Mobil utama ("KAMU") putih terang di semua sudut (albedo putih bersih + emissive ringan ~0,12); mobil pengikut charcoal metalik (contoh `#2c303a`) dengan highlight kaca/roda. Bentuk mobil: kabin miring/trapezoid, kaca glossy, bumper, lampu rapi, ban menonjol.
- Badge status melayang adalah ciri khas template: pill rapi, teks Poppins-Black — merah `MEMBUNTUTI`, kuning `BELOK KIRI 4 KALI` dengan teks GELAP di atas kuning (putih di atas kuning tidak terbaca; ini penyimpangan yang disetujui user), hijau `AMAN`, lingkaran pengunci target merah berdenyut di bawah objek bahaya, titik angka urutan `1 2 3 4` yang menyala berurutan.
- Koreografi 3 fase: (1) chase cam mengikuti objek, (2) crane-up mulus ke top-down memperlihatkan rute/diagram utuh, (3) low-angle reveal di lokasi aman/klimaks. Transisi kamera cubic easing, ganti sudut tiap 3-5 detik.
- Sepertiga atas frame boleh relatif kosong (langit malam + siluet jauh + bulan utuh di dalam frame) — zona itu aman dari UI TikTok/Reels/Shorts dan disetujui user. JANGAN taruh teks header di zona itu.
- Lokasi aman (contoh kantor polisi): papan nama terbaca utuh, pintu kaca berbingkai + kanopi/teras terang hangat, karakter 2D sederhana ber-outline (polisi melambai), sirene merah-biru berkedip bergantian. Badge `AMAN` di ruang kosong di atas kanopi — posisi ini disetujui, jangan dipindah menabrak balok kanopi.
- Jendela menyala hangat hanya di bangunan dekat; matikan lampu jendela bangunan terjauh di tepi atas/bawah frame top-down supaya tidak terlihat seperti titik kuning melayang di langit gelap.

### C. Diagram rute & anti-tabrakan (4 bug v1 -> aturan tetap v2)
1. **Jalur kendaraan terpisah, tidak pernah tumpang tindih:** saat klimaks, mobil utama melambat masuk halaman di jalur dalam, mobil pengikut tetap di jalur luar melaju keluar frame (contoh: kabur ke kiri). Dilarang mobil menembus/klip satu sama lain di frame mana pun (bug v1 di 00:13.5).
2. **Badge tidak boleh saling menutupi atau menutupi angka rute:** badge pengikut diperkecil (~75%) dan digeser keluar blok rute, atau pill instruksi dipindah ke ruang tengah yang aman. Angka `1 2 3 4` harus selalu terbaca (bug v1 di 00:06.0-00:07.0).
3. **Jalan tidak boleh kepotong di frame awal:** aspal + trotoar diperpanjang jauh ke belakang kamera sejak frame 0, mengisi sampai tepi bawah frame (bug v1 di 00:00.0-00:00.5).
4. **Panah rute tidak boleh menumpuk:** maksimal 3 panah kuning berjarak rapi menuju pintu masuk, dan mobil utama parkir cukup mundur dari pintu kaca (bug v1 di 00:12.0-00:18.5). Panah per fase diatur visibilitasnya: fase chase panah rapi tidak kepotong aneh di bawah mobil; fase top-down sembunyikan panah masuk lokasi aman supaya jalan atas bersih, hanya panah loop; fase reveal hanya panah yang melengkung rapi masuk halaman.

### D. Subtitle & audio
- Subtitle Mode B: Poppins-Black, 1-2 kata per tampil, putih kapital (kata kunci boleh kuning), outline hitam tebal + drop shadow, TANPA kotak hitam, safe area bawah >= 340 px, timing mengikuti audio per kalimat.
- Audio: voiceover + BGM tegang yang berubah lega di akhir, ducking -18 dB di bawah voiceover, SFX kontekstual (mesin mobil, whoosh transisi, pop badge, sirene lembut singkat), `loudnorm=I=-14:TP=-1.5:LRA=11`. SFX sintetis harus disebut jujur sebagai sintetis, bukan rekaman.

### E. Verifikasi sebelum kirim/posting
- ffprobe file final: 1080x1920, 30fps, durasi = total TTS terukur, H.264+AAC, audio ada dan levelnya di target loudnorm.
- Ekstrak dan LIHAT frame dari MP4 final (bukan hanya screenshot panggung) di awal/tengah tiap fase + akhir, termasuk detik-detik rawan: frame awal (jalan tidak kepotong), saat badge instruksi muncul (tidak tabrakan, angka terbaca), saat kendaraan berpisah (tidak klip), frame akhir (mobil utama parkir rapi, mobil pengikut sudah pergi, badge akhir terbaca). Laporkan kekurangan dengan jujur.
- Posting ke ClipsBox sebagai Reel hanya setelah user menyetujui video final, kecuali user secara eksplisit bilang langsung upload. Caption: hook dari naskah + penjelasan singkat + ajakan bertindak + hashtag relevan. Tulis halaman menampilkan kartu persetujuan sistem ke user; laporkan link postingan dari hasil tool.
