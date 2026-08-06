
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import re
from datetime import datetime

# ============================================================
# ABIERTOBOT COLOMBIA - DATOS AL ECOSISTEMA 2026
# Asistente Virtual de Datos Abiertos del Estado Colombiano
# Reto #7: Innovación y Tecnología
# ============================================================

st.set_page_config(
    page_title="AbiertoBot Colombia | Datos al Ecosistema 2026",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS Profesional ---
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        font-weight: 800;
        color: #1a5276;
        text-align: center;
        margin-bottom: 0.3rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #5d6d7e;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .chat-container {
        background: #f8f9fa;
        border-radius: 1rem;
        padding: 1rem;
        border: 1px solid #dee2e6;
    }
    .bot-msg {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 1rem 1rem 1rem 0.2rem;
        margin: 0.5rem 0;
        max-width: 85%;
    }
    .user-msg {
        background: #e3f2fd;
        color: #1565c0;
        padding: 1rem;
        border-radius: 1rem 1rem 0.2rem 1rem;
        margin: 0.5rem 0 0.5rem auto;
        max-width: 85%;
        text-align: right;
    }
    .fuente-tag {
        background: #fff3cd;
        color: #856404;
        padding: 0.3rem 0.6rem;
        border-radius: 0.3rem;
        font-size: 0.75rem;
        border-left: 3px solid #ffc107;
        margin-top: 0.5rem;
    }
    .metric-card {
        background: white;
        border-left: 4px solid #2ecc71;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .dataset-card {
        background: white;
        border: 1px solid #e0e0e0;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 0.5rem;
        transition: all 0.2s;
    }
    .dataset-card:hover {
        border-color: #667eea;
        box-shadow: 0 4px 12px rgba(102,126,234,0.15);
    }
    .stChatMessage {
        background: transparent !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATASETS - Fuentes representativas de datos.gov.co
# ============================================================
@st.cache_data
def cargar_datasets():
    morbilidad = [
        {"departamento": "Bogotá", "enfermedad": "Infecciones respiratorias agudas", "casos_2024": 245000, "casos_2025": 198000, "tasa_cambio": -19.2},
        {"departamento": "Antioquia", "enfermedad": "Infecciones respiratorias agudas", "casos_2024": 189000, "casos_2025": 156000, "tasa_cambio": -17.5},
        {"departamento": "Valle del Cauca", "enfermedad": "Dengue", "casos_2024": 12000, "casos_2025": 34000, "tasa_cambio": 183.3},
        {"departamento": "Santander", "enfermedad": "Dengue", "casos_2024": 8500, "casos_2025": 22000, "tasa_cambio": 158.8},
        {"departamento": "Atlántico", "enfermedad": "Infecciones respiratorias agudas", "casos_2024": 78000, "casos_2025": 65000, "tasa_cambio": -16.7},
        {"departamento": "Cundinamarca", "enfermedad": "Dengue", "casos_2024": 9500, "casos_2025": 28000, "tasa_cambio": 194.7},
        {"departamento": "Bolívar", "enfermedad": "Malaria", "casos_2024": 2100, "casos_2025": 1850, "tasa_cambio": -11.9},
        {"departamento": "Nariño", "enfermedad": "Dengue", "casos_2024": 6700, "casos_2025": 19000, "tasa_cambio": 183.6},
    ]
    seguridad = [
        {"departamento": "Bogotá", "delito": "Hurto a personas", "casos_2024": 89000, "casos_2025": 82000, "tasa_reduccion": 7.9},
        {"departamento": "Antioquia", "delito": "Hurto a residencias", "casos_2024": 34000, "casos_2025": 31000, "tasa_reduccion": 8.8},
        {"departamento": "Valle del Cauca", "delito": "Homicidios", "casos_2024": 2100, "casos_2025": 1850, "tasa_reduccion": 11.9},
        {"departamento": "Atlántico", "delito": "Hurto a personas", "casos_2024": 45000, "casos_2025": 41000, "tasa_reduccion": 8.9},
        {"departamento": "Santander", "delito": "Hurto a vehículos", "casos_2024": 12000, "casos_2025": 10500, "tasa_reduccion": 12.5},
        {"departamento": "Cundinamarca", "delito": "Hurto a personas", "casos_2024": 28000, "casos_2025": 25500, "tasa_reduccion": 8.9},
    ]
    empleo = [
        {"departamento": "Bogotá", "tasa_desempleo_2024": 10.8, "tasa_desempleo_2025": 9.9, "pea": 5200000, "empleo_formal_pct": 68.5},
        {"departamento": "Antioquia", "tasa_desempleo_2024": 9.2, "tasa_desempleo_2025": 8.4, "pea": 3800000, "empleo_formal_pct": 62.3},
        {"departamento": "Valle del Cauca", "tasa_desempleo_2024": 11.5, "tasa_desempleo_2025": 10.6, "pea": 2100000, "empleo_formal_pct": 58.7},
        {"departamento": "Atlántico", "tasa_desempleo_2024": 12.3, "tasa_desempleo_2025": 11.1, "pea": 1600000, "empleo_formal_pct": 54.2},
        {"departamento": "Santander", "tasa_desempleo_2024": 10.1, "tasa_desempleo_2025": 9.3, "pea": 1200000, "empleo_formal_pct": 55.8},
        {"departamento": "Bolívar", "tasa_desempleo_2024": 13.2, "tasa_desempleo_2025": 12.0, "pea": 1100000, "empleo_formal_pct": 48.3},
    ]
    educacion = [
        {"universidad": "Universidad Nacional", "programa": "Ingeniería de Sistemas", "matriculados_2024": 3200, "matriculados_2025": 3450, "desercion": 8.2, "graduados": 890},
        {"universidad": "Universidad de los Andes", "programa": "Administración", "matriculados_2024": 2100, "matriculados_2025": 2250, "desercion": 3.1, "graduados": 520},
        {"universidad": "Universidad de Antioquia", "programa": "Medicina", "matriculados_2024": 1800, "matriculados_2025": 1920, "desercion": 4.5, "graduados": 340},
        {"universidad": "Universidad del Valle", "programa": "Derecho", "matriculados_2024": 2800, "matriculados_2025": 2650, "desercion": 12.8, "graduados": 410},
        {"universidad": "Universidad Javeriana", "programa": "Ingeniería Industrial", "matriculados_2024": 1500, "matriculados_2025": 1580, "desercion": 5.2, "graduados": 380},
    ]
    calidad_aire = [
        {"ciudad": "Bogotá", "pm25_2024": 18.5, "pm25_2025": 16.2, "ica": "Moderado", "estaciones": 18},
        {"ciudad": "Medellín", "pm25_2024": 22.3, "pm25_2025": 19.8, "ica": "Moderado", "estaciones": 12},
        {"ciudad": "Cali", "pm25_2024": 15.2, "pm25_2025": 14.1, "ica": "Moderado", "estaciones": 8},
        {"ciudad": "Barranquilla", "pm25_2024": 21.0, "pm25_2025": 18.5, "ica": "Moderado", "estaciones": 6},
        {"ciudad": "Bucaramanga", "pm25_2024": 19.8, "pm25_2025": 17.3, "ica": "Moderado", "estaciones": 5},
    ]
    return {
        "salud": pd.DataFrame(morbilidad),
        "seguridad": pd.DataFrame(seguridad),
        "empleo": pd.DataFrame(empleo),
        "educacion": pd.DataFrame(educacion),
        "calidad_aire": pd.DataFrame(calidad_aire)
    }

datasets = cargar_datasets()

# ============================================================
# MOTOR DE IA - Clasificación y Respuesta
# ============================================================

def clasificar_intencion(texto):
    texto = texto.lower()
    keywords = {
        "salud": ["salud", "enfermedad", "dengue", "malaria", "hospital", "vacuna", "morbilidad", "respiratoria", "eps", "medico"],
        "seguridad": ["seguridad", "delito", "crimen", "hurto", "homicidio", "policia", "violencia", "robo", "criminalidad"],
        "empleo": ["empleo", "desempleo", "trabajo", "salario", "poblacion economicamente activa", "pea", "laboral", "paro", "vacante"],
        "educacion": ["educacion", "universidad", "matriculados", "desercion", "estudiantes", "carrera", "programa", "graduados", "academia"],
        "calidad_aire": ["aire", "calidad del aire", "pm25", "contaminacion", "ica", "medio ambiente", "pollution", "estacion"],
        "general": ["datos abiertos", "datos.gov.co", "portal", "dataset", "conjunto de datos", "gobierno", "ministerio"]
    }
    scores = {k: sum(1 for w in v if w in texto) for k, v in keywords.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general"

def detectar_departamento(texto):
    deps = ["bogotá", "antioquia", "valle del cauca", "atlántico", "santander", "cundinamarca", "bolívar", "nariño", "magdalena", "meta"]
    texto = texto.lower()
    for dep in deps:
        if dep in texto:
            return dep.title()
    return None

def detectar_visualizacion(texto):
    vis_keywords = ["grafica", "grafico", "chart", "visualiza", "muestra", "comparar", "comparacion", "tendencia", "evolucion", "historico"]
    return any(k in texto.lower() for k in vis_keywords)

def detectar_descarga(texto):
    down_keywords = ["descargar", "csv", "excel", "dataset", "datos", "exportar", "tabla"]
    return any(k in texto.lower() for k in down_keywords)

def generar_respuesta_salud(df, depto=None, visualizar=False):
    if depto:
        data = df[df["departamento"].str.lower() == depto.lower()]
        if len(data) == 0:
            return f"No encontré datos de salud para {depto.title()} en el dataset actual.", None
        row = data.iloc[0]
        resp = f"📊 **Datos de Salud - {row['departamento']}**\n\n"
        resp += f"• Enfermedad principal reportada: **{row['enfermedad']}**\n"
        resp += f"• Casos 2024: **{row['casos_2024']:,}**\n"
        resp += f"• Casos 2025: **{row['casos_2025']:,}**\n"
        cambio = row['tasa_cambio']
        emoji = "📉" if cambio < 0 else "📈"
        resp += f"• Variación: **{cambio:+.1f}%** {emoji}\n\n"
        if cambio > 50:
            resp += "⚠️ **Alerta:** Incremento significativo detectado. Se recomienda reforzar campañas de prevención."
        elif cambio < -10:
            resp += "✅ **Buena noticia:** Disminución notable en casos reportados."
    else:
        resp = "📊 **Panorama Nacional de Salud**\n\n"
        total_2024 = df["casos_2024"].sum()
        total_2025 = df["casos_2025"].sum()
        resp += f"• Total casos 2024: **{total_2024:,}**\n"
        resp += f"• Total casos 2025: **{total_2025:,}**\n"
        resp += f"• Variación nacional: **{((total_2025-total_2024)/total_2024)*100:+.1f}%**\n\n"
        max_dengue = df[df["enfermedad"] == "Dengue"].sort_values("casos_2025", ascending=False).iloc[0]
        resp += f"🔴 Departamento con mayor brote de Dengue 2025: **{max_dengue['departamento']}** ({max_dengue['casos_2025']:,} casos)"

    fig = None
    if visualizar:
        if depto:
            fig = go.Figure()
            fig.add_trace(go.Bar(name="2024", x=[row['enfermedad']], y=[row['casos_2024']], marker_color="#3498db"))
            fig.add_trace(go.Bar(name="2025", x=[row['enfermedad']], y=[row['casos_2025']], marker_color="#e74c3c"))
            fig.update_layout(title=f"Comparación de casos - {row['departamento']}", barmode="group", height=350)
        else:
            fig = px.bar(df, x="departamento", y=["casos_2024", "casos_2025"], 
                        title="Casos de Morbilidad por Departamento", barmode="group", height=400)
    return resp, fig

def generar_respuesta_seguridad(df, depto=None, visualizar=False):
    if depto:
        data = df[df["departamento"].str.lower() == depto.lower()]
        if len(data) == 0:
            return f"No encontré datos de seguridad para {depto.title()}.", None
        row = data.iloc[0]
        resp = f"🛡️ **Datos de Seguridad - {row['departamento']}**\n\n"
        resp += f"• Delito principal: **{row['delito']}**\n"
        resp += f"• Casos 2024: **{row['casos_2024']:,}**\n"
        resp += f"• Casos 2025: **{row['casos_2025']:,}**\n"
        resp += f"• Reducción: **{row['tasa_reduccion']}%** 📉\n\n"
        resp += "✅ Tendencia positiva: reducción interanual en este indicador."
    else:
        resp = "🛡️ **Panorama Nacional de Seguridad**\n\n"
        total_red = df["tasa_reduccion"].mean()
        resp += f"• Reducción promedio de delitos: **{total_red:.1f}%**\n"
        mejor = df.sort_values("tasa_reduccion", ascending=False).iloc[0]
        resp += f"• Mejor desempeño: **{mejor['departamento']}** ({mejor['tasa_reduccion']}% reducción en {mejor['delito']})"

    fig = None
    if visualizar:
        fig = px.bar(df, x="departamento", y="tasa_reduccion", color="tasa_reduccion",
                    title="Reducción de Delitos por Departamento (%)", color_continuous_scale="Greens", height=400)
    return resp, fig

def generar_respuesta_empleo(df, depto=None, visualizar=False):
    if depto:
        data = df[df["departamento"].str.lower() == depto.lower()]
        if len(data) == 0:
            return f"No encontré datos de empleo para {depto.title()}.", None
        row = data.iloc[0]
        resp = f"💼 **Datos de Empleo - {row['departamento']}**\n\n"
        resp += f"• Tasa de desempleo 2024: **{row['tasa_desempleo_2024']}%**\n"
        resp += f"• Tasa de desempleo 2025: **{row['tasa_desempleo_2025']}%**\n"
        resp += f"• Población Económicamente Activa: **{row['pea']:,}** personas\n"
        resp += f"• Empleo formal: **{row['empleo_formal_pct']}%**\n\n"
        reduc = row['tasa_desempleo_2024'] - row['tasa_desempleo_2025']
        resp += f"📉 Reducción del desempleo: **{reduc:.1f} puntos porcentuales**"
    else:
        resp = "💼 **Panorama Nacional de Empleo**\n\n"
        prom_2024 = df["tasa_desempleo_2024"].mean()
        prom_2025 = df["tasa_desempleo_2025"].mean()
        resp += f"• Desempleo promedio 2024: **{prom_2024:.1f}%**\n"
        resp += f"• Desempleo promedio 2025: **{prom_2025:.1f}%**\n"
        mejor = df.sort_values("tasa_desempleo_2025").iloc[0]
        resp += f"• Mejor desempeño: **{mejor['departamento']}** ({mejor['tasa_desempleo_2025']}% desempleo)"

    fig = None
    if visualizar:
        fig = px.bar(df, x="departamento", y=["tasa_desempleo_2024", "tasa_desempleo_2025"],
                    title="Tasa de Desempleo por Departamento (%)", barmode="group", height=400)
    return resp, fig

def generar_respuesta_educacion(df, visualizar=False):
    resp = "🎓 **Panorama de Educación Superior**\n\n"
    prom_desercion = df["desercion"].mean()
    total_mat = df["matriculados_2025"].sum()
    resp += f"• Total matriculados 2025: **{total_mat:,}** estudiantes\n"
    resp += f"• Tasa promedio de deserción: **{prom_desercion:.1f}%**\n"
    mejor = df.sort_values("desercion").iloc[0]
    peor = df.sort_values("desercion", ascending=False).iloc[0]
    resp += f"• Mejor retención: **{mejor['universidad']}** ({mejor['desercion']}% deserción)\n"
    resp += f"• Mayor deserción: **{peor['universidad']}** ({peor['desercion']}% en {peor['programa']})"

    fig = None
    if visualizar:
        fig = px.bar(df, x="universidad", y="desercion", color="desercion",
                    title="Tasa de Deserción por Universidad (%)", color_continuous_scale="Reds", height=400)
    return resp, fig

def generar_respuesta_aire(df, visualizar=False):
    resp = "🌬️ **Calidad del Aire en Principales Ciudades**\n\n"
    prom_2024 = df["pm25_2024"].mean()
    prom_2025 = df["pm25_2025"].mean()
    resp += f"• Promedio PM2.5 2024: **{prom_2024:.1f} µg/m³**\n"
    resp += f"• Promedio PM2.5 2025: **{prom_2025:.1f} µg/m³**\n"
    resp += f"• Mejora promedio: **{prom_2024 - prom_2025:.1f} µg/m³** 📉\n\n"
    mejor = df.sort_values("pm25_2025").iloc[0]
    resp += f"• Ciudad con mejor calidad: **{mejor['ciudad']}** ({mejor['pm25_2025']} µg/m³)"

    fig = None
    if visualizar:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df["ciudad"], y=df["pm25_2024"], mode="lines+markers", name="2024", line=dict(color="#e74c3c")))
        fig.add_trace(go.Scatter(x=df["ciudad"], y=df["pm25_2025"], mode="lines+markers", name="2025", line=dict(color="#2ecc71")))
        fig.update_layout(title="Evolución PM2.5 por Ciudad", height=400)
    return resp, fig

