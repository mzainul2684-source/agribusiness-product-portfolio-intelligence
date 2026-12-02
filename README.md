# Analisis Portofolio Produk Agribisnis | Product Portfolio Intelligence

**Demonstrasi data sintetis | Python · SQL · Data Quality · Business Intelligence**

Proyek ini mendemonstrasikan alur analisis data agribisnis dari audit kualitas data hingga penyaringan awal prioritas pengembangan produk. Seluruh identitas produk, volume produksi, harga, dan masalah rekonsiliasi bersifat fiktif dan dibuat secara independen. Repository ini tidak menyertakan catatan perusahaan, laporan internal, kredensial, notebook privat, atau file Power BI Import dari proyek asli.

![Alur analisis](assets/workflow.svg)

## Pertanyaan bisnis

- Produk mana yang memiliki pertumbuhan historis lebih tinggi dengan volatilitas pertumbuhan lebih rendah?
- Pada produk dan tahun mana catatan pembanding tidak tersedia atau berbeda nilainya?
- Seberapa sensitif klasifikasi portofolio terhadap perubahan metrik, batas klasifikasi, dan periode pengamatan?
- Bukti tambahan apa yang diperlukan sebelum mengambil keputusan pengembangan produk?

## Temuan utama demonstrasi

| Indikator | Hasil fiktif |
|---|---:|
| Produk / observasi produksi | 6 / 36 |
| Masalah audit | 12 / 36 (33,33%) |
| Cakupan harga berdasarkan produk | 5 / 6 (83,33%) |
| Median CAGR / YoY Volatility | 14,78% / 9,47 pp |
| Segment Agreement | 18 / 24 (75%) |
| Segmentasi | 2 Growth Priority, 1 Volatile Growth, 1 Steady Growth, 2 Review Required |

![Pratinjau analisis data sintetis](assets/demo_preview.svg)

Pratinjau di atas merupakan grafik statis yang dihasilkan dari analisis data sintetis, **bukan screenshot Power BI**. Demo Bio B memiliki CAGR tertinggi, tetapi volatilitasnya tinggi dan tidak memiliki catatan harga. Demo Bio A dan E berada pada kelompok pertumbuhan relatif tinggi dan volatilitas relatif rendah. Temuan ini menggambarkan strategic screening, bukan rekomendasi bagi perusahaan nyata.

## Cara menjalankan ulang analisis

Pipeline utama menggunakan Python 3.10 atau lebih baru dan hanya membutuhkan standard library. Jalankan dari folder utama repository:

```powershell
python scripts/generate_demo_data.py
python scripts/run_demo.py
python scripts/test_demo.py
python scripts/test_sql_demo.py
```

Generator deterministik menulis ulang empat CSV input sintetis. Pipeline analisis menghasilkan empat CSV dan satu ringkasan JSON dalam `reports/demo/`. Pengujian SQL compatibility menggunakan SQLite, **bukan** MySQL. Lihat [panduan MySQL](docs/mysql_setup.md) untuk pengaturan dan validasi langsung pada server. Notebook opsional membutuhkan Jupyter dan ipykernel. Buka notebook dan pilih Run All. Analisis utama diimpor dari modul Python yang sudah diuji.

## Struktur repository

| Folder | Isi |
|---|---|
| `data/synthetic/` | CSV produk, produksi, pembanding, dan harga fiktif |
| `scripts/` | Generator deterministik, analisis, dan validasi |
| `notebooks/` | Audit, EDA, dan sensitivity analysis |
| `sql/` | Schema MySQL 8.0, seed data, analytical views, dan validasi |
| `reports/demo/` | Hasil analisis yang dapat direproduksi |
| `assets/` | Diagram alur, ERD, dan pratinjau statis |
| `dashboard/` | Dokumentasi desain Power BI dan field mapping |
| `docs/` | Data dictionary, metodologi, dan panduan MySQL |

![ERD database demonstrasi](assets/erd.svg)

## Metodologi dan keterbatasan

Lihat [metodologi analisis](docs/methodology.md) dan [data dictionary](docs/data_dictionary.md). Metode yang digunakan meliputi rekonsiliasi berdasarkan kombinasi produk-tahun, YoY Growth, CAGR, simpangan baku populasi, CV, segmentasi berdasarkan median, dan empat skenario pembanding. Harga yang tidak tersedia tetap dianggap missing. Pertumbuhan harga tidak dihitung dengan melompati tahun yang tidak memiliki harga. Volume produksi hanya dijumlahkan dalam satuan yang sama. Produksi bukan penjualan dan harga bukan pendapatan. Enam observasi tahunan per produk mendukung analisis deskriptif, bukan forecasting atau inferensi kausal. Batas median bersifat relatif terhadap sampel. Segment Agreement mengukur konsistensi klasifikasi, bukan akurasi prediksi atau risiko bisnis. Verifikasi faktual tidak berlaku pada data fiktif.

## Status validasi dan publikasi

- Pengujian Python: **11/11 PASS** pada lingkungan pembuatan paket dan pengujian lokal.
- Pengujian kompatibilitas Python–SQL (SQLite): **538/538 PASS**.
- Validasi MySQL Server lokal: **16/16 PASS**.
- Median CAGR dan YoY Volatility terkonfirmasi sebesar 14,78% dan 9,47 pp.
- Eksekusi Jupyter Notebook: **3/3 PASS** pada lingkungan pembuatan paket.
- Implementasi Power BI versi publik dan pengukuran performa BI secara kuantitatif belum divalidasi.
- Pratinjau dashboard merupakan visualisasi statis berdasarkan data sintetis.
- Hasil pengujian proyek privat tidak berlaku untuk demonstrasi ini.
- Data perusahaan asli, laporan privat, kredensial, dan screenshot dashboard internal tidak didistribusikan. Tinjau setiap file baru sebelum staging atau publikasi.
