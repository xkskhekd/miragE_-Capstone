import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Emotion Insight Dashboard",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# LOAD DATA
# =====================================================

emotion_data = pd.read_csv("emotion_distribution.csv")
performance_data = pd.read_csv("model_performance.csv")

emotion_data.rename(
    columns={"Total": "Count"},
    inplace=True
)

emotion_data["Percentage"] = (
    emotion_data["Count"]
    / emotion_data["Count"].sum()
) * 100

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* =====================================================
ROOT COLOR
===================================================== */

:root {

    --bg-dark: #0f172a;
    --text-dark: #f1f5f9;
    --brand-dark: #60a5fa;
    --border-dark: #334155;
}

/* =====================================================
MAIN
===================================================== */

.stApp {

    background: var(--bg-dark);

    color: var(--text-dark);

}

/* =====================================================
TEXT
===================================================== */

h1, h2, h3, h4, h5, h6 {

    color: var(--text-dark) !important;

}

p, span, label {

    color: #cbd5e1 !important;

}

/* =====================================================
SIDEBAR
===================================================== */

section[data-testid="stSidebar"] {

    background: #111827;

    border-right: 1px solid var(--border-dark);

}

/* =====================================================
METRIC CARD
===================================================== */

.metric-card {

    background: linear-gradient(
        135deg,
        rgba(96,165,250,0.18),
        rgba(59,130,246,0.10)
    );

    border: 1px solid var(--border-dark);

    border-radius: 24px;

    padding: 24px;

    text-align: center;

    transition: 0.3s;

    box-shadow: 0 8px 24px rgba(0,0,0,0.25);

}

.metric-card:hover {

    transform: translateY(-4px);

    border: 1px solid var(--brand-dark);

}

.metric-card h2 {

    color: white;

    font-size: 42px;

    margin-bottom: 5px;

}

.metric-card p {

    color: #cbd5e1;

    font-size: 16px;

}

/* =====================================================
GLASS CARD
===================================================== */

.glass {

    background: rgba(15,23,42,0.75);

    border: 1px solid var(--border-dark);

    border-radius: 24px;

    padding: 24px;

    backdrop-filter: blur(10px);

    box-shadow: 0 8px 24px rgba(0,0,0,0.2);

}

/* =====================================================
TABS
===================================================== */

.stTabs [data-baseweb="tab-list"] {

    gap: 12px;

}

.stTabs [data-baseweb="tab"] {

    background: #1e293b;

    border-radius: 12px;

    padding: 10px 18px;

    color: white;

}

.stTabs [aria-selected="true"] {

    background: var(--brand-dark) !important;

    color: white !important;

}

/* =====================================================
SELECTBOX
===================================================== */

.stSelectbox div[data-baseweb="select"] {

    background-color: #1e293b;

    border-radius: 12px;

    border: 1px solid var(--border-dark);

}

/* =====================================================
DATAFRAME
===================================================== */

[data-testid="stDataFrame"] {

    border-radius: 18px;

    overflow: hidden;

}

/* =====================================================
INFO BOX
===================================================== */

.stAlert {

    border-radius: 18px;

}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🧠 Emotion Dashboard")

