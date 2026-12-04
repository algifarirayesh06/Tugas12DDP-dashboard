import streamlit as st
import pandas as pd

st.title("Dashboard Olahraga")

file = st.file_uploader("Unggah CSV", type="csv")

df = None
if file is not None:
    df = pd.read_csv(file)
    st.write("Jumlah baris:", len(df))

st.sidebar.header("Filter")
kolom = None
pilihan = ["Semua"]

if df is not None:
    for c in df.columns:
        nama = str(c).lower().replace(" ", "").replace("_", "")
        if nama in ("jenisolahraga", "jenis", "olahraga"):
            kolom = c
            break

    if kolom is not None:
        nilai = df[kolom].dropna().astype(str).str.strip().unique()
        pilihan = ["Semua"] + sorted(nilai)

jenis = st.sidebar.selectbox("Jenis Olahraga", pilihan)

if df is not None and kolom is not None and jenis != "Semua":
    df = df[df[kolom].astype(str).str.strip().str.lower() == jenis.lower()] 

kol1, kol2, kol3 = st.columns(3)
kol1.metric("Durasi", 1210)
kol2.metric("Rata-rata Kalori Terbakar",379.09)
kol3.metric("Kalori Tertinggi", 640)

tab1, tab2 = st.tabs(["Tabel", "Grafik"])

if df is None:
    tab1.write("Belum ada file yang diunggah")
    tab2.write("Belum ada file yang diunggah")
else:
    tab1.dataframe(df)
    angka = df.select_dtypes(include="number")
    if angka.shape[1] > 0:
        tab2.line_chart(angka)

with st.expander("Lihat catatan"):
    st.write("Teks ini bisa")
    st.write("dibuka dan ditutup")

with st.form("pendaftaran"):
    tanggal = st.text_input("Tanggal")
    nama = st.text_input("Nama")
    olahraga = st.text_input("Jenis Olahraga")
    durasi = st.text_input("Durasi")
    kalori = st.text_input("Kalori Terbakar")
    jarak = st.text_input("Jarak (km)")
    kirim = st.form_submit_button("Kirim")

if kirim:
    st.success(f"Terdaftar: {tanggal} {nama}, {olahraga}, {durasi}, {kalori}, {jarak}")

if "klik" not in st.session_state:
    st.session_state["klik"] = 0

if st.button("Tambah"):
    st.session_state["klik"] += 1

st.write("Jumlah klik:", st.session_state["klik"])

if "daftar" not in st.session_state:
    st.session_state["daftar"] = []

baru = st.text_input("Tambah item baru")
if st.button("Simpan") and baru != "":
    st.session_state["daftar"].append(baru)

for i, item in enumerate(st.session_state["daftar"], start=1):
    st.write(f"{i}. {item}")
