import streamlit as st
import streamlit.components.v1 as components

# 1. CONFIGURACIÓN DEL VIEWPORT Y PANTALLA COMPLETA
st.set_page_config(
    page_title="Sistema Metabólico A1C Pro",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. INYECCIÓN DE CSS PARA ELIMINAR SCROLLS Y ENCADENAR DISEÑO PRESTIGIOSO (DARK MODE)
st.markdown("""
<style>
    /* Ocultar barra superior y pie de página de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Configuración de pantalla completa sin márgenes muertos */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 1.5rem !important;
        padding-left: 2.5rem !important;
        padding-right: 2.5rem !important;
        max-width: 100% !important;
        height: 100vh !important;
    }
    
    /* Fondo oscuro unificado slate-950 */
    body, .stApp {
        background-color: #020617 !important;
        color: #f1f5f9 !important;
    }
    
    /* Estilización de tarjetas médicas */
    .medical-card {
        background: rgba(15, 23, 42, 0.7);
        border: 1px solid rgba(51, 65, 85, 0.4);
        border-radius: 1rem;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
    }
    .medical-glow-green {
        border-color: rgba(16, 185, 129, 0.3);
        box-shadow: 0 0 25px rgba(16, 185, 129, 0.1);
    }
    .medical-glow-blue {
        border-color: rgba(59, 130, 246, 0.3);
        box-shadow: 0 0 25px rgba(59, 130, 246, 0.1);
    }
    
    /* Botones personalizados estilo SaaS */
    div.stButton > button {
        background-color: #059669 !important;
        color: #ffffff !important;
        border-radius: 0.75rem !important;
        border: none !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        width: 100%;
        box-shadow: 0 4px 15px rgba(5, 150, 105, 0.2);
    }
    div.stButton > button:hover {
        background-color: #10b981 !important;
        transform: scale(1.02);
        box-shadow: 0 4px 20px rgba(16, 185, 129, 0.4);
    }
    
    /* Ocultar scrollbars horizontales no deseados */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #020617;
    }
    ::-webkit-scrollbar-thumb {
        background: #1e293b;
        border-radius: 9999px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #334155;
    }
</style>
""", unsafe_allow_html=True)

# 3. BASE DE DATOS DE ALIMENTOS DEL MÉTODO DEL PLATO
foods = [
    {"name": "🥦 Brócoli", "category": "veg", "glycemic": "low", "fiber": 3.0},
    {"name": "🥬 Espinaca", "category": "veg", "glycemic": "low", "fiber": 2.2},
    {"name": "🐟 Salmón", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🍗 Pollo", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🍚 Arroz Integral", "category": "carb", "glycemic": "medium", "fiber": 1.8},
    {"name": "🍠 Batata / Camote", "category": "carb", "glycemic": "medium", "fiber": 3.0},
    {"name": "🥑 Aguacate", "category": "veg", "glycemic": "low", "fiber": 6.7},
    {"name": "🍪 Galleta de Azúcar", "category": "carb", "glycemic": "high", "fiber": 0.5}
]

# 4. INICIALIZACIÓN DEL ESTADO DE LA SESIÓN (Navegación síncrona)
if "current_slide" not in st.session_state:
    st.session_state.current_slide = 0

# Lista de diapositivas estructurada de un vistazo
slides = [
    "1. Portada e Impacto Clínico",
    "2. La Ciencia Detrás del A1C",
    "3. Pilar 1: El Método del Plato",
    "4. Pilar 2: Orden Alimenticio",
    "5. Pilar 3: Sincronización GLUT4",
    "6. Pilar 3 (Anexo): El Hack del Sóleo",
    "7. Pilar 4: Dilución y Bloqueo Ácido",
    "8. Pilar 5: Control del Cortisol",
    "9. Estrategia de Decisión: 6 Sombreros",
    "10. Simulador Predictivo de A1C",
    "11. Plan de Acción de 12 Semanas",
    "12. Conclusión y Activación"
]

# Funciones de cambio de diapositiva
def go_next():
    if st.session_state.current_slide < len(slides) - 1:
        st.session_state.current_slide += 1

def go_prev():
    if st.session_state.current_slide > 0:
        st.session_state.current_slide -= 1

# 5. PANEL DE NAVEGACIÓN LATERAL (Sidebar refinado con Progreso)
st.sidebar.markdown(
    "<div style='text-align:center; padding: 10px 0;'><span style='color:#10b981; font-weight:900; font-size:1.6rem; letter-spacing:1px;'>A1C PRO</span><br><span style='color:#64748b; font-size:0.85rem;'>SISTEMA METABÓLICO AVANZADO</span></div>", 
    unsafe_allow_html=True
)

selected_slide_name = st.sidebar.radio(
    "Navegación del Informe:",
    slides,
    index=st.session_state.current_slide,
    key="nav_radio_state"
)

# Sincronizar el estado del radio con el botón externo
st.session_state.current_slide = slides.index(selected_slide_name)

# Barra de progreso visual en el Sidebar
progress_percent = int((st.session_state.current_slide / (len(slides) - 1)) * 100)
st.sidebar.markdown(f"""
<div style='margin-top:20px; padding:15px; background: rgba(30,41,59,0.5); border-radius:12px; border:1px solid #334155;'>
    <div style='display:flex; justify-content:space-between; font-size:0.85rem; font-weight:700; color:#94a3b8; margin-bottom:5px;'>
        <span>Progreso Guía</span>
        <span style='color:#10b981;'>{progress_percent}%</span>
    </div>
    <div style='width:100%; bg-color:#0f172a; border-radius:10px; height:8px; background:#020617; overflow:hidden;'>
        <div style='width:{progress_percent}%; background:#10b981; height:100%; border-radius:10px;'></div>
    </div>
</div>
""", unsafe_allow_html=True)

# 6. RENDERIZADO DEL CUERPO DE LA DIAPOSITIVA (Widescreen sin Scrolls)
slide_idx = st.session_state.current_slide

# --- DIAPOSITIVA 1: PORTADA Y MEDIDOR INTERACTIVO ---
if slide_idx == 0:
    st.markdown("<span style='color:#10b981; font-weight:900; font-size:0.95rem; tracking-wider; background: rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.2); padding:4px 10px; border-radius:6px;'>ENFOQUE CLÍNICO NO FARMACOLÓGICO</span>", unsafe_allow_html=True)
    st.markdown("<h1 style='font-size:3.2rem; font-weight:900; margin-top:10px; margin-bottom:5px;'>Métodos Naturales para Bajar y Controlar el A1C</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.3rem; color:#94a3b8; margin-bottom:30px;'>Fisiología celular aplicada y optimización metabólica de los últimos 90 días</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([7, 5])
    with col1:
        st.markdown(f"""
        <div class="medical-card" style="height: 100%;">
            <h3 style="font-size: 1.8rem; font-weight: 800; color: #ffffff; margin-bottom: 15px;">La Ventana de Medición Celular</h3>
            <p style="font-size:1.15rem; color:#cbd5e1; leading-relaxed; margin-bottom: 20px;">
                La hemoglobina glucosilada (A1C) representa el porcentaje de glóbulos rojos que han sido recubiertos de azúcar en sangre de forma no enzimática. Al durar estas células aproximadamente 120 días, la prueba de laboratorio proporciona una auditoría objetiva y real de su salud metabólica sin posibilidad de alteración por ayunos previos.
            </p>
            <div style="display:grid; grid-template-columns: 1fr 1fr; gap:15px; margin-top:20px;">
                <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b;">
                    <span style="font-size:2.2rem; font-weight:900; color:#10b981; block;">90 Días</span>
                    <span style="font-size:0.9rem; color:#94a3b8; block;">Ventana de auditoría fisiológica completa</span>
                </div>
                <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b;">
                    <span style="font-size:2.2rem; font-weight:900; color:#3b82f6; block;">100%</span>
                    <span style="font-size:0.9rem; color:#94a3b8; block;">Estrategias no invasivas basadas en evidencia</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        # Simulador rápido de medidor de aguja
        st.markdown("<div class='medical-card medical-glow-green'>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:1.15rem; font-weight:800; text-align:center; color:#e2e8f0; margin-bottom:10px;'>Simulador Rápido: Nivel A1C e Impacto</p>", unsafe_allow_html=True)
        a1c_slider_val = st.slider("Deslice para evaluar el A1C:", 5.0, 12.0, 7.0, 0.5, key="portada_slider_val")
        
        # Calcular ángulo para aguja SVG
        percent = (a1c_slider_val - 5.0) / (12.0 - 5.0)
        angle = (percent * 180) - 90
        avg_glucose = int((28.7 * a1c_slider_val) - 46.7)
        
        # Inyección de calibre SVG dinámico
        st.markdown(f"""
        <div style="display:flex; justify-content:center; align-items:center; margin:15px 0;">
            <svg viewBox="0 0 300 160" width="80%" style="background-color: transparent;">
                <path d="M 30 140 A 110 110 0 0 1 270 140" fill="none" stroke="#ef4444" stroke-width="16" stroke-linecap="round"/>
                <path d="M 30 140 A 110 110 0 0 1 150 32" fill="none" stroke="#f59e0b" stroke-width="16"/>
                <path d="M 30 140 A 110 110 0 0 1 65 65" fill="none" stroke="#10b981" stroke-width="16" stroke-linecap="round"/>
                <circle cx="150" cy="140" r="10" fill="#f8fafc"/>
                <g transform="rotate({angle}, 150, 140)">
                    <polygon points="146,140 154,140 151,35 149,35" fill="#ffffff"/>
                </g>
                <text x="35" y="155" fill="#94a3b8" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle">5.0%</text>
                <text x="150" y="20" fill="#f59e0b" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle">Prediabetes (5.7%-6.4%)</text>
                <text x="265" y="155" fill="#94a3b8" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle">12.0%</text>
            </svg>
        </div>
        """, unsafe_allow_html=True)
        
        diag_text = ""
        if a1c_slider_val < 5.7:
            diag_text = f"Glucemia Promedio: <span style='color:#10b981; font-weight:900;'>{avg_glucose} mg/dL</span> (Saludable / Rango Normal)"
        elif a1c_slider_val >= 5.7 and a1c_slider_val < 6.5:
            diag_text = f"Glucemia Promedio: <span style='color:#f59e0b; font-weight:900;'>{avg_glucose} mg/dL</span> (Zona de Riesgo: Prediabetes)"
        else:
            diag_text = f"Glucemia Promedio: <span style='color:#ef4444; font-weight:900;'>{avg_glucose} mg/dL</span> (Alerta Crítica: Diabetes)"
            
        st.markdown(f"<div style='background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; text-align:center; font-size:1.1rem; font-weight:700;'>{diag_text}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 2: LA CIENCIA DEL A1C ---
elif slide_idx == 1:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>La Ciencia detrás de la Prueba de A1C</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>¿Por qué es la métrica dorada de la salud metabólica?</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <div style="background:rgba(16,185,129,0.15); width:50px; height:50px; border-radius:12px; display:flex; justify-content:center; align-items:center; margin-bottom:15px; color:#10b981; font-size:1.5rem;"><i class="fa-solid fa-droplet"></i></div>
            <h4 style="font-size:1.4rem; font-weight:800; color:#fff; margin-bottom:10px;">Glicación No Enzimática</h4>
            <p style="font-size:1.05rem; color:#94a3b8; leading-relaxed;">
                El azúcar circulante se adhiere espontáneamente a la hemoglobina. Es un proceso acumulativo unidireccional; cuanta más glucosa haya en el torrente sanguíneo, mayor será la tasa de glicación celular en la membrana.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <div style="background:rgba(59,130,246,0.15); width:50px; height:50px; border-radius:12px; display:flex; justify-content:center; align-items:center; margin-bottom:15px; color:#3b82f6; font-size:1.5rem;"><i class="fa-solid fa-arrows-spin"></i></div>
            <h4 style="font-size:1.4rem; font-weight:800; color:#fff; margin-bottom:10px;">Memoria Metabólica</h4>
            <p style="font-size:1.05rem; color:#94a3b8; leading-relaxed;">
                El A1C ofrece una perspectiva global de 90 a 120 días. A diferencia del pinchazo de glucosa capilar, no puede alterarse por cambios de alimentación puntuales de los dos días previos al análisis de laboratorio.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <div style="background:rgba(239,68,68,0.15); width:50px; height:50px; border-radius:12px; display:flex; justify-content:center; align-items:center; margin-bottom:15px; color:#ef4444; font-size:1.5rem;"><i class="fa-solid fa-heart-crack"></i></div>
            <h4 style="font-size:1.4rem; font-weight:800; color:#fff; margin-bottom:10px;">Riesgo Cardiovascular</h4>
            <p style="font-size:1.05rem; color:#94a3b8; leading-relaxed;">
                Cada aumento del 1% en los valores del A1C se traduce en un incremento directo de hasta un 20% en el riesgo de padecer complicaciones coronarias, microvasculares y daño renal sistémico.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:25px; padding:20px; background: rgba(16,185,129,0.06); border: 1px solid rgba(16,185,129,0.2); border-radius:1rem;">
        <span style="font-weight:900; color:#10b981; font-size:1.1rem; block;">Dato Científico de Oro:</span>
        <p style="color:#e2e8f0; font-size:1.1rem; margin-top:5px; leading-relaxed;">
            Optimizar la hemoglobina glucosilada no se reduce a mantener estable la glucemia en ayunas. El verdadero daño celular reside en los picos glucémicos posprandiales (después de comer). Reducir estos picos es la vía más rápida y efectiva para normalizar el A1C naturalmente.
        </p>
    </div>
    """, unsafe_allow_html=True)

# --- DIAPOSITIVA 3: PILAR 1: EL MÉTODO DEL PLATO ---
elif slide_idx == 2:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Pilar 1: Nutrición con Densidad Nutricional</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>El Método del Plato de Bajo Impacto Insulínico</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([5, 7])
    with col1:
        st.markdown("<div class='medical-card' style='height:100%;'>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.4rem; font-weight:800; margin-bottom:10px;'>Plato Interactivo</h4>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:1rem; color:#94a3b8; margin-bottom:15px;'>Seleccione los alimentos para componer su plato virtual:</p>", unsafe_allow_html=True)
        
        # Selector de alimentos en Streamlit
        selected_food_names = st.multiselect(
            "Alimentos seleccionados:",
            [f["name"] for f in foods],
            default=["🥦 Brócoli", "🍗 Pollo"]
        )
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-blue'>", unsafe_allow_html=True)
        
        # Clasificar alimentos y construir el plato virtual dinámico
        veg_items = []
        protein_items = []
        carb_items = []
        fiber_total = 0.0
        high_glycemic_alert = False
        
        for name in selected_food_names:
            food = next((f for f in foods if f["name"] == name), None)
            if food:
                fiber_total += food["fiber"]
                emoji_free = food["name"].split(" ")[0]
                if food["glycemic"] == "high":
                    high_glycemic_alert = True
                if food["category"] == "veg":
                    veg_items.append(emoji_free)
                elif food["category"] == "protein":
                    protein_items.append(emoji_free)
                elif food["category"] == "carb":
                    carb_items.append(emoji_free)
                    
        veg_text = " ".join(veg_items) if veg_items else "Vacío"
        prot_text = " ".join(protein_items) if protein_items else "Vacío"
        carb_text = " ".join(carb_items) if carb_items else "Vacío"
        
        # Generación dinámica del plato en SVG
        plate_svg = f"""
        <div style="display:flex; justify-content:center; align-items:center; margin:15px 0;">
            <svg viewBox="0 0 300 300" width="220" height="220">
                <circle cx="150" cy="150" r="135" fill="#0f172a" stroke="#1e293b" stroke-width="6"/>
                <circle cx="150" cy="150" r="115" fill="#020617" stroke="#334155" stroke-width="2"/>
                <path d="M 150 35 A 115 115 0 0 0 150 265 Z" fill="rgba(16, 185, 129, 0.08)" stroke="#10b981" stroke-width="1.5" stroke-dasharray="3"/>
                <text x="90" y="80" fill="#10b981" font-family="Arial" font-size="11" font-weight="900" text-anchor="middle">50% VEGETALES</text>
                <text x="90" y="145" fill="#e2e8f0" font-family="Arial" font-size="14" text-anchor="middle">{veg_text}</text>
                <path d="M 150 35 A 115 115 0 0 1 265 150 L 150 150 Z" fill="rgba(59, 130, 246, 0.08)" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="3"/>
                <text x="210" y="80" fill="#3b82f6" font-family="Arial" font-size="10" font-weight="900" text-anchor="middle">25% PROTEÍNA</text>
                <text x="210" y="115" fill="#e2e8f0" font-family="Arial" font-size="14" text-anchor="middle">{prot_text}</text>
                <path d="M 150 150 L 265 150 A 115 115 0 0 1 150 265 Z" fill="rgba(245, 158, 11, 0.08)" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3"/>
                <text x="210" y="210" fill="#f59e0b" font-family="Arial" font-size="10" font-weight="900" text-anchor="middle">25% CARB COMPLEX</text>
                <text x="210" y="175" fill="#e2e8f0" font-family="Arial" font-size="14" text-anchor="middle">{carb_text}</text>
                <circle cx="150" cy="150" r="6" fill="#334155"/>
            </svg>
        </div>
        """
        
        # Calcular el impacto en la salud
        glycemic_load = "BAJA"
        gly_color = "#10b981"
        insulin_impact = "Estable"
        ins_color = "#10b981"
        advice = "Excelente balance. La fibra vegetal reduce notablemente la respuesta insulínica."
        
        if len(selected_food_names) == 0:
            glycemic_load = "VACÍO"
            gly_color = "#64748b"
            advice = "Comience por añadir brócoli o aguacate para aportar fibra y grasas saludables."
        elif high_glycemic_alert:
            glycemic_load = "CRÍTICA / ALTA"
            gly_color = "#ef4444"
            insulin_impact = "Pico Elevado"
            ins_color = "#ef4444"
            advice = "⚠️ La presencia de carbohidratos de rápida absorción genera una respuesta de insulina severa. Modifique su elección."
        elif len(carb_items) > len(veg_items):
            glycemic_load = "MODERADA"
            gly_color = "#f59e0b"
            insulin_impact = "Moderado"
            ins_color = "#f59e0b"
            advice = "Aumente la proporción de vegetales sobre la de carbohidratos para retrasar el vaciamiento gástrico de manera óptima."
            
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            st.markdown(plate_svg, unsafe_allow_html=True)
        with col_m2:
            st.markdown(f"""
            <div style='background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; margin-top:10px;'>
                <div style='display:flex; justify-content:space-between; font-size:1rem; margin-bottom:8px;'>
                    <span style='color:#94a3b8;'>Carga Glucémica:</span>
                    <strong style='color:{gly_color};'>{glycemic_load}</strong>
                </div>
                <div style='display:flex; justify-content:space-between; font-size:1rem; margin-bottom:8px;'>
                    <span style='color:#94a3b8;'>Fibra Total:</span>
                    <strong style='color:#fff;'>{fiber_total:.1f}g</strong>
                </div>
                <div style='display:flex; justify-content:space-between; font-size:1rem;'>
                    <span style='color:#94a3b8;'>Impacto Insulínico:</span>
                    <strong style='color:{ins_color};'>{insulin_impact}</strong>
                </div>
            </div>
            <p style='font-size:0.95rem; color:#cbd5e1; margin-top:15px; leading-relaxed;'>{advice}</p>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 4: PILAR 2: EL ORDEN DE LOS ALIMENTOS ---
elif slide_idx == 3:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Pilar 2: El Orden de los Alimentos (Secuenciación)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>La secuencia altera la velocidad de absorción gástrica</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([5, 7])
    with col1:
        st.markdown("<div class='medical-card' style='height:100%;'>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.4rem; font-weight:800; margin-bottom:10px;'>Secuenciación de Comida</h4>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:1rem; color:#94a3b8; margin-bottom:15px;'>Seleccione el orden en que consumiría un plato de arroz, brócoli y pollo:</p>", unsafe_allow_html=True)
        
        sequence_choice = st.radio(
            "Secuencias disponibles:",
            ["Tradicional (Carbohidratos Primero)", "Científica (Fibra -> Proteína -> Carbohidratos)"],
            index=1,
            key="seq_choice_val"
        )
        
        st.markdown("""
        <div style='background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; margin-top:20px; font-size:0.95rem; color:#94a3b8; leading-relaxed;'>
            <strong>¿Por qué funciona?</strong> La fibra del brócoli crea una malla viscosa en el intestino delgado que enlentece la absorción de los azúcares que entran a posteriori.
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='text-align:center;'>", unsafe_allow_html=True)
        st.markdown("<h5 style='font-size:1.1rem; font-weight:800; color:#fff; margin-bottom:15px;'>Curva de Glucemia Resultante (mg/dL)</h5>", unsafe_allow_html=True)
        
        is_good = "Científica" in sequence_choice
        
        # Generar curvas dinámicas en SVG
        curve_path_bad = "M 40 160 Q 140 20, 240 60 T 400 160"
        curve_path_good = "M 40 160 Q 150 120, 240 110 T 400 160"
        active_color = "#10b981" if is_good else "#ef4444"
        active_path = curve_path_good if is_good else curve_path_bad
        
        chart_svg = f"""
        <div style="display:flex; justify-content:center; align-items:center; margin:10px 0;">
            <svg viewBox="0 0 440 200" width="100%" style="background-color: #020617; border: 1px solid #1e293b; border-radius: 1rem; padding: 10px;">
                <line x1="40" y1="160" x2="420" y2="160" stroke="#334155" stroke-dasharray="4" stroke-width="1.5"/>
                <text x="390" y="152" fill="#475569" font-family="Arial" font-size="9">Línea basal</text>
                <line x1="40" y1="10" x2="40" y2="180" stroke="#1e293b" stroke-width="1.5"/>
                <text x="15" y="165" fill="#475569" font-family="Arial" font-size="10">80</text>
                <text x="15" y="115" fill="#475569" font-family="Arial" font-size="10">110</text>
                <text x="15" y="65" fill="#475569" font-family="Arial" font-size="10">140</text>
                <text x="15" y="25" fill="#475569" font-family="Arial" font-size="10">180</text>
                <path d="{active_path}" fill="none" stroke="{active_color}" stroke-width="5" stroke-linecap="round"/>
                <path d="{curve_path_bad if is_good else curve_path_good}" fill="none" stroke="#1e293b" stroke-width="2" stroke-dasharray="2"/>
                <text x="220" y="195" fill="#64748b" font-family="Arial" font-size="10" text-anchor="middle">Tiempo (Minutos transcurridos)</text>
            </svg>
        </div>
        """
        st.markdown(chart_svg, unsafe_allow_html=True)
        
        analysis_text = ""
        if is_good:
            analysis_text = "✨ <strong>Óptimo:</strong> Los nutrientes entran de forma ralentizada. Se reduce el pico de glucosa en un 73% y la secreción de insulina en un 48%."
        else:
            analysis_text = "⚠️ <strong>Alerta:</strong> El carbohidrato libre impacta de inmediato. Elevada secreción insulínica compensatoria y daño capilar sistémico."
            
        st.markdown(f"<div style='background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; font-size:1rem; font-weight:700; color:{active_color};'>{analysis_text}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 5: PILAR 3: SINCRONIZACIÓN GLUT4 ---
elif slide_idx == 4:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Pilar 3: Sincronización Estratégica del Ejercicio</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>Hackeando la vía insulino-independiente del músculo</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <span style="color:#10b981; font-weight:900; font-size:0.85rem; tracking-wider; block; margin-bottom:5px;"><i class="fa-solid fa-clock"></i> EFECTO POSPRANDIAL</span>
            <h4 style="font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:12px;">Caminar 10-20 Minutos</h4>
            <p style="font-size:1.05rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                La contracción mecánica del músculo fuerza la translocación de los transportadores celulares <strong>GLUT4</strong> a la superficie de la membrana. Esto permite que el azúcar entre directamente al músculo esquelético para quemarse sin requerir una secreción pancreática de insulina.
            </p>
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; display:flex; align-items:center; gap:15px;">
                <span style="font-size:2rem; color:#10b981;"><i class="fa-solid fa-person-walking"></i></span>
                <span style="font-size:0.95rem; color:#94a3b8;">Caminar inmediatamente después de las comidas fuertes reduce los picos de glucosa de forma instantánea.</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <span style="color:#3b82f6; font-weight:900; font-size:0.85rem; tracking-wider; block; margin-bottom:5px;"><i class="fa-solid fa-dumbbell"></i> FUERZA Y RESERVATORIO</span>
            <h4 style="font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:12px;">Entrenamiento de Resistencia</h4>
            <p style="font-size:1.05rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                El músculo actúa como la fosa de drenaje de glucosa más grande de su organismo. Incrementar la masa muscular mediante pesas, calistenia o bandas aumenta la capacidad basal de almacenamiento de glucosa en forma de glucógeno muscular.
            </p>
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; display:flex; align-items:center; gap:15px;">
                <span style="font-size:2rem; color:#3b82f6;"><i class="fa-solid fa-dumbbell"></i></span>
                <span style="font-size:0.95rem; color:#94a3b8;">A mayor tejido muscular sano, mayor será la sensibilidad insulínica sistémica y menor el nivel basal del A1C.</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 6: PILAR 3 (ANEXO): EL HACK DEL SÓLEO ---
elif slide_idx == 5:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Pilar 3 (Anexo): El Hack del Sóleo (Soleus Pushup)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>Depuración ininterrumpida de azúcar plasmático desde su mesa de oficina</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 6])
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <h4 style="font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:12px;">Propiedades Únicas del Músculo</h4>
            <p style="font-size:1.1rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                Las investigaciones del <strong>Dr. Marc Hamilton</strong> revelan que el sóleo es un músculo singular que no utiliza glucógeno muscular local de manera prioritaria. En su lugar, se alimenta exclusivamente de la glucosa y lípidos flotantes en la sangre.
            </p>
            <ul style="color:#94a3b8; font-size:1rem; margin-left:20px; margin-bottom:15px; space-y-2;">
                <li><strong>Sin Fatiga:</strong> Al estar conformado por fibras oxidativas lentas de Tipo I, puede contraerse durante horas sin sobrecarga.</li>
                <li><strong>Control de Glucosa Sentado:</strong> Su activación disminuye los picos de glucemia en un 52%.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        # Inyección del componente interactivo de pierna y contador fluido sin latencia de Streamlit
        soleus_component_html = """
        <div style="background-color:#0f172a; border: 1px solid #1e293b; border-radius:1rem; padding:1.5rem; text-align:center; font-family:system-ui,sans-serif; color:#f8fafc;">
            <h5 style="margin-top:0; color:#10b981; font-weight:800; font-size:1.15rem;">Simulador Fisiológico del Sóleo</h5>
            <div style="margin:1rem auto; height:150px; width:100%; max-width:280px; background:#020617; border-radius:0.75rem; border:1px solid #334155; display:flex; justify-content:center; align-items:center;">
                 <svg id="leg" viewBox="0 0 200 120" style="width:100%; height:100%;">
                     <line x1="10" y1="110" x2="190" y2="110" stroke="#475569" stroke-width="3" />
                     <path d="M 40 70 L 80 70 M 40 70 L 40 110" stroke="#334155" stroke-width="4" stroke-linecap="round" />
                     <line x1="75" y1="50" x2="125" y2="50" stroke="#94a3b8" stroke-width="8" stroke-linecap="round" />
                     <line id="shin" x1="125" y1="50" x2="125" y2="100" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round" />
                     <path id="foot" d="M 125 100 L 155 100" stroke="#10b981" stroke-width="6" stroke-linecap="round" />
                     <path id="muscle" d="M 125 60 Q 115 75, 125 90" stroke="#ef4444" stroke-width="4" fill="none" stroke-linecap="round" />
                 </svg>
            </div>
            <div style="display:flex; gap:12px; justify-content:center; align-items:center; margin-bottom:1rem;">
                 <button onclick="pushup()" style="background:#10b981; color:#020617; border:none; padding:12px 20px; border-radius:0.75rem; font-weight:900; font-size:1rem; cursor:pointer; box-shadow: 0 4px 10px rgba(16,185,129,0.3);">¡Elevar Talón!</button>
                 <div style="background:#020617; border:1px solid #334155; padding:8px 15px; border-radius:0.75rem; min-width:90px; text-align:left;">
                      <div style="font-size:0.65rem; color:#64748b; text-transform:uppercase; font-weight:bold;">Repeticiones</div>
                      <div id="count" style="font-size:1.5rem; font-weight:900; color:#34d399; margin-top:2px;">0</div>
                 </div>
            </div>
            <div style="background:#020617; border:1px solid #1e293b; padding:12px; border-radius:0.75rem; display:flex; justify-content:space-between; align-items:center; font-size:0.95rem;">
                 <span style="color:#94a3b8;">Glucosa reducida estimada:</span>
                 <strong id="glucose" style="color:#34d399; font-size:1.15rem;">0.0 mg/dL</strong>
            </div>
            <script>
                 let reps = 0;
                 function pushup() {
                     reps++;
                     document.getElementById("count").innerText = reps;
                     document.getElementById("glucose").innerText = (reps * 0.35).toFixed(1) + " mg/dL";
                     
                     const shin = document.getElementById("shin");
                     const foot = document.getElementById("foot");
                     const muscle = document.getElementById("muscle");
                     
                     shin.setAttribute("y2", "92");
                     foot.setAttribute("d", "M 125 92 L 155 100");
                     muscle.setAttribute("stroke", "#10b981");
                     muscle.setAttribute("d", "M 125 60 Q 110 75, 125 82");
                     
                     setTimeout(() => {
                         shin.setAttribute("y2", "100");
                         foot.setAttribute("d", "M 125 100 L 155 100");
                         muscle.setAttribute("stroke", "#ef4444");
                         muscle.setAttribute("d", "M 125 60 Q 115 75, 125 90");
                     }, 180);
                 }
            </script>
        </div>
        """
        components.html(soleus_component_html, height=330)

# --- DIAPOSITIVA 7: PILAR 4: DILUCIÓN Y VINAGRE ---
elif slide_idx == 6:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Pilar 4: Dilución e Inhibición Ácida de la Glucosa</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>Optimización molecular del volumen plasmático y bloqueo enzimático</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <span style="color:#60a5fa; font-weight:900; font-size:0.85rem; tracking-wider; block; margin-bottom:5px;"><i class="fa-solid fa-filter"></i> CAPILARIDAD RENAL</span>
            <h4 style="font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:12px;">Efecto Dilución por Hidratación</h4>
            <p style="font-size:1.05rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                La deshidratación densifica la sangre, concentrando artificialmente la cantidad de glucosa circulante. Ingerir al menos 2.5 L de agua pura diarios incrementa el volumen del plasma, diluye el azúcar libre y promueve la micción del exceso de carbohidratos a nivel renal.
            </p>
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; color:#94a3b8; font-size:0.95rem;">
                ⚠️ <strong>Evitar:</strong> Zumos de frutas, jugos o refrescos azucarados. Su alta carga de fructosa genera de manera inmediata resistencia a la insulina en el hígado.
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <span style="color:#10b981; font-weight:900; font-size:0.85rem; tracking-wider; block; margin-bottom:5px;"><i class="fa-solid fa-flask"></i> ÁCIDO ACÉTICO</span>
            <h4 style="font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:12px;">Bloqueo de Enzimas Amilasas</h4>
            <p style="font-size:1.05rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                El ácido acético contenido en el vinagre de sidra de manzana inhibe temporalmente la actividad de las enzimas amilasas, encargadas de descomponer el almidón en glucosa simple. Esto aplana enormemente la curva glucémica del arroz o la patata.
            </p>
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; color:#94a3b8; font-size:0.95rem;">
                🥗 <strong>Dosis:</strong> 1 cucharada sopera en un vaso grande de agua templada 15 minutos antes de la comida principal. Use cañita para proteger el esmalte dental.
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 8: PILAR 5: CONTROL DEL CORTISOL ---
elif slide_idx == 7:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Pilar 5: Optimización Hormonal (Cortisol y Sueño)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>El bloqueo de la gluconeogénesis hepática inducida por estrés</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 6])
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <h4 style="font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:12px;">La Vía del Cortisol Oculta</h4>
            <p style="font-size:1.1rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                Un paciente puede nutrirse de forma impecable pero exhibir niveles elevados de A1C debido al cortisol crónico en sangre. Esta hormona activa la vía hepática, obligando al hígado a verter glucosa directa a la circulación para preparar al cuerpo para la "lucha o huida".
            </p>
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; color:#94a3b8; font-size:0.95rem;">
                💤 <strong>Higiene del Sueño:</strong> Dormir menos de 6 horas duplica el nivel de resistencia periférica a la insulina al día siguiente en un 25%.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        # Guía de Respiración Parasimpática fluida integrada en HTML5/JS
        breathing_component_html = """
        <div style="background-color:#0f172a; border: 1px solid #1e293b; border-radius:1rem; padding:1.5rem; text-align:center; font-family:system-ui,sans-serif; color:#f8fafc;">
            <h5 style="margin-top:0; color:#10b981; font-weight:800; font-size:1.15rem;">Guía de Respiración Parasimpática (4-7-8)</h5>
            <div style="position:relative; width:130px; height:130px; margin:1.5rem auto; display:flex; justify-content:center; align-items:center;">
                 <div id="ring" style="position:absolute; width:100%; height:100%; background:rgba(16, 185, 129, 0.15); border: 2px solid rgba(16, 185, 129, 0.4); border-radius:50%; transform:scale(0.85); transition: all 1s ease-in-out;"></div>
                 <button id="btn" onclick="toggle()" style="position:absolute; width:80px; height:80px; background:#059669; color:#f8fafc; border:none; border-radius:50%; font-weight:900; font-size:0.85rem; cursor:pointer; z-index:10; box-shadow:0 10px 15px rgba(0,0,0,0.3); transition:all 0.1s;">INICIAR</button>
            </div>
            <div id="instruction" style="background:#020617; border:1px solid #1e293b; padding:12px; border-radius:0.75rem; font-size:0.9rem; min-height:48px; display:flex; align-items:center; justify-content:center; font-weight:600; color:#cbd5e1;">
                 Haga clic para iniciar el ejercicio antes de las comidas principales para bloquear el cortisol de forma inmediata.
            </div>
            <script>
                 let active = false;
                 let interval = null;
                 
                 function toggle() {
                     active = !active;
                     const btn = document.getElementById("btn");
                     const ring = document.getElementById("ring");
                     const instr = document.getElementById("instruction");
                     
                     if (!active) {
                         clearInterval(interval);
                         btn.innerText = "INICIAR";
                         btn.style.background = "#059669";
                         ring.style.transform = "scale(0.85)";
                         ring.style.background = "rgba(16, 185, 129, 0.15)";
                         ring.style.borderColor = "rgba(16, 185, 129, 0.4)";
                         instr.innerText = "Ejercicio detenido. Presione para reiniciar.";
                         return;
                     }
                     
                     btn.innerText = "DETENER";
                     btn.style.background = "#ef4444";
                     
                     let step = 0;
                     const run = () => {
                         if (!active) return;
                         if (step === 0) {
                             ring.style.transition = "all 4s ease-out";
                             ring.style.transform = "scale(1.5)";
                             ring.style.background = "rgba(16, 185, 129, 0.3)";
                             instr.innerHTML = "💨 INHALE profundamente por la nariz (4 segundos)...";
                             step = 1;
                             interval = setTimeout(run, 4000);
                         } else if (step === 1) {
                             ring.style.transition = "all 0.1s";
                             ring.style.background = "rgba(245, 158, 11, 0.2)";
                             ring.style.borderColor = "rgba(245, 158, 11, 0.4)";
                             instr.innerHTML = "🛑 RETENGA el aire (7 segundos)... Descomprimiendo cortisol.";
                             step = 2;
                             interval = setTimeout(run, 7000);
                         } else {
                             ring.style.transition = "all 8s ease-in-out";
                             ring.style.transform = "scale(0.85)";
                             ring.style.background = "rgba(59, 130, 246, 0.2)";
                             ring.style.borderColor = "rgba(59, 130, 246, 0.4)";
                             instr.innerHTML = "🌬️ EXHALE lentamente por la boca (8 segundos)...";
                             step = 0;
                             interval = setTimeout(run, 8000);
                         }
                     };
                     run();
                 }
            </script>
        </div>
        """
        components.html(breathing_component_html, height=270)

