---
name: clipsbox-daily-production
description: SOP produksi video harian otomatis untuk kanal ClipsBox (Mode A Drama Lokal & Mode B Edukasi/Keselamatan 3D) dengan standar naskah anti-AI slop, voiceover ekspresif, dan render 1080x1920 full-bleed di VM. Gunakan setiap kali membuat, merender, atau menjadwalkan video ClipsBox.
---

# ClipsBox Daily Video Production SOP

> **ENGINE PRODUKSI UTAMA (dikunci user 2026-12-15):** semua episode animasi
> ClipsBox memakai **animasi 2.5D sinematik** di
> `<workspace>/custom-skills/animasi-25d/SKILL.md` (Three.js+Chromium,
> set 3D bertekstur + karakter thick-outline billboard + multi-kamera,
> subtitle 1–3 kata tanpa banner, voice TTS lokal Indonesia wanita/pria —
> BUKAN ElevenLabs/edge-tts). Ini **menggantikan** gaya simpel front-facing
> (6.11) dan pendekatan Canvas datar untuk produksi berikutnya. Aturan
> naskah/retensi (6.20), horor (6.13–6.16), dialog/subtitle bersih (6.19),
> label AI (6.17), distribusi (6.18), affiliate soft-sell (6.21), caption/
> komentar (6.8), dan gerbang APPROVE di SOP ini tetap berlaku; ketentuan
> visual/voice lama yang bertentangan (gaya simpel, headline kuning atas,
> ElevenLabs pilihan utama) dinyatakan digantikan oleh skill animasi-25d.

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
- Format audio final wajib AAC 48 kHz stereo, faststart. DILARANG 96 kHz mono (hasil pitch-shift rubberband) karena bisu di player user/Facebook, kejadian 2026-12-14 pada preview Kentongan/Rem Blong; cek sample_rate dan channels dengan ffprobe sebelum kirim preview.

### 6.4 Standar visual, komposisi & render (anti jelek)
- Resolusi & rasio mutlak: 1080x1920 piksel (9:16 vertikal), 30 fps, MP4 H.264.
- Full-bleed anti deteksi border: visual mengisi 100% kanvas 1080x1920 ujung ke ujung. DILARANG black bars, letterbox, pillarbox, atau pinggiran gelap/kosong yang memicu penalti/deteksi border di Meta/FB Pro maupun YouTube Shorts.
- Dinamika visual anti gambar diam: layar tidak boleh statis lebih dari 4 detik. Lakukan pergantian adegan (scene cut), variasi sudut kamera (close-up, medium shot, POV), atau pergerakan kamera halus (slow zoom-in/pan) selaras ketukan cerita.
- Tata letak & safe area: objek utama, karakter, dan teks/subtitle di zona aman (hindari tepi bawah caption/judul dan tepi kanan tombol Like/Komen; angka aman SOP: bottom >= 340px, top >= 160px, right >= 120px, left >= 60px). Pencahayaan dan palet warna hangat konsisten antar-adegan, model 3D/ilustrasi 2D ter-render bersih tanpa tekstur rusak, gelap, atau terpotong aneh.

### 6.5 Gerbang kualitas visual Mode B (revisi user 2026-12-14, kasus Rem Blong REJECT)
- DILARANG mannequin polos tanpa wajah, kendaraan balok, warna flat blok, dan lingkaran merah di bawah kendaraan (kelihatan gameplay HP murahan). Model harus proporsional dengan detail pakaian/helm dan material bertekstur (aspal, rumput/tebing, langit, matahari, bayangan jelas).
- Camera path tidak boleh menabrak/terhalang pohon atau tebing di frame mana pun. Mesh jalan tidak boleh z-fighting/clipping dengan tanah/marka/panah; roda menapak pas di permukaan jalan, tidak nembus aspal.
- Aksi visual wajib sinkron narasi: frasa kunci ditunjukkan close-up (mis. tuas rem ditarik + ban mengunci berasap, kaki persneling/indikator gigi, pedal rem belakang, kendaraan benar-benar masuk jalur penyelamat pasir/tanah dan berhenti realistis), bukan kendaraan jalan kaku dari awal sampai akhir.
- Subtitle besar bold putih outline/shadow tebal atau box semi-transparan, tengah-bawah di atas batas UI 340px, mudah dibaca di HP.
- Self-audit frame final pada timestamp bug lama dan tiap close-up aksi sebelum preview dikirim.

