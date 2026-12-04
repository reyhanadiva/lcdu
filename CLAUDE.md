# LCDU landing page — konteks untuk Claude Code

## Proyek
Landing page marketing LCDU (**Language Course for Da'wah dan Ummah**): kelas Bahasa Arab & Inggris online (usia 15+, sejak 2 Des 2026),
untuk dakwah dan umat, **dengan beasiswa** (bukan "nirlaba/gratis", sejak 19 Nov 2026) dari
Yayasan Taqwa Cerdas Kreatif (Alfa Centauri Schools, Bandung). Tujuan halaman: pendaftaran siswa dan donasi.
Pemilik: Bapak Reyhan (non-developer, berpikir sebagai desainer). Kode akhirnya diserahkan ke tim IT sekolah.

- Repo: `reyhanadiva/lcdu`, branch `main` → deploy otomatis ke Vercel (situs statis, tanpa build step).
- Komunikasi dengan pemilik: Bahasa Indonesia, sapa "Bapak". Setiap akhir jawaban, beri 1–2 kosakata/grammar
  bahasa Inggris level C1–C2 dengan contoh kalimat (permintaan pribadi pemilik).
- Jangan kirim screenshot ke pemilik kecuali diminta; ia mengecek sendiri di Vercel.

## Menjalankan lokal
Situs statis. Modul ES butuh server (bukan `file://`):
`python3 -m http.server 8000` atau `npx serve .` → buka `http://localhost:8000/`.
Saat mengembangkan, pakai server tanpa cache (browser menyimpan modul ES lama); jika masih basi, buka lewat `127.0.0.1`.

## Struktur
- `index.html` — seluruh halaman (CSS & JS section non-hero inline). Token warna/font di `:root` paling atas.
- `hero/hero.js` — pengendali hero: scroll → progres `p` (0..1), kursor, teks per babak; langsung memuat hero Foto
  (tanpa pemuat varian, tanpa `?hero=`, tanpa tombol pembanding — sejak sesi "Hero Foto saja").
  Visual = modul `export default { mount(container, state) → { frame(state, now), resize(), destroy() } }`.
- `hero/lentera-hd.js` — hero **Foto** (satu-satunya hero; nama berkas tetap `lentera-hd`): foto malam/fajar dari
  ChatGPT (`assets/hero/build/`, dari `tools/build-hero-images.py`), pasangan tall & wide sudah lulus `check-align.py`,
  titik cahaya di `hero/spots.json` (editor: `?edit-spots`; titik awal dari `tools/gen-spots.py`). Teks ditaruh di langit
  (`data-text="top"` statis di `<section class="hero">`).
  Cahaya babak 2 harus **masuk akal** (keputusan pemilik): hanya di sumber nyata — jendela/pintu (w), lentera arkade (a),
  tiang lampu/lentera tembok (l), lentera di tanah (g), lampu kota jauh (c) — dengan genangan cahaya di tanah, menyala
  bergelombang dari Kubah ke luar. Jangan kembali ke titik acak yang melayang.
  `supports()` → false bila aset orientasi layar belum ada.
- **Hero 3D diarsipkan** (keputusan pemilik) di https://github.com/reyhanadiva/lcdu-3d (snapshot utuh dari commit
  `b6e428e`, jalan sendiri: `/?hero=diorama`). Dihapus dari repo ini: `hero/diorama.js`, `hero/lights3d.json`,
  `assets/models/` (glb, sumber, extras), `vendor/three/` + importmap, `vendor/gsap/` (hanya dipakai 3D),
  `tools/optimize-models.mjs`, `tools/prep-model-textures.py`, `tools/make-extras.py`, dependensi gltf-transform &
  meshoptimizer. Hero kanvas lama (`lentera.js`, `scene2d.js`) dan "Mozaik" juga sudah lama dihapus.
- `tools/` — skrip Python (numpy, Pillow): `check-align.py`, `build-hero-images.py`, `gen-spots.py`;
  Node (`npm install` di `tools/`, hanya `sharp`): `build-photos.mjs`, `make-ornaments.mjs`. Lihat `tools/README.md`.
- iOS 26 Safari: elemen `position:fixed` yang menempel di tepi layar membuat Safari mengisi area status bar/toolbar dengan
  blok warna solid. Jangan pasang strip fixed di `safe-area-inset-top`.
- `vendor/lenis/` — scroll halus seluruh halaman (mati saat reduced-motion). Klik anchor ditangani sendiri di `index.html`
  supaya `scroll-margin-top` dihormati.
- `i18n/` — pilihan bahasa ID/EN/AR (lihat sesi "bahasa"); `tools/i18n-cek.py` = kunci yang belum diterjemahkan.
- `site-config.js` — **satu tempat** untuk data yang berubah: status Placement Test **per bahasa** (`placement.en.open`,
  `placement.ar.open`; `false` → "Tanya admin lewat WhatsApp" + kalimat ditutup sementara; `url` = halaman awal tes `-rule`), tautan tes & aturan Inggris/Arab, WhatsApp admin + pesan awal per tombol,
  AWG, rekening, tautan Yayasan (`yayasan.url` → https://alfacentauri.sch.id/yayasan/, dipakai `.tautan-yayasan` di
  Pengantar & footer; nama aksesibel "… (buka di tab baru)"; nama di rekening Donasi tetap teks biasa). HTML memakai `data-cfg-href`, `data-cfg-text`, `data-wa="umum|placement|konfirmasi"`; teks di HTML =
  cadangan. Tim IT bisa menggantinya dengan CMS (pertahankan bentuk objek).

### Sistem bersama setelah hero (fondasi, sesi "seluruh halaman setelah hero")
- **Satu hari belajar**: `<div class="hari" id="hari">` membungkus semua section setelah hero; di dalamnya
  `<div class="fase" data-fase="pagi|siang|sore|senja|malam">`. Tiap `[data-fase]` menimpa token `--paper --surface --ink
  --ink-soft --line --lazuardi-ink --zamrud-ink`, jadi komponen ikut berubah. Token latar: `--pagi-bg` dst. di `:root`.
  Fase tidak ikut mode gelap sistem (logo navbar/footer ikut fase). Navbar & benang membaca fase aktif lewat JS.
  Sambungan = gradasi smoothstep (OKLab) di padding atas fase berikutnya (`--sambung`, malam `--sambung-malam`); teks pertama
  mulai setelah gradasi. Alasannya: di titik tengah senja → malam tidak ada tinta yang cukup kontras untuk keduanya
  (terang → hampir hitam), jadi teks **tidak boleh** berada di atas gradasi. Karena itu latar tidak memakai lapisan fixed yang berubah.
  Sejak palet semangka-keffiyeh, fase **sangat halus** (semua putih hangat dengan rona tipis); warna kuat datang dari
  blok warna per section (sesi berikutnya). Malam tetap gelap: hampir hitam keffiyeh yang hangat. Kontras (WCAG, dihitung):

  | Fase | Latar | Tinta | Teks | Teks lembut | Biru | Hijau (Arab) | Merah tua | Teks di kartu |
  |---|---|---|---|---|---|---|---|---|
  | pagi | #FDF8F1 | #10163A | 16,6 | 7,7 (#4B4F63) | 9,7 | 6,2 (#1E6B3A) | 6,3 | 17,5 / 8,1 |
  | siang | #FAFAF7 | #10163A | 16,8 | 7,7 | 9,8 | 6,2 | 6,3 | 17,5 / 8,1 |
  | sore | #FCF5EA | #10163A | 16,2 | 7,5 | 9,5 | 6,0 | 6,1 | 17,5 / 8,1 |
  | senja | #FAF3F1 | #10163A | 16,0 | 7,4 | 9,3 | 5,9 | 6,1 | 17,5 / 8,1 |
  | malam | #14120F | #F3EFE8 | 16,3 | 8,9 (#B9B2A6) | 7,0 (#8F97F3) | 6,4 (#7FA33F) | 7,4 (#FF7A82) | 15,1 / 8,2 |

  Blok warna (teks di atas isi): putih/merah tua `#B3202E` 6,6 · putih/hijau kulit `#1E6B3A` 6,5 · putih/biru 10,2 ·
  putih/hitam 18,9 · kunyit/hitam 11,7 · tinta kunyit/kunyit 10,1. **Gagal untuk teks biasa** (hanya dekor atau judul
  ≥ 24px tebal): putih/merah terang `#E23B4A` 4,2 · hijau logo `#7FA33F` di latar terang 2,8 · putih/hijau logo 2,9 ·
  kunyit/merah tua 4,1. Kata redup Pengantar (≥ 3:1): tinta 3,6 · biru 3,5 · Arab 3,7.
- **Geser `.geser`** (komponen dipakai ulang: Kenapa, Pilih kelas, Testimoni, Tim): `<div class="geser" data-geser="(media query)"
  data-geser-nama="…">` berisi jalur `[data-geser-jalur]` dengan slide `[data-geser-slide]`, opsional penanda sendiri
  `[data-geser-penanda]` berisi `<button>` (tanpa itu: titik dibuat otomatis). Di bawah breakpoint JS memasang `.is-geser`,
  `role="region"` + `aria-roledescription="carousel"` + nama, slide `role="group"` "1 dari 4" (slide `<li>` TIDAK diberi role group — tidak sah; tetap listitem + `aria-label` "1 dari 4"), `tabindex=0` di JALUR (elemen yang di-scroll; aturan axe scrollable-region-focusable)
  (panah kiri/kanan, Home/End), `aria-current` di penanda, event `geser` (detail = indeks, bubble). CSS: scroll-snap x
  mandatory, `overscroll-behavior-x: contain`, scrollbar tersembunyi, jalur menjorok selebar layar (padding .wrap),
  slide `flex: 0 0 86%` + `contain: layout paint`, tinggi sama (flex stretch). Penanda lewat IntersectionObserver (root =
  jalur, threshold .6), tanpa scroll listener/rAF. Isyarat sekali (slide translateX −28px lalu kembali) saat pertama
  terlihat, tidak saat reduced-motion. Tanpa JS / di atas breakpoint: tata letak asli. Desktop tidak berubah.
- **Skala jarak vertikal** (sesi "jarak", lalu dimampatkan LAGI di sesi "rapikan" atas permintaan pemilik): satu token
  `--jarak-section: clamp(24px,3.6vw,52px)` (HP 24px, desktop 52px) untuk `.band`, Kenapa (`.why-wrap` bawah ½), Biaya
  (`.cost`), footer; Pengantar bawah ×0,6, Pilih kelas bawah ½, Cara bergabung bawah ×0,6. `--jarak-sambung: clamp(16px,
  1.6vw,24px)`. Gradasi terang → terang `--sambung: clamp(48px,5vw,72px)` — teks BOLEH di ujungnya (warna fase hampir sama,
  kontras tak berubah); fase baru mulai `padding-top: var(--jarak-section)` (`section.band:first-of-type`). `.why --masuk`
  `clamp(48px,6vw,88px)`; item Kenapa terakhir tanpa tinggi minimum (tetap aktif, diuji); mihrab 40–72px. Senja → malam:
  isi mulai SETELAH gradasi; HP `--sambung-malam` tetap (keputusan pemilik), desktop ≥ 900px `--sambung-malam: 0` karena
  pita `.kufiyah` menjadi peralihan. Ruang kosong antar isi (sebelum → sesudah), desktop 1440×900: Pengantar→Kenapa
  246→141, Kenapa→Kelas 504→149, Kelas→Biaya 242→143, Biaya→Bergabung 308→137, Langkah→Testimoni 200→125,
  Testimoni→Tim 274→104, FAQ→Donasi 494→146; HP 390×844: 136→78, 241→75, 160→108, 195→83, 112→80, 160→48, 418→436
  (gradasi HP terkunci + pita). Tinggi halaman: desktop 12.763 → 11.156 px; HP 14.474 → 10.714 px.
