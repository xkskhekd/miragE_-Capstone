# 🧠 Emotion Insight Dashboard

Dashboard interaktif berbasis Streamlit untuk menganalisis distribusi emosi wajah serta mengevaluasi performa model machine learning dalam klasifikasi emosi.

Project ini dibuat untuk membantu pengguna memahami pola emosi melalui visualisasi data yang modern, interaktif, dan mudah dipahami oleh pengguna awam.

---

🌐 Demo Aplikasi

Streamlit Deployment:
https://mirage-capstoneproject.streamlit.app/

Link Website:
https://mirage-project-peach.vercel.app/

# 📌 Project Overview

Analisis emosi wajah merupakan salah satu penerapan Artificial Intelligence yang banyak digunakan dalam berbagai bidang seperti:

- Kesehatan mental
- Customer experience
- Human-computer interaction
- Analisis perilaku pengguna
- Sistem pembelajaran adaptif

Project ini berfokus pada:

- Analisis distribusi emosi wajah
- Evaluasi performa model machine learning
- Visualisasi data interaktif
- Penyampaian insight berbasis data

Dashboard dikembangkan menggunakan Streamlit dengan desain modern aesthetic dark mode dan visualisasi interaktif menggunakan Plotly.

---

# ❓ Business Questions

1. Bagaimana distribusi proporsi masing-masing kelas emosi wajah (seperti happy, sad, angry, fear, dan surprise) dalam dataset selama proses pengumpulan data, dan apakah terdapat ketidakseimbangan kelas (class imbalance) yang signifikan (>20%) yang dapat mempengaruhi performa model klasifikasi?

2. Seberapa besar tingkat akurasi, precision, recall, dan F1-score model dalam mengklasifikasikan emosi wajah pada dataset ini menggunakan data uji sebesar 20%, dan apakah performa model berbeda signifikan antar kelas emosi tertentu?

3. Emosi apa yang paling dominan berdasarkan jumlah kemunculan pada dataset selama periode analisis, serta bagaimana perbandingan frekuensi antar kategori emosi?

---

# 📂 Dataset

Project ini menggunakan dua dataset utama dalam format CSV.

---

## 1. emotion_distribution.csv

Dataset ini berisi distribusi jumlah data pada masing-masing kategori emosi.

| Emotion  | Total |
| -------- | ----- |
| Happy    | 18253 |
| Sad      | 12353 |
| Angry    | 9985  |
| Fear     | 9709  |
| Surprise | 8109  |

---

## 2. model_performance.csv

Dataset ini berisi hasil evaluasi performa model machine learning.

| Emotion  | Precision | Recall | F1-Score |
| -------- | --------- | ------ | -------- |
| Angry    | 0.8540    | 0.8357 | 0.8448   |
| Fear     | 0.8534    | 0.8270 | 0.8400   |
| Happy    | 0.9058    | 0.8989 | 0.9023   |
| Sad      | 0.8339    | 0.8507 | 0.8422   |
| Surprise | 0.8487    | 0.9004 | 0.8738   |

---

# 🛠️ Data Wrangling

## 1. Gathering Data

Data dikumpulkan dari hasil analisis dataset facial emotion recognition dan evaluasi model machine learning.

Dataset kemudian disimpan dalam format CSV agar mudah digunakan pada proses analisis dan visualisasi dashboard.

File dataset:

- `emotion_distribution.csv`
- `model_performance.csv`

---

## 2. Assessing Data

Tahap assessing data dilakukan untuk:

- Mengecek struktur dataset
- Mengecek missing values
- Mengecek duplicate data
- Mengecek tipe data
- Mengecek konsistensi nama kolom

Contoh proses assessing:

```python
emotion_data.info()

emotion_data.isnull().sum()

emotion_data.duplicated().sum()
```

---

## 3. Cleaning Data

Tahap cleaning dilakukan dengan:

- Rename nama kolom
- Menyesuaikan struktur dataset
- Membuat kolom persentase distribusi emosi

Contoh cleaning:

```python
emotion_data.rename(
    columns={"Total": "Count"},
    inplace=True
)

emotion_data["Percentage"] = (
    emotion_data["Count"]
    / emotion_data["Count"].sum()
) * 100
```

---

# 📖 Data Dictionary

## Emotion Distribution Dataset