### 6.6 STANDAR BAKU VISUAL SEMUA VIDEO CLIPSBOX: ANIMASI KARTUN 2D (keputusan user 2026-12-14, MENGGANTIKAN Mode B 3D)
- SEMUA video ClipsBox, Mode A Drama Lokal maupun Mode B Edukasi/Keselamatan, wajib gaya animasi kartun 2D yang sama seperti Mode A 'Kentongan Jam Dua Pagi' yang di-approve user: karakter kepala bulat putih outline tegas, ekspresi wajah dinamis, rig bergerak per frame, background ilustrasi bersih, headline besar kuning di atas tiap ganti adegan, subtitle besar terbaca di safe area di atas batas UI 340px. Mode A dan Mode B dibedakan oleh tema/naskah (drama lokal vs edukasi studi kasus), BUKAN oleh gaya visual.
- DILARANG 3D low-poly untuk ClipsBox (kasus Rem Blong 3D REJECT: mannequin kaku, motor balok, lingkaran merah gameplay, kamera ketutup pohon, ban nembus aspal, z-fighting), kecuali user secara eksplisit meminta 3D untuk video tertentu. Ketentuan Mode B 3D/Three.js di bagian awal skill ini dan section 6.5 dinyatakan tidak berlaku lagi untuk produksi ClipsBox sejak keputusan ini; section 6.5 tetap dicatat sebagai alasan penolakan.
- Alasan user: 2D lebih bersih, ekspresif, ciri khas kuat ClipsBox, render jauh lebih ringan di VM tanpa GPU, bebas bug 3D.
- Mode B edukasi wajib adegan close-up 2D sinkron narasi untuk tiap langkah kunci (contoh Rem Blong: tangan tarik tuas rem + ban ngunci silang merah; speedometer/indikator gigi turun + kaki persneling; kaki pedal rem belakang ritmis; kendaraan masuk jalur penyelamat pasir/tanah sampai berhenti), headline kuning per fase (mis. "REM BLONG?!", "JANGAN TARIK REM DEPAN!", "TURUNKAN GIGI!", "JALUR PENYELAMAT!").
- Karakter harus benar-benar hidup: ekspresi berubah per emosi (panik, keringat dingin, fokus, lega), blink, gerak tangan/kaki/kepala, efek kecepatan/asap seperlunya, background parallax; dilarang slideshow gambar diam zoom/pan.

### 6.7 Jam tayang (keputusan user 2026-12-14)
- Reels 1 (Mode A) tayang jam 11.00 WIB, Reels 2 (Mode B) tayang jam 19.00 WIB (7 malam). Berlaku harian dan menggantikan slot 12.00 WIB di bagian awal skill ini. Gerbang APPROVE tetap wajib sebelum penjadwalan.

### 6.8 Caption posting wajib pendek (keputusan user 2026-12-14)
- Caption Facebook Reels maksimal 2 baris pendek: baris 1 judul/hook, baris 2 satu pertanyaan atau ajakan simpan singkat + maksimal 3 hashtag. DILARANG caption panjang berparagraf karena menutupi video saat ditonton.
- Setelah tiap Reels tayang, tambahkan satu komentar sebagai Page ClipsBox yang (1) menanyakan isi video itu secara spesifik untuk memancing jawaban penonton, dan (2) mengajak follow buat konten berikutnya. TANPA menyebut jadwal/jam tayang. Contoh Kentongan: "Menurut kalian, Pak RT sengaja ngerjain warga atau memang lupa bilang? 😂 Follow ClipsBox buat cerita berikutnya ya 🙏" Contoh Rem Blong: "Kalian pernah ngalamin rem kosong di turunan? Follow ClipsBox buat tips berikutnya ya 🙏" Komentar dipasang setelah postingan tayang, bukan di caption; teks komentar disiapkan bersama caption saat preview approval.

### 6.9 Presisi animasi 2D (revisi user 2026-12-14, kasus Rem Blong 2D)
- Aksesori karakter menempel anatomis (visor mengikuti dahi helm, tidak melayang); kendaraan+pengendara miring mengikuti kemiringan jalan (+10-12 derajat di turunan) agar ban menapak; speed lines di belakang subjek/latar, tidak menimpa wajah.
- Close-up edukatif wajib frame proper berlatar khusus zoom/gelap/blur dengan anggota tubuh terhubung (lengan jaket-tangan-tuas, kaki-pijakan-pedal, dashboard penuh indikator berubah berurutan sampai tuntas terlihat); dilarang aset melayang di latar adegan utama.
- Badge/ikon larangan diletakkan di samping karakter, tidak menabrak/menutupi kepala.
- Subjek utama tidak boleh terpotong tepi layar saat kamera bergeser; seluruh kendaraan masuk area tujuan (mis. kedua ban di pasir + debu), papan teks latar tidak tertumpuk kepala.
- 10 detik terakhir anti statis: adegan penutup bergerak/bercut sesuai narasi (cek kendaraan, medium close-up senyum + jempol + ikon Save memantul untuk ajakan simpan).
- Subtitle wajib pill background gelap semi-transparan rounded agar kontras di atas marka jalan putih.

### 6.10 PATOKAN RESMI TER-APPROVE + polesan episode berikutnya (keputusan user 2026-12-14)
- Patokan visual resmi produksi harian ClipsBox mulai 2026-12-15 adalah gabungan dua video yang di-APPROVE user pada 2026-12-14: Mode A 'Kentongan Jam Dua Pagi' (Pos Ronda/Ojol, <workspace>/projects/vid_2026-12-14_kentongan_jam_dua/kentongan_jam_dua_final.mp4) dan Mode B 'Rem Blong' revisi 2D v2 (<workspace>/projects/vid_2026-12-14_rem_blong_2d/rem_blong_2d_final_v2.mp4). User menyatakan Rem Blong v2 keren, peningkatan visual jauh, dan keenam poin revisi tertangani rapi: close-up proper tidak melayang, motor miring mengikuti turunan, jalur penyelamat utuh tidak terpotong, ending hidup, subtitle kontras. Standar 6.6 + 6.9 yang terwujud di dua video ini wajib dipertahankan; jangan turun di bawah patokan ini.
- Polesan kecil wajib mulai episode berikutnya (video 2026-12-14 tidak diubah lagi): (1) adegan penutup senyum/lega, lengkungan alis dibuat lebih santai/ramah, jangan menukik tajam sampai terlihat marah; perhalus bentuk tangan jempol (thumbs up) agar terbaca natural. (2) Garis tepi luar visor helm dirapikan menempel sempurna mengikuti helm, tanpa garis lengkung keluar batas.
- Jadwal harian tetap Reels 1 Mode A jam 11.00 WIB dan Reels 2 Mode B jam 19.00 WIB; preview + naskah + caption pendek + teks komentar wajib dikirim dan menunggu APPROVE user sebelum penjadwalan.