- **Benang + lentera + ranting** (sesi "aliran", lalu dikembalikan sebagian atas keputusan pemilik):
  - **Benang** = versi sebelum "aliran": `.benang` `position:fixed` di gutter kiri (`--benang-x`), jahitan tipis yang
    tergambar mengikuti scroll (view timeline `--hari`, cadangan JS `--benang`) dengan bulat kuning `.benang-ujung` yang
    BERGERAK sepanjang garis. HP: garis progres atas. **Dihapus** (keputusan pemilik): benang menempel per ruas
    (`.ruas-isi`, `::after`, `--benang-bg`, `--picu`, `--orn-benang-tebal`) dan garis tenun (`.tenun`, desktop & HP).
  - **Lentera** (`[data-lentera]` pada section; Donasi = `"zaitun"`): penanda 1px selalu ada (juga di HP) di x benang,
    y = tengah baris pertama judul (dihitung saat muat/load/resize). Inti 18px (cincin `--lt-c` kontras ≥ 3:1 → isi
    kunyit), cahaya radius 40px (radial-gradient, opacity, z-index −1 di bawah teks). Satu IntersectionObserver,
    `rootMargin: 100000px 0 −45% 0` → menyala saat baris pertama judul melewati **garis picu 55%** tinggi layar (tidak
    lagi terikat bulat kuning; diuji 7 section: mati 20px sebelum, nyala 20px sesudah), juga saat melompat jauh;
    lentera sebelumnya ikut menyala. Desktop 1440: inti berakhir 7px sebelum judul (tidak menabrak teks).
  - **Ranting zaitun** `.lt-ranting`: tumbuh ke KIRI benang saja (kanan = teks). Satu ruas per lentera yang menyala:
    batang (stroke-dashoffset) + daun lancip (scale dari pangkal), 2 → 5 daun makin ke bawah; Donasi 5 daun + 3 buah
    zaitun gelap bertepi krem. Lebar `min(106px, --benang-x − 6px)`; disembunyikan < 1296px (margin kiri < ±40px).
  - **HP**: titik lentera 11px di garis progres atas (`.lt-hp`; posisi = isi garis saat judul di garis picu); tanpa ranting.
  - Reduced-motion: benang utuh tanpa bulat kuning, lentera yang sudah dilewati menyala & ranting tampil tanpa transisi.
    Tanpa JS: benang tidak tampil. Hanya transform/opacity/clip-path/stroke-dashoffset; tanpa rAF baru.
- **Ornamen** (SVG sebagai `mask`, warna = `currentColor`/token, tanpa warna tertanam; data URI di token `--orn-*`):
  `.orn-band` pita keffiyeh horizontal (daun zaitun + dua garis), `.orn-net` jaring keffiyeh untuk latar (opacity .05,
  `position:absolute; inset:0`), `.orn-leaf` ikon daun zaitun (centang), `.orn-list` daftar berbutir daun,
  `.orn-lentera` titik lentera (`--lentera`), `.orn-seed` biji semangka — **sangat jarang**, maksimal satu tempat.
- **Ornamen v2** (blok `ORNAMEN v2` di `index.html`; berkas `assets/ornaments/`, dibuat `tools/make-ornaments.mjs`, 108 KB):
  pola satu warna dipakai sebagai masker (warna dari token); versi `-hitam/-merah/-hijau` = berkas siap pakai.
  Warna kain: `.kain-hitam` (bawaan) `.kain-merah` (`--semangka-tua`) `.kain-hijau` (`--kulit`); latar kain `--kain-dasar`.
  `.orn-kain` bidang kain keffiyeh (jaring/fishnet, ubin `--kain-ubin` 24px), `.orn-kain--kotak` houndstooth (12px).
  `.orn-band--tebal` pita pembatas 24–48px (`--pita`, bawaan 40px: garis, ranting zaitun, gelombang, zigzag),
  `.orn-band--sempit` 24px — dipakai bersama `.orn-band`; `.orn-band` polos (14px) tetap untuk struk & footer.
  `.orn-net.orn-net--kain` tekstur jaring keffiyeh tipis (`--orn-alpha`, 6–12%, bawaan 8%). `.orn-bingkai` tepi bingkai
  (border-image, warna dari berkas). Semangka (warna tertanam, datar, tanpa gradasi/wajah): `.orn-slice` irisan setengah
  lingkaran, `.orn-slice--segitiga`, `.orn-seeds` sebaran biji (`--biji`, `--orn-alpha` 12%). Lebar `--slice`,
  menjorok keluar layar lewat `--jorok` (translate, body sudah `overflow-x:clip`), sudut dasar `--putar`.
  Gerak irisan **tertaut scroll** (izin pemilik, sesi fondasi seni): berayun ±8° (bawaan) atau `.orn-slice--buka` (terbuka
  dari miring −26° & 0,88 ke tegak). Hanya bila `.gerak` + view timeline didukung; selain itu diam; mati saat reduced-motion.
  `.frame-arch` bingkai foto lengkung bulat (arkade Al-Aqsa), `.frame-arch--lancip` mihrab; garis ganda = `currentColor`
  (2px + 1px, tidak ikut membesar), rasio tetap 4:5; isi `<img>`/`<picture>`, atur `object-position` per foto.
- **Foto stok** (`assets/photos/`, SEMENTARA): hanya Unsplash (bukan Unsplash+), Pexels, Pixabay dengan lisensi komersial
  gratis; setiap foto dicatat di `assets/photos/CREDITS.md` (URL, fotografer, lisensi, tanggal). Dilarang: wajah yang bisa
  dianggap siswa/guru/penulis testimoni LCDU, foto penderitaan, bendera/poster politik, merek/logo (potong bila perlu).
  Jangan menyalin dari sumber tak berlisensi. AVIF + WebP 480/960/1600 lewat `tools/build-photos.mjs`, tidak diperbesar.
  Sekarang 7 foto Pexels (±1,7 MB AVIF semua ukuran). Ganti dengan foto asli LCDU sebelum rilis.
- `ornamen-test.html` = halaman uji **sementara** untuk persetujuan pemilik (gaya diambil dari `index.html`;
  `?bandingkan` = 1440 & 390 berdampingan). Hapus setelah disetujui.
- **Pengantar** (selesai, revisi 2 — seni): tiga fragmen (teks persis dari pemilik): baris 1 "Belajar Bahasa Arab dan
  Inggris." Fraunces 300 besar ("Arab" `--zamrud-ink` = hijau kulit, "Inggris" `--lazuardi-ink`, keduanya 700); baris 2
  "Online." dan baris 3 "Nirlaba." Fraunces 700 **miring** jauh lebih besar ("Nirlaba." `--semangka-tua`; merah terang
  4,0:1 tidak dipakai untuk teks). Hierarki dari ukuran & ketebalan. Tanpa "16 tahun ke atas", tanpa pill. Di bawahnya
  satu baris kecil `.intro-yayasan`: `.orn-leaf` + "Dikelola Yayasan Taqwa Cerdas Kreatif." + `.orn-band` tipis merah.
  Menyala kata per kata: `.k` dengan `--i`, `--n:7`; `--p` (`@property`, awal 1 = penuh) dianimasikan view timeline
  (`cover 18% → 50%`, tanpa pin), cadangan JS. Lebih tegas: jendela 1,5 kata, pendar `--lentera` 95%. Redup terukur:
  tinta 48% 3,2:1 · Arab 68% 3,2 · Inggris 54% 3,1 · merah 62% 3,1; penuh ≥ 6,2:1. Pembaca layar: `.sr-only`
  "Belajar Bahasa Arab dan Inggris. Online. Nirlaba." Seni: foto Al-Aqsa (`.frame-arch`, garis hijau kulit,
  `object-position:100% 50%` supaya Kubah terlihat) di kolom 9–12 (HP: di bawah teks, rata kanan), `.orn-slice` besar
  menjorok dari tepi kanan (HP: kiri) di belakang foto, pita `.orn-band--tebal.kain-merah` di tepi bawah = tepi atas Kenapa
  (kini diganti gradasi warna, lihat tabel pembatas). Font: `fonts/fraunces-latin.woff2` ternyata sudah variabel 300–700 (sama
  persis dengan unduhan Google Fonts); ditambah `fraunces-italic-latin.woff2` (600–700, 45 KB, tidak di-preload).
- **Kenapa LCDU** (selesai, revisi 2): blok `.why` hijau kulit penuh lebar, teks putih (6,5:1; teks lembut putih 88% 5,5:1),
  aksen merah semangka hanya dekor (garis 64px di atas pernyataan aktif, isi kata Arab, pita). Judul "Kenapa LCDU?".
  Tanpa kotak/panel/tombol/eyebrow. Pernyataan = `<ol>`: `h3` Fraunces 36–48px + kalimat (teks persis dari pemilik).
  Desktop ≥ 960px: grid 5 : 7; judul di atas kolom kanan (`.why-kanan`); kiri `.why-stage` sticky (tinggi `min(54vh,480px)`, rasio 4:5) berisi empat `.frame-arch`
  bertumpuk + empat kata Arab raksasa (**Noto Naskh Arabic 700 putih penuh** sejak sesi "berat" — Reem Kufi bergaris kurang
  terbaca; 5,4–8,8rem, rata kiri di tepi bawah foto supaya tidak masuk kolom teks), crossfade .7s saat pernyataan melewati tengah layar (IntersectionObserver `-45% 0px -45% 0px`, JS
  memasang `.aktif` di item & `.on` di panggung). Kata Arab aktif: putih + bayangan cetak merah `--semangka` (.045em) + pendar gelap tipis; belum aktif putih 55%. Foto: menulis (kurikulum),
  kelas-online, guru-papan (tangan + kapur, lengan berbaju), quran-rehal. **HP & tablet (< 960px): `.geser`** — tiap pernyataan = satu slide
  (`.why-media` foto 54vw maks. 220px + kata Arab + judul + kalimat), slide yang tampil = pernyataan aktif (kata Arab
  merah; IO vertikal diabaikan saat geser aktif). Section di 390×844: 2.543 → 784 px (≤ satu layar). **Dimampatkan** (permintaan pemilik): pernyataan desktop
  `min(29vh,280px)`, terakhir `min(37vh,360px)` → section 1,70 layar di 1440×900 (1,65 tanpa pita); HP foto 66vw. Panggung & media = duplikat dekoratif (`aria-hidden`,
  `alt=""`, lazy + display:none → yang tak tampil tidak diunduh). Tepi atas: gradasi; tepi bawah: tepi mihrab.
  Reduced-motion: tetap berganti tanpa transisi. Tanpa JS: foto pertama, semua teks terbaca. Crossfade = gerak tambahan
  atas permintaan pemilik. Kata Arab hanya yang sudah ada: مَنْهَج، عَنْ بُعْد، مُعَلِّم، القُرْآن.
