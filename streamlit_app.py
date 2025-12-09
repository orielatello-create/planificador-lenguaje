import streamlit as st
import pandas as pd

# 1. CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(page_title="Planificador Lengua y Literatura", page_icon="📚", layout="centered")

# Estilos visuales
st.markdown("""
<style>
    .big-font { font-size:20px !important; }
    .stSelectbox label { font-size: 18px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Título
st.title("📚 Planificador: Lengua y Literatura")
st.markdown("### Generador de Clases basado en el Currículum Nacional (3° y 4° Medio)")
st.divider()

# 2. BASE DE DATOS (Aquí están tus programas de estudio)
data = {
    'Curso': [
        '3° Medio', '3° Medio', '3° Medio', '3° Medio', '3° Medio', '3° Medio', '3° Medio', '3° Medio', '3° Medio', 
        '4° Medio', '4° Medio', '4° Medio', '4° Medio', '4° Medio', '4° Medio', '4° Medio', '4° Medio', '4° Medio'
    ],
    'Unidad': [
        'Unidad 1: Diálogo y efecto estético', 'Unidad 1: Diálogo y efecto estético', 
        'Unidad 2: Elaborar interpretaciones', 'Unidad 2: Elaborar interpretaciones', 'Unidad 2: Elaborar interpretaciones',
        'Unidad 3: Análisis crítico digital', 'Unidad 3: Análisis crítico digital', 'Unidad 3: Análisis crítico digital',
        'Unidad 4: Evaluar y producir géneros', 'Unidad 4: Evaluar y producir géneros',
        'Unidad 1: Comparando lecturas', 'Unidad 1: Comparando lecturas',
        'Unidad 2: Interpretaciones colaborativas', 'Unidad 2: Interpretaciones colaborativas',
        'Unidad 3: Análisis crítico de discursos', 'Unidad 3: Análisis crítico de discursos',
        'Unidad 4: Escritura y participación social', 'Unidad 4: Escritura y participación social'
    ],
    'OA': [
        'OA 2', 'OA 8', 'OA 1', 'OA 6', 'OA 9', 'OA 3', 'OA 4', 'OA 5', 'OA 5', 'OA 7',
        'OA 1', 'OA 8', 'OA 2', 'OA 7', 'OA 3', 'OA 4', 'OA 5', 'OA 6'
    ],
    'Descripción': [
        'Reflexionar sobre el efecto estético de las obras leídas y cómo dialogan con experiencias personales.',
        'Dialogar argumentativamente para construir y ampliar ideas en torno a interpretaciones.',
        'Formular interpretaciones surgidas de análisis literarios y relaciones intertextuales.',
        'Producir textos orales, escritos o audiovisuales coherentes y cohesionados.',
        'Investigar sobre diversos temas para enriquecer lecturas y análisis.',
        'Analizar críticamente textos de diversos géneros no literarios (audiovisuales, orales, escritos).',
        'Analizar críticamente géneros discursivos en comunidades digitales (RRSS, foros, etc).',
        'Evaluar los recursos lingüísticos y no lingüísticos al comprender textos.',
        'Evaluar los recursos lingüísticos y no lingüísticos (revisión y producción).',
        'Usar recursos lingüísticos y no lingüísticos al producir textos (posicionamiento).',
        'Formular interpretaciones de obras comparando contextos de producción y efecto estético.',
        'Investigar sobre diversos temas seleccionando fuentes válidas y confiables.',
        'Proponer distintas interpretaciones para una obra literaria fundamentando con evidencia.',
        'Dialogar argumentativamente para construir ideas en torno a interpretaciones literarias.',
        'Evaluar críticamente textos de diversos géneros no literarios (intenciones, veracidad).',
        'Evaluar recursos lingüísticos y no lingüísticos y su incidencia en el posicionamiento.',
        'Producir textos coherentes para comunicar análisis, posturas y explorar creativamente.',
        'Usar recursos lingüísticos y no lingüísticos al producir textos (roles y actitudes).'
    ]
}

df = pd.DataFrame(data)

# 3. INTERFAZ (LOS MENÚS DESPLEGABLES)

# Selección de Curso
curso_selec = st.selectbox("1️⃣ Selecciona el Curso:", df['Curso'].unique())

# Filtrar Unidades según el curso
unidades_disponibles = df[df['Curso'] == curso_selec]['Unidad'].unique()
unidad_selec = st.selectbox("2️⃣ Selecciona la Unidad:", unidades_disponibles)

# Filtrar OAs según curso y unidad
oas_disponibles = df[(df['Curso'] == curso_selec) & (df['Unidad'] == unidad_selec)]['OA'].unique()
oa_selec = st.selectbox("3️⃣ Selecciona el Objetivo de Aprendizaje (OA):", oas_disponibles)

# Obtener descripción automática
desc_oa = df[(df['Curso'] == curso_selec) & (df['Unidad'] == unidad_selec) & (df['OA'] == oa_selec)]['Descripción'].iloc[0]

# Mostrar la selección en un cuadro bonito
st.success(f"**Has seleccionado:** {curso_selec} | {unidad_selec}")
st.info(f"📌 **{oa_selec}:** {desc_oa}")

st.divider()

# 4. BOTÓN GENERADOR
st.subheader("🚀 Generar tu Planificación")
st.write("Copia el siguiente texto y pégalo en ChatGPT para obtener tu clase lista:")

# El Prompt Mágico
prompt = f"""
Actúa como un profesor experto de Lengua y Literatura en Chile. 
Diseña una planificación de clase detallada de 90 minutos.

DATOS DE LA CLASE:
- Curso: {curso_selec}
- Unidad: {unidad_selec}
- Objetivo de Aprendizaje (OA): {oa_selec}
- Descripción del OA: "{desc_oa}"

REQUISITOS:
1. INICIO (15 min): Actividad de enganche o activación de conocimientos previos.
2. DESARROLLO (55 min): Actividad práctica y modelaje docente.
3. CIERRE (20 min): Metacognición o ticket de salida.
4. Incluye una sugerencia de instrumento de evaluación formativa.
"""

st.code(prompt, language='text')

if st.button("¡Ya copié el texto!"):
    st.balloons()
    st.success("¡Excelente! Ahora pégalo en tu IA favorita.")
