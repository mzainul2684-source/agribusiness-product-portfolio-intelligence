# Data Dictionary

Seluruh file berisi data demonstrasi fiktif. Sel kosong dalam CSV menunjukkan nilai yang tidak tersedia. Angka nol tidak digunakan sebagai penanda missing value.

| File | Grain | Key | Keterangan |
|---|---|---|---|
| `products.csv` | Produk | `product_id` | Nama produk fiktif dan satuan produksi |
| `production_baseline.csv` | Produk-tahun | `product_id`, `report_year` | Catatan produksi tahunan lengkap dengan nilai positif |
| `production_comparison.csv` | Produk-tahun | `product_id`, `report_year` | Catatan pembanding yang tidak lengkap |
| `prices.csv` | Produk-tahun dengan harga | `product_id`, `report_year` | Harga rata-rata nominal fiktif dan satuan harga |
| `audit_results.csv` | Produk-tahun | `product_id`, `report_year` | Volume baseline dan pembanding, satuan, status audit, serta label verifikasi |
| `annual_metrics.csv` | Produk-tahun | `product_id`, `report_year` | Volume, YoY dan indeks produksi, harga, YoY dan indeks harga, serta status audit |
| `portfolio_segmentation.csv` | Produk | `product_id` | Metrik periode penuh dan pendek, batas klasifikasi, segmen, agreement, dan tahun dengan harga |
| `production_by_unit.csv` | Satuan-tahun | `production_unit`, `report_year` | Total produksi tahunan dalam satuan yang sama |
| `demo_summary.json` | Dataset | Tidak berlaku | Jumlah observasi, cakupan, tingkat masalah, agreement, dan batas klasifikasi |

Kolom persentase menggunakan skala 0–100, misalnya 25 berarti 25%. Volatilitas dinyatakan dalam percentage points (pp). Indeks menggunakan basis 100. Data bersifat sintetis dan bukan catatan perusahaan terverifikasi.

Status audit: `match` (nilai cocok), `missing_comparison` (catatan pembanding tidak tersedia), dan `value_mismatch` (nilai berbeda). Label `missing_comparison` menggambarkan ketidaktersediaan observasi dari sumber pembanding.
