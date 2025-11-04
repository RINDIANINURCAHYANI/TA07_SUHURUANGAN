# src/model_suhu.py
import pandas as pd
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import os

def simulasi_suhu(T0=20, t_max=3600, n_points=500, R=0.5, C=1000, Q_max=500, shower_start=1800, shower_end=3600, plot=True, simpan_csv=True):
    """
    Fungsi simulasi suhu ruangan menggunakan model ODE sederhana.
    T0          : suhu awal (°C)
    t_max       : durasi simulasi (detik)
    n_points    : jumlah titik waktu simulasi
    R           : hambatan termal (°C/W)
    C           : kapasitas panas ruangan (J/°C)
    Q_max       : panas pemanas maksimum (W)
    shower_start: waktu mulai pemanas aktif (detik)
    shower_end  : waktu selesai pemanas aktif (detik)
    plot        : True untuk menampilkan grafik
    simpan_csv  : True untuk menyimpan output CSV
    """

    # === 1. Baca dataset suhu ===
    data = pd.read_csv("data/bath_EMY.csv")

    # Ambil kolom suhu dari data
    T_data = data["Temp"].values if "Temp" in data.columns else data.iloc[:,1].values

    # Suhu lingkungan rata-rata
    T_out = np.mean(T_data)

    # Fungsi input panas: aktif sementara
    def Q_in(t):
        return Q_max if shower_start <= t <= shower_end else 0

    # ODE model
    def model(T, t):
        return (1/(R*C))*(T_out - T) + Q_in(t)/C

    # Simulasi
    t = np.linspace(0, t_max, n_points)
    T_sim = odeint(model, T0, t).flatten()
    u = [100 if shower_start <= ti <= shower_end else 0 for ti in t]  # % kontrol

    # Simpan CSV
    if simpan_csv:
        os.makedirs("output", exist_ok=True)
        np.savetxt(
            "output/hasil_simulasi.csv",
            np.column_stack((t, T_sim)),
            delimiter=",",
            header="time_sec,temperature_C",
            comments=''
        )
        print("✅ Hasil simulasi disimpan ke: output/hasil_simulasi.csv")

    # Plot
    if plot:
        plt.figure(figsize=(10, 5))
        plt.plot(t / 60, T_sim, label="Suhu Ruangan (Simulasi)", color='blue')
        plt.axhline(y=T_out, color="r", linestyle="--", label=f"Suhu Rata-rata Data ({T_out:.2f}°C)")
        plt.plot(t / 60, u, 'g--', label="Kontrol Pemanas (%)")
        plt.xlabel("Waktu (menit)")
        plt.ylabel("Suhu / Kontrol (%)")
        plt.title("Simulasi Sistem Dinamik Suhu Ruangan (bath_EMY Dataset)")
        plt.legend()
        plt.grid(True)
        plt.show()

    return t, T_sim, u


# === 2. Jika dijalankan langsung (standalone) ===
if __name__ == "__main__":
    simulasi_suhu()