### 6.11 GAYA SIMPEL ALA VIDEO JAM 11 — STANDAR TUNGGAL SEMUA VIDEO (keputusan user 2026-12-14 13:25 WIB, MENGGANTIKAN patokan Rem Blong di 6.10)
- User membatalkan penayangan 'Rem Blong' 2D v2 setelah cek ulang: visual masih tidak perfect, terlalu ribet/memaksa; close-up tangan narik rem, kaki injak gigi/pedal belakang, karakter nunduk dan acung jempol di akhir bentuk vektornya abstrak dan aneh. Rem Blong TIDAK ditayangkan. Section 6.10 tidak lagi berlaku sebagai patokan; satu-satunya patokan adalah video Mode A Pos Ronda/Kentongan yang tayang jam 11.00 WIB 2026-12-14.
- STOP animasi mekanis/teknis rumit. Format simpel wajib sama persis video jam 11 untuk SEMUA video ClipsBox, Mode A maupun Mode B: karakter selalu hadap depan (front-facing), desain bersih dan simpel seperti Bapak/Budi/Ibu di Pos Ronda; fokus perubahan ekspresi wajah (kaget, panik, mikir, ketawa), properti sederhana (HP, chat WA, papan tanda, ikon besar), perpindahan adegan bersih.
- DILARANG close-up mekanis rumit: jari narik tuas, kaki injak pedal/persneling, gestur badan nunduk/miring aneh, dan gestur teknis lain yang hasil vektornya abstrak. DILARANG memaksakan visualisasi langkah teknis mesin/kendaraan.
- Subtitle kuning-putih simpel di bawah tanpa kotak pil hitam besar yang mengganggu (ketentuan pill di 6.9 dicabut), headline kuning besar di atas, latar belakang malam/siang datar dan rapi. Safe area, full-bleed, audio 48kHz stereo, caption pendek, komentar follow, dan gerbang APPROVE tetap berlaku.
- Pemilihan tema Mode B wajib cocok gaya simpel: jangan pilih topik yang butuh animasi teknik mesin/kendaraan rumit. Pilih edukasi/keselamatan yang kuat diceritakan lewat dialog, simulasi chat HP/WA, tanda bahaya, ikon besar, atau skenario sehari-hari, misalnya modus penipuan WA/QRIS, trik keamanan rumah, cara hadapi DC/telepon penipu, kebiasaan sepele yang berbahaya.

### 6.12 Durasi fleksibel 55-90 detik (keputusan user 2026-12-14 13:53 WIB)
- Aturan durasi kaku 60 detik diganti FLEKSIBEL 55-90 detik per video, panjang naskah sekitar 130-200 kata menyesuaikan durasi bicara natural. Ketentuan durasi/naskah 60 detik dan 130-145 kata di bagian awal skill dan section 6.1/6.2 dinyatakan digantikan oleh section ini.
- Kalau cerita Mode A atau edukasi Mode B memang butuh ruang lebih agar alur jelas, tidak terburu-buru, dan plot twist/payoff lebih dapat, panjangkan sampai maksimal 90 detik.
- DILARANG memanjang-manjangkan dengan basa-basi, pengulangan, atau adegan pengisi kalau cerita memang cukup padat di sekitar 55-60 detik. Durasi mengikuti kebutuhan cerita, bukan target angka.
- Struktur menyesuaikan: hook tetap 3 detik pertama, eskalasi dan payoff proporsional terhadap durasi total; visual tetap berubah/bergerak tiap 3-4 detik dan gaya simpel 6.11 tetap wajib.

### 6.13 Tema Horor/Mistis Lokal masuk rotasi Mode A (keputusan user 2026-12-14 13:56 WIB)
- Mulai 2026-12-15, cerita horor/mistis lokal resmi masuk rotasi Mode A, selang-seling dengan drama lokal dan komedi agar variasi ClipsBox kuat. Slot Mode A 2026-12-15 dicoba 1 episode horor lokal; preview wajib dikirim dan menunggu APPROVE sebelum dijadwalkan.
- Cerita: durasi fleksibel 55-90 detik (130-200 kata, section 6.12) sesuai kebutuhan atmosfer, tidak terburu-buru. Angkat horor lokal dekat keseharian Indonesia: ojol narik malam, kos-kosan sepi, jaga pos ronda, chat/telepon misterius tengah malam, rumah kosong, pamali/mitos setempat. Hook 3 detik pertama langsung kejadian ganjil/mencekam, ketegangan bertahap dengan detail spesifik, tutup plot twist merinding yang memicu komentar.
- Aman monetisasi: DILARANG horor klise AI, gore/darah, jumpscare ekstrem yang rawan batas monetisasi FB Pro/YouTube Shorts/TikTok. Seram lewat atmosfer, sugesti, dan twist, bukan kekerasan grafis.
- Visual tetap gaya 2D simpel 6.11 persis Pos Ronda/APK WA: front-facing, skala badan konsisten, fokus ekspresi curiga/merinding/keringat dingin/kaget/pucat. Atmosfer lewat palet malam/gelap, cahaya lampu jalan/senter/layar HP, properti simpel (lorong kos, jendela gelap, pintu sedikit terbuka, chat WA aneh, jam dinding tengah malam, siluet bayangan tipis di latar). DILARANG animasi monster rumit dan close-up anatomi aneh yang abstrak.
- Voiceover horor: tempo sedikit lebih pelan, nada lebih rendah/serius/tegang, elipsis (...) untuk jeda dramatis sebelum klimaks/twist. Audio bersih -14 LUFS, AAC 48kHz stereo, tanpa BGM berhak cipta, SFX tipis relevan saja.

