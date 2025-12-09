# Tugas Import Data Bersih ke DuckLake

Project ini berisi proses memasukkan tiga data hasil scraping
(Denpasar, Medan, dan Padang) ke dalam satu Data Lake menggunakan DuckLake.
Semua data disimpan dalam satu metadata, dengan tiga tabel terpisah
(`denpasar`, `medan`, dan `padang`).

---

## Struktur Folder

- `data_clean/` → berisi 3 file CSV yang sudah dibersihkan  
- `ducklake_output/` → folder output DuckLake (metadata + parquet)  
- `src/main.py` → script utama untuk memasukkan data ke DuckLake  
- `requirements.txt` → daftar library yang digunakan  

---

## Cara Menjalankan

1. (Opsional) aktifkan virtual environment  
2. Install library:
   ```
   pip install -r requirements.txt
   ```
3. Jalankan script:
   ```
   python src/main.py
   ```

Setelah dijalankan, folder `ducklake_output` akan berisi:

- `metadata.ducklake` → metadata untuk seluruh tabel  
- folder `main/` berisi subfolder:
  - `denpasar/` → file parquet tabel denpasar  
  - `medan/` → file parquet tabel medan  
  - `padang/` → file parquet tabel padang  

Script juga menampilkan 5 baris pertama dari tiap tabel untuk memastikan datanya masuk.

---

## Penjelasan Singkat Proses

- Membaca tiga file CSV bersih dari `data_clean/`
- Membuat satu DuckLake bernama `kota` menggunakan `ATTACH`
- Membuat tiga tabel di dalam DuckLake:
  - `kota.denpasar`
  - `kota.medan`
  - `kota.padang`
- DuckLake otomatis menghasilkan:
  - satu file metadata (`metadata.ducklake`)
  - folder parquet per tabel di dalam `main/`
- Bagian akhir script menampilkan preview isi tabel (LIMIT 5)

---

## Status

Proses import ke DuckLake berhasil untuk ketiga dataset:
Denpasar, Medan, dan Padang.
