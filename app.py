import streamlit as st

# Configuration de la page pour un look moderne
st.set_page_config(page_title="Coach Sport & Santé", page_icon="🏃‍♂️", layout="wide")

# --- BANNIÈRE PRINCIPALE ---
st.title("🏋️‍♂️ PulseHealth : Ton Compagnon Sport & Société")
st.write("L'application citoyenne pour bouger en toute sécurité selon ta forme.")
st.write("---")

# --- BARRE LATÉRALE (Menu de gauche) ---
st.sidebar.header("👤 Ton Profil")
age = st.sidebar.slider("Quel est ton âge ?", 15, 90, 30)
niveau = st.sidebar.radio("Niveau sportif :", ["Débutant", "Intermédiaire", "Confirmé"])

st.sidebar.write("---")
st.sidebar.header("🚨 État de forme")
douleur = st.sidebar.selectbox(
    "Où as-tu mal aujourd'hui ?",
    ["Nulle part", "Aux genoux", "Au dos", "Fatigue générale"]
)

# --- CORPS PRINCIPAL (Organisation en Onglets) ---
onglet1, onglet2, onglet3 = st.tabs(["📋 Mon Programme", "📈 Objectifs Santé", "⏱️ Chrono Coach"])

with onglet1:
    st.header("📋 Séance personnalisée du jour")
    
    # Section Genoux + Âge
    if douleur == "Aux genoux" and age > 60:
        st.warning("⚠️ **Alerte Articulations (Profil Sénior)**")
        st.info("💡 **Exercice conseillé :** 15 min de pédalage très doux assis ou gym aquatique légère. Objectif : Zéro impact.")
        
    elif douleur == "Aux genoux" and age <= 60:
        st.warning("⚠️ **Alerte Articulations**")
        st.info("💡 **Exercice conseillé :** 20 min de vélo d'appartement sans résistance ou natation (crawl). Évite la course.")

    # Section Dos
    elif douleur == "Au dos":
        st.warning("⚠️ **Alerte Colonne Vertébrale**")
        st.info("💡 **Exercice conseillé :** 15 min de marche active ou étirements doux du bassin (posture du chat). Pas de sauts.")

    # Section Fatigue
    elif douleur == "Fatigue générale":
        st.error("🔋 **Batterie Faible**")
        st.info("💡 **Exercice conseillé :** 20 min de marche lente en extérieur ou séance de cohérence cardiaque pour s'oxygéner.")

    # Section En Forme (Filtre par Niveau)
    else:
        st.success("✅ **Indicateurs au Vert : Pleine Forme !**")
        if niveau == "Débutant":
            st.info("💡 **Exercice conseillé :** 15 min de renforcement musculaire léger (squats doux, pompes au mur).")
        elif niveau == "Intermédiaire":
            st.info("💡 **Exercice conseillé :** 30 min de renforcement général ou un jogging à rythme modéré.")
        elif niveau == "Confirmé":
            st.info("💡 **Exercice conseillé :** 45 min de circuit-training intensif (burpees, fentes, gainage).")

with onglet2:
    st.header("📈 Repères de Santé Publique")
    st.write("Voici les recommandations de l'OMS pour la santé de la société :")
    
    # Création de 3 jolies cartes d'indicateurs (colonnes)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Pas quotidiens recommandés", value="10 000", delta="+1 500 si sédentaire")
    with col2:
        st.metric(label="Activité Cardio / semaine", value="150 min", delta="Minimum")
    with col3:
        st.metric(label="Hydratation cible", value="2 Litres", delta="Par jour")

with onglet3:
    st.header("⏱️ Le Chrono du Compteur")
    st.write("Lance ton minuteur une fois ta séance commencée !")
    temps = st.number_input("Règle le temps de ta séance (en minutes) :", 1, 60, 15)
    if st.button("🚀 Démarrer la séance"):
        st.success(f"C'est parti pour {temps} minutes d'effort ! Reste à l'écoute de ton corps.")