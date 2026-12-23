import streamlit as st  # Web uygulaması oluştur
import pandas as pd  # Verileri düzenle
import pickle  # Eğitilmiş modeli yükle
import base64  # Arka plan görselini kodla
from pathlib import Path  # Dosya yolunu kontrol et

# Sayfa ayarları
st.set_page_config(
    page_title="Water Quality Classification",
    page_icon="💧",
    layout="wide"
)

# Eğitilmiş modeli yükle
model = pickle.load(open("water_quality_model.pkl", "rb"))

# Arka plan görselini hazırla
background_path = Path(__file__).parent / "background.jpg"

if background_path.exists():
    image = base64.b64encode(background_path.read_bytes()).decode()
    background = f"url('data:image/jpeg;base64,{image}')"
else:
    background = "linear-gradient(135deg, #075985, #38bdf8, #99f6e4)"

# Arka plan tasarımı
st.markdown(f"""
<style>
.stApp {{
    background-image: {background};
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}
</style>
""", unsafe_allow_html=True)

# Profesyonel arayüz tasarımı
st.markdown("""
<style>

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1050px;
    padding: 30px 40px;
    margin-top: 25px;
    margin-bottom: 25px;
    background: rgba(240, 249, 255, 0.92);
    backdrop-filter: blur(15px);
    border-radius: 25px;
    border: 1px solid rgba(255,255,255,0.8);
    box-shadow: 0 15px 50px rgba(0,40,70,0.25);
}

.hero {
    background: linear-gradient(120deg, #082f49, #036985, #0d9488);
    padding: 32px 20px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(8,47,73,0.25);
}

.hero h1 {
    color: #ffffff;
    font-size: 36px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #cffafe;
    font-size: 16px;
    margin-top: 12px;
}

h2, h3 {
    color: #083344 !important;
    font-weight: 700 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #ffffff, #e0f2fe);
    border: 1px solid #bae6fd;
    border-radius: 15px;
    padding: 20px 10px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(3,105,161,0.08);
}

[data-testid="stMetricLabel"] {
    color: #164e63;
    font-size: 15px;
    justify-content: center;
}

[data-testid="stMetricValue"] {
    color: #087e9b;
    font-size: 32px;
    font-weight: 800;
}

[data-testid="stNumberInput"] {
    background: rgba(255,255,255,0.96);
    border: 1px solid #bae6fd;
    border-radius: 14px;
    padding: 16px;
    box-shadow: 0 4px 12px rgba(8,47,73,0.06);
}

[data-testid="stNumberInput"] label p {
    color: #164e63;
    font-size: 16px;
    font-weight: 700;
}

[data-testid="stNumberInput"] input {
    color: #083344;
    font-size: 18px;
    font-weight: 600;
    min-height: 46px;
}

[data-testid="stNumberInput"] button {
    background: #e0f2fe;
    color: #036985;
    min-width: 40px;
    border-radius: 6px;
}

[data-testid="stNumberInput"] button:hover {
    background: #bae6fd;
    color: #075985;
}

.stButton {
    display: flex;
    justify-content: center;
    width: 100%;
}

.stButton > button {
    width: 100%;
    min-height: 58px;
    background: linear-gradient(120deg, #036985, #0d9488);
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 18px;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(13,148,136,0.3);
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #075985, #0f766e);
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(13,148,136,0.4);
}

.stButton > button p {
    font-size: 18px;
    font-weight: 700;
}

.result-positive {
    background: linear-gradient(120deg, #dcfce7, #86efac);
    border: 2px solid #16a34a;
    color: #14532d;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    font-size: 24px;
    font-weight: 800;
    margin-top: 15px;
    box-shadow: 0 0 25px rgba(34,197,94,0.65);
    animation: greenGlow 2s infinite alternate;
}

.result-negative {
    background: linear-gradient(120deg, #fee2e2, #fca5a5);
    border: 2px solid #dc2626;
    color: #991b1b;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    font-size: 24px;
    font-weight: 800;
    margin-top: 15px;
    box-shadow: 0 0 25px rgba(239,68,68,0.65);
    animation: redGlow 2s infinite alternate;
}

@keyframes greenGlow {
    from { box-shadow: 0 0 8px #22c55e; }
    to { box-shadow: 0 0 30px #22c55e; }
}

@keyframes redGlow {
    from { box-shadow: 0 0 8px #ef4444; }
    to { box-shadow: 0 0 30px #ef4444; }
}

.footer {
    text-align: center;
    color: #475569;
    font-size: 13px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)

# Ana başlık
st.markdown("""
<div class="hero">
    <h1>💧 Water Quality Classification</h1>
    <p>Intelligent Water Potability Prediction | Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# Model performans kartları
col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", "65.55%")
col2.metric("Precision", "63.28%")
col3.metric("Recall", "61.55%")
col4.metric("F1 Score", "61.70%")

st.markdown("""
<p style="text-align:center; color:#475569; font-size:14px;">
Random Forest Classifier | Macro Average Metrics
</p>
""", unsafe_allow_html=True)

st.divider()

# Su kalitesi parametreleri
st.subheader("Water Quality Parameters")

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    ph = st.number_input("pH", 0.0, 14.0, 7.0, step=0.1)
    hardness = st.number_input("Hardness", min_value=0.0, value=196.0)
    solids = st.number_input("Solids", min_value=0.0, value=22000.0)

with col2:
    chloramines = st.number_input("Chloramines", min_value=0.0, value=7.1)
    sulfate = st.number_input("Sulfate", min_value=0.0, value=333.0)
    conductivity = st.number_input("Conductivity", min_value=0.0, value=426.0)

with col3:
    organic_carbon = st.number_input("Organic Carbon", min_value=0.0, value=14.3)
    trihalomethanes = st.number_input("Trihalomethanes", min_value=0.0, value=66.4)
    turbidity = st.number_input("Turbidity", min_value=0.0, value=4.0)

# Tahmin verilerini hazırla
input_data = pd.DataFrame({
    "ph": [ph],
    "Hardness": [hardness],
    "Solids": [solids],
    "Chloramines": [chloramines],
    "Sulfate": [sulfate],
    "Conductivity": [conductivity],
    "Organic_carbon": [organic_carbon],
    "Trihalomethanes": [trihalomethanes],
    "Turbidity": [turbidity]
})

st.write("")

# Tahmin butonunu tam ortala
left, center, right = st.columns([1, 2, 1])

with center:
    predict = st.button(
        "💧 Predict Water Quality",
        use_container_width=True
    )

# Model tahminini göster
if predict:

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.markdown("""
        <div class="result-positive">
            ✓ Predicted Class: Potable
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="result-negative">
            ⚠ Predicted Class: Not Potable
        </div>
        """, unsafe_allow_html=True)

st.divider()

# Kullanım uyarısı ve geliştirici bilgisi
st.markdown("""
<div class="footer">
    Educational purposes only. Predictions cannot replace
    professional laboratory testing or certify drinking water safety.
    <br><br>
    <strong>Developed by Önder Coşkun</strong>
    <br>
    Data Science & Machine Learning
</div>
""", unsafe_allow_html=True)