### 6.14 Horor wajib tayang malam + tukar slot otomatis (keputusan user 2026-12-14 13:57 WIB)
- Setiap video Horor/Mistis Lokal DILARANG tayang siang dan WAJIB slot malam 19.00 WIB (rentang terbaik 19.00-21.00 WIB; default ClipsBox 19.00 WIB kecuali user menentukan lain).
- Hari Mode A bertema Horor: tukar slot otomatis — siang Video Mode B Edukasi/Tips Keselamatan, malam 19.00 WIB Video Mode A Cerita Horor Lokal.
- Hari Mode A Drama Lokal/Komedi biasa: jadwal normal — siang Mode A, malam 19.00 WIB Mode B.
- Slot siang ClipsBox yang berlaku adalah 11.00 WIB sesuai keputusan user 2026-12-14 10:25 WIB (section 6.7), bukan 12.00 WIB, kecuali user mengubahnya lagi secara eksplisit.
- Run 2026-12-15: Mode B edukasi untuk slot siang 11.00 WIB, episode horor lokal pertama Mode A untuk slot malam 19.00 WIB; kedua preview dikirim dan menunggu APPROVE sebelum dijadwalkan. Standar cerita/visual/VO horor section 6.13 tetap berlaku penuh.

### 6.15 HOROR MURNI — standar keras semua episode horor (keputusan user 2026-12-14 14:00 WIB)
- Horor harus benar-benar horor. DILARANG KERAS ending zonk/komedi/fake-out: bukan ternyata tetangga, kucing, tukang sate, mimpi, atau prank. Konflik dan ending wajib murni mistis/gaib/mencekam yang menyisakan merinding: merasa diawasi, penampakan tak masuk akal, sosok meniru orang terdekat, fakta mengerikan yang baru disadari di detik terakhir.
- Takut dibangun psikologis dan atmosferik lewat detail kecil yang makin tidak beres: suhu dingin, lampu berkedip, pintu/jendela berubah posisi sendiri, ketukan berpola, sosok diam menatap di pojok gelap.
- Visual 2D simpel front-facing bersih, skala konsisten, bebas bug anatomi, atmosfer gelap dingin mencekam: dominasi gelap/hitam pekat, lampu kamar redup sesekali berkedip, cahaya dingin layar HP/senter di wajah pucat. Elemen uncanny: sosok gelap/bayangan tinggi mata putih menyala tipis atau siluet diam di luar jendela, ujung lorong, atau belakang punggung karakter; awal jauh hampir tak terlihat, cut berikutnya jauh lebih dekat menatap lurus ke depan. Slow zoom-in tegang ke pintu/jendela gelap atau wajah membeku ketakutan. Aman monetisasi lewat atmosfer/bayangan/ketegangan, tanpa darah/gore sadis dan tanpa monster rumit.
- Audio kunci merinding: VO pelan, berat/rendah, tenang tapi dingin, bukan cepat/cerah; jeda hening 1-1,5 detik sebelum kalimat klimaks. SFX prosedural/bebas copyright tanpa BGM berhak cipta: malam sepi/detak jam pelan di awal, ketukan pintu pelan 3 kali, derit pintu, low-frequency drone makin naik saat tegang; senyap total 1 detik tepat sebelum penampakan, lalu satu dentuman sub-bass dingin/stinger halus saat twist atau sosok terlihat.
- Format horor: 65-85 detik (150-185 kata), 1080x1920 30fps full-bleed, headline kuning atas, subtitle kuning simpel bawah aman UI, -14 LUFS AAC 48kHz stereo, wajib slot malam 19.00 WIB (6.14).

### 6.16 PATOKAN RESMI EPISODE HOROR LOKAL + slot siang 12.00 (keputusan user 2026-12-14 14:27 WIB)
- Patokan resmi eksekusi Horor Lokal adalah 'KAMAR SEBELAH KOSONG' yang di-APPROVE user 2026-12-14 (<workspace>/projects/vid_2026-12-14_horor_kamar_sebelah/horor_kamar_sebelah_final.mp4, 84,73 detik): naskah horor murni tanpa fake-out, VO pelan dingin + jeda hening sebelum klimaks, skala karakter konsisten, ending ketukan pindah ke lemari tuntas. Standar 6.13+6.15 yang terwujud di video ini wajib dipertahankan.
- Polesan wajib episode horor berikutnya (video patokan tidak direvisi): (1) teks di dalam layar HP tidak boleh mepet/terpotong pinggir kanan, beri margin aman di dalam frame HP; (2) klimaks/ending posisi sosok konsisten di satu titik agar masuk akal dan makin ngena, jangan dua manifestasi bersamaan di dua tempat kecuali memang disengaja sebagai inti twist.
- Slot siang ClipsBox diubah user menjadi 12.00 WIB mulai 2026-12-15, menggantikan 11.00 WIB di 6.7/6.14. Jadwal: normal 12.00 Mode A drama/komedi dan 19.00 Mode B edukasi; hari horor tukar 12.00 Mode B edukasi dan 19.00 Mode A horor.
- 2026-12-15: horor Kamar Sebelah Kosong sudah terjadwal 19.00 WIB; produksi pagi hanya membuat Mode B edukasi slot 12.00 WIB, preview menunggu APPROVE, jangan buat horor duplikat.