| Kolom      | Deskripsi                   |
| ---------- | --------------------------- |
| Emotion    | Kategori emosi              |
| Count      | Jumlah data gambar          |
| Percentage | Persentase distribusi emosi |

---

## Model Performance Dataset

| Kolom     | Deskripsi                                  |
| --------- | ------------------------------------------ |
| Precision | Tingkat ketepatan model                    |
| Recall    | Kemampuan model menemukan kelas yang benar |
| F1-Score  | Rata-rata harmonik precision dan recall    |

---

# 📊 Exploratory Data Analysis (EDA)

Tahap EDA dilakukan untuk memahami pola distribusi emosi dan mengevaluasi performa model machine learning.

Visualisasi yang digunakan:

- Bar Chart
- Pie Chart
- Trend Analysis
- Radar Chart
- Gauge Chart

---

# 📈 Insight Analysis

## 1. Distribusi Emosi

Berdasarkan hasil visualisasi data, kategori Happy menjadi emosi dengan jumlah data paling dominan dibandingkan kategori lainnya.

Sementara itu kategori Surprise memiliki jumlah data paling sedikit.

Perbedaan distribusi antar kelas menunjukkan adanya ketidakseimbangan distribusi data pada dataset.

---

## 2. Ketidakseimbangan Kelas (Class Imbalance)

Berdasarkan hasil analisis distribusi dataset, terdapat perbedaan proporsi antar kelas emosi yang cukup signifikan.

Kategori Happy memiliki jumlah data tertinggi, sedangkan Surprise memiliki jumlah paling rendah. Selisih distribusi antar kelas melebihi 20%, sehingga dataset dapat dikategorikan mengalami class imbalance.

Kondisi ini berpotensi menyebabkan model machine learning lebih bias terhadap kelas dominan.

---

## 3. Evaluasi Performa Model

Berdasarkan hasil evaluasi model:

- Kelas Happy memiliki performa terbaik dengan nilai F1-Score tertinggi sebesar 0.9023.
- Kelas Fear memiliki performa lebih rendah dibanding kelas lainnya.
- Perbedaan nilai precision, recall, dan F1-score antar kelas menunjukkan bahwa performa model belum sepenuhnya merata pada seluruh kategori emosi.

---

# 🖥️ Dashboard Features

Dashboard memiliki beberapa fitur utama:

- 📊 Overview Dashboard
- 🎭 Emotion Exploration
- 📈 Interactive Insight
- 🤖 Model Performance Analysis
- 💼 Business Recommendation

---

# 🎨 Dashboard Design

Dashboard menggunakan konsep:

- Modern dark mode UI
- Glassmorphism design
- Responsive layout
- Interactive Plotly visualization
- Sidebar navigation
- Interactive tabs

---

# 🚀 Cara Menjalankan Project

## 1. Clone Repository

```bash
git clone https://github.com/username/repository-name.git
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Jalankan Streamlit

```bash
streamlit run app.py
```

---

# 📦 Requirements

Isi file `requirements.txt`:

```txt
streamlit
pandas
numpy
plotly
```

---

# 📁 Struktur Project

```txt
capstone_project/
│
├── app.py
├── emotion_distribution.csv
├── model_performance.csv
├── requirements.txt
├── README.md
└── notebook.ipynb
```

---

# 🌐 Deployment

Dashboard di-deploy menggunakan Streamlit Community Cloud.

:contentReference[oaicite:0]{index=0}

---

# 🎯 Conclusion

Berdasarkan hasil analisis:

1. Dataset facial emotion recognition menunjukkan adanya ketidakseimbangan distribusi kelas (class imbalance) dengan selisih proporsi antar kelas lebih dari 20%.

2. Emosi Happy menjadi kategori paling dominan berdasarkan jumlah kemunculan pada dataset.

3. Model machine learning menunjukkan performa terbaik pada kelas Happy dengan nilai F1-Score tertinggi sebesar 0.9023.

4. Performa model berbeda pada beberapa kategori emosi tertentu sehingga balancing dataset dan augmentasi data direkomendasikan untuk meningkatkan generalisasi model.

5. Dashboard interaktif membantu pengguna memahami insight data secara lebih mudah, visual, dan modern.

---

# 👨‍💻 Author

Capstone Project — MIRAGE
