"""Tukar index.html (draf penuh) kepada bcl.html (versi bersih untuk form BCL)."""
import re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = "https://platform-bcl.bsb-cdn.com/media/2027/01/inline-image-"
URL = {"G1":"bHCCXTJs-6b3732a960cab.jpg","G2":"Y8WKpH8k-6b3732ab19bab.jpg","G3":"newKVjCR-6b3732acc19d5.jpg","G4":"vj28x1p3-6b3732ae9c046.jpg","G5":"m0VUBoF8-6b3732afd2c79.jpg","G6":"Nw3KFShR-6b3732b11f197.jpg","G7":"pPmqLVbP-6b3732b24ec89.jpg","G8":"J2TNAAOL-6b3732b38bd35.jpg","G9":"pLUl7r5N-6b3732b4b9cae.jpg","G10":"0SOhglap-6b3732b5e23d2.jpg","pek":"aKeHgb7r-6b3732e9450bf.webp"}
s = open("index.html").read()
info = {k:(n,r) for k,n,r in re.findall(r'^  (\w+):\{src:"[^"]*",n:"([^"]*)".*?r:"([^"]*)"', s, re.M)}
def rx(p, b, n=1):
    global s
    s, c = re.subn(p, b, s, flags=re.S); assert c >= n, p
# gambar jadi statik; yang belum ada dibuang
def slot(m):
    k = m[3]
    if k not in URL: return ""
    c = ((m[2] or "") + " slot").strip()
    return f'<{m[1]} class="{c}" style="aspect-ratio:{info[k][1].replace(":","/")}"><img src="{B+URL[k]}" alt="{info[k][0]}"{"" if k=="G1" else " loading=lazy"}></{m[1]}>'
s = re.sub(r'<(div|figure)(?: class="([^"]*)")? data-g="(\w+)"></\1>', slot, s)
s = s.replace("img/pek.webp", B+URL["pek"])
# nota draf, S7, S8 dan item dokumen dibuang
rx(r'<section data-perlu="S8">.*?</section>\n\n', ""); rx(r'<section class="teal" data-perlu="S7">.*?</section>\n\n', "")
rx(r'<section id="senarai".*?</section>\n\n', ""); rx(r'<div class="bar" data-draf>.*?</div>\n', "")
rx(r'    <li><b>Dokumen yang boleh disemak</b>.*?</li>\n', ""); s = s.replace("semak tiga benda ni dulu", "semak dua benda ni dulu")
s = s.replace("Harga dan bonus ikut sheet Sir, belum disahkan.", "Draf: harga dan bonus belum muktamad.").replace(' data-draf', "")
# tetapan dan skrip ringkas (pixel diurus dalam tetapan BCL)
rx(r'<meta name="claude:search".*?>\n', "")
rx(r'<script>\n/\* ===== TETAPAN.*?</script>', '''<script>
/* ===== TETAPAN ===== whatsapp contoh "60123456789", kosPos contoh "8" */
const TETAPAN = { whatsapp: "", mesej: "PQTENAGA", kosPos: "" };
</script>''')
rx(r'  const butang =.*?(?=  // WhatsApp)', "")
s = s.replace("Draf: nombor WhatsApp belum diisi. Mesej nanti: ${a.dataset.mesej || T.mesej}", "Nombor WhatsApp belum dimasukkan.").replace("papar(`Nombor WhatsApp belum dimasukkan.`)", 'papar("Nombor WhatsApp belum dimasukkan.")')
# CSS draf
for p in [r'(?m)^\.slot\.kosong\{.*?\n', r'(?m)^\.slot b\{.*?\n', r'(?m)^\.salin\{.*?\n', r'(?m)^\.tag\{.*?\n', r'#senarai.*?(?=\.lekat\{)', r'\.bar\{.*?\n\.bar a.*?\n', r'\.herba \.kosong\{[^}]*\}', r'\.kulit>\.kosong[^{]*\{[^}]*\}', r'\.tiga \.slot\.kosong\{[^}]*\}', r'\.tiga \.slot span.*?\}', r'\.tiga \.salin\{[^}]*\}', r'\.kulit \.tag\{[^}]*\}', r'/\* kotak gambar \*/\n']:
    rx(p, "")
s = s.replace("</style>", "/* Borang bayaran BCL disembunyikan; padam baris ini bila perlu. */\n#bcl-payment-form{display:none!important}\n</style>")
s = re.sub(r"\n\s*\n+", "\n", s)
open("bcl.html", "w").write(s)
