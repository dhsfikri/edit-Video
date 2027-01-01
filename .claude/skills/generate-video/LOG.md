# LOG Generate Video
Rekod terbaru di atas. Sumber: rekod job AVG Bot, `projects/*/prompt.md`, `briefs/`.
Semua job: Muse 2.0, 9:16, 720p.

## Format rekod (salin)
```
### <tarikh> <ID> jana <n> — ✅ JADI / 🟡 SEBAHAGIAN / ❌ TAK JADI
Job: <id> · mode · saat · kredit (dicaj/dipulang)
Ubah dari sebelum: ...
Jadi: ...
Tak jadi: ...
Punca (sah / anggaran): ...
Tindakan: ...
```

## Ringkasan: apa JADI
| Cara | Bukti |
|---|---|
| Gambar paket sebenar + `i2v`: **rupa** paket ikut asal (letaknya tetap tak natural, lihat bawah) | PAKQU02 jana 1, PAKQU04 jana 1–2 |
| `extend` 15s dengan 3 giliran: semua ayat, suara dan orang betul, pelakon kekal | PAKQU04 jana 3 |
| Shot seorang + tulis siapa tiada: "Adik je tak tahu" jadi betul | PAKQU04 jana 2 (0–15.7s) |
| "Dulu," + arahan mula ayat perlahan: ayat "KL ke Kelantan" lengkap | PAKQU04 jana 2 |
| Kunci satu lokasi: seluruh video kekal di tangga | PAKQU02 jana 4 |
| Gabung bahagian elok dari beberapa jana | PAKQU02, PAKQU04 final |
| Lawak selamba + punchline | PAKQU03, PAKQU04 diluluskan pada draf pertama |

## Ringkasan: apa TAK JADI
| Masalah | Bukti | Elak dengan |
|---|---|---|
| 12 giliran satu klip: suara tertukar, ayat bercampur di separuh akhir | PAKQU04 jana 1 & 2 | Bahagi klip + `extend` |
| Tambah peraturan panjang dalam prompt TIDAK menyelesaikan masalah itu | PAKQU04 jana 2 | Kurangkan giliran, bukan tambah ayat |
| **Product placement dijana AI: tak natural** (keputusan Sir). Paket berdiri sendiri, terlalu besar, sentiasa menghadap kamera | PAKQU03 placement, PAKQU04 semua jana | Jana TANPA produk, tampal gambar paket sebenar masa edit |
| `r2v` untuk kekalkan paket: songkok hilang, warna lari, kawan jadi orang lain | PAKQU02 jana 2 | `i2v` + gambar paket |
| Prompt ditolak penapis keselamatan | PAKQU02 jana 3 | Ubah prompt; bahagian yang mencetuskan tidak diketahui |
| Terlalu sikit ayat: rasa kosong | PAKQU02 jana 1 | Skrip lebih padat |
| "Safed" didengar "Safiq"/"Safet" oleh Whisper | PAKQU04 semua | Tulis sebutan; Sir dengar sendiri |
| Paket keluar dari gambar masa CTA | PAKQU03 placement | Tetapkan paket dalam shot CTA |

## Rekod penuh

### 2026-12-31 PAKQU04 jana 3 (bahagian 2) — ✅ JADI
Job: job_bBA0l_R9ocDV7SDeGP5mUg · extend dari jana 2 · 15s · 5 kredit
Ubah: 12 giliran → 3 giliran; "Kena rebus ke?" dan "Tak payah" dibuang; punchline anak selepas 1s senyap.
Jadi: semua ayat, suara dan mulut betul; paket betul; fail balik 45s (30 + 15).
Tak jadi: **placement paket atas bonet tak natural** (Sir, selepas final); "Safed" masih didengar "Safet" (ayat ini dari jana 2).
Tindakan: jana 2 (0–15.95s) + jana 3 → draf v1 → **FINAL** `20261231_sejam-dah-pancit.mp4`.

### 2026-12-31 PAKQU04 jana 2 — 🟡 SEBAHAGIAN
Job: job_2emSLFlNzMa2Os7QtVUTsQ · i2v · 30s · 5 kredit
Ubah: shot dipisahkan seorang satu, peraturan dialog, sebutan, CTA dan punchline diasingkan.
Jadi: 0–15.7s, enam ayat pertama lengkap dengan orang dan suara betul.
Tak jadi: dari 16s giliran terbalik (suami sebut "Herba la, bang", isteri sebut "Kena rebus ke?"); ayat isteri bercampur dengan ayat anak; "Nak yang lebih mudah" hilang.
Punca (anggaran): terlalu banyak giliran dalam satu klip.

