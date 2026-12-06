# DRP-125: Data Cleaning dan Analisis Data Music Genre

Proyek ini membersihkan dan menganalisis dataset **Music_Genre** (50.005 baris, 18 kolom) menggunakan Python dan import pandas. Seluruh proses dipecah menjadi beberapa kode per tahap, dan setiap tahap menyimpan hasilnya ke file CSV baru agar progresnya terlihat.

Tujuan Projek: Untuk mengetahui genre musik apa yang paling populer dan karakter audio apa yang membedakan tiap genre, key, dan mode.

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
2. **Buka folder `DRP-125` sebagai folder kerja** (di VS Code: File → Open Folder, atau di terminal: `cd DRP-125`). Path file di dalam skrip bersifat relatif, jadi skrip harus dijalankan dari folder tersebut.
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

## Tahapan Pembersihan Data

| Tahap | Skrip | Proses | Hasil |
|---|---|---|---|
| 0 | `0_informasi_data_mentah.py` | Melihat ukuran, tipe data, dan statistik data mentah | 50.005 baris, 18 kolom |
| 1 | `1_pembersihan_data_kosong.py` | Menghapus baris kosong (`dropna`) | 50.000 baris |
| 2 | `2_pembersihan_data_duplikat.py` | Menghapus baris duplikat | 0 duplikat, 50.000 baris |
| 3 | `3_pembersihan_data_standarisasi_teks.py` | `strip()` pada kolom teks, `title()` pada kolom kategori | 0 perubahan, 50.000 baris |
| 4 | `4_pembersihan_data_invalid.py` | Menghapus baris dengan nilai tidak valid | 38.556 baris |
| 5 | `5_informasi_data_bersih.py` | Melihat informasi data bersih, menetapkan `5_data_bersih.csv` | 38.556 baris |

**Catatan tahap 2 dan 3:** hasil pengecekan menunjukkan tidak ada duplikat, tidak ada spasi berlebih, dan tidak ada kesalahan kapitalisasi di data ini. Karena itu file CSV hasil tahap 1, 2, dan 3 berisi data yang sama. Skrip tetap dijalankan dan disimpan agar setiap tahap terdokumentasi.

### Keputusan pada tahap 3 (standarisasi teks)
`strip()` diterapkan ke semua kolom teks, tetapi `title()` hanya ke kolom kategori (`key`, `mode`, `music_genre`). Pada `artist_name` dan `track_name`, `title()` merusak teks asli (contoh: `Röyksopp's` menjadi `Röyksopp'S`).

### Keputusan pada tahap 4 (data tidak valid)
Baris dihapus utuh jika salah satu kolomnya bernilai tidak valid, karena satu baris adalah satu lagu dan nilai dalam satu baris saling berkaitan. Kriterianya:

| Kolom | Nilai tidak valid | Jumlah baris |
|---|---|---|
| `artist_name` | `empty_field` (placeholder nama artis tidak diketahui) | 2.489 |
| `duration_ms` | `-1` (durasi tidak mungkin negatif) | 4.939 |
| `tempo` | `?` (placeholder data tidak diketahui) | 4.980 |
| `obtained_date` | `0/4` (tidak berformat `angka-Apr`) | 1 |
| **Gabungan (tanpa hitung ganda)** | | **11.444** |

Sebanyak 11.444 baris (sekitar 23% dari 50.000) dihapus, sehingga tersisa **38.556 baris**. 
Setelah itu, kolom `tempo` kemudian diubah dari teks menjadi angka (`float64`).

## Pemetaan Kolom

