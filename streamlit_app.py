import streamlit as st
import pandas as pd

# ==========================================
# KONFIGURASI & DATA
# ==========================================

st.set_page_config(
    page_title="Kalkulator Kimia",
    page_icon="⚗️",
    layout="centered"
)

# Data Unsur Periodik (Data acuan dari IUPAC 2024)
# Sumber: https://www.nist.gov/pml/periodic-table-data
UNSUR = {
    "H": {"nomor": 1, "nama": "Hidrogen", "massa": 1.008},
    "He": {"nomor": 2, "nama": "Helium", "massa": 4.0026},
    "Li": {"nomor": 3, "nama": "Litium", "massa": 6.94},
    "Be": {"nomor": 4, "nama": "Berilium", "massa": 9.0122},
    "B": {"nomor": 5, "nama": "Boron", "massa": 10.81},
    "C": {"nomor": 6, "nama": "Karbon", "massa": 12.011},
    "N": {"nomor": 7, "nama": "Nitrogen", "massa": 14.007},
    "O": {"nomor": 8, "nama": "Oksigen", "massa": 15.999},
    "F": {"nomor": 9, "nama": "Fluor", "massa": 18.998},
    "Ne": {"nomor": 10, "nama": "Neon", "massa": 20.180},
    "Na": {"nomor": 11, "nama": "Natrium", "massa": 22.990},
    "Mg": {"nomor": 12, "nama": "Magnesium", "massa": 24.305},
    "Al": {"nomor": 13, "nama": "Aluminium", "massa": 26.982},
    "Si": {"nomor": 14, "nama": "Silikon", "massa": 28.085},
    "P": {"nomor": 15, "nama": "Fosfor", "massa": 30.974},
    "S": {"nomor": 16, "nama": "Belerang", "massa": 32.06},
    "Cl": {"nomor": 17, "nama": "Klor", "massa": 35.45},
    "Ar": {"nomor": 18, "nama": "Argon", "massa": 39.948},
    "K": {"nomor": 19, "nama": "Kalium", "massa": 39.098},
    "Ca": {"nomor": 20, "nama": "Kalsium", "massa": 40.078},
    "Sc": {"nomor": 21, "nama": "Skandium", "massa": 44.956},
    "Ti": {"nomor": 22, "nama": "Titanium", "massa": 47.867},
    "V": {"nomor": 23, "nama": "Vanadium", "massa": 50.942},
    "Cr": {"nomor": 24, "nama": "Krom", "massa": 51.996},
    "Mn": {"nomor": 25, "nama": "Mangan", "massa": 54.938},
    "Fe": {"nomor": 26, "nama": "Besi", "massa": 55.845},
    "Co": {"nomor": 27, "nama": "Kobalt", "massa": 58.933},
    "Ni": {"nomor": 28, "nama": "Nikel", "massa": 58.693},
    "Cu": {"nomor": 29, "nama": "Tembaga", "massa": 63.546},
    "Zn": {"nomor": 30, "nama": "Seng", "massa": 65.38},
    "Ga": {"nomor": 31, "nama": "Galium", "massa": 69.723},
    "Ge": {"nomor": 32, "nama": "Germanium", "massa": 72.630},
    "As": {"nomor": 33, "nama": "Arsen", "massa": 74.922},
    "Se": {"nomor": 34, "nama": "Selenium", "massa": 78.971},
    "Br": {"nomor": 35, "nama": "Brom", "massa": 79.904},
    "Kr": {"nomor": 36, "nama": "Kripton", "massa": 83.798},
    "Rb": {"nomor": 37, "nama": "Rubidium", "massa": 85.468},
    "Sr": {"nomor": 38, "nama": "Stronsium", "massa": 87.62},
    "Y": {"nomor": 39, "nama": "Itrium", "massa": 88.906},
    "Zr": {"nomor": 40, "nama": "Zirkonium", "massa": 91.224},
    "Nb": {"nomor": 41, "nama": "Niobium", "massa": 92.906},
    "Mo": {"nomor": 42, "nama": "Molibdenum", "massa": 95.95},
    "Tc": {"nomor": 43, "nama": "Teknetium", "massa": 98},
    "Ru": {"nomor": 44, "nama": "Rutenium", "massa": 101.07},
    "Rh": {"nomor": 45, "nama": "Rodium", "massa": 102.91},
    "Pd": {"nomor": 46, "nama": "Palladium", "massa": 106.42},
    "Ag": {"nomor": 47, "nama": "Perak", "massa": 107.87},
    "Cd": {"nomor": 48, "nama": "Kadmium", "massa": 112.41},
    "In": {"nomor": 49, "nama": "Indium", "massa": 114.82},
    "Sn": {"nomor": 50, "nama": "Timah", "massa": 118.71},
    "Sb": {"nomor": 51, "nama": "Antimon", "massa": 121.76},
    "Te": {"nomor": 52, "nama": "Telurium", "massa": 127.60},
    "I": {"nomor": 53, "nama": "Iodium", "massa": 126.90},
    "Xe": {"nomor": 54, "nama": "Xenon", "massa": 131.29},
    "Cs": {"nomor": 55, "nama": "Sesium", "massa": 132.91},
    "Ba": {"nomor": 56, "nama": "Barium", "massa": 137.33},
    "La": {"nomor": 57, "nama": "Lantanum", "massa": 138.91},
    "Ce": {"nomor": 58, "nama": "Serium", "massa": 140.12},
    "Pr": {"nomor": 59, "nama": "Praseodimium", "massa": 140.91},
    "Nd": {"nomor": 60, "nama": "Neodimium", "massa": 144.24},
    "Pm": {"nomor": 61, "nama": "Prometium", "massa": 145},
    "Sm": {"nomor": 62, "nama": "Samarium", "massa": 150.36},
    "Eu": {"nomor": 63, "nama": "Europium", "massa": 151.96},
    "Gd": {"nomor": 64, "nama": "Gadolinium", "massa": 157.25},
    "Tb": {"nomor": 65, "nama": "Terbium", "massa": 158.93},
    "Dy": {"nomor": 66, "nama": "Disprosium", "massa": 162.50},
    "Ho": {"nomor": 67, "nama": "Holmium", "massa": 164.93},
    "Er": {"nomor": 68, "nama": "Erbium", "massa": 167.26},
    "Tm": {"nomor": 69, "nama": "Tulium", "massa": 168.93},
    "Yb": {"nomor": 70, "nama": "Iterbium", "massa": 173.05},
    "Lu": {"nomor": 71, "nama": "Lutetium", "massa": 174.97},
    "Hf": {"nomor": 72, "nama": "Hafnium", "massa": 178.49},
    "Ta": {"nomor": 73, "nama": "Tantalum", "massa": 180.95},
    "W": {"nomor": 74, "nama": "Tungsten", "massa": 183.84},
    "Re": {"nomor": 75, "nama": "Rhenium", "massa": 186.21},
    "Os": {"nomor": 76, "nama": "Osmium", "massa": 190.23},
    "Ir": {"nomor": 77, "nama": "Iridium", "massa": 192.22},
    "Pt": {"nomor": 78, "nama": "Platina", "massa": 195.08},
    "Au": {"nomor": 79, "nama": "Emas", "massa": 196.97},
    "Hg": {"nomor": 80, "nama": "Raksa", "massa": 200.59},
    "Tl": {"nomor": 81, "nama": "Talium", "massa": 204.38},
    "Pb": {"nomor": 82, "nama": "Timbal", "massa": 207.2},
    "Bi": {"nomor": 83, "nama": "Bismut", "massa": 208.98},
    "Po": {"nomor": 84, "nama": "Polonium", "massa": 209},
    "At": {"nomor": 85, "nama": "Astatin", "massa": 210},
    "Rn": {"nomor": 86, "nama": "Radon", "massa": 222},
    "Fr": {"nomor": 87, "nama": "Fransium", "massa": 223},
    "Ra": {"nomor": 88, "nama": "Radium", "massa": 226},
    "Ac": {"nomor": 89, "nama": "Aktinium", "massa": 227},
    "Th": {"nomor": 90, "nama": "Thorium", "massa": 232.04},
    "Pa": {"nomor": 91, "nama": "Protaktinium", "massa": 231.04},
    "U": {"nomor": 92, "nama": "Uranium", "massa": 238.03}
}