- **Pilih kelas** (selesai, revisi 3 — performa): layar terbelah `#split`. **Prinsip: semua informasi terlihat penuh
  tanpa interaksi; geser/ketuk/hover hanya memberi penekanan.** **Aturan performa (keputusan pemilik): yang dianimasikan
  HANYA transform & opacity** — tidak ada grid-template-columns/width/left yang berubah, tidak ada `@property`, tidak ada
  variabel CSS yang diwariskan untuk posisi (memicu hitung ulang gaya & paint seluruh isi tiap frame). Desktop ≥ 1000px:
  kolom tetap 50/50; isi tiap sisi = kolom teks berlebar tetap `--isi` (`clamp(280px,25vw,340px)`) di tepi luar
  (`--pad-luar`, min 32px) + foto di sisi dalam (lebar sisa, maks 230px). Latar: `.latar-ar` hijau penuh di bawah,
  `.latar-en` biru digeser `translateX(d − 50%)` dengan isi (warna, jaring, glyph Aa) digeser balik → batas "terpotong"
  oleh compositor. JS menulis transform langsung di `.latar-en`, `.latar-en-isi`, `.split-garis`, `.split-pegangan`.
  Rentang `[MIN, 100−MIN]` dihitung JS dari tepi kolom teks (35–65 di 1024 & 1440), snap MIN/50/100−MIN, `aria-valuemin/max`
  ikut. Sisi yang menyempit (< 49%): foto memudar (opacity) supaya tidak tertabrak; sisi yang ditekankan: foto skala 1,12
  ke arah pita, glyph .26. Tarik: pointer capture, posisi di rAF, `.is-tarik` = tanpa transisi + `will-change:transform`
  (hanya selama menarik), `touch-action:pan-y`. Undangan sekali 58 → 42 → 50 (dihentikan & kembali 50 bila section keluar
  layar), denyut = scale pada SVG pegangan hanya saat `.is-lihat` & belum ada interaksi. Diukur (Chrome, CPU 4x, tracing):
  menarik → 0 layout di tengah gerakan (hanya ±1 ms saat tekan & lepas), 60 fps, frame terpanjang 16,8 ms (1440);
  undangan → layout 174/detik → 6/detik. 700–999px: dua blok bertumpuk (latar per sisi), tanpa tarik; ketuk = garis tepi
  6px (pseudo, scaleY) + glyph lebih tegas. **HP < 700px: `.geser`** dengan dua slide (Inggris, Arab), penanda
  `.kelas-penanda` "Inggris | Arab" = teks bergaris bawah (bukan pill) tersinkron & bisa diketuk; foto sisi disembunyikan
  di slide supaya semua info muat; tanpa ketuk-untuk-penekanan. Section di 390×844: 1.821 → 798 px. Isi: judul (biru / hijau kulit; Arab rata kanan &
  dicerminkan), deskripsi, fokus belajar berbutir daun, label jadwal **hanya jam** ("Weekday 16.00–17.30 WIB",
  "Weekend 13.00–16.00 WIB"), strip 7 hari `<ul>`: hari kelas menyala + teks tersembunyi "Senin, kelas Inggris" dst.,
  hari lain `aria-hidden`. Latar sisi `#C9D1F8` / `#D2E6C6` (kontras sama seperti sebelumnya). **Jadwal perlu verifikasi.**
- **Biaya** (selesai, revisi 2): blok `.cost-blok` merah tua `#B3202E` penuh lebar (teks putih 6,6:1; kalimat pendukung
  putih 90% 5,6:1), pita keffiyeh merah-putih di atas & bawah (`.cost-pita`), biji tersebar di tepi kiri-kanan
  (`.orn-seeds.cost-biji`, 22%); tepi atas kini tepi biji `.batas-biji`, pita hanya di bawah. Kiri: label kecil
  `.cost-label` "Berapa biayanya?" (h2; Plus Jakarta 500, 1,1–1,3rem, krem `#F5DEC1` 5,1:1, jarak tegas), pernyataan raksasa
  "Tanpa biaya bulanan." (Fraunces 700 3,2–7,6rem, putih 6,6:1) dengan aksen kunyit sebagai **garis bawah tebal** pada
  "biaya bulanan" (`.cost-kunci`; teks tetap putih — varian teks kunyit 4,1:1 ditolak: kurang terbaca dan menonjolkan
  kata "biaya", bukan "Tanpa"; label Fraunces 300 ditolak: terlalu tipis di merah), satu kalimat pendukung. Kanan: printer + struk putih, seluruh `.receipt-wrap` miring −1,5°; irisan semangka besar di
  belakang struk. Struk (teks persis dari pemilik): kepala "LCDU, Rincian biaya"; "Biaya bulanan — Rp0"; "Donasi untuk
  Palestina (tidak wajib) — sebebasnya"; garis putus-putus; total besar "Total per term (semester) — Rp100.000"
  (`--semangka-tua` di putih 6,6:1); penutup جَزَاكُمُ اللّٰهُ خَيْرًا + "Terima kasih sudah belajar bersama LCDU.".
  Gerak "tergambar": `--cetak` (`@property`, awal 1 = penuh) dianimasikan view timeline `.receipt-wrap` (`cover 12% →
  48%`), struk hanya di-`translateY` di dalam `.struk-jendela` — teks tetap di DOM, terbaca berurutan; cadangan JS.
  Tepi bawah sobekan zigzag keffiyeh (`--orn-sobek`). Tanpa count-up, tanpa stempel, tanpa tombol, tanpa eyebrow.
- Pita `.kufiyah` (keffiyeh × semangka, tanpa teks) = komponen dipakai ulang, TIGA tempat saja (keputusan pemilik, sesi
  "rapikan"): hero → Pengantar, Cara bergabung → Testimoni, FAQ → Donasi. Ticker berteks sudah dihapus.
- **Pembatas antar-section** (keputusan pemilik: bervariasi, tidak seragam; rajut maks SATU kali; tidak ada dua jenis
  sama berurutan; CSS di blok "PEMBATAS ANTAR-SECTION"; animasi masuk sekali lewat `[data-muncul]`, tanpa scroll listener):

  | Batas | Jenis | Alasan |
  |---|---|---|
  | Hero → Pengantar | hijau–jaring–merah `.kufiyah` | favorit pemilik, dipertahankan persis |
  | Pengantar → Kenapa | pergeseran warna saja (gradasi OKLab putih hangat → hijau kulit, `--masuk`) | setelah motif ramai di atas, napas; blok hijau "terbit" dari kertas |
  | Kenapa → Pilih kelas | tepi mihrab `.batas-mihrab` (SVG lengkung lancip + garis tergambar) | keluar dari blok hijau seperti melewati mihrab; menggemakan `.frame-arch` |
  | Pilih kelas → Biaya | tepi biji semangka `.batas-biji` (biji merah di atas garis, hitam di bawah) | Biaya = blok merah semangka; biji menjembatani |
  | Biaya → Cara bergabung | rajut: pita keffiyeh merah-putih (satu-satunya) | menutup blok merah seperti tepi kain |
  | Cara bergabung → Testimoni | hijau–jaring–merah `.kufiyah` (2/3) | permintaan pemilik; `.batas-daun` dihapus |
  | Testimoni → Tim | pergeseran warna (fase sore → senja) | pergantian waktu sudah jadi pembatas |
  | Tim → FAQ | tanpa pembatas (satu fase senja; jarak saja) | `.batas-kata` dihapus (pemilik); مُعَلِّم pindah ke label Tim |
  | FAQ → Donasi | `.kufiyah` (3/3); HP + gradasi senja → malam di bawahnya | pergeseran besar ke tujuan berbeda (pemilik) |
  | Donasi → Footer | garis daun zaitun tipis tergambar (`.foot-band`, sudah ada) | penutup tenang |

  Ornamen di dalam section (bukan pembatas) tetap: garis keffiyeh tipis di baris Yayasan & struk, pita keffiyeh tegak
  pada pembagi Pilih kelas (diminta pemilik), benang di gutter. Pita rajut antar-blok Pilih kelas di HP dihapus.
