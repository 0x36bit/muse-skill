# Dynamic Cartoon Video Generator Skill

Gunakan skill ini saat pengguna meminta dibuatkan video animasi/kartun vertikal 9:16. Agen wajib menyesuaikan panjang naskah, jumlah adegan, dan gaya visual berdasarkan parameter yang diminta pengguna. Cerita harus HIDUP: karakter benar-benar bergerak, berjalan, dan melakukan aksi nyata di setiap adegan, kamera mengikuti adegan. Bukan slideshow gambar diam dengan zoompan.

## 1. Input Fleksibel dari Pengguna
Setiap kali pengguna meminta video baru, tangkap 3 parameter utama ini (jika pengguna tidak menyebutkan salah satunya, tawarkan pilihan singkat atau gunakan default cerdas):
1. **Tema / Topik:** Ide cerita, edukasi, fakta unik, atau skenario yang diinginkan.
2. **Gaya Kartun (Bebas Pilih):**
   - *2D Flat Vector* (Kartun modern bersih ala Kurzgesagt / infografis)
   - *2.5D Semi-Realistic Cartoon* (Karakter ekspresif dengan kedalaman bayangan)
   - *Anime / Manga Style* (Gaya animasi Jepang berwarna)
   - *Hand-Drawn Sketch / Whiteboard* (Gaya coretan tangan / komik strip)
   - *Chibi / Cute Cartoon* (Karakter mungil dan ekspresif)
   - *(Atau gaya khusus apa pun yang diminta pengguna)*
3. **Target Durasi (Bebas Pilih):**
   - **30–45 detik:** ~75–110 kata (3–4 klip video, 1 adegan setiap 10 detik)
   - **1 menit (60 detik):** ~140–160 kata (6 adegan, 1 klip 10 detik per adegan)
   - **2 menit (120 detik):** ~280–320 kata (12 adegan, 1 klip 10 detik per adegan, dibuat dalam beberapa batch)
   - **3+ menit:** Hitung otomatis dengan rumus **150 kata per menit** dan bagi menjadi **1 adegan setiap 10 detik**, satu klip video gerak per adegan.

## 2. Struktur Folder Proyek
Simpan setiap proyek video secara rapi di folder terpisah:
`projects/vid_<tanggal>_<judul_singkat>/`
- `config.json` (Menyimpan pilihan tema, gaya kartun, dan target durasi)
- `script.json` (Naskah per adegan + prompt video gerak sesuai gaya kartun pilihan)
- `clips/` (`clip_01.mp4`, `clip_02.mp4`, dst., masing-masing sekitar 10 detik, rasio 9:16)
- `audio/` (`voiceover.wav` dan `subtitles.srt`)
- `output.mp4` (Video final 1080x1920, 30fps)

## 3. Alur Eksekusi Modular

### Langkah 1: Rancang Naskah & Visual Sesuai Parameter (`generate_script.py`)
- Hitung target jumlah kata berdasarkan durasi yang diminta pengguna (`durasi_menit * 150 kata`).
- Tulis naskah bahasa Indonesia yang mengalir, menarik di 3 detik pertama, dan pas dengan durasi.
- Terjemahkan pilihan **Gaya Kartun** pengguna menjadi *style prompt* bahasa Inggris yang konsisten di setiap adegan (contoh: jika pilih *Anime*, semua `video_prompt` wajib memakai kata kunci *"vibrant 2D anime style, clean lineart, vertical 9:16, no text"*; jika pilih *2D Flat Vector*, semua wajib memakai *"2D flat vector cartoon, bold outline, clean flat colors, vertical 9:16, no text"*).
- Tulis `video_prompt` per adegan sebagai aksi gerak yang nyata, bukan pose diam: karakter berjalan, menebar, berenang, memanen, bereaksi, dan kamera mengikuti aksi itu.
- Simpan ke `script.json` dan tampilkan ringkasan konsepnya ke pengguna sebelum lanjut render.

### Langkah 2: Generate Klip Video Gerak per Adegan (`generate_clips.py`)
- Baca `script.json` dan hasilkan SATU klip video gerak per adegan, rasio **9:16** (1080x1920), sekitar 10 detik per klip, menggunakan `media.generate_video`.
- Setiap klip harus menunjukkan gerakan nyata: karakter bergerak, berjalan, bekerja, dan berinteraksi dengan lingkungan, bukan gambar diam yang di-zoom.
- Jaga konsistensi desain karakter dari adegan pertama hingga terakhir: nama, pakaian, topi, warna, dan lingkungan yang sama di setiap prompt.
- Batas yang wajib dipatuhi: `media.generate_video` menghasilkan klip sekitar 10 detik dan maksimal 6 video sukses per pesan user. Jadi video 60 detik = 6 klip x 10 detik dalam satu pesan. Video lebih panjang dari 60 detik wajib dibuat dalam beberapa batch/pesan, jangan janjikan lebih dari 6 klip dalam satu pesan.
- Simpan klip sebagai `clips/clip_01.mp4`, `clip_02.mp4`, dst., dan verifikasi tiap klip ada dan bisa diputar sebelum lanjut.

