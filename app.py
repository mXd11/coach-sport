import streamlit as st
import time

# Configuration de la page pour un rendu sombre et pro
st.set_page_config(page_title="PulseHealth - Programme Sur-Mesure", page_icon="🏋️‍♂️", layout="wide")

# ---- APPLICATION DU THEME DE COULEURS ----
st.markdown("""
    <style>
    /* Changement de la couleur de fond générale */
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    /* Personnalisation des cartes de métriques */
    div[data-testid="stMetricValue"] {
        color: #11caa0 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- INITIALISATION DE LA MÉMOIRE DE L'APPLI (SESSION STATE) ---
if "chrono_start" not in st.session_state:
    st.session_state.chrono_start = None
if "seance_en_cours" not in st.session_state:
    st.session_state.seance_en_cours = False

# --- BARRE LATÉRALE : PARAMÈTRES DU PROFIL ---
st.sidebar.header("👤 Configuration du profil")
age = st.sidebar.slider("Ton âge", 15, 95, 30)
niveau = st.sidebar.radio("Niveau sportif", ["Débutant", "Intermédiaire", "Confirmé"])

st.sidebar.write("---")
st.sidebar.header("🚨 État de Santé")
douleur = st.sidebar.selectbox(
    "As-tu une douleur ?",
    ["Aucun", "Aux genoux", "Au dos", "Aux épaules", "Fatigue générale"]
)

muscle_cible = st.sidebar.selectbox(
    "Muscle à travailler aujourd'hui",
    ["Quadriceps (Jambes)", "Pectoraux", "Dos", "Abdominaux"]
)

st.sidebar.write("---")
st.sidebar.header("⚖️ Morphologie")
poids = st.sidebar.number_input("Ton poids (en kg)", min_value=30, max_value=200, value=75)
taille = st.sidebar.number_input("Ta taille (en cm)", min_value=120, max_value=220, value=175)

# Calcul automatique de l'IMC
imc = poids / ((taille / 100) ** 2)

# --- CONFIGURATION DYNAMIQUE DES SÉRIES ET REPS SELON LE NIVEAU ---
if niveau == "Débutant":
    series, reps, recup, recup_secondes = 3, "10 répétitions (Charge légère)", "2 min", 120
    statut_style = "Facile - Apprentissage du mouvement"
elif niveau == "Intermédiaire":
    series, reps, recup, recup_secondes = 4, "12 répétitions (Charge modérée)", "1 min 30", 90
    statut_style = "Intermédiaire - Recherche d'intensité"
else:  # Confirmé
    series, reps, recup, recup_secondes = 5, "15 répétitions (Charge lourde)", "1 min", 60
    statut_style = "Avancé - Intensité maximale"


# --- CORPS PRINCIPAL DE L'APPLICATION ---
st.title("🏋️‍♂️ PulseHealth : Ton Programme Sur-Mesure")
st.write(f"Conseils adaptés pour un profil de **{age} ans** • Niveau **{niveau}** • IMC **{imc:.1f}**")
st.write("---")

# Création des 3 onglets principaux
tab1, tab2, tab3 = st.tabs(["💪 Ma Séance", "🛌 Rétablissement & Conseils", "📊 Outils Santé"])

# ==========================================
# ONGLET 1 : LA SÉANCE PERSONNALISÉE
# ==========================================
with tab1:
    st.header(f"🎯 Séance ciblée : {muscle_cible}")
    
    # --- INTERACTION : CHRONO DE SÉANCE ---
    st.subheader("⏱️ Contrôle de la séance")
    c1, c2 = st.columns(2)
    
    with c1:
        if st.button("🚀 Commencer ma séance", use_container_width=True):
            st.session_state.chrono_start = time.time()
            st.session_state.seance_en_cours = True

    with c2:
        if st.button("🛑 Arrêter / Terminer la séance", use_container_width=True):
            if st.session_state.seance_en_cours and st.session_state.chrono_start:
                temps_total = time.time() - st.session_state.chrono_start
                minutes = int(temps_total // 60)
                secondes = int(temps_total % 60)
                st.success(f"🏆 Séance terminée avec succès en **{minutes} min {secondes} sec** ! Bien joué !")
                st.balloons()
                st.session_state.seance_en_cours = False
                st.session_state.chrono_start = None
            else:
                st.warning("Tu n'as pas encore lancé de séance.")

    # Zone d'affichage dynamique pour le chrono en cours
    placeholder_chrono = st.empty()
    if st.session_state.seance_en_cours and st.session_state.chrono_start:
        temps_actuel = int(time.time() - st.session_state.chrono_start)
        placeholder_chrono.info(f"⏱️ Chrono de séance actif : **{temps_actuel // 60} min {temps_actuel % 60} sec**")

    st.write("---")

    col1, col2 = st.columns([1.5, 1])
    
    with col1:
        # 🟢 LOGIQUE 1 : QUADRICEPS (5 EXERCICES)
        if muscle_cible == "Quadriceps (Jambes)":
            if douleur == "Aux genoux":
                st.error("🚨 **Alerte Genou détectée : Programme adapté (Isométrique)**")
                exercices = [
                    ("1. Leg Extension Isométrique", "Assis, lève les jambes à l'horizontale et maintiens la position haute bloquée pendant 20 secondes."),
                    ("2. Chaise contre le mur", "Dos au mur, fléchis les genoux à 90° et maintiens la position sans bouger."),
                    ("3. Squat partiel sur boîte", "Descends doucement jusqu'à effleurer une chaise avec tes fesses, puis remonte."),
                    ("4. Élévation de jambe tendue au sol", "Allongé sur le dos, lève une jambe tendue à 45° et contrôle la descente."),
                    ("5. Pont fessier (Glute Bridge)", "Allongé au sol, pousse sur tes talons pour lever le bassin et contracter le haut des cuisses.")
                ]
            else:
                st.success("✅ **Profil optimal pour le bas du corps**")
                exercices = [
                    ("1. Goblet Squat (Haltère ou Barre)", "Effectue une flexion complète en gardant le dos bien droit et les talons ancrés au sol."),
                    ("2. Fentes avant aux haltères", "Fais un grand pas en avant, descends le genou arrière près du sol, puis pousse pour revenir."),
                    ("3. Leg Press (Presse à cuisses)", "Pousse la plateforme en contrôlant la descente. Ne verrouille pas les genoux en haut."),
                    ("4. Leg Extension à la machine", "Exécute une extension complète pour contracter intensément le haut de tes quadriceps."),
                    ("5. Squat bulgare", "Pose un pied en arrière sur un banc et effectue des flexions sur une seule jambe.")
                ]

        # 🔵 LOGIQUE 2 : PECTORAUX (5 EXERCICES)
        elif muscle_cible == "Pectoraux":
            if douleur == "Aux épaules":
                st.error("🚨 **Alerte Épaule détectée : Programme adapté (Amplitude sécurisée)**")
                exercices = [
                    ("1. Écarteurs au sol (Floor Flyes)", "Allongé directement par terre, le sol bloque tes coudes pour empêcher de trop étirer l'épaule."),
                    ("2. Développé Couché au sol (Floor Press)", "Allongé au sol avec des haltères, descends jusqu'à toucher par terre, puis pousse."),
                    ("3. Pompes sur les genoux", "Garde les coudes proches du corps pour réduire la tension sur l'avant de l'épaule."),
                    ("4. Écarteurs à la poulie haute", "Ramène les mains vers le bas devant toi en contractant le bas des pectoraux."),
                    ("5. Pull-over léger", "Allongé sur un banc, amène un haltère derrière ta tête bras presque tendus en contrôlant.")
                ]
            else:
                st.success("✅ **Profil optimal pour les Pectoraux**")
                exercices = [
                    ("1. Développé Couché (Barre ou Haltères)", "Descends la charge au niveau du milieu de la poitrine, puis pousse de manière explosive."),
                    ("2. Développé Incliné aux haltères", "Ajuste le banc à 30° pour cibler spécifiquement le haut des pectoraux."),
                    ("3. Écarteurs sur banc plat", "Ouvre grand les bras en contrôlant la descente pour étirer les fibres musculaires."),
                    ("4. Pompes classiques au sol", "Corps aligné comme une planche, descends la poitrine au ras du sol puis repousse."),
                    ("5. Dips aux barres parallèles", "Penche légèrement le buste en avant pendant la descente pour engager au maximum les pectoraux.")
                ]

        # 🟡 LOGIQUE 3 : DOS (5 EXERCICES)
        elif muscle_cible == "Dos":
            if douleur == "Au dos":
                st.error("🚨 **Alerte Colonne Vertébrale : Programme adapté (Pas de charge sur les lombaires)**")
                exercices = [
                    ("1. Tirage vertical assis", "Reste bien droit, amène la barre au niveau de la clavicule sans cambrer le dos."),
                    ("2. Tractions assistées (Machine ou élastique)", "Tracte ton corps vers le haut en ouvrant bien la poitrine."),
                    ("3. Tirage horizontal poitrine soutenu", "Le buste collé contre le support de la machine, tire les poignées en serrant les omoplates."),
                    ("4. Tirage visage (Face Pull)", "À la poulie haute, tire la corde vers ton nez pour renforcer le haut du dos."),
                    ("5. Extension lombaire au sol (Superman)", "Allongé sur le ventre, décolle légèrement la poitrine du sol pendant 2 secondes.")
                ]
            else:
                st.success("✅ **Profil optimal pour le Dos**")
                exercices = [
                    ("1. Rowing barre buste penché", "Penche le buste à 45°, garde le dos plat et amène la barre vers ton nombril."),
                    ("2. Soulevé de terre (Deadlift)", "Garde la barre collée aux jambes, monte en poussant sur les cuisses."),
                    ("3. Tractions prise large", "Suspends-toi à la barre et monte le menton au-dessus en contrôlant la descente."),
                    ("4. Tirage bûcheron", "Un genou posé sur un banc, tire l'haltère vers ta hanche avec un dos bien droit."),
                    ("5. Pull-over à la poulie haute bras tendus", "Debout, baisse la barre jusqu'à tes cuisses en gardant les bras tendus.")
                ]

        # 🟠 LOGIQUE 4 : ABDOMINAUX (5 EXERCICES)
        elif muscle_cible == "Abdominaux":
            if douleur == "Au dos":
                st.error("🚨 **Alerte Dos détectée : Programme adapté (Sécurité lombaire)**")
                exercices = [
                    ("1. Gainage planche abdominale active", "En appui sur les avant-bras, serre fort les fesses et rentre le nombril. Ne creuse jamais le dos."),
                    ("2. Gainage latéral (Planche costale)", "Sur un avant-bras et le profil des pieds, maintiens le bassin haut aligné."),
                    ("3. Le 'Dead Bug' (Insecte mort)", "Sur le dos, bras au ciel et genoux pliés à 90°, tends la jambe opposée au bras sans bouger le dos."),
                    ("4. Planche dynamique (Bird Dog)", "À quatre pattes, temps le bras droit et la jambe gauche en gardant le corps stable."),
                    ("5. Gainage oblique 'Spiderman'", "En position de planche, amène ton genou droit vers ton coude droit, puis alterne.")
                ]
            else:
                st.success("✅ **Profil optimal pour la sangle abdominale**")
                exercices = [
                    ("1. Crunch contrôlé sur tapis", "Enroule le haut du buste sans tirer sur la nuque, contracte à fond au sommet."),
                    ("2. Relevé de jambes au sol", "Lève les jambes vers le ciel en contrôlant la descente pour cibler le bas des abdos."),
                    ("3. Torsion Russe (Russian Twist)", "Assis, jambes légèrement décollées, pivote le buste de gauche à droite avec un poids."),
                    ("4. Ab Wheel (Roulette abdominale)", "À genoux, roule vers l'avant en gardant les abdos ultra gainés puis reviens."),
                    ("5. Mountain Climbers", "En position de planche, ramène rapidement tes genoux vers ta poitrine de façon alternée.")
                ]

        # Affichage propre des 5 exercices
        st.subheader(f"📋 Ton Circuit de 5 exercices :")
        for titre, consigne in exercices:
            with st.expander(titre, expanded=True):
                st.write(f"**Consigne :** {consigne}")

    # Dans la deuxième colonne : le récapitulatif des séries et la récupération
    with col2:
        st.info(f"📊 **Volume d'entraînement ({statut_style})**")
        st.metric(label="Séries par exercice", value=f"{series} séries")
        st.metric(label="Répétitions par série", value=reps)
        st.metric(label="Temps de Récupération recommandé", value=recup)
        
        st.write("---")
        st.subheader("⏳ Lancer ma récupération")
        st.write(f"Dès que tu as fini une série, clique ici pour lancer ton repos.")
        
        if st.button("🕒 Commencer le repos", key="repos_btn", use_container_width=True):
            barre_progression = st.progress(0)
            status_text = st.empty()
            
            for i in range(recup_secondes):
                pct = int(((i + 1) / recup_secondes) * 100)
                barre_progression.progress(pct)
                status_text.text(f"Temps de repos restant : {recup_secondes - i - 1} secondes...")
                time.sleep(1)
                
            status_text.success("🔔 Temps écoulé ! Retour à la série suivante ! 💪")


# ==========================================
# ONGLET 2 : RETABLISSEMENT & CONSEILS
# ==========================================
with tab2:
    st.header("🛌 Repos & Récupération")
    st.write("Le sport ne fait pas tout, la récupération est essentielle !")
    
    eau_recommandee = (poids * 35) / 1000
    st.success(f"💧 **Hydratation :** Bois au moins **{eau_recommandee:.1f} Litres** d'eau par jour.")
    st.write("😴 **Sommeil :** Dors entre 7h et 9h par nuit pour permettre à tes muscles de se reconstruire.")


# ==========================================
# ONGLET 3 : OUTILS SANTÉ
# ==========================================
with tab3:
    st.header("📊 Analyse de ta composition")
    
    if imc < 18.5:
        interpretation = "Insuffisance pondérale (Poids léger)"
    elif 18.5 <= imc < 25:
        interpretation = "Corpulence normale (Idéal)"
    elif 25 <= imc < 30:
        interpretation = "Surpoids"
    else:
        interpretation = "Obésité"
        
    st.metric(label="Ton IMC calculé", value=f"{imc:.1f}", delta=interpretation)
