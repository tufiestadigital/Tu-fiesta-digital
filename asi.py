import streamlit as st
import pandas as pd
import os

# Configuración general
st.set_page_config(page_title="Confirmación de Asistencia", page_icon="🎀", layout="centered")

# Colores
TEMA_COLOR = "#ff66b2"
FONDO_COLOR = "#0d0d0d"

# Estilos visuales
st.markdown(f"""
<style>
[data-testid="stAppViewContainer"] {{
    background-color: {FONDO_COLOR};
}}
h1, h2, h3, label, p, div, span {{
    color: #fff0f6 !important;
    font-family: 'Poppins', sans-serif;
}}
.stButton>button {{
    background-color: {TEMA_COLOR};
    color: white !important;
    border: none;
    font-weight: bold;
    border-radius: 8px;
    padding: 0.6em 1.2em;
}}
.stButton>button:hover {{
    background-color: #ff3385;
    transform: scale(1.05);
}}
.stTextInput>div>div>input {{
    background-color: #1a1a1a !important;
    color: #fff !important;
    border: 2px solid #ff66b2 !important;
    border-radius: 8px;
}}
</style>
""", unsafe_allow_html=True)

# INVITACIÓN
st.title("💌 Tu invitación digital:")
st.markdown(f"""
<div style='background-color:#1a1a1a; padding:40px; border-radius:15px; border:3px solid {TEMA_COLOR}; text-align:center;'>
    <h2 style='color:{TEMA_COLOR}; font-size:28px;'>✨ ¡Estás invitado a los 15 años de Joseline! ✨</h2>
    <p style='font-size:18px; color:white;'>Te esperamos el <strong>15/11/2025</strong> a las <strong>19:00</strong></p>
    <p style='font-size:18px; color:#ffb3d9;'>📍 Salón Las Rosas, Calle Falsa 123</p>
    <p style='font-size:18px; color:#ddd; font-style:italic;'>Una noche mágica para celebrar junto a ti 💫</p>
    <hr style='margin:20px 0;'>
    <p style='font-size:16px; color:#bbb;'>Confirma tu asistencia 🎉</p>
</div>
""", unsafe_allow_html=True)

# CONFIRMACIÓN DE ASISTENCIA
st.markdown("## 📅 Confirmar asistencia")
nombre = st.text_input("Nombre y Apellido")
asistira = st.radio("¿Asistirás al evento?", ["Sí", "No", "Tal vez"])

# Archivo CSV
archivo = "confirmaciones.csv"

# Crear CSV con columnas correctas si no existe o está vacío
if not os.path.exists(archivo) or os.stat(archivo).st_size == 0:
    df = pd.DataFrame(columns=["Nombre", "Asistencia"])
    df.to_csv(archivo, index=False, encoding="utf-8")
else:
    df = pd.read_csv(archivo)
    # Asegurarse de que tenga las columnas correctas
    for col in ["Nombre", "Asistencia"]:
        if col not in df.columns:
            df[col] = ""

# Botón de envío
if st.button("Enviar confirmación"):
    nombre_limpio = nombre.strip().title()
    if nombre_limpio == "":
        st.warning("⚠️ Por favor, ingresa tu nombre y apellido antes de confirmar.")
    elif nombre_limpio in df["Nombre"].values:
        st.error("❌ Ya has confirmado tu asistencia. No puedes hacerlo dos veces.")
    else:
        nueva_fila = pd.DataFrame([[nombre_limpio, asistira]], columns=["Nombre", "Asistencia"])
        df = pd.concat([df, nueva_fila], ignore_index=True)
        df.to_csv(archivo, index=False, encoding="utf-8")
        st.success("✅ ¡Gracias por confirmar tu asistencia!")

# LISTA DE CONFIRMACIONES
st.markdown("---")
st.subheader("📋 Lista de confirmaciones registradas")
st.dataframe(df, use_container_width=True)
