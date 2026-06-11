import streamlit as st
from PIL import Image
from streamlit_lottie import st_lottie
import requests
import datetime
import urllib3
import urllib.parse

# Desactivar advertencias de SSL inseguro en la consola
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Configuración de la página con estética premium y monocromática
st.set_page_config(page_title="Style Owners - Agenda tu Cita VIP", page_icon="💈", layout="centered")

# --- INYECCIÓN DE CSS PREMIUM ---
st.markdown("""
<style>
    /* Importar fuentes de Google Fonts (Playfair Display para elegancia, Montserrat para lectura) */
    @import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..900;1,6..96,400..900&family=Montserrat:wght@400;600;700&display=swap');

    /* Fondo principal y tamaño de texto global incrementado */
    .stApp {
        background-color: #0a0a0a !important; 
        color: #FFFFFF !important; 
    }
    
    html, body, [class*="st-"] {
        font-family: 'Montserrat', sans-serif !important;
        font-size: 1.15rem !important; 
    }

    /* Regla para evitar que Google Translate traduzca el calendario */
    .stDateInput, div[data-baseweb="calendar"] {
        translate: no !important;
    }

    /* Ocultar el texto automático "Press Enter to submit form" */
    div[data-testid="InputInstructions"] {
        display: none !important;
    }

    /* Títulos Elegantes Blancos Puro de gran tamaño */
    h1 {
        font-family: 'Bodoni Moda', serif !important;
        color: #FFFFFF !important; 
        text-align: center;
        font-size: 4.5rem !important; 
        letter-spacing: 2px;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.9);
        margin-bottom: 0px !important;
        font-weight: 700 !important;
    }
    h2 {
        font-family: 'Bodoni Moda', serif !important;
        color: #FFFFFF !important;
        font-size: 3rem !important;
        border-bottom: 1px solid #FFFFFF; 
        padding-bottom: 10px;
        font-weight: 600 !important;
    }
    h3 {
        font-family: 'Bodoni Moda', serif !important;
        color: #FFFFFF !important;
        font-size: 2.2rem !important;
        font-weight: 600 !important;
    }

    /* Estilo para los botones nativos de Streamlit en blanco y negro */
    .stButton>button {
        background-color: #000000 !important;
        border: 2px solid #FFFFFF !important; 
        color: #FFFFFF !important; 
        font-family: 'Montserrat', sans-serif !important;
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        padding: 10px 24px !important;
        border-radius: 8px !important;
        transition: all 0.3s ease 0s;
        box-shadow: 0px 4px 15px rgba(255, 255, 255, 0.1);
        width: 100%;
    }
    
    .stButton>button:hover {
        background-color: #FFFFFF !important; 
        color: #000000 !important; 
        box-shadow: 0px 6px 20px rgba(255, 255, 255, 0.4);
        transform: translateY(-2px);
    }

    /* Inputs y Selectores */
    .stTextInput>div>div>input, .stSelectbox>div>div>select, .stTextArea>div>div>textarea, .stDateInput>div>div>input {
        background-color: #111111 !important;
        color: #FFFFFF !important; 
        border: 1px solid #555 !important; 
        border-radius: 8px;
        font-size: 1.1rem !important;
        padding: 12px !important;
    }
    
    .stTextInput>div>div>input:focus, .stSelectbox>div>div>select:focus, .stDateInput>div>div>input:focus {
        border-color: #FFFFFF !important;
        box-shadow: 0 0 8px rgba(255, 255, 255, 0.5) !important;
    }
    
    hr {
        border-top: 1px solid rgba(255, 255, 255, 0.3) !important;
        margin: 2em 0;
    }
    
    /* Contenedor especial para el Ticket VIP Fijo */
    .ticket-container {
        border: 2px solid #FFFFFF;
        background-color: #111111;
        border-radius: 10px;
        padding: 20px;
        margin-top: 20px;
        box-shadow: 0px 5px 20px rgba(255, 255, 255, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# Función segura para cargar animaciones Lottie
def load_lottieurl(url: str):
    try:
        r = requests.get(url, verify=False, timeout=5)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None

# Cargar animación estable
lottie_barber = load_lottieurl("https://lottie.host/9891c337-f0bc-4389-9a74-d4b31da64a93/78YvY4mH2L.json")

# --- CARGAR LOGOS DE LA BARBERÍA ---
try:
    img_banner_logo = Image.open("2.jpg")
except FileNotFoundError:
    img_banner_logo = Image.new('RGB', (1200, 400), color = '#111111')

try:
    img_monogram = Image.open("1.png")
except FileNotFoundError:
    img_monogram = None

try:
    img_monogram2 = Image.open("1.png")
except FileNotFoundError:
    img_monogram2 = None

# --- INTERFAZ DE USUARIO ---

st.image(img_banner_logo, use_container_width=True)
st.markdown("<h1>Style Owners</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #aaa; font-size: 1.2rem; margin-top:-10px;'>📍 Av. Daniel León Borja y Brasil &nbsp;|&nbsp; 📱 WhatsApp: 0997779066</p>", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

col_h1, col_h2 = st.columns(2)
with col_h1:
    st.markdown("### Horarios de Atención VIP")
    st.markdown("**Lunes a Sábado:**\n\n09:00 - 13:00  \n14:00 - 19:00")
    st.markdown("**Domingos:**\n\n09:00 - 13:00 *(Cerrado después de las 13:00)*")
with col_h2:
    st.markdown("### Nuestro Equipo Elite")
    
    if img_monogram:
        # Mejora de calidad de imagen (eliminado el .resize y usando width)
        st.image(img_monogram, width=120)
        
    st.markdown("- **Cristian** *(Barbería & Estilo)*")
    st.markdown("- **Francisco** *(Cortes & Barba)*")
    st.markdown("- **Kevin** *(Cortes Clásicos & Urbanos)*")
    st.markdown("- **Vero** *(Experta en Tintes & Rizado)*")

st.markdown("<hr>", unsafe_allow_html=True)

servicios_dict = {
    "ESSENTIAL CUT ($7)": "Incluye asesoría personalizada, corte de cabello, masajes, mascarilla de puntos negros o cejas (opcional).",
    "GOLDEN CUT ($10)": "Incluye asesoría personalizada, corte de cabello, masajes, mascarilla de puntos negros o cejas (opcional) + lavado de cabello premium.",
    "CUT VIP ($13)": "Incluye asesoría personalizada, corte de cabello, masajes, mascarilla de puntos negros o cejas (opcional) + arreglo de barba con vaporizador de ozono.",
    "LUXURY CUT ($15)": "Incluye asesoría personalizada, corte de cabello, masajes, mascarilla de puntos negros o cejas (opcional) + limpieza con vapor de ozono, exfoliación, hidratación de piel, lavado de cabello y bebida de cortesía.",
    "FULL SERVICE ELITE ($23)": "Incluye asesoría personalizada, corte de cabello, masajes, mascarilla de puntos negros o cejas (opcional) + limpieza con vapor de ozono, exfoliación, hidratación de piel, lavado de cabello, hidratación de manos, eliminación de piel muerta, limpieza de cutículas y pigmentación de uñas (mate o brilloso).",
    "MEN SPA ($8)": "Incluye hidratación de manos, masajes relajantes, eliminación de piel muerta, exfoliación, limpieza profunda de cutículas y pigmentación de uñas (mate o brilloso).",
    "Tinte / Colorimetría Especializada (Vero)": "Servicio de color personalizado exclusivo de nuestra especialista Vero.",
    "Rizado / Permanente (Vero)": "Estructura y rizado químico profesional exclusivo de nuestra especialista Vero."
}

# --- LISTAS DE HORARIOS ESTRICTAS EN BLOQUES DE 1 HORA (Formato 24h) ---
horarios_lun_sab = [
    "09:00 - 10:00",
    "10:00 - 11:00",
    "11:00 - 12:00",
    "12:00 - 13:00",
    "14:00 - 15:00",
    "15:00 - 16:00",
    "16:00 - 17:00",
    "17:00 - 18:00",
    "18:00 - 19:00"
]

horarios_dom = [
    "09:00 - 10:00",
    "10:00 - 11:00",
    "11:00 - 12:00",
    "12:00 - 13:00"
]

col_form, col_anim = st.columns([5, 3])

with col_anim:
    if lottie_barber:
        st_lottie(lottie_barber, height=280, key="barber_anim")
    else:
        st.write("💈")
    
    st.info(" **Nota VIP:** Recuerda que las especialidades de Tintes y Rizados están a cargo exclusivamente de **Vero**.")

with col_form:
    st.markdown("<h2>Reserva tu Turno</h2>", unsafe_allow_html=True)
    
    fecha = st.date_input("🗓️ Selecciona el Día", min_value=datetime.date.today())
    
    dia_semana_num = fecha.weekday()
    lista_horas_disponibles = horarios_dom if dia_semana_num == 6 else horarios_lun_sab
    
    with st.form(key="style_owners_form", clear_on_submit=False):
        nombre = st.text_input("Tu Nombre Completo *")
        telefono = st.text_input("Número de WhatsApp *", placeholder="Ej: 0997779066")
        
        profesional = st.selectbox(
            "¿Con quién deseas atenderte? *",
            ["Cualquier profesional disponible", "Cristian", "Francisco", "Kevin", "Vero (Tintes / Rizados)"]
        )
        
        servicio_seleccionado = st.selectbox(
            "Selecciona tu Servicio *",
            list(servicios_dict.keys())
        )
        
        st.caption(f"<span style='color:#FFFFFF; font-size:1.1rem; font-weight:bold;'>Incluye:</span> <span style='font-size:1.1rem;'>{servicios_dict[servicio_seleccionado]}</span>", unsafe_allow_html=True)
        
        hora_seleccionada = st.selectbox("🕒 Selecciona el Bloque de Hora *", lista_horas_disponibles)
        
        notas = st.text_area("¿Algún requerimiento o detalle adicional?")
        
        submit_button = st.form_submit_button(label="CONFIRMAR RESERVA")

# --- LÓGICA DE PROCESAMIENTO ---
if submit_button:
    if not nombre or not telefono:
        st.error("⚠️ Por favor, ingresa tu Nombre y número de WhatsApp para procesar la reserva.")
    else:
        st.success(f"¡Reserva procesada con éxito, {nombre}! Solo falta confirmar.")
        
        dias_semana_es = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
        meses_es = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
        
        nombre_dia = dias_semana_es[fecha.weekday()]
        nombre_mes = meses_es[fecha.month - 1]
        
        fecha_str = f"{nombre_dia}, {fecha.day} de {nombre_mes} de {fecha.year}"
        notas_limpias = notas.strip() if notas.strip() else "Ninguna"
        
        # --- TICKET VIP DIRECTO Y FIJO (Sin expander) ---
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # Contenedor del Ticket usando Streamlit Nativo
        with st.container():
            st.markdown("<h2 style='text-align: center; border:none;'> TICKET VIP - STYLE OWNERS </h2>", unsafe_allow_html=True)
            
            col_t1, col_t2 = st.columns([1,2])
            with col_t1:
                if img_monogram2:
                    # Mejora de calidad de imagen (eliminado el .resize y usando width)
                    st.image(img_monogram2, width=240)
            with col_t2:
                st.markdown(f"**Servicio:** {servicio_seleccionado}")
                st.markdown(f"**Servicio a cargo:** {profesional}")
                st.markdown(f"**Fecha:** {fecha_str}")
                st.markdown(f"**Bloque:** {hora_seleccionada}")
                st.markdown(f"**WhatsApp:** {telefono}")
                st.markdown(f"**Nota:** {notas_limpias}")
            
        st.markdown("<hr>", unsafe_allow_html=True)
            
        texto_whatsapp = (
            f" *TICKET VIP - STYLE OWNERS* \n\n"
            f"¡Hola! Deseo confirmar un turno VIP:\n"
            f"*Cliente:* {nombre}\n"
            f"*Celular:* {telefono}\n"
            f"*Servicio:* {servicio_seleccionado}\n"
            f"*Servicio a cargo:* {profesional}\n"
            f"*Fecha:* {fecha_str}\n"
            f"*Hora:* {hora_seleccionada}\n"
            f"*Nota:* {notas_limpias}"
        )
            
        texto_url = urllib.parse.quote(texto_whatsapp)
        enlace_wa = f"https://wa.me/593997779066?text={texto_url}"
            
        st.markdown("<h3 style='text-align:center;'> ¡Último paso requerido!</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; font-size:1.2rem;'>Para asegurar tu cupo VIP, haz clic en el siguiente botón para enviarnos tu ticket por WhatsApp.</p>", unsafe_allow_html=True)
            
        st.markdown(f'''
            <a href="{enlace_wa}" target="_blank" style="text-decoration:none;">
                <div style="text-align:center; background-color: #FFFFFF; color:#000000; padding:18px; border-radius:8px; font-weight:900; font-size:1.4rem; margin-top:15px; box-shadow: 0px 5px 15px rgba(255, 255, 255, 0.4); transition: transform 0.2s;">
                    <span style="font-size:1.6rem;"></span> ENVIAR TICKET VIP POR WHATSAPP
                </div>
            </a>
        ''', unsafe_allow_html=True)