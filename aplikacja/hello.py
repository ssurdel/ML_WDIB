# Importujemy Streamlit pod krótką nazwą st
import streamlit as st

st.title("Moja pierwsza aplikacja 👋")                         # duży nagłówek
st.write("Witaj! Ta strona to zwykły skrypt w Pythonie.")      # zwykły tekst

liczba = st.slider("Wybierz liczbę", 0, 100, 25)               # suwak: min 0, max 100, start 25
st.write("Kwadrat tej liczby to:", liczba ** 2)                 # wynik obliczeń