# --- DIAPOSITIVA 9: ESTRATEGIA DE DECISIÓN: SEIS SOMBREROS ---
elif slide_idx == 8:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Toma de Decisiones: Los Seis Sombreros de Pensamiento</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:20px;'>Análisis conductual para la adopción e implementación exitosa de los hábitos</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="medical-card" style="background:#ffffff; color:#020617; height:240px; display:flex; flex-col; justify-content:between;">
            <div>
                <span style="font-weight:950; font-size:1rem; block; color:#020617;"><i class="fa-solid fa-circle-info mr-1.5"></i> SOMBRERO BLANCO</span>
                <p style="font-size:0.9rem; margin-top:8px; leading-relaxed; color:#1e293b;">
                    <strong>Hechos Puros:</strong> Evidencia científica demuestra que el control nutricional y la contracción muscular reducen el A1C entre un 1% y un 1.5%, equiparándose a terapias médicas estándar.
                </p>
            </div>
        </div>
        
        <div class="medical-card" style="background:#f59e0b; color:#020617; height:240px; display:flex; flex-col; justify-content:between; margin-top:15px;">
            <div>
                <span style="font-weight:950; font-size:1rem; block; color:#020617;"><i class="fa-solid fa-sun mr-1.5"></i> SOMBRERO AMARILLO</span>
                <p style="font-size:0.9rem; margin-top:8px; leading-relaxed; color:#1e293b;">
                    <strong>Optimismo y Valor:</strong> Disminución del gasto de por vida en fármacos, mayor dinamismo y energía sostenida sin experimentar bajones glucémicos.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="medical-card" style="background:#991b1b; color:#ffffff; height:240px; display:flex; flex-col; justify-content:between;">
            <div>
                <span style="font-weight:950; font-size:1rem; block; color:#fff;"><i class="fa-solid fa-heart mr-1.5"></i> SOMBRERO ROJO</span>
                <p style="font-size:0.9rem; margin-top:8px; leading-relaxed; color:#fee2e2;">
                    <strong>Intuición y Miedos:</strong> Sensación de esperanza por curarse internamente, unida a la frustración inicial de modificar hábitos arraigados o a la pereza.
                </p>
            </div>
        </div>
        
        <div class="medical-card" style="background:#065f46; color:#ffffff; height:240px; display:flex; flex-col; justify-content:between; margin-top:15px;">
            <div>
                <span style="font-weight:950; font-size:1rem; block; color:#fff;"><i class="fa-solid fa-lightbulb mr-1.5"></i> SOMBRERO VERDE</span>
                <p style="font-size:0.9rem; margin-top:8px; leading-relaxed; color:#d1fae5;">
                    <strong>Creatividad:</strong> Gamificar las repeticiones del sóleo en la oficina, o escuchar sus audiolibros favoritos mientras camina después del almuerzo.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class="medical-card" style="background:#1e293b; color:#ffffff; height:240px; display:flex; flex-col; justify-content:between;">
            <div>
                <span style="font-weight:950; font-size:1rem; block; color:#94a3b8;"><i class="fa-solid fa-shield-halved mr-1.5"></i> SOMBRERO NEGRO</span>
                <p style="font-size:0.9rem; margin-top:8px; leading-relaxed; color:#cbd5e1;">
                    <strong>Riesgos y Barreras:</strong> Peligro de abandono por falta de organización en la cocina. Riesgo de hipoglucemia si no se reduce la medicación en simbiosis con el médico.
                </p>
            </div>
        </div>
        
        <div class="medical-card" style="background:#1e3a8a; color:#ffffff; height:240px; display:flex; flex-col; justify-content:between; margin-top:15px;">
            <div>
                <span style="font-weight:950; font-size:1rem; block; color:#93c5fd;"><i class="fa-solid fa-crown mr-1.5"></i> SOMBRERO AZUL</span>
                <p style="font-size:0.9rem; margin-top:8px; leading-relaxed; color:#dbeafe;">
                    <strong>Estrategia de Control:</strong> Fijar un programa rígido de 12 semanas. Auditar métricas semanales y repetir análisis de sangre a los 90 días exactos.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 10: SIMULADOR DE REDUCCIÓN PREDICTIVA DE A1C ---