### 2026-12-31 PAKQU04 jana 1 — ❌ TAK JADI
Job: job_9XQ7Y9vcmcdiMuuwoLbL0g · i2v · 30s · 5 kredit
Jadi: gambar, muka, pemandu kanan, paket sampai saat 30.
Tak jadi: "Dulu KL ke" hilang; "Adik je tak tahu" suara isteri; "Herba la, bang" mulut suami; punchline anak bertukar jadi ayat CTA; "dalam ni" tak jelas.
Silap semakan: mulut suami pada "Herba la, bang" **terlepas**, Sir yang jumpa. Sejak itu semak nada suara + gambar mulut, bukan transkrip sahaja.

### 2026-12-31 PAKQU03 versi placement — 🟡 dijana, belum diedit
Job: job_kO8TVbTrpANYG19YrdXomQ · i2v · 30s · 5 kredit
Ubah: tambah satu paket atas meja; dialog masalah ditukar kepada tidur/tenaga supaya tiada kaitan seksual dengan produk.
Tak jadi: **placement tak natural** (Sir): paket paling terang atas meja sepanjang video; terkeluar dari gambar masa CTA.

### 2026-12-31 PAKQU03 "Kawan Aku Lah" — ✅ JADI
Job: job_1fpxaxmfZPzdS2JQWj73aA · t2v · 30s · 5 kredit
Jadi: lima pelakon, jalan cerita dan CTA boleh diguna terus.
Tak jadi: "Kawan aku pun sama" disebut Din, bukan Bob (tak ganggu cerita, dikekalkan); "Jom, aku teman" kurang jelas dalam transkrip.
Tindakan: senyap dipotong 30s → 22.4s → **FINAL** `20261231_kawan-aku-lah.mp4`.

### 2026-12-31 PAKQU02 jana 4 — ✅ JADI
Job: job_5Is51NRwBOikVg9UpkDS7w · r2v (rujukan jana 1) · 25s · 5 kredit
Ubah: satu lokasi (tangga), kawan hulur paket, skrip v11a dari Sir.
Jadi: Sir pilih video ini untuk diedit. Ini satu-satunya `r2v` yang diterima; jangan jadikan bukti `r2v` selamat untuk paket.
Tak jadi: tulisan kecil paket pecah bila dibesarkan (dibaiki pada thumbnail).
Tindakan: senyap dipotong → 19.25s, B-roll herba dari jana 2 → **FINAL** `20261231_pakqu-baru-35-kot.mp4`.

### 2026-12-31 PAKQU02 jana 3 — ❌ TAK JADI (ditolak penapis)
Job: job_6arrlDCptWArop3yKKXDUw · r2v · 30s · 5 kredit **dipulangkan**
Ralat: "Prompt atau media ditolak oleh penapis keselamatan."
Silap proses: dijana tanpa Sir cakap "jana".

### 2026-12-31 PAKQU02 jana 2 — ❌ TAK JADI
Job: job_87sTnZZrK4zGfqI8x146Lg · r2v (rujukan jana 1) · 30s · 5 kredit
Tak jadi: songkok pada paket hilang, warna gelap berkilat, tulisan hilang, kawan jadi orang lain, beberapa ayat hujung tersilap.
Punca (anggaran): `r2v` tidak mengunci rupa paket.
Boleh guna semula: close-up herba, dicrop supaya paket salah tak nampak.
Silap proses: dijana tanpa Sir cakap "jana".

### 2026-12-31 PAKQU02 jana 1 — 🟡 SEBAHAGIAN
Job: job_fnY_aWonaAvp95XZn_kXdw · i2v · 20s · 5 kredit
Jadi: paket tepat, rupa macam rakaman telefon.
Tak jadi: tak cukup info, banyak ruang kosong (29 patah perkataan / 20s, senyap 7.9–11.4s).

### 2026-12-31 PAKQU01 "Cek 3 benda" — 🟡 draf v1 dihantar, belum diputuskan
Job: job_8RRpvWR7IiycZMBYP7fOKQ · t2v · 30s · 5 kredit (dijana Sir)
Jadi: satu penutur, ayat jelas.
Tak jadi: banyak senyap; dipotong supaya laju.

**Kos PAKQU02–04:** 9 cubaan, 8 dicaj = 40 kredit (RM4.00). Baki 120 → 80.