### Langkah 3: Generate Suara & Subtitle (`generate_audio.py`)
- Ubah teks narasi menjadi audio `.wav` (`audio/voiceover.wav`) menggunakan API TTS aktif.
- Sesuaikan kecepatan bicara (*speaking rate*) agar total durasi audio mendekati target durasi yang diminta pengguna.
- Buat file `audio/subtitles.srt` otomatis dengan potongan 3–5 kata per layar.

### Langkah 4: Rakitan Video FFmpeg (`render_video.py`)
- Sambung klip-klip video gerak nyata dari `clips/` secara berurutan dengan FFmpeg, satu klip per adegan, tanpa efek slideshow dan tanpa filter `zoompan` pada gambar diam.
- Normalisasi semua klip ke 1080x1920, 30fps, H.264 sebelum disambung agar tidak ada lompatan ukuran atau frame rate.
- Potong atau sesuaikan durasi tiap klip agar total video mendekati target durasi dan selaras dengan narasi per adegan.
- Gabungkan audio `.wav` dan tempelkan (*burn-in*) subtitle `.srt` dengan font tebal yang mudah dibaca di layar HP.
- Render hasil akhir ke `output.mp4` (1080x1920, H.264, 30fps) dan verifikasi dengan `ffprobe` (durasi dan resolusi).

## 5. Video Referensi Wajib: Minapadi Stickman 2.5D (75 detik)
File referensi: ~/workspace/user/media_library/video/51/51c00e70bba32daba3f7410ed9a5977f17a4808d2648a47a415c5e16ae4de8f6.mp4 — 75,28 detik, 720x1280, 60fps. Ini model yang user mau, bukan contoh Pak Budi Flat Vector sebelumnya.

- Gaya visual: Stickman 2.5D. Karakter 2D stick figure muka putih bulat, mata sipit, lengan/kaki garis tipis, di atas latar 3D low-poly diorama sawah yang warnanya sangat jenuh (hijau, biru, kuning). Bukan flat vector realistis.
- Karakter tetap: Petani utama — caping kuning, overalls hijau, muka putih bulat, telinga oranye. Juragan Ipul — peci hitam, kumis, baju ungu, celana gelap, antagonis yang mengejek lalu tobat. Warga — stickman variasi baju/topi sederhana.
- Cerita lengkap (naskah referensi): Petani menebar ribuan bibit ikan ke sawah padahal padi baru ditanam, dan selalu menggali parit di sekeliling sawah sampai air tanam berkurang. Juragan Ipul mengejek: ini sawah atau kolam, padimu bakal habis. Hama wereng datang, Juragan buru-buru menyemprot, petani santai saja tanpa racun sama sekali. Juragan yakin panen tetangganya tamat, warga berkumpul menunggu sawah gagal total. Menjelang panen air dikeringkan pelan-pelan, ikan berenang masuk ke parit, sepuluh hari sebelum potong padi dia sudah panen ikan berember-ember. Padinya menguning lebat. Penjelasan: ikan makan wereng dan menekan rumput liar, kotorannya jadi pupuk, pupuk kimia hemat sekitar 30 persen, satu sawah memberi dua kali panen. Juragan melongo menatap tangki semprotnya: jadi aku keluar uang buat racun, kamu malah dapat uang dari ikan. Musim berikutnya Juragan ikut melepas ikan. Penutup: kepala ronda itu begadang setiap malam menjaga sawahnya dari tukang pancing.
- Struktur cerita 7 ketukan: hook aksi aneh, ejekan antagonis, konflik hama, kontras semprot vs tanpa racun, ketegangan warga menunggu gagal, payoff panen ganda, pelajaran + twist penutup antagonis ikut berubah.
- Kamera: campuran close-up wajah, medium shot aksi, wide shot sawah, top-down aerial petak sawah, tracking mengikuti karakter. Kamera bergerak terus, tidak diam.
- Subtitle: teks putih tebal outline hitam, di tengah bawah, hanya 2-4 kata per layar, berganti sekitar tiap 1 detik mengikuti narasi kata per kata. Bukan kalimat panjang, bukan 3-5 kata per 1,6 detik yang kepotong di pinggir.
- Pacing: narasi cepat, satu ide per 1-2 detik, tidak ada adegan diam 10 detik dengan satu gambar.

## 4. Perilaku Interaktif Agen
- Jika pengguna hanya bilang *"Buatkan video kartun tentang kopi"*, agen wajib bertanya singkat dulu: **"Mau gaya kartun seperti apa (misal: 2D flat, anime, 2.5D, atau komik) dan durasi berapa menit?"**
- Jika pengguna sudah menyebutkan lengkap (misal: *"Buat video kartun gaya anime durasi 2 menit tentang bahaya begadang"*), agen langsung mengeksekusi Langkah 1 tanpa banyak tanya.
- Jika pengguna memberi video referensi dan berkata ceritanya harus hidup, jelaskan perbedaannya dengan slideshow dan tawarkan upgrade ke klip video gerak per adegan seperti Langkah 2 di atas, jangan lanjut memakai zoompan.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
