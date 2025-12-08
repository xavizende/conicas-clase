import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Configuración de la página
st.set_page_config(page_title="Entrenador de Cónicas", layout="wide")

st.title("📐 Laboratorio de Cónicas: Parábola y Circunferencia")
st.markdown("""
Esta herramienta te ayudará a visualizar cómo cambian las gráficas al modificar sus parámetros.
Los colores en el texto coinciden con los elementos en la gráfica para facilitar el estudio.
""")

# --- BARRA LATERAL (Menú) ---
tema = st.sidebar.radio("Selecciona el Modo de Estudio:", 
                        ["Circunferencia", "Parábola", "Modo Examen (Práctica)"])

def configurar_grafica(ax, titulo):
    """Configuración estándar para que la gráfica se vea bonita y cuadrada"""
    ax.set_aspect('equal')
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.axhline(0, color='black', linewidth=1)
    ax.axvline(0, color='black', linewidth=1)
    ax.set_title(titulo)
    ax.set_xlabel("Eje X")
    ax.set_ylabel("Eje Y")

# --- MÓDULO PARÁBOLA (CORREGIDO: TEXTO VISIBLE) ---
if tema == "Parábola":
    st.header("🧲 La Parábola")
    
    col_input, col_graph = st.columns([1, 2])
    
    with col_input:
        st.subheader("Configuración")
        orientacion = st.selectbox("Orientación", ["Vertical (Abre arriba/abajo)", "Horizontal (Abre derecha/izquierda)"])
        h = st.number_input("Vértice h (X)", value=0.0, step=1.0)
        k = st.number_input("Vértice k (Y)", value=0.0, step=1.0)
        p = st.number_input("Parámetro p (Distancia focal)", value=1.0, step=0.1)
        
        if p == 0:
            st.error("El parámetro 'p' no puede ser 0.")
            p = 0.1 

        st.markdown("---")
        st.write("🔍 **Control de Visualización (Zoom)**")
        zoom_nivel = st.slider("Escala de la gráfica", 
                               min_value=1.0, max_value=40.0, value=10.0, step=0.5)
        
        st.markdown("---")
        st.subheader("📊 Análisis de Elementos")
        
        # Cálculos de puntos clave
        lado_recto_long = abs(4*p)
        dist_extremo = abs(2*p)
        
        if orientacion.startswith("Vertical"):
            foco_x, foco_y = h, k + p
            directriz_val = k - p
            p1_x, p1_y = h - dist_extremo, foco_y
            p2_x, p2_y = h + dist_extremo, foco_y
            
            txt_directriz = f"y = {directriz_val:.2f}"
            ecuacion_latex = f"(x - ({h}))^2 = {4*p:.2f}(y - ({k}))"
        else:
            foco_x, foco_y = h + p, k
            directriz_val = h - p
            p1_x, p1_y = foco_x, k - dist_extremo
            p2_x, p2_y = foco_x, k + dist_extremo
            
            txt_directriz = f"x = {directriz_val:.2f}"
            ecuacion_latex = f"(y - ({k}))^2 = {4*p:.2f}(x - ({h}))"

        # Mostrar ecuación
        st.latex(ecuacion_latex)

        # --- CORRECCIÓN AQUÍ: Agregamos 'color: #000000' ---
        st.markdown(f"""
        <div style="background-color: #f0f2f6; padding: 10px; border-radius: 5px; color: #000000;">
            <p style="margin: 5px 0;">🔹 <b>Parámetro p:</b> {p:.2f}</p>
            <p style="color: #d35400; margin: 5px 0;">🟧 <b>Directriz:</b> {txt_directriz}</p>
            <p style="color: #008000; margin: 5px 0;">🟩 <b>Lado Recto (Longitud):</b> {lado_recto_long:.2f}</p>
            <p style="margin: 5px 0;">📍 <b>Puntos de intersección (Lado Recto):</b><br>
            &nbsp;&nbsp;&nbsp; P1: ({p1_x:.2f}, {p1_y:.2f}) <br>
            &nbsp;&nbsp;&nbsp; P2: ({p2_x:.2f}, {p2_y:.2f})</p>
        </div>
        """, unsafe_allow_html=True)

    with col_graph:
        fig, ax = plt.subplots()
        rango_calc = zoom_nivel  
        
        if orientacion.startswith("Vertical"):
            x = np.linspace(h - rango_calc, h + rango_calc, 400)
            y = ((x - h)**2) / (4 * p) + k
            
            ax.plot(x, y, color='purple', linewidth=2, label='Parábola')
            ax.axhline(directriz_val, color='#d35400', linestyle='-.', linewidth=1.5, label=f'Directriz {txt_directriz}')
            ax.plot([p1_x, p2_x], [foco_y, foco_y], color='green', linestyle='--', linewidth=2, label='Lado Recto')
            
        else:
            y = np.linspace(k - rango_calc, k + rango_calc, 400)
            x = ((y - k)**2) / (4 * p) + h
            
            ax.plot(x, y, color='purple', linewidth=2, label='Parábola')
            ax.axvline(directriz_val, color='#d35400', linestyle='-.', linewidth=1.5, label=f'Directriz {txt_directriz}')
            ax.plot([foco_x, foco_x], [p1_y, p2_y], color='green', linestyle='--', linewidth=2, label='Lado Recto')

        ax.plot(h, k, 'go', label='Vértice (V)', markersize=8) 
        ax.plot(foco_x, foco_y, 'ro', label='Foco (F)', markersize=6)
        ax.plot([p1_x, p2_x], [p1_y, p2_y], 'k.', markersize=10, label='Extremos LR')

        configurar_grafica(ax, "Gráfica de la Parábola")
        
        ax.set_xlim(h - zoom_nivel, h + zoom_nivel)
        ax.set_ylim(k - zoom_nivel, k + zoom_nivel)
        
        ax.legend(loc='upper left', bbox_to_anchor=(1, 1), fontsize='small')
        st.pyplot(fig)

