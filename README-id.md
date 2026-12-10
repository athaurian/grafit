# Grafit

[🇬🇧 English](README.md)

Grafit adalah panduan belajar untuk mata kuliah tahun pertama Fasilkom UI. Aplikasi ini berjalan di browser dan menggabungkan materi mata kuliah, keterkaitan prasyarat, serta progres pribadi dalam satu antarmuka. Antarmuka tersedia dalam bahasa Inggris dan bahasa Indonesia, dan materi mata kuliah tetap dalam bahasa aslinya dengan label bahasa Indonesia terkurasi bila tersedia.

## Masalah

Mahasiswa tahun pertama Fasilkom UI mengambil lebih dari satu mata kuliah sekaligus. Materi yang memandu belajar mereka tersebar di berbagai tempat:

- Dokumen BRP dan silabus resmi di SCELE
- Berkas slide per topik
- Bacaan
- Arsip soal ujian
- Catatan pribadi

Proyek ini berangkat dari identifikasi sejumlah permasalahan utama yang dirumuskan dalam hipotesis berikut:

1. Mahasiswa diduga kesulitan menentukan urutan materi yang harus dipelajari lebih dahulu ketika tertinggal perkuliahan.
2. Rujukan belajar tersebar di berbagai wadah yang terpisah.
3. Mahasiswa belum memiliki peta prasyarat antarkonsep yang terintegrasi dengan pencatat cakupan materi belajar mandiri.

Grafit menggabungkan rencana mingguan, keterkaitan prasyarat, dan materi belajar yang sudah dipublikasikan dalam satu peta belajar. Grafit dirancang untuk membantu mahasiswa menentukan materi yang harus dipelajari berikutnya dan menemukan rujukan belajar lebih cepat dibandingkan kombinasi dokumen BRP dan folder SCELE yang biasa mereka akses.

## Demo langsung

Buka <https://athaurian.github.io/grafit/>. Situs Pages mengakses layanan FastAPI di <https://optiplex.tail1e8f95.ts.net>. Bagian [Penyiapan lokal](#penyiapan-lokal) menjelaskan persiapannya.

## Antarmuka

| Matriks                                                                          | Graf                                                                                                 |
| :------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------- |
| ![Matriks mingguan dengan topik mata kuliah dan progres](docs/assets/matrix.png) | ![Graf prasyarat yang berfokus pada topik-topik awal dari topik yang dipilih](docs/assets/graph.png) |

## Tampilan mata kuliah

| Bagian                | Fitur                                                                                                          |
| :-------------------- | :------------------------------------------------------------------------------------------------------------- |
| Matriks mingguan      | Telusuri topik per minggu dan lihat status setiap topik                                                        |
| Graf prasyarat        | Lacak keterkaitan topik dengan seret, gulir, perbesar, saring rantai, fokus topik, dan periksa detail          |
| Belajar               | Buka bacaan, latihan, rekomendasi, dan materi yang dipublikasikan untuk topik yang dipilih                     |
| Ringkasan             | Bandingkan cakupan gabungan dan per mata kuliah, lalu ekspor, impor, atau atur ulang progres semua mata kuliah |
| Pencarian dan Bantuan | Temukan topik lintas mata kuliah dan baca pintasan, arti status, serta panduan progres                         |
| Bahasa                | Ganti bahasa antarmuka antara bahasa Inggris dan bahasa Indonesia, dengan pilihan tersimpan di URL dan browser |
| Detail topik          | Tinjau prasyarat, topik yang dibuka, dan status audit                                                          |

Bahasa antarmuka dapat dibagikan melalui `?lang=en` atau `?lang=id`, dan tampilan Belajar menandai sumber berbahasa Indonesia dengan bendera bulat.

## Arsitektur

Grafit menggunakan Python di sisi server. `grafit_engine` memuat dan memvalidasi berkas mata kuliah, menjawab kueri graf, serta menghasilkan rekomendasi dan dokumen progres. `grafit_server` menyediakan API HTTP dengan FastAPI sekaligus menyajikan klien React hasil build.

