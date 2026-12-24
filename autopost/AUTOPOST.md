# Posting artikel otomatis: Bata Merah Cap GT

Dibaca oleh setiap sesi terjadwal sebelum menulis. Situs: https://batamerahcapgt.pages.dev (Cloudflare Pages).
Branch `site` di repo ini adalah sumber situs; setiap push ke `site` otomatis di-deploy oleh GitHub Actions
(`.github/workflows/deploy-site.yml`) dan URL yang berubah dikirim ke IndexNow.

## Jadwal dan jumlah
- Tugas berjalan setiap 3 hari di cloud (tidak bergantung laptop pemilik).
- **10 artikel** per jalan (ditetapkan pemilik, 21 Des 2026). Bila judul berstatus "antre" habis, terbitkan yang
  tersisa saja dan laporkan.

## Antrean
- Antrean aktif: `autopost/antrean-01.json` sampai `autopost/antrean-15.json`. Ambil judul berstatus "antre" sesuai
  **urutan baris di file, dari atas ke bawah** (bukan urutan id), dari file bernomor terkecil yang masih punya judul "antre".
- **Kata kunci pembeli didahulukan** (ketetapan pemilik, 25 Des 2026): `antrean-01.json` berisi 80 judul bertanda
  `"prioritas": "pembeli"`, dibagi 8 gelombang (`"gelombang"` 1–8). Terbitkan semuanya sebelum judul lain.
- Setiap item sudah membawa `kata_kunci` (kata kunci utama dari daftar pemilik), `kelompok`, dan `link_to`.
- `autopost/queue-1.json` s.d. `queue-6.json` adalah antrean lama (arsip). Jangan diambil lagi; hanya dipakai untuk
  melihat judul yang sudah terbit.
- Jangan menambah atau mengubah judul di antrean. Boleh merapikan sedikit judul saat menulis `<h1>` dan `headline`
  (tata bahasa), selama maksud dan kata kuncinya tetap.

