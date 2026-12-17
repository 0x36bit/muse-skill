---
name: video-clipper
description: Pipeline DIY memotong video YouTube panjang/podcast jadi Shorts 45-60 detik gaya editorial Lampu Kuning standar V4 (transkrip yt-dlp, kandidat viral, render transformative anti reused content). Gunakan untuk semua permintaan clipper/klip podcast jadi Shorts.
---

# Video Clipper DIY

Skrip: `<workspace>/video-clipper/clipper.py` (font V4 di `<workspace>/video-clipper/fonts/`).
Channel tujuan: Lampu Kuning (YouTube Shorts). **Gerbang wajib: kirim preview + kandidat ke user, jangan upload sebelum APPROVE eksplisit.**

## Alur 3 tahap

### 1. Ambil transkrip ringan
```
python3 <workspace>/video-clipper/clipper.py transcript <url> --out <workspace>/video-clipper/work/<slug>
```
- yt-dlp ambil subtitle resmi/auto-sub ber-timestamp (json3/vtt, bahasa `id,en`) tanpa download video penuh.
- Parser membuang duplikat auto-sub bergulir, hasil `transcript.json` + `transcript.txt`.
- Fallback transkripsi lokal (whisper/faster-whisper) **belum aktif**: tidak terinstall di VM (cek 2026-12-14). Kalau video sumber tidak punya subtitle sama sekali, laporkan ke user dan tawarkan install faster-whisper (model kecil) atau ganti sumber — jangan install besar diam-diam.

### 2. Kandidat momen viral 45-60 detik
```
python3 <workspace>/video-clipper/clipper.py candidates <work>/transcript.json
```
- Jendela geser berbasis kalimat utuh (tidak potong tengah kalimat), skor transparan: kata hook di kalimat pertama, pertanyaan pembuka, jumlah angka/data, punchline penutup pendek, tempo bicara.
- Output 1-3 kandidat tidak tumpang tindih: timestamp + hook + punchline + alasan (`candidates.json`).
- Ini alat bantu; Muse tetap membaca transkrip kandidat dan menilai cerita utuh (hook 3 detik, tengah argumen/angka, penutup tajam) sebelum merekomendasikan. Tampilkan daftar ke user untuk dipilih, kecuali user bilang langsung render #1.

### 3. Render transformative standar V4 (anti reused content)
```
python3 <workspace>/video-clipper/clipper.py render <url> --start <dtk> --end <dtk> \
  --title "<hook maks 2 baris>" --transcript <work>/transcript.json --out <work>/clip1 \
  [--framing crop|panel] [--crop-x 0.5]
# atau satu perintah: clipper.py all <url> --out <work> [--render 1]
```
- Download hanya segmen terpilih (`--download-sections`, maks 1080p).
- 1080x1920 30fps, tanpa progress bar. Framing `crop` = crop vertikal fokus pembicara (geser `--crop-x` 0-1 bila wajah tidak di tengah); `panel` = latar blur gelap + band 16:9 untuk dua orang/panel.
- Kotak judul hook putih maks 2 baris di area aman atas, mati saat outro.
- Overlay kartu data tiap penyebutan angka (maks 1 per 5 detik): angka besar stabilo kuning + kutipan kalimat. Muse boleh memperkaya manual (kartu tokoh/perusahaan, B-roll) bila kartu otomatis kurang — nilai tambah edit wajib terasa, dilarang potong mentah + subtitle standar.
- Subtitle V4: Plus Jakarta Sans sentence case putih + penekanan Playfair Italic putih +14% sejajar baseline, angka selalu sans, pecah 1-3 kata, pop-in <=80ms, tanpa pill abu (drop shadow saja).
- Audio asli pembicara loudnorm -14 LUFS TP -1.0, AAC 48kHz stereo, faststart.
- Outro CTA 1,8 detik: logo LAMPU KUNING + pill SUBSCRIBE->SUBSCRIBED + 1 baris teks, tanpa subtitle dobel, tanpa dead air.
- Output `clip_final.mp4` + `thumbnail.jpg` 1080x1920.

## QC wajib sebelum kirim preview
- Ekstrak frame awal/tengah/kartu data/outro, periksa sendiri: wajah tidak terpotong aneh, judul tidak nabrak wajah/teks sumber, subtitle sejajar angka sans, kartu tidak menutup wajah, outro bersih tanpa judul/subtitle sisa.
- ffprobe: 1080x1920 30fps, AAC 48kHz stereo; loudness sekitar -14 LUFS; decode penuh tanpa error.
- Cek sinkron subtitle dengan audio di 2-3 titik (timing proporsional per kata dari segmen subtitle, bukan word-level persis — laporkan jujur bila meleset).

