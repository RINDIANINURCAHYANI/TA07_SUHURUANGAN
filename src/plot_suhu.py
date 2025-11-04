import numpy as np
import matplotlib.pyplot as plt
import os

# === 1. Pastikan file hasil simulasi ada ===
file_path = "output/hasil_simulasi.csv"

if not os.path.exists(file_path):
    print("❌ File hasil_simulasi.csv tidak ditemukan!")
    print("➡️ Jalankan dulu: python src/model_suhu.py")
    exit()

# === 2. Baca hasil simulasi dari file ===
sim = np.loadtxt(file_path, delimiter=",", skiprows=1)

# Cek apakah file kosong
if sim.ndim == 1 or sim.size == 0:
    print("⚠️ File hasil_simulasi.csv kosong atau tidak valid!")
    print("➡️ Pastikan src/model_suhu.py sudah berjalan tanpa error.")
    exit()

t_sim, T_sim = sim[:, 0], sim[:, 1]

# === 3. Plot hasil simulasi ===
plt.figure(figsize=(10, 5))
plt.plot(t_sim / 60, T_sim, label="Suhu Ruangan (Simulasi)", color='blue')

plt.xlabel("Waktu (menit)")
plt.ylabel("Suhu (°C)")
plt.title("Plot Hasil Simulasi Suhu Ruangan (Dari File CSV)")
plt.legend()
plt.grid(True)

# === 4. Tambahkan informasi suhu awal & akhir ===
T_awal, T_akhir = T_sim[0], T_sim[-1]
plt.text(t_sim[-1] / 60 * 0.7, T_awal + (T_akhir - T_awal) / 2,
         f"Suhu awal: {T_awal:.2f}°C\nSuhu akhir: {T_akhir:.2f}°C",
         bbox=dict(facecolor='white', alpha=0.8))

plt.show()

print("✅ Plot simulasi selesai ditampilkan.")