## Fakta usaha (hanya ini yang boleh dipakai sebagai fakta Cap GT)
- Nama: Bata Merah Cap GT. Pabrik di Kp. Gunung Tangkil No.27 RT 001/003, Cibeber I, Kec. Leuwiliang, Kab. Bogor 16640. Berdiri sejak 2005.
- Produk: bata merah press ukuran 20 × 10 × 5 cm (satu ukuran saja), dibuat dengan mesin press.
- Minimal order 6.000 pcs.
- Harga kisaran: area Bogor (Kota & Kabupaten) Rp750–850 per pcs; Jakarta, Depok, Tangerang, Bekasi Rp850–1.000 per pcs. Harga pasti dikonfirmasi lewat WhatsApp.
- Kebutuhan ±72 pcs per m² dinding setengah bata (angka kalkulator situs), ditambah cadangan pecah ±5%. 6.000 pcs ≈ 83 m² tanpa cadangan, ≈ 79 m² dengan cadangan 5%.
- WhatsApp 0857-7508-6316 (https://wa.me/6285775086316). Jam buka Senin–Sabtu 07.00–17.00.
- Gambar yang tersedia ada di `site/img/` (pakai nama file yang ada saja).
- Cap GT TIDAK menjual bata jumbo, bata berlubang, bata ekspos khusus, roster, coating, semen, atau pasir, dan TIDAK
  menyediakan jasa pasang. Bila judul membahas hal itu, jelaskan secara jujur dan umum, lalu tawarkan yang memang
  ada: bata merah press 20 × 10 × 5 cm.

## Kata kunci (wajib)
- Baca `autopost/KATA-KUNCI.md`. Kata kunci utama tiap artikel = `kata_kunci` item antrean (boleh ditulis dalam
  bentuk turunan yang lebih spesifik sesuai judul, mis. "kebutuhan bata merah rumah tipe 45 2 lantai").
- **Kata "batu" dilarang** di mana pun dalam artikel baru (judul, h1, deskripsi, isi, FAQ, alt gambar). Pakai
  "bata merah" atau "bata". Skrip menolak artikel yang mengandung kata itu.
- Simpan kata kunci yang dipakai di item antrean (`"kata_kunci"`) dan tulis di `LOG.md`.

## Artikel prioritas pembeli (`"prioritas": "pembeli"`)
- Pembacanya sudah berniat membeli. Paragraf pertama langsung menjawab pencariannya (harga, jumlah, lokasi, cara pesan),
  baru penjelasan rinci.
- Halaman `link_to` adalah halaman utama untuk kelompok kata kunci itu. Artikel membahas pertanyaan yang lebih khusus dan
  menautkan ke halaman itu di paragraf awal, dengan teks tautan yang memuat kata kuncinya. Jangan mengulang isi halaman itu.
- Tulis nama wilayah hanya bila isinya memang berkaitan (jarak, ongkir, akses truk). Jangan mengaku punya cabang, agen,
  gudang, atau toko di luar pabrik Leuwiliang, dan jangan menyebut Cap GT sebagai "agen Jakarta".
- Judul tentang pembelian di bawah 6.000 pcs, bata jumbo, atau terakota: jelaskan jujur bahwa minimal order Cap GT
  6.000 pcs dan hanya menjual bata press 20 × 10 × 5 cm, lalu beri jalan keluarnya.
- Ongkos kirim, isi muatan truk, dan cara bayar Cap GT belum ditetapkan di file ini: tulis sebagai praktik umum dan
  arahkan konfirmasi lewat WhatsApp.

## Aturan isi (wajib)
- Tujuan setiap artikel: pembaca benar-benar mendapat ilmu yang bisa langsung dipakai, lalu yakin memesan bata
  merah dari Cap GT. Tulis untuk pemilik rumah, tukang, dan kontraktor, dalam bahasa Indonesia yang wajar.
- **Minimal 1.000 kata isi** (skrip menolak di bawah 1.000), tanpa mengulang kalimat atau mengisi dengan kata kosong.
- Isi harus detail dan teknis sesuai praktik lapangan:
  - Artikel hitungan: tulis rumus, langkah hitung, dan **tabel contoh** dengan angka kasus di judul (luas dinding,
    dikurangi bukaan pintu/jendela bila relevan, ×72 pcs/m², + cadangan 5%, kebutuhan semen/pasir sebagai kisaran
    praktik umum, perkiraan biaya bata memakai kisaran harga Cap GT). Sebutkan asumsi yang dipakai.
  - Artikel pemasangan/masalah: urutan kerja bernomor, ukuran dan takaran yang umum dipakai, kesalahan yang sering
    terjadi, cara memeriksa hasil, dan kapan perlu memanggil ahli struktur.
  - Artikel perbandingan/mutu: tabel perbandingan, cara menguji sendiri di lapangan, dan kesimpulan yang jujur
    (sebutkan juga kapan bahan lain lebih cocok).
- Bagian terakhir isi (sebelum FAQ) berjudul `<h2>` seperti "Pesan bata merah untuk …" berisi: jumlah bata yang perlu
  dipesan untuk kasus di artikel, ukuran bata Cap GT, minimal order 6.000 pcs (dan cara menyiasatinya bila
  kebutuhan lebih kecil, mis. patungan atau stok untuk tahap berikutnya), kisaran harga per wilayah, tautan ke
  `../#hitung` (kalkulator) dan WhatsApp `https://wa.me/6285775086316`. Nada mengajak, tidak memaksa.
- Satu artikel = satu sudut pandang yang jelas berbeda. Sebelum menulis, cek `site/sitemap.xml` dan artikel yang sudah
  terbit dari antrean. Bila judul pada dasarnya sama dengan halaman yang ada atau dengan artikel lain di gelombang
  yang sama, tandai `"status": "lewati"` dengan alasan singkat di `catatan`, lalu ambil judul berikutnya. Judul kasus
  berangka (ukuran ruangan, panjang pagar, tipe rumah) TIDAK dianggap sama selama angka hitungannya berbeda, tetapi
  pembahasannya harus menyesuaikan kasus itu, bukan menyalin artikel lain dengan angka diganti.
- Jangan mengarang: tidak ada testimoni, ulasan, jumlah proyek, nama klien, sertifikat, hasil uji lab, rating, atau
  klaim "termurah/terbaik/terpercaya/bersertifikat SNI". Bata Cap GT tidak punya hasil uji SNI yang dipublikasikan.
- Angka umum di luar fakta usaha (takaran adukan, upah, harga semen/pasir, dll.) disebut sebagai kisaran/praktik umum,
  dan cek dulu lewat pencarian web bila menyangkut harga atau aturan yang bisa berubah. Jangan cantumkan harga
  pesaing atau harga pasar yang tidak bisa dicek. Untuk hal struktur (gempa, rumah 2 lantai, dinding tinggi), sebut
  rujukan resmi (mis. SNI, pedoman Kementerian PUPR) secara umum dan sarankan konsultasi ahli; jangan mengarang nomor pasal.
- Judul `<title>` maksimal ±60 karakter dan diakhiri ` | Cap GT`. Meta description 120–155 karakter.
- Isi memakai `<h2>`, `<h3>`, `<p>`, `<ul>/<ol>`, `<table>`, `<div class="box"><p>…</p></div>` untuk catatan.
  Tautan internal relatif seperti `../harga-bata-merah-bogor/`. Minimal 3 tautan internal ke halaman yang ada
  (termasuk `link_to` dari antrean).
- Jangan menulis halaman per kecamatan/kota.

## Langkah setiap jalan
Repo: `fachrizalabdullah/BATA-MERAH-CAP-GT`, branch `site`. Cara yang dianjurkan: sambungkan repo dengan akses push,
clone branch `site` (`git clone --depth 1 --branch site ...`), kerjakan langkah 2–5 di clone itu, lalu commit dan push
ke `site` (langkah 6). Bila git tidak tersedia, pakai alat konektor GitHub (`get_file_contents`, `push_files`).
1. Baca file ini, `autopost/KATA-KUNCI.md`, file antrean aktif, `site/sitemap.xml`, `site/llms.txt`,
   `site/panduan/index.html`, satu-dua artikel yang sudah ada sebagai contoh gaya, daftar `site/img/`, dan kepala
   `autopost/tools/new_article.py` (format spec).
2. Ambil 10 judul "antre" teratas sesuai urutan baris di file antrean (lewati yang mengulang, lihat aturan isi).
3. Untuk setiap judul: pilih 1–3 halaman `related` (termasuk `link_to`). Tulis `spec.json` (format di kepala
   `new_article.py`); slug dari judul (huruf kecil, tanda minus, maks ±7 kata, tanpa kata "batu"). Jalankan
   `python3 autopost/tools/new_article.py spec.json --date YYYY-MM-DD` dari akar repo. Bila gagal, perbaiki spec dan ulangi.
4. Perbarui item antrean (pertahankan format file: satu item per baris): `"status": "terbit"`, tambahkan
   `"published": "YYYY-MM-DD"`, `"url"` halaman baru, dan `"kata_kunci"` yang dipakai. Judul yang dilewati:
   `"status": "lewati"` dan `"catatan"` berisi alasannya.
5. Tambahkan satu baris ke `autopost/LOG.md`: tanggal, judul + URL + kata kunci utama yang terbit, id yang dilewati.
6. Commit semua file yang dibuat atau diubah skrip (halaman baru, `site/panduan/index.html`, halaman related,
   `site/sitemap.xml`, `site/llms.txt`), file antrean, dan `autopost/LOG.md` dalam SATU commit dengan pesan
   `Artikel otomatis YYYY-MM-DD: N artikel`, lalu push ke `site`. Jangan pakai `[skip ci]`: push inilah yang memicu
   deploy ke Cloudflare Pages dan pengiriman URL ke IndexNow (Bing, Yandex, dll.).
7. Setelah beberapa menit, buka dua URL artikel baru untuk memastikan sudah tayang (jangan push ulang bila belum).
8. Laporkan ke pemilik: tabel judul + URL + kata kunci utama yang terbit, id yang dilewati beserta alasannya, sisa
   judul "antre", dan kegagalan bila ada.
