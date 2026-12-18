import streamlit as st
import joblib

st.set_page_config(page_title="Détecteur de Spam", page_icon="📩")

# Charger le modèle une seule fois (mis en cache)
@st.cache_resource
def charger_modele():
    return joblib.load("model.joblib")

model = charger_modele()

# --- Interface ---
st.title("📩 Détecteur de SMS Spam")
st.write("Écrivez un message et le modèle vous dira s'il s'agit d'un **spam** ou non.")

message = st.text_area("Votre message :", placeholder="Ex : Congratulations! You won a free iPhone, call now...")

if st.button("Analyser", type="primary"):
    if message.strip() == "":
        st.warning("Veuillez saisir un message.")
    else:
        prediction = model.predict([message])[0]
        if prediction == 1:
            st.error("🚨 SPAM détecté !")
        else:
            st.success("✅ Message normal (pas un spam)")

st.caption("Modèle : TF-IDF + Linear SVM — entraîné sur le dataset SMS Spam Collection")
