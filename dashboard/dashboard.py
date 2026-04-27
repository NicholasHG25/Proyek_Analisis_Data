import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Konfigurasi Halaman
st.set_page_config(
    page_title="Kualitas Udara Shunyi",
    page_icon="🌫️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;600&display=swap');
        html, body, [class*="css"] { font-family: 'IBM Plex Sans', sans-serif; }

        [data-testid="metric-container"] {
            background: linear-gradient(135deg, #1e2130, #252a3d);
            border: 1px solid #2e3352;
            border-radius: 12px;
            padding: 16px;
        }
        [data-testid="metric-container"] label { color: #8892b0 !important; font-size: 0.8rem !important; }
        [data-testid="metric-container"] [data-testid="stMetricValue"] {
            color: #ccd6f6 !important; font-size: 1.6rem !important; font-weight: 600 !important;
        }

        .section-header {
            background: linear-gradient(90deg, #1e2130, transparent);
            border-left: 3px solid #4fc3f7;
            padding: 8px 16px;
            margin: 16px 0 8px 0;
            border-radius: 0 8px 8px 0;
            color: #ccd6f6;
            font-weight: 600;
            font-size: 1.1rem;
        }

        [data-testid="stSidebar"] { background-color: #131720; border-right: 1px solid #2e3352; }
        hr { border-color: #2e3352 !important; margin: 24px 0 !important; }
        .caption-text { color: #556; font-size: 0.75rem; text-align: center; margin-top: 32px; }
    </style>
""", unsafe_allow_html=True)


# Load Data
@st.cache_data
def load_data():
    paths = [
        "dashboard/main_data.csv",
        "main_data.csv",
        os.path.join(os.path.dirname(__file__), "dashboard", "main_data.csv")
    ]
    df = None
    for path in paths:
        if os.path.exists(path):
            df = pd.read_csv(path)
            break
    if df is None:
        st.error("❌ File main_data.csv tidak ditemukan. Pastikan file ada di folder dashboard/")
        st.stop()

    if 'datetime' not in df.columns:
        df['datetime'] = pd.to_datetime(df[['year', 'month', 'day', 'hour']])

    df['pm25_kategori'] = pd.cut(df['PM2.5'],
        bins=[0, 50, 100, 150, 250, df['PM2.5'].max() + 1],
        labels=['Baik', 'Sedang', 'Tidak Sehat', 'Sangat Tidak Sehat', 'Berbahaya'])

    df['wspm_kategori'] = pd.cut(df['WSPM'],
        bins=[-0.01, 1, 2, 4, df['WSPM'].max() + 1],
        labels=['Sangat Lemah', 'Lemah', 'Sedang', 'Kencang'])

    df['temp_kategori'] = pd.cut(df['TEMP'],
        bins=[-50, 0, 10, 20, df['TEMP'].max() + 1],
        labels=['Sangat Dingin', 'Dingin', 'Sejuk', 'Hangat'])

    return df

df = load_data()

# Matplotlib dark theme
plt.rcParams.update({
    'figure.facecolor': '#1a1e2e',
    'axes.facecolor': '#1a1e2e',
    'axes.edgecolor': '#2e3352',
    'axes.labelcolor': '#8892b0',
    'xtick.color': '#8892b0',
    'ytick.color': '#8892b0',
    'text.color': '#ccd6f6',
    'grid.color': '#2e3352',
    'grid.alpha': 0.5,
})


# Sidebar Filter
with st.sidebar:
    st.markdown("## 🔧 Filter Data")
    st.markdown("---")

    tahun_list = sorted(df['year'].unique())
    tahun_terpilih = st.multiselect("📅 Tahun", options=tahun_list, default=tahun_list)

    bulan_dict = {
        1:'Januari', 2:'Februari', 3:'Maret', 4:'April',
        5:'Mei', 6:'Juni', 7:'Juli', 8:'Agustus',
        9:'September', 10:'Oktober', 11:'November', 12:'Desember'
    }
    bulan_terpilih = st.multiselect(
        "🗓️ Bulan",
        options=list(bulan_dict.keys()),
        format_func=lambda x: bulan_dict[x],
        default=list(bulan_dict.keys())
    )

    kategori_list = ['Baik', 'Sedang', 'Tidak Sehat', 'Sangat Tidak Sehat', 'Berbahaya']
    kategori_terpilih = st.multiselect("🏷️ Kategori PM2.5", options=kategori_list, default=kategori_list)

    st.markdown("---")

    df_filtered = df[
        (df['year'].isin(tahun_terpilih)) &
        (df['month'].isin(bulan_terpilih)) &
        (df['pm25_kategori'].isin(kategori_terpilih))
    ]

    st.metric("Total Data", f"{len(df_filtered):,} baris")
    st.caption("Data: PRSA Shunyi 2013–2017")


# Header
st.markdown("""
    <div style='padding: 24px 0 8px 0;'>
        <h1 style='color: #ccd6f6; font-size: 2rem; font-weight: 600; margin: 0;'>
            🌫️ Dashboard Kualitas Udara Shunyi
        </h1>
        <p style='color: #8892b0; margin: 4px 0 0 0; font-size: 0.95rem;'>
            Analisis konsentrasi PM2.5 dan hubungannya dengan kondisi cuaca · 2013–2017
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")


# Metric Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("📊 Rata-rata PM2.5", f"{df_filtered['PM2.5'].mean():.1f} µg/m³")
c2.metric("🔺 PM2.5 Tertinggi", f"{df_filtered['PM2.5'].max():.0f} µg/m³")
c3.metric("🌡️ Rata-rata Suhu", f"{df_filtered['TEMP'].mean():.1f} °C")
c4.metric("💨 Rata-rata Angin", f"{df_filtered['WSPM'].mean():.2f} m/s")

st.markdown("---")


# Pertanyaan 1 - Tren Waktu
st.markdown('<div class="section-header">📈 Pertanyaan 1 — Tren Kualitas Udara (2013–2017)</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("##### Tren Rata-rata PM2.5 per Tahun")
    yearly = df_filtered.groupby('year')['PM2.5'].mean().reset_index()
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.plot(yearly['year'], yearly['PM2.5'], marker='o', color='#4fc3f7',
            linewidth=2.5, markersize=8, zorder=3)
    ax.fill_between(yearly['year'], yearly['PM2.5'], alpha=0.15, color='#4fc3f7')
    ax.axhline(df_filtered['PM2.5'].mean(), color='#f48fb1', linestyle='--',
               linewidth=1.2, label=f"Rata-rata: {df_filtered['PM2.5'].mean():.1f} µg/m³")
    ax.set_xticks(yearly['year'])
    for x, y in zip(yearly['year'], yearly['PM2.5']):
        ax.annotate(f'{y:.1f}', (x, y), textcoords="offset points",
                    xytext=(0, 10), ha='center', fontsize=9, color='#ccd6f6')
    ax.set_xlabel('Tahun')
    ax.set_ylabel('PM2.5 (µg/m³)')
    ax.legend(fontsize=8, facecolor='#1a1e2e', edgecolor='#2e3352')
    ax.grid(True, axis='y')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.markdown("##### Rata-rata PM2.5 per Bulan")
    monthly = df_filtered.groupby('month')['PM2.5'].mean().reset_index()
    bulan_label = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
    avg = df_filtered['PM2.5'].mean()
    colors_bar = ['#ef5350' if x > avg else '#4fc3f7' for x in monthly['PM2.5']]

    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.bar(monthly['month'], monthly['PM2.5'], color=colors_bar,
           edgecolor='#0f1117', linewidth=0.5)
    ax.axhline(avg, color='#f48fb1', linestyle='--',
               linewidth=1.2, label=f"Rata-rata: {avg:.1f} µg/m³")
    ax.set_xticks(monthly['month'])
    ax.set_xticklabels([bulan_label[m-1] for m in monthly['month']], rotation=45, fontsize=8)
    ax.set_xlabel('Bulan')
    ax.set_ylabel('PM2.5 (µg/m³)')
    ax.legend(fontsize=8, facecolor='#1a1e2e', edgecolor='#2e3352')
    ax.grid(True, axis='y')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")


# Pertanyaan 2 - Hubungan Cuaca
st.markdown('<div class="section-header">🌤️ Pertanyaan 2 — Pengaruh Cuaca terhadap PM2.5</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    r_wspm = df_filtered['WSPM'].corr(df_filtered['PM2.5'])
    st.markdown(f"##### Kecepatan Angin vs PM2.5 &nbsp; `r = {r_wspm:.3f}`")
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.scatter(df_filtered['WSPM'], df_filtered['PM2.5'],
               alpha=0.08, color='#66bb6a', s=4, rasterized=True)
    ax.set_xlabel('Kecepatan Angin (m/s)')
    ax.set_ylabel('PM2.5 (µg/m³)')
    ax.grid(True)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    r_temp = df_filtered['TEMP'].corr(df_filtered['PM2.5'])
    st.markdown(f"##### Suhu vs PM2.5 &nbsp; `r = {r_temp:.3f}`")
    fig, ax = plt.subplots(figsize=(6, 3.8))
    ax.scatter(df_filtered['TEMP'], df_filtered['PM2.5'],
               alpha=0.08, color='#ef5350', s=4, rasterized=True)
    ax.set_xlabel('Suhu (°C)')
    ax.set_ylabel('PM2.5 (µg/m³)')
    ax.grid(True)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# Heatmap
st.markdown("##### Heatmap — Rata-rata PM2.5 per Kombinasi Suhu & Kecepatan Angin")
pivot = df_filtered.pivot_table(
    values='PM2.5',
    index='temp_kategori',
    columns='wspm_kategori',
    aggfunc='mean'
)
fig, ax = plt.subplots(figsize=(10, 3.8))
sns.heatmap(pivot, annot=True, fmt='.1f', cmap='RdYlGn_r',
            ax=ax, linewidths=0.5, linecolor='#0f1117',
            annot_kws={'size': 10, 'color': '#0f1117'})
ax.set_xlabel('Kecepatan Angin')
ax.set_ylabel('Suhu')
plt.tight_layout()
st.pyplot(fig)
plt.close()


# Footer
st.markdown("---")
st.markdown(
    '<p class="caption-text">📊 Sumber data: PRSA Dataset Shunyi 2013–2017 &nbsp;|&nbsp; Dibuat dengan Streamlit</p>',
    unsafe_allow_html=True
)
