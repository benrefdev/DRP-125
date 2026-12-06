import pandas as pd

#INFORMASI DATA BERSIH
#Membentuk data frame dari file perbaikan terakhir
df = pd.read_csv("data_hasil_perbaikan/4_hasil_hapus_data_invalid.csv", sep=",")

#Print informasi data frame
print(df.shape)
print(df.describe(),"\n")
print(df.head(),"\n")
print(df.info())

print("\nFile ditetapkan sebagai file 5_data_bersih.csv\n")
df.to_csv("data_bersih/5_data_bersih.csv", index=False)