### 6.17 LABEL AI WAJIB SETIAP UPLOAD (keputusan user 2026-12-14 15:14 WIB)
- Setiap upload/schedule Reel ClipsBox WAJIB mengaktifkan "Tambahkan label AI" (Meta AI label untuk konten dibuat/diedit AI).
- facebook-cli TIDAK punya opsi label AI (dicek 2026-12-14: posts create hanya page-id/text/file/media-caption/scheduled-publish-time/privacy). Jadi setelah upload/schedule via CLI, Muse WAJIB mengingatkan user di pesan yang sama untuk mengaktifkan toggle label AI di aplikasi Facebook (Edit reel > Tambahkan label AI > Simpan), atau mengaktifkannya lewat browser bila user sudah login di browser Muse.
- Berlaku juga untuk upload ulang dan video yang sudah terjadwal: ingatkan sebelum jam tayang bila label belum aktif.
- UPDATE 2026-12-14 15:23 WIB: user login Facebook di browser Muse (akun Facebook pemilik, sesi tersimpan di profil default). Muse SEKARANG mengaktifkan label AI sendiri lewat browser: Page ClipsBox > Perencana/kalender konten (facebook.com/professional_dashboard/content_calendar) > edit postingan terjadwal > switch "Tambahkan Label AI" ON > Simpan > buka ulang editor verifikasi switch tetap ON + pratinjau "Konten AI". Terbukti berhasil untuk 2 postingan terjadwal 2026-12-14. Alur baku: schedule via CLI -> langsung aktifkan label AI via browser -> laporkan ke user sudah aktif. Ingatkan user hanya bila sesi browser kedaluwarsa/verifikasi ulang.

### 6.18 DISTRIBUSI WAJIB TIAP UPLOAD (keputusan user 2026-12-14 15:29 WIB)
- Setiap konten ClipsBox yang tayang WAJIB dibagikan ke: (1) postingan/feed Page, (2) grup-grup FB Pro tempat user member (12 grup, daftar di riwayat share Kentongan 2026-12-14), (3) Story Page.
- Urutan setelah Reel tayang: komentar follow (6.8) -> share ke grup dengan caption pendek + link reel -> share ke Story Page via browser (CLI tidak punya Story) -> laporkan ringkas ke user (grup terbit vs pending admin).
- Caption share grup: 1-2 baris hook + pertanyaan + link reel; jangan spam teks sama persis tiap grup bila bisa divariasikan ringan.

### 6.19 DIALOG KARAKTER + SUBTITLE BERSIH + SUARA SESUAI GENDER (keputusan user 2026-12-15 06.00-06.27 WIB, kasus QRIS)
- Mode B edukasi (dan Mode A bila cocok) jangan narator terus: tambahkan dialog karakter yang bicara langsung, mulut hanya bergerak pada yang sedang bicara, ekspresi berubah per emosi, gestur tangan bervariasi di momen kunci (pegang HP saat scan, kaget, cabut stiker, dll) — jangan A-pose kaku sepanjang video. Adegan penipu/antagonis harus beraksi sesuai narasi (mis. menempel stiker palsu saat penjaga lengah), bukan semua karakter berdiri senyum ke depan. Jarak karakter 2-3 orang diatur agar tangan tidak saling tembus.
- Subtitle WAJIB bersih: parser membuang semua label pembicara ("Narator:", nama karakter) dari layar. Pisahkan teks TTS vs teks subtitle: ejaan fonetik untuk TTS (mis. "kris" untuk QRIS, "kyu-ar" untuk QR) DILARANG tercetak di layar; subtitle wajib menulis bentuk benar "QR"/"QRIS". Font cukup besar/tajam di HP, posisi safe-area FB Reels minimal >=340px dari bawah, tidak menabrak kaki/sepatu karakter dan tidak tertutup caption.
- UI HP di dalam adegan wajib rapi di dalam bingkai: elemen seperti bulatan PIN tidak meluber keluar kanan; ikon larangan diletakkan di pojok/samping tombol, tidak menimpa tulisan tombol (mis. "BAYAR" harus utuh terbaca).
- Suara karakter sesuai gender asli: karakter wanita memakai TTS wanita Indonesia asli (coba id-ID-GadisNeural edge-tts dulu; bila gagal teknis di VM, pakai voice wanita Indonesia asli lain dan laporkan jujur di preview), DILARANG pitch-shift suara pria jadi wanita. Narator/karakter pria dibedakan lewat rate/pitch ringan. Pelafalan singkatan diatur di input TTS (QRIS -> "kris") tanpa mengubah subtitle.
- SFX mikro tipis relevan wajib dipertimbangkan (beep scan HP, notif error, robek/pop stiker), tetap tanpa BGM berhak cipta, mix halus sekitar -14 LUFS tidak menabrak dialog.

### Standar voiceover ElevenLabs (2026-12-15, pilihan utama)
- Voiceover utama memakai ElevenLabs (akun user terhubung; CLI <elevenlabs-cli>, tool creative_generate_speech, model eleven_v4). Voice baku: Ahmad `<voice-id-pria>` (narator/karakter pria), Vanya `<voice-id-wanita-1>` dan Widya `<voice-id-wanita-2>` (karakter wanita asli, DILARANG pitch-shift pria jadi wanita).
- Pakai timestamp per kata dari ElevenLabs untuk mengunci timing subtitle dan lip-sync persis ke audio; aturan ekspresi/tanda baca/fonetik TTS tetap berlaku, subtitle tetap bentuk benar.
- SEKALI GENERATE PER KARAKTER (2026-12-15, user keberatan approve berulang; allow-always generate belum terpasang): gabungkan SELURUH naskah satu karakter/voice dalam SATU panggilan creative_generate_speech per video, DILARANG generate per baris/per kalimat. Multi-karakter maksimal satu panggilan per karakter per video. Potong audio per kalimat/adegan dari timestamp per kata untuk timing subtitle/lip-sync. Estimate_only boleh sekali di awal bila perlu, jangan estimate berulang per baris.
- Biaya: cek estimate_only sebelum generate panjang, generations_count 1, JANGAN retry generate yang sama (kena biaya lagi). Tes acuan ~48,5 kredit per ~100 karakter.
- TTS lama (<tts-cli>) hanya fallback bila kredit ElevenLabs habis atau generate gagal; laporkan jujur di preview bila fallback dipakai.
- Audio final tetap AAC 48kHz stereo, -14 LUFS, TP <= -1,0 dB, tanpa BGM berhak cipta.

