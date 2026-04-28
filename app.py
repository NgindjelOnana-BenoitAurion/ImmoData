import streamlit as st
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# ─── Images Unsplash ─────────────────────────────────────────────────────────
IMAGES = {
    "hero":        "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=1400&q=80",
    "collecte":    "https://images.unsplash.com/photo-1582407947304-fd86f28f8b5a?w=1400&q=80",
    "analyse":     "https://images.unsplash.com/photo-1486325212027-8081e485255e?w=1400&q=80",
    "donnees":     "https://images.unsplash.com/photo-1551836022-d5d88e9218df?w=1400&q=80",
    "appartement": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=500&q=80",
    "villa":       "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=500&q=80",
    "studio":      "https://images.unsplash.com/photo-1554995207-c18c203602cb?w=500&q=80",
    "terrain":     "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=500&q=80",
    "bureau":      "https://images.unsplash.com/photo-1497366216548-37526070297c?w=500&q=80",
    "duplex":      "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=500&q=80",
    "sidebar":     "https://images.unsplash.com/photo-1570129477492-45c003edd2be?w=400&q=80",
}

# ─── Configuration de la page ───────────────────────────────────────────────
st.set_page_config(
    page_title="ImmoData Cameroun",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS personnalisé - THÈME CLAIR ──────────────────────────────────────────
st.markdown("""
<style>
    /* Thème principal - CLAIR */
    .main { background-color: #f8f9fa; }
    .stApp { background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); color: #212529; }
    
    /* Titres */
   h2, h3 { 
        color: #2c3e50!important;
        font-weight: 600;
    }
    h1{
    color: red;}
    
    p, li, span, div:not([class*="stat-box"]) { color: #212529 !important; }
    
    /* En-tête avec image hero */
    .titre-app {
        text-align: center;
        padding: 2.5rem 1rem 1.5rem;
        background: linear-gradient(135deg, #ffffff, #f0f4f8);
        border-radius: 20px;
        border: 1px solid rgba(44, 62, 80, 0.15);
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    .titre-app h1 { 
        font-size: 3rem; 
        margin-bottom: 0.5rem;
        color: #2c3e50 !important;
    }
    .titre-app p { 
        color: #6c757d !important; 
        font-size: 1.1rem;
    }
    
    /* Image preview dans le formulaire */
    .image-preview {
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        width: 100%;
        max-height: 200px;
        object-fit: cover;
    }
    
    /* Boîtes de statistiques */
    .stat-box {
        background: linear-gradient(135deg, #ffffff, #f8f9fa);
        border: 1px solid rgba(44, 62, 80, 0.15);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        margin-bottom: 1rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        transition: transform 0.3s, box-shadow 0.3s;
    }
    .stat-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(52, 152, 219, 0.15);
        border-color: rgba(52, 152, 219, 0.3);
    }
    .stat-box h2 { 
        color: #3498db !important; 
        font-size: 2.2rem; 
        margin: 0 0 0.5rem 0;
        font-weight: 700;
    }
    .stat-box p { 
        color: #6c757d !important; 
        font-size: 0.9rem; 
        margin: 0;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Message de succès */
    .success-box {
        background: rgba(46, 204, 113, 0.1);
        border: 2px solid #2ecc71;
        border-radius: 12px;
        padding: 1.5rem;
        color: #27ae60 !important;
        text-align: center;
        font-weight: bold;
        font-size: 1.2rem;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from { transform: translateY(-20px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }
    
    /* Labels */
    div[data-testid="stMetricLabel"] {
        color: #212529 !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }
    
    /* Cartes de fonctionnalités */
    .feature-card {
        transition: transform 0.3s, box-shadow 0.3s !important;
    }
    .feature-card:hover {
        transform: translateY(-10px) !important;
        box-shadow: 0 12px 30px rgba(0,0,0,0.15) !important;
    }
    
    /* Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* CTA Cards */
    .cta-card {
        transition: all 0.3s ease;
    }
    .cta-card:hover {
        transform: scale(1.02);
        box-shadow: 0 10px 20px rgba(0,0,0,0.1);
    }
    
    .stTextInput label, .stSelectbox label, .stNumberInput label {
        color: #212529 !important;
        font-size: 1rem !important;
        font-weight: 500 !important;
    }
    
    label {
        color: #212529 !important;
        font-size: 1rem !important;
    }
    
    /* Sections */
    .section-header {
        background: linear-gradient(90deg, rgba(52, 152, 219, 0.08) 0%, transparent 100%);
        padding: 0.8rem 1rem;
        border-left: 4px solid #3498db;
        margin: 1.5rem 0 1rem 0;
        border-radius: 0 8px 8px 0;
        color: #2c3e50 !important;
        font-weight: 500;
    }

    /* Section contact - couleur distinctive */
    .section-header-contact {
        background: linear-gradient(90deg, rgba(155, 89, 182, 0.10) 0%, transparent 100%);
        padding: 0.8rem 1rem;
        border-left: 4px solid #9b59b6;
        margin: 1.5rem 0 1rem 0;
        border-radius: 0 8px 8px 0;
        color: #2c3e50 !important;
        font-weight: 500;
    }
    
    /* Boutons */
    .stButton > button {
        background: linear-gradient(135deg, #3498db, #2980b9);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.8rem 2rem;
        font-weight: bold;
        font-size: 1.1rem;
        transition: all 0.3s;
        box-shadow: 0 4px 10px rgba(52, 152, 219, 0.2);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #5dade2, #3498db);
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(52, 152, 219, 0.3);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(180deg, #ffffff 0%, #f8f9fa 100%);
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background-color: #3498db;
    }
    
    /* Info boxes */
    .info-box {
        background: rgba(52, 152, 219, 0.08);
        border: 1px solid #3498db;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* Dataframe styling */
    .dataframe {
        background: white;
        border-radius: 10px;
        border: 1px solid rgba(52, 152, 219, 0.15);
    }
    
    /* Input fields */
    .stSelectbox > div > div, .stTextInput > div > div, .stNumberInput > div > div {
        background-color: white !important;
        border-color: #dee2e6 !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        border-radius: 8px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: white;
        border-radius: 8px;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #3498db !important;
        color: white !important;
    }
    
    /* Metric cards */
    [data-testid="stMetric"] {
        background: white;
        padding: 1rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    
    [data-testid="stMetricValue"] {
        color: #2c3e50 !important;
    }
</style>
""", unsafe_allow_html=True)

# ─── Fichier de sauvegarde ───────────────────────────────────────────────────
CSV_FILE = "immo_data.csv"

# ── MODIFICATION 1 : Ajout des colonnes contact juste après "Date" ───────────
COLONNES = [
    "Date",
    "Nom_contact", "Prenom_contact", "Telephone_contact", "Role_contact",
    "Type_bien", "Type_transaction", "Ville", "Quartier",
    "Surface_m2", "Nb_pieces", "Nb_chambres", "Nb_sdb", "Etage",
    "Annee_construction", "Etat_general",
    "Prix_FCFA", "Loyer_mensuel_FCFA",
    "Meuble", "Parking", "Jardin", "Climatisation",
    "Groupe_electrogene", "Eau_courante", "Internet",
    "Proche_ecole", "Proche_marche", "Proche_hopital",
    "Duree_marche_jours", "Satisfaction_vendeur"
]

# Mapping des types de bien vers les images
IMAGE_TYPE_MAP = {
    "Appartement": IMAGES["appartement"],
    "Villa":       IMAGES["villa"],
    "Studio":      IMAGES["studio"],
    "Duplex":      IMAGES["duplex"],
    "Terrain":     IMAGES["terrain"],
    "Bureau":      IMAGES["bureau"],
    "Maison":      IMAGES["villa"],
    "Commerce":    IMAGES["bureau"]
}

@st.cache_data
def charger_donnees():
    """Charge les données depuis le fichier CSV avec mise en cache"""
    if os.path.exists(CSV_FILE):
        df = pd.read_csv(CSV_FILE)
        numeric_cols = ["Surface_m2", "Nb_pieces", "Nb_chambres", "Nb_sdb",
                        "Etage", "Annee_construction", "Prix_FCFA",
                        "Loyer_mensuel_FCFA", "Duree_marche_jours", "Satisfaction_vendeur"]
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
    return pd.DataFrame(columns=COLONNES)

def sauvegarder(nouvelle_ligne):
    """Sauvegarde une nouvelle ligne dans le CSV"""
    df = charger_donnees()
    nouvelle = pd.DataFrame([nouvelle_ligne])
    df = pd.concat([df, nouvelle], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    st.cache_data.clear()

def calculer_prix_m2(df):
    df_vente = df[df["Type_transaction"] == "Vente"].copy()
    if len(df_vente) > 0 and df_vente["Surface_m2"].sum() > 0:
        df_vente["Prix_m2"] = df_vente["Prix_FCFA"] / df_vente["Surface_m2"]
        return df_vente["Prix_m2"].median()
    return 0

def calculer_loyer_m2(df):
    df_location = df[df["Type_transaction"] == "Location"].copy()
    if len(df_location) > 0 and df_location["Surface_m2"].sum() > 0:
        df_location["Loyer_m2"] = df_location["Loyer_mensuel_FCFA"] / df_location["Surface_m2"]
        return df_location["Loyer_m2"].median()
    return 0

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏠 ImmoData Cameroun")
    st.image(IMAGES["sidebar"], use_container_width=True)
    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["🏠 Accueil", "📋 Collecte de données", "📊 Analyse descriptive",
         "📈 Analyses avancées", "📁 Voir les données"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    df_global = charger_donnees()

    col1, col2 = st.columns(2)
    with col1:
        st.metric("📊 Total", len(df_global))
    with col2:
        villes_count = df_global["Ville"].nunique() if len(df_global) > 0 else 0
        st.metric("🏙️ Villes", villes_count)

    if len(df_global) > 0:
        st.markdown("---")
        st.markdown("### 📈 Dernières activités")
        derniers = df_global.tail(3)[["Date", "Ville", "Type_bien"]]
        for _, row in derniers.iterrows():
            st.markdown(f"• {row['Date'][:10]} - {row['Ville']} - {row['Type_bien']}")

    st.markdown("---")
    st.markdown("*INF 232 EC2 — Analyse de données*")
    st.markdown("*2025–2026*")


#════════════════════════════════════════════════════════════════════════════
# PAGE 0 — ACCUEIL
# ════════════════════════════════════════════════════════════════════════════
if page == "🏠 Accueil":

    # Hero Section avec image de fond
    st.markdown(f"""
    <div style="position: relative; text-align: center; margin-bottom: 3rem;">
        <img src="{IMAGES['hero']}" style="width: 100%; height: 400px; object-fit: cover; border-radius: 20px; box-shadow: 0 8px 25px rgba(0,0,0,0.15);">
        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); text-align: center;">
            <h1 style="color: white !important; margin: 0; font-size: 4rem; text-shadow: 2px 2px 8px rgba(0,0,0,0.5);">🏠 ImmoData</h1>
            <h1 style="color: #3498db !important; margin: 0; font-size: 3rem; text-shadow: 2px 2px 8px rgba(0,0,0,0.5);">Cameroun</h1>
            <p style="color: white !important; font-size: 1.3rem; text-shadow: 1px 1px 4px rgba(0,0,0,0.5); margin-top: 1rem;">Votre solution intelligente pour l'analyse du marché immobilier</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Statistiques rapides
    df = charger_donnees()
    
    st.markdown("---")
    st.markdown("### 📊 Aperçu du marché en temps réel")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 15px; padding: 1.5rem; text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);">
            <h2 style="color: white !important; font-size: 2rem; margin: 0;">{len(df)}</h2>
            <p style="color: white !important; margin: 0;">Biens analysés</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        villes_count = df["Ville"].nunique() if len(df) > 0 else 0
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                    border-radius: 15px; padding: 1.5rem; text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);">
            <h2 style="color: white !important; font-size: 2rem; margin: 0;">{villes_count}</h2>
            <p style="color: white !important; margin: 0;">Villes couvertes</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        prix_moyen = df[df["Prix_FCFA"] > 0]["Prix_FCFA"].mean() if len(df) > 0 else 0
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
                    border-radius: 15px; padding: 1.5rem; text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(79, 172, 254, 0.3);">
            <h2 style="color: white !important; font-size: 2rem; margin: 0;">{prix_moyen/1000000:.1f}M</h2>
            <p style="color: white !important; margin: 0;">Prix moyen (FCFA)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        satisfaction = df["Satisfaction_vendeur"].mean() if len(df) > 0 else 0
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); 
                    border-radius: 15px; padding: 1.5rem; text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(67, 233, 123, 0.3);">
            <h2 style="color: white !important; font-size: 2rem; margin: 0;">{satisfaction:.1f}/10</h2>
            <p style="color: white !important; margin: 0;">Satisfaction</p>
        </div>
        """, unsafe_allow_html=True)

    # Section Fonctionnalités
    st.markdown("---")
    st.markdown("## 🚀 Nos fonctionnalités")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="feature-card" style="background: white; border-radius: 15px; padding: 2rem; text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
            <img src="{IMAGES['collecte']}" style="width: 100%; height: 150px; object-fit: cover; border-radius: 10px; margin-bottom: 1rem;">
            <h3 style="color: #2c3e50 !important;">📋 Collecte intelligente</h3>
            <p style="color: #6c757d !important;">Formulaire intuitif pour enregistrer facilement vos biens immobiliers</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="feature-card" style="background: white; border-radius: 15px; padding: 2rem; text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
            <img src="{IMAGES['analyse']}" style="width: 100%; height: 150px; object-fit: cover; border-radius: 10px; margin-bottom: 1rem;">
            <h3 style="color: #2c3e50 !important;">📊 Analyses avancées</h3>
            <p style="color: #6c757d !important;">Visualisations interactives et analyses statistiques du marché</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown(f"""
        <div class="feature-card" style="background: white; border-radius: 15px; padding: 2rem; text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
            <img src="{IMAGES['donnees']}" style="width: 100%; height: 150px; object-fit: cover; border-radius: 10px; margin-bottom: 1rem;">
            <h3 style="color: #2c3e50 !important;">📁 Gestion des données</h3>
            <p style="color: #6c757d !important;">Export facile et filtrage avancé de vos données immobilières</p>
        </div>
        """, unsafe_allow_html=True)

    # CTA Section
    st.markdown("---")
    st.markdown("## 🎯 Commencez dès maintenant !")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="cta-card" style="background: linear-gradient(135deg, #f8f9fa, #e9ecef); 
                    border-radius: 15px; padding: 2rem; border: 2px solid #3498db;">
            <h3 style="color: #2c3e50 !important;">📋 Nouveau bien ?</h3>
            <p style="color: #6c757d !important; font-size: 1.1rem;">
                Ajoutez rapidement un nouveau bien immobilier à votre base de données
            </p>
            <p style="color: #3498db !important; font-weight: bold;">
                ➡️ Utilisez "Collecte de données" dans la barre latérale
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="cta-card" style="background: linear-gradient(135deg, #f8f9fa, #e9ecef); 
                    border-radius: 15px; padding: 2rem; border: 2px solid #2ecc71;">
            <h3 style="color: #2c3e50 !important;">📊 Consultez les analyses</h3>
            <p style="color: #6c757d !important; font-size: 1.1rem;">
                Découvrez les tendances du marché immobilier camerounais
            </p>
            <p style="color: #2ecc71 !important; font-weight: bold;">
                ➡️ Visitez "Analyse descriptive" dans la barre latérale
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Dernières activités
    if len(df) > 0:
        st.markdown("---")
        st.markdown("### 📌 Dernières activités")
        
        dernieres = df.tail(5)[["Date", "Ville", "Type_bien", "Type_transaction", "Prix_FCFA", "Loyer_mensuel_FCFA"]]
        
        for idx, row in dernieres.iterrows():
            col1, col2, col3, col4 = st.columns([2, 2, 1, 1])
            with col1:
                st.write(f"**{row['Date'][:10]}**")
            with col2:
                st.write(f"📍 {row['Ville']} - {row['Type_bien']}")
            with col3:
                if row['Type_transaction'] == 'Vente':
                    st.write(f"💰 {row['Prix_FCFA']/1000000:.1f}M")
                else:
                    st.write(f"💎 {row['Loyer_mensuel_FCFA']/1000:.0f}k")
            with col4:
                st.write(f"📋 {row['Type_transaction']}")
            st.markdown("---" if idx != dernieres.index[-1] else "")

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 2rem; color: #6c757d !important;">
        <p style="font-size: 0.9rem;">© 2025-2026 ImmoData Cameroun · INF 232 EC2 · Analyse de données</p>
        <p style="font-size: 0.8rem;">Application développée pour la collecte et l'analyse de données immobilières au Cameroun</p>
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 1 — COLLECTE
# ════════════════════════════════════════════════════════════════════════════
if page == "📋 Collecte de données":

    st.markdown(f"""
    <div style="position: relative; text-align: center; margin-bottom: 2rem;">
        <img src="{IMAGES['hero']}" style="width: 100%; height: 250px; object-fit: cover; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); background: rgba(255,255,255,0.6); padding: 1.5rem 3rem; border-radius: 50px;">
            <h1 style="color: red !important; margin: 0; font-size: 2.5rem; text-shadow: 2px 2px 4px rgba(255,0,0);">🏠 ImmoData Cameroun</h1>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <p style="color: #6c757d !important; font-size: 1.1rem;">Application de collecte et d'analyse des données immobilières · INF 232 EC2</p>
    </div>
    """, unsafe_allow_html=True)

    st.image(IMAGES["collecte"], use_container_width=True)

    st.markdown("### 📋 Progression du formulaire")
    progress = st.progress(0)

    st.markdown("---")

    with st.form("formulaire_bien", clear_on_submit=True):

        # ── MODIFICATION 2 : Section contact ajoutée AVANT la section Identification ──
        st.markdown('<div class="section-header-contact">👤 Informations du contact</div>',
                    unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            nom_contact = st.text_input("Nom *", placeholder="Ex: MBARGA")
        with col2:
            prenom_contact = st.text_input("Prénom *", placeholder="Ex: Jean-Paul")
        with col3:
            telephone_contact = st.text_input("Téléphone", placeholder="Ex: 6XX XXX XXX")
        with col4:
            role_contact = st.selectbox(
                "Rôle du contact",
                ["Propriétaire", "Agent immobilier", "Mandataire", "Locataire", "Autre"]
            )

        progress.progress(10)

        # ── Section 1 : Identification ───────────────────────────────────────
        st.markdown('<div class="section-header">🏗️ Identification du bien</div>',
                    unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)

        with col1:
            type_bien = st.selectbox(
                "Type de bien *",
                ["-- Sélectionner --", "Appartement", "Villa", "Studio",
                 "Duplex", "Maison", "Terrain", "Bureau", "Commerce"]
            )
        with col2:
            type_transaction = st.selectbox(
                "Type de transaction *",
                ["-- Sélectionner --", "Vente", "Location", "Location-vente"]
            )
        with col3:
            etat_general = st.selectbox(
                "État général *",
                ["-- Sélectionner --", "Neuf", "Bon état", "État moyen", "À rénover"]
            )

        if type_bien != "-- Sélectionner --" and type_bien in IMAGE_TYPE_MAP:
            st.image(IMAGE_TYPE_MAP[type_bien], caption=f"Exemple de {type_bien}",
                     use_container_width=True)

        progress.progress(25)

        # ── Section 2 : Localisation ─────────────────────────────────────────
        st.markdown('<div class="section-header">📍 Localisation</div>',
                    unsafe_allow_html=True)
        col1, col2 = st.columns(2)

        with col1:
            ville = st.selectbox(
                "Ville *",
                ["-- Sélectionner --", "Yaoundé", "Douala", "Bafoussam",
                 "Garoua", "Maroua", "Bamenda", "Bertoua", "Ngaoundéré", "Autre"]
            )
        with col2:
            quartier = st.text_input("Quartier / Zone *",
                                     placeholder="Ex: Bastos, Bonapriso...")

        col1, col2, col3 = st.columns(3)
        with col1:
            proche_ecole = st.selectbox("Proche d'une école ?", ["Non", "Oui"])
        with col2:
            proche_marche = st.selectbox("Proche d'un marché ?", ["Non", "Oui"])
        with col3:
            proche_hopital = st.selectbox("Proche d'un hôpital ?", ["Non", "Oui"])

        progress.progress(40)

        # ── Section 3 : Caractéristiques ─────────────────────────────────────
        st.markdown('<div class="section-header">📐 Caractéristiques du bien</div>',
                    unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            surface = st.number_input("Surface habitable (m²) *",
                                      min_value=0.0, step=5.0, value=100.0)
        with col2:
            nb_pieces = st.number_input("Nombre de pièces *",
                                        min_value=0, step=1, value=3)
        with col3:
            nb_chambres = st.number_input("Nombre de chambres *",
                                          min_value=0, step=1, value=2)
        with col4:
            nb_sdb = st.number_input("Salles de bain",
                                     min_value=0, step=1, value=1)

        col1, col2 = st.columns(2)
        with col1:
            etage = st.number_input("Étage (0 = rez-de-chaussée)",
                                    min_value=0, step=1, value=0)
        with col2:
            annee_construction = st.number_input(
                "Année de construction",
                min_value=1900, max_value=datetime.now().year,
                value=2015, step=1
            )

        progress.progress(55)

        # ── Section 4 : Prix ─────────────────────────────────────────────────
        st.markdown('<div class="section-header">💰 Prix & Finances</div>',
                    unsafe_allow_html=True)

        if type_transaction in ["Vente", "Location-vente"]:
            prix = st.number_input("Prix de vente (FCFA) *",
                                   min_value=0, step=1000000,
                                   format="%d", value=50000000)
            if prix > 0:
                st.markdown(f"*Soit environ {prix/1000000:.1f} millions FCFA*")
        else:
            prix = 0
            st.info("Prix de vente non applicable pour une location simple")

        if type_transaction in ["Location", "Location-vente"]:
            loyer = st.number_input("Loyer mensuel (FCFA) *",
                                    min_value=0, step=50000,
                                    format="%d", value=150000)
            if loyer > 0:
                st.markdown(f"*Soit environ {loyer/1000:.0f}k FCFA / mois*")
        else:
            loyer = 0
            st.info("Loyer non applicable pour une vente simple")

        progress.progress(70)

        # ── Section 5 : Équipements ───────────────────────────────────────────
        st.markdown('<div class="section-header">🔧 Équipements & Commodités</div>',
                    unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)

        with col1:
            meuble = st.selectbox("Meublé ?", ["Non", "Oui"])
            parking = st.selectbox("Parking ?", ["Non", "Oui"])
            internet = st.selectbox("Connexion Internet ?", ["Non", "Oui"])
        with col2:
            jardin = st.selectbox("Jardin ?", ["Non", "Oui"])
            climatisation = st.selectbox("Climatisation ?", ["Non", "Oui"])
        with col3:
            groupe_elec = st.selectbox("Groupe électrogène ?", ["Non", "Oui"])
            eau_courante = st.selectbox("Eau courante ?", ["Non", "Oui"])

        progress.progress(85)

        # ── Section 6 : Autres infos ──────────────────────────────────────────
        st.markdown('<div class="section-header">📅 Informations supplémentaires</div>',
                    unsafe_allow_html=True)
        col1, col2 = st.columns(2)

        with col1:
            duree_marche = st.number_input("Durée sur le marché (jours)",
                                           min_value=0, step=1, value=30)
        with col2:
            satisfaction = st.slider(
                "Satisfaction du vendeur/bailleur",
                min_value=1, max_value=10, value=7,
                help="1 = très insatisfait · 10 = très satisfait"
            )
            etoiles = "⭐" * satisfaction + "☆" * (10 - satisfaction)
            st.markdown(f"**Satisfaction :** {etoiles}")

        progress.progress(100)

        st.markdown("---")

        submitted = st.form_submit_button(
            "✅ Enregistrer le bien immobilier",
            use_container_width=True
        )

    if submitted:
        erreurs = []

        # ── MODIFICATION 3 : Validations contact ajoutées avant les autres ───
        if not nom_contact.strip():
            erreurs.append("Nom du contact")
        if not prenom_contact.strip():
            erreurs.append("Prénom du contact")

        if type_bien == "-- Sélectionner --":
            erreurs.append("Type de bien")
        if type_transaction == "-- Sélectionner --":
            erreurs.append("Type de transaction")
        if etat_general == "-- Sélectionner --":
            erreurs.append("État général")
        if ville == "-- Sélectionner --":
            erreurs.append("Ville")
        if not quartier.strip():
            erreurs.append("Quartier")
        if surface <= 0:
            erreurs.append("Surface (doit être > 0)")
        if nb_pieces <= 0:
            erreurs.append("Nombre de pièces")
        if nb_chambres <= 0:
            erreurs.append("Nombre de chambres")
        if type_transaction in ["Vente", "Location-vente"] and prix <= 0:
            erreurs.append("Prix de vente (doit être > 0)")
        if type_transaction in ["Location", "Location-vente"] and loyer <= 0:
            erreurs.append("Loyer mensuel (doit être > 0)")

        if erreurs:
            st.error(f"⚠️ Champs obligatoires manquants ou invalides : **{', '.join(erreurs)}**")
        else:
            # ── MODIFICATION 4 : Champs contact ajoutés dans le dictionnaire ligne ──
            ligne = {
                "Date":                datetime.now().strftime("%d/%m/%Y %H:%M"),
                "Nom_contact":         nom_contact.strip().upper(),
                "Prenom_contact":      prenom_contact.strip().capitalize(),
                "Telephone_contact":   telephone_contact.strip(),
                "Role_contact":        role_contact,
                "Type_bien":           type_bien,
                "Type_transaction":    type_transaction,
                "Ville":               ville,
                "Quartier":            quartier,
                "Surface_m2":          surface,
                "Nb_pieces":           nb_pieces,
                "Nb_chambres":         nb_chambres,
                "Nb_sdb":              nb_sdb,
                "Etage":               etage,
                "Annee_construction":  annee_construction,
                "Etat_general":        etat_general,
                "Prix_FCFA":           prix,
                "Loyer_mensuel_FCFA":  loyer,
                "Meuble":              meuble,
                "Parking":             parking,
                "Jardin":              jardin,
                "Climatisation":       climatisation,
                "Groupe_electrogene":  groupe_elec,
                "Eau_courante":        eau_courante,
                "Internet":            internet,
                "Proche_ecole":        proche_ecole,
                "Proche_marche":       proche_marche,
                "Proche_hopital":      proche_hopital,
                "Duree_marche_jours":  duree_marche,
                "Satisfaction_vendeur": satisfaction
            }
            sauvegarder(ligne)

            st.markdown("""
            <div class="success-box">
                ✅ Bien immobilier enregistré avec succès !<br>
                Rendez-vous dans "Analyse descriptive" pour voir les statistiques.
            </div>
            """, unsafe_allow_html=True)
            st.balloons()

            with st.expander("📋 Voir le récapitulatif de l'enregistrement"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Contact", f"{prenom_contact.capitalize()} {nom_contact.upper()}")
                    st.metric("Rôle", role_contact)
                    st.metric("Téléphone", telephone_contact if telephone_contact else "—")
                with col2:
                    st.metric("Type", type_bien)
                    st.metric("Ville", ville)
                    st.metric("Surface", f"{surface} m²")
                with col3:
                    st.metric("Transaction", type_transaction)
                    if prix > 0:
                        st.metric("Prix", f"{prix/1000000:.1f}M FCFA")
                    if loyer > 0:
                        st.metric("Loyer", f"{loyer/1000:.0f}k FCFA")


# ════════════════════════════════════════════════════════════════════════════
# PAGE 2 — ANALYSE DESCRIPTIVE
# ════════════════════════════════════════════════════════════════════════════
elif page == "📊 Analyse descriptive":

    st.markdown(f"""
    <div style="position: relative; text-align: center; margin-bottom: 2rem;">
        <img src="{IMAGES['analyse']}" style="width: 100%; height: 180px; object-fit: cover; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
background: rgba(255,255,255,0.7); padding: 1rem 2.5rem; border-radius: 40px;">
    <h2 style="color: #2980b9; margin: 0;">📊 Analyse descriptive</h2>
</div>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    if len(df) == 0:
        st.warning("⚠️ Aucune donnée collectée pour le moment. Commencez par remplir le formulaire !")
        st.stop()

    # ── KPIs globaux ──────────────────────────────────────────────────────────
    st.markdown("### 🔢 Indicateurs clés")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.markdown(f'''
        <div class="stat-box">
            <h2>{len(df)}</h2>
            <p>Biens enregistrés</p>
        </div>
        ''', unsafe_allow_html=True)

    with c2:
        moy_surface = round(df["Surface_m2"].mean(), 1)
        st.markdown(f'''
        <div class="stat-box">
            <h2>{moy_surface} m²</h2>
            <p>Surface moyenne</p>
        </div>
        ''', unsafe_allow_html=True)

    with c3:
        prix_m2 = calculer_prix_m2(df)
        st.markdown(f'''
        <div class="stat-box">
            <h2>{prix_m2/1000:.0f}k</h2>
            <p>Prix médian / m²</p>
        </div>
        ''', unsafe_allow_html=True)

    with c4:
        loyer_m2 = calculer_loyer_m2(df)
        st.markdown(f'''
        <div class="stat-box">
            <h2>{loyer_m2:.0f}</h2>
            <p>Loyer médian / m²</p>
        </div>
        ''', unsafe_allow_html=True)

    with c5:
        moy_satisfaction = round(df["Satisfaction_vendeur"].mean(), 1)
        st.markdown(f'''
        <div class="stat-box">
            <h2>{moy_satisfaction}/10</h2>
            <p>Satisfaction moyenne</p>
        </div>
        ''', unsafe_allow_html=True)

    st.markdown("---")
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        nb_villes = df["Ville"].nunique()
        st.metric("Villes couvertes", nb_villes)
    with c2:
        nb_quartiers = df["Quartier"].nunique()
        st.metric("Quartiers", nb_quartiers)
    with c3:
        surface_totale = df["Surface_m2"].sum()
        st.metric("Surface totale", f"{surface_totale:,.0f} m²")
    with c4:
        age_moyen = datetime.now().year - df["Annee_construction"].mean()
        st.metric("Âge moyen des biens", f"{age_moyen:.0f} ans")

    st.markdown("---")

    st.markdown("### 📈 Visualisations interactives")

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        ["🏗️ Types", "📍 Localisation", "💰 Prix", "📊 Distribution", "🔧 Équipements"]
    )

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            fig = px.pie(df, names="Type_bien", title="Répartition par type de bien",
                         color_discrete_sequence=px.colors.qualitative.Set3)
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'))
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.pie(df, names="Type_transaction", title="Répartition par type de transaction",
                         color_discrete_sequence=px.colors.qualitative.Pastel)
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'))
            st.plotly_chart(fig, use_container_width=True)

        fig = px.bar(df["Etat_general"].value_counts().reset_index(),
                     x="Etat_general", y="count", title="État général des biens",
                     color="Etat_general", color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                           plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'))
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            ville_counts = df["Ville"].value_counts().reset_index()
            ville_counts.columns = ["Ville", "Nombre"]
            fig = px.bar(ville_counts, x="Ville", y="Nombre",
                         title="Nombre de biens par ville",
                         color="Ville", color_discrete_sequence=px.colors.qualitative.Bold)
            fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                               plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'))
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            proximite_data = {
                "École":   (df["Proche_ecole"] == "Oui").sum(),
                "Marché":  (df["Proche_marche"] == "Oui").sum(),
                "Hôpital": (df["Proche_hopital"] == "Oui").sum()
            }
            fig = px.bar(x=list(proximite_data.keys()), y=list(proximite_data.values()),
                         title="Proximité des commodités",
                         color=list(proximite_data.keys()),
                         color_discrete_sequence=px.colors.qualitative.Prism)
            fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                               plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'),
                               xaxis_title="Commodité", yaxis_title="Nombre de biens")
            st.plotly_chart(fig, use_container_width=True)

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            df_vente = df[df["Prix_FCFA"] > 0]
            if len(df_vente) > 0:
                fig = px.scatter(df_vente, x="Surface_m2", y="Prix_FCFA",
                                 color="Ville", size="Nb_pieces",
                                 title="Prix vs Surface par ville",
                                 labels={"Prix_FCFA": "Prix (FCFA)", "Surface_m2": "Surface (m²)"})
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                   font=dict(color='#212529'))
                st.plotly_chart(fig, use_container_width=True)
        with col2:
            df_location = df[df["Loyer_mensuel_FCFA"] > 0]
            if len(df_location) > 0:
                fig = px.box(df_location, x="Ville", y="Loyer_mensuel_FCFA",
                             title="Distribution des loyers par ville",
                             color="Ville")
                fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                                   plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'),
                                   yaxis_title="Loyer mensuel (FCFA)")
                st.plotly_chart(fig, use_container_width=True)

    with tab4:
        col1, col2 = st.columns(2)
        with col1:
            fig = px.histogram(df, x="Surface_m2", nbins=20,
                               title="Distribution des surfaces",
                               color_discrete_sequence=['#3498db'])
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'))
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.histogram(df, x="Nb_pieces", nbins=10,
                               title="Distribution du nombre de pièces",
                               color_discrete_sequence=['#2ecc71'])
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'))
            st.plotly_chart(fig, use_container_width=True)

    with tab5:
        equipements = ["Meuble", "Parking", "Jardin", "Climatisation",
                       "Groupe_electrogene", "Eau_courante", "Internet"]
        taux_equip = []
        for eq in equipements:
            if eq in df.columns:
                taux = (df[eq] == "Oui").mean() * 100
                taux_equip.append({"Équipement": eq.replace("_", " "), "Taux (%)": taux})

        df_equip = pd.DataFrame(taux_equip)
        fig = px.bar(df_equip, x="Équipement", y="Taux (%)",
                     title="Taux d'équipement des biens",
                     color="Équipement", color_discrete_sequence=px.colors.qualitative.Set3)
        fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                           plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### 📊 Analyse croisée")

    col1, col2 = st.columns(2)
    with col1:
        pivot_index = st.selectbox("Lignes", ["Ville", "Type_bien", "Type_transaction", "Etat_general"])
    with col2:
        pivot_values = st.selectbox("Valeurs", ["Surface_m2", "Prix_FCFA", "Loyer_mensuel_FCFA", "Satisfaction_vendeur"])

    if pivot_index in df.columns and pivot_values in df.columns:
        pivot_table = pd.pivot_table(df, values=pivot_values, index=pivot_index,
                                     aggfunc=['count', 'mean', 'median']).round(2)
        st.dataframe(pivot_table, use_container_width=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 3 — ANALYSES AVANCÉES
# ════════════════════════════════════════════════════════════════════════════
elif page == "📈 Analyses avancées":

    st.markdown(f"""
    <div style="position: relative; text-align: center; margin-bottom: 2rem;">
        <img src="{IMAGES['donnees']}" style="width: 100%; height: 180px; object-fit: cover; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); background: rgba(255,255,255,0.7); padding: 1rem 2.5rem; border-radius: 40px;">
            <h2 style="color: white !important; margin: 0;">📈 Analyses avancées</h2>
        </div>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    if len(df) < 5:
        st.warning("⚠️ Pas assez de données pour des analyses avancées. Ajoutez au moins 5 biens.")
        st.stop()

    tab1, tab2, tab3 = st.tabs(["💰 Prix au m²", "🏆 Top biens", "📈 Tendances"])

    with tab1:
        st.markdown("### 💰 Analyse des prix au m²")
        col1, col2 = st.columns(2)

        with col1:
            df_vente = df[df["Type_transaction"] == "Vente"].copy()
            if len(df_vente) > 0:
                df_vente["Prix_m2"] = df_vente["Prix_FCFA"] / df_vente["Surface_m2"]
                prix_m2_ville = df_vente.groupby("Ville")["Prix_m2"].agg(['mean', 'median', 'count']).round(0)
                prix_m2_ville = prix_m2_ville[prix_m2_ville['count'] >= 2].sort_values('median', ascending=False)
                fig = px.bar(prix_m2_ville, y=prix_m2_ville.index, x='median',
                             title="Prix médian au m² par ville (vente)",
                             labels={'median': 'Prix au m² (FCFA)', 'index': 'Ville'},
                             orientation='h', color='median',
                             color_continuous_scale='Blues')
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                   font=dict(color='#212529'))
                st.plotly_chart(fig, use_container_width=True)

        with col2:
            df_location = df[df["Type_transaction"] == "Location"].copy()
            if len(df_location) > 0:
                df_location["Loyer_m2"] = df_location["Loyer_mensuel_FCFA"] / df_location["Surface_m2"]
                loyer_m2_ville = df_location.groupby("Ville")["Loyer_m2"].agg(['mean', 'median', 'count']).round(0)
                loyer_m2_ville = loyer_m2_ville[loyer_m2_ville['count'] >= 2].sort_values('median', ascending=False)
                fig = px.bar(loyer_m2_ville, y=loyer_m2_ville.index, x='median',
                             title="Loyer médian au m² par ville (location)",
                             labels={'median': 'Loyer au m² (FCFA)', 'index': 'Ville'},
                             orientation='h', color='median',
                             color_continuous_scale='Greens')
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                   font=dict(color='#212529'))
                st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.markdown("### 🏆 Classement des biens")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Top 5 - Meilleurs rapports qualité/prix**")
            df_vente = df[df["Prix_FCFA"] > 0].copy()
            if len(df_vente) > 0:
                df_vente["Rapport_QP"] = (df_vente["Satisfaction_vendeur"] * df_vente["Surface_m2"]) / (df_vente["Prix_FCFA"] / 1000000)
                top_qp = df_vente.nlargest(5, "Rapport_QP")[["Ville", "Quartier", "Type_bien", "Surface_m2", "Prix_FCFA", "Satisfaction_vendeur"]]
                st.dataframe(top_qp, use_container_width=True)

        with col2:
            st.markdown("**Top 5 - Biens les plus spacieux**")
            top_surface = df.nlargest(5, "Surface_m2")[["Ville", "Quartier", "Type_bien", "Surface_m2", "Nb_pieces", "Prix_FCFA"]]
            st.dataframe(top_surface, use_container_width=True)

        st.markdown("**Top 5 - Meilleure satisfaction vendeur/bailleur**")
        top_satisfaction = df.nlargest(5, "Satisfaction_vendeur")[["Ville", "Type_bien", "Surface_m2", "Satisfaction_vendeur", "Duree_marche_jours"]]
        st.dataframe(top_satisfaction, use_container_width=True)

    with tab3:
        st.markdown("### 📈 Tendances temporelles")
        if "Date" in df.columns:
            df["Date_clean"] = pd.to_datetime(df["Date"], format="%d/%m/%Y %H:%M", errors='coerce')
            df["Mois"] = df["Date_clean"].dt.to_period("M")

            col1, col2 = st.columns(2)
            with col1:
                enregistrements_mois = df.groupby("Mois").size().reset_index(name="Nombre")
                enregistrements_mois["Mois"] = enregistrements_mois["Mois"].astype(str)
                fig = px.line(enregistrements_mois, x="Mois", y="Nombre",
                              title="Évolution du nombre d'enregistrements",
                              markers=True, line_shape='spline')
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                   font=dict(color='#212529'))
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                prix_mois = df[df["Prix_FCFA"] > 0].groupby("Mois")["Prix_FCFA"].mean().reset_index()
                prix_mois["Mois"] = prix_mois["Mois"].astype(str)
                fig = px.bar(prix_mois, x="Mois", y="Prix_FCFA",
                             title="Évolution du prix moyen de vente",
                             color="Prix_FCFA", color_continuous_scale='Blues')
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                   font=dict(color='#212529'))
                st.plotly_chart(fig, use_container_width=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 4 — DONNÉES BRUTES
# ════════════════════════════════════════════════════════════════════════════
elif page == "📁 Voir les données":

    st.markdown("## 📁 Données collectées")
    st.markdown("---")

    df = charger_donnees()

    if len(df) == 0:
        st.warning("⚠️ Aucune donnée pour le moment. Commencez par remplir le formulaire.")
        st.stop()

    st.markdown("### 🔍 Filtres avancés")

    with st.expander("Options de filtrage", expanded=True):
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            villes_dispo = ["Toutes"] + sorted(df["Ville"].dropna().unique().tolist())
            filtre_ville = st.selectbox("Ville", villes_dispo)
        with col2:
            types_dispo = ["Tous"] + sorted(df["Type_bien"].dropna().unique().tolist())
            filtre_type = st.selectbox("Type de bien", types_dispo)
        with col3:
            trans_dispo = ["Tous"] + sorted(df["Type_transaction"].dropna().unique().tolist())
            filtre_trans = st.selectbox("Transaction", trans_dispo)
        with col4:
            etats_dispo = ["Tous"] + sorted(df["Etat_general"].dropna().unique().tolist())
            filtre_etat = st.selectbox("État", etats_dispo)

        col1, col2 = st.columns(2)
        with col1:
            prix_min, prix_max = st.slider(
                "Fourchette de prix (FCFA)",
                min_value=0,
                max_value=int(df["Prix_FCFA"].max()) if df["Prix_FCFA"].max() > 0 else 100000000,
                value=(0, int(df["Prix_FCFA"].max()) if df["Prix_FCFA"].max() > 0 else 100000000),
                step=1000000,
                format="%d"
            )
        with col2:
            surface_min, surface_max = st.slider(
                "Surface (m²)",
                min_value=0,
                max_value=int(df["Surface_m2"].max()) if df["Surface_m2"].max() > 0 else 500,
                value=(0, int(df["Surface_m2"].max()) if df["Surface_m2"].max() > 0 else 500),
                step=10
            )

    df_filtre = df.copy()
    if filtre_ville != "Toutes":
        df_filtre = df_filtre[df_filtre["Ville"] == filtre_ville]
    if filtre_type != "Tous":
        df_filtre = df_filtre[df_filtre["Type_bien"] == filtre_type]
    if filtre_trans != "Tous":
        df_filtre = df_filtre[df_filtre["Type_transaction"] == filtre_trans]
    if filtre_etat != "Tous":
        df_filtre = df_filtre[df_filtre["Etat_general"] == filtre_etat]

    df_filtre = df_filtre[
        (df_filtre["Prix_FCFA"] >= prix_min) &
        (df_filtre["Prix_FCFA"] <= prix_max) &
        (df_filtre["Surface_m2"] >= surface_min) &
        (df_filtre["Surface_m2"] <= surface_max)
    ]

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Biens affichés", len(df_filtre))
    with col2:
        if len(df_filtre) > 0:
            st.metric("Prix moyen", f"{df_filtre['Prix_FCFA'].mean()/1000000:.1f}M FCFA")
    with col3:
        if len(df_filtre) > 0:
            st.metric("Surface moyenne", f"{df_filtre['Surface_m2'].mean():.0f} m²")

    st.markdown("---")

    colonnes_affichees = st.multiselect(
        "Colonnes à afficher",
        options=df_filtre.columns.tolist(),
        default=["Date", "Nom_contact", "Prenom_contact", "Telephone_contact", "Role_contact",
                 "Ville", "Quartier", "Type_bien", "Surface_m2", "Prix_FCFA", "Loyer_mensuel_FCFA"]
    )

    if colonnes_affichees:
        st.dataframe(df_filtre[colonnes_affichees], use_container_width=True)
    else:
        st.dataframe(df_filtre, use_container_width=True)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        csv = df_filtre.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="⬇️ Télécharger (CSV)",
            data=csv,
            file_name=f"immo_data_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        from io import BytesIO
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df_filtre.to_excel(writer, index=False, sheet_name='Données')
        excel_data = output.getvalue()
        st.download_button(
            label="📊 Télécharger (Excel)",
            data=excel_data,
            file_name=f"immo_data_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    with col3:
        if st.button("🗑️ Réinitialiser tous les filtres", use_container_width=True):
            st.rerun()

    if len(df_filtre) > 0:
        with st.expander("📊 Statistiques sur les données filtrées"):
            st.dataframe(df_filtre.describe(), use_container_width=True)
