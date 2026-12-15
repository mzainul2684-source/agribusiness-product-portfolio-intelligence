# Studi kasus analisis portofolio produk agribisnis

## Konteks dan tujuan

Proyek Berdampak VINIX7 di Cangkringan ini bertujuan mengolah catatan produksi historis menjadi informasi deskriptif untuk mendukung evaluasi portofolio produk. Sumber asli berupa spreadsheet mitra yang memuat dua tabel rekap produksi, tabel harga rata-rata, dan informasi wilayah pemasaran. File sumber disimpan secara privat.

## Temuan dan rekomendasi

| Temuan dari sumber asli | Interpretasi | Rekomendasi |
|---|---|---|
| Tabel produksi utama memuat nilai tahunan, sedangkan tabel pembanding memiliki data kosong. | Data pembanding yang kosong tidak berarti produksi nol. | Pertahankan nilai kosong dan bedakan data yang tidak tersedia dari nilai yang tidak sesuai. |
| Sebagian nilai pembanding berbeda dari tabel utama. | Kelengkapan suatu tabel tidak membuktikan kebenaran faktualnya. | Konfirmasi sumber, tanggal pelaporan, dan koreksi kepada mitra. |
| Volume produksi akhir periode lebih tinggi daripada awal periode pada seluruh produk yang diamati. Sebagian mengalami penurunan pada tahun tertentu. | Pertumbuhan jangka panjang tidak selalu konsisten setiap tahun. | Pertimbangkan CAGR dan volatilitas YoY serta evaluasi kapasitas dan permintaan. |
| Cakupan harga rata-rata belum lengkap. | Perbandingan berbasis harga masih terbatas. | Perbaiki pencatatan harga dan lengkapi data penjualan serta biaya. |
| Satuan fisik produk berbeda. | Penjumlahan volume lintas satuan tidak bermakna. | Gunakan agregasi per satuan dan indikator pertumbuhan tanpa satuan. |

Temuan tersebut merupakan observasi kualitatif dari data asli, bukan hasil simulasi. Identitas produk yang terkait temuan, angka pasti, waktu ketidaksesuaian, peringkat, dan metrik komersial tidak dipublikasikan. Kebenaran faktual catatan asli belum diverifikasi secara independen.

## Kerangka evaluasi portofolio

CAGR merangkum pertumbuhan jangka panjang, sedangkan simpangan baku pertumbuhan YoY menggambarkan variasi historis. Produk dibandingkan secara relatif terhadap portofolio dengan pengujian sensitivitas berdasarkan metrik, batas klasifikasi, dan periode pengamatan.

Laporan Power BI asli mengelompokkan produk dalam segmen Steady Growth dan Volatile Growth. Pertumbuhan tinggi tidak otomatis menunjukkan profitabilitas atau kelayakan ekspansi. Diperlukan data permintaan, penjualan, persediaan, margin, kapasitas, serta informasi pasar sebelum mengambil keputusan. Tidak ada klaim mengenai dampak bisnis yang telah terukur.

## Dashboard Power BI

Ekspor PDF laporan asli memuat empat halaman:

- Ringkasan eksekutif: indikator utama, tren produksi, perbandingan produk, dan distribusi segmen.
- Kinerja produk: produksi, harga, pertumbuhan, volatilitas, dan indeks historis.
- Strategi portofolio: matriks pertumbuhan-volatilitas, peringkat, sensitivitas segmentasi, dan rekomendasi.
- Kualitas data: hasil rekonsiliasi, matriks audit, dan cakupan harga.

Ekspor PDF asli tidak diunggah karena mengandung angka operasional, peringkat produk, dan rincian audit internal. [Pratinjau publik](../assets/demo_preview.svg) menggunakan data fiktif dan bukan tangkapan layar Power BI asli. Lihat [dokumentasi BI](../dashboard/README.md) untuk desain contoh yang dapat direproduksi.

## Bukti dan reproduksi

Proposal program menjelaskan lingkup Data Analyst. Surat keterangan implementasi mencatat komitmen penerapan hasil karya mahasiswa, bukan bukti bahwa dashboard ini telah digunakan secara operasional. Dokumen asli tidak diunggah. [Contoh teknis sintetis](reproducibility.md) memungkinkan pembaca memeriksa metodologi, kode, dan dokumentasi pengujian tanpa memperoleh data internal. Hasil numeriknya bukan hasil studi kasus asli.
