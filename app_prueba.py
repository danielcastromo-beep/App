import streamlit as st

# --------------------
# Datos de ejemplo
# --------------------

ponencias = {
    "Sala 1 - Sismología": [
        {"hora": "09:00 - 09:30", "titulo": "Análisis de ondas P en condiciones de ruido", "ponente": "Dra. Ana López"},
        {"hora": "09:30 - 10:00", "titulo": "Localización probabilística de eventos", "ponente": "Dr. Jorge Castro"},
        {"hora": "10:00 - 10:30", "titulo": "Tomografía sísmica 3D", "ponente": "Dr. Martín Pérez"},
    ],
    "Sala 2 - Ingeniería": [
        {"hora": "09:00 - 09:40", "titulo": "Resiliencia estructural ante sismos", "ponente": "Ing. Laura Rodríguez"},
        {"hora": "09:40 - 10:20", "titulo": "Modelos de caída de tensión", "ponente": "Ing. Carlos Silva"},
    ],
    "Sala 3 - Inteligencia Artificial": [
        {"hora": "09:00 - 09:30", "titulo": "Detección automática de eventos con redes neuronales", "ponente": "Mtro. Luis Morales"},
        {"hora": "09:30 - 10:00", "titulo": "Clasificación de señales sísmicas", "ponente": "Dra. Cecilia Gómez"},
    ]
}

# --------------------
# Interfaz
# --------------------

st.title("🧠 Programa de Ponencias del Congreso")
st.subheader("Consulta horarios y ponentes por sala")

# Menú desplegable
aula = st.selectbox("Selecciona un aula", list(ponencias.keys()))

st.write(f"### 📍 {aula}")

# Mostrar ponencias
for p in ponencias[aula]:
    st.write(
        f"**{p['hora']}** — *{p['titulo']}*  \n"
        f"👤 {p['ponente']}"
    )
    st.markdown("---")

st.info("Ejemplo didáctico — puedes modificar horarios, salas y ponentes.")
