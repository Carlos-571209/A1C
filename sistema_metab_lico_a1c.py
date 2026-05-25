import streamlit as st
import streamlit.components.v1 as components

# 1. CONFIGURACIÓN DEL VIEWPORT Y PANTALLA ANCHA COMPLETA
st.set_page_config(
    page_title="Sistema Metabólico A1C Pro",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. INYECCIÓN DE CSS PARA OCULTAR LA BARRA LATERAL Y AJUSTAR ALTURA EXACTA AL VIEWPORT (100vh)
st.markdown("""
<style>
    /* Ocultar barra superior, pie de página de Streamlit y el Sidebar de forma absoluta */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    section[data-testid="stSidebar"] {display: none !important;}
    div[data-testid="collapsedSidebarNoOverlay"] {display: none !important;}
    
    /* Configuración de pantalla de un solo vistazo (No scroll general) */
    html, body, [data-testid="stAppViewContainer"] {
        overflow: hidden !important;
        height: 100vh !important;
        max-height: 100vh !important;
    }
    
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
        padding-left: 2rem !important;
        padding-right: 2rem !important;
        max-width: 100% !important;
        height: 100vh !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
    }
    
    /* Fondo oscuro unificado slate-950 */
    body, .stApp {
        background-color: #020617 !important;
        color: #f1f5f9 !important;
    }
    
    /* Estilización de tarjetas médicas compactas */
    .medical-card {
        background: rgba(15, 23, 42, 0.7);
        border: 1px solid rgba(51, 65, 85, 0.4);
        border-radius: 0.75rem;
        padding: 1.1rem;
        margin-bottom: 0.5rem;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    .medical-glow-green {
        border-color: rgba(16, 185, 129, 0.3);
        box-shadow: 0 0 20px rgba(16, 185, 129, 0.1);
    }
    .medical-glow-blue {
        border-color: rgba(59, 130, 246, 0.3);
        box-shadow: 0 0 20px rgba(59, 130, 246, 0.1);
    }
    
    /* Botones de navegación */
    div.stButton > button {
        background-color: #059669 !important;
        color: #ffffff !important;
        border-radius: 0.5rem !important;
        border: none !important;
        padding: 0.5rem 1rem !important;
        font-weight: 800 !important;
        font-size: 1rem !important;
        transition: all 0.2s ease !important;
        width: 100%;
        box-shadow: 0 4px 10px rgba(5, 150, 105, 0.2);
    }
    div.stButton > button:hover {
        background-color: #10b981 !important;
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }
    
    /* Optimizar el espaciado de Streamlit */
    div[data-testid="stVerticalBlock"] {
        gap: 0.5rem !important;
    }
</style>
""", unsafe_allow_html=True)

# 3. BASE DE DATOS DE ALIMENTOS EXPANDIDA (28 Alimentos, incluyendo yuca y plátano macho)
foods = [
    # Vegetales y fibras (50% del plato)
    {"name": "🥦 Brócoli", "category": "veg", "glycemic": "low", "fiber": 3.0},
    {"name": "🥬 Espinaca", "category": "veg", "glycemic": "low", "fiber": 2.2},
    {"name": "🥬 Lechuga", "category": "veg", "glycemic": "low", "fiber": 1.3},
    {"name": "🥗 Coleslaw (Ensalada de col)", "category": "veg", "glycemic": "low", "fiber": 2.0},
    {"name": "🥕 Zanahoria", "category": "veg", "glycemic": "medium", "fiber": 2.8},
    {"name": "🥑 Aguacate", "category": "veg", "glycemic": "low", "fiber": 6.7},
    
    # Proteínas y Grasas saludables (25% del plato)
    {"name": "🐟 Atún (Favorito)", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🐟 Sardinas", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🦑 Calamares", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🦐 Camarones", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🐟 Salmón", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🍗 Pollo", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🥩 Carne de Res (85/15)", "category": "protein", "glycemic": "none", "fiber": 0.0},
    {"name": "🥜 Almendras", "category": "protein", "glycemic": "low", "fiber": 12.5},
    {"name": "🌰 Nueces", "category": "protein", "glycemic": "none", "fiber": 6.7},
    {"name": "🥥 Macadamias", "category": "protein", "glycemic": "none", "fiber": 8.6},
    {"name": "🥜 Cashews (Anacardos)", "category": "protein", "glycemic": "low", "fiber": 3.3},
    
    # Carbohidratos y frutas (25% del plato)
    {"name": "🍚 Arroz Integral", "category": "carb", "glycemic": "medium", "fiber": 1.8},
    {"name": "🍠 Batata / Camote", "category": "carb", "glycemic": "medium", "fiber": 3.0},
    {"name": "🍞 Pan bajo en harina", "category": "carb", "glycemic": "low", "fiber": 5.0},
    {"name": "🥔 Yuca asada o frita (Cassava)", "category": "carb", "glycemic": "high", "fiber": 1.8},
    {"name": "🍌 Plátano macho al horno", "category": "carb", "glycemic": "medium", "fiber": 2.3},
    {"name": "🍎 Manzana", "category": "carb", "glycemic": "low", "fiber": 2.4},
    {"name": "🍒 Cerezas", "category": "carb", "glycemic": "low", "fiber": 2.1},
    {"name": "🍐 Pera", "category": "carb", "glycemic": "low", "fiber": 3.1},
    {"name": "🍌 Bananas", "category": "carb", "glycemic": "medium", "fiber": 2.6},
    {"name": "🍓 Frutos rojos", "category": "carb", "glycemic": "low", "fiber": 5.3},
    {"name": "🍪 Galleta de Azúcar", "category": "carb", "glycemic": "high", "fiber": 0.5}
]

# 4. GESTIÓN DEL ESTADO DE SESIÓN
if "current_slide" not in st.session_state:
    st.session_state.current_slide = 0

slides = [
    "1. Portada",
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

def go_next():
    if st.session_state.current_slide < len(slides) - 1:
        st.session_state.current_slide += 1

def go_prev():
    if st.session_state.current_slide > 0:
        st.session_state.current_slide -= 1

# 5. CONTENEDOR CENTRAL DE LA DIAPOSITIVA ACTIVA
slide_idx = st.session_state.current_slide

# --- DIAPOSITIVA 1: PORTADA Y MEDIDOR INTERACTIVO ---
if slide_idx == 0:
    st.markdown("<span style='color:#10b981; font-weight:800; font-size:0.85rem; letter-spacing:1px; background: rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.2); padding:3px 8px; border-radius:4px;'>ENFOQUE CLÍNICO NO FARMACOLÓGICO</span>", unsafe_allow_html=True)
    st.markdown("<h1 style='font-size:2.5rem; font-weight:900; margin-top:5px; margin-bottom:0px; line-height:1.2;'>Métodos Naturales para Bajar y Controlar el A1C</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Fisiología celular aplicada y optimización metabólica de los últimos 90 días</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([7, 5])
    with col1:
        st.markdown(f"""
        <div class="medical-card" style="height: 100%; display: flex; flex-direction: column; justify-content: center;">
            <h3 style="font-size: 1.5rem; font-weight: 800; color: #ffffff; margin-bottom: 10px;">La Ventana de Medición Celular</h3>
            <p style="font-size:1.05rem; color:#cbd5e1; line-height: 1.5; margin-bottom: 15px;">
                La hemoglobina glucosilada (A1C) representa el porcentaje de glóbulos rojos que han sido recubiertos de azúcar en sangre de forma espontánea. Al durar estas células aproximadamente 120 días, la prueba de laboratorio proporciona una auditoría objetiva y real de su salud metabólica sin posibilidad de alteración por ayunos previos.
            </p>
            <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                <div style="background:#020617; padding:12px; border-radius:10px; border:1px solid #1e293b;">
                    <span style="font-size:1.8rem; font-weight:900; color:#10b981; display:block;">90 Días</span>
                    <span style="font-size:0.8rem; color:#94a3b8; display:block;">Ventana de auditoría fisiológica completa</span>
                </div>
                <div style="background:#020617; padding:12px; border-radius:10px; border:1px solid #1e293b;">
                    <span style="font-size:1.8rem; font-weight:900; color:#3b82f6; display:block;">100%</span>
                    <span style="font-size:0.8rem; color:#94a3b8; display:block;">Estrategias no invasivas basadas en evidencia</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='height: 100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:1rem; font-weight:800; text-align:center; color:#e2e8f0; margin-bottom:5px;'>Simulador Rápido: Nivel A1C e Impacto</p>", unsafe_allow_html=True)
        a1c_slider_val = st.slider("Ajuste el valor A1C:", 5.0, 12.0, 7.0, 0.5, key="portada_slider_val", label_visibility="collapsed")
        
        percent = (a1c_slider_val - 5.0) / (12.0 - 5.0)
        angle = (percent * 180) - 90
        avg_glucose = int((28.7 * a1c_slider_val) - 46.7)
        
        st.markdown(f"""
        <div style="display:flex; justify-content:center; align-items:center; margin:10px 0;">
            <svg viewBox="0 0 300 130" width="100%" style="background-color: transparent; max-width:240px;">
                <path d="M 40 120 A 90 90 0 0 1 260 120" fill="none" stroke="#ef4444" stroke-width="12" stroke-linecap="round"/>
                <path d="M 40 120 A 90 90 0 0 1 150 30" fill="none" stroke="#f59e0b" stroke-width="12"/>
                <path d="M 40 120 A 90 90 0 0 1 75 60" fill="none" stroke="#10b981" stroke-width="12" stroke-linecap="round"/>
                <circle cx="150" cy="120" r="8" fill="#f8fafc"/>
                <g transform="rotate({angle}, 150, 120)">
                    <polygon points="147,120 153,120 151,35 149,35" fill="#ffffff"/>
                </g>
                <text x="45" y="130" fill="#94a3b8" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle">5.0%</text>
                <text x="255" y="130" fill="#94a3b8" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle">12.0%</text>
            </svg>
        </div>
        """, unsafe_allow_html=True)
        
        diag_text = ""
        if a1c_slider_val < 5.7:
            diag_text = f"Glucemia Promedio: <span style='color:#10b981; font-weight:900;'>{avg_glucose} mg/dL</span> (Normal)"
        elif a1c_slider_val >= 5.7 and a1c_slider_val < 6.5:
            diag_text = f"Glucemia Promedio: <span style='color:#f59e0b; font-weight:900;'>{avg_glucose} mg/dL</span> (Prediabetes)"
        else:
            diag_text = f"Glucemia Promedio: <span style='color:#ef4444; font-weight:900;'>{avg_glucose} mg/dL</span> (Diabetes)"
            
        st.markdown(f"<div style='background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; text-align:center; font-size:0.95rem; font-weight:700;'>{diag_text}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 2: LA CIENCIA DEL A1C ---
elif slide_idx == 1:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>La Ciencia detrás de la Prueba de A1C</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>¿Por qué es la métrica de oro para evaluar el control glucémico crónico?</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <div style="background:rgba(16,185,129,0.15); width:40px; height:40px; border-radius:10px; display:flex; justify-content:center; align-items:center; margin-bottom:10px; color:#10b981; font-size:1.2rem;"><i class="fa-solid fa-droplet"></i></div>
            <h4 style="font-size:1.2rem; font-weight:800; color:#fff; margin-bottom:5px;">Glicación No Enzimática</h4>
            <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.4;">
                El azúcar circulante se adhiere espontáneamente a la hemoglobina de los glóbulos rojos. A mayor cantidad de azúcar en sangre, mayor tasa de glicación celular se registrará de forma permanente.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <div style="background:rgba(59,130,246,0.15); width:40px; height:40px; border-radius:10px; display:flex; justify-content:center; align-items:center; margin-bottom:10px; color:#3b82f6; font-size:1.2rem;"><i class="fa-solid fa-arrows-spin"></i></div>
            <h4 style="font-size:1.2rem; font-weight:800; color:#fff; margin-bottom:5px;">Efecto Memoria</h4>
            <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.4;">
                El A1C ofrece una perspectiva estable de los últimos 3 meses. No puede "engañarse" haciendo ayuno o dieta estricta únicamente los dos días previos al análisis de laboratorio.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="medical-card" style="height:100%;">
            <div style="background:rgba(239,68,68,0.15); width:40px; height:40px; border-radius:10px; display:flex; justify-content:center; align-items:center; margin-bottom:10px; color:#ef4444; font-size:1.2rem;"><i class="fa-solid fa-heart-crack"></i></div>
            <h4 style="font-size:1.2rem; font-weight:800; color:#fff; margin-bottom:5px;">Riesgo Sistémico</h4>
            <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.4;">
                Cada aumento del 1% en el A1C se traduce en un incremento directo del 15% al 20% en el riesgo de sufrir complicaciones circulatorias, neuropatía y daño cardiovascular severo.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:15px; padding:15px; background: rgba(16,185,129,0.06); border: 1px solid rgba(16,185,129,0.2); border-radius:0.75rem;">
        <span style="font-weight:900; color:#10b981; font-size:1rem; display:block;">Dato de Oro Clínico:</span>
        <p style="color:#e2e8f0; font-size:0.95rem; margin-top:3px; line-height:1.4; margin-bottom:0;">
            Los picos bruscos de glucosa que ocurren después de comer dañan severamente las paredes arteriales. Aplanar estas curvas posprandiales mediante estrategias nutricionales y mecánicas es el método natural más rápido para restaurar los niveles basales de A1C.
        </p>
    </div>
    """, unsafe_allow_html=True)

# --- DIAPOSITIVA 3: PILAR 1: EL MÉTODO DEL PLATO (BASE DE DATOS EXPANDIDA CON YUCA Y PLÁTANO) ---
elif slide_idx == 2:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Pilar 1: Nutrición con Densidad Nutricional</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Estructuración de porciones según el método del plato inteligente</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([5, 7])
    with col1:
        st.markdown("<div class='medical-card' style='height:100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.2rem; font-weight:800; margin-bottom:5px;'>Plato Interactivo (28 Alimentos)</h4>", unsafe_allow_html=True)
        
        selected_food_names = st.multiselect(
            "Seleccione alimentos para el plato virtual:",
            [f["name"] for f in foods],
            default=["🥦 Brócoli", "🐟 Atún (Favorito)", "🥔 Yuca asada o frita (Cassava)"],
            label_visibility="collapsed"
        )
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-blue' style='height: 100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        
        veg_items, protein_items, carb_items = [], [], []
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
                    
        # Evitar desbordes del texto en SVG
        veg_text = " ".join(veg_items[:4]) + ("..." if len(veg_items) > 4 else "") if veg_items else "Vacío"
        prot_text = " ".join(protein_items[:3]) + ("..." if len(protein_items) > 3 else "") if protein_items else "Vacío"
        carb_text = " ".join(carb_items[:3]) + ("..." if len(carb_items) > 3 else "") if carb_items else "Vacío"
        
        plate_svg = f"""
        <div style="display:flex; justify-content:center; align-items:center; margin:5px 0;">
            <svg viewBox="0 0 300 240" width="160" height="130">
                <circle cx="150" cy="120" r="105" fill="#0f172a" stroke="#1e293b" stroke-width="5"/>
                <path d="M 150 15 A 105 105 0 0 0 150 225 Z" fill="rgba(16, 185, 129, 0.08)" stroke="#10b981" stroke-width="1.5" stroke-dasharray="3"/>
                <text x="95" y="60" fill="#10b981" font-family="Arial" font-size="9" font-weight="900" text-anchor="middle">50% VEG</text>
                <text x="95" y="115" fill="#e2e8f0" font-family="Arial" font-size="11" text-anchor="middle">{veg_text}</text>
                <path d="M 150 15 A 105 105 0 0 1 255 120 L 150 120 Z" fill="rgba(59, 130, 246, 0.08)" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="3"/>
                <text x="205" y="60" fill="#3b82f6" font-family="Arial" font-size="8" font-weight="900" text-anchor="middle">25% PROT</text>
                <text x="205" y="95" fill="#e2e8f0" font-family="Arial" font-size="11" text-anchor="middle">{prot_text}</text>
                <path d="M 150 120 L 255 120 A 105 105 0 0 1 150 225 Z" fill="rgba(245, 158, 11, 0.08)" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3"/>
                <text x="205" y="170" fill="#f59e0b" font-family="Arial" font-size="8" font-weight="900" text-anchor="middle">25% CARB</text>
                <text x="205" y="145" fill="#e2e8f0" font-family="Arial" font-size="11" text-anchor="middle">{carb_text}</text>
            </svg>
        </div>
        """
        
        glycemic_load = "BAJA"
        gly_color = "#10b981"
        insulin_impact = "Estable"
        ins_color = "#10b981"
        advice = "Excelente balance. La fibra vegetal reduce notablemente la respuesta insulínica."
        
        if len(selected_food_names) == 0:
            glycemic_load = "VACÍO"
            gly_color = "#64748b"
            advice = "Comience por añadir brócoli, lechuga o aguacate para aportar fibra y grasas saludables."
        elif high_glycemic_alert:
            glycemic_load = "CRÍTICA/ALTA"
            gly_color = "#ef4444"
            insulin_impact = "Pico Elevado"
            ins_color = "#ef4444"
            advice = "⚠️ Almidones densos o azúcares rápidos (Yuca frita/Galleta) generan una respuesta insulínica severa."
        elif len(carb_items) > len(veg_items):
            glycemic_load = "MODERADA"
            gly_color = "#f59e0b"
            insulin_impact = "Moderado"
            ins_color = "#f59e0b"
            advice = "Aumente la proporción de vegetales No Almidonados sobre la de carbohidratos para retrasar el vaciamiento."
            
        col_m1, col_m2 = st.columns([4, 8])
        with col_m1:
            st.markdown(plate_svg, unsafe_allow_html=True)
        with col_m2:
            st.markdown(f"""
            <div style='background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; font-size:0.9rem;'>
                <div style='display:flex; justify-content:space-between; margin-bottom:4px;'>
                    <span style='color:#94a3b8;'>Carga Glucémica:</span>
                    <strong style='color:{gly_color};'>{glycemic_load}</strong>
                </div>
                <div style='display:flex; justify-content:space-between; margin-bottom:4px;'>
                    <span style='color:#94a3b8;'>Fibra Total:</span>
                    <strong style='color:#fff;'>{fiber_total:.1f}g</strong>
                </div>
                <div style='display:flex; justify-content:space-between;'>
                    <span style='color:#94a3b8;'>Efecto Insulina:</span>
                    <strong style='color:{ins_color};'>{insulin_impact}</strong>
                </div>
            </div>
            <p style='font-size:0.85rem; color:#cbd5e1; margin-top:8px; line-height:1.4;'>{advice}</p>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 4: PILAR 2: EL ORDEN DE LOS ALIMENTOS ---
elif slide_idx == 3:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Pilar 2: El Orden de los Alimentos (Secuenciación)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>La secuencia altera drásticamente la velocidad de digestión</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([5, 7])
    with col1:
        st.markdown("<div class='medical-card' style='height:100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.2rem; font-weight:800; margin-bottom:10px;'>Secuenciación de Comida</h4>", unsafe_allow_html=True)
        
        sequence_choice = st.radio(
            "Seleccione el orden de ingesta (Arroz, Pollo, Brócoli):",
            ["Tradicional (Carbohidratos Primero)", "Científica (Fibra -> Proteína -> Carbohidratos)"],
            index=1,
            key="seq_choice_val",
            label_visibility="collapsed"
        )
        
        st.markdown("""
        <div style='background:#020617; padding:12px; border-radius:10px; border:1px solid #1e293b; margin-top:10px; font-size:0.85rem; color:#94a3b8; line-height:1.4;'>
            <strong>¿Por qué funciona?</strong> Al entrar la fibra primero, recubre el tracto digestivo retardando la absorción de carbohidratos simples que ingresan al final.
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='text-align:center; height: 100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<h5 style='font-size:1rem; font-weight:800; color:#fff; margin-bottom:5px;'>Curva de Glucemia Resultante (mg/dL)</h5>", unsafe_allow_html=True)
        
        is_good = "Científica" in sequence_choice
        active_color = "#10b981" if is_good else "#ef4444"
        active_path = "M 40 130 Q 150 90, 240 85 T 400 130" if is_good else "M 40 130 Q 140 20, 240 50 T 400 130"
        
        chart_svg = f"""
        <div style="display:flex; justify-content:center; align-items:center; margin:5px 0;">
            <svg viewBox="0 0 440 160" width="100%" style="background-color: #020617; border: 1px solid #1e293b; border-radius: 0.75rem; padding: 8px; max-height: 120px;">
                <line x1="40" y1="130" x2="420" y2="130" stroke="#334155" stroke-dasharray="3" stroke-width="1"/>
                <line x1="40" y1="10" x2="40" y2="150" stroke="#1e293b" stroke-width="1.5"/>
                <path d="{active_path}" fill="none" stroke="{active_color}" stroke-width="4.5" stroke-linecap="round"/>
                <text x="220" y="152" fill="#64748b" font-family="Arial" font-size="8" text-anchor="middle">Tiempo (Minutos)</text>
            </svg>
        </div>
        """
        st.markdown(chart_svg, unsafe_allow_html=True)
        
        analysis_text = ""
        if is_good:
            analysis_text = "✨ <strong>Óptimo:</strong> Curva aplanada. Se mitiga el pico de glucosa en un 73% y la insulina en un 48%."
        else:
            analysis_text = "⚠️ <strong>Alerta:</strong> Absorción masiva e instantánea de azúcares. Fatiga pancreática inmediata."
            
        st.markdown(f"<div style='background:#020617; padding:8px; border-radius:10px; border:1px solid #1e293b; font-size:0.85rem; font-weight:700; color:{active_color};'>{analysis_text}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 5: PILAR 3: SINCRONIZACIÓN GLUT4 ---
elif slide_idx == 4:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Pilar 3: Sincronización Estratégica del Ejercicio</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Uso inteligente de la vía muscular sin requerimiento de insulina</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
                <span style="color:#10b981; font-weight:900; font-size:0.8rem; tracking-wider; display:block; margin-bottom:3px;"><i class="fa-solid fa-clock"></i> TIMING CLÍNICO</span>
                <h4 style="font-size:1.35rem; font-weight:800; color:#fff; margin-bottom:8px;">Caminar 10-20 Minutos</h4>
                <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.45; margin-bottom:10px;">
                    La contracción mecánica del músculo fuerza la translocación de los transportadores celulares <strong>GLUT4</strong> a la superficie de la membrana. Esto permite que la glucosa entre directamente al músculo esquelético para quemarse sin requerir una secreción pancreática de insulina.
                </p>
            </div>
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; display:flex; align-items:center; gap:10px;">
                <span style="font-size:1.5rem; color:#10b981;"><i class="fa-solid fa-person-walking"></i></span>
                <span style="font-size:0.85rem; color:#94a3b8;">Caminar inmediatamente después de comer drena el azúcar circulante velozmente.</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
                <span style="color:#3b82f6; font-weight:900; font-size:0.8rem; tracking-wider; display:block; margin-bottom:3px;"><i class="fa-solid fa-dumbbell"></i> CAPACIDAD DE RESERVA</span>
                <h4 style="font-size:1.35rem; font-weight:800; color:#fff; margin-bottom:8px;">Entrenamiento de Fuerza</h4>
                <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.45; margin-bottom:10px;">
                    El músculo es el sumidero de glucosa más grande de su organismo. Incrementar la masa muscular mediante pesas, calistenia o bandas aumenta la capacidad basal de almacenamiento de glucosa en forma de glucógeno muscular.
                </p>
            </div>
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; display:flex; align-items:center; gap:10px;">
                <span style="font-size:1.5rem; color:#3b82f6;"><i class="fa-solid fa-dumbbell"></i></span>
                <span style="font-size:0.85rem; color:#94a3b8;">A mayor masa muscular, mayor será la sensibilidad insulínica sistémica y menor el A1C.</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 6: PILAR 3 (ANEXO): EL HACK DEL SÓLEO ---
elif slide_idx == 5:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Pilar 3 (Anexo): El Hack del Sóleo (Soleus Pushup)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Actividad metabólica pasiva y continua estando sentado</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 6])
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: center;">
            <h4 style="font-size:1.4rem; font-weight:800; color:#fff; margin-bottom:8px;">Propiedades Únicas del Músculo</h4>
            <p style="font-size:1rem; color:#cbd5e1; line-height:1.45; margin-bottom:10px;">
                Las investigaciones del <strong>Dr. Marc Hamilton</strong> revelan que el sóleo es un músculo singular que no utiliza de manera prioritaria glucógeno muscular local. En su lugar, se alimenta directamente de la glucosa y lípidos flotantes en la sangre.
            </p>
            <ul style="color:#94a3b8; font-size:0.9rem; margin-left:15px; margin-bottom:0; space-y-1;">
                <li><strong>Cero Fatiga:</strong> Fibras oxidativas lentas Tipo I. Puede contraerse durante horas.</li>
                <li><strong>Eficacia:</strong> Disminuye los picos de azúcar en sangre hasta un 52%.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        soleus_component_html = """
        <div style="background-color:#0f172a; border: 1px solid #1e293b; border-radius:0.75rem; padding:1rem; text-align:center; font-family:system-ui,sans-serif; color:#f8fafc;">
            <div style="margin:0 auto 0.5rem auto; height:100px; width:100%; max-width:240px; background:#020617; border-radius:0.5rem; border:1px solid #334155; display:flex; justify-content:center; align-items:center;">
                 <svg id="leg" viewBox="0 0 200 120" style="width:100%; height:100%;">
                     <line x1="10" y1="110" x2="190" y2="110" stroke="#475569" stroke-width="3" />
                     <path d="M 40 70 L 80 70 M 40 70 L 40 110" stroke="#334155" stroke-width="4" stroke-linecap="round" />
                     <line x1="75" y1="50" x2="125" y2="50" stroke="#94a3b8" stroke-width="8" stroke-linecap="round" />
                     <line id="shin" x1="125" y1="50" x2="125" y2="100" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round" />
                     <path id="foot" d="M 125 100 L 155 100" stroke="#10b981" stroke-width="6" stroke-linecap="round" />
                     <path id="muscle" d="M 125 60 Q 115 75, 125 90" stroke="#ef4444" stroke-width="4" fill="none" stroke-linecap="round" />
                 </svg>
            </div>
            <div style="display:flex; gap:10px; justify-content:center; align-items:center; margin-bottom:0.5rem;">
                 <button onclick="pushup()" style="background:#10b981; color:#020617; border:none; padding:8px 16px; border-radius:0.5rem; font-weight:900; font-size:0.9rem; cursor:pointer;">¡Elevar Talón!</button>
                 <div style="background:#020617; border:1px solid #334155; padding:4px 10px; border-radius:0.5rem; min-width:80px; text-align:left;">
                      <div style="font-size:0.55rem; color:#64748b; text-transform:uppercase; font-weight:bold;">Reps</div>
                      <div id="count" style="font-size:1.2rem; font-weight:900; color:#34d399;">0</div>
                 </div>
            </div>
            <div style="background:#020617; border:1px solid #1e293b; padding:8px 12px; border-radius:0.5rem; display:flex; justify-content:space-between; align-items:center; font-size:0.85rem;">
                 <span style="color:#94a3b8;">Glucosa reducida:</span>
                 <strong id="glucose" style="color:#34d399; font-size:1rem;">0.0 mg/dL</strong>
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
        components.html(soleus_component_html, height=240)

# --- DIAPOSITIVA 7: PILAR 4: DILUCIÓN Y VINAGRE ---
elif slide_idx == 6:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Pilar 4: Dilución e Inhibición Ácida de la Glucosa</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Mecanismos fisiológicos de control e hidratación</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
                <span style="color:#60a5fa; font-weight:900; font-size:0.8rem; tracking-wider; display:block; margin-bottom:3px;"><i class="fa-solid fa-filter"></i> CAPILARIDAD RENAL</span>
                <h4 style="font-size:1.35rem; font-weight:800; color:#fff; margin-bottom:8px;">Dilución por Hidratación</h4>
                <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.45; margin-bottom:10px;">
                    La deshidratación incrementa la densidad de glucosa en plasma. Beber agua pura aumenta el volumen plasmático, diluye la concentración de azúcar circulante y promueve la micción del exceso de carbohidratos a nivel renal.
                </p>
            </div>
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; color:#94a3b8; font-size:0.85rem;">
                ⚠️ <strong>Evitar:</strong> Jugos de fruta, zumos o refrescos. Su alto contenido de fructosa satura rápidamente el hígado.
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
                <span style="color:#10b981; font-weight:900; font-size:0.8rem; tracking-wider; display:block; margin-bottom:3px;"><i class="fa-solid fa-flask"></i> ÁCIDO ACÉTICO</span>
                <h4 style="font-size:1.35rem; font-weight:800; color:#fff; margin-bottom:8px;">Inhibición de la Enzima Amilasa</h4>
                <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.45; margin-bottom:10px;">
                    El vinagre de manzana o de sidra interrumpe temporalmente la descomposición de almidones complejos al neutralizar la alfa-amilasa. Esto frena en seco la conversión de la comida en glucosa simple.
                </p>
            </div>
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; color:#94a3b8; font-size:0.85rem;">
                🥗 <strong>Dosis:</strong> 1 cucharada sopera en un vaso de agua 15 min antes de comer carbohidratos. Sorbete para proteger esmalte.
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 8: PILAR 5: CONTROL DEL CORTISOL ---
elif slide_idx == 7:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Pilar 5: Optimización Hormonal (Cortisol y Sueño)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Controlando la gluconeogénesis hepática inducida por estrés</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 6])
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: center;">
            <h4 style="font-size:1.4rem; font-weight:800; color:#fff; margin-bottom:8px;">La Vía del Cortisol Oculta</h4>
            <p style="font-size:0.95rem; color:#cbd5e1; line-height:1.45; margin-bottom:10px;">
                El estrés prolongado eleva los niveles de cortisol circulante, una hormona de carácter hiperglucemiante. Esta ordena al hígado realizar gluconeogénesis, liberando glucosa constante a la sangre sin haber comido nada.
            </p>
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; color:#94a3b8; font-size:0.85rem;">
                💤 <strong>Higiene del Sueño:</strong> Dormir menos de 6 horas incrementa la resistencia periférica a la insulina al día siguiente en un 25%.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        breathing_component_html = """
        <div style="background-color:#0f172a; border: 1px solid #1e293b; border-radius:0.75rem; padding:1rem; text-align:center; font-family:system-ui,sans-serif; color:#f8fafc;">
            <div style="position:relative; width:100px; height:100px; margin:0.5rem auto; display:flex; justify-content:center; align-items:center;">
                 <div id="ring" style="position:absolute; width:100%; height:100%; background:rgba(16, 185, 129, 0.15); border: 2px solid rgba(16, 185, 129, 0.4); border-radius:50%; transform:scale(0.85); transition: all 1s ease-in-out;"></div>
                 <button id="btn" onclick="toggle()" style="position:absolute; width:65px; height:65px; background:#059669; color:#f8fafc; border:none; border-radius:50%; font-weight:900; font-size:0.75rem; cursor:pointer; z-index:10; box-shadow:0 5px 10px rgba(0,0,0,0.3);">INICIAR</button>
            </div>
            <div id="instruction" style="background:#020617; border:1px solid #1e293b; padding:8px; border-radius:0.5rem; font-size:0.8rem; min-height:40px; display:flex; align-items:center; justify-content:center; font-weight:600; color:#cbd5e1;">
                 Haga clic antes de las comidas principales para bloquear el cortisol de forma inmediata.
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
                         instr.innerText = "Ejercicio detenido. Presione para iniciar.";
                         return;
                     }
                     
                     btn.innerText = "DETENER";
                     btn.style.background = "#ef4444";
                     
                     let step = 0;
                     const run = () => {
                         if (!active) return;
                         if (step === 0) {
                             ring.style.transition = "all 4s ease-out";
                             ring.style.transform = "scale(1.4)";
                             ring.style.background = "rgba(16, 185, 129, 0.3)";
                             instr.innerHTML = "💨 INHALE profundamente por la nariz (4s)...";
                             step = 1;
                             interval = setTimeout(run, 4000);
                         } else if (step === 1) {
                             ring.style.transition = "all 0.1s";
                             ring.style.background = "rgba(245, 158, 11, 0.2)";
                             ring.style.borderColor = "rgba(245, 158, 11, 0.4)";
                             instr.innerHTML = "🛑 RETENGA el aire (7s)... Descomprimiendo cortisol.";
                             step = 2;
                             interval = setTimeout(run, 7000);
                         } else {
                             ring.style.transition = "all 8s ease-in-out";
                             ring.style.transform = "scale(0.85)";
                             ring.style.background = "rgba(59, 130, 246, 0.2)";
                             ring.style.borderColor = "rgba(59, 130, 246, 0.4)";
                             instr.innerHTML = "🌬️ EXHALE lentamente por la boca (8s)...";
                             step = 0;
                             interval = setTimeout(run, 8000);
                         }
                     };
                     run();
                 }
            </script>
        </div>
        """
        components.html(breathing_component_html, height=220)

# --- DIAPOSITIVA 9: ESTRATEGIA DE DECISIÓN: SEIS SOMBREROS ---
elif slide_idx == 8:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Estrategia de Decisión: Seis Sombreros de Pensamiento</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:10px;'>Análisis conductual multidimensional para la adopción de hábitos</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="medical-card" style="background:#ffffff; color:#020617; height:200px; display:flex; flex-direction:column; justify-content:center;">
            <span style="font-weight:950; font-size:0.9rem; block; color:#020617;"><i class="fa-solid fa-circle-info mr-1"></i> SOMBRERO BLANCO</span>
            <p style="font-size:0.8rem; margin-top:5px; line-height:1.4; color:#1e293b; margin-bottom:0;">
                <strong>Datos:</strong> El cambio de estilo de vida reduce el A1C entre 1% y 1.5% promedio, comparable al efecto de terapias médicas basales sin efectos adversos.
            </p>
        </div>
        
        <div class="medical-card" style="background:#f59e0b; color:#020617; height:200px; display:flex; flex-direction:column; justify-content:center; margin-top:10px;">
            <span style="font-weight:950; font-size:0.9rem; block; color:#020617;"><i class="fa-solid fa-sun mr-1"></i> SOMBRERO AMARILLO</span>
            <p style="font-size:0.8rem; margin-top:5px; line-height:1.4; color:#1e293b; margin-bottom:0;">
                <strong>Optimismo:</strong> Mayor agilidad mental, ahorro en medicamentos a largo plazo y protección celular cardiovascular sostenible de por vida.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="medical-card" style="background:#991b1b; color:#ffffff; height:200px; display:flex; flex-direction:column; justify-content:center;">
            <span style="font-weight:950; font-size:0.9rem; block; color:#fff;"><i class="fa-solid fa-heart mr-1"></i> SOMBRERO ROJO</span>
            <p style="font-size:0.8rem; margin-top:5px; line-height:1.4; color:#fee2e2; margin-bottom:0;">
                <strong>Emociones:</strong> Alivio de poder curarse de adentro hacia afuera, junto con el miedo natural a flaquear ante compromisos sociales o pereza.
            </p>
        </div>
        
        <div class="medical-card" style="background:#065f46; color:#ffffff; height:200px; display:flex; flex-direction:column; justify-content:center; margin-top:10px;">
            <span style="font-weight:950; font-size:0.9rem; block; color:#fff;"><i class="fa-solid fa-lightbulb mr-1"></i> SOMBRERO VERDE</span>
            <p style="font-size:0.8rem; margin-top:5px; line-height:1.4; color:#d1fae5; margin-bottom:0;">
                <strong>Creatividad:</strong> Gamificar las repeticiones del sóleo con sensores en la oficina, o escuchar sus audiolibros favoritos mientras camina después del almuerzo.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class="medical-card" style="background:#1e293b; color:#ffffff; height:200px; display:flex; flex-direction:column; justify-content:center;">
            <span style="font-weight:950; font-size:0.9rem; block; color:#94a3b8;"><i class="fa-solid fa-shield-halved mr-1"></i> SOMBRERO NEGRO</span>
            <p style="font-size:0.8rem; margin-top:5px; line-height:1.4; color:#cbd5e1; margin-bottom:0;">
                <strong>Riesgos:</strong> Posibilidad de abandono por falta de planificación o desorganización en cocina, o hipoglucemia si no se ajusta la medicación con el médico.
            </p>
        </div>
        
        <div class="medical-card" style="background:#1e3a8a; color:#ffffff; height:200px; display:flex; flex-direction:column; justify-content:center; margin-top:10px;">
            <span style="font-weight:950; font-size:0.9rem; block; color:#93c5fd;"><i class="fa-solid fa-crown mr-1"></i> SOMBRERO AZUL</span>
            <p style="font-size:0.8rem; margin-top:5px; line-height:1.4; color:#dbeafe; margin-bottom:0;">
                <strong>Dirección:</strong> Implementar un programa de 12 semanas y auditar de forma empírica el A1C basal mediante analítica a los 90 días exactos.
            </p>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 10: SIMULADOR DE REDUCCIÓN PREDICTIVA DE A1C (OPERADOR 'and' CORREGIDO) ---
elif slide_idx == 9:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Simulador de Reducción Predictiva de A1C</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Estime el impacto acumulativo de estructurar hábitos semanales</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 6])
    with col1:
        st.markdown("<div class='medical-card' style='height:100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.15rem; font-weight:800; color:#fff; margin-bottom:10px;'>Ajustes del Estilo de Vida</h4>", unsafe_allow_html=True)
        
        sc_seq = st.selectbox(
            "Secuenciación de Alimentos:",
            ["Nunca", "A veces", "Siempre (100%)"],
            index=2,
            key="calc_seq_slider"
        )
        sc_walk = st.selectbox(
            "Caminar después de comer:",
            ["No", "Sólo tras cena", "Almuerzo y Cena"],
            index=2,
            key="calc_walk_slider"
        )
        sc_sleep = st.selectbox(
            "Calidad y horas de sueño diario:",
            ["Regular (< 6h)", "Bueno (6-7h)", "Excelente (> 7.5h)"],
            index=1,
            key="calc_sleep_slider"
        )
        sc_acv = st.checkbox("Vinagre de sidra de manzana pre-comida", value=True, key="calc_acv_chk")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='text-align:center; height: 100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<span style='color:#64748b; font-weight:900; font-size:0.8rem; tracking-wider;'>PROYECCIÓN DE MEJORA METABÓLICA</span>", unsafe_allow_html=True)
        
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
            
        st.markdown(f"<h3 style='font-size:3.5rem; font-weight:900; color:#10b981; margin: 5px 0;'>-{predicted_reduction:.1f}% <span style='font-size:1.5rem; font-weight:400; color:#94a3b8;'>de A1C</span></h3>", unsafe_allow_html=True)
        
        feedback_text = ""
        # CORRECCIÓN DE SINTAXIS CLAVE: REEMPLAZO DE '&&' POR EL OPERADOR NATIVO 'and' DE PYTHON
        if predicted_reduction == 0:
            feedback_text = "Modifique los parámetros de la izquierda para evaluar cómo las elecciones de vida se acumulan en un efecto metabólico masivo en sangre."
        elif predicted_reduction > 0 and predicted_reduction <= 0.6:
            feedback_text = "🟢 Buen comienzo. Con este cambio metabólico reducirá notablemente el riesgo de picos bruscos post-comidas."
        elif predicted_reduction > 0.6 and predicted_reduction <= 1.2:
            feedback_text = "🔥 ¡Impacto Robusto! Esta reducción es comparable al efecto de un fármaco hipoglucemiante estándar."
        else:
            feedback_text = "👑 ¡Nivel Maestro! Con este nivel de optimización hormonal, alimenticia y física, su A1C retornará gradualmente a rangos estables de no-diabético."
            
        st.markdown(f"<div style='background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; color:#e2e8f0; font-size:0.9rem; min-height:60px; display:flex; align-items:center; justify-content:center; line-height:1.4;'>{feedback_text}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- DIAPOSITIVA 11: PLAN DE ACCIÓN DE 12 SEMANAS ---
elif slide_idx == 10:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Plan de Acción Estructurado de 12 Semanas</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Cronograma de introducción paulatina para garantizar la adherencia sin fatiga mental</p>", unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["Semanas 1-3", "Semanas 4-6", "Semanas 7-9", "Semanas 10-12"])
    
    with tab1:
        st.markdown("""
        <div class="medical-card" style="margin-top:10px;">
            <h4 style="font-size:1.3rem; font-weight:800; color:#fff; margin-bottom:10px;"><i class="fa-solid fa-baby mr-2 text-emerald-400"></i> Cimientos Metabólicos Básicos</h4>
            <ul style="color:#cbd5e1; font-size:0.95rem; space-y-2; leading-relaxed; margin-left:15px; margin-bottom:0;">
                <li>Beber un mínimo de 2.5 litros de agua pura al día de forma distribuida.</li>
                <li>Comenzar con la secuenciación estricta de alimentos en las dos comidas principales (vegetales primero).</li>
                <li>Incorporar 10 minutos de caminata de paso ligero inmediatamente tras finalizar el almuerzo.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with tab2:
        st.markdown("""
        <div class="medical-card" style="margin-top:10px;">
            <h4 style="font-size:1.3rem; font-weight:800; color:#fff; margin-bottom:10px;"><i class="fa-solid fa-arrow-up-right-dots mr-2 text-emerald-400"></i> Bloqueo Ácido y Fortalecimiento</h4>
            <ul style="color:#cbd5e1; font-size:0.95rem; space-y-2; leading-relaxed; margin-left:15px; margin-bottom:0;">
                <li>Añadir vinagre de sidra de manzana diluido en agua 15 minutos antes de la comida con más almidones.</li>
                <li>Estructurar el plato de comida bajo el método de 50% vegetales, 25% proteínas y 25% carbohidratos complejos.</li>
                <li>Aumentar a 15 minutos las caminatas posprandiales o realizar 30 repeticiones de Sóleo sentado en el escritorio.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with tab3:
        st.markdown("""
        <div class="medical-card" style="margin-top:10px;">
            <h4 style="font-size:1.3rem; font-weight:800; color:#fff; margin-bottom:10px;"><i class="fa-solid fa-dumbbell mr-2 text-emerald-400"></i> Sueño y Entrenamiento Muscular</h4>
            <ul style="color:#cbd5e1; font-size:0.95rem; space-y-2; leading-relaxed; margin-left:15px; margin-bottom:0;">
                <li>Establecer una rutina de sueño fija durmiendo un mínimo de 7 horas diarias.</li>
                <li>Ejecutar 2 sesiones de entrenamiento de fuerza por semana (pesos libres o calistenia) para expandir los canales GLUT4.</li>
                <li>Realizar respiraciones guiadas (4-7-8) antes de cenar para mitigar el cortisol.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with tab4:
        st.markdown("""
        <div class="medical-card" style="margin-top:10px;">
            <h4 style="font-size:1.3rem; font-weight:800; color:#fff; margin-bottom:10px;"><i class="fa-solid fa-gauge-high mr-2 text-emerald-400"></i> Consolidación y Auditoría Final</h4>
            <ul style="color:#cbd5e1; font-size:0.95rem; space-y-2; leading-relaxed; margin-left:15px; margin-bottom:0;">
                <li>Mantener los hábitos anteriores integrados de forma constante e intuitiva en la rutina laboral.</li>
                <li>Evaluar de forma regular la glucemia basal para medir empíricamente la estabilidad recuperada.</li>
                <li>Agendar análisis de sangre en laboratorio oficial para certificar el descenso final de su A1C tras los 90 días.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# --- DIAPOSITIVA 12: CONCLUSIÓN Y ACTIVACIÓN ---
elif slide_idx == 11:
    st.markdown("<h2 style='font-size:2.2rem; font-weight:900; margin-bottom:0px;'>Conclusiones y Siguientes Pasos</h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:1.05rem; color:#94a3b8; margin-bottom:15px;'>Su hoja de ruta personalizada hacia una remisión metabólica</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([7, 5])
    with col1:
        st.markdown("""
        <div class="medical-card" style="height:100%; display: flex; flex-direction: column; justify-content: center;">
            <span style="color:#10b981; font-weight:900; font-size:0.8rem; tracking-wider; display:block; margin-bottom:3px;"><i class="fa-solid fa-graduation-cap"></i> MENSAJE FINAL DEL COMITÉ</span>
            <h4 style="font-size:1.5rem; font-weight:800; color:#fff; margin-bottom:10px;">El Control Metabólico está en sus manos</h4>
            <p style="font-size:1rem; color:#cbd5e1; line-height:1.45; margin-bottom:12px;">
                Bajar el A1C no consiste en vivir a base de sacrificios constantes y restricciones extremas que arruinan la salud mental. Se trata de comprender las leyes de la bioquímica y la física de su organismo, y utilizarlas de forma estratégica en su rutina diaria de oficina.
            </p>
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #1e293b; color:#e2e8f0; font-size:0.9rem; line-height:1.4;">
                🚀 <strong>Regla de Oro:</strong> Empiece mañana mismo con la secuenciación de alimentos (vegetales primero) y active los talones sentado (Sóleo) para vaciar el torrente de azúcar circulante sin esfuerzo.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='medical-card medical-glow-green' style='text-align:center; height:100%; display: flex; flex-direction: column; justify-content: center;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-size:3rem; color:#10b981; margin-bottom:5px;'><i class='fa-solid fa-clipboard-list'></i></div>", unsafe_allow_html=True)
        st.markdown("<h4 style='font-size:1.3rem; font-weight:800; color:#fff; margin-bottom:5px;'>¿Preparado para arrancar?</h4>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:0.9rem; color:#94a3b8; margin-bottom:15px;'>Active su plan de 12 semanas para liberar globos de celebración en su navegador.</p>", unsafe_allow_html=True)
        
        if st.button("Activar Protocolo de 12 Semanas", key="activate_protocol_btn"):
            st.balloons()
            st.markdown("""
            <div style="background:#020617; padding:10px; border-radius:10px; border:1px solid #10b981; margin-top:10px; text-align:center;">
                <span style="color:#10b981; font-weight:900; font-size:0.95rem;">✨ PROTOCOLO ACTIVADO CON ÉXITO</span>
                <p style="font-size:0.8rem; color:#94a3b8; margin-top:3px; margin-bottom:0;">¡Felicidades por dar el paso definitivo hacia la normalización natural del A1C!</p>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# 7. BARRA DE NAVEGACIÓN UNIFICADA DE DIAPOSITIVAS AL PIE DE PÁGINA
st.markdown("<div style='margin-top: 10px; border-top: 1px solid #1e293b;'></div>", unsafe_allow_html=True)
footer_col1, footer_col2, footer_col3 = st.columns([3, 6, 3])

with footer_col1:
    if st.session_state.current_slide > 0:
        st.button("← Anterior", on_click=go_prev, key="footer_prev_btn_action")
    else:
        st.button("← Anterior", disabled=True, key="footer_prev_btn_disabled")

with footer_col2:
    st.markdown(f"""
    <div style='text-align:center; padding-top:10px; font-size:1rem; font-weight:700; color:#94a3b8;'>
        Diapositiva <span style='color:#10b981; font-size:1.2rem; font-weight:900;'>{st.session_state.current_slide + 1}</span> de {len(slides)}
    </div>
    """, unsafe_allow_html=True)

with footer_col3:
    if st.session_state.current_slide < len(slides) - 1:
        st.button("Siguiente →", on_click=go_next, key="footer_next_btn_action")
    else:
        st.button("Finalizar 🎉", on_click=go_next, disabled=True, key="footer_next_btn_disabled")