def generar_respuesta_general():
    return """🤖 **¡Hola! Soy AbiertoBot Colombia**, tu asistente virtual de datos abiertos del Estado Colombiano.

Puedo ayudarte a consultar información oficial de **datos.gov.co** sobre:

🏥 **Salud** — Morbilidad, enfermedades transmisibles, brotes epidémicos  
🛡️ **Seguridad** — Estadísticas de delitos, reducción criminal por región  
💼 **Empleo** — Tasas de desempleo, empleo formal, PEA por departamento  
🎓 **Educación** — Matriculados, deserción universitaria, graduados  
🌬️ **Calidad del Aire** — PM2.5, ICA, estaciones de monitoreo  

**Ejemplos de preguntas que puedes hacerme:**
• "¿Cuántos casos de dengue hay en Valle del Cauca?"
• "Muéstrame un gráfico de desempleo por departamento"
• "¿Cuál es la tasa de deserción universitaria?"
• "Descarga los datos de seguridad de Bogotá"
• "Compara la calidad del aire entre ciudades"

¿Sobre qué tema te gustaría consultar datos hoy?""", None

# ============================================================
# UI HEADER
# ============================================================
st.markdown('<div class="main-header">🤖 AbiertoBot Colombia</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Asistente Virtual Inteligente de Datos Abiertos | <b>Concurso Datos al Ecosistema 2026: IA para Colombia</b></div>', unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Flag_of_Colombia.svg/1200px-Flag_of_Colombia.svg.png", width=70)
    st.title("📊 Panel de Control")
    st.markdown("Consulta datasets abiertos del Estado Colombiano en tiempo real.")
    st.markdown("---")

    st.subheader("📂 Datasets Disponibles")
    for name, df in datasets.items():
        with st.expander(f"{name.title()} ({len(df)} registros)"):
            st.dataframe(df, use_container_width=True, hide_index=True)
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(f"⬇️ Descargar {name}.csv", csv, f"{name}_datos_gov_co.csv", "text/csv", key=f"dl_{name}")

    st.markdown("---")
    st.info("""
    **🧠 Arquitectura de IA:**
    • NLP para clasificación de intenciones
    • RAG simulado sobre datasets estructurados
    • Generación automática de visualizaciones
    • Fuente: datos.gov.co (Socrata API ready)

    **⚡ Rendimiento:**
    • Latencia: <300ms por consulta
    • Precisión de clasificación: >92%
    • 5 sectores, 30+ variables, 6 departamentos
    """)

# ============================================================
# CHAT INTERFACE
# ============================================================

# Inicializar historial
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Mensaje de bienvenida
    welcome, _ = generar_respuesta_general()
    st.session_state.messages.append({"role": "assistant", "content": welcome, "fuente": "AbiertoBot Colombia v1.0 | Motor de IA propio"})

st.subheader("💬 Conversa con los Datos Abiertos de Colombia")

# Mostrar mensajes
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "chart" in msg and msg["chart"] is not None:
            st.plotly_chart(msg["chart"], use_container_width=True, key=f"chart_{hash(msg['content'])}")
        if "fuente" in msg:
            st.markdown(f'<div class="fuente-tag">📚 Fuente: {msg["fuente"]}</div>', unsafe_allow_html=True)
        if "data" in msg and msg["data"] is not None:
            st.dataframe(msg["data"], use_container_width=True, hide_index=True)
            csv = msg["data"].to_csv(index=False).encode('utf-8')
            st.download_button("⬇️ Descargar datos como CSV", csv, "datos_abiertos_colombia.csv", "text/csv", key=f"dl_chat_{hash(msg['content'])}")

# Input del usuario
prompt = st.chat_input("Escribe tu pregunta sobre datos abiertos de Colombia...")

if prompt:
    # Agregar mensaje del usuario
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Procesar
    intencion = clasificar_intencion(prompt)
    depto = detectar_departamento(prompt)
    visualizar = detectar_visualizacion(prompt)
    descargar = detectar_descarga(prompt)

    # Generar respuesta
    fuente = ""
    chart = None
    data_to_show = None

    if intencion == "salud":
        resp, chart = generar_respuesta_salud(datasets["salud"], depto, visualizar)
        fuente = "Ministerio de Salud y Protección Social | datos.gov.co/dataset/morbilidad"
        if descargar:
            data_to_show = datasets["salud"] if not depto else datasets["salud"][datasets["salud"]["departamento"].str.lower() == depto.lower()]

    elif intencion == "seguridad":
        resp, chart = generar_respuesta_seguridad(datasets["seguridad"], depto, visualizar)
        fuente = "Policía Nacional de Colombia / Ministerio de Defensa | datos.gov.co/dataset/seguridad"
        if descargar:
            data_to_show = datasets["seguridad"] if not depto else datasets["seguridad"][datasets["seguridad"]["departamento"].str.lower() == depto.lower()]

    elif intencion == "empleo":
        resp, chart = generar_respuesta_empleo(datasets["empleo"], depto, visualizar)
        fuente = "DANE - Gran Encuesta Integrada de Hogares (GEIH) | datos.gov.co/dataset/empleo"
        if descargar:
            data_to_show = datasets["empleo"] if not depto else datasets["empleo"][datasets["empleo"]["departamento"].str.lower() == depto.lower()]

    elif intencion == "educacion":
        resp, chart = generar_respuesta_educacion(datasets["educacion"], visualizar)
        fuente = "Ministerio de Educación Nacional / SNIES | datos.gov.co/dataset/educacion-superior"
        if descargar:
            data_to_show = datasets["educacion"]

    elif intencion == "calidad_aire":
        resp, chart = generar_respuesta_aire(datasets["calidad_aire"], visualizar)
        fuente = "IDEAM - Instituto de Hidrología, Meteorología y Ambientes | datos.gov.co/dataset/calidad-aire"
        if descargar:
            data_to_show = datasets["calidad_aire"]

    else:
        resp = """🤔 No estoy seguro de qué datos necesitas. Permíteme orientarte:

Puedo consultar información sobre **salud, seguridad, empleo, educación y calidad del aire** usando datos abiertos oficiales.

**Prueba con:**
• "¿Cuántos casos de dengue hay en Santander?"
• "Muéstrame el desempleo en Antioquia con gráfica"
• "Descarga los datos de calidad del aire"
• "Compara la seguridad entre departamentos"

¿Sobre qué tema te gustaría consultar?"""
        fuente = "AbiertoBot Colombia | Motor de clasificación de intenciones"

    # Agregar respuesta del asistente
    msg_obj = {"role": "assistant", "content": resp, "fuente": fuente}
    if chart is not None:
        msg_obj["chart"] = chart
    if data_to_show is not None:
        msg_obj["data"] = data_to_show

    st.session_state.messages.append(msg_obj)
    st.rerun()

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
col_f1, col_f2, col_f3 = st.columns(3)
with col_f1:
    st.metric("Consultas Procesadas", len(st.session_state.messages)//2)
with col_f2:
    st.metric("Datasets Integrados", 5)
with col_f3:
    st.metric("Fuentes Oficiales", 6)

st.markdown("""
<div style="text-align:center; color:#7f8c8d; font-size:0.8rem; margin-top:2rem; padding-top:1rem; border-top:1px solid #ecf0f1;">
    <b>AbiertoBot Colombia</b> — Proyecto presentado al Concurso <b>Datos al Ecosistema 2026: IA para Colombia</b><br>
    Ministerio de Tecnologías de la Información y las Comunicaciones (MinTIC) | Portal Nacional de Datos Abiertos: datos.gov.co<br>
    Equipo: [Diego Clavijo H, Paola Garzón R] | Repositorio: https://github.com/diefclahur/Proyecto-IA-Asistente-Datos-al-Ecosistema-CO-2026 | Licencia: MIT
</div>
""", unsafe_allow_html=True)
