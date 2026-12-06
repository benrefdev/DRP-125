import pandas as pd

#TAHAPAN 4
#Membaca file data perbaikan 3 lalu membentuk data frame
df = pd.read_csv("data_hasil_perbaikan/3_hasil_standarisasi_teks.csv", sep=",")
baris_awal = df.shape[0]

#Menentukan baris tidak valid pada masing-masing kolom
#1. artist_name berisi str "empty_field" (placeholder data tidak diketahui)
artist_invalid = df["artist_name"] == "empty_field"
#2. duration_ms bernilai -1 (durasi tidak mungkin negatif)
durasi_invalid = df["duration_ms"] == -1
#3. tempo bernilai "?" (placeholder data tidak diketahui)
tempo_invalid = df["tempo"] == "?"
#4. obtained_date tidak berformat "angka-Apr", contoh invalid: "0/4"
tanggal_invalid = ~df["obtained_date"].str.match(r"^\d+-Apr$")

#Cek awal data invalid
print("\njumlah data tidak valid pada masing-masing kolom:")
print("artist_name invalid    :", artist_invalid.sum())
print("duration_ms -1         :", durasi_invalid.sum())
print("tempo '?'              :", tempo_invalid.sum())
print("obtained_date invalid  :", tanggal_invalid.sum())

#Menggabungkan jumlah keempat kondisi
baris_invalid = artist_invalid | durasi_invalid | tempo_invalid | tanggal_invalid
print("jumlah baris tidak valid (gabungan):", baris_invalid.sum())

#Pembersihan data invalid
#Menghapus seluruh baris dengan data invalid karena 
# data satu baris saling berkaitan, ketika satu nilai invalid, sisanya ikut invalid
df = df[~baris_invalid].copy()

#Tempo diubah dari string menjadi float karena sudah tidak ada data "?"
df["tempo"] = pd.to_numeric(df["tempo"])

#Cek akhir data invalid
print("\njumlah baris sebelum:", baris_awal)
print("jumlah baris sesudah:", df.shape[0])
print("tipe data tempo     :", df["tempo"].dtype)
print("jumlah akhir data artist_name    :", (df["artist_name"] == "empty_field").sum())
print("jumlah akhir data duration_ms -1 :", (df["duration_ms"] == -1).sum())
print("jumlah akhir data tempo '?'      :", (df["tempo"] == "?").sum())
print("jumlah akhir data obtained_date  :", df["obtained_date"].unique().tolist())

#Simpan file perbaikan 4
print("\nFile disimpan ke 4_hasil_hapus_data_invalid.csv\n")
df.to_csv("data_hasil_perbaikan/4_hasil_hapus_data_invalid.csv", index=False)