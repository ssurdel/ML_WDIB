# ============================================================
#  Kalkulator kosztów ubezpieczenia – wersja z modelem ML
#  Uruchomienie (z głównego folderu repozytorium):  streamlit run aplikacja/app.py
# ============================================================
from pathlib import Path

import pandas as pd
import streamlit as st
from pycaret.regression import load_model, predict_model

# Ustawienia strony – musi być pierwszym poleceniem st
st.set_page_config(page_title="Kalkulator kosztów ubezpieczenia")

# Folder, w którym leży ten plik – model znajdziemy niezależnie od tego, skąd uruchomimy aplikację
APP_DIR = Path(__file__).parent


@st.cache_resource  # wczytaj model tylko RAZ i trzymaj go w pamięci podręcznej (cache)
def get_model():
    return load_model(str(APP_DIR / 'regression_model'))


def predict(model, df):
    """Zwraca przewidywany koszt dla pierwszego wiersza tabeli df."""
    predictions = predict_model(model, data=df)
    return predictions['prediction_label'][0]


model = get_model()

st.title("💰 Kalkulator kosztów ubezpieczenia")
st.markdown("Wpisz swoje dane, a model uczenia maszynowego (Gradient Boosting, PyCaret) przewidzi "
            "**roczny koszt ubezpieczenia zdrowotnego**. Aplikacja z kursu *Praktyczny Machine Learning z PyCaret*.")

# --- Formularz ---
form = st.form("charges")
age = form.number_input("Wiek", min_value=18, max_value=64, value=30)
sex = form.radio("Płeć", ["Mężczyzna", "Kobieta"])
bmi = form.number_input("BMI (wskaźnik masy ciała)", min_value=15.0, max_value=55.0, value=25.0, step=0.1)
children = form.slider("Liczba dzieci", min_value=0, max_value=5, value=0)
region = form.selectbox("Region USA", ["southwest", "southeast", "northwest", "northeast"])
smoker = form.checkbox("Palę papierosy")
submitted = form.form_submit_button("Oblicz koszt")

# --- Dane z formularza -> jeden wiersz w formacie danych treningowych ---
input_df = pd.DataFrame([{
    'age': age,
    'sex': 'male' if sex == 'Mężczyzna' else 'female',
    'bmi': bmi,
    'children': children,
    'smoker': 'yes' if smoker else 'no',
    'region': region,
}])

# --- Po kliknięciu przycisku: predykcja modelem i wynik na stronie ---
if submitted:
    out = predict(model, input_df)
    st.success(f"Przewidywany roczny koszt ubezpieczenia: **{out:,.2f} $**")
if submitted:
    if out > 13270.422265:
        st.warning(f"Twój przewidywany koszt, {out}, jest wyższy od średniej")
    else:
        st.info(f"Twój przewidywany koszt, {out}, jest niewiększy od średniej")
