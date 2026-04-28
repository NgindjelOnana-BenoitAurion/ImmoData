import streamlit as st
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from io import BytesIO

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

# ─── CSS personnalisé - RESPONSIVE + THÈME CLAIR ──────────────────────────────
st.markdown("""
<style>
    /* Viewport meta pour responsive */
    @viewport {
        width: device-width;
        initial-scale: 1;
    }
    
    /* Reset et base responsive */
    * {
        box-sizing: border-box;
    }
    
    /* Thème principal - CLAIR */
    .main { 
        background-color: #f8f9fa;
        overflow-x: hidden;
    }
    
    .stApp { 
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); 
        color: #212529;
    }
    
    /* Typographie responsive */
    h1 {
        color: #2c3e50 !important;
        font-size: clamp(1.5rem, 5vw, 3rem) !important;
        font-weight: 600 !important;
    }
    
    h2, h3 { 
        color: #2c3e50 !important;
        font-weight: 600;
        font-size: clamp(1.2rem, 4vw, 2rem);
    }
    
    p, li, span, div:not([class*="stat-box"]) { 
        color: #212529 !important;
        font-size: clamp(0.85rem, 3vw, 1rem);
    }
    
    /* En-tête responsive */
    .titre-app {
        text-align: center;
        padding: 1.5rem 1rem;
        background: linear-gradient(135deg, #ffffff, #f0f4f8);
        border-radius: 20px;
        border: 1px solid rgba(44, 62, 80, 0.15);
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    
    /* Boîtes de statistiques responsives */
    .stat-box {
        background: linear-gradient(135deg, #ffffff, #f8f9fa);
        border: 1px solid rgba(44, 62, 80, 0.15);
        border-radius: 15px;
        padding: 1rem;
        text-align: center;
        margin-bottom: 0.8rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        transition: transform 0.3s, box-shadow 0.3s;
    }
    
    .stat-box:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(52, 152, 219, 0.15);
    }
    
    .stat-box h2 { 
        color: #3498db !important; 
        font-size: clamp(1.3rem, 5vw, 2.2rem) !important; 
        margin: 0 0 0.3rem 0;
        font-weight: 700;
    }
    
    .stat-box p { 
        color: #6c757d !important; 
        font-size: clamp(0.7rem, 2.5vw, 0.9rem) !important; 
        margin: 0;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Cartes de fonctionnalités responsives */
    .feature-card {
        transition: transform 0.3s, box-shadow 0.3s;
        height: 100%;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(0,0,0,0.15);
    }
    
    /* Images responsives */
    img {
        max-width: 100%;
        height: auto;
    }
    
    /* Hero section responsive */
    .hero-container {
        position: relative;
        text-align: center;
        margin-bottom: 2rem;
        overflow: hidden;
        border-radius: 20px;
    }
    
    .hero-overlay {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        text-align: center;
        width: 90%;
        background: rgba(0,0,0,0.5);
        padding: clamp(0.5rem, 3vw, 1rem);
        border-radius: clamp(20px, 5vw, 50px);
    }
    
    /* Grilles responsives */
    .row-container {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .col {
        flex: 1;
        min-width: 200px;
    }
    
    /* Media Queries pour mobile */
    @media (max-width: 768px) {
        .stTabs [data-baseweb="tab-list"] {
            flex-wrap: wrap;
            gap: 4px;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding: 6px 12px;
            font-size: 12px;
        }
        
        div[data-testid="column"] {
            padding: 0 0.5rem;
        }
        
        .stat-box {
            padding: 0.8rem;
        }
    }
    
    @media (max-width: 480px) {
        .stButton > button {
            padding: 0.5rem 1rem;
            font-size: 0.9rem;
        }
        
        .section-header, .section-header-contact {
            padding: 0.5rem;
            font-size: 0.9rem;
        }
    }
    
    /* Boutons responsives */
    .stButton > button {
        background: linear-gradient(135deg, #3498db, #2980b9);
        color: white;
        border: none;
        border-radius: 10px;
        padding: clamp(0.5rem, 2vw, 0.8rem) clamp(1rem, 4vw, 2rem);
        font-weight: bold;
        font-size: clamp(0.85rem, 3vw, 1.1rem);
        transition: all 0.3s;
        width: 100%;
        cursor: pointer;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #5dade2, #3498db);
        transform: translateY(-2px);
    }
    
    /* Sections */
    .section-header {
        background: linear-gradient(90deg, rgba(52, 152, 219, 0.08) 0%, transparent 100%);
        padding: 0.6rem 1rem;
        border-left: 4px solid #3498db;
        margin: 1rem 0 0.8rem 0;
        border-radius: 0 8px 8px 0;
        color: #2c3e50 !important;
        font-weight: 500;
        font-size: clamp(0.95rem, 3.5vw, 1.1rem);
    }

    .section-header-contact {
        background: linear-gradient(90deg, rgba(155, 89, 182, 0.10) 0%, transparent 100%);
        padding: 0.6rem 1rem;
        border-left: 4px solid #9b59b6;
        margin: 1rem 0 0.8rem 0;
        border-radius: 0 8px 8px 0;
        color: #2c3e50 !important;
        font-weight: 500;
        font-size: clamp(0.95rem, 3.5vw, 1.1rem);
    }
    
    /* Success box responsive */
    .success-box {
        background: rgba(46, 204, 113, 0.1);
        border: 2px solid #2ecc71;
        border-radius: 12px;
        padding: clamp(0.8rem, 4vw, 1.5rem);
        color: #27ae60 !important;
        text-align: center;
        font-weight: bold;
        font-size: clamp(0.85rem, 3.5vw, 1.2rem);
        margin: 1rem 0;
    }
    
    /* Sidebar responsive */
    @media (max-width: 768px) {
        section[data-testid="stSidebar"] {
            width: 280px !important;
        }
    }
    
    /* Tableaux responsives */
    .dataframe {
        overflow-x: auto;
        display: block;
        white-space: nowrap;
    }
    
    @media (max-width: 768px) {
        .dataframe {
            font-size: 12px;
        }
    }
    
    /* Inputs responsives */
    .stTextInput > div > div, 
    .stSelectbox > div > div, 
    .stNumberInput > div > div {
        background-color: white !important;
        border-color: #dee2e6 !important;
    }
    
    /* Tabs responsives */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        flex-wrap: wrap;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: white;
        border-radius: 8px;
        padding: 8px 16px;
        white-space: nowrap;
    }
    
    @media (max-width: 640px) {
        .stTabs [data-baseweb="tab"] {
            padding: 4px 8px;
            font-size: 12px;
        }
    }
    
    /* Metric cards responsives */
    [data-testid="stMetric"] {
        background: white;
        padding: 0.8rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    
    [data-testid="stMetricValue"] {
        color: #2c3e50 !important;
        font-size: clamp(1rem, 4vw, 1.5rem) !important;
    }
    
    /* Expander responsive */
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        border-radius: 8px;
        font-size: clamp(0.85rem, 3vw, 1rem);
    }
    
    /* CTA Cards responsives */
    .cta-card {
        padding: clamp(0.8rem, 4vw, 2rem);
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ─── Fichier de sauvegarde ───────────────────────────────────────────────────
CSV_FILE = "immo_data.csv"

# Colonnes avec les champs contact ajoutés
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
        try:
            df = pd.read_csv(CSV_FILE)
            numeric_cols = ["Surface_m2", "Nb_pieces", "Nb_chambres", "Nb_sdb",
                            "Etage", "Annee_construction", "Prix_FCFA",
                            "Loyer_mensuel_FCFA", "Duree_marche_jours", "Satisfaction_vendeur"]
            for col in numeric_cols:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
            return df
        except Exception as e:
            st.error(f"Erreur lors du chargement des données : {e}")
            return pd.DataFrame(columns=COLONNES)
    return pd.DataFrame(columns=COLONNES)

def sauvegarder(nouvelle_ligne):
    """Sauvegarde une nouvelle ligne dans le CSV"""
    try:
        df = charger_donnees()
        nouvelle = pd.DataFrame([nouvelle_ligne])
        df = pd.concat([df, nouvelle], ignore_index=True)
        df.to_csv(CSV_FILE, index=False, encoding='utf-8-sig')
        st.cache_data.clear()
    except Exception as e:
        st.error(f"Erreur lors de la sauvegarde : {e}")

def calculer_prix_m2(df):
    """Calcule le prix médian au m² pour les ventes"""
    try:
        if len(df) == 0:
            return 0
        df_vente = df[df["Type_transaction"] == "Vente"].copy()
        if len(df_vente) > 0 and df_vente["Surface_m2"].sum() > 0:
            # Éviter la division par zéro
            df_vente = df_vente[df_vente["Surface_m2"] > 0]
            if len(df_vente) > 0:
                df_vente["Prix_m2"] = df_vente["Prix_FCFA"] / df_vente["Surface_m2"]
                return df_vente["Prix_m2"].median()
        return 0
    except Exception:
        return 0

def calculer_loyer_m2(df):
    """Calcule le loyer médian au m² pour les locations"""
    try:
        if len(df) == 0:
            return 0
        df_location = df[df["Type_transaction"] == "Location"].copy()
        if len(df_location) > 0 and df_location["Surface_m2"].sum() > 0:
            df_location = df_location[df_location["Surface_m2"] > 0]
            if len(df_location) > 0:
                df_location["Loyer_m2"] = df_location["Loyer_mensuel_FCFA"] / df_location["Surface_m2"]
                return df_location["Loyer_m2"].median()
        return 0
    except Exception:
        return 0

# ─── Sidebar (reste identique mais responsable) ──────────────────────────────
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
        try:
            derniers = df_global.tail(3)[["Date", "Ville", "Type_bien"]]
            for _, row in derniers.iterrows():
                st.markdown(f"• {str(row['Date'])[:10]} - {row['Ville']} - {row['Type_bien']}")
        except Exception:
            st.markdown("Aucune activité récente")

    st.markdown("---")
    st.markdown("*INF 232 EC2 — Analyse de données*")
    st.markdown("*2025–2026*")


#════════════════════════════════════════════════════════════════════════════
# PAGE 0 — ACCUEIL
# ════════════════════════════════════════════════════════════════════════════
if page == "🏠 Accueil":

    # Hero Section responsive
    st.markdown(f"""
    <div class="hero-container">
        <img src="{IMAGES['hero']}" style="width: 100%; height: auto; min-height: 200px; max-height: 400px; object-fit: cover; border-radius: 20px; box-shadow: 0 8px 25px rgba(0,0,0,0.15);">
        <div class="hero-overlay">
            <h1 style="color: white !important; margin: 0; font-size: clamp(1.5rem, 6vw, 3rem);">🏠 ImmoData</h1>
            <h1 style="color: #3498db !important; margin: 0; font-size: clamp(1.2rem, 5vw, 2.5rem);">Cameroun</h1>
            <p style="color: white !important; font-size: clamp(0.8rem, 3.5vw, 1.2rem); margin-top: 0.5rem;">Votre solution intelligente pour l'analyse du marché immobilier</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Statistiques rapides
    df = charger_donnees()
    
    st.markdown("---")
    st.markdown("### 📊 Aperçu du marché en temps réel")
    
    # Grille responsive avec st.columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);">
            <h2 style="color: white !important; font-size: clamp(1.2rem, 5vw, 1.8rem); margin: 0;">{len(df)}</h2>
            <p style="color: white !important; margin: 0; font-size: clamp(0.7rem, 2.5vw, 0.85rem);">Biens analysés</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        villes_count = df["Ville"].nunique() if len(df) > 0 else 0
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                    border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);">
            <h2 style="color: white !important; font-size: clamp(1.2rem, 5vw, 1.8rem); margin: 0;">{villes_count}</h2>
            <p style="color: white !important; margin: 0; font-size: clamp(0.7rem, 2.5vw, 0.85rem);">Villes couvertes</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        prix_moyen = df[df["Prix_FCFA"] > 0]["Prix_FCFA"].mean() if len(df) > 0 else 0
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
                    border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(79, 172, 254, 0.3);">
            <h2 style="color: white !important; font-size: clamp(1.2rem, 5vw, 1.8rem); margin: 0;">{prix_moyen/1000000:.1f}M</h2>
            <p style="color: white !important; margin: 0; font-size: clamp(0.7rem, 2.5vw, 0.85rem);">Prix moyen (FCFA)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        satisfaction = df["Satisfaction_vendeur"].mean() if len(df) > 0 else 0
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); 
                    border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center; color: white !important;
                    box-shadow: 0 4px 15px rgba(67, 233, 123, 0.3);">
            <h2 style="color: white !important; font-size: clamp(1.2rem, 5vw, 1.8rem); margin: 0;">{satisfaction:.1f}/10</h2>
            <p style="color: white !important; margin: 0; font-size: clamp(0.7rem, 2.5vw, 0.85rem);">Satisfaction</p>
        </div>
        """, unsafe_allow_html=True)

    # Section Fonctionnalités responsives
    st.markdown("---")
    st.markdown("## 🚀 Nos fonctionnalités")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="feature-card" style="background: white; border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1); height: 100%;">
            <img src="{IMAGES['collecte']}" style="width: 100%; height: auto; max-height: 150px; object-fit: cover; border-radius: 10px; margin-bottom: 0.8rem;">
            <h3 style="color: #2c3e50 !important; font-size: clamp(1rem, 4vw, 1.3rem);">📋 Collecte intelligente</h3>
            <p style="color: #6c757d !important; font-size: clamp(0.8rem, 3vw, 0.9rem);">Formulaire intuitif pour enregistrer facilement vos biens immobiliers</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="feature-card" style="background: white; border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1); height: 100%;">
            <img src="{IMAGES['analyse']}" style="width: 100%; height: auto; max-height: 150px; object-fit: cover; border-radius: 10px; margin-bottom: 0.8rem;">
            <h3 style="color: #2c3e50 !important; font-size: clamp(1rem, 4vw, 1.3rem);">📊 Analyses avancées</h3>
            <p style="color: #6c757d !important; font-size: clamp(0.8rem, 3vw, 0.9rem);">Visualisations interactives et analyses statistiques du marché</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown(f"""
        <div class="feature-card" style="background: white; border-radius: 15px; padding: clamp(0.8rem, 3vw, 1.2rem); text-align: center;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1); height: 100%;">
            <img src="{IMAGES['donnees']}" style="width: 100%; height: auto; max-height: 150px; object-fit: cover; border-radius: 10px; margin-bottom: 0.8rem;">
            <h3 style="color: #2c3e50 !important; font-size: clamp(1rem, 4vw, 1.3rem);">📁 Gestion des données</h3>
            <p style="color: #6c757d !important; font-size: clamp(0.8rem, 3vw, 0.9rem);">Export facile et filtrage avancé de vos données immobilières</p>
        </div>
        """, unsafe_allow_html=True)

    # CTA Section responsive
    st.markdown("---")
    st.markdown("## 🎯 Commencez dès maintenant !")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="cta-card" style="background: linear-gradient(135deg, #f8f9fa, #e9ecef); 
                    border-radius: 15px; padding: clamp(0.8rem, 4vw, 1.5rem); border: 2px solid #3498db;">
            <h3 style="color: #2c3e50 !important; font-size: clamp(1rem, 4vw, 1.2rem);">📋 Nouveau bien ?</h3>
            <p style="color: #6c757d !important; font-size: clamp(0.8rem, 3vw, 0.9rem);">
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
                    border-radius: 15px; padding: clamp(0.8rem, 4vw, 1.5rem); border: 2px solid #2ecc71;">
            <h3 style="color: #2c3e50 !important; font-size: clamp(1rem, 4vw, 1.2rem);">📊 Consultez les analyses</h3>
            <p style="color: #6c757d !important; font-size: clamp(0.8rem, 3vw, 0.9rem);">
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
        
        try:
            dernieres = df.tail(5)[["Date", "Ville", "Type_bien", "Type_transaction", "Prix_FCFA", "Loyer_mensuel_FCFA"]]
            
            for idx, row in dernieres.iterrows():
                with st.container():
                    col1, col2, col3, col4 = st.columns([2, 2, 1, 1])
                    with col1:
                        st.write(f"**{str(row['Date'])[:10]}**")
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
        except Exception:
            st.info("Aucune activité récente à afficher")

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; color: #6c757d !important;">
        <p style="font-size: clamp(0.7rem, 2.5vw, 0.85rem);">© 2025-2026 ImmoData Cameroun · INF 232 EC2 · Analyse de données</p>
        <p style="font-size: clamp(0.65rem, 2vw, 0.8rem);">Application développée pour la collecte et l'analyse de données immobilières au Cameroun</p>
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 1 — COLLECTE (version responsive - reste identique car déjà bien structurée)
# ════════════════════════════════════════════════════════════════════════════
if page == "📋 Collecte de données":

    st.markdown(f"""
    <div style="position: relative; text-align: center; margin-bottom: 1rem;">
        <img src="{IMAGES['hero']}" style="width: 100%; height: auto; max-height: 200px; object-fit: cover; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📋 Collecte de données immobilières")
    st.markdown("---")

    st.image(IMAGES["collecte"], use_container_width=True)

    st.markdown("### 📋 Progression du formulaire")
    progress = st.progress(0)

    st.markdown("---")

    with st.form("formulaire_bien", clear_on_submit=True):

        # Section contact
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

        # Section 1 : Identification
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

        # Section 2 : Localisation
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

        # Section 3 : Caractéristiques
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

        # Section 4 : Prix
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

        # Section 5 : Équipements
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

        # Section 6 : Autres infos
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
    <div style="position: relative; text-align: center; margin-bottom: 1rem;">
        <img src="{IMAGES['analyse']}" style="width: 100%; height: auto; max-height: 180px; object-fit: cover; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 📊 Analyse descriptive")
    st.markdown("---")

    df = charger_donnees()

    if len(df) == 0:
        st.warning("⚠️ Aucune donnée collectée pour le moment. Commencez par remplir le formulaire !")
        st.stop()

    # KPIs globaux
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
        moy_surface = round(df["Surface_m2"].mean(), 1) if len(df) > 0 else 0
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
        moy_satisfaction = round(df["Satisfaction_vendeur"].mean(), 1) if len(df) > 0 else 0
        st.markdown(f'''
        <div class="stat-box">
            <h2>{moy_satisfaction}/10</h2>
            <p>Satisfaction moyenne</p>
        </div>
        ''', unsafe_allow_html=True)

    st.markdown("---")
    
    if len(df) > 0:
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
                               font=dict(color='#212529'), height=400)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.pie(df, names="Type_transaction", title="Répartition par type de transaction",
                         color_discrete_sequence=px.colors.qualitative.Pastel)
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'), height=400)
            st.plotly_chart(fig, use_container_width=True)

        etat_counts = df["Etat_general"].value_counts().reset_index()
        etat_counts.columns = ["Etat_general", "count"]
        fig = px.bar(etat_counts, x="Etat_general", y="count", title="État général des biens",
                     color="Etat_general", color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                           plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'), height=400)
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            ville_counts = df["Ville"].value_counts().reset_index()
            ville_counts.columns = ["Ville", "Nombre"]
            fig = px.bar(ville_counts, x="Ville", y="Nombre", title="Nombre de biens par ville",
                         color="Ville", color_discrete_sequence=px.colors.qualitative.Bold)
            fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                               plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'), height=400)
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
                               xaxis_title="Commodité", yaxis_title="Nombre de biens", height=400)
            st.plotly_chart(fig, use_container_width=True)

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            df_vente = df[df["Prix_FCFA"] > 0].copy()
            if len(df_vente) > 0:
                fig = px.scatter(df_vente, x="Surface_m2", y="Prix_FCFA",
                                 color="Ville", size="Nb_pieces",
                                 title="Prix vs Surface par ville",
                                 labels={"Prix_FCFA": "Prix (FCFA)", "Surface_m2": "Surface (m²)"})
                fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                   font=dict(color='#212529'), height=400)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Aucune donnée de vente disponible")
        with col2:
            df_location = df[df["Loyer_mensuel_FCFA"] > 0].copy()
            if len(df_location) > 0:
                fig = px.box(df_location, x="Ville", y="Loyer_mensuel_FCFA",
                             title="Distribution des loyers par ville",
                             color="Ville")
                fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                                   plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'),
                                   yaxis_title="Loyer mensuel (FCFA)", height=400)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Aucune donnée de location disponible")

    with tab4:
        col1, col2 = st.columns(2)
        with col1:
            fig = px.histogram(df, x="Surface_m2", nbins=20, title="Distribution des surfaces",
                               color_discrete_sequence=['#3498db'])
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'), height=400)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.histogram(df, x="Nb_pieces", nbins=10, title="Distribution du nombre de pièces",
                               color_discrete_sequence=['#2ecc71'])
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                               font=dict(color='#212529'), height=400)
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
        if len(df_equip) > 0:
            fig = px.bar(df_equip, x="Équipement", y="Taux (%)", title="Taux d'équipement des biens",
                         color="Équipement", color_discrete_sequence=px.colors.qualitative.Set3)
            fig.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)',
                               plot_bgcolor='rgba(0,0,0,0)', font=dict(color='#212529'), height=400)
            st.plotly_chart(fig, use_container_width=True)

    if len(df) > 0:
        st.markdown("---")
        st.markdown("### 📊 Analyse croisée")

        col1, col2 = st.columns(2)
        with col1:
            pivot_index = st.selectbox("Lignes", ["Ville", "Type_bien", "Type_transaction", "Etat_general"])
        with col2:
            pivot_values = st.selectbox("Valeurs", ["Surface_m2", "Prix_FCFA", "Loyer_mensuel_FCFA", "Satisfaction_vendeur"])

        if pivot_index in df.columns and pivot_values in df.columns:
            try:
                pivot_table = pd.pivot_table(df, values=pivot_values, index=pivot_index,
                                             aggfunc=['count', 'mean', 'median']).round(2)
                st.dataframe(pivot_table, use_container_width=True)
            except Exception as e:
                st.warning(f"Impossible de créer le tableau croisé : {e}")


