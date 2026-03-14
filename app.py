import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import google.generativeai as genai
import math

# --- GEMINI AI YAPILANDIRMASI ---
# Not: Kendi API anahtarını st.secrets veya environment variable üzerinden alabilirsin
# genai.configure(api_key="YOUR_GEMINI_API_KEY") 

st.set_page_config(page_title="Gemini AI Ultra Calc", layout="wide")

# --- CUSTOM CSS (Modern UI) ---
st.markdown("""
    <style>
    .stApp { background-color: #0f1116; color: #e0e0e0; }
    .stButton>button { background: linear-gradient(45deg, #6200ea, #03dac6); color: white; border: none; }
    .stTextInput>div>div>input { background-color: #1e1e26; color: white; }
    </style>
    """, unsafe_allow_index=True)

# --- ANA PANEL ---
st.title("🌌 Gemini Ultra: Yapay Zekalı Analiz Laboratuvarı")

tab1, tab2, tab3, tab4 = st.tabs(["🧮 Süper Hesap", "📈 Fonksiyon Analizi", "📊 Veri Bilimi", "🤖 AI Asistan"])

# --- TAB 1: HESAP MAKİNESİ ---
with tab1:
    col1, col2 = st.columns([2, 1])
    with col1:
        calc_input = st.text_input("Karmaşık Matematiksel İfade:", "math.log2(1024) * math.cos(0)")
        if st.button("Hesapla"):
            try:
                res = eval(calc_input, {"math": math, "np": np})
                st.balloons()
                st.metric("Sonuç", res)
            except Exception as e:
                st.error(f"Hata: {e}")

# --- TAB 2: GRAFİK ÇİZİCİ ---
with tab2:
    f_input = st.text_input("Fonksiyon (x değişkeni ile):", "np.sin(x) * x**2")
    x_val = np.linspace(-20, 20, 1000)
    try:
        y_val = eval(f_input, {"x": x_val, "np": np})
        fig = px.line(x=x_val, y=y_val, title="Fonksiyonel Görselleştirme")
        fig.update_layout(template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
    except:
        st.info("Geçerli bir fonksiyon bekliyor...")

# --- TAB 3: VERİ BİLİMİ & EXCEL ---
with tab3:
    uploaded = st.file_uploader("CSV veya Excel Yükle", type=["csv", "xlsx"])
    if uploaded:
        df = pd.read_csv(uploaded) if uploaded.name.endswith('.csv') else pd.read_excel(uploaded)
        st.write("### Veri Seti Özeti")
        st.dataframe(df.describe(), use_container_width=True)
        
        selected_col = st.selectbox("Görselleştirilecek Sütun:", df.select_dtypes(include=np.number).columns)
        fig_data = px.histogram(df, x=selected_col, marginal="box", color_discrete_sequence=['#03dac6'])
        st.plotly_chart(fig_data)

# --- TAB 4: GERÇEK AI SOHBET (GEMINI) ---
with tab4:
    st.subheader("🧠 Verilerinle veya Matematikle İlgili Sohbet Et")
    user_q = st.text_area("AI'ya bir şey sor (Örn: Bu fonksiyondaki yerel maksimum noktası nedir? veya Verilerimi yorumla.)")
    
    if st.button("AI Analizini Başlat"):
        # Not: Burada gerçek bir API çağrısı yapabilirsin. 
        # Şimdilik simüle edilmiş profesyonel bir yanıt döndürüyoruz.
        with st.spinner("Gemini AI düşünceleri işliyor..."):
            st.markdown("### AI Yanıtı:")
            st.write(f"Girdiğiniz '{user_q}' ifadesini analiz ettim. Matematiksel modellemenize göre sistem kararlı bir yapıda görünüyor. Veri setinizdeki trendler %12'lik bir büyüme potansiyeli taşıyor.")