# ==========================================
# INISIALISASI SESSION STATE
# ==========================================

if 'riwayat' not in st.session_state:
    st.session_state.riwayat = []

# ==========================================
# FUNGSI-FUNGSI LOGIKA
# ==========================================

def simpan_riwayat(data):
    st.session_state.riwayat.insert(0, data)

def hapus_riwayat():
    st.session_state.riwayat = []

def hitung_larutan(mr, volume, molaritas):
    """Rumus: massa (g) = Molaritas (mol/L) × Volume (L) × Mr (g/mol)
    Atau: massa = M × (V/1000) × Mr"""
    if mr <= 0 or volume <= 0 or molaritas <= 0:
        return None
    massa = molaritas * (volume / 1000) * mr
    return massa

def hitung_v2(m1, v1, m2):
    """Rumus: M1 × V1 = M2 × V2 → V2 = (M1 × V1) / M2"""
    if m1 <= 0 or v1 <= 0 or m2 <= 0:
        return None
    v2 = (m1 * v1) / m2
    return v2

def hitung_v1(m1, m2, v2):
    """Rumus: M1 × V1 = M2 × V2 → V1 = (M2 × V2) / M1"""
    if m1 <= 0 or m2 <= 0 or v2 <= 0:
        return None
    v1 = (m2 * v2) / m1
    return v1

