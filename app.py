import streamlit as st
import random

st.set_page_config(page_title="Práctica de Ecuaciones", page_icon="🧠")

st.title("🧠 Práctica de Ecuaciones de Primer Grado")

# Función para generar ecuación
def generar_ecuacion():
    a = random.randint(1, 10)
    x = random.randint(1, 10)
    b = random.randint(1, 10)
    c = a * x + b
    return a, b, c, x

# Inicializar estado
if "ecuacion" not in st.session_state:
    st.session_state.ecuacion = generar_ecuacion()
    st.session_state.mensaje = ""

a, b, c, solucion = st.session_state.ecuacion

# Mostrar ecuación
st.subheader(f"Resuelve: {a}x + {b} = {c}")

# Input usuario
respuesta = st.number_input("Tu respuesta para x:", step=1)

# Botón verificar
if st.button("Verificar respuesta"):
    if respuesta == solucion:
        st.success("¡Correcto! 🎉")
        st.balloons()  # Animación
    else:
        st.error(f"Incorrecto 😢. La respuesta correcta es {solucion}")

# Botón nuevo ejercicio
if st.button("Nuevo ejercicio"):
    st.session_state.ecuacion = generar_ecuacion()
    st.experimental_rerun()
