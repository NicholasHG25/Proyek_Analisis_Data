# Dashboard Kualitas Udara Shunyi 🌫️

Proyek analisis data kualitas udara di stasiun Shunyi, Beijing, berdasarkan dataset PRSA (2013–2017).

## Deskripsi Proyek

Dashboard ini menjawab dua pertanyaan bisnis:
1. Bagaimana tren kualitas udara (PM2.5) di Shunyi dari 2013 hingga 2017 dan pada bulan apa polusi paling ekstrem?
2. Bagaimana pengaruh suhu (TEMP) dan kecepatan angin (WSPM) terhadap konsentrasi PM2.5 selama periode 2013–2017?

## Struktur Folder

```
submission/
├── dashboard/
│   ├── dashboard.py
│   └── main_data.csv
├── data/
│   └── PRSA_Data_Shunyi_20130301-20170228.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

## Setup Environment

### Menggunakan Anaconda
```bash
conda create --name air-quality python=3.9
conda activate air-quality
pip install -r requirements.txt
```

### Menggunakan Shell/Terminal
```bash
mkdir submission
cd submission
pip install -r requirements.txt
```

## Menjalankan Dashboard

```bash
streamlit run dashboard/dashboard.py
```

Dashboard akan otomatis terbuka di browser pada `http://localhost:8501`
