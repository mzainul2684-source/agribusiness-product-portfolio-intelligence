# Analisis Portofolio Produk Agribisnis

**Studi kasus analisis data bisnis nyata | Studi Independen VINIX7 | Python · SQL · Power BI**

Proyek ini berfokus pada analisis kinerja produksi historis, kualitas data, dan penentuan prioritas evaluasi pengembangan produk pada mitra agribisnis di Cangkringan, Yogyakarta. Analisis asli menggunakan catatan operasional mitra periode 2020–2025.

Repositori ini menyajikan metodologi, temuan kualitatif, rekomendasi bisnis, serta dokumentasi dashboard Power BI. Data sintetis yang dibuat secara terpisah disediakan agar kode analisis dapat dijalankan ulang tanpa membuka data internal perusahaan.

[Studi kasus dan rekomendasi bisnis](docs/case_study.md) · [Panduan menjalankan ulang analisis](docs/reproducibility.md) · [Dokumentasi Power BI](dashboard/README.md)

## Latar belakang

Catatan produksi historis mitra tersebar dalam beberapa tabel spreadsheet. Sebelum data digunakan untuk mendukung pengambilan keputusan, diperlukan pemeriksaan konsistensi pencatatan, analisis pertumbuhan dan volatilitas produksi, serta identifikasi keterbatasan data.

## Tujuan proyek

- Mengidentifikasi tren produksi dan pertumbuhan historis produk.
- Memeriksa kelengkapan serta konsistensi data antartabel.
- Mengelompokkan produk berdasarkan pertumbuhan dan volatilitas produksi.
- Menyusun visualisasi dan rekomendasi bisnis sebagai dasar evaluasi manajemen.

## Alur analisis

![Alur analisis](assets/workflow.svg)

1. Menata ulang tabel produksi dan harga menjadi observasi berdasarkan produk dan tahun.
2. Memeriksa data kosong, merekonsiliasi catatan pembanding, serta menyeragamkan identitas dan satuan produk.
3. Melakukan analisis eksploratif menggunakan pertumbuhan tahunan (YoY), CAGR, dan statistik deskriptif.
4. Melakukan segmentasi portofolio berdasarkan pertumbuhan relatif dan volatilitas serta menguji sensitivitas klasifikasi.
5. Menerjemahkan temuan menjadi rekomendasi bisnis dan visualisasi Power BI.

## Temuan dari studi kasus asli

Temuan berikut berasal dari catatan mitra. Angka produksi, harga, peringkat produk, dan rincian ketidaksesuaian internal tidak dipublikasikan.

| Temuan | Implikasi dan rekomendasi |
|---|---|
| Volume produksi akhir periode lebih tinggi dibandingkan awal periode pada produk yang diamati. | Evaluasi permintaan, kapasitas, dan margin sebelum melakukan ekspansi. |
| Beberapa produk mengalami penurunan tahunan meskipun bertumbuh dalam jangka panjang. | Pertimbangkan volatilitas selain pertumbuhan untuk menilai stabilitas kinerja. |
| Tabel pembanding memiliki data kosong dan nilai yang tidak konsisten. | Tetapkan sumber pencatatan utama dan lakukan verifikasi bersama mitra. |
| Informasi harga historis belum lengkap untuk sebagian produk. | Jangan mengganti harga yang kosong dengan nol atau memperkirakan pendapatan hanya dari produksi. |
| Produk dicatat menggunakan satuan fisik yang berbeda. | Bandingkan volume dalam satuan sejenis atau gunakan indikator pertumbuhan tanpa satuan. |

Hasil segmentasi pada laporan asli membedakan produk dengan pertumbuhan relatif stabil (*Steady Growth*) dan pertumbuhan berfluktuasi (*Volatile Growth*). Produk dengan pertumbuhan tinggi tetap memerlukan evaluasi stabilitas, permintaan, biaya, dan kapasitas sebelum pengembangan.

Baca [studi kasus lengkap](docs/case_study.md) untuk memahami interpretasi dan rekomendasinya. Temuan bersifat deskriptif, berdasarkan data sementara yang belum diverifikasi secara faktual oleh mitra, dan bukan bukti peningkatan kinerja bisnis setelah implementasi.

## Dashboard Power BI

Dashboard asli telah disusun dan didokumentasikan dalam laporan empat halaman:

