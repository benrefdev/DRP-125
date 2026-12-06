import pandas as pd

#ANALISIS DATA
#Tujuan: Mengetahui genre musik paling populer dan karakter audio yang membedakan tiap genre, key, dan mode

#Membentuk data frame dari file data bersih
df = pd.read_csv("data_bersih/5_data_bersih.csv", sep=",")

#Pemetaan kolom
#Waktu     : obtained_date (tanggal pengambilan data, tidak relevan untuk analisis lagu)
#Kategori  : music_genre(Alternative, Anime, Blues, Classical, Country, Electronic, Hip-Hop, Jazz, Rap, Rock), 
#            key(A,A#,B,C,C#,D,D#,E,F,F#,G,G#), mode(Major/Minor)
#Identitas : instance_id, artist_name, track_name
#Angka     : kolom numerik lainnya
kolom_kategori = ["music_genre", "key", "mode"]

#Kolom turunan: mengubah angka dari milidetik menjadi menit
df["durasi_menit"] = df["duration_ms"] / 60000


#1_hasil_KPI (Key Performance Indicator)
kpi = pd.DataFrame({
    "KPI": ["Jumlah Lagu", "Jumlah Genre",
            "Rata-rata Popularitas", "Rata-rata Durasi (menit)"],
    #dtype=object agar jumlah tampil sebagai bilangan bulat, rata-rata tetap desimal
    "Nilai": pd.Series([df["instance_id"].count(),
                        df["music_genre"].nunique(),
                        round(df["popularity"].mean(), 2),
                        round(df["durasi_menit"].mean(), 2)], dtype=object)
})
print("\nTABEL KPI")
print(kpi.to_string(index=False))

#File hasil KPI disimpan
kpi.to_csv("data_hasil_analisis/01_hasil_kpi.csv", index=False)


#2-4_analisis_{kolom kategori}
#Total hanya untuk jumlah lagu dan durasi (bermakna dijumlahkan)
#Rata-rata untuk kolom skor/fitur audio (tidak bermakna dijumlahkan)
kolom_rata = ["popularity", "danceability", "energy", "valence",
              "acousticness", "tempo", "loudness"]
nomor = 2
for kolom in kolom_kategori:
    hasil = df.groupby(kolom).agg(
        jumlah_lagu=("instance_id", "count"),
        total_durasi_menit=("durasi_menit", "sum"),
        rata_durasi_menit=("durasi_menit", "mean"),
        **{f"rata_{k}": (k, "mean") for k in kolom_rata}
    ).reset_index()

    #Porsi tiap kelompok terhadap seluruh lagu (%)
    hasil["porsi_pct"] = hasil["jumlah_lagu"] / hasil["jumlah_lagu"].sum() * 100

    #Urutkan dari rata-rata popularitas terbesar
    hasil = hasil.sort_values("rata_popularity", ascending=False)
    hasil = hasil.round(2)

    print(f"\nTABEL ANALISIS PER {kolom.upper()}")
    print(hasil.head(5).to_string(index=False))

    #File hasil masing-masing analisis kolom kategori disimpan
    hasil.to_csv(f"data_hasil_analisis/0{nomor}_analisis_{kolom}.csv", index=False)
    nomor += 1


#5_peringkat_artis
#10 artis dengan popularitas tertinggi (beserta nama lagunya)
#Jika popularitas sama, diurutkan berdasarkan alfabet nama artis lalu nama lagu
#(drop_duplicates mempertahankan baris pertama = lagu dengan popularitas tertinggi)
top_artis = (df.sort_values(["popularity", "artist_name", "track_name"], ascending=[False, True, True])
               .drop_duplicates(subset="artist_name")
               .head(10)[["artist_name", "track_name", "music_genre", "popularity"]]
               .reset_index(drop=True))
#Tambahkan kolom peringkat ke-1 sampai ke-10
top_artis.insert(0, "peringkat", top_artis.index + 1)
print("\nTABEL TOP 10 ARTIS DENGAN POPULARITAS TERTINGGI")
print(top_artis.to_string(index=False))

#File hasil analisis peringkat popularitas disimpan
top_artis.to_csv("data_hasil_analisis/05_peringkat_artis.csv", index=False)


#6_peringkat_genre
rank_genre = (df.groupby("music_genre")
                .agg(rata_popularitas=("popularity", "mean"),
                     jumlah_lagu=("instance_id", "count"))
                .sort_values("rata_popularitas", ascending=False)
                .round(2)
                .reset_index())
rank_genre.insert(0, "peringkat", rank_genre.index+1)
print("\nTABEL PERINGKAT GENRE BERDASARKAN RATA-RATA POPULARITAS")
print(rank_genre.to_string(index=False))

#File hasil analisis peringkat genre disimpan
rank_genre.to_csv("data_hasil_analisis/06_peringkat_genre.csv", index=False)


print("\nSemua hasil disimpan di folder: data_hasil_analisis/\n")