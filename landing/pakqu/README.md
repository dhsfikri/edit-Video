# Landing page Pak Qu (segmen Tenaga Harian)

`index.html`: page statik versi 2, gaya poster. Di bahagian atas fail:
- `TETAPAN`: nombor WhatsApp, keyword chatbot, pixel. `draf: false` buang semua nota draf, kotak kosong, dan bahagian S7/S8 yang tiada gambar.
- `GAMBAR`: 18 tempat gambar (G1-G10 generate, S1-S8 gambar sebenar) bersama prompt. Isi `src` bila gambar siap, contoh `img/G1.jpg`.

Jana G1 dahulu. G3, G4, G9 dan G10 guna G1 sebagai rujukan muka.

Jangan reka dokumen KKM, Halal, makmal atau testimoni (S6, S7). Harga (disahkan): cuba 2 kapsul RM20, 1 pek RM80, 2 pek RM120, 3 pek RM150, semua pos percuma.

`bcl.html` ialah versi bersih (tanpa kotak kosong dan nota gambar) dalam form BCL 29052 (`/form/pakqu-tenaga`, Disabled tetapi link masih boleh dibuka). Jana semula dengan `python3 buat-bcl.py`, kemudian hantar ke BCL.

Butang "Masa bersama pasangan" hantar keyword `PQLELAKI`; butang lain `PQTENAGA`.

G1 dah siap (AVG Bot, model muse, 5 kredit). `rujukan/G1-asal.webp` ialah gambar penuh untuk rujukan muka G3, G4, G9 dan G10. `img/pek.webp` ialah pek sebenar yang dipotong dari frame video; bahagian tepi yang dilindungi ibu jari dibaiki.

G2, G3 dan G10 dah siap (5 kredit setiap satu). Rujukan muka yang dihantar kepada AVG Bot: `rujukan/muka-G1.webp`.

G4 hingga G9 dah siap. Semua 10 gambar generate lengkap; yang tinggal S1, S2, S4-S8 (gambar sebenar).
