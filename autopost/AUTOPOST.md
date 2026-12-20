# Posting artikel otomatis: Bata Merah Cap GT

Dibaca oleh setiap sesi terjadwal sebelum menulis. Situs: https://batamerahcapgt.pages.dev (Cloudflare Pages).
Branch `site` di repo ini adalah sumber situs; setiap push ke `site` otomatis di-deploy oleh GitHub Actions
(`.github/workflows/deploy-site.yml`) dan URL yang berubah dikirim ke IndexNow.

## Jadwal dan jumlah
- Tugas berjalan setiap 3 hari di cloud (tidak bergantung laptop pemilik).
- **10 artikel** per jalan (diminta pemilik, 21 Des 2026). Jika dalam satu jalan judul berstatus "antre" habis,
  terbitkan yang tersisa saja dan laporkan.

## Fakta usaha (hanya ini yang boleh dipakai sebagai fakta Cap GT)
- Nama: Bata Merah Cap GT. Pabrik di Kp. Gunung Tangkil No.27 RT 001/003, Cibeber I, Kec. Leuwiliang, Kab. Bogor 16640. Berdiri sejak 2005.
- Produk: bata merah press ukuran 20 × 10 × 5 cm (satu ukuran saja).
- Minimal order 6.000 pcs.
- Harga kisaran: area Bogor (Kota & Kabupaten) Rp750–850 per pcs; Jakarta, Depok, Tangerang, Bekasi Rp850–1.000 per pcs. Harga pasti dikonfirmasi lewat WhatsApp.
- Kebutuhan ±72 pcs per m² dinding setengah bata (angka kalkulator situs), ditambah cadangan pecah ±5%. 6.000 pcs ≈ 83 m² tanpa cadangan, ≈ 79 m² dengan cadangan 5%.
- WhatsApp 0857-7508-6316 (https://wa.me/6285775086316). Jam buka Senin–Sabtu 07.00–17.00.
- Gambar yang tersedia ada di `site/img/` (pakai nama file yang ada saja).

## Kata kunci (wajib)
- Baca `autopost/KATA-KUNCI.md` sebelum menulis. Setiap artikel menyasar satu kata kunci utama yang belum dipakai
  halaman lain, mengikuti aturan di file itu. Simpan sebagai `"kata_kunci"` di item antrean dan tulis di `LOG.md`.

## Aturan isi (wajib)
- Bahasa Indonesia yang wajar, untuk pembeli dan tukang. Minimal 700 kata isi (skrip menolak di bawah 600).
- Satu artikel = satu sudut pandang yang jelas berbeda dari halaman yang sudah ada. Sebelum menulis, baca daftar
  halaman di `site/sitemap.xml` dan judul `<h1>` halaman yang mirip. Jika judul antrean pada dasarnya sama dengan
  halaman yang sudah ada (atau dengan artikel yang sudah terbit dari antrean), tandai `"status": "lewati"` dengan
  alasan singkat di `catatan`, lalu ambil judul berikutnya. Banyak judul di antrean mirip satu sama lain; lewati yang mengulang.
- Jangan mengarang: tidak ada testimoni, ulasan, jumlah proyek, nama klien, sertifikat, hasil uji lab, rating, atau
  klaim "termurah/terbaik/terpercaya/bersertifikat SNI". Bata Cap GT tidak punya hasil uji SNI yang dipublikasikan.
- Angka umum di luar fakta usaha (campuran adukan, upah, harga semen, dll.) disebut sebagai kisaran/praktik umum,
  dan cek dulu lewat pencarian web bila menyangkut harga atau aturan yang bisa berubah. Jangan cantumkan harga
  pesaing atau harga pasar yang tidak bisa dicek.
- Judul `<title>` maksimal ±60 karakter dan diakhiri ` | Cap GT`. Meta description 120–155 karakter.
- Isi memakai `<h2>`, `<p>`, `<ul>/<ol>`, `<table>` (boleh), `<div class="box"><p>…</p></div>` untuk catatan.
  Tautan internal relatif seperti `../harga-bata-merah-bogor/`. Minimal 2 tautan internal ke halaman yang ada.
- Jangan menulis halaman per kecamatan/kota (sudah dikeluarkan dari antrean).

## Langkah setiap jalan
Repo: `fachrizalabdullah/BATA-MERAH-CAP-GT`, branch `site`. Cara yang dianjurkan: sambungkan repo dengan akses push,
clone branch `site` (`git clone --depth 1 --branch site ...`), kerjakan langkah 2–5 di clone itu, lalu commit dan push
ke `site` (langkah 6). Bila git tidak tersedia, pakai alat konektor GitHub (`get_file_contents`, `push_files`) seperti
di bawah.
1. Ambil dari branch `site`: file ini, `autopost/KATA-KUNCI.md`, file antrean yang sedang dipakai, `site/sitemap.xml`, `site/llms.txt`,
   `site/panduan/index.html`, `site/ciri-bata-merah-berkualitas/index.html`, daftar isi folder `site/img/`, dan
   `autopost/tools/new_article.py`. Simpan di folder kerja dengan path yang sama (misalnya `site/panduan/index.html`).
   Untuk `site/img/`, cukup buat file kosong dengan nama yang sama (skrip hanya mengecek namanya).
   Jika folder `site/` belum ada di branch, berarti salinan awal situs belum dibuat: laporkan dan berhenti.
2. Hitung jumlah artikel (lihat Jadwal). Ambil judul teratas dengan `"status": "antre"` dari file antrean berurutan
   `autopost/queue-1.json`, lalu `queue-2.json`, `queue-3.json`, `queue-4.json`, `queue-5.json`, `queue-6.json`
   (total 1.173 judul). Buka file berikutnya hanya jika file sebelumnya sudah tidak punya judul berstatus "antre".
3. Untuk setiap judul: pilih 1–3 halaman `related` (termasuk `link_to` dari antrean) dan ambil juga file
   `site/<halaman>/index.html`-nya. Tulis `spec.json` (format ada di kepala `new_article.py`); slug dibuat dari judul
   (huruf kecil, tanda minus, maks ±6 kata). Jalankan `python3 autopost/tools/new_article.py spec.json --date YYYY-MM-DD`.
   Jika gagal, perbaiki spec dan ulangi.
4. Perbarui item antrean (pertahankan format file: satu item per baris): `"status": "terbit"`, tambahkan `"published": "YYYY-MM-DD"`, `"url"` halaman baru, dan
   `"kata_kunci"` (kata kunci utama artikel itu).
   Judul yang dilewati: `"status": "lewati"` dan `"catatan"` berisi alasannya.
5. Tambahkan satu baris ke `autopost/LOG.md`: tanggal, judul + URL + kata kunci utama yang terbit, judul yang dilewati.
6. Kirim SEMUA file yang dibuat atau diubah skrip (halaman baru, `site/panduan/index.html`, halaman related,
   `site/sitemap.xml`, `site/llms.txt`), file antrean dan `autopost/LOG.md` dalam SATU commit/push (atau SATU
   `push_files`) ke branch `site` dengan pesan `Artikel otomatis YYYY-MM-DD: N artikel`. Push memicu deploy otomatis
   dan pengiriman URL ke IndexNow (Bing, Yandex, dll.).
7. Setelah beberapa menit, buka dua URL artikel baru untuk memastikan sudah tayang (jangan push ulang bila belum).
8. Laporkan ke pemilik: daftar judul + URL + kata kunci utama yang terbit, yang dilewati, dan jika ada kegagalan.