- **Cara bergabung** (selesai, revisi 3; id tetap `bergabung` karena navbar & pill "Daftar"): judul "Cara bergabung" +
  syarat satu kalimat "Cukup empat hal: **usia 16+**, **bisa membaca Al-Qur'an**, **punya laptop atau HP**, dan **siap
  konsisten sampai term selesai**." (fakta sama dengan checklist lama; frasa kunci `<b>` tebal bertinta `--ink`, sisanya
  `--ink-soft`; tanpa ikon/chip/pill). Pilihan "Aku mau belajar: Inggris | Arab" **dihapus** (keputusan pemilik, sesi
  geser) beserta `data-bahasa`/event `bahasa`. Checklist "Kamu siap bergabung?" **dihapus**. **Kartu Placement Test**
  `#placement` = "lembar ujian" (putih bergaris, margin merah, strip houndstooth hijau): tujuan, komposisi 70 titik
  (sama untuk kedua bahasa: 20 biru "Listening / Istima'" · 20 hijau "Reading / Qira'ah" · 30 merah "Grammar / Tata
  bahasa"; muncul berurutan sekali; hover/fokus menampilkan nama & jumlah, selalu tampil di perangkat sentuh),
  cincin "60 menit, maks." (stroke-dashoffset sekali), "Tes suara" (nada C5–E5–G5 Web Audio + gelombang, statis saat
  reduced-motion), catatan 4 baris. **Aksi per bahasa** (`.pt-aksi[data-buka]` = tes yang buka, dari
  `placement.en/ar.open`): keduanya tutup → "Placement Test Inggris dan Arab sedang tutup sementara." + satu tombol
  kunyit "Tanya admin lewat WhatsApp"; ada yang buka → tombol "Mulai tes Inggris" / "Mulai tes Arab" → `placement.<bhs>.url`
  (halaman awal tes `-rule`), tes yang masih tutup = keterangan "Tes Arab: tutup sementara". HTML = keadaan tutup. Fakta tes
  hanya dari halaman resmi (20/20/30, maks. 60 menit, sekali duduk, audio maks. 2×, speaker/headset, tanpa auto
  translate/bertanya/tab lain, kosongkan yang tidak dipahami) — **jangan** menambah durasi per bagian, nilai lulus, hasil.
  Kata "aturan test" tidak dipakai. Zoom/Canvas tidak disebut di kartu. **"Daftar dalam 6 langkah"** (teks langkah lama):
  desktop = tali lentera horizontal berombak (SVG) dengan 6 lentera menyala berurutan sekali (120 ms), ke-6 lebih besar;
  **selalu kiri→kanan 1→6** untuk bahasa apa pun (pencerminan Arab dihapus); HP = daftar rapat + benang tegak.
  Langkah 1 menaut ke `#placement`. Tinggi section 390×844: 1.835 → 1.766 px.
- **Testimoni = dinding foto** (sesi audit mandiri, menggantikan "Rak cerita" atas permintaan pemilik: "testimoni berbasis
  foto, bukan list"; id `testimoni`): data = kartu `<li class="cerita-kartu">` di HTML (satu tempat, terbaca tanpa JS).
  Dua kutipan = teks asli situs lama — **jangan diubah/dikarang**. Tiap kartu = foto cetak (kertas `#FFFDF8`, selotip
  keffiyeh `.cerita-selotip` warna bergilir merah/hijau/hitam, miring `--miring` ±1,6°), kutipan putih di atas gradasi gelap
  foto (kontras ≥ 7:1 di bagian teks), nama + kelas di tepi bawah kertas. Kartu ketiga **"Ceritamu"** (tanpa nama/foto orang,
  kalimat "Cerita berikutnya bisa datang dari kamu."). Foto: **foto ASLI penulis** (izin tertulis; wali < 18 th) lewat
  `assets/stories/manifest.json` + `pasangFoto()` (slug di `data-potret`) otomatis menggantikan foto ilustrasi & label;
  selama belum ada = foto stok **tanpa wajah** bertanda "Foto ilustrasi" (kelas-online, menulis, keffiyeh). Desktop: 3 kolom,
  kartu tengah turun (kolase); hover meluruskan kartu + foto 1,045× (transform saja). HP < 900px: `.geser` (slide berpadding
  supaya selotip & bayangan tidak terpotong `contain: paint`, kartu tidak miring). Rak buku kaca (`bukuHTML`, `rakPilih`,
  karabiner, CSS "RAK BUKU KACA") **dihapus** — tidak dipakai di mana pun lagi.
- **Tim** → kini gaya **cineflow** (lihat sesi "laci & cineflow"); catatan lama: **Tim = berbasis foto** (sesi audit mandiri 2; pemilik: "Tim berbasis foto, bukan list"): kiri `.tim-sorot` = potret
  besar orang terpilih (lengkung arkade 4:5, maks 280px) + nama, peran, "Mengajar Bahasa …" (dari kelompok di TEAM, hanya
  bila peran belum menyebutnya), sertifikasi sebaris; kanan `.tim-galeri` = wajah bulat 68px semua anggota dalam tiga
  kelompok (Pengelola, Guru Bahasa Inggris, Guru Bahasa Arab + مُعَلِّم kecil). Klik/ketuk (pointer halus: juga arahkan
  kursor) → potret besar berganti (`tim-ganti` pudar + naik 8px; `aria-pressed`, `aria-live`). Data & ejaan dari `TEAM`
  (tidak diubah). Foto ASLI hanya dari `assets/team/manifest.json` (foto kecil = lebar terkecil, besar = terbesar);
  selain itu penampung monogram warna kelompok (Pengelola merah tua, Inggris biru, Arab hijau kulit) + jaring keffiyeh.
  **Dilarang foto stok sebagai wajah.** HP < 900px: potret 132px di samping keterangan; tiap kelompok = SATU baris wajah
  digeser horizontal (native, scroll-snap proximity) supaya tidak memanjang. `.tim-galeri`/`.tim-kelompok` `min-width:0`
  (tanpa itu baris geser melebarkan halaman di HP). Tinggi: desktop 717 px, HP 809 px. Tidak lagi memakai `.geser`.
- **FAQ** → kini **laci kartu indeks** (lihat sesi "laci & cineflow"; akordeon, topik & "Lihat 4 pertanyaan lainnya" dihapus). Catatan lama:
  (selesai, sesi FAQ-donasi-footer; judul "Yang sering ditanyakan"): **hanya fakta yang sudah ada** di halaman/README/
  site-config.js — satu array `FAQ` (id, topik, tanya, jawab) + JSON-LD FAQPage dari array & teks yang SAMA (diuji identik).
  9 pertanyaan: biaya (satu-satunya "Rp100.000" selain struk, bersama "tanpa biaya bulanan"), syarat, cara daftar, Placement
  Test (status dari `placement.*.open`), belajar, jadwal (persis dari Pilih kelas), kelas, donasi, pengelola. Pertanyaan tanpa
  jawaban resmi (sertifikat, rekaman, lama term, level, metode bayar, berhenti) **tidak tampil** → README "Menunggu dari
  pemilik". Akordeon satu terbuka (grid-template-rows 0fr→1fr), cari langsung + `<mark>`, topik teks bergaris bawah, "Tidak
  ada yang cocok" + WhatsApp admin, aria-live jumlah hasil, `#faq-<id>` membuka & menggulir. HP tertutup 763 px.
- **Donasi** (sesi F): kalimat pembuka (tanpa "mitra lama LCDU") → **panel AWG** (foto stok ilustrasi kebun zaitun +
  scrim malam + keterangan "Foto ilustrasi"; nama besar; satu kalimat HANYA dari fakta di aqsaworkinggroup.com: berdiri
  21 Agustus 2008 di Jakarta, mewadahi upaya kaum muslimin untuk pembebasan Masjid Al-Aqsa & kemerdekaan Palestina, fokus
  sosial/edukasi/kemanusiaan — dicek 13 Nov 2026; "Kunjungi situs AWG"; logo hanya bila `donasi.logo`) → alur empat lentera
  (sistem benang, menyala sekali) → lembar setoran (kertas krem bertepi zigzag ≠ struk Biaya; salin tanpa titik;
  `donasi.siapTayang`). **Ayat QS. Al-Baqarah: 261 dihapus** (README "Ditunda"). Tanpa angka dampak, target, nominal,
  urgensi, bendera/poster, logo/foto resmi AWG tanpa izin. HP: 1,35 layar tanpa gradasi, 1,76 dengan gradasi terkunci.
- **Footer** (sesi G, gaya situs saudara SD/TK/English Now; tanpa menyalin ilustrasi mereka): pita langit malam Al-Aqsa
  (foto hero yang sama, srcset sama → cache) + 9 lentera menyala sekali + "Bahasa untuk umat."; lalu empat kolom:
  **Identitas** (logo lockup putih kecil resmi, kepanjangan dari `lcdu.namaLengkap`, deskripsi dari fakta yang ada,
  "For a Better Ummah"), **Jelajahi** (anchor), **Hubungi kami** (WhatsApp `data-wa="umum"`; email/Instagram/alamat hanya
  dari `kontak.*`), **Jaringan pendidikan** (`jaringan[]`, hanya yang ber-URL — kini hanya Yayasan; JANGAN menebak URL);
  garis + legal ("© 2026 LCDU, Yayasan …", "Bandung, Jawa Barat"); mitra hanya dari `mitra[]`; pita keffiyeh hitam-putih.
  **Dihapus**: Kosakata hari ini (+ JS/data), logo besar bawah, "Ke atas". Ikon garis SVG, area sentuh ≥ 44px; HP:
  identitas penuh, Jelajahi kiri, Hubungi + Jaringan bertumpuk kanan. HP 930 px (1,10 layar), CLS 0.
- **Sesi "rapikan" (file E)**: kepanjangan "Language Course for Da'wah dan Ummah" dari `lcdu.namaLengkap` (site-config.js)
  di Pengantar ("LCDU (…) dikelola Yayasan …", frasa `lang="en"`), `<title>`, meta description; ejaan resmi menunggu pemilik.
  Kenapa: bar merah `.why-item::before` selebar garis pemisah, scaleX 0→1 .6s saat AKTIF; yang dilewati kembali tipis.
  Pilih kelas: judul menimpa tepi atas panel ≥ 700px (`margin-bottom:-.52em`, z-index), HP judul + penanda satu kelompok.
  Enam langkah: tali tergambar (clip-path) → lentera 1–6 digantung (keyframes `gantung`, jeda 150ms) → cahaya → teks naik;
  lentera 6 `denyut-sekali`; `.jalur-selesai` (JS 3,8s) membuka hover/fokus `ayun`; HP baris `.tampil` + segmen benang.
- **Gerak (hanya tiga, + ayunan semangka & crossfade foto Kenapa)**: `data-muncul` (pudar + naik 12px, sekali; jeda opsional `--d`), `data-tergambar` (garis terbentang mengikuti scroll;
  view timeline, cadangan JS `--t`), `.menyala` (cahaya hangat menyala saat terlihat, padam di luar layar). Token
  `--dur-muncul --dur-menyala --ease-muncul --ease-menyala`. JS memasang `.gerak` di `<html>` hanya bila bukan
  reduced-motion; tanpa `.gerak` semuanya tampil diam & utuh.

## Keputusan yang sudah dikunci (jangan diubah tanpa bertanya)
- **Judul section `[data-judul]`** (permintaan pemilik; varian "muncul" khusus judul): JS memecah h2 per KATA (span `.jk`
  inline-block, spasi tetap teks; span berwarna & kata Arab dipertahankan, `.sr-only`/`aria-hidden` dilewati), awal
  opacity 0 + blur(6px) + translateY(.55em), 800 ms `cubic-bezier(.2,.8,.2,1)`, jeda 75 ms/kata (maks 600 ms),
  IntersectionObserver threshold .4 sekali. Judul yang terlihat/terlewati saat halaman dibuka (termasuk #anchor dalam
  350 ms pertama) tampil langsung. Tanpa JS/IO/reduced-motion: utuh. Kelas `.judul-tunggu`/`.judul-jalan` dilepas
  setelah selesai (will-change & filter bersih). Dipakai 9 judul: Pengantar, Kenapa, Pilih kelas, Biaya, Bergabung,
  Testimoni, Tim, FAQ, Donasi — `data-muncul` lama pada judul itu dihapus. Pengantar memakai `data-judul=".k"` (span kata
  yang sudah ada, tidak dipecah ulang); blur-in lalu efek menyala per kata mengikuti scroll tetap berjalan (keputusan
  pemilik). Section baru: cukup tambahkan `data-judul` pada h2. `<html class="js">` dipasang di `<head>`.
- Hero harus jelas: kursus bahasa Arab & Inggris yang nirlaba untuk dakwah dan umat. Pesan Palestina tetap ada lewat cerita
  **gelap → terang**. Cerita 3 babak lewat scroll (copy persis, hanya pemilik yang mengubah):
  1. "Kelas Bahasa Arab & Inggris untuk dakwah dan umat." 2. "Setiap ilmu yang kita pelajari menyalakan satu cahaya."
  3. "Bersama, kita nyalakan harapan untuk Palestina."
- ~~Wordmark permanen kiri atas hero~~ → sejak 19 Nov 2026 **navbar tampil di atas hero** (pemilik: "perlu navbar seperti
  situs SMP"): `.nav.di-hero` = bar lebar transparan (logo putih, tautan putih bayangan, pilihan bahasa, Daftar), pita
  gelap scrim atas hero diperkuat untuk fajar. Keluar/masuk hero: bar sembunyi .38 s → ganti gaya → turun lagi (lebar tidak
  dianimasikan). HP < 900px: `.nav-menu-btn` → `#nav-panel` (kartu kertas, salinan `.nav-links` + Daftar; Esc, klik luar,
  klik tautan menutup; fokus ke tautan pertama). Pilihan bahasa hanya di navbar (`.bahasa-hero` dihapus). Nama panjang
  tetap `.sr-only` di hero.
- **CITRA BEASISWA (keputusan pemilik, 19 Nov 2026 — menggantikan butir Biaya & "Nirlaba" di bawah)**: LCDU TIDAK
  dicitrakan gratis/nirlaba (mengundang peserta "asal-asalan"), melainkan **beasiswa** dari Yayasan: Yayasan sangat
  murah hati, penerima memikul amanah (niat & etos tinggi), dan bangga karena belajarnya = kontribusi untuk umat, cinta
  ilmu, cinta Palestina. Fakta: **nilai program Rp1.800.000 per term** (jangan sebut "HPP"), **beasiswa Yayasan
  Rp1.700.000**, **siswa membayar Rp100.000 per term (1 term = 3 bulan, sejak 2 Des 2026)**. Tampilan harga = **coret + nilai beasiswa** (pilihan
  pemilik): struk "Rincian beasiswa" — Nilai program per term ~~Rp1.800.000~~ · Beasiswa Yayasan −Rp1.700.000 (hijau
  kulit) · ~~Donasi untuk Palestina~~ (dihapus 2 Des: "tidak distract") · "Kamu membayar per term (3 bulan) Rp100.000" · penutup
  "Sisanya, bayar dengan kesungguhan.". Pernyataan besar Biaya (revisi, pemilik "kurang sreg" dgn angka di judul — angka
  sudah di struk): "Setiap pelajar menerima beasiswa." (garis kunyit di "beasiswa", 2,8–5,2rem) + satu kalimat "Sebagian
  besar nilai program ditanggung Yayasan Taqwa Cerdas Kreatif." Pengantar baris 3:
  "Dengan beasiswa." Navbar & footer "Biaya" → "Beasiswa" (id tetap `biaya`). **Dilarang**: "nirlaba", "gratis", "Rp0",
  "tanpa biaya bulanan". Syarat tertulis hanya yang benar berlaku: usia 15+ (Q&A resmi), membaca Al-Qur'an, laptop/HP, **mengikuti
  Placement Test**, **konsisten sampai term selesai**. Kehadiran minimum ada tetapi TIDAK ditegakkan → jangan ditulis
  sebagai aturan. Section baru **Amanah beasiswa** `#amanah` (setelah Biaya, awal fase sore): "Beasiswa ini amanah." +
  satu kalimat pengantar + "Ketentuan beasiswa" = TIGA ketentuan faktual bernomor Arab (judul Fraunces + satu kalimat),
  judul berkata kerja aktif (pemilik: "mengikuti", bukan "diikuti"): Mengerjakan Placement Test secara mandiri · Membayar
  kontribusi setiap term · Mengikuti kelas sampai term selesai. Kalimat "Ada tiga ketentuan…" dihapus (pemilik). Pemilik MENOLAK nada
  ikrar/janji, kutipan "Belajarmu bukan hanya untuk dirimu…", kalimat "bukan sekadar mencoba-coba", dan tanda tangan
  (semua "corny"/terlalu eksplisit) → nada: tenang, profesional, faktual, tanpa slogan. FAQ: biaya (angka di atas), syarat, "Siapa
  pemberi beasiswanya?" (tetap 9 pertanyaan).
- Biaya (fakta dari pemilik, LAMA — lihat butir citra beasiswa di atas): **Rp100.000 per term (1 term = 1 semester).** Di term pertama biaya ini disebut
  biaya registrasi (fakta; tidak lagi ditulis di halaman atas permintaan pemilik). **"Rp100.000" hanya di total struk
  Biaya**; boleh di maksimal dua tempat lain (langkah 4 Cara bergabung, FAQ) — sekarang langkah 4 berbunyi "Isi formulir
  registrasi dan bayar biaya term pertama." tanpa angka. Meta description tetap memuat angka (keputusan pemilik; tidak
  terlihat di halaman). Dilarang menulis "gratis", "sudah termasuk seluruh biaya belajar", atau "tanpa biaya tambahan".
  **"Rp0" hanya boleh** di baris struk "Biaya bulanan" (keputusan pemilik, sesi Biaya revisi 2), selalu bersama total
  Rp100.000 yang paling menonjol. Pernyataan besar Biaya: "Tanpa biaya bulanan."
- **Donasi terbuka = untuk Palestina**, sukarela, terpisah dari biaya kelas, disalurkan melalui **AWG (Aqsa Working Group)**,
  tanpa frasa "mitra lama" di halaman (sesi F). Tidak ada "Donasi LCDU" terpisah di halaman.
- **Urutan section setelah hero** (id dalam kurung): Pengantar (`pengantar`), Kenapa LCDU (`kenapa`), Pilih kelas (`kelas`),
  Biaya (`biaya`), Amanah beasiswa (`amanah`, awal fase sore), Cara bergabung = syarat + Placement Test (tombol per bahasa) + langkah (`bergabung`), Testimoni (`testimoni`), Tim (`tim`),
  FAQ (`faq`), Donasi untuk Palestina (`donasi`), Footer. Pemetaan fase: Pengantar & Kenapa = pagi; Kelas & Biaya = siang;
  Bergabung & Testimoni = sore; Tim & FAQ = senja; Donasi & Footer = malam. Navbar: Kelas, Biaya, Cara bergabung, Tim,
  FAQ, Donasi + pill "Daftar" (→ `#bergabung`).
- Section "Cek level" (kuis 3 soal) **dihapus**; diganti Placement Test resmi LCDU (tautan di `site-config.js`).
- Aturan UI: **tidak ada tombol "langkah berikutnya"** di tiap section. Tombol hanya di titik keputusan nyata: Placement
  Test, pill "Daftar" navbar, Tanya admin, Salin rekening & Konfirmasi transfer, CTA footer. Eyebrow maksimal 2 di seluruh
  halaman. Hanya tiga jenis gerak: **muncul, tergambar, menyala**. Tanpa scroll-jacking, tanpa pin horizontal, tanpa
  scroll horizontal pada halaman. **Pengecualian (keputusan pemilik, sesi geser):** geser horizontal NATIVE (scroll-snap)
  di dalam section lewat komponen `.geser` boleh. Semua
  gerak mati saat `prefers-reduced-motion`.
- **Anti-"AI slop"**: tanpa gradasi pada teks, tanpa emoji sebagai ikon, tanpa glassmorphism (pengecualian: navbar kaca,
  keputusan pemilik sebelumnya — perlu dikonfirmasi), tanpa tiga kartu simetris yang seragam, tanpa label kosong
  ("✨ Baru"), tanpa kalimat generik yang bisa ditempel ke lembaga lain, tanpa bayangan berlebihan dan sudut membulat
  penuh di mana-mana. Pakai tipografi tegas (Fraunces), garis halus, ritme tidak simetris, ruang kosong yang disengaja.
  Setiap section wajib lolos dua uji: **uji tukar** (bisakah teks ini dipindah ke lembaga lain tanpa diubah? kalau bisa,
  tulis ulang) dan **uji picing** (apakah hierarkinya tetap terbaca saat layar dipicingkan?).
- Narasi: harapan & semangat, bukan kesedihan. Tidak ada gambar penderitaan, tidak ada tema Isra Mi'raj.
- Tidak ada klik-untuk-lentera. **Tanpa parallax** di hero: teks babak hanya memudar, kamera/ilustrasi tidak mengikuti kursor.
  Scroll harus pendek dan jelas: tinggi hero **190vh** (permintaan pemilik; dulu 340 → 220vh) = ±77vh peta babak
  (`CENTERS`, jendela pudar tidak berubah) + **13vh "tahan fajar"** (`HOLD_VH`; p sudah 1, panggung masih menempel).
  **Geser kencang tidak boleh melewatkan fajar**: p ≥ 0,98 sebelum panggung mulai terangkat, apa pun kecepatannya.
  `state.p` mengikuti target lewat pegas teredam kritis (`K=70`, `MAX_RATE=.45`) + dua lapis di `step()` hero.js:
  (1) *panduan* — bila scroll diperkirakan melewati titik jaminan B (60% segmen tahan; titik henti dari
  `lenis.targetScroll` atau, scroll native, kecepatan × 0,5 s), percepatan `a = 6D/T² − 4v/T` (kontinu, mengerem
  sendiri), (2) *lantai* — ketertinggalan maks. menyusut .45 → 0 antara s = .6 dan B (hanya mengikat pada lompatan
  instan/roda raksasa). Scroll dibaca tiap frame (event scroll tertinggal 1 frame dari Lenis). Tanpa scroll-jacking.
  Diukur (simulasi `Lenis lerp .12` / usapan native + momentum iOS .998/ms, dan uji nyata di browser): p saat panggung
  terangkat — roda 3000px/100ms .05–.06 → **1,00**; usapan cepat 7000px/s .13–.14 → **1,00**; scrollTo instan .02 →
  **1,00**; tautan #pengantar .08 → **1,00**; usapan normal (200px + 1500px/s) .67–.96 → 1,00. Lonjakan Δ²p roda 100px
  .0005 → .0006–.0007 (browser ±.0012 termasuk derau); usapan pendek di tengah hero .0006 → .0008–.0009; usapan yang
  melewati ujung hero .0009 → .006–.015 (fisik: p harus naik ±.5 dalam ±.3 s; dulu tidak naik sama sekali).
- Tiga babak = tiga suasana yang jelas berbeda (permintaan pemilik), berubah bertahap sepanjang scroll, bukan melompat:
  Foto: malam → fajar biru + lampu menyala → subuh (bulan, bintang & biru memudar dulu; lapisan dari foto fajar yang
  diredam) → matahari terbit keemasan. Laju perubahan p dihaluskan (pegas di hero.js), tetapi fajar selalu tercapai.
  Teks babak 3 di Foto berwarna biru tua `#10163A` di atas langit terang
  (kontras ≥ 6:1); babak 1–2 putih di atas gradasi lebar & lembut dari pojok kiri-atas yang memudar habis sebelum
  babak 3. Jangan pakai elips/bercak gelap di belakang teks dan jangan ada gradasi yang berhenti mendadak (pemilik menolak:
  terlihat sebagai bulatan hitam dan garis).
- Tombol mengambang "Tanya admin" (`.fab`) tersembunyi selama hero, muncul halus setelah hero.
- Kursor: kursor bawaan tidak disembunyikan, tidak ada kursor kustom. Di hero: cahaya hangat lembut mengikuti kursor
  (HP: mengikuti jari) dan menyingkap fajar di sekitarnya. Di luar hero: tanpa efek kursor khusus.
- Navbar: kaca transparan ala Apple (isi 58%, blur 8px, saturate 1.8, garis tepi putih tipis; jangan terlalu blur).
  Selama hero: mode transparan `.di-hero` (lihat atas); setelahnya pil kaca muncul, baru hilang setelah scroll ke bawah ±220 px (geser + pudar halus .7s),
  muncul lagi saat scroll ke atas; muncul saat fokus
  keyboard; skip link "Lewati ke konten"; tanpa slide saat reduced-motion.
- Teks hero kontras ≥ 4.5:1 di semua babak (scrim), dan tidak menutupi kubah.
- Penanda Palestina: Kubah Shakhrah + Masjid Qibli (kompleks Al-Aqsa), pohon zaitun. Motif keffiyeh × semangka **tidak di dalam
  hero** (keputusan pemilik): tampil sebagai pembatas tepat setelah hero, di awal section berikutnya.
- Hero = **Foto** saja (keputusan pemilik); 3D diarsipkan di `reyhanadiva/lcdu-3d`, "Mozaik" & kanvas lama dihapus.
- Logo resmi: `assets/brand/` (PNG transparan; turunan web di `assets/brand/web/`, versi warna & putih). Jangan ubah bentuk,
  proporsi, atau huruf logo. Navbar/footer: warna di mode terang, putih di mode gelap; hero selalu putih.
- Palet **semangka-keffiyeh × logo** (diminta pemilik, sesi fondasi seni; menggantikan latar krem-persik lama):
  hijau LCDU = hijau logo persis `#7FA33F` (`--logo-hijau`, juga kulit muda semangka; dekor saja, bukan teks),
  hijau kulit tua `#1E6B3A` (`--kulit`), biru logo `#1724C0` (`--logo-biru`/`--lazuardi`), merah semangka `#E23B4A`
  (`--semangka`, dekor & judul sangat besar), merah tua `#B3202E` (`--semangka-tua`, teks merah & blok merah ber-teks),
  hitam keffiyeh `#111111` (`--keffiyeh`), putih (`--putih`), kunyit `#FFC21A` (tidak berubah). Latar dasar putih hangat
  `#FCF9F4`. **Peran**: hijau = Bahasa Arab & identitas LCDU (teks Arab = `--kulit`, keputusan pemilik; di malam = hijau
  logo), biru = Bahasa Inggris, merah = aksen hangat & blok besar (blok ber-teks selalu merah tua), hitam + putih = pola
  keffiyeh, kunyit = **hanya** tombol aksi (satu pengecualian dari pemilik: garis bawah frasa kunci di Biaya). Nama token lama dipertahankan supaya komponen tidak berubah:
  `--zamrud`/`--zamrud-ink` = `--kulit`. `--lazuardi`/`--zamrud` = **isi** (latar dengan teks putih);
  `--lazuardi-ink`/`--zamrud-ink` = **tinta** (teks, garis indikator; lebih terang di malam/mode gelap).
- Font (dipilih pemilik): **Fraunces** (judul, `--f-display`), Plus Jakarta Sans (teks), Reem Kufi (judul Arab),
  Noto Naskh Arabic (teks Arab). woff2 variabel di-host sendiri di `fonts/` (subset Latin/Arab, `font-display: swap`,
  preload Fraunces + Plus Jakarta), bukan CDN. Unbounded tidak dipakai lagi.
- Tata letak teks hero (dipilih pemilik). **Hero Foto**: teks di area
  langit — layar tegak di ±8–45% tinggi layar (kubah foto ada di 52–77%, teks tidak boleh menyentuhnya), desktop kiri-atas;
  pita gelap tipis di atas (wordmark) + bayangan elips di belakang teks babak 1–2, kontras ≥ 4.5:1 di semua babak. Petunjuk gulir di atas keffiyeh, di area pohon zaitun.
- Aset hero Foto: pasangan **tall** (1024×1536, night-tall + dawn-tall) dan **wide** (1536×1024, night-wide-v2 +
  dawn-wide) — keduanya lulus `tools/check-align.py` (≤ 4 px per zona pada lebar 1536, korelasi ≥ 0,40). Pasangan baru
  wajib lulus skrip itu dulu. `night-wide.png` lama tidak sejajar dan tidak dipakai. **Jangan pernah memperbesar gambar melampaui resolusi aslinya**; butiran film halus
  ditampilkan otomatis bila foto tampil lebih besar dari aslinya. Target unduhan hero di HP < 700 KB (sekarang ±150 KB AVIF).

## Prioritas berikutnya
1. Hero Foto (jalan di layar tegak & melebar): bila perlu foto/ilustrasi lebih detail, cahaya bertekstur, transisi fajar
   lebih sinematik. 3D tidak dikembangkan lagi (arsip di `lcdu-3d`).
2. Lanjut section lain satu per satu (pemilik ingin dibahas per section, perubahan berani boleh). Fondasi sudah ada
   (fase, benang, ornamen, gerak, konfigurasi). Masih memakai isi lama dan perlu didesain ulang:
   Semua section sudah didesain ulang (Pengantar sampai Footer). Berikutnya: data dari pemilik (README "Menunggu dari
   pemilik"), foto asli, lalu serah terima.
   (keempatnya sudah memakai fondasi seni).
   Fondasi seni (palet semangka-keffiyeh, ornamen v2, bingkai lengkung, foto stok) **disetujui pemilik**;
   `ornamen-test.html` masih ada — hapus bila pemilik tidak membutuhkannya lagi.
3. Sebelum serah terima ke IT: pertimbangkan Astro + komponen, optimasi gambar (AVIF/WebP), Lighthouse ≥ 90 mobile.

## Sesi audit mandiri (17 Nov 2026, branch `audit-perbaikan`)
Pemilik meminta audit seluruh halaman + perbaikan langsung. Selain Testimoni dinding foto (lihat di atas):
- **FAQ desktop ≥ 1000px** dua kolom: `.faq-kiri` (judul + cari + topik + `.faq-bantu` "Pertanyaanmu belum ada di sini?
  Tanya admin lewat WhatsApp", sticky) | `.faq-kanan` (daftar). HP tetap satu kolom.
- **Donasi desktop ≥ 1100px**: `.donate-bawah` = alur empat lentera TEGAK (Fraunces, kiri) | lembar setoran (kanan).
  900–1099px alur mendatar seperti sebelumnya; HP tegak.
- **Tombol "Tanya admin"** (`.fab`, di dalam `<aside aria-label="Bantuan cepat">`): kini lingkaran di semua layar (lihat
  sesi "bahasa"); nama aksesibel dari `aria-label`; menepi (`.is-kaki`) saat footer terlihat, karena footer sudah memuat WhatsApp.
- **Lenis hanya untuk `pointer: fine`** (mouse/trackpad; juga adaptif, lihat sesi "berat"). Di layar sentuh scroll native (`html{scroll-behavior:smooth}`
  untuk anchor) — Lenis di HP hanya menambah loop rAF tanpa efek (smoothTouch mati).
- Glyph raksasa Pilih kelas (`.side-glyph`) = `::before{content:attr(data-g)}` (dekor, bukan node teks).
- Area sentuh ≥ 44px (titik geser 40×44, topik FAQ, tautan langkah 1, tautan AWG, tautan legal) lewat padding + margin
  negatif (tata letak tidak berubah). Teks terkecil 12px (label hari jadwal, "menit, maks.", "Foto ilustrasi").
- ~~Logo nav/hero/footer: `lcdu-lockup-*-240.png`~~ → lihat sesi "revisi slide" (2 Des 2026): lockup lama TERPOTONG, dihapus.
- Diukur (server lokal + gzip, Lighthouse 12): HP Performance 80 → 80–84 (bervariasi antar-run), Accessibility 96 → 100, Best Practices 100,
  SEO 100; desktop 99/100/100/100. Sisa beban HP: inisialisasi hero Foto (`lentera-hd.js` ±250 ms, pengolahan kanvas fajar
  & bintang) dan skrip utama ±300 ms — tidak diubah (mengubah tampilan hero).

## Sesi "berat" (17 Nov 2026; pemilik: "web agak berat di komputer sederhana, Pilih kelas berat juga di laptop biasa")
- **Hero** (`lentera-hd.js`): (1) saat diam (p tetap, kursor tidak bergerak) kanvas digambar ±24 fps saja (bintang & lampu
  tetap berkelip); (2) **kualitas adaptif**: bila rata-rata waktu gambar > 11 ms (kanvas dikerjakan CPU), resolusi internal
  turun ×0,8 bertahap sampai 0,6, tidak naik lagi dalam satu kunjungan. Komputer biasa (kanvas GPU) tidak berubah.
  `hero.js` tidak menulis gaya teks babak bila p tidak berubah. Diukur (CPU 4x, 1366×768): hero 178 → ±71 ms/frame.
- **Lenis adaptif**: tidak dipasang bila `hardwareConcurrency ≤ 2`; dimatikan otomatis (kembali ke scroll bawaan, dikerjakan
  compositor) bila median jarak frame selama Lenis menggulir > 22 ms pada dua jendela 90 frame berturut-turut.
- **Pilih kelas**: (1) hover hanya dari gerakan mouse sungguhan (`pointermove` dengan movementX/Y, diabaikan 300 ms setelah
  scroll) — dulu isi yang bergeser di bawah kursor saat menggulir memicu pergeseran latar selebar layar di tengah scroll;
  (2) jaring `.orn-net--kain` di `#split` = `assets/ornaments/kain-jaring-tipis-{biru,hijau}.svg` (warna & alfa 10%
  dipanggang, background biasa) — tanpa mask & opacity elemen; (3) denyut pegangan 4× saja (bukan tanpa henti).
- **Struk Biaya**: baris donasi = "Donasi untuk Palestina ···· sebebasnya" (titik-titik seperti Biaya bulanan) + "(tidak wajib)"
  baris sendiri di bawah (`.rline-ket`, tidak terpecah). Kolom `minmax(0,max-content) minmax(20px,1fr) max-content`;
  ≤ 420px tepi struk 16px & huruf .88rem, ≤ 370px .82rem → satu baris sampai 360px (320px: label boleh turun).

## Sesi "laci & cineflow" (17 Nov 2026; inspirasi IG dari pemilik, dibuat ulang tanpa menyalin kode/aset)
- **FAQ = laci kartu indeks** (pemilik setuju; keluarga "benda kertas": struk, lembar ujian, lembar setoran, kartu arsip).
  Pola ARIA tabs: `#faq-tab` (role tablist) di dalam laci kayu berisi 9 tab = pertanyaan lengkap + nomor 01–09 (grid 3 kolom,
  HP 2, < 360px 1; baris saling menindih −16px); `#faq-kartu` = 9 tabpanel ditumpuk satu sel grid (desktop tinggi = jawaban
  terpanjang, tidak melompat; HP < 700px hanya panel aktif tampil). Panel: telinga "No. 0n", meta, pertanyaan Fraunces, jawaban,
  "Tautan". Warna tint palet bergilir krem/biru/hijau/merah muda/kertas (tinta #10163A ≥ 12:1; **kunyit tidak dipakai**).
  Muka laci: pita keffiyeh tipis, plat label "Yang sering ditanyakan · LCDU · Arsip pertanyaan" berbingkai kuningan, pegangan.
  Gerak: kartu baru naik dari laci + lama turun (keyframes `kartu-naik/turun`), tab terpilih terangkat 9px, sekali saat laci
  terlihat kartu pertama terangkat. Panah/Home/End (roving tabindex). Cari menyembunyikan tab yang tidak cocok + `<mark>` putih;
  0 hasil → laci disembunyikan + "Tidak ada yang cocok". `#faq-<id>` = id TAB → memilih & menggulir ke laci. Array FAQ &
  JSON-LD tidak berubah (9, diuji). Tinggi: desktop 779 px, HP 994 px.
- **Tim = cineflow**: `.tim-layar` lebar (16:7, HP 4:3) = orang terpilih — foto ASLI (manifest) + scrim, selain itu warna
  kelompok + jaring putih tipis (`kain-jaring-tipis-putih.svg`) + monogram raksasa putih 20%. Keterangan putih kiri bawah.
  Pita wajah `.tim-galeri` melintang di tepi bawah layar (−52px), 15 wajah 66×104 dalam tiga kelompok berlabel di bawahnya;
  tombol berbingkai kertas 3px, `clip-path` memotong atas-bawah 18px, terpilih = penuh + cincin kunyit (fokus sama). < 1200px
  pita digeser native. Ganti = lapis layar baru memudar+skala 1,04→1 di atas yang lama (maks. 2 lapis, yang lama dibuang 650 ms).
  Nama pendek di bawah wajah dihapus (nama di `aria-label` + `title`). Tinggi: desktop 801 px, HP 489 px.
- **Revisi "laci hidup"** (pemilik: "jomplang, kurang hidup & nyala"): desktop satu kolom — baris kepala (judul kiri, cari +
  bantuan kanan) lalu `.laci-meja` (laci 920px di tengah, bayangan meja). Kartu 78% lebar laci, rata bawah (`align-self:end`,
  min 300px desktop) → setinggi isinya, laci TIDAK bergeser. Kartu indeks: garis merah di bawah "Arsip pertanyaan LCDU",
  garis tulis (`--g` per warna, line-height 2) mengisi sisa kartu, kaki "Tautan" + "01 / 09". Laci = **hijau kulit**
  (muka berjaring putih + pita keffiyeh putih + plat kertas berbingkai kuningan "LCDU · 9 kartu" dari `FAQ.length`), ruang
  dalam hitam keffiyeh. **Lentera gantung** SVG (kuningan + kaca kunyit, dekor) di dalam `.laci-kotak`, di atas ujung kanan
  laci samping kartu, tali memudar ke atas, cahaya radial kunyit; berayun ±2,2° (6 s) & berpendar hanya saat `#faq.hidup`
  (IO), mati saat reduced-motion; ≤ 420px disembunyikan. `.faq{overflow-x:clip}` (cahaya tidak membuat halaman bergeser).
- **Tim: foto potret** — foto ASLI tidak dibentang selebar layar; berdiri di `.tim-layar-bingkai` (lengkung arkade 4:5, 86%
  tinggi layar, kanan, muncul dari tepi bawah, garis putih) di atas warna kelompok; HP keterangan maks 56% (`.tim-cine.ada-foto`).
  `build-photos.mjs --potret … team` kini 160/480/800. Pita: wajah 60×100, kelompok pertama/terakhir `margin:auto` (tengah
  bila muat, mulai kiri bila meluap). `.tim-layar` `width:100%` (aspect-ratio + min-height dulu melebarkan halaman di 768px).
- **Sesi 18 Nov**: FAQ kepala = judul, lalu satu baris (≥ 700px) kotak cari kiri (maks 440px, rata judul) + bantuan WhatsApp
  di sampingnya; jumlah hasil melayang di bawah kotak cari (HP: di alur). Tim: bingkai lengkung SELALU tampil, berdiri di atas
  pita wajah (`top:28px; bottom:66px`); tanpa foto = siluet + inisial (monogram raksasa layar dihapus). `?contoh-foto` memuat
  `assets/team-contoh/` (foto stok, HANYA pratinjau; situs publik tetap tanpa wajah stok). Unduh Pexels/Unsplash dari container
  ditolak proxy (domain belum diizinkan) — foto contoh belum ada.
- "Suasana kelas" (copier) **tidak dibuat**: kelas LCDU online semua (pemilik). Crest gallery (glitch/WebGL) ditolak.

## Sesi audit mandiri 2 (17 Nov 2026)
- ~~**FAQ ringkas**~~ (diganti laci kartu, sesi "laci & cineflow"): tanpa cari/topik hanya 5 pertanyaan pertama; tombol teks `#faq-lainnya` "Lihat 4 pertanyaan lainnya" /
  "Tampilkan lebih sedikit" (`aria-expanded`, fokus pindah ke pertanyaan ke-6). Cari & topik selalu menyaring SEMUA
  pertanyaan (tombol disembunyikan saat menyaring); `#faq-<id>` ke pertanyaan tersembunyi membuka semuanya dulu.
- **AWG**: kalimat tanpa "Menurut situs resminya" (fakta tetap dari situs AWG).
- **Alur donasi diperjelas** (pemilik: "ga jelas"): judul kecil "Ke mana donasimu mengalir?" + empat langkah berketerangan
  (Kamu berdonasi → Masuk ke rekening Yayasan [bank & atas nama dari site-config] → Disalurkan melalui AWG [Aqsa Working
  Group] → Untuk Palestina) dengan panah kunyit di antara lentera (ke bawah saat tegak, ke kanan saat mendatar 900–1099px).
  Benang = RUAS per simpul (`.alur-simpul:not(:last-child)::before`, dari pusat lentera 11px ke pusat lentera berikutnya,
  `100% + --g`) → tidak melewati lentera terakhir; panah tepat di tengah ruas pada garis yang sama. Ruas tergambar
  (scaleY/scaleX) & panah muncul berurutan sekali.
- **Jaringan pendidikan** (footer) seperti situs saudara: Yayasan, TK, SD, SMP, SMA Alfa Centauri, English Now — URL dari
  halaman Yayasan (dicek 17 Nov 2026). (Laporan "tautan spam" dari alat baca web ternyata keliru — pemilik sudah cek,
  halaman aman.)
- **Kantor LCDU** (permintaan pemilik; section baru `#lokasi` setelah FAQ, fase senja, `data-lentera`; mengacu kartu
  "Lokasi" situs SD dengan palet LCDU): kartu dua kolom — kiri judul kecil "Kantor LCDU" (h2, `data-judul`), alamat besar
  Fraunces (jalan biru + "Kota Bandung"; paragraf alamat kecil DIHAPUS — redundan, pemilik), baris WhatsApp Admin +
  "Chat", tombol "Petunjuk arah ↗"; kanan **fasad peta** (SVG ringan + pin semangka
  berdenyut) dan tombol "Tampilkan peta" yang baru memuat iframe Google Maps (`maps?q=lat,lng&output=embed`) saat
  diketuk — tanpa skrip pihak ketiga sebelum diminta. Data di `site-config.js` `kantor.*` (nama, jalan, kota, lengkap,
  peta, lat, lng). **Alamat "Jl. Diponegoro No. 48, Citarum, Bandung Wetan, Kota Bandung 40115"**: jalan dari pemilik,
  sisanya dari footer situs TK (Lokasi Diponegoro) — perlu konfirmasi pemilik. Footer "Hubungi kami" ala situs SD:
  baris 1 alamat SINGKAT `kantor.singkat` "Jl. Diponegoro No. 48, Bandung" (menaut ke peta), baris 2 nomor
  "0819-6009-333 (WhatsApp Admin)" (`whatsappAdmin.tampil`). Kolom footer desktop 1,25 / ,75 / 1,75 / 1,15 (satu baris
  di ≥ 1280px); HP: Hubungi kami selebar penuh di bawah identitas, lalu Jelajahi | Jaringan. Footer Jelajahi + "Lokasi kantor". Navbar tidak berubah.
- **Footer legal**: "© 2026 LCDU, Yayasan Taqwa Cerdas Kreatif. Seluruh hak cipta dilindungi." ("Bandung, Jawa Barat"
  dihapus, pemilik). **"Admin" berhuruf kapital** di semua teks (Tanya Admin, WhatsApp Admin, Hubungi Admin).
- **Bintang & komet di belakang kubah**: `.kaki-bintang`/`.kaki-komet` memakai masker langit `assets/hero/build/langit-wide.png`
  / `langit-tall.png` (dibuat dari foto malam: piksel langit biru gelap; garis cakrawala per kolom, minimum ±6 kolom supaya
  puncak menara/pohon tertutup), `mask-size: cover` + posisi sama dengan `object-position` foto (50% 27% / HP 50% 71%) →
  selalu sejajar dengan foto. Buat ulang masker bila foto malam diganti.
- **Footer bergerak** (permintaan pemilik, pengecualian dari "tiga jenis gerak"; dipertegas: "kurang kelihatan"): 26 bintang
  berkelip, 3 **bintang jatuh/komet** (`.kaki-komet`, siklus 7 / 9,5 / 12 s, melintas ±1 s), kabut tipis bergeser 28 s,
  lentera mengapung ±12px & berdenyut. Hanya transform/opacity, `animation-play-state` jalan hanya saat
  pita langit terlihat (`.hidup` dari IntersectionObserver), mati saat reduced-motion.

## Aturan kualitas
- **Animasi hanya transform & opacity** (clip-path bila perlu). Jangan menganimasikan properti tata letak (width, left,
  grid-template-columns, margin) — juga tidak lewat `@property` — dan jangan menggerakkan elemen lewat variabel CSS yang
  diwariskan ke banyak turunan. Ukur dengan CPU throttling 4x.
- Wajib menghormati `prefers-reduced-motion`, fokus keyboard terlihat, kontras teks cukup, tidak ada scroll horizontal di 390px.
- Animasi berhenti saat tidak terlihat (IntersectionObserver). Cek performa di HP kelas menengah, bukan hanya laptop.
- Uji di 1440×900 dan 390×844 sebelum push.
- Jangan mengarang fakta: harga (Rp100.000/term), jadwal, nama guru, nomor rekening hanya dari data yang ada (lihat README checklist).
- Ayat & hadits: cantumkan rujukan, minta pemilik verifikasi di quran.kemenag.go.id. Jangan mengeluarkan fatwa.
- Commit kecil dengan pesan Bahasa Indonesia yang jelas. Tanyakan sebelum push jika perubahan besar.

## Sesi "bahasa" (18 Nov 2026; pemilik: toggle ID / EN / AR, seluruh halaman, Arab = teks RTL saja, di hero + navbar)
- `i18n/i18n.js` (sinkron, tepat sebelum `site-config.js`) + `LCDU_I18N.terapkan()`; kamus `i18n/en.js`, `i18n/ar.js`
  dimuat lewat `document.write` (sama-origin, hanya bila bukan ID). `<head>` memasang `lang` + `.i18n-tunggu` (body
  tersembunyi sampai diterjemahkan; pengaman 4 s). Satuan = elemen berisi teks + elemen sebaris; kunci bertanda
  `<0>…</0>` (elemen ASLI dipakai ulang → kelas/data-*/pendengar tetap), atribut aria-label/title/placeholder/alt.
  Skrip utama: `var T = window.LCDU_T`, semua teks buatan skrip lewat `T()` (FAQ, Tim `peran: …`, pesan WA, status tes,
  aria geser, dst.). **Teks baru di skrip WAJIB lewat T()**, teks baru di HTML otomatis jadi kunci → tambahkan ke kedua
  kamus (cek: `tools/i18n-cek.py`). Pemilih `.bahasa` (role=group, bukan nav: dua pemilih = landmark ganda).
- Arab: `dir=rtl` per satuan, `--f-display/--f-body` + Noto Naskh, tanpa letter-spacing/miring, line-height judul 1,45.
  Pengantar: span `.k` "Bahasa" dibuang di EN/AR (penanda tidak dipakai = elemen dihapus).
- FAQ ringkas (pemilik: "kebesaran"): laci 820px, kartu ≥ 1000px selebar laci − 64px & semua setinggi kartu terpanjang
  (garis tulis), lentera di luar tepi kanan laci; section desktop 958 → 834 px, HP 930 → 861 px.
- Tim: **latar & bingkai berbeda per kelompok** (pemilik: "dibedain"; CSS `.tim-layar-isi.k-mgmt|k-en|k-ar`, selektor
  WAJIB lewat lapis itu, bukan `.tim-cine`, supaya lapis lama tidak berubah saat crossfade). Pengelola = batu merah muda +
  arkade LANCIP, bingkai lengkung lancip (mask SVG 400×500) ablaq merah tua/krem; Inggris = batu biru pucat + ubin bintang
  delapan, lengkung BULAT 21 batu biru/putih + kaki ubin belah ketupat; Arab = batu hijau pucat + arkade tapal kuda, MIHRAB
  (bidang persegi berjaring + garis alfiz, cincin ablaq hijau tua/krem, dua bintang delapan kuningan). Struktur:
  `.tim-layar-bingkai` (posisi + drop-shadow) > `.tim-bentuk` (bertopeng) > `.tim-lengkung` + `::after` (garis kuningan)
  + `.tim-bingkai-dalam`; `.tim-impost` di luar topeng, `top: var(--spring)`. Keterangan tinta; peran merah ≥ 4,9:1.
- Pilih kelas: `.cls-fokus` `repeat(2,minmax(0,max-content))` + `min-width:0` — terjemahan EN membuat butir fokus Arab
  melebarkan kolom keluar layar (laporan pemilik). Pengecek teks terpotong (scratchpad `potong.py`) bersih di id/en/ar ×
  1440/1280/1024/768/390.
- **Tanya Admin** = lingkaran KUNYIT 66px (HP 60px; hijau dulu tenggelam di blok hijau — pemilik: "kurang menonjol"),
  ikon WhatsApp tinta, cincin putih + garis tinta tipis; gelombang dua cincin kunyit (::before/::after, transform+opacity,
  skala 2,2) memancar tiap 4 s sampai pengunjung mengeklik (`.sudah`), tidak saat
  tersembunyi/reduced-motion; label "Tanya Admin" (keping tinta di kiri) saat hover/fokus + sekali 4 s saat pertama muncul
  (`.sapa`). Teks label tetap di `.fab-teks` (kunci i18n tidak berubah). Foto stok contoh: pemilik setuju
  (situs Vercel = mockup), tetapi unduhan Pexels/Unsplash ditolak proxy → belum ada; `?contoh-foto` siap.

## Sesi 19 Nov (2): nama satu baris + Jaringan pendidikan
- **Nama "Yayasan Taqwa Cerdas Kreatif" tidak boleh terpotong baris** (pemilik): skrip kecil sebelum `</body>` mengganti
  spasi di dalam nama dengan U+00A0 di semua simpul teks (+ MutationObserver untuk teks buatan skrip) SETELAH terjemahan →
  kunci i18n tidak berubah. Footer HP < 600px: Jelajahi (dua kolom tautan) & Jaringan selebar penuh supaya nama muat.
  `p{text-wrap:pretty}` global; `.foot-nama` `text-wrap:balance`.
- **Pita "Jaringan pendidikan"** (pemilik: "section our networks berisi logo unit Yayasan, jangan di footer"): di AKHIR
  Pengantar (`.jaringan`, setelah kalimat "beasiswa bahasa dari Yayasan …" — bukan langsung di bawah hero, karena pengunjung
  belum tahu LCDU itu apa). **Tanpa Yayasan** (pemilik: "jaringan gak perlu yayasan"; JS menyaring `^Yayasan`): TK, SD,
  SMP, SMA Alfa Centauri, English Now. **Logo resmi dari pemilik** (19 Nov 2026) → `assets/jaringan/{tk,sd,smp,sma,
  englishnow}.png`: latar putih diubah transparan (warna-ke-alfa, ambang 40 → garis bingkai tipis logo SMP ikut hilang),
  dipangkas, tinggi ≤ 240 px, dikuantisasi 96 warna (4–13 KB). `yayasan.png` = logo bintang Yayasan (disimpan, BELUM
  dipakai). Data = `site-config.js` `jaringan[]` (`logo`); tanpa `logo` → nama unit sebagai tulisan (`.jw`). Dikecilkan
  lagi (pemilik, 2×: "lebih kecil & lebih dekat ke atasnya"): logo 32–46 px (English Now 20–30 px), SATU baris di semua
  layar (grid 1fr ×4 + 1,4fr), label di kiri ≥ 1200px; jarak dari baris Yayasan ke garis pita 95 → 41 px (desktop), 50 →
  18 px (HP) (`margin-top` 0–10px, `padding-top` 12–16px); tinggi pita desktop ±83 px, HP ±98 px. Opacity .9 → 1 + naik 2px saat hover. Irisan semangka Pengantar kini di
  `.intro-panggung` (tidak menimpa pita). Daftar `data-i18n-lewati` (nama diri). Footer "Jaringan pendidikan" tetap
  memuat Yayasan (tautan teks).

## Belum lengkap (lihat juga checklist di README)
Foto asli (tim, kelas, testimoni), logo mitra, link formulir registrasi/Instagram/alamat, ejaan 5 nama guru,
nama yayasan di rekening. Perlu verifikasi pemilik: nomor WhatsApp admin 0819-6009-333 (dari lcdu.org), dan apakah
rekening Bank Muamalat di section Donasi memang untuk donasi Palestina (AWG).

## Sesi "revisi slide" (2 Des 2026; masukan tim LCDU "Revisi untuk web.pptx" + "Q And A LCDU OPEN REGISTRATION.docx")
Pemilik memilih per slide (slide 2 "gabung Pengantar + Kenapa" DITOLAK). Keputusan fakta (pemilik): **usia minimal 15**,
**1 term = 3 bulan**, jadwal dari Q&A, PDF FAQ dirapikan sesuai citra beasiswa.
- **Logo** (slide 1): lockup lama (`lcdu-lockup-*-240/360/720.png`) ternyata TERPOTONG (ekor "d" & "FOR A BETTER UMMAH"
  hilang) → dihapus. Turunan baru dari `assets/brand/lcdu-logo-wide.png` (utuh, padding 2%): `lcdu-lockup-{color,white}-{80,
  120,240}h.png` (rasio 2,575) dan **tanda "d" saja** `lcdu-mark-{color,white}-{64,96,128}h.png`. **Navbar = tanda saja**
  (36px, hero 42px; area sentuh ≥ 44px). Footer = lockup utuh 165px (tagline sudah di logo → `.foot-tagline` dihapus).
- **Kenapa** (slide 3): urutan & teks baru: Atmosfer Islami (foto Qur'an + القُرْآن) · Kurikulum berstandar internasional ·
  Kelas online terintegrasi · Guru tersertifikasi. Interaksi tetap (slide 2 ditolak).
- **Pilih kelas** (slide 4): strip 7 hari → `dl.jadwal` teks: Inggris Weekday Senin & Rabu 16.00–17.30, Weekend Sabtu
  12.30–15.15; Arab Weekday Selasa & Kamis 16.00–17.30 (Arab TIDAK punya kelas weekend menurut Q&A).
- **Biaya** (slide 5): label "Berapa biayanya?" kini Fraunces 600 1,7–2,6rem; baris donasi di struk dihapus.
- **Amanah** (slide 6): judul "Beasiswa ini adalah *amanah* yang kami titipkan untukmu." (grid 6:6); pengantar dari slide,
  kata "semampunya" DIHAPUS (kontribusi Rp100.000 wajib, jangan terbaca sukarela); label "Ketentuan beasiswa" dihapus
  (jadi `aria-label` pada `ol`).
- **Tim** (slide 7–9): kelompok "Pengelola" → **"Komite LCDU"**; tambah **Muhammad Afdholul Ihsan — Admin Media Sosial**
  (mgmt). Foto asli: OneDrive admin_lcdu_org `Picture/LCDU Teachers Nov 2026/JPG` (130 foto tanpa nama, sesi A–S) — menunggu
  pemetaan nama dari pemilik.
- **FAQ** (slide 10–11): 10 pertanyaan dari Q&A yang BELUM dibahas section lain (jadwal & susulan tes, kapan bayar, biaya
  lain + kalimat donasi wajib dari slide, dua program, lama belajar, laporan, sertifikat, buku, metode). Id tab tanpa tanda
  hubung (regex `#faq-[a-z]+`). PDF unduhan `assets/dokumen/LCDU-Tanya-Jawab.pdf` (13 tanya jawab) dari
  `tools/faq-pdf/tanya-jawab.html` → `python3 tools/buat-faq-pdf.py`. Kata "Non Profit"/"Biaya Registrasi 100K" diganti
  bahasa beasiswa/kontribusi.
- **Donasi** (slide 12–13): judul "Ikut berdonasi"; panel AWG tetap; **alur empat lentera dihapus**; dua lembar setoran
  sejajar (subgrid ≥ 900px): Palestina (`rekening`, "LCDU tidak mengambil sedikit pun dari donasi ini") & **Pengembangan
  LCDU** (`rekeningLcdu` 11.10.00.71.71; kalimat web lama "Kami menyadari bahwa operasional kami tentu membutuhkan penguatan
  dari segi materi…" DITULIS ULANG: "Mendukung operasional dan pengembangan LCDU, agar program beasiswa ini terus berjalan
  dengan baik."). Tombol salin per lembar (`.salin[data-salin]`), WA `konfirmasi` / `konfirmasiLcdu`. Ini mengubah keputusan
  lama "tidak ada Donasi LCDU terpisah" (disetujui pemilik).
- **Perlu verifikasi**: nama pemilik rekening — web lama "Yayasan **Cerdas Taqwa** Kreatif" vs nama resmi "Yayasan Taqwa
  Cerdas Kreatif" (situs memakai yang resmi).

## Sesi 3 Des 2026: foto tim, foto AWG, perbaikan pita Tim
- **Foto tim asli** (`assets/team/`, manifest): 8 orang dari OneDrive `Picture/LCDU Teachers Nov 2026/JPG` (pemetaan sesi →
  nama dari pemilik). Dipilih seragam polo LCDU, menghadap kamera; dipotong setengah badan 4:5 dari salinan 2000 px
  (DSC01131 Rahmat, 00412 Arie, 00938 Catur, 01068 Ihsan, 01084 Agus S., 01117 Syahril, 01635 Nina, 03001 Afdholul).
  8 orang lain masih siluet (README).
- **Pita wajah Tim** terpotong sejak anggota ke-16: ≥ 1200px semua wajah WAJIB muat → wajah 56px, celah 3px (±1150 dari
  1176 px). HP dengan foto: keterangan `max-width: calc(40% + 30px)`, nama 1,15–1,5rem (nama panjang tidak tertimpa bingkai).
- **Panel AWG** = foto ASLI kegiatan AWG dari pemilik (`assets/photos/awg-kegiatan-*`, crop di `build-photos.mjs`, manifest
  kini digabung). Karena berisi wajah, foto TIDAK ditimpa teks/scrim: < 1100px foto di atas + teks di bawah; ≥ 1100px foto
  kiri (7) | teks kanan (5) di atas #1E1B17. Label "Foto ilustrasi" & foto stok zaitun dihapus. Perlu izin AWG (README).
- Ejaan: **Tsara Desiana Kania** (bukan "Taara Dewiana").

## Sesi 3 Des 2026 (2): sapaan "Anda", judul, foto seragam
- **Sapaan = "Anda"** (keputusan pemilik): tidak ada "kamu", akhiran "-mu" (untukmu, kelasmu, Ceritamu…), "aku", "-ku" di
  teks halaman, aria/alt, teks buatan skrip, meta, PDF tanya jawab. Pertanyaan FAQ berbentuk orang pertama = "saya".
  Kamus EN/AR dipetakan ulang ke kunci baru (terjemahan tetap). Teks baru WAJIB memakai "Anda".
- **Judul setelah Beasiswa** (pemilik: judul potongan kalimat "aneh"): Testimoni "Cerita pelajar LCDU", Tim "Guru dan Komite
  LCDU", FAQ "Tanya jawab", Donasi "Donasi"; Pilih kelas "Pilih kelas". Amanah tetap teks slide tim LCDU ("… untuk Anda.").
- **Plat laci FAQ = tombol unduh PDF** (`a.laci-plat[download]`, ikon + "Unduh tanya jawab lengkap" / "PDF · 2 halaman",
  ≥ 44px); tautan unduh di `.faq-bantu` dihapus (tidak dobel); `.laci-depan` tidak lagi `aria-hidden` (pita & pegangan tetap).
- **Foto tim diseragamkan** (pemilik: "Arie gelap, peletakan beda-beda; acuan Catur"): dari sumber 2000 px, deteksi wajah
  (OpenCV Haar), potong 4:5 dengan lebar wajah = 42,7% lebar foto, pusat wajah di tengah horizontal & 38% tinggi (proporsi
  potret Catur); terang kulit (L* LAB, 60% tengah kotak wajah) dinaikkan ke minimal 128/255 lewat gamma pada L saja — **tidak pernah
  digelapkan** (versi pertama menggelapkan Syahril & Afdholul; pemilik: "terlalu gelap"); Arie 128. Foto baru wajib diproses sama.
- **FAQ dalam bahasa Indonesia** (pemilik: "tanya jawab kurang oke"): judul "Pertanyaan yang sering diajukan", navbar & footer
  "Pertanyaan" (EN tetap "FAQ"), tombol laci "Unduh semua pertanyaan", judul PDF sama.


## Sesi 4 Des 2026: logo Yayasan di baris Yayasan Pengantar
- Pita terpisah di akhir Pengantar (dulu "Jaringan pendidikan" 5 logo unit, sempat "Di bawah naungan") **DIHAPUS** — pemilik:
  "jangan redundant". Logo resmi Yayasan (`assets/jaringan/yayasan.png`, biru transparan, tinggi 240 px; versi putih
  `yayasan-putih.png` disimpan) kini **menggantikan ikon daun** di baris `.intro-yayasan` ("LCDU (…), beasiswa bahasa dari
  Yayasan Taqwa Cerdas Kreatif." — teks dipertahankan pemilik). `a.intro-logo` 56–72 px → `yayasan.url` (tab baru),
  `tabindex=-1` + `aria-hidden` karena nama Yayasan di kalimat sudah tautan yang sama. Logo unit & `jaringan[]` tetap
  (footer "Jaringan pendidikan" tidak berubah).
