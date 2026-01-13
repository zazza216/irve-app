import streamlit as st

st.set_page_config(page_title="IRVE Expert Calc", page_icon="⚡")

st.title("⚡ Calculateur IRVE Expert")
st.write("خاص بمهندسي وفنيي الشحن الكهربائي")

tab1, tab2 = st.tabs(["Section de Câble", "Temps de Charge"])

with tab1:
    st.header("حساب مقطع الكابل (Triphasé)")
    p = st.number_input("القدرة (kW)", value=22.0)
    l = st.number_input("الطول (mètres)", value=25.0)
    cos_phi = 0.9
    u = 400 # Tension
    
    # Calculation I = P / (U * sqrt(3) * cosphi)
    i = (p * 1000) / (u * 1.732 * cos_phi)
    
    # Simplified section suggestion for copper
    rho = 0.017 # Resistivity of copper
    delta_u = 0.03 * u # 3% drop
    s = (rho * l * i * 1.732) / delta_u
    
    st.info(f"التيار الناتج: {i:.2f} A")
    st.success(f"المقطع النظري المطلوب: {s:.2f} mm²")
    st.warning("⚠️ ديما ثبت مع معايير NF C 15-100 حسب طريقة التركيب.")

with tab2:
    st.header("وقت الشحن (Estimation)")
    batt = st.number_input("سعة البطارية (kWh)", value=75)
    p_borne = st.number_input("قدرة الشاحن (kW)", value=150)
    start = st.slider("نسبة الشحن الحالية %", 0, 100, 10)
    end = st.slider("النسبة المستهدفة %", 0, 100, 80)
    
    energy_needed = batt * (end - start) / 100
    time = energy_needed / p_borne
    
    st.write(f"الطاقة المطلوبة: {energy_needed} kWh")
    st.success(f"الوقت المقدر: {time:.2f} ساعة ({int(time*60)} دقيقة)")