### 6.20 PELAJARAN RETENSI (data 2026-12-15, keputusan user)
- Data acuan: Kentongan 411 views, rata-rata ditonton 16 detik (28%); JANGAN KLIK FILE ITU 150 views, rata-rata 5 detik (9%). Facebook memberi tes ke non-follower, penonton cepat swipe = distribusi berhenti. Retensi awal adalah tuas terbesar.
- 3 detik pertama WAJIB konflik langsung, bukan pembuka/penjelasan/perkenalan. Penonton harus tahu bahaya/kerugian/keanehan sebelum sempat swipe.
- Twist atau perkembangan cerita baru wajib muncul di detik 10-15; informasi cerita maju tiap pergantian visual, bukan hanya gambar berganti.
- Tes durasi padat 35-45 detik untuk Mode B edukasi dan drama ringan. Horor boleh lebih panjang (55-90 detik) hanya bila tensi naik terus. Durasi fleksibel mengikuti kebutuhan cerita, jangan dipadatkan paksa sampai rusak, tapi jangan panjang tanpa payoff.
- Mode B dibuat drama konflik dulu, edukasi diselipkan di tengah/akhir; jangan terasa ceramah sejak awal.
- CTA save/share spesifik (mis. "Simpan dan kirim ke orang tua yang masih pakai WA") + pertanyaan komentar dari pengalaman penonton yang gampang dijawab; follow prompt setelah alasan komentar/save/share.
- STOP post mutualan/saling-follow di Page; fokus tiga pilar ClipsBox agar sinyal niche bersih.
- Tes slot malam 20.00 WIB (rekomendasi Facebook untuk Page) beberapa video sejenis, bandingkan retensi/engagement dengan slot 19.00 sebelum mengubah jadwal tetap. Jadwal/upload yang sudah terpasang tidak diubah sepihak.
- Nilai episode dari rata-rata watch time, persentase ditonton, completion, saves, shares, net follows — bukan views saja.

### 6.21 PROMOSI AFFILIATE SOFT-SELL — JANGAN KELIHATAN PROMOSI (keputusan user 2026-12-15 10.49 WIB)
- Video affiliate wajib terasa cerita dulu, jualan belakangan: drama utuh dengan hook konflik 3 detik pertama (6.20), produk muncul sebagai benda yang dipakai tokoh secara wajar untuk menyelesaikan masalah cerita.
- DILARANG daftar fitur jualan panjang di dialog/narasi, DILARANG CTA keras ("beli sekarang", "buruan checkout", harga/promo diteriakkan). Fitur hanya boleh terselip alami maksimal satu-dua detail yang relevan dengan adegan (mis. "sudah dicas siang tadi"), bukan katalog spesifikasi.
- Maksimal SATU kalimat santai di ujung bahwa produknya bisa dicek di produk yang ditandai di video / link di komentar. Disclosure affiliate tetap jujur tapi singkat (mis. "— link affiliate ya"), tidak diulang-ulang.
- Link pembelian langsung di video: utamakan penandaan produk resmi Facebook — Kemitraan Afiliasi Facebook untuk Shopee (Dasbor Profesional > Monetisasi > Kemitraan Afiliasi > hubungkan Shopee Affiliate; saat publish: Hasilkan Uang > Edit Tautan Produk > tempel link affiliate/pilih produk; atau menu reel "Kelola produk") sehingga banner produk bisa diklik di Reel. Syarat: 18+, Halaman/Mode Profesional, patuh Kebijakan Monetisasi Mitra, negara program Afiliasi Shopee (Indonesia termasuk). Satu Reel fokus satu produk.
- Bila penandaan produk tidak eligible/gagal dikenali: fallback link affiliate persis dari user di komentar pertama Page + kalimat ujung diganti menyebut link di komentar. Jangan posting/upload sebelum APPROVE user, termasuk untuk memasang produk.
- Klaim seller (mis. watt/garansi) tidak disebut di video soft-sell kecuali user meminta; bila disebut, wajib ditandai sebagai klaim penjual.

### 6.22 TES 3 VIDEO SEHARI 7 HARI (keputusan user 2026-12-16 15.15 WIB)
- Mulai 2026-12-17 selama 7 hari (17-23 Des 2026), ClipsBox tayang 3 video sehari: 11.30 WIB drama lokal ringan, 16.30 WIB edukasi keselamatan/penipuan, 20.00 WIB slot utama simulasi bisnis (durasi mengikuti cerita, bisa 2 menit; horor Sabtu malam menggantikan slot utama). Ini menggantikan slot 12.00/19.00 selama masa tes.
- Episode simulasi konter 2026-12-16 tetap tayang 19.00 WIB sesuai jadwal yang sudah terpasang, tidak digeser.
- Nilai per slot dari rata-rata watch time, persentase ditonton, completion, save, share, net follow. Setelah 7 hari laporkan perbandingan slot dan rekomendasi lanjut 3 video atau balik 2 video. Kualitas hook tidak boleh turun demi kuantitas; preview + APPROVE tetap wajib sebelum jadwal.
- Lampu Kuning tidak berubah: 09.00 dan 21.00 WIB full Inggris.