## Keterbatasan jujur
- Skor kandidat heuristik kata kunci, bukan penilaian viral sungguhan; keputusan akhir user/Muse.
- Crop wajah masih manual (`--crop-x`), belum face-tracking otomatis; pembicara bergerak jauh bisa keluar frame — pakai `panel` bila ragu.
- Kartu data otomatis hanya dari angka di transkrip; overlay tokoh/perusahaan/B-roll masih manual.
- Render per-frame PIL di CPU VM: klip 50 detik sekitar 3 menit.
- Reused content: editing transformative mengurangi risiko, bukan jaminan lolos monetisasi; sumber yang sama berulang tetap berisiko.

## Aturan terkunci sebelum tes pertama (user 2026-12-14 19:27 WIB)
1. Bersihkan transkrip sebelum jadi subtitle: koreksi ejaan, nama brand/istilah, kapital sentence case, tanda baca; timing tetap akurat. Auto-sub mentah haram langsung render.
2. Jangan andalkan heuristik/regex saja: Tahap 2 Muse membaca langsung transkrip memilih 3 kandidat 45-60 detik hook/alur/punchline tertajam (skor kata kunci hanya alat bantu). Tahap 3 tentukan kontekstual 3-4 momen penting (angka/fakta/nama perusahaan-tokoh/kutipan tajam) untuk kartu kliping stabilo kuning, visual hidup tiap 8-12 detik.
3. Framing aman tanpa face-tracking: cek posisi pembicara segmen terpilih dulu. Satu orang stabil di tengah = crop vertikal fokus wajah, dahi/dagu tidak kepotong. Wide shot/2 orang/sering pindah kamera = jangan paksa crop, pakai layout dark editorial (frame 16:9 bersih di tengah layar gelap, judul hook putih atas, subtitle V4 bawah).

## Koreksi tes pertama -> aturan permanen (user 2026-12-14 20:09 WIB)
- Cut akhir bersih tepat setelah kata terakhir kalimat punchline, fade-out audio 50-100ms, total durasi wajib di bawah 60 detik termasuk outro.
- Subtitle tidak boleh nyangkut menggantung saat lawan bicara nyeletuk; sinkronkan timing agar hilang/berganti begitu kalimat selesai, ganti teks snappy ikut tempo bicara.
- Hindari teks dobel dengan overlay bawaan video sumber: cek overlay asli di segmen, geser kartu kita ke momen lain atau ganti teks data/ikon, jangan 3 teks identik satu layar.
- Wajib 1-2 cutaway B-roll singkat 1,5-2 detik dark moody di area panel saat contoh konkret disebut, agar tidak 100% podcast mentah dan makin transformative.

## Framing full-bleed (koreksi user 2026-12-14 20:25 WIB, contoh @BangTutorial)
- Jangan ambil gambar penuh panel 16:9. Potong/crop video vertikal full-bleed 1080x1920 fokus pembicara seperti contoh: wajah+badan atas memenuhi frame, judul hook besar di atas kepala area aman, subtitle di bawah tengah aman UI.
- Podcast 2 orang/ganti kamera: crop mengikuti pembicara yang bicara per shot (posisi crop-x beda per shot two-shot vs single), transisi mengikuti cut kamera sumber. Wajah tidak kepotong dahi/dagu, ruang kepala cukup untuk judul.
- Layout panel dark editorial hanya fallback bila crop benar-benar tidak aman.
- Podcast 2 orang: tampilkan host juga, jangan hanya tamu. Crop mengikuti arah kamera/siapa yang bicara atau bereaksi per shot (tamu bicara crop tamu, host menanggapi/celetukan crop host), agar dinamika percakapan terasa.

## Standar retensi klip (audit user 2026-12-14 20:56 WIB)
- Target padat 46-50 detik, seamless loop: tanpa outro layar hitam, potong tepat setelah kata punchline selesai utuh (jangan kepotong tengah kata).
- Banner atas pemancing penasaran, jangan bocorkan inti sebelum pembicara menyampaikan.
- Anti statis: zoom-in perlahan 100->108/112% tiap klip bicara >3 detik, punch-in 115-120% kalimat kunci, kinetic typography kata emas.
- Jump cut ketat buang filler/pengulangan/gagap dan interupsi yang memutus momentum; reaksi host pangkas ~1,2 detik.
- Subtitle posisi Y~75% aman UI bawah Shorts/Reels; nol layer teks bertumpuk.
- B-roll 2,5-3 detik terang sinematik selaras narasi + whoosh halus; SFX impact kalimat kunci; musik latar hanya bebas hak cipta/prosedural sangat tipis -26 s.d. -28 dB, vokal utama.
- Footage/B-roll tidak boleh sama antarvideo: catat sumber, video berikutnya wajib klip berbeda.
