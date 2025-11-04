import pandas as pd

# Baca data dari sensor kamar mandi
data = pd.read_csv("data/bath_EMY.csv")

# Ubah kolom waktu ke detik dari awal
data['timestamp'] = pd.to_datetime(data['timestamp'])
data['time_s'] = (data['timestamp'] - data['timestamp'].iloc[0]).dt.total_seconds()

# Simpan versi sederhana
data[['time_s', 'bath_temp']].to_csv("data/parameter_suhu.csv", index=False)
print("Data berhasil disimpan ke data/parameter_suhu.csv")