Klien React di `web/src` menampilkan antarmuka.

## Progres lokal

- Progres disimpan di browser untuk setiap mata kuliah
- Ekspor satu berkas JSON, lalu impor di browser lain untuk memindahkan progres semua mata kuliah
- API menerima status terkini untuk menghitung setiap tampilan dan tidak menyimpan progres
- Tidak diperlukan akun atau sesi di sisi server

## Penyiapan lokal

Kebutuhan:

- Python 3.11 atau lebih baru
- [`uv`](https://docs.astral.sh/uv/)
- [`bun`](https://bun.sh/)
- GNU Make

Jalankan perintah berikut dari akar repositori:

```bash
make install
make build
uv run uvicorn grafit_server.app:app --reload --host 127.0.0.1 --port 8000
```

### Akses aplikasi

Buka <http://127.0.0.1:8000/>. FastAPI menyajikan aplikasi hasil build, dan `/error.html` menampilkan pratinjau halaman kesalahan saat aplikasi dimuat. Panduan [Arsitektur](docs/architecture.md#build-and-serving) menjelaskan model penyajiannya, termasuk perilaku 404.

## Deployment statis

Alur kerja di `.github/workflows/deploy-site.yml` menerbitkan situs ke <https://athaurian.github.io/grafit/> melalui GitHub Pages. Panduan [Deployment](docs/deployment.md) mencakup proses build Pages, layanan API, dan origin yang diizinkan.

## Cakupan saat ini

| Mata kuliah                  | Status data                   |
| :--------------------------- | :---------------------------- |
| Kalkulus 1                   | Arsip belum terverifikasi     |
| Dasar-Dasar Pemrograman 1    | Terkurasi                     |
| Matematika Diskret 1         | Dataset terkurasi tersanitasi |
| Komunikasi Bisnis dan Teknis | Draf belum terverifikasi      |
| Manajemen Bisnis             | Draf belum terverifikasi      |
| Pengantar Sistem Digital     | Arsip belum terverifikasi     |

Semua rujukan arsip belum diaudit. Setiap mata kuliah mempublikasikan materi Belajar dengan bacaan, latihan, dan rekomendasi publik. DDP 1 juga mempublikasikan judul slide dan lab yang telah disanitasi. Tautan prasyarat bersifat ilustratif sebagai usulan tim dan belum diaudit, sedangkan rekomendasi bukan panduan akademik resmi.

## Tim

| Kontributor                                                   | Kontribusi                                         |
| :------------------------------------------------------------ | :------------------------------------------------- |
| [Hanif Ilham Athaurrahman](https://github.com/athaurian)      | Pengembang utama dan pengelola                     |
| [Freinta Yemima Mokanne](https://github.com/raiynarey)        | Pengembangan dan kurasi data mata kuliah Kombistek |
| [Aiko Taneisha Najla Adifa](https://github.com/aikotaneishaa) | Pengembangan dan kurasi data mata kuliah Manbis    |

## Konteks proyek

Grafit adalah proyek kelompok untuk Dasar-Dasar Pemrograman 1 (DDP 1), Semester Gasal 2026/2027. Repositori publik adalah sumber pengumpulan tugas. Grafit adalah proyek mahasiswa independen dan tidak berafiliasi dengan Fasilkom UI atau SCELE.

## Dokumentasi

Mulai dari [Indeks dokumentasi](docs/index.md). Dokumen tersebut menjadi pusat rujukan untuk panduan terkini, skema mata kuliah, dan catatan sumber data. Panduan di dalamnya ditulis dalam bahasa Inggris.

## Lisensi

MIT untuk kode sumber. Lihat [LICENSE](LICENSE). Font Adwaita yang disertakan menggunakan SIL OFL 1.1, dan data mata kuliah memiliki ketentuan terpisah yang dijelaskan di [Data mata kuliah](docs/course-data.md).