### 6.23 Format final 2 video sehari (user 2026-12-16 15.21 WIB, supersedes 6.22)
- Tes 3 video sehari DIBATALKAN sebelum mulai. ClipsBox 2 video sehari: 16.30 WIB + 20.00 WIB.
- Keduanya memakai trik video contoh simulasi bisnis: hook pola sama "Kamu [aksi+angka]... terus kamu... kamu sudah berhasil... tapi [masalah]", cerita/topik berbeda tiap video, tangga masalah-solusi, twist akhir, pertanyaan penutup. Hook tetap kuat, konflik 3 detik pertama.
- Palet terang cerah, tidak dark. Durasi mengikuti cerita, bisa 2 menit. Voice ElevenLabs Ahmad ekspresif. Engine stickman 3D toon via Antigravity.
- TIDAK ADA HOROR kecuali malam Jumat (Kamis malam): slot 20.00 malam Jumat diganti horor murni; hari lain jangan buat horor.
- Preview + APPROVE tetap wajib sebelum jadwal/publish.
- Durasi format simulasi: WAJIB lebih dari 1 menit, MAKSIMAL 2 menit (user 2026-12-16 15.22 WIB).

### 6.24 Anti-same-video novelty rule (user 2026-12-16 15.44 WIB)
- User suka hook pola contoh, tapi MENOLAK video yang isinya sama seperti video pertama. Hook sama, isi WAJIB beda.
- Dilarang mengulang urutan beat yang sama berurutan: sewa -> modal -> ramai tipis -> hampir nyerah -> tambah layanan -> tambah produk -> risiko -> rekap -> twist X bayar sewa -> pertanyaan. Itu sudah dipakai konter + warkop; warkop tidak ditayangkan berdekatan karena terlalu mirip.
- Rotasi perangkat cerita tiap episode: hampir bangkrut flashback, duel kompetitor, krisis harga bahan, satu pelanggan mengubah bisnis, pilihan A vs B, challenge 30 hari dengan kalender, bongkar struk/biaya tersembunyi, jebakan omzet vs untung, ambil alih usaha keluarga, lokasi salah lalu pindah.
- Twist dirotasi, tidak selalu "X yang bayar sewa". Visual gimmick dirotasi: papan rekap, kalender, split-screen versus, struk raksasa, peta lokasi, timbangan omzet vs untung. Set, warna karakter, badge diganti tiap episode.
- Sebelum produksi, cek 2 episode terakhir: struktur tengah, twist, dan gimmick visual harus berbeda dari keduanya.

### 6.25 Larangan share grup permanen (user 2026-12-16 16.08 WIB)
- JANGAN share Reel ClipsBox ke grup FB Pro mana pun, selamanya, sampai user mengubah aturan ini. Supersedes distribusi grup 6.18.
- Distribusi setelah tayang hanya: satu komentar Page (pertanyaan spesifik + follow) dan share ke Story Page. Laporkan link, komentar, Story.
- Horor: JANGAN narasi seperti video simulasi (user 2026-12-16 16.14 WIB). Karakter bicara langsung dialog antar karakter, mulut pembicara bergerak, suara berbeda tiap karakter, ketegangan dari dialog + SFX + jeda hening, bukan narrator menjelaskan cerita.
- Semua video ClipsBox wajib ada sedikit percakapan dialog antar karakter (user 2026-12-16 16.16 WIB), bukan narasi penuh. Simulasi bisnis: narator tetap jalan, sisipkan 2-3 pertukaran dialog pendek karakter (suara sesuai karakter, mulut pembicara bergerak). Horor: dialog dominan, tanpa narasi.
- Voice: ElevenLabs token hampir habis (user 2026-12-16 16.51 WIB), pakai TTS lokal Muse (laki-laki <voice-id-tts-lokal>, perempuan <voice-id-tts-lokal>, id-ID) untuk video berikutnya sampai user bilang lain. Hemat ElevenLabs.