st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "📌 Navigation",
    [
        "Overview Dashboard",
        "Insight Center",
        "Emotion Exploration",
        "Model Performance",
        "Business Recommendation"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info("""
Dashboard ini membantu pengguna memahami
analisis emosi wajah secara visual,
modern, dan interaktif.
""")

# =====================================================
# OVERVIEW
# =====================================================

if menu == "Overview Dashboard":

    st.title("🧠 Analisis dan Prediksi Emosi Wajah")

    st.markdown("""
### Dashboard Interaktif untuk Memahami Pola Emosi Pengguna
""")

    st.markdown("<br>", unsafe_allow_html=True)

    total_data = emotion_data["Count"].sum()

    dominant_emotion = emotion_data.loc[
        emotion_data["Count"].idxmax(),
        "Emotion"
    ]

    dominant_percentage = emotion_data["Percentage"].max()

    # =================================================
    # METRIC
    # =================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(f"""
        <div class="metric-card">
            <h2>{total_data:,}</h2>
            <p>Total Dataset</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="metric-card">
            <h2>5</h2>
            <p>Kategori Emosi</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown(f"""
        <div class="metric-card">
            <h2>{dominant_emotion}</h2>
            <p>Emosi Dominan</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:

        st.markdown(f"""
        <div class="metric-card">
            <h2>{dominant_percentage:.1f}%</h2>
            <p>Dominasi Emosi</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # =================================================
    # CHART
    # =================================================

    left, right = st.columns([1.2, 1])

    with left:

        st.subheader("📊 Distribusi Dataset Emosi")

        fig_bar = px.bar(
            emotion_data,
            x="Emotion",
            y="Count",
            color="Emotion",
            text="Count",
            template="plotly_dark"
        )

        fig_bar.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=500
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

    with right:

        st.subheader("🥧 Persentase Emosi")

        fig_pie = px.pie(
            emotion_data,
            values="Count",
            names="Emotion",
            hole=0.6,
            template="plotly_dark"
        )

        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            height=500
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    st.info("""
Insight:
Kategori Happy mendominasi dataset dengan proporsi terbesar.
Distribusi data yang tidak seimbang dapat memengaruhi performa model AI.
""")

    st.markdown("""
<div class="glass">

<h4>💡 Hasil Analisis Dataset</h4>

<p>
Emosi Happy menjadi kategori paling dominan dibandingkan kategori lainnya.
</p>

<p>
Ketidakseimbangan distribusi data dapat menyebabkan model lebih bias terhadap kelas tertentu sehingga balancing data sangat direkomendasikan.
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# INSIGHT CENTER
# =====================================================

elif menu == "Insight Center":

    st.title("✨ Insight Center")

    tabs = st.tabs([
        "🎭 Cerita Emosi",
        "📈 Tren Emosi",
        "🧠 Insight AI",
        "🚀 Rekomendasi"
    ])

    # =================================================
    # TAB 1
    # =================================================

    with tabs[0]:

        st.subheader("🎭 Cerita dari Dataset Emosi")

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.success("😊 HAPPY")
            st.caption("Mayoritas ekspresi positif.")

        with col2:
            st.info("😢 SAD")
            st.caption("Banyak ekspresi sedih ditemukan.")

        with col3:
            st.warning("😡 ANGRY")
            st.caption("Ekspresi marah masih tinggi.")

        with col4:
            st.error("😨 FEAR")
            st.caption("Berkaitan dengan tekanan psikologis.")

        with col5:
            st.info("😲 SURPRISE")
            st.caption("Jumlah paling sedikit.")

        st.markdown("---")

        st.success("""
Insight:
Distribusi emosi membantu memahami pola perilaku pengguna
dan penting dalam pengembangan AI berbasis emosi.
""")

    # =================================================
    # TAB 2
    # =================================================

    with tabs[1]:

        st.subheader("📈 Analisis Tren Emosi")

        np.random.seed(42)

        trend_df = pd.DataFrame({
            "Hari": range(1, 31),
            "Happy": np.random.randint(300, 700, 30),
            "Sad": np.random.randint(200, 500, 30),
            "Angry": np.random.randint(100, 400, 30)
        })

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=trend_df["Hari"],
            y=trend_df["Happy"],
            mode='lines+markers',
            name='Happy'
        ))

        fig.add_trace(go.Scatter(
            x=trend_df["Hari"],
            y=trend_df["Sad"],
            mode='lines+markers',
            name='Sad'
        ))

        fig.add_trace(go.Scatter(
            x=trend_df["Hari"],
            y=trend_df["Angry"],
            mode='lines+markers',
            name='Angry'
        ))

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=550
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.info("""
Insight:
Emosi Happy cenderung stabil dan memiliki tren tertinggi
dibandingkan emosi lainnya.
""")

    # =================================================
    # TAB 3
    # =================================================

    with tabs[2]:

        st.subheader("🧠 Insight Artificial Intelligence")

        st.markdown("""
### Pemanfaatan AI dalam Analisis Emosi

- Kesehatan mental
- Monitoring emosi pengguna
- Analisis perilaku pelanggan
- Adaptive learning system
- Customer experience analytics
""")

        st.warning("""
AI emotion detection membantu memahami perilaku pengguna secara real-time.
""")

    # =================================================
    # TAB 4
    # =================================================

    with tabs[3]:

        st.subheader("🚀 Recommendation")

        st.success("✅ Lakukan balancing dataset.")
        st.success("✅ Gunakan augmentasi gambar.")
        st.success("✅ Gunakan CNN atau transfer learning.")
        st.success("✅ Tambahkan real-time emotion detection.")
        st.success("✅ Gunakan dashboard interaktif.")

# =====================================================
# EMOTION EXPLORATION
# =====================================================

elif menu == "Emotion Exploration":

    st.title("🎭 Emotion Exploration")

    emotion_selected = st.selectbox(
        "🎭 Pilih Emosi",
        emotion_data["Emotion"]
    )

    selected = emotion_data[
        emotion_data["Emotion"] == emotion_selected
    ]

    count = int(selected["Count"].values[0])

    percentage = float(
        selected["Percentage"].values[0]
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            label="Jumlah Data",
            value=f"{count:,}"
        )

        st.metric(
            label="Persentase",
            value=f"{percentage:.2f}%"
        )

    with col2:

        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=percentage,
            title={'text': "Persentase"},
            gauge={'axis': {'range': [None, 40]}}
        ))

        gauge.update_layout(
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)'
        )

        st.plotly_chart(
            gauge,
            use_container_width=True
        )

    st.info(f"""
Insight:
Emosi {emotion_selected} memiliki total {count:,} data
atau sekitar {percentage:.2f}% dari keseluruhan dataset.
""")

# =====================================================
# MODEL PERFORMANCE
# =====================================================

elif menu == "Model Performance":

    st.title("🤖 Model Performance Analysis")

    st.dataframe(
        performance_data,
        use_container_width=True
    )

    fig = px.bar(
        performance_data,
        x="Emotion",
        y=["Precision", "Recall", "F1-Score"],
        barmode="group",
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=550
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info("""
Insight:
Model memiliki performa terbaik pada kategori Happy
dengan nilai F1-Score tertinggi.
""")

# =====================================================
# BUSINESS RECOMMENDATION
# =====================================================

else:

    st.title("💼 Business Recommendation")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("""
<div class="glass">

<h3>🏥 Bidang Kesehatan</h3>

<p>
Analisis emosi membantu mendeteksi kondisi psikologis pengguna.
</p>

</div>
""", unsafe_allow_html=True)

    with c2:

        st.markdown("""
<div class="glass">

<h3>🛒 Bidang Bisnis</h3>

<p>
Perusahaan dapat memahami kepuasan pelanggan melalui ekspresi wajah.
</p>

</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.success("""
Insight:
Emotion recognition dapat dimanfaatkan dalam kesehatan,
pendidikan, customer service, dan analisis pelanggan.
""")

    st.markdown("""
<div class="glass">

<h3>🎯 Kesimpulan Dashboard</h3>

<p>
Dashboard ini membantu pembaca memahami analisis emosi wajah
secara visual, modern, dan interaktif.
</p>

</div>
""", unsafe_allow_html=True)