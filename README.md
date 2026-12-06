# DRP-125: Data Cleaning dan Analisis Data Music Genre

Proyek ini membersihkan dan menganalisis dataset **music_genre** (50.005 baris, 18 kolom) bersumber dari https://www.kaggle.com/datasets/vicsuperman/prediction-of-music-genre, menggunakan Python dan import pandas. Seluruh proses dipecah menjadi beberapa kode per tahap, dan setiap tahap menyimpan hasilnya ke file CSV baru agar progresnya terlihat.

Tujuan Proyek: Untuk mengetahui genre musik apa yang paling populer dan karakter audio apa yang membedakan tiap genre, key, dan mode.

## Struktur Folder

```
DRP-125/
├── data_mentah/
│   └── music_genre.csv                       ← data asli (tidak diubah)
├── data_hasil_perbaikan/
│   ├── 1_hasil_hapus_data_kosong.csv
│   ├── 2_hasil_hapus_data_duplikat.csv
│   ├── 3_hasil_standarisasi_teks.csv
│   └── 4_hasil_hapus_data_invalid.csv
├── data_bersih/
│   └── 5_data_bersih.csv                     ← data final untuk analisis
├── data_hasil_analisis/
│   ├── 01_hasil_kpi.csv
│   ├── 02_analisis_music_genre.csv
│   ├── 03_analisis_key.csv
│   ├── 04_analisis_mode.csv
│   ├── 05_peringkat_artis.csv
│   └── 06_peringkat_genre.csv
├── 0_informasi_data_mentah.py
├── 1_pembersihan_data_kosong.py
├── 2_pembersihan_data_duplikat.py
├── 3_pembersihan_data_standarisasi_teks.py
├── 4_pembersihan_data_invalid.py
├── 5_informasi_data_bersih.py
├── 6_analisis_data.py
└── README.md
```

## Cara Menjalankan

1. Pasang Python 3 dan pandas:
   ```
   pip install pandas
   ```
2. **Buka folder `DRP-125` sebagai folder kerja** (di VS Code: File → Open Folder, atau di terminal: `cd DRP-125`). Path file di dalam skrip bersifat relatif, jadi skrip harus dijalankan dari folder ini.
3. Jalankan skrip **berurutan** dari 0 sampai 6:
   ```
   python 0_informasi_data_mentah.py
   python 1_pembersihan_data_kosong.py
   python 2_pembersihan_data_duplikat.py
   python 3_pembersihan_data_standarisasi_teks.py
   python 4_pembersihan_data_invalid.py
   python 5_informasi_data_bersih.py
   python 6_analisis_data.py
   ```

Setiap tahap membaca hasil tahap sebelumnya, sehingga harus dijalankan berurut.

## Tahapan Perbaikan/Pembersihan Data

| Tahap | Skrip | Proses | Hasil |
|---|---|---|---|
| 0 | `0_informasi_data_mentah.py` | Melihat ukuran, tipe data, dan statistik data mentah | 50.005 baris, 18 kolom |
| 1 | `1_pembersihan_data_kosong.py` | Menghapus baris kosong (`dropna`) | 50.000 baris |
| 2 | `2_pembersihan_data_duplikat.py` | Menghapus baris duplikat | 0 duplikat, 50.000 baris |
| 3 | `3_pembersihan_data_standarisasi_teks.py` | `strip()` pada kolom teks, `title()` pada kolom kategori | 0 perubahan, 50.000 baris |
| 4 | `4_pembersihan_data_invalid.py` | Menghapus baris dengan nilai tidak valid | 38.556 baris |
| 5 | `5_informasi_data_bersih.py` | Melihat informasi data bersih, menetapkan `5_data_bersih.csv` | 38.556 baris |

**Catatan tahap 2 dan 3:** hasil pengecekan menunjukkan tidak ada duplikat, tidak ada spasi berlebih, dan tidak ada kesalahan kapitalisasi di data ini. Karena itu file CSV hasil tahap 1, 2, dan 3 berisi data yang sama.

## Analisis

Skrip menghasilkan enam tabel di folder `data_hasil_analisis`:

| File | Isi |
|---|---|
| `01_hasil_kpi.csv` | Tabel KPI |
| `02_analisis_music_genre.csv` | Total dan rata-rata per genre |
| `03_analisis_key.csv` | Total dan rata-rata per key |
| `04_analisis_mode.csv` | Total dan rata-rata per mode |
| `05_peringkat_artis.csv` | 10 artis dengan popularitas tertinggi beserta lagunya |
| `06_peringkat_genre.csv` | Peringkat genre berdasarkan rata-rata popularitas |

Total hanya dihitung untuk jumlah lagu dan durasi. Hasil tiap tabel diurutkan dari rata-rata popularitas terbesar.

## Temuan Utama

- **Genre paling populer:** Rap, Rock, dan Hip-Hop (rata-rata popularitas sekitar 58 sampai 61). Anime paling rendah (24,23).
- **Key:** perbedaan popularitas antar key kecil (sekitar 43 sampai 47). C# tertinggi (46,88) dan D# terendah (42,16).
- **Mode:** Major berisi sekitar 64% lagu dan Minor sekitar 36%, dengan popularitas hampir sama (44,12 untuk Major dan 44,53 untuk Minor).

## Keterbatasan

- Kolom waktu hanya memuat tanggal pengambilan data dalam rentang 1 sampai 5 April tanpa tahun, sehingga analisis tren waktu tidak dapat dilakukan.
- Sekitar 23% data dihapus karena berisi data invalid.
