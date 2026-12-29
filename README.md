# Analisis Portofolio Produk Agribisnis

**Studi kasus Data Analyst | Studi Independen VINIX7 | Excel · Python · MySQL · Power BI**

Proyek ini menganalisis catatan produksi historis mitra agribisnis di Cangkringan, Yogyakarta, periode 2020–2025. Analisis dilakukan untuk memahami kinerja produk, mengevaluasi kualitas pencatatan, dan menyusun pertimbangan strategis dalam pengembangan portofolio produk.

Repositori ini merupakan dokumentasi portofolio pekerjaan nyata, bukan proyek simulasi atau paket perangkat lunak. Dataset mentah dan file kerja internal tidak disertakan untuk menjaga kerahasiaan informasi mitra. Gambar dashboard berasal dari ekspor laporan Power BI asli dengan sensor selektif.

## Latar belakang dan tujuan

Catatan produksi dan harga historis tersedia dalam beberapa tabel spreadsheet dengan tingkat kelengkapan dan konsistensi yang berbeda. Data tersebut perlu ditata dan diperiksa sebelum digunakan untuk mendukung keputusan pengembangan produk.

Tujuan proyek adalah memahami tren produksi dan stabilitas pertumbuhan, menilai konsistensi antartabel, mengelompokkan produk berdasarkan karakteristik historis, serta menyampaikan rekomendasi yang mempertimbangkan keterbatasan data.

## Alur pengerjaan

| Tahap | Alat | Hasil pekerjaan |
|---|---|---|
| Pemahaman dan persiapan data | Microsoft Excel | Identifikasi struktur rekap produksi, harga, periode, dan satuan produk. |
| Audit dan analisis eksploratif | Python | Rekonsiliasi catatan, analisis pertumbuhan, volatilitas, cakupan harga, dan segmentasi. |
| Analisis basis data | MySQL | Pengolahan metrik analitik melalui query dan views serta pemeriksaan konsistensi hasil dengan Python. |
| Visualisasi dan rekomendasi | Power BI | Empat halaman dashboard untuk ringkasan eksekutif, kinerja produk, strategi portofolio, dan kualitas data. |

Lihat dokumentasi [Excel](excel/README.md), [Python](python/README.md), [MySQL](sql/README.md), dan [metodologi](docs/methodology.md). Dokumen tersebut merangkum pekerjaan asli tanpa menyertakan file sumber internal.

## Dashboard Power BI

Keempat gambar berikut berasal dari **ekspor laporan Power BI asli**, bukan rekonstruksi atau visualisasi dengan data sintetis. Informasi sensitif seperti angka KPI, skala numerik, identitas produk, dan rincian audit ditutup secara permanen pada gambar. Sebagian bentuk grafik dipertahankan untuk memperlihatkan cara penyampaian tren dan perbandingan relatif. Gambar bersifat statis, bukan dashboard interaktif.

### 1. Ringkasan eksekutif

![Ringkasan eksekutif Power BI asli dengan sensor selektif](dashboard/01-executive-overview.png)

Menyajikan tren produksi historis, perbandingan produk dalam satuan sejenis, indikator utama, segmentasi, dan ringkasan strategi.

### 2. Kinerja produk

![Kinerja produk Power BI asli dengan sensor selektif](dashboard/02-product-performance.png)

Menyajikan perkembangan volume produksi, harga, pertumbuhan tahunan, CAGR, volatilitas, dan indeks historis berdasarkan pilihan produk.

### 3. Strategi portofolio

![Strategi portofolio Power BI asli dengan sensor selektif](dashboard/03-portfolio-strategy.png)

Menggunakan matriks pertumbuhan dan volatilitas, peringkat CAGR, serta evaluasi sensitivitas untuk mendukung penentuan prioritas evaluasi produk. Identitas, angka, dan rekomendasi spesifik per produk disamarkan.

### 4. Kualitas data

![Kualitas data Power BI asli dengan sensor selektif](dashboard/04-data-quality.png)

Mendokumentasikan struktur analisis rekonsiliasi, distribusi status audit, matriks produk-tahun, dan cakupan harga. Rincian audit internal disembunyikan.

## Temuan utama dan rekomendasi

| Temuan analisis asli | Implikasi dan rekomendasi |
|---|---|
| Volume produksi akhir periode lebih tinggi daripada awal periode pada produk yang diamati, tetapi beberapa seri mengalami penurunan tahunan. | Evaluasi keberlanjutan pertumbuhan, permintaan, dan kapasitas. Gunakan CAGR bersama volatilitas. |
| Portofolio memperlihatkan kelompok pertumbuhan yang relatif stabil dan berfluktuasi. | Bedakan strategi mempertahankan kinerja dan menginvestigasi fluktuasi sebelum menentukan prioritas pengembangan. |
| Terdapat catatan pembanding yang kosong dan perbedaan nilai antartabel. | Tetapkan sumber pencatatan utama dan lakukan rekonsiliasi bersama mitra. |
| Cakupan data harga belum lengkap untuk seluruh produk. | Lengkapi pencatatan harga, penjualan, dan biaya sebelum evaluasi finansial. |
| Produk menggunakan satuan fisik berbeda. | Agregasikan hanya dalam satuan sejenis dan gunakan indikator pertumbuhan tanpa satuan untuk perbandingan lintas produk. |

Baca [studi kasus lengkap](docs/case_study.md) untuk penjelasan dan pertimbangan strategis.

## Keterbatasan analisis

Catatan sumber bersifat sementara dan belum diverifikasi secara faktual dengan mitra. Kecocokan antarcatatan atau antaralat tidak membuktikan bahwa data operasional benar. Produksi tidak sama dengan penjualan, sedangkan harga saja tidak cukup untuk menghitung pendapatan atau profitabilitas. Segmentasi merupakan penyaringan awal untuk evaluasi strategis, bukan keputusan investasi final. Tidak ada klaim bahwa dashboard telah diterapkan secara operasional atau menghasilkan dampak finansial terukur.

## Kerahasiaan data

Data Excel asli, notebook internal, query yang memuat informasi privat, kredensial, file Power BI (.pbix), dan ekspor PDF internal tidak diunggah. Gambar publik masih memperlihatkan pola relatif pada beberapa grafik. Publikasi rincian tambahan memerlukan persetujuan mitra. Informasi dalam repositori ini bukan sumber data operasional perusahaan.

## Struktur dokumentasi

| Folder | Isi |
|---|---|
| [excel/](excel/) | Pemahaman dan persiapan data |
| [python/](python/) | Audit, EDA, dan segmentasi |
| [sql/](sql/) | Analisis MySQL |
| [dashboard/](dashboard/) | Empat gambar laporan Power BI asli dan keterangan sensor |
| [docs/](docs/) | Studi kasus, metodologi, dan keterbatasan |

**Konteks:** Proyek Berdampak dalam Program Studi Independen VINIX7. Lingkup Data Analyst mencakup pembersihan data, analisis eksploratif, visualisasi, serta penyusunan laporan analitik.
