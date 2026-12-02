# Panduan reproduksi MySQL 8.0 (data sintetis)

Schema ini merupakan database demonstrasi baru, bukan database privat perusahaan. Jangan menghubungkan script ini ke schema privat. Data seed identik dengan hasil generator Python. Tidak ada kredensial yang disertakan.

1. Jalankan layanan MySQL lokal dan buka MySQL Workbench menggunakan akun lokal yang berwenang membuat schema baru. Jangan gunakan akun read-only BI proyek privat untuk membuat schema.
2. Jalankan `SHOW DATABASES LIKE 'agribusiness_demo';`. Jika terdapat hasil, berhenti dan periksa isinya. Setup dirancang tidak merusak data dan bukan untuk mengisi ulang schema yang sudah ada.
3. Aktifkan Stop Script Execution On Errors di toolbar query. Buka dan jalankan `sql/01_demo_schema.sql`, `02_demo_seed.sql`, dan `03_demo_views.sql` secara berurutan, satu per satu. Berhenti jika muncul error. Setiap file menentukan schema demonstrasi. Tidak terdapat perintah DROP atau DELETE.
4. Jalankan `sql/04_demo_analytics.sql` dan `05_demo_validation.sql`. Seluruh 16 baris actual dan expected harus sama. Median CAGR dan volatilitas dibulatkan menjadi 14,78% dan 9,47 pp. Portfolio Agreement harus 18/24 = 75%.
5. Untuk pengujian lintas engine tanpa layanan database, jalankan `python scripts/test_sql_demo.py`. Script menggunakan SQLite in-memory, menyesuaikan sintaks pemilihan schema, transaksi, dan CREATE VIEW, serta mendaftarkan STDDEV_POP, POWER, dan FLOOR. Sebanyak 538 pemeriksaan field/key dibandingkan dengan Python, termasuk harga yang tidak tersedia dan empat skenario sensitivitas. Pengujian ini **bukan** pengujian integrasi MySQL langsung. Eksekusi MySQL lokal telah berhasil dengan 16/16 pemeriksaan sesuai nilai expected.

Referensi resmi MySQL: [aggregate functions](https://dev.mysql.com/doc/refman/8.0/en/aggregate-functions.html), [CTE](https://dev.mysql.com/doc/refman/8.0/en/with.html), dan [toolbar SQL Workbench](https://dev.mysql.com/doc/workbench/en/wb-sql-editor-toolbar.html).
