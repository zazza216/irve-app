import streamlit as st

st.set_page_config(page_title="Expert IRVE Pro", layout="wide")
st.title("⚡ IRVE Technical Toolbox")

# Sidebar Menu
option = st.sidebar.selectbox("Outils Disponibles :", 
    ["Section & Intensité", "Courant Admissible (Abaque)", "Chute de Tension", "Temps de Charge"])

if option == "Section & Intensité":
    st.header("📏 Calcul de l'Intensité (A)")
    p = st.number_input("Puissance de la Borne (kW)", value=22.0)
    # Formule Triphasé: I = P / (U * sqrt(3) * cosphi)
    i = (p * 1000) / (400 * 1.732 * 0.9)
    st.metric("Intensité calculée (A)", f"{i:.1f} A")
    st.info("Calcul basé sur une tension de 400V (Triphasé) avec cos φ = 0.9")

elif option == "Courant Admissible (Abaque)":
    st.header("🔌 Capacité de transport du câble")
    st.write("Déterminez l'intensité max selon la norme NF C 15-100 (Cuivre)")
    
    section = st.selectbox("Section du câble (mm²)", [2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120])
    pose = st.radio("Mode de pose :", ["En saillie / Chemin de câble", "Enterré (sous fourreau)"])

    # Données simplifiées NF C 15-100
    abaque = {
        2.5: {"air": 24, "sol": 32},
        4: {"air": 32, "sol": 42},
        6: {"air": 41, "sol": 54},
        10: {"air": 57, "sol": 75},
        16: {"air": 76, "sol": 100},
        25: {"air": 101, "sol": 127},
        35: {"air": 125, "sol": 158},
        50: {"air": 151, "sol": 192},
        70: {"air": 192, "sol": 246},
        95: {"air": 232, "sol": 298},
        120: {"air": 269, "sol": 346}
    }
    
    if section in abaque:
        limit = abaque[section]["air"] if pose == "En saillie / Chemin de câble" else abaque[section]["sol"]
        st.success(f"Le câble de {section} mm² supporte max : {limit} Ampères")
        st.warning("⚠️ Attention : Appliquez les facteurs de correction (K) selon la température et le groupement.")

elif option == "Chute de Tension":
    st.header("📉 Calcul de la Chute de Tension (ΔU)")
    l = st.number_input("Longueur du câble (m)", value=30.0)
    s = st.number_input("Section choisie (mm²)", value=10.0)
    i_load = st.number_input("Intensité de service (A)", value=32.0)
    
    # Delta U = (1.732 * rho * L * I * cosphi) / S
    delta_u = (1.732 * 0.017 * l * i_load * 0.9) / s
    drop_pct = (delta_u / 400) * 100
    
    st.metric("Chute de tension (%)", f"{drop_pct:.2f} %")
    if drop_pct > 3:
        st.error("❌ Erreur : Chute > 3% (Non conforme pour les bornes de recharge)")
    else:
        st.success("✅ Conforme : La chute de tension est inférieure à 3%")

elif option == "Temps de Charge":
    st.header("⏳ Estimation temps de recharge")
    batt = st.number_input("Capacité Batterie (kWh)", value=75)
    p_charge = st.number_input("Puissance réelle délivrée (kW)", value=150)
    # Simulation 10% -> 80% (Charge rapide DC)
    time = (batt * 0.7) / p_charge
    st.info(f"Temps estimé (10% à 80%) : {int(time*60)} minutes")
