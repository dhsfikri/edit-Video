---
name: generate-video
description: Jana video AI (AVG Bot / Muse 2.0) untuk iklan dan video lakonan, contohnya Pak Qu, dari idea, skrip dan prompt sampai semakan hasil, sambung klip dan logging. Guna bila Sir minta jana / generate video, buat prompt video, betulkan video AI, sambung video, atau rancang video ads dengan watak AI. Untuk edit selepas jana guna skill tiktok-edit; thumbnail guna tiktok-thumbnail.
---

# Skill: Generate Video AI — Sir Dharma

**Versi:** 1.1 (2026-12-31)
**Changelog:**
- 1.1 — Keputusan Sir: placement dijana AI tak natural. Produk ditampal masa edit, bukan dijana.
- 1.0 — Versi pertama, dari PAKQU01–04.

> **WAJIB baca `LOG.md` dulu** (apa jadi, apa tak jadi) sebelum tulis prompt.
> **WAJIB tambah rekod dalam `LOG.md`** selepas setiap kali jana, berjaya atau gagal.

## Peraturan WAJIB
1. **Jana hanya bila Sir cakap "jana" dengan jelas** untuk skrip yang Sir dah tengok. "Boleh try", "cuba panjangkan" atau idea baru = ubah skrip sahaja.
2. Beritahu kos sebelum jana. Satu jana pada satu masa: semak hasil dulu, baru jana yang berikutnya.
3. Jangan kata video siap sebelum `get_job` tunjuk `done` **dan** fail dah dimuat turun serta disemak.
4. Lapor terus apa yang salah pada hasil, termasuk silap sendiri.
5. Nombor MAL: jangan bangkitkan (arahan Sir).
6. Pematuhan: tiada tuntutan seksual, merawat penyakit atau kerap kencing pada produk; tiada watak AI yang jadi bertenaga selepas ambil produk; tiada testimoni rekaan. Label kandungan AI dihidupkan masa post.

## Aliran kerja
### 1. Angle → skrip
- Tentukan funnel: TOFU = pain (boleh tanpa produk), MOFU = produk/bahan, BOFU = offer. Rujuk `templates/struktur-video-ads.md` dan `briefs/*PAKQU_*`.
- Ciri yang Sir terima: situasi harian yang orang kenal, lawak selamba, punchline di hujung. Yang ditolak: sedih, perlahan, boleh diagak, terlalu banyak info.
- **10 saat pertama paling penting:** pain dan benda paling kelakar masuk di sini. Headline mesti terus sampai kepada isu.
- Satu CTA sahaja, guna ayat Sir. Satu lokasi, atau perpindahan yang masuk akal.
- Bentang skrip ikut saat (siapa · ayat · visual) + kos. Tunggu "jana".

### 2. Kira muatan sebelum prompt
- **Banyak giliran bercakap = risiko suara tertukar.** Sasaran **≤ 6 giliran** satu klip, **≤ 3** untuk babak akhir (punchline/CTA). Lebih daripada itu, bahagi dua klip dan guna `extend`.
- Jumlah ayat jangan terlalu sikit: 29 patah perkataan dalam 20s terasa kosong.
- Tajuk, subtitle, butang dan angka: tambah masa **edit**, jangan minta AI tulis.

### 3. Pilih mode (Muse 2.0)
| Situasi | Mode |
|---|---|
| Tiada produk, **atau produk sekadar placement** | `t2v`, tanpa paket dalam prompt; tampal paket masa edit (bahagian 8) |
| Orang mesti pegang/hulur produk | `i2v` + **gambar paket sebenar** `projects/PAKQU02/rujukan/sachet-pakqu.jpg` (dikecilkan 160px, data URI) |
| Sambung/betulkan separuh akhir dengan pelakon sama | `extend` + `source_job_id` (sumber ≤ 30s; fail siap = klip asal + sambungan) |
| `r2v` (rujukan video) | **Elak untuk produk**; paket dan muka pernah lari |

Tetapan biasa: 9:16, 720p, 15–30s. Semak harga semasa dengan `list_models` (setakat 2026-12-31: 5 kredit = RM0.50 sejana).