## Log perubahan skrip (keputusan Sir)
| Video | Ditolak / ditukar | Jadi |
|---|---|---|
| PAKQU02 | Hook v1 tak sampai; terlalu banyak info; meja/periuk/kerusi; "rebus-rebus" | POV tangga, "Haih... Aku ni baru 35 kot", satu lokasi, "bancuh-bancuh" |
| PAKQU03 | "Abang Penat": sedih, boleh diagak; CTA "tag kawan"; babak doktor di saat 15 | "Kawan aku lah", CTA man to man, doktor di saat 7, kiasan "enjin dah mati" |
| PAKQU04 | Hook tak punch; "4 jam baru Temerloh" tak sampai isu tenaga | "Dulu 8 jam steady. Sekarang sejam dah pancit" |

## Maklum balas Sir selepas final
- 2026-12-31: "Produk placement pun tak jadi. Placement tak natural. Kalau dengan yg sedia ada, bagi edit tampal jer." Log asal tersalah tanda placement sebagai jadi; dibetulkan. Punca dalam prompt: paket disuruh "stands upright", "front facing the camera", "clearly visible" pada setiap shot.

- 2026-12-31: untuk PAKQU05 Sir pilih watak **pegang** paket (bukan paket berdiri sendiri).
  - Jana bahagian 1, `job_6BxcablYhG31vqe_NZGtow`, i2v 18s 720p, 5 kredit, siap ±2 minit. **Jadi:** keempat-empat ayat tepat, muka/baju konsisten, paket dipegang dengan saiz betul, jari 1 kemudian 2, tamat mulut tertutup. **Kurang:** tepi paket nampak berlapis (macam lebih sekeping), tulisan kecil/"1989" pecah bila dizoom, hujung slogan ditutup jari. Menunggu penilaian Sir tentang placement.
  - Jana bahagian 2, `job_saSu7AojrEwXRrjdeL9mpQ`, 20s, 5 kredit, siap ±4 minit. `extend` tutup, jadi Sir pilih **i2v di Server 1** dengan 3 rujukan: @Image1 frame lelaki (260px), @Image2 paket (160px), @Audio1 suara dia 3.4s (ogg opus 10 kbps, 4.7 KB). **Jadi:** muka, baju, lokasi sepadan; nada suara ±160 Hz seperti bahagian 1; semua ayat ada; tarik joran + selipar nampak munasabah. **Kurang:** "Safed" berbunyi "Safiq", "baru" kurang jelas, jari tutup huruf "P" pada paket sekejap, tangan lintas muka masa CTA, dia tersenyum ±14.2s, warna joran sedikit lain.

## Log teknikal
| Isu | Penyelesaian |
|---|---|
| Kata video siap, padahal fail 404 | Semak `get_job` = `done` dan muat turun dulu |
| `extend` gagal "Model sedang bermasalah" (3 job 23s, projek lain) | Kredit dipulangkan; cuba semula kemudian. `extend` 15s berjaya |
| 30s 1080p: satu gagal "terlalu lama", satu ditolak penapis (projek lain) | Jana 720p, naikkan saiz masa edit |
| AssemblyAI tolak kunci ("Invalid API key") | Guna Whisper + nada suara |
| Upload Drive > ~7 MB ditolak | Salinan `_ringan.mp4` |
| Frame dissolve di hujung shot CTA | Pendekkan titik potong, semak frame cantuman |
| Kotak tajuk terkeluar safe zone | Pecah dua baris |
| Butang CTA kena dagu anak | Turunkan ke y 1035 |
| Bunyi draf -12.7 LUFS | Kurangkan 1.3 dB → -14.0 |
| `extend` ditolak `party_server` (2027-01-01, PAKQU05 bahagian 2, dua cubaan, 0 kredit): mod ini hanya di Server 2, dikhaskan untuk Muse Party | Tunggu acara tamat dan cuba semula (klip sumber disimpan 48 jam). `t2v`/`i2v` 9:16 masih jalan di Server 1 |
| Grafik edit: teks lebar bertindih paket yang dipegang (PAKQU05) | Hadkan sari kata 2 perkataan, x 60–590, masa paket di kanan |
| Frame pertama overlay tunjuk semua teks serentak | Sembunyi dengan `gsap.set`, bukan `tl.set(...,0)` |
| Render HyperFrames mati bila dijalankan dengan `&` dalam satu arahan | Jalankan sebagai tugas latar sendiri |
