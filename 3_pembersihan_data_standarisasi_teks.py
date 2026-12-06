import pandas as pd

#TAHAPAN 3
#Membaca file data perbaikan 2 lalu membentuk data frame
df = pd.read_csv("data_hasil_perbaikan/2_hasil_hapus_data_duplikat.csv", sep=",")

#Kolom teks yang distandarisasi
kolom_strip = ["artist_name", "track_name", "key", "mode",
               "tempo", "obtained_date", "music_genre"]
kolom_title = ["key", "mode", "music_genre"]
#strip() dipakai di semua kolom teks untuk membuang spasi berlebih
#title() hanya dipakai di kolom kategori, karena di artist_name/track_name 
# dapat merusak originalitas teks (contoh: "Röyksopp's" menjadi "Röyksopp'S")

#Cek awal data spasi berlebih 
for kolom in kolom_strip:
    jumlah = (df[kolom] != df[kolom].str.strip()).sum()
    print(f"Spasi berlebih di kolom {kolom}: {jumlah}")
for kolom in kolom_title:
    jumlah = (df[kolom] != df[kolom].str.title()).sum()
    print(f"Kesalahan kapitalisasi di kolom {kolom}: {jumlah}")

#Pembersihan standarisasi teks
for kolom in kolom_strip:
    df[kolom] = df[kolom].str.strip()
for kolom in kolom_title:
    df[kolom] = df[kolom].str.title()

#Cek akhir data spasi berlebih tidak perlu karena 0 jumlah data

#Simpan file perbaikan 3
print("\nFile disimpan ke 3_hasil_standarisasi_teks.csv\n")
df.to_csv("data_hasil_perbaikan/3_hasil_standarisasi_teks.csv", index=False)