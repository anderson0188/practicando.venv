import streamlit as st

age = st.slider("How old are you?", 1, 100, 1)

st.metric(label="Edad", value=age)