| Halaman | Fungsi |
|---|---|
| Ringkasan eksekutif (Product Portfolio Intelligence) | Menampilkan indikator utama, tren produksi, perbandingan produk, distribusi segmen, dan ringkasan rekomendasi. |
| Kinerja produk (Product Performance) | Menampilkan volume produksi, harga historis, pertumbuhan YoY, CAGR, volatilitas, serta indeks produksi dan harga. |
| Strategi portofolio (Portfolio Strategy) | Menampilkan matriks pertumbuhan dan volatilitas, peringkat CAGR, segmentasi, konsistensi klasifikasi, dan rekomendasi strategis. |
| Kualitas data (Data Quality) | Menampilkan hasil rekonsiliasi, data pembanding yang kosong, ketidaksesuaian nilai, matriks audit produk-tahun, dan cakupan harga. |

### Pratinjau dashboard untuk publik

Keempat visual berikut merupakan rekonstruksi tata letak berdasarkan ekspor Power BI asli. Identitas mitra, nilai KPI, bentuk grafik yang merepresentasikan nilai aktual, peringkat produk, dan rincian audit disembunyikan. Visual ini bersifat statis, bukan tangkapan layar asli atau dashboard interaktif.

<details open>
<summary><b>1. Ringkasan eksekutif</b></summary>

![Ringkasan eksekutif](assets/dashboard-public/01-executive-overview.svg)

</details>

<details>
<summary><b>2. Kinerja produk</b></summary>

![Kinerja produk](assets/dashboard-public/02-product-performance.svg)

</details>

<details>
<summary><b>3. Strategi portofolio</b></summary>

![Strategi portofolio](assets/dashboard-public/03-portfolio-strategy.svg)

</details>

<details>
<summary><b>4. Kualitas data</b></summary>

![Kualitas data](assets/dashboard-public/04-data-quality.svg)

</details>

File Power BI asli dan ekspor PDF internal tidak diunggah. Untuk melihat contoh analisis dengan grafik dan angka fiktif yang dapat direproduksi, buka [panduan reproduksi](docs/reproducibility.md#temuan-utama-demonstrasi).

## Struktur dan implementasi

| Komponen | Lokasi |
|---|---|
| Audit data, analisis eksploratif, dan segmentasi | [notebooks/](notebooks/) |
| Alur pengolahan Python dan pengujian | [scripts/](scripts/) |
| Skema basis data, views, dan analisis SQL | [sql/](sql/) |
| Diagram relasi basis data | [ERD](assets/erd.svg) |
| Definisi metrik dan metodologi | [Metodologi](docs/methodology.md) |
| Data sintetis dan dokumentasi pengujian | [Panduan reproduksi](docs/reproducibility.md) |

## Cara menjalankan ulang kode

Gunakan Python 3.10 atau versi lebih baru. Jalankan perintah berikut dari folder utama repositori:

```bash
python scripts/generate_demo_data.py
python scripts/run_demo.py
python scripts/test_demo.py
python scripts/test_sql_demo.py
```

Notebook bersifat opsional dan memerlukan Jupyter serta ipykernel. Pengujian kompatibilitas SQL menggunakan SQLite, sedangkan pengaturan MySQL dijelaskan dalam [panduan MySQL](docs/mysql_setup.md). Contoh publik tidak menghasilkan angka yang sama dengan analisis asli karena menggunakan data sintetis.

## Kerahasiaan dan keterbatasan

- Data mentah mitra, laporan internal, angka operasional, kredensial, serta dataset yang tertanam dalam file Power BI tidak didistribusikan.
- CSV publik, hasil pengolahan, dan pratinjau SVG menggunakan data sintetis, bukan hasil kinerja perusahaan.
- Produksi tidak sama dengan penjualan. Harga saja tidak cukup untuk menghitung pendapatan atau profitabilitas.
- Periode pengamatan tahunan yang terbatas mendukung analisis deskriptif, bukan kesimpulan sebab-akibat atau prediksi yang andal.
- Hasil rekonsiliasi tidak membuktikan kebenaran faktual catatan produksi. Verifikasi dengan mitra tetap diperlukan.
- Belum ada klaim bahwa dashboard telah diterapkan secara operasional atau menghasilkan dampak bisnis yang terukur.
- Publikasi tangkapan layar atau laporan interaktif asli memerlukan pemeriksaan informasi dan persetujuan mitra.

## Konteks proyek

Proyek Berdampak, Program Studi Independen VINIX7, Cangkringan, Yogyakarta. Lingkup Data Analyst dalam proposal program mencakup pembersihan data, analisis eksploratif, visualisasi, dan penyusunan laporan analitik. Studi kasus nyata dipisahkan dari contoh teknis sintetis untuk menjaga kerahasiaan informasi mitra.
