# archivo: portada_tienda.py

import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Tienda Online - Proyecto Integrador",
    page_icon="🛒",
    layout="centered"
)

# Título principal
st.title("🛒 Bienvenido a Mi Tienda Online")

# Imagen de portada (puedes reemplazar con tu propia imagen)
st.image("https://images.unsplash.com/photo-1606813902969-2e761d7b5b56?auto=format&fit=crop&w=800&q=80", 
         caption="¡Explora nuestros productos!", use_column_width=True)

# Descripción del proyecto
st.markdown("""
Bienvenido al **Proyecto Integrador de Tienda Online**.  
Aquí podrás explorar nuestros productos, agregarlos al carrito y realizar tus compras de manera sencilla y segura.
""")

# Botón para entrar a la tienda
if st.button("➡️ Ir a la tienda"):
    st.success("¡Redirigiendo a la tienda... (aquí iría la lógica de navegación a otra página)!")

# Información adicional opcional
st.info("Proyecto realizado por: Tu Nombre")