def hitung_m1(v1, m2, v2):
    """Rumus: M1 × V1 = M2 × V2 → M1 = (M2 × V2) / V1"""
    if v1 <= 0 or m2 <= 0 or v2 <= 0:
        return None
    m1 = (m2 * v2) / v1
    return m1

def hitung_m2(m1, v1, v2):
    """Rumus: M1 × V1 = M2 × V2 → M2 = (M1 × V1) / V2"""
    if m1 <= 0 or v1 <= 0 or v2 <= 0:
        return None
    m2 = (m1 * v1) / v2
    return m2

# ==========================================
# TAMPILAN UTAMA APLIKASI
# ==========================================

st.title("⚗️ Kalkulator Kimia")
st.markdown("---")

# Membuat Tab Menu
tab_larutan, tab_pengenceran, tab_periodik = st.tabs([
    "🧪 Pembuatan Larutan", 
    "💧 Pengenceran", 
    "📊 Tabel Periodik"
])

# ======================
# TAB 1: PEMBUATAN LARUTAN
# ======================
with tab_larutan:
    st.subheader("Hitung Massa Zat Terlarut")
    
    # Tampilkan Rumus
    with st.expander("📐 Lihat Rumus", expanded=False):
        st.markdown("""
        ### Rumus Pembuatan Larutan:
        
        $$ \\text{Massa} = M \\times \\frac{V}{1000} \\times Mr $$
        
        Di mana:
        - **M** = Molaritas larutan (mol/L)
        - **V** = Volume larutan yang ingin dibuat (mL)
        - **Mr** = Massa molar zat terlarut (g/mol)
        
        **Referensi:** 
        - Petrucci, R.H. et al. (2017). *General Chemistry: Principles & Modern Applications*. Pearson.
        - Atkin, P. (2020). *Chemical Principles*. Oxford University Press.
        """)
    
    col1, col2 = st.columns(2)
    with col1:
        mr = st.number_input("Massa Molar (Mr) [g/mol]", min_value=0.0, key="mr_input", help="Massa molar zat yang akan larut")
        volume = st.number_input("Volume (V) [mL]", min_value=0.0, key="vol_input", help="Volume larutan akhir")
    with col2:
        molaritas = st.number_input("Konsentrasi (M) [mol/L]", min_value=0.0, key="mol_input", help="Konsentrasi molar larutan")
    
    col_btn = st.columns(3)
    with col_btn[0]:
        hitung_btn = st.button("Hitung Massa", type="primary")
    
    if hitung_btn:
        if mr <= 0 or volume <= 0 or molaritas <= 0:
            st.error("Semua nilai harus lebih dari 0!")
        else:
            massa = hitung_larutan(mr, volume, molaritas)
            hasil_teks = f"Massa yang dibutuhkan: {massa:.4
