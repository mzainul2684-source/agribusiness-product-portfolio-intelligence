# Dokumentasi desain Business Intelligence

Folder ini mendokumentasikan demonstrasi publik menggunakan data sintetis. File Power BI Import dan screenshot proyek privat sengaja tidak disertakan. Pratinjau SVG adalah ilustrasi statis yang dibuat berdasarkan hasil CSV sintetis, bukan screenshot laporan Power BI yang berfungsi. PBIX versi publik belum dibangun atau diuji.

## Panduan opsional reproduksi Power BI

Impor `data/synthetic/products.csv` sebagai Dim_Product, buat dimensi tahun berisi enam baris (2020–2025), dan impor `reports/demo/annual_metrics.csv` sebagai Fact_Annual serta `reports/demo/portfolio_segmentation.csv` sebagai Portfolio. Atur tahun sebagai whole number serta volume, harga, dan metrik sebagai tipe numerik. Pertahankan harga yang tidak tersedia sebagai null. Gunakan relationship one-to-many dengan arah filter tunggal dari produk dan tahun ke Fact_Annual. Portfolio memiliki satu baris per produk. Gunakan relationship produk dengan key unik (Power BI mungkin memilih one-to-one). Jangan menghubungkan fact tahunan langsung ke Portfolio. Gunakan `audit_status` pada Fact_Annual untuk audit matrix dan chart. Periksa filter model sebelum penggunaan.

| Halaman | Visual yang disarankan |
|---|---|
| Executive Overview | Jumlah produk, volume tahunan dengan filter Liter, tren per satuan, jumlah produk setiap segmen |
| Product Performance | Slicer produk tunggal dan tahun, produksi dan harga tahunan, YoY, serta indeks. Grafik historis mempertahankan seluruh tahun. Harga yang hilang dan YoY tahun pertama tetap kosong. |
| Portfolio Strategy | Scatter chart dengan volatilitas pada sumbu X dan CAGR pada sumbu Y, garis median, ranking, scenario agreement, serta tabel strategi. Konteks tetap periode penuh. |
| Data Quality | Jumlah audit, tingkat masalah, cakupan harga, distribusi status, audit matrix produk-tahun, dan tabel cakupan. |

Contoh DAX measures berikut bersifat ilustratif dan belum divalidasi pada PBIX publik:

```dax
Production Observations = COUNTROWS(Fact_Annual)
Audit Issues = CALCULATE([Production Observations], Fact_Annual[audit_status] <> "match")
Audit Issue Rate = DIVIDE([Audit Issues], [Production Observations])
Product CAGR = DIVIDE(SELECTEDVALUE(Portfolio[cagr_pct]), 100)
Product Volatility = SELECTEDVALUE(Portfolio[yoy_volatility_pp])
Portfolio Agreement = DIVIDE(AVERAGE(Portfolio[segment_agreement_pct]), 100)
```

Format measure tingkat dan rasio sebagai persentase. Kolom persentase CSV sudah menggunakan skala 0–100. Bagi dengan 100 hanya ketika mengonversinya menjadi pecahan persentase DAX. Volatilitas tetap dalam percentage points. Jangan menjumlahkan volume dari satuan berbeda atau menyimpulkan penjualan dari produksi. Agreement menunjukkan konsistensi klasifikasi, bukan akurasi prediksi. Verifikasi faktual tidak berlaku untuk data demonstrasi.