### 4. Tulis prompt
Mula dari `prompt-template.md`. Simpan dalam `projects/<ID>/prompt.md` sebelum jana. Senarai semak:
- [ ] Setiap watak: umur, baju, jenis suara; muka/baju sama setiap shot
- [ ] **Satu shot = satu orang bercakap**; tulis siapa TIADA dalam shot
- [ ] Nama penutur ditulis sebelum setiap ayat (`WIFE says: "..."`)
- [ ] Panggilan khas dikunci ("bang" hanya isteri sebut)
- [ ] CTA dan punchline dipisahkan dengan shot baru + senyap
- [ ] Sebutan perkataan susah (KL, Safed Musli, Pak Qu = "Pak Ku")
- [ ] Placement: JANGAN tulis produk dalam prompt; tinggalkan ruang kosong untuk tampal (bawah kiri, atas y 1440)
- [ ] Kalau dipegang: tiada orang makan/buka; tak jadi frame pertama
- [ ] Kedudukan pemandu kanan, loghat Malaysia bukan Indonesia, tiada muzik/teks
- [ ] Semak skrip lawan prompt baris demi baris: tiada ayat hilang, tertukar atau berulang

### 5. Jana dan muat turun
`get_credit` → `generate_video` → simpan job id dalam prompt.md → `get_job` (biasanya 3–8 minit, pernah 19 minit) sampai `done`.
Muat turun terus ke scratchpad: `https://avgbot.io/media/<job_id>.mp4`. **Fail dipadam 48 jam selepas siap.**
Gagal (penapis / model bermasalah / lama sangat) → kredit dipulangkan; sahkan `refunded: true` sebelum lapor kos.

### 6. Semak hasil (WAJIB sebelum edit)
```bash
python3 -I pipeline/semak_jana.py <src.mp4> <folder>
```
Lihat semua `s*.png` dan `transkrip.txt`, kemudian semak setiap ayat:
1. **Ayat:** lengkap, ikut susunan, tak bercampur.
2. **Suara:** nada (Hz) padan dengan penutur. Rujukan PAKQU04: suami ~120–170, isteri ~210–280, anak ~340.
3. **Mulut:** orang yang bergerak mulut memang penutur ayat itu. Transkrip betul **tak bermakna** orangnya betul.
4. **Paket:** warna, muka bersongkok, "PAK QU", bilangan satu, nampak masa CTA.
5. Muka/baju sama, jari betul, tiada teks pelik.
Whisper sahaja tak cukup untuk nama herba: minta Sir dengar pada saat yang disebut.

### 7. Bila ada yang salah
| Masalah | Tindakan |
|---|---|
| Separuh awal elok, hujung rosak | Simpan yang elok, `extend` hujung dengan ≤ 3 giliran |
| Satu dua ayat rosak, jalan cerita masih jelas | Potong masa edit |
| Suara/mulut tertukar pada ayat penting | Jana semula dengan shot berasingan |
| Paket salah | Jangan guna shot itu; crop atau jana semula dengan `i2v` |
| Tulisan kecil paket pecah pada gambar pegun | Tampal dari gambar sebenar (`projects/PAKQU02/thumb_frame.py`) |

### 8. Edit → hantar → simpan
1. Salin `projects/PAKQU04/build.py` sebagai asas: `prep` → `pipeline/cut.py` → `final` → `motion/overlay-produk` → `pipeline/compose.py`. Peraturan lain ikut skill `tiktok-edit`.
   - **Tampal produk:** gambar paket sebenar, keluar hanya bila disebut dan masa CTA, tak tutup muka. Video lama yang ada paket AI: crop paket keluar dulu.
2. QC: `pipeline/safezone_qc.py`, -14 LUFS, butang/subtitle tak tutup muka atau paket.
3. Hantar **draf**; final selepas Sir setuju. Kemudian thumbnail (`tiktok-thumbnail`, `theme` Pak Qu).
4. Drive folder "Video Ads Pak Qu" (id dalam `CLAUDE.md`): fail > ~7 MB ditolak connector → upload salinan `_ringan.mp4` (~1540 kbps, 2-pass) + thumbnail; fail penuh dihantar dalam chat.
5. Kemas kini `LOG.md`, `briefs/`, commit dan push.

## Kemas kini skill
Pengajaran baru yang berulang → masukkan ke sini, naikkan versi + changelog. Perubahan besar → brief Sir dulu.
