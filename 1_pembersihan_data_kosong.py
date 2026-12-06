import pandas as pd

#TAHAPAN 1
#Membaca file data awal/mentah lalu membentuk data frame
df = pd.read_csv("data_mentah/music_genre.csv", sep=",")

#Cek awal data kosong
print(f"\njumlah awal data kosong pada masing-masing kolom:\n{df.isna().sum()}")

#Pembersihan data kosong
df = df.dropna()

#Cek akhir data kosong
print(f"\njumlah akhir data kosong pada masing-masing kolom:\n{df.isna().sum()}")

#Simpan file perbaikan 1
print("\nFile disimpan ke 1_hasil_hapus_data_kosong.csv\n")
df.to_csv("data_hasil_perbaikan/1_hasil_hapus_data_kosong.csv", index=False)