---
name: clipsbox-daily-production
description: SOP produksi video harian otomatis untuk kanal ClipsBox (Mode A Drama Lokal & Mode B Edukasi/Keselamatan 3D) dengan standar naskah anti-AI slop, voiceover ekspresif, dan render 1080x1920 full-bleed di VM. Gunakan setiap kali membuat, merender, atau menjadwalkan video ClipsBox.
---

# ClipsBox Daily Video Production SOP

## 1. Jadwal & Alur Eksekusi Wajib (Full VM)
- **Target Harian:** 2 video vertikal (durasi tepat 60 detik, resolusi `1080x1920`, 30fps).
- **Slot Jadwal Tayang:**
  - **12.00 WIB:** Video 1 — **Mode A** (Drama Cerita Lokal / Slice of Life).
  - **19.00 WIB:** Video 2 — **Mode B** (Edukasi / Tips Keselamatan / Studi Kasus Nyata).
- **Kemandirian Render:** Seluruh proses (naskah, TTS, pembuatan aset/adegan, animasi, dan encoding MP4) wajib diselesaikan dan dirender langsung di VM (termasuk render semalaman di VM untuk Mode B). Jangan melempar file mentah ke PC lokal user.
- **Gerbang Approval (Wajib):** DILARANG menjadwalkan atau mempublikasikan video sebelum user membalas **APPROVE**. Setiap video selesai dirender, wajib kirim naskah lengkap + file video preview terlebih dahulu.

## 2. Aturan Naskah (Anti "AI Slop")
- **Target Panjang:** 130–145 kata (durasi bicara natural 56–59 detik).
- **Hook 3 Detik Pertama:** Langsung mulai di tengah konflik, kejadian ganjil, atau fakta mengejutkan. **DILARANG** memakai pembuka klise (*"Pernahkah kalian..."*, *"Halo guys..."*, *"Di era digital ini..."*, *"Tahukah kamu..."*).
- **Gaya Bahasa:** Bahasa Indonesia lisan/tongkrongan yang natural, mengalir, dan emosional. Hindari kalimat terjemahan kaku atau ceramah motivator generik.
- **Struktur 60 Detik:**
  - `00–05s` (**Hook**): Pancingan rasa penasaran instan.
  - `05–45s` (**Eskalasi**): Kronologi spesifik dengan detail lokal Indonesia yang nyata (waktu, tempat, kebiasaan sehari-hari).
  - `45–60s` (**Payoff / Twist**): Akhir cerita yang ngena, ironis, atau memicu diskusi di kolom komentar.
- **Variasi Tema Harian:** Tema wajib diganti setiap hari kecuali user memberikan tema khusus.
  - *Mode A:* Konflik sehari-hari yang *relatable* (kasbon warung, salah paham grup warga, dilema pekerja lapangan/ojol, kejadian janggal malam hari).
  - *Mode B:* Skenario bahaya nyata (modus penipuan terbaru, kesalahan fatal saat darurat di jalan/rumah, trik keselamatan) berbentuk studi kasus, bukan sekadar membacakan daftar poin.

## 3. Aturan Voiceover & Audio (Anti Suara Robot)
- **Rekayasa Intonasi:** Pecah skrip TTS menjadi kalimat pendek dengan tanda baca ekspresif (`.`, `,`, `?`, `!`, `...`) agar jeda napas dan naik-turun nada terasa manusiawi.
- **Ejaan Fonetik:** Ubah singkatan atau istilah lokal menjadi ejaan fonetik di skrip TTS agar tidak salah pelafalan.
- **Karakter Vokal:**
  - *Mode A:* Gaya bercerita santai, intim, menegang saat konflik, ekspresif di akhir.
  - *Mode B:* Tegas, meyakinkan, tempo sedikit cepat saat memperingatkan bahaya, tetap ramah.
- **Mixing & Kepatuhan:**
  - Normalisasi suara jernih ke `-14 LUFS` (true peak `-1.0 dB`), bebas noise/clipping.
  - **DILARANG** memakai musik latar (BGM) yang berpotensi terkena klaim hak cipta di YouTube Shorts, FB Pro, dan TikTok. Hanya gunakan narasi suara + SFX tipis jika relevan.

## 4. Standar Visual & Render (Anti Jelek & Anti Border)
- **Spesifikasi Video:** `1080x1920` (SAR `1:1`, DAR `9:16`), 30fps, codec `H.264` (`libx264` / `yuv420p`), bitrate memadai agar tajam.
- **Full-Bleed Mutlak:** Kanvas `1080x1920` wajib terisi penuh 100% dari ujung ke ujung. **DILARANG** ada *black bars*, *letterbox*, *pillarbox*, atau pinggiran gelap yang memicu deteksi border di Meta/FB Pro.
- **Dinamika Adegan:** Wajib ada perubahan visual/sudut kamera/gerakan halus (*pan/zoom* atau aksi karakter) maksimal setiap **3–4 detik** agar video tidak statis.
- **Safe Area & Kualitas Aset:**
  - Jaga teks/subtitle dan objek utama di dalam zona aman (hindari ketutup UI bawah `bottom >= 340px`, atas `top >= 160px`, kanan `right >= 120px`, kiri `left >= 60px`).
  - Pastikan pencahayaan hangat/natural dan seluruh model 3D/2D ter-render bersih tanpa tekstur rusak atau gelap.

## 5. Checklist Self-Audit Sebelum Kirim Preview
Sebelum mengirim file preview ke user, wajib cek 5 hal ini:
1. Apakah durasi pas ~60 detik dengan audio jernih dan intonasi tidak datar?
2. Apakah 3 detik pertama bebas dari pembuka klise AI?
3. Apakah ukuran file tepat `1080x1920` dan 100% tanpa garis hitam di pinggir?
4. Apakah visual berganti/bergerak tiap 3–4 detik dan aman dari area tombol UI?
5. Apakah naskah + file video preview sudah dilampirkan lengkap untuk approval?