# ════════════════════════════════════════════════════════════════════════════
# PAGE 3 — ANALYSES AVANCÉES
# ════════════════════════════════════════════════════════════════════════════
elif page == "📈 Analyses avancées":

    st.markdown(f"""
    <div style="position: relative; text-align: center; margin-bottom: 1rem;">
        <img src="{IMAGES['donnees']}" style="width: 100%; height: auto; max-height: 180px; object-fit: cover; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 📈 Analyses avancées")
    st.markdown("---")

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
                df_vente = df_vente[df_vente["Surface_m2"] > 0].copy()
                if len(df_vente) > 0:
                    df_vente["Prix_m2"] = df_vente["Prix_FCFA"] / df_vente["Surface_m2"]
                    prix_m2_ville = df_vente.groupby("Ville")["Prix_m2"].agg(['mean', 'median', 'count']).round(0)
                    prix_m2_ville = prix_m2_ville[prix_m2_ville['count'] >= 2].sort_values('median', ascending=False)
                    if len(prix_m2_ville) > 0:
                        fig = px.bar(prix_m2_ville, y=prix_m2_ville.index, x='median',
                                     title="Prix médian au m² par ville (vente)",
                                     labels={'median': 'Prix au m² (FCFA)', 'index': 'Ville'},
                                     orientation='h', color='median',
                                     color_continuous_scale='Blues')
                        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                           font=dict(color='#212529'), height=500)
                        st.plotly_chart(fig, use_container_width=True)

        with col2:
            df_location = df[df["Type_transaction"] == "Location"].copy()
            if len(df_location) > 0:
                df_location = df_location[df_location["Surface_m2"] > 0].copy()
                if len(df_location) > 0:
                    df_location["Loyer_m2"] = df_location["Loyer_mensuel_FCFA"] / df_location["Surface_m2"]
                    loyer_m2_ville = df_location.groupby("Ville")["Loyer_m2"].agg(['mean', 'median', 'count']).round(0)
                    loyer_m2_ville = loyer_m2_ville[loyer_m2_ville['count'] >= 2].sort_values('median', ascending=False)
                    if len(loyer_m2_ville) > 0:
                        fig = px.bar(loyer_m2_ville, y=loyer_m2_ville.index, x='median',
                                     title="Loyer médian au m² par ville (location)",
                                     labels={'median': 'Loyer au m² (FCFA)', 'index': 'Ville'},
                                     orientation='h', color='median',
                                     color_continuous_scale='Greens')
                        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                           font=dict(color='#212529'), height=500)
                        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.markdown("### 🏆 Classement des biens")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Top 5 - Meilleurs rapports qualité/prix**")
            df_vente = df[df["Prix_FCFA"] > 0].copy()
            if len(df_vente) > 0:
                df_vente = df_vente[df_vente["Surface_m2"] > 0].copy()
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
            try:
                df["Date_clean"] = pd.to_datetime(df["Date"], format="%d/%m/%Y %H:%M", errors='coerce')
                df["Mois"] = df["Date_clean"].dt.to_period("M")

                col1, col2 = st.columns(2)
                with col1:
                    enregistrements_mois = df.groupby("Mois").size().reset_index(name="Nombre")
                    enregistrements_mois = enregistrements_mois.dropna()
                    if len(enregistrements_mois) > 0:
                        enregistrements_mois["Mois"] = enregistrements_mois["Mois"].astype(str)
                        fig = px.line(enregistrements_mois, x="Mois", y="Nombre",
                                      title="Évolution du nombre d'enregistrements",
                                      markers=True, line_shape='spline')
                        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                           font=dict(color='#212529'), height=400)
                        st.plotly_chart(fig, use_container_width=True)

                with col2:
                    prix_mois = df[df["Prix_FCFA"] > 0].groupby("Mois")["Prix_FCFA"].mean().reset_index()
                    prix_mois = prix_mois.dropna()
                    if len(prix_mois) > 0:
                        prix_mois["Mois"] = prix_mois["Mois"].astype(str)
                        fig = px.bar(prix_mois, x="Mois", y="Prix_FCFA",
                                     title="Évolution du prix moyen de vente",
                                     color="Prix_FCFA", color_continuous_scale='Blues')
                        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                                           font=dict(color='#212529'), height=400)
                        st.plotly_chart(fig, use_container_width=True)
            except Exception as e:
                st.warning(f"Impossible d'analyser les tendances temporelles : {e}")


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
            prix_max_val = int(df["Prix_FCFA"].max()) if df["Prix_FCFA"].max() > 0 else 100000000
            prix_min, prix_max = st.slider(
                "Fourchette de prix (FCFA)",
                min_value=0,
                max_value=prix_max_val,
                value=(0, prix_max_val),
                step=1000000,
                format="%d"
            )
        with col2:
            surface_max_val = int(df["Surface_m2"].max()) if df["Surface_m2"].max() > 0 else 500
            surface_min, surface_max = st.slider(
                "Surface (m²)",
                min_value=0,
                max_value=surface_max_val,
                value=(0, surface_max_val),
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
        try:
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
        except Exception as e:
            st.warning(f"Export Excel non disponible : {e}")

    with col3:
        if st.button("🗑️ Réinitialiser tous les filtres", use_container_width=True):
            st.rerun()

    if len(df_filtre) > 0:
        with st.expander("📊 Statistiques sur les données filtrées"):
            st.dataframe(df_filtre.describe(), use_container_width=True)