elif slide_idx == 9:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Simulador de Reducción Predictiva de A1C</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>Estime el impacto acumulativo de estructurar hábitos semanales</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 6])
    with col1:
        st.markdown("<div class='medical-card' style='height:100%;'>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.4rem; font-weight:800; color:#fff; margin-bottom:15px;'>Ajustes del Estilo de Vida</h4>", unsafe_allow_html=True)
        
        # Deslizadores Streamlit totalmente responsivos e interactivos
        sc_seq = st.select_slider(
            "Secuenciación de Alimentos:",
            options=["Nunca", "A veces", "Siempre (100%)"],
            value="Nunca",
            key="calc_seq_slider"
        )
        sc_walk = st.select_slider(
            "Caminar después de comer:",
            options=["No", "Sólo tras cena", "Almuerzo y Cena"],
            value="No",
            key="calc_walk_slider"
        )
        sc_acv = st.checkbox("Vinagre de sidra de manzana pre-comida", value=False, key="calc_acv_chk")
        sc_sleep = st.select_slider(
            "Calidad y horas de sueño diario:",
            options=["Regular (< 6h)", "Bueno (6-7h)", "Excelente (> 7.5h)"],
            value="Regular (< 6h)",
            key="calc_sleep_slider"
        )
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='text-align:center;'>", unsafe_allow_html=True)
        st.markdown("<span style='color:#64748b; font-weight:900; font-size:0.85rem; tracking-wider;'>PROYECCIÓN DE MEJORA METABÓLICA</span>", unsafe_allow_html=True)
        
        # Algoritmo predictivo de reducción de A1C
        predicted_reduction = 0.0
        
        if sc_seq == "A veces":
            predicted_reduction += 0.4
        elif sc_seq == "Siempre (100%)":
            predicted_reduction += 0.7
            
        if sc_walk == "Sólo tras cena":
            predicted_reduction += 0.3
        elif sc_walk == "Almuerzo y Cena":
            predicted_reduction += 0.6
            
        if sc_acv:
            predicted_reduction += 0.3
            
        if sc_sleep == "Bueno (6-7h)":
            predicted_reduction += 0.2
        elif sc_sleep == "Excelente (> 7.5h)":
            predicted_reduction += 0.4
            
        st.markdown(f"<h3 style='font-size:4.8rem; font-weight:900; color:#10b981; margin: 15px 0;'>-{predicted_reduction:.1f}% <span style='font-size:2rem; font-weight:400; color:#94a3b8;'>de A1C</span></h3>", unsafe_allow_html=True)
        
        feedback_text = ""
        if predicted_reduction == 0:
            feedback_text = "Modifique los controles deslizantes de la izquierda para evaluar cómo las pequeñas elecciones diarias se acumulan en un efecto metabólico masivo en sangre."
        elif predicted_reduction > 0 and predicted_reduction <= 0.6:
            feedback_text = "🟢 Buen comienzo. Con este cambio metabólico reducirá notablemente el riesgo de picos bruscos post-comidas."
        elif predicted_reduction > 0.6 and predicted_reduction <= 1.2:
            feedback_text = "🔥 ¡Impacto Robusto! Esta reducción es comparable al efecto de un fármaco hipoglucemiante, lograda de forma 100% natural."
        else:
            feedback_text = "👑 ¡Nivel Maestro de Salud! Con este nivel de optimización hormonal, alimenticia y física, su A1C retornará gradualmente a rangos estables de no-diabético."
            
        st.markdown(f"<div style='background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; color:#e2e8f0; font-size:1.05rem; min-height:80px; display:flex; align-items:center; justify-content:center;'>{feedback_text}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 11: PLAN DE ACCIÓN DE 12 SEMANAS ---
elif slide_idx == 10:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Plan de Acción Estructurado de 12 Semanas</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:20px;'>Cronograma de introducción paulatina para garantizar la adherencia</p>", unsafe_allow_html=True)
    
    # Menú de pestañas totalmente responsivo de Streamlit
    tab1, tab2, tab3, tab4 = st.tabs(["Semanas 1-3", "Semanas 4-6", "Semanas 7-9", "Semanas 10-12"])
    
    with tab1:
        st.markdown("""
        <div class="medical-card" style="margin-top:15px;">
            <h4 style="font-size:1.5rem; font-weight:800; color:#fff; margin-bottom:15px;"><i class="fa-solid fa-baby mr-2 text-emerald-400"></i> Cimientos Metabólicos Básicos</h4>
            <ul style="color:#cbd5e1; font-size:1.1rem; space-y-4; leading-relaxed; margin-left:20px;">
                <li>Beber un mínimo de 2.5 litros de agua pura al día de forma distribuida.</li>
                <li>Comenzar con la secuenciación estricta de alimentos en las dos comidas principales (vegetales y grasas saludables primero).</li>
                <li>Incorporar 10 minutos de caminata ligera inmediatamente tras finalizar el almuerzo.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with tab2:
        st.markdown("""
        <div class="medical-card" style="margin-top:15px;">
            <h4 style="font-size:1.5rem; font-weight:800; color:#fff; margin-bottom:15px;"><i class="fa-solid fa-arrow-up-right-dots mr-2 text-emerald-400"></i> Bloqueo Ácido y Fortalecimiento</h4>
            <ul style="color:#cbd5e1; font-size:1.1rem; space-y-4; leading-relaxed; margin-left:20px;">
                <li>Añadir vinagre de sidra de manzana diluido en agua 15 minutos antes de la comida con más almidones.</li>
                <li>Estructurar el plato de comida bajo el método de 50% vegetales, 25% proteínas y 25% carbohidratos complejos.</li>
                <li>Aumentar a 15 minutos las caminatas posprandiales diarias o realizar 30 repeticiones de Sóleo sentado en el escritorio.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with tab3:
        st.markdown("""
        <div class="medical-card" style="margin-top:15px;">
            <h4 style="font-size:1.5rem; font-weight:800; color:#fff; margin-bottom:15px;"><i class="fa-solid fa-dumbbell mr-2 text-emerald-400"></i> Sueño y Entrenamiento Muscular</h4>
            <ul style="color:#cbd5e1; font-size:1.1rem; space-y-4; leading-relaxed; margin-left:20px;">
                <li>Establecer una rutina de sueño fija durmiendo un mínimo de 7 horas diarias.</li>
                <li>Ejecutar 2 sesiones de entrenamiento de fuerza por semana (pesos libres o calistenia) para expandir los canales GLUT4.</li>
                <li>Realizar respiraciones guiadas (4-7-8) antes de cenar para mitigar el cortisol.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with tab4:
        st.markdown("""
        <div class="medical-card" style="margin-top:15px;">
            <h4 style="font-size:1.5rem; font-weight:800; color:#fff; margin-bottom:15px;"><i class="fa-solid fa-gauge-high mr-2 text-emerald-400"></i> Consolidación y Auditoría Final</h4>
            <ul style="color:#cbd5e1; font-size:1.1rem; space-y-4; leading-relaxed; margin-left:20px;">
                <li>Mantener los hábitos anteriores integrados de forma constante e intuitiva en la rutina laboral y personal.</li>
                <li>Evaluar de forma regular la glucemia basal para medir empíricamente la estabilidad recuperada.</li>
                <li>Agendar análisis de sangre en laboratorio oficial para certificar el descenso final de su A1C tras los 90 días de protocolo.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 12: CONCLUSIÓN Y ACTIVACIÓN ---
elif slide_idx == 11:
    st.markdown("<h2 style='font-size:2.8rem; font-weight:900; margin-bottom:5px;'>Conclusiones y Siguientes Pasos</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.2rem; color:#94a3b8; margin-bottom:30px;'>Su hoja de ruta personalizada hacia una remisión metabólica</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([7, 5])
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <span style="color:#10b981; font-weight:900; font-size:0.85rem; tracking-wider; block; margin-bottom:5px;"><i class="fa-solid fa-graduation-cap"></i> MENSAJE FINAL DEL COMITÉ CLÍNICO</span>
            <h4 style="font-size:1.8rem; font-weight:800; color:#fff; margin-bottom:12px;">El Control Metabólico está en sus manos</h4>
            <p style="font-size:1.15rem; color:#cbd5e1; leading-relaxed; margin-bottom:15px;">
                Bajar el A1C no consiste en vivir a base de sacrificios constantes y restricciones extremas que arruinan la salud mental. Se trata de comprender las leyes de la bioquímica y la física de su organismo, y utilizarlas de forma estratégica en su rutina diaria de oficina.
            </p>
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #1e293b; color:#e2e8f0; font-size:1.05rem; leading-relaxed;">
                🚀 <strong>Regla de Oro:</strong> Empiece mañana mismo con la secuenciación de alimentos (vegetales primero) y active los talones sentado (Sóleo) para vaciar el torrente de azúcar circulante sin esfuerzo.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='text-align:center;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-size:4rem; color:#10b981; margin-bottom:10px;'><i class='fa-solid fa-clipboard-list'></i></div>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.5rem; font-weight:800; color:#fff;'>¿Preparado para arrancar?</h4>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:0.95rem; color:#94a3b8; margin-bottom:20px;'>Active su plan de 12 semanas para liberar globos virtuales de celebración en su navegador.</p>", unsafe_allow_html=True)
        
        # Botón de activación del protocolo que dispara globos en Streamlit
        if st.button("Activar Protocolo de 12 Semanas", key="activate_protocol_btn"):
            st.balloons()
            st.markdown("""
            <div style="background:#020617; padding:15px; border-radius:12px; border:1px solid #10b981; margin-top:15px; text-align:center;">
                <span style="color:#10b981; font-weight:900; font-size:1.1rem;">✨ PROTOCOLO ACTIVADO CON ÉXITO</span>
                <p style="font-size:0.85rem; color:#94a3b8; margin-top:5px; margin-bottom:0;">¡Felicidades por dar el paso definitivo hacia la normalización metabólica natural del A1C!</p>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# 7. BARRA DE NAVEGACIÓN DE DIAPOSITIVAS AL PIE DE PÁGINA (Botones "Anterior" y "Siguiente")
st.markdown("<div style='margin-top: 25px; border-top: 1px solid #1e293b; padding-top: 15px;'></div>", unsafe_allow_html=True)
footer_col1, footer_col2, footer_col3 = st.columns([3, 6, 3])

with footer_col1:
    if st.session_state.current_slide > 0:
        st.button("← Anterior", on_click=go_prev, key="footer_prev_btn_action")
    else:
        st.button("← Anterior", disabled=True, key="footer_prev_btn_disabled")

with footer_col2:
    st.markdown(f"""
    <div style='text-align:center; padding-top:10px; font-size:1.1rem; font-weight:700; color:#94a3b8;'>
        Diapositiva <span style='color:#10b981; font-size:1.3rem; font-weight:900;'>{st.session_state.current_slide + 1}</span> de {len(slides)}
    </div>
    """, unsafe_allow_html=True)

with footer_col3:
    if st.session_state.current_slide < len(slides) - 1:
        st.button("Siguiente →", on_click=go_next, key="footer_next_btn_action")
    else:
        st.button("Finalizar 🎉", on_click=go_next, disabled=True, key="footer_next_btn_disabled")