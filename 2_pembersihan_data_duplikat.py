import pandas as pd

#TAHAPAN 2
#Membaca file data perbaikan 1 lalu membentuk data frame
df = pd.read_csv("data_hasil_perbaikan/1_hasil_hapus_data_kosong.csv", sep=",")

#Cek awal data duplikat
print("\njumlah data duplikat:", df.duplicated().sum())

#Pembersihan data duplikat
df = df.drop_duplicates()

#Cek akhir data duplikat tidak perlu karena 0 jumlah data

#Simpan file perbaikan 2
print("\nFile disimpan ke 2_hasil_hapus_data_duplikat.csv\n")
df.to_csv("data_hasil_perbaikan/2_hasil_hapus_data_duplikat.csv", index=False)