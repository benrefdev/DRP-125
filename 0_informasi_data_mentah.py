import pandas as pd

#INFORMASI DATA MENTAH
#Membentuk data frame
df = pd.read_csv("0_data_mentah(music_genre).csv", sep=",")

#Print informasi data frame
print(df.shape)
print(df.describe(),"\n")
print(df.head(),"\n")
print(df.info())