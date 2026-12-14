// VLOG DILA #01 — data animatic. Masa VO = ANGGARAN (skrip draf). Selepas VO Dila sampai,
// kemas kini `vo` ikut word timestamps sebenar (faster-whisper) dan anjak babak ikut keperluan.
window.VLOG = {
  duration: 71,
  series: "VLOG DILA",
  episode: "01",
  maxWords: 4,
  hideBadge: [[57.3, 71.1]],

  // Kad KLIP (mod animatic) — rakaman yang perlu untuk setiap babak
  scenes: [
    { n: 1, start: 0, end: 6, emo: "🚆", bg: "linear-gradient(160deg,#1d4e89,#0f2a4a)",
      label: "Dila &amp; Kak Ain di platform / tren ETS masuk stesen (shot paling menarik)" },
    { n: 2, start: 6, end: 18, emo: "🏢", bg: "linear-gradient(160deg,#5b4b8a,#2a2145)",
      label: "Dila habis kerja, tempah Grab dalam phone, masuk kereta" },
    { n: 3, start: 18, end: 32, emo: "🚗", bg: "linear-gradient(160deg,#3d4a57,#1a2028)",
      label: "Jalan jem + hujan dari tingkap kereta (wiper, lampu brek)" },
    { n: 4, start: 32, end: 44, emo: "🧭", bg: "linear-gradient(160deg,#7a4a1f,#3a220c)",
      label: "Dalam KL Sentral: tengok papan tanda, pusing cari jalan, tanya orang" },
    { n: 5, start: 44, end: 57.5, emo: "🤝", bg: "linear-gradient(160deg,#1f6b4a,#0c3322)",
      label: "Orang tolong tunjuk jalan, senyum, Dila &amp; Kak Ain naik tren" },
    { n: 6, start: 67, end: 71, emo: "📍", bg: "linear-gradient(160deg,#8a6d1f,#3d2f0a)",
      label: "Sampai Stesen Kuala Kangsar (papan nama stesen)" },
  ],

  chapters: [
    { start: 6.2, end: 17.8, ic: "🏢", t: "Habis kerja", s: "cari Grab sendiri" },
    { start: 18.2, end: 31.8, ic: "🌧️", t: "Jumaat, cuti Sultan Selangor", s: "jem + hujan" },
    { start: 32.2, end: 43.8, ic: "😵", t: "Sesat di KL Sentral", s: "dah lama tak turun sini" },
    { start: 44.2, end: 57.3, ic: "🤝", t: "Warga sini friendly", s: "penat terus hilang" },
  ],

  // Kad laluan Grab Jenjarom → KL Sentral (kereta bergerak; perlahan masa jem)
  route: {
    start: 7.0, end: 33.6, slowAt: 18.5,
    legs: [[7.6, 17.4, 0.42, "power1.inOut"], [18.5, 31.6, 0.86, "none"], [32.0, 33.0, 1, "power2.out"]],
  },
  rain: { start: 18.0, end: 32.2 },

  pops: [
    { e: "❓", x: 160, y: 620, t: 34.6, end: 43.7 },
    { e: "❓", x: 700, y: 560, t: 35.1, end: 43.7, wob: -10 },
    { e: "🤔", x: 430, y: 760, t: 36.4, end: 43.7 },
    { e: "⬅️", x: 140, y: 880, t: 38.4, end: 43.7, wob: 4 },
    { e: "➡️", x: 720, y: 880, t: 38.9, end: 43.7, wob: -4 },
    { e: "😊", x: 700, y: 780, t: 45.0, end: 57.3 },
    { e: "💚", x: 180, y: 800, t: 45.6, end: 57.3, wob: -8 },
    { e: "🚆", x: 450, y: 880, t: 54.6, end: 57.3, wob: 3 },
  ],
  callouts: [
    { t: 32.9, end: 35.6, x: 90, y: 1000, ic: "✓", text: "Sampai KL Sentral" },
    { t: 46.6, end: 57.3, x: 90, y: 520, ic: "😊", text: "Semua senyum" },
    { t: 49.2, end: 57.3, x: 90, y: 640, ic: "🤝", text: "Sudi tunjuk jalan" },
  ],

  // Peta ETS penuh skrin (utara = atas). Laluan: KL Sentral → Rawang → Tanjung Malim → Ipoh → Kuala Kangsar
  map: {
    start: 57.3, end: 67.2,
    path: [[440, 1300], [425, 1225], [410, 1150], [425, 1070], [450, 990], [445, 900], [425, 820], [430, 740],
           [450, 680], [420, 615], [350, 560]],
    stations: [
      { name: "KL SENTRAL", x: 440, y: 1300, big: true },
      { name: "Rawang", x: 410, y: 1150 },
      { name: "Tanjung Malim", x: 450, y: 990 },
      { name: "Ipoh", x: 450, y: 680 },
      { name: "KUALA KANGSAR", x: 350, y: 560, big: true },
    ],
  },
  arrive: { start: 67.2 },

  // [mula, tamat, ayat] — VO Dila (anggaran masa)
  vo: [
    [0.3, 5.7, "First time naik ETS ke Kuala Kangsar… tapi sebelum sampai stesen pun dah macam-macam jadi."],
    [6.2, 17.8, "Hari tu habis kerja baru nak cari Grab, dari Jenjarom nak ke KL Sentral. Biasanya abang yang hantar, tapi kali ni abang pun ada kerja, tak sempat. So kena usaha sendiri. Kak Ain tunggu kat sana."],
    [18.2, 31.6, "Dah la hari Jumaat, cuti Sultan Selangor. Orang ramai dah mula balik kampung, jalan jem macam biasa. Lepas tu hujan pulak. Dalam kereta tu dah risau, sempat ke tak ni…"],
    [32.2, 43.6, "Sampai KL Sentral, boleh pulak sesat. Dah lama sangat tak turun sini, semua nampak lain. Pusing sana, pusing sini, tanya orang pun…"],
    [44.2, 57.2, "Tapi lepas semua tu, yang best kat sini, orang dia friendly sangat. Bila tanya, semua senyum dan tolong tunjukkan. Penat tu terus hilang. Okay, sekarang naik tren dulu. Jom ke Kuala Kangsar!"],
  ],
};
