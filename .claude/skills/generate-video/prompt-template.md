# Template prompt (Muse 2.0)
Ganti `<...>`. **Produk placement: buang perenggan PRODUCT, guna `t2v`, tampal paket masa edit** (placement AI tak natural). Prompt penuh yang pernah diguna: `projects/PAKQU02|03|04/prompt.md`.

## A. Klip utama (t2v / i2v, sasaran ≤ 6 giliran)
```
Hyper-realistic vertical 9:16 video, <30> seconds, looks like a real scene shot on a cinema camera. <Lokasi, masa, situasi>. Deadpan comedy: everyone is serious, nobody laughs. Natural skin texture, pores, light sweat, real fabric, <cahaya>, slight handheld movement.

PRODUCT: @Image1 is a small flat turquoise sachet. Keep its exact colour, shape and printed design. Exactly one sachet, standing upright <di mana>, front facing the camera. It is a prop only: nobody holds it, opens it or says its name. Do not use @Image1 as the first frame or as the background.

CHARACTERS (same faces and clothes in every shot):
- <WATAK A>: <umur, badan, rambut, baju>. <jenis suara>.
- <WATAK B>: ...

All dialogue in casual Malaysian Malay with a Malaysian accent, not Indonesian. Only the named person speaks and moves the lips; everyone else keeps the mouth closed. Say each line exactly once, quick natural pace, no long pauses.

[0-2.5s] Close-up of <A> ALONE, <B> is not in this shot. <aksi>. <A> says: "<ayat>"
[2.5-5s] Cut to a close-up of <B> ALONE. <B> says: "<ayat>"
...

DIALOGUE RULES: there are exactly <N> spoken lines, in this order. Never repeat, merge, shorten or swap a line. The voice always comes from the person whose face is on screen. <Perkataan khas> is only ever said by <A>.

PRONUNCIATION: "Safed" is "SAH-fed", ending in a clear D. "Musli" is "MOOS-lee". "KL" is "kay-el". "Pak Qu" is "Pak Ku".

AUDIO: clear close dialogue, light <ambience>. No music.

AVOID: on-screen text, subtitles, other logos or brand names, readable signboards or number plates, extra sachets, extra fingers, changing faces or clothes, extra people, laughing, exaggerated acting, anyone swallowing or holding the product.
```
Perenggan PRODUCT hanya untuk video yang orang memang pegang/hulur paket.
Kalau produk perlu dipegang: tukar "prop only" kepada siapa pegang, "by the edges, fingers never cover the portrait or the words PAK QU", dan tambah PRODUCT LOCK dari `projects/PAKQU02/prompt.md`.

## B. Sambungan (extend, ≤ 3 giliran, 15s)
```
Continue the same scene at <lokasi>: same <watak + baju>, same light, same realistic cinema look. <Kedudukan paket>, design unchanged. Nobody touches it.

There are only THREE speaking turns. One person per shot. Casual Malaysian Malay with a Malaysian accent. Everyone else keeps the mouth closed.

[0-2s] Close-up of <A> alone. <A>, <jenis suara>: "<ayat>"
[2-10s] Cut to <B> alone, looks straight into the camera. <B>, <jenis suara>: "<ayat + CTA>" Then closes the mouth and does not speak again.
[10-11s] Silence.
[11-15s] Cut to <C>. <C>, <jenis suara>: "<punchline>" The clip ends in silence.

Say each line exactly once. <C> never says the CTA.
AUDIO: clear close dialogue, light ambience. No music.
AVOID: on-screen text, subtitles, other logos, extra sachets, extra people, changing faces or clothes, anyone holding the product.
```