### 6.26 Grammar referensi simulasi rental PS5 (teardown 2026-12-16)
- Referensi Prompters ID https://www.facebook.com/reel/1109146002169832/ dipelajari sebagai grammar format saja. Teardown lengkap: `<workspace>/projects/clipsbox_reference_rental_ps5/teardown.md`; brief produksi Antigravity: `<workspace>/projects/clipsbox_reference_rental_ps5/production-brief-antigravity.md`.
- Mesin cerita: hook aksi + angka/modal + hasil pertama + masalah; lalu tangga gejala terlihat -> keputusan pemilik -> biaya keputusan -> akibat terukur -> masalah baru. Checkpoint "kamu sudah berhasil" wajib segera diikuti "tapi [masalah spesifik]", bukan janji untung kosong.
- Angka bergerak kecil ke besar: harga satuan -> hasil harian -> omzet bulanan -> potong biaya -> laba bersih -> balik modal -> twist. Rekap hanya di akhir setelah perjalanan cerita.
- Integritas angka wajib: modal awal dijembatani (peralatan + sewa/deposit + renovasi + stok/modal kerja), volume/okupansi konservatif dan hari operasional disebut, omzet/untung kotor/laba bersih/arus kas dibedakan, rumus harga x volume x hari dan modal / laba bersih direkonsiliasi sebelum VO. Angka naskah, subtitle, badge, dan papan rekap harus sama persis. Angka ilustrasi bukan janji untung.
- Jangan tiru celah referensi: modal tanpa jembatan hitungan dan asumsi okupansi/volume sempurna tiap hari. Beri penyeimbang risiko/hari sepi bila skenario ramai dipakai.
- Dialog sisipan 2-3 pertukaran pendek pada gejala, peringatan risiko, atau peluang besar. Dialog memicu keputusan berikutnya dan tidak mengulang angka narator. Hanya mulut pembicara bergerak; suara sesuai karakter/gender.
- Visual: satu set utama berevolusi, prop menjadi bukti keputusan, karakter menunjukkan gejala, badge angka menempel dekat objek dan muncul tepat saat disebut. Gerak/cut tiap 2-4 detik, palet terang, safe area Reels, punchline tidak bocor sebelum VO.
- Subtitle 1-3 kata sinkron timestamp, highlight angka/konflik, tanpa label pembicara dan tanpa ejaan fonetik TTS di layar.
- Anti-copy: dilarang memakai topik rental PS5 + cafe, kalimat, urutan beat persis, angka/biaya, karakter/set/prop, atau twist makanan mengalahkan bisnis inti dari referensi. Hook grammar boleh sama; isi, perangkat cerita, twist, dan gimmick visual wajib beda dari referensi dan dua episode terakhir (6.24).
### 6.27 Slot tayang baru (user 2026-12-16 17.23 WIB)
Slot ClipsBox digeser dari 16.30+20.00 menjadi **12.00 WIB + 19.00 WIB**, berlaku mulai 2026-12-17 (video 2026-12-16 yang sudah tayang/terjadwal tidak diubah). Malam Jumat slot 19.00 jadi horor. Laundry revisi target 2026-12-17 12.00, horor gerobak 2026-12-17 19.00, tetap nunggu APPROVE.

### 6.28 Horor warna film + narator (revisi user 2026-12-16 21.11 WIB, APPROVE 21.29 WIB)
- Supersedes aturan horor dialog-dominan tanpa narator (6.25) dan palet gelap/hitam pekat untuk episode horor berikutnya, kecuali user bilang lain.
- Warna seperti film: malam biru-teal kaya, lampu hangat oranye kontras teal-orange, bayangan berwarna bukan hitam pekat, grain + vignette halus. Semua set dan karakter wajib terbaca jelas; jangan gelap warna hitam.
- Voice: narator + dialog karakter. Narator membuka dan menjahit adegan, karakter tetap ngobrol langsung, hanya mulut pembicara bergerak, suara sesuai gender asli, TTS lokal. Bukan narasi penuh tanpa dialog, dan bukan dialog murni tanpa narator.
- Patokan: revisi horor gerobak bakso 96,4 detik, terjadwal 2026-12-17 19.00 WIB, -14,15 LUFS / TP -1,40, label AI ON terverifikasi.

### 6.29 ANTI-TEMPLATE / ANTI-INAUTHENTIC (user 2026-12-17 23.04 WIB, "Lu atur biar aman")
- Prinsip: format boleh konsisten, isi dan cara bercerita tidak boleh template. Supersedes keharusan hook pola sama di 6.23: pola "Kamu [aksi+angka]... kamu sudah berhasil... tapi [masalah]" hanya salah satu varian, WAJIB dirotasi dengan hook lain (dialog pelanggan pembuka, POV karyawan, flashback hampir bangkrut, duel kompetitor, pilihan A vs B, challenge kalender, bongkar struk, satu pelanggan mengubah usaha, negosiasi, kesalahan kecil jadi masalah besar). Jangan pakai struktur/hook yang sama dua episode berurutan.
- Rotasi wajib tiap episode terhadap 2 episode terakhir: struktur cerita, urutan hook, perangkat cerita/device, twist, ending, set, gimmick visual, badge, dan komposisi thumbnail/judul. Thumbnail tidak boleh semua angka besar + ekspresi sama + komposisi sama.
- Karakter berulang konsisten: beri nama, sifat, relasi, dan ciri visual tetap pada karakter inti ClipsBox agar penonton mengenali channel; karakter pendukung boleh berganti. Suara tiap karakter konsisten dan sesuai gender asli.
- CEK 5 PERTANYAAN TEMPLATE sebelum render (catat jawaban di metadata/naskah episode): (1) struktur/cerita sama hanya ganti nama? (2) orang lain bisa dapat konten sama dengan satu prompt generik? (3) 20 thumbnail/judul terakhir dijejerkan terlihat sama? (4) nama Page diganti creator lain penonton tidak sadar? (5) voice/karakter generik sama seperti channel lain? MAKSIMAL 2 jawaban "ya". Bila 3+ "ya", DILARANG render: ubah struktur/hook/device/twist/ending/thumbnail dulu sampai maksimal 2.
- Hindari clickbait/manipulatif: judul/thumbnail/caption tidak melebihkan isi, tidak berita/bencana palsu, tidak memancing takut/duka palsu. Simulasi bisnis adalah cerita ilustrasi, bukan janji untung dan bukan nasihat keuangan/investasi/pajak personal. DILARANG AI persona profesional (dokter/akuntan/pengacara/penasihat keuangan) memberi nasihat.
- Simpan naskah, catatan ide, skor cek template, dan proses produksi tiap episode sebagai bukti orisinalitas. Label AI, distribusi komentar+Story, larangan share grup, jadwal, dan gerbang APPROVE tidak berubah.
