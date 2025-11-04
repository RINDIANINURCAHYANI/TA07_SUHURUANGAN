import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# web/app.py
import streamlit as st
import matplotlib.pyplot as plt
from src.model_suhu import simulasi_suhu

st.set_page_config(page_title="Simulasi Suhu Ruangan", layout="wide")

st.title("Simulasi Sistem Dinamik Suhu Ruangan (Kamar Mandi)")
st.write("Web interaktif untuk simulasi suhu ruangan berdasarkan dataset `bath_EMY.csv`.")

# ======= Sidebar untuk parameter =======
st.sidebar.header("Parameter Simulasi")

T0 = st.sidebar.number_input("Suhu Awal T0 (°C)", min_value=0.0, max_value=40.0, value=22.0)
t_max = st.sidebar.number_input("Durasi Simulasi (detik)", min_value=600, max_value=86400, value=3600)
Q_max = st.sidebar.number_input("Daya Pemanas Q_max (W)", min_value=0, max_value=2000, value=500)
R = st.sidebar.number_input("Hambatan Termal R (°C/W)", min_value=0.1, max_value=10.0, value=0.5)
C = st.sidebar.number_input("Kapasitas Panas C (J/°C)", min_value=100, max_value=100000, value=1000)
shower_start = st.sidebar.number_input("Waktu Mulai Pemanas (detik)", min_value=0, max_value=int(t_max), value=1800)
shower_end = st.sidebar.number_input("Waktu Selesai Pemanas (detik)", min_value=0, max_value=int(t_max), value=3600)

# Tombol simulasi
if st.sidebar.button("Jalankan Simulasi"):
    # ======= Panggil fungsi simulasi =======
    t, T_sim, u = simulasi_suhu(
        T0=T0,
        t_max=t_max,
        n_points=500,
        R=R,
        C=C,
        Q_max=Q_max,
        shower_start=shower_start,
        shower_end=shower_end,
        plot=False,        # jangan langsung plot matplotlib
        simpan_csv=True
    )

    # ======= Plot hasil =======
    fig, ax1 = plt.subplots(figsize=(10,5))

    ax1.plot(t/60, T_sim, color='blue', label='Suhu Ruangan (°C)')
    ax1.axhline(y=T_sim[0], color='red', linestyle='--', label=f'Suhu Awal T0={T0}°C')
    ax1.set_xlabel("Waktu (menit)")
    ax1.set_ylabel("Suhu Ruangan (°C)")
    ax1.grid(True)

    ax2 = ax1.twinx()
    ax2.plot(t/60, u, 'g--', label="Kontrol Pemanas (%)")
    ax2.set_ylabel("Kontrol Pemanas (%)", color='g')
    ax2.tick_params(axis='y', labelcolor='g')

    fig.tight_layout()
    ax1.legend(loc="upper left")
    ax2.legend(loc="upper right")

    st.pyplot(fig)

    # ======= Tampilkan CSV hasil simulasi =======
    st.success("Simulasi selesai! Hasil disimpan di `output/hasil_simulasi.csv`")
    st.download_button(
        label="Download Hasil CSV",
        data=open("output/hasil_simulasi.csv","rb").read(),
        file_name="hasil_simulasi.csv",
        mime="text/csv"
    )