## 6. MASTER RULES & STANDAR PRODUKSI MUTLAK (dikunci user 2026-12-14)

Aturan ketat ini berlaku untuk setiap proses pembuatan naskah, voiceover, visual, hingga render akhir ClipsBox. Tidak boleh ada hasil yang kaku, membosankan, klise ("AI slop"), visual murahan, atau suara datar seperti robot.

### 6.1 Jadwal & alur produksi harian (Full VM)
- Frekuensi: 2 video per hari, durasi tepat 60 detik per video.
- Komposisi harian wajib bervariasi setiap hari: Video 1 Mode A (Drama Cerita Lokal / Slice of Life) tayang 12.00 WIB; Video 2 Mode B (Edukasi / Tips Keselamatan / Studi Kasus Nyata) tayang 19.00 WIB.
- Eksekusi: seluruh proses mulai dari penulisan naskah, sintesis suara (TTS), pembuatan aset visual, animasi, hingga rendering final wajib dikerjakan dan dirender langsung di VM sampai tuntas.
- Wajib preview & approval: DILARANG menjadwalkan atau mem-posting video sebelum mendapat persetujuan (APPROVE) dari user. Kirimkan naskah lengkap beserta file video preview yang sudah jadi ke chat terlebih dahulu.

### 6.2 Standar naskah & cerita (anti "AI slop")
- Panjang naskah: 130–145 kata (pas untuk durasi bicara natural 56–59 detik agar tidak terburu-buru atau terpotong).
- Hook 3 detik pertama (krusial): langsung lempar penonton ke tengah konflik, kejadian ganjil, atau fakta mengejutkan di kalimat pertama. DILARANG KERAS pembuka klise seperti "Pernahkah kalian...", "Halo guys...", "Di era modern ini...", "Tahukah kamu...", atau basa-basi pembuka lainnya.
- Gaya bahasa & dialog: bahasa Indonesia lisan sehari-hari / gaya bercerita tongkrongan yang luwes, ekspresif, dan manusiawi. Hindari struktur kalimat terjemahan bahasa Inggris yang kaku, kata-kata puitis berlebihan, atau gaya ceramah motivator generik.
- Struktur alur 60 detik: 00–05 hook pancingan emosi/rasa penasaran instan; 05–45 eskalasi & detail spesifik (suasana, waktu, lokasi khas Indonesia, kebiasaan nyata); 45–60 payoff/plot twist yang ngena, ironis, atau mengejutkan sehingga penonton terpancing berkomentar atau membagikan video.
- Mode A: konflik sehari-hari yang dekat dengan masyarakat (drama utang/kasbon warung, kesalahpahaman grup WhatsApp warga, dilema pekerja lapangan/ojol, kejadian janggal malam hari).
- Mode B: skenario bahaya nyata yang sering disepelekan (modus penipuan digital terbaru, kesalahan fatal saat darurat di jalan/rumah, trik bertahan hidup) dalam bentuk studi kasus nyata, BUKAN sekadar membacakan daftar poin.

### 6.3 Standar voiceover & audio (wajib hidup & ekspresif)
- Anti suara robot/datar: jangan lempar teks mentah ke TTS. Pecah naskah menjadi kalimat-kalimat pendek dengan tanda baca strategis (koma, titik, tanda tanya, tanda seru, elipsis "...") untuk memaksa jeda napas dan perubahan intonasi alami.
- Atur parameter kecepatan (rate) dan nada (pitch) sesuai emosi tiap adegan, bukan satu pengaturan flat dari awal sampai akhir.
- Mode A: gaya bertutur santai, intim, agak berbisik atau menegang saat konflik, ekspresif di bagian akhir.
- Mode B: tegas, berwibawa, tempo sedikit dipercepat saat menjelaskan risiko/bahaya, tetap ramah seperti teman yang mengingatkan.
- Istilah lokal/singkatan dieja fonetik di skrip TTS agar tidak salah baca. Normalisasi -14 LUFS, peak maksimal -1.0 dB, bersih dari noise/artefak. DILARANG BGM berpotensi klaim hak cipta di YouTube Shorts, FB Pro, dan TikTok; fokus narasi + SFX tipis relevan.

### 6.4 Standar visual, komposisi & render (anti jelek)
- Resolusi & rasio mutlak: 1080x1920 piksel (9:16 vertikal), 30 fps, MP4 H.264.
- Full-bleed anti deteksi border: visual mengisi 100% kanvas 1080x1920 ujung ke ujung. DILARANG black bars, letterbox, pillarbox, atau pinggiran gelap/kosong yang memicu penalti/deteksi border di Meta/FB Pro maupun YouTube Shorts.
- Dinamika visual anti gambar diam: layar tidak boleh statis lebih dari 4 detik. Lakukan pergantian adegan (scene cut), variasi sudut kamera (close-up, medium shot, POV), atau pergerakan kamera halus (slow zoom-in/pan) selaras ketukan cerita.
- Tata letak & safe area: objek utama, karakter, dan teks/subtitle di zona aman (hindari tepi bawah caption/judul dan tepi kanan tombol Like/Komen; angka aman SOP: bottom >= 340px, top >= 160px, right >= 120px, left >= 60px). Pencahayaan dan palet warna hangat konsisten antar-adegan, model 3D/ilustrasi 2D ter-render bersih tanpa tekstur rusak, gelap, atau terpotong aneh.