# --- MÓDULO CIRCUNFERENCIA ---
elif tema == "Circunferencia":
    st.header("⚪ La Circunferencia")
    
    col_input, col_graph = st.columns([1, 2])
    
    with col_input:
        st.subheader("Parámetros")
        h = st.number_input("Coordenada h (Centro X)", value=0.0, step=1.0)
        k = st.number_input("Coordenada k (Centro Y)", value=0.0, step=1.0)
        r = st.slider("Radio (r)", 0.5, 10.0, 5.0)
        
        st.info("💡 **Recuerda:** La ecuación es $(x-h)^2 + (y-k)^2 = r^2$")
        st.latex(f"(x - ({h}))^2 + (y - ({k}))^2 = {r**2:.2f}")

    with col_graph:
        fig, ax = plt.subplots()
        
        theta = np.linspace(0, 2*np.pi, 200)
        x = h + r * np.cos(theta)
        y = k + r * np.sin(theta)
        
        ax.plot(x, y, label=f'Radio = {r}', color='blue', linewidth=2)
        ax.plot(h, k, 'ro', label='Centro (h,k)') 
        
        limite = max(abs(h), abs(k)) + r + 2
        ax.set_xlim(-limite, limite)
        ax.set_ylim(-limite, limite)
        
        configurar_grafica(ax, "Gráfica de la Circunferencia")
        ax.legend()
        st.pyplot(fig)


# --- MÓDULO EXAMEN ---
elif tema == "Modo Examen (Práctica)":
    st.header("📝 Autoevaluación")
    st.write("Resuelve el problema y luego presiona 'Mostrar Respuesta' para verificar.")
    
    tipo_quiz = st.selectbox("¿Qué quieres practicar?", ["Ecuación de Circunferencia", "Elementos de Parábola"])
    
    if st.button("Generar Nuevo Problema"):
        st.session_state.h_quiz = np.random.randint(-5, 5)
        st.session_state.k_quiz = np.random.randint(-5, 5)
        st.session_state.r_quiz = np.random.randint(1, 8)
        st.session_state.p_quiz = np.random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        st.session_state.mostrar = False

    if 'h_quiz' not in st.session_state:
        st.session_state.h_quiz = 2
        st.session_state.k_quiz = -3
        st.session_state.r_quiz = 4
        st.session_state.p_quiz = 2
        st.session_state.mostrar = False

    st.markdown("---")
    
    if tipo_quiz == "Ecuación de Circunferencia":
        st.subheader(f"Encuentra la ecuación de la circunferencia con:")
        st.write(f"**Centro:** ({st.session_state.h_quiz}, {st.session_state.k_quiz})")
        st.write(f"**Radio:** {st.session_state.r_quiz}")
        
        if st.checkbox("Mostrar Respuesta"):
            h, k, r = st.session_state.h_quiz, st.session_state.k_quiz, st.session_state.r_quiz
            st.success(f"Ecuación: $(x - ({h}))^2 + (y - ({k}))^2 = {r**2}$")
            
    elif tipo_quiz == "Elementos de Parábola":
        h, k, p = st.session_state.h_quiz, st.session_state.k_quiz, st.session_state.p_quiz
        ecuacion = f"(x - ({h}))^2 = {4*p}(y - ({k}))"
        
        st.subheader("Dada la siguiente parábola vertical:")
        st.latex(ecuacion)
        st.write("Encuentra las coordenadas del Foco.")
        
        if st.checkbox("Mostrar Respuesta"):
            foco_y = k + p
            st.success(f"Foco: ({h}, {foco_y})")
            st.info(f"Pista: Vértice=({h},{k}), p={p}. Al ser vertical sumamos p a la Y.")