| Kategori | Kolom |
|---|---|
| Waktu | `obtained_date` |
| Kategori | `music_genre` (10 genre), `key` (12 nada: A, A#, B, C, C#, D, D#, E, F, F#, G, G#), `mode` (Major/Minor) |
| Identitas | `instance_id`, `artist_name`, `track_name` |
| Angka | `popularity`, `acousticness`, `danceability`, `duration_ms`, `energy`, `instrumentalness`, `liveness`, `loudness`, `speechiness`, `tempo`, `valence` |

**Catatan kolom waktu:** `obtained_date` hanya mencatat tanggal pengambilan data (1, 3, 4, dan 5 April, tanpa tahun), bukan tanggal rilis lagu. Karena itu kolom ini dianggap tidak relevan untuk analisis lagu, dan analisis tren per bulan atau pertumbuhan per tahun tidak dilakukan.

## Analisis (`6_analisis_data.py`)

Skrip menghasilkan enam tabel di folder `data_hasil_analisis`:

| File | Isi |
|---|---|
| `01_hasil_kpi.csv` | Tabel KPI |
| `02_analisis_music_genre.csv` | Total dan rata-rata per genre |
| `03_analisis_key.csv` | Total dan rata-rata per key |
| `04_analisis_mode.csv` | Total dan rata-rata per mode |
| `05_peringkat_artis.csv` | 10 artis dengan popularitas tertinggi beserta lagunya |
| `06_peringkat_genre.csv` | Peringkat genre berdasarkan rata-rata popularitas |

Total hanya dihitung untuk jumlah lagu dan durasi. Kolom skor dan fitur audio (misalnya `popularity`, `tempo`, `loudness`) hanya dirata-rata karena menjumlahkannya tidak bermakna. Hasil tiap tabel diurutkan dari rata-rata popularitas terbesar.

### KPI

| KPI | Nilai |
|---|---|
| Jumlah Lagu | 38.556 |
| Jumlah Genre | 10 |
| Rata-rata Popularitas | 44,27 |
| Rata-rata Durasi (menit) | 4,09 |

### Peringkat genre (rata-rata popularitas)

| # | Genre | Rata-rata popularitas | Jumlah lagu |
|---|---|---|---|
| 1 | Rap | 60,58 | 3.830 |
| 2 | Rock | 59,57 | 3.901 |
| 3 | Hip-Hop | 58,39 | 3.886 |
| 4 | Alternative | 50,21 | 3.835 |
| 5 | Country | 46,01 | 3.875 |
| 6 | Jazz | 40,99 | 3.876 |
| 7 | Electronic | 38,21 | 3.847 |
| 8 | Blues | 34,82 | 3.838 |
| 9 | Classical | 29,28 | 3.821 |
| 10 | Anime | 24,23 | 3.847 |

### Top 10 artis (lagu terpopulernya)

| # | Artis | Lagu | Genre | Popularitas |
|---|---|---|---|---|
| 1 | Post Malone | Wow. | Rap | 99 |
| 2 | DJ Snake | Taki Taki (with Selena Gomez, Ozuna & Cardi B) | Electronic | 96 |
| 3 | J. Cole | MIDDLE CHILD | Hip-Hop | 96 |
| 4 | Meek Mill | Going Bad (feat. Drake) | Hip-Hop | 95 |
| 5 | Travis Scott | SICKO MODE | Rap | 94 |
| 6 | 21 Savage | a lot | Rap | 93 |
| 7 | XXXTENTACION | SAD! | Hip-Hop | 92 |
| 8 | Cardi B | I Like It | Rap | 90 |
| 9 | Flipp Dinero | Leave Me Alone | Hip-Hop | 90 |
| 10 | Imagine Dragons | Bad Liar | Rock | 90 |

Setiap artis hanya muncul sekali, diwakili oleh lagunya yang paling populer. Jika popularitas sama, urutan ditentukan secara alfabet.

## Temuan Utama

- **Genre paling populer:** Rap, Rock, dan Hip-Hop (rata-rata popularitas sekitar 58 sampai 61). Anime paling rendah (24,23).
- **Key:** perbedaan popularitas antar key kecil (sekitar 43 sampai 47). C# tertinggi (46,88) dan D# terendah (42,16).
- **Mode:** Major berisi sekitar 64% lagu dan Minor sekitar 36%, dengan popularitas hampir sama (44,12 untuk Major dan 44,53 untuk Minor).

## Keterbatasan

- Kolom waktu hanya memuat tanggal pengambilan data dalam rentang 1 sampai 5 April tanpa tahun, sehingga analisis tren waktu tidak dapat dilakukan.
- Sekitar 23% data dihapus karena bernilai tidak valid.
