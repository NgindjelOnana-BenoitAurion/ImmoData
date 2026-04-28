import streamlit as st
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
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
    initial_sidebar_state="collapsed"
)

# ─── CSS RESPONSIVE COMPLET ──────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

    /* ══════════════════════════════════════════
       BASE — s'applique à tous les écrans
    ══════════════════════════════════════════ */
    * {
        font-family: 'Poppins', sans-serif !important;
        box-sizing: border-box !important;
    }

    .main  { background-color: #f4f6fb; }
    .stApp { background: linear-gradient(160deg, #f0f4ff 0%, #fafbff 60%, #f5f0ff 100%); }

    /* Supprimer les marges excessives de Streamlit sur mobile */
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-top: 1rem !important;
        max-width: 100% !important;
    }

    /* ── Titres ── */
    h1, h2, h3 { color: #1e3a5f !important; font-weight: 700 !important; word-break: break-word; }

    /* ── Labels ── */
    label,
    div[data-testid="stWidgetLabel"] p,
    div[data-testid="stWidgetLabel"],
    .stTextInput label, .stSelectbox label,
    .stNumberInput label, .stSlider label {
        color: #1e3a5f !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
    }

    /* ── Champs ── */
    input, textarea {
        background: #ffffff !important;
        color: #1e3a5f !important;
        border: 1.5px solid #c5d5e8 !important;
        border-radius: 10px !important;
        font-size: 16px !important; /* évite le zoom auto sur iOS */
    }
    .stSelectbox div[data-baseweb="select"] {
        background: #ffffff !important;
        border: 1.5px solid #c5d5e8 !important;
        border-radius: 10px !important;
        font-size: 16px !important;
    }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3a5f 0%, #2d5986 60%, #1a2f4a 100%) !important;
    }
    section[data-testid="stSidebar"] * { color: #ffffff !important; }

    /* ── Hero banner responsive ── */
    .hero-banner {
        position: relative;
        border-radius: 16px;
        overflow: hidden;
        margin-bottom: 1.5rem;
        width: 100%;
        box-shadow: 0 8px 30px rgba(30,58,95,0.15);
    }
    .hero-banner img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        filter: brightness(0.5);
        display: block;
    }
    .hero-content {
        position: absolute;
        bottom: 0; left: 0; right: 0;
        padding: 1.5rem 2rem;
        background: linear-gradient(to top, rgba(10,20,40,0.9) 0%, transparent 100%);
    }
    .hero-content h1 {
        font-size: clamp(1.3rem, 4vw, 2.5rem) !important;
        color: #ffffff !important;
        margin: 0 0 0.3rem !important;
        font-weight: 800 !important;
        text-shadow: 0 2px 8px rgba(0,0,0,0.4);
    }
    .hero-content p {
        color: #c8dff5 !important;
        font-size: clamp(0.75rem, 2vw, 1rem) !important;
        margin: 0 !important;
    }

    /* ── Stat box ── */
    .stat-box {
        background: #ffffff;
        border: 1px solid rgba(45,89,134,0.12);
        border-radius: 14px;
        padding: 1rem 0.8rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(30,58,95,0.08);
        transition: transform 0.2s;
        margin-bottom: 0.8rem;
        width: 100%;
    }
    .stat-box:hover { transform: translateY(-3px); }
    .stat-box .icon { font-size: 1.5rem; display: block; margin-bottom: 0.3rem; }
    .stat-box h2 {
        color: #2d5986 !important;
        font-size: clamp(1.2rem, 3vw, 1.8rem) !important;
        margin: 0 !important;
        font-weight: 800 !important;
    }
    .stat-box p {
        color: #7090b0 !important;
        font-size: 0.7rem !important;
        margin: 0.2rem 0 0 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* ── Cards types de biens ── */
    .bien-card {
        background: #ffffff;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(30,58,95,0.1);
        margin-bottom: 0.8rem;
        width: 100%;
    }
    .bien-card img { width: 100%; height: 100px; object-fit: cover; }
    .bien-card-body { padding: 0.5rem 0.7rem; }
    .bien-card-body h4 {
        color: #1e3a5f !important;
        font-size: 0.8rem !important;
        margin: 0 !important;
        font-weight: 700 !important;
    }

    /* ── Section header ── */
    .section-header {
        background: linear-gradient(90deg, rgba(45,89,134,0.08) 0%, transparent 100%);
        padding: 0.7rem 1rem;
        border-left: 4px solid #2d5986;
        margin: 1.2rem 0 0.8rem;
        border-radius: 0 8px 8px 0;
        color: #1e3a5f !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
    }
    .section-header-contact {
        background: linear-gradient(90deg, rgba(155,89,182,0.08) 0%, transparent 100%);
        padding: 0.7rem 1rem;
        border-left: 4px solid #9b59b6;
        margin: 1.2rem 0 0.8rem;
        border-radius: 0 8px 8px 0;
        color: #1e3a5f !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
    }

    /* ── Boutons ── */
    .stButton > button {
        background: linear-gradient(135deg, #2d5986, #1e3a5f) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        width: 100% !important;
        padding: 0.7rem 1rem !important;
        box-shadow: 0 4px 12px rgba(30,58,95,0.25) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(30,58,95,0.35) !important;
    }

    /* ── Download button ── */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #27ae60, #2ecc71) !important;
        color: white !important; border: none !important;
        border-radius: 10px !important; font-weight: 700 !important;
        width: 100% !important;
    }

    /* ── Success box ── */
    .success-box {
        background: linear-gradient(135deg, #e8fdf2, #d0fae5);
        border: 2px solid #27ae60;
        border-radius: 14px;
        padding: 1.2rem;
        color: #1a7a45 !important;
        text-align: center;
        font-weight: 700;
        font-size: clamp(0.9rem, 2.5vw, 1.1rem);
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] {
        background: #e8eef6 !important;
        border-radius: 10px !important;
        padding: 3px !important;
        gap: 3px !important;
        flex-wrap: wrap !important;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 7px !important;
        color: #5070a0 !important;
        font-weight: 600 !important;
        font-size: clamp(0.7rem, 2vw, 0.85rem) !important;
        padding: 6px 10px !important;
    }
    .stTabs [aria-selected="true"] {
        background: #2d5986 !important;
        color: #ffffff !important;
    }

    /* ── Metrics ── */
    div[data-testid="stMetricValue"] { color: #2d5986 !important; font-weight: 800 !important; }
    div[data-testid="stMetricLabel"] { color: #5070a0 !important; font-size: 0.8rem !important; }
    [data-testid="stMetric"] {
        background: white;
        padding: 0.8rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }

    /* ── Divider ── */
    .custom-divider {
        height: 2px;
        background: linear-gradient(to right, transparent, #c5d5e8, transparent);
        margin: 1.2rem 0;
        border: none;
    }

    /* ── Info box ── */
    .info-box {
        background: linear-gradient(135deg, #e8f4fd, #ddeeff);
        border: 1px solid #a0c4e8;
        border-radius: 12px;
        padding: 0.8rem 1rem;
        margin-bottom: 1rem;
    }
    .info-box p { color: #1e4a7a !important; font-size: 0.85rem !important; margin: 0 !important; }

    /* ── Texte général ── */
    p, span { color: #2a3f5f; }
    .stMarkdown p { color: #3a5070 !important; }
    .stDataFrame { border-radius: 10px !important; }
    .stProgress > div > div > div > div { background: #2d5986 !important; }

    /* ══════════════════════════════════════════
       MOBILE — écrans ≤ 768px
    ══════════════════════════════════════════ */
    @media (max-width: 768px) {

        /* Réduire les paddings */
        .block-container {
            padding-left: 0.5rem !important;
            padding-right: 0.5rem !important;
        }

        /* Hero plus petit sur mobile */
        .hero-banner { border-radius: 12px; margin-bottom: 1rem; }
        .hero-content { padding: 1rem 1.2rem; }

        /* Colonnes Streamlit → une seule colonne sur mobile */
        [data-testid="column"] {
            width: 100% !important;
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }

        /* Stat boxes plus petites */
        .stat-box { padding: 0.8rem 0.5rem; border-radius: 10px; }
        .stat-box h2 { font-size: 1.3rem !important; }
        .stat-box p { font-size: 0.65rem !important; }

        /* Images des types de biens */
        .bien-card img { height: 80px; }

        /* Boutons pleine largeur */
        .stButton > button, .stDownloadButton > button {
            font-size: 0.85rem !important;
            padding: 0.6rem !important;
        }

        /* Tabs scrollables */
        .stTabs [data-baseweb="tab-list"] {
            overflow-x: auto !important;
            flex-wrap: nowrap !important;
        }
        .stTabs [data-baseweb="tab"] {
            white-space: nowrap !important;
            font-size: 0.7rem !important;
            padding: 5px 8px !important;
        }

        /* Graphiques Plotly */
        .js-plotly-plot { width: 100% !important; }

        /* Section header */
        .section-header, .section-header-contact {
            font-size: 0.85rem !important;
            padding: 0.5rem 0.8rem;
        }

        /* Inputs plus grands sur mobile pour le confort */
        input, select, textarea {
            font-size: 16px !important;
            min-height: 44px !important;
        }

        /* Réduire les marges des titres */
        h1 { font-size: 1.5rem !important; }
        h2 { font-size: 1.2rem !important; }
        h3 { font-size: 1rem !important; }

        /* Sidebar toggle visible */
        [data-testid="collapsedControl"] { display: flex !important; }
    }

    /* ══════════════════════════════════════════
       TRÈS PETIT — écrans ≤ 480px (petits phones)
    ══════════════════════════════════════════ */
    @media (max-width: 480px) {
        .block-container {
            padding-left: 0.3rem !important;
            padding-right: 0.3rem !important;
        }
        .hero-content { padding: 0.8rem 1rem; }
        .stat-box h2 { font-size: 1.1rem !important; }
        .bien-card img { height: 70px; }
    }
</style>
""", unsafe_allow_html=True)

# ─── Données ─────────────────────────────────────────────────────────────────
CSV_FILE = "immo_data.csv"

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

IMAGE_TYPE_MAP = {
    "Appartement": IMAGES["appartement"], "Villa": IMAGES["villa"],
    "Studio": IMAGES["studio"], "Duplex": IMAGES["duplex"],
    "Terrain": IMAGES["terrain"], "Bureau": IMAGES["bureau"],
    "Maison": IMAGES["villa"], "Commerce": IMAGES["bureau"]
}

@st.cache_data
def charger_donnees():
    if os.path.exists(CSV_FILE):
        df = pd.read_csv(CSV_FILE)
        for col in ["Surface_m2","Nb_pieces","Nb_chambres","Nb_sdb","Etage",
                    "Annee_construction","Prix_FCFA","Loyer_mensuel_FCFA",
                    "Duree_marche_jours","Satisfaction_vendeur"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
    return pd.DataFrame(columns=COLONNES)

def sauvegarder(ligne):
    df = charger_donnees()
    df = pd.concat([df, pd.DataFrame([ligne])], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    st.cache_data.clear()

def calculer_prix_m2(df):
    dv = df[df["Type_transaction"]=="Vente"].copy()
    if len(dv) > 0 and dv["Surface_m2"].sum() > 0:
        dv["p"] = dv["Prix_FCFA"] / dv["Surface_m2"]
        return dv["p"].median()
    return 0

def calculer_loyer_m2(df):
    dl = df[df["Type_transaction"]=="Location"].copy()
    if len(dl) > 0 and dl["Surface_m2"].sum() > 0:
        dl["l"] = dl["Loyer_mensuel_FCFA"] / dl["Surface_m2"]
        return dl["l"].median()
    return 0

def style_fig(fig):
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(255,255,255,0.6)',
        font=dict(color='#1e3a5f', family='Poppins'),
        margin=dict(t=40, b=20, l=10, r=10),
        autosize=True
    )
    return fig

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image(IMAGES["sidebar"], use_container_width=True)
    st.markdown("## 🏠 ImmoData Cameroun")
    st.markdown("---")
    page = st.radio("Navigation", [
        "🏠 Accueil", "📋 Collecte de données",
        "📊 Analyse descriptive", "📈 Analyses avancées", "📁 Voir les données"
    ], label_visibility="collapsed")
    st.markdown("---")
    df_g = charger_donnees()
    col1, col2 = st.columns(2)
    with col1: st.metric("📊 Total", len(df_g))
    with col2: st.metric("🏙️ Villes", df_g["Ville"].nunique() if len(df_g)>0 else 0)
    if len(df_g) > 0:
        st.markdown("---")
        st.markdown("### 🕐 Récents")
        for _, r in df_g.tail(3)[["Date","Ville","Type_bien"]].iterrows():
            st.markdown(f"• {r['Date'][:10]} — {r['Ville']} — {r['Type_bien']}")
    st.markdown("---")
    st.caption("INF 232 EC2 · 2024–2025")


# ════════════════════════════════════════════════════════════════════════════
# PAGE 0 — ACCUEIL
# ════════════════════════════════════════════════════════════════════════════
if page == "🏠 Accueil":

    st.markdown(f"""
    <div class="hero-banner" style="height: clamp(180px, 35vw, 350px);">
        <img src="{IMAGES['hero']}" alt="ImmoData"/>
        <div class="hero-content">
            <h1>🏠 ImmoData Cameroun</h1>
            <p>Votre solution intelligente pour l'analyse du marché immobilier</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    st.markdown("### 📊 Aperçu du marché")
    c1, c2, c3, c4 = st.columns(4)
    prix_m = df[df["Prix_FCFA"]>0]["Prix_FCFA"].mean() if len(df)>0 else 0
    satis  = df["Satisfaction_vendeur"].mean() if len(df)>0 else 0

    cards = [
        (c1,"🏠", len(df),           "Biens analysés",   "#667eea","#764ba2"),
        (c2,"🏙️", df["Ville"].nunique() if len(df)>0 else 0, "Villes", "#f093fb","#f5576c"),
        (c3,"💰", f"{prix_m/1e6:.1f}M", "Prix moy. (FCFA)", "#4facfe","#00f2fe"),
        (c4,"⭐", f"{satis:.1f}/10",  "Satisfaction",     "#43e97b","#38f9d7"),
    ]
    for col, icon, val, label, c1h, c2h in cards:
        with col:
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,{c1h},{c2h});
                        border-radius:14px; padding:1rem; text-align:center;
                        box-shadow:0 4px 15px rgba(0,0,0,0.12); margin-bottom:0.5rem;">
                <div style="font-size:1.5rem;">{icon}</div>
                <h2 style="color:white!important;font-size:clamp(1.2rem,3vw,2rem);margin:0;">{val}</h2>
                <p style="color:rgba(255,255,255,0.85)!important;font-size:0.72rem;margin:0;">{label}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
    st.markdown("## 🚀 Fonctionnalités")

    c1, c2, c3 = st.columns(3)
    feats = [
        (c1, IMAGES["collecte"],  "📋 Collecte intelligente",
         "Formulaire intuitif pour enregistrer facilement vos biens"),
        (c2, IMAGES["analyse"],   "📊 Analyses avancées",
         "Visualisations interactives et statistiques du marché"),
        (c3, IMAGES["donnees"],   "📁 Gestion des données",
         "Export CSV/Excel et filtrage avancé"),
    ]
    for col, img, titre, desc in feats:
        with col:
            st.markdown(f"""
            <div style="background:white; border-radius:14px; overflow:hidden;
                        box-shadow:0 4px 15px rgba(0,0,0,0.08); margin-bottom:1rem;">
                <img src="{img}" style="width:100%;height:clamp(100px,20vw,150px);object-fit:cover;"/>
                <div style="padding:1rem;">
                    <h3 style="color:#1e3a5f!important;font-size:clamp(0.85rem,2vw,1rem);margin:0 0 0.4rem;">{titre}</h3>
                    <p style="color:#6c757d!important;font-size:clamp(0.75rem,1.8vw,0.88rem);margin:0;">{desc}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

    if len(df) > 0:
        st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
        st.markdown("### 📌 Dernières activités")
        for _, r in df.tail(5).iterrows():
            prix_affiche = f"{r['Prix_FCFA']/1e6:.1f}M FCFA" if r['Prix_FCFA']>0 else f"{r['Loyer_mensuel_FCFA']/1000:.0f}k FCFA/mois"
            st.markdown(f"""
            <div style="background:white;border-radius:10px;padding:0.7rem 1rem;
                        margin-bottom:0.5rem;box-shadow:0 2px 8px rgba(0,0,0,0.05);
                        display:flex;justify-content:space-between;flex-wrap:wrap;gap:0.3rem;">
                <span style="color:#1e3a5f;font-weight:600;font-size:0.85rem;">🏠 {r['Type_bien']} · {r['Ville']}</span>
                <span style="color:#2d5986;font-size:0.8rem;">📅 {str(r['Date'])[:10]}</span>
                <span style="color:#27ae60;font-weight:600;font-size:0.8rem;">💰 {prix_affiche}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center;padding:1.5rem;color:#6c757d;font-size:0.8rem;">
        © 2024–2025 ImmoData Cameroun · INF 232 EC2
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 1 — COLLECTE
# ════════════════════════════════════════════════════════════════════════════
elif page == "📋 Collecte de données":

    st.markdown(f"""
    <div class="hero-banner" style="height:clamp(140px,25vw,220px);">
        <img src="{IMAGES['collecte']}" alt="Collecte"/>
        <div class="hero-content">
            <h1>📋 Collecte de données</h1>
            <p>Enregistrez un bien immobilier · INF 232 EC2</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <p>📝 Remplissez le formulaire. Les champs marqués <strong style="color:#e74c3c;">*</strong> sont obligatoires.</p>
    </div>
    """, unsafe_allow_html=True)

    # Types de biens — grille responsive
    st.markdown("### 🖼️ Types de biens")
    c1, c2, c3 = st.columns(3)
    biens = [
        (c1,"🏢","Appartement",IMAGES["appartement"]),
        (c2,"🏡","Villa",      IMAGES["villa"]),
        (c3,"🛋️","Studio",     IMAGES["studio"]),
        (c1,"🏘️","Duplex",     IMAGES["duplex"]),
        (c2,"🌿","Terrain",    IMAGES["terrain"]),
        (c3,"💼","Bureau",     IMAGES["bureau"]),
    ]
    for col, icon, nom, url in biens:
        with col:
            st.markdown(f"""
            <div class="bien-card">
                <img src="{url}" alt="{nom}"/>
                <div class="bien-card-body"><h4>{icon} {nom}</h4></div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
    progress = st.progress(0)

    with st.form("formulaire_bien", clear_on_submit=True):

        # Contact
        st.markdown('<div class="section-header-contact">👤 Informations du contact</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: nom_contact    = st.text_input("Nom *",    placeholder="Ex: MBARGA")
        with c2: prenom_contact = st.text_input("Prénom *", placeholder="Ex: Jean-Paul")
        c1, c2 = st.columns(2)
        with c1: telephone_contact = st.text_input("Téléphone", placeholder="6XX XXX XXX")
        with c2: role_contact = st.selectbox("Rôle", ["Propriétaire","Agent immobilier","Mandataire","Locataire","Autre"])
        progress.progress(10)

        # Identification
        st.markdown('<div class="section-header">🏗️ Identification du bien</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1: type_bien        = st.selectbox("Type *", ["-- Sélectionner --","Appartement","Villa","Studio","Duplex","Maison","Terrain","Bureau","Commerce"])
        with c2: type_transaction = st.selectbox("Transaction *", ["-- Sélectionner --","Vente","Location","Location-vente"])
        with c3: etat_general     = st.selectbox("État *", ["-- Sélectionner --","Neuf","Bon état","État moyen","À rénover"])
        if type_bien != "-- Sélectionner --" and type_bien in IMAGE_TYPE_MAP:
            st.image(IMAGE_TYPE_MAP[type_bien], caption=f"Exemple : {type_bien}", use_container_width=True)
        progress.progress(25)

        # Localisation
        st.markdown('<div class="section-header">📍 Localisation</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: ville   = st.selectbox("Ville *", ["-- Sélectionner --","Yaoundé","Douala","Bafoussam","Garoua","Maroua","Bamenda","Bertoua","Ngaoundéré","Autre"])
        with c2: quartier = st.text_input("Quartier *", placeholder="Ex: Bastos, Bonapriso...")
        c1, c2, c3 = st.columns(3)
        with c1: proche_ecole   = st.selectbox("🏫 École ?",   ["Non","Oui"])
        with c2: proche_marche  = st.selectbox("🛒 Marché ?",  ["Non","Oui"])
        with c3: proche_hopital = st.selectbox("🏥 Hôpital ?", ["Non","Oui"])
        progress.progress(40)

        # Caractéristiques
        st.markdown('<div class="section-header">📐 Caractéristiques</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: surface    = st.number_input("📏 Surface (m²) *",   min_value=0.0, step=5.0,  value=100.0)
        with c2: nb_pieces  = st.number_input("🚪 Nb pièces *",       min_value=0,   step=1,    value=3)
        c1, c2 = st.columns(2)
        with c1: nb_chambres = st.number_input("🛏️ Nb chambres *",    min_value=0, step=1, value=2)
        with c2: nb_sdb      = st.number_input("🚿 Salles de bain",   min_value=0, step=1, value=1)
        c1, c2 = st.columns(2)
        with c1: etage              = st.number_input("🏢 Étage",               min_value=0, step=1, value=0)
        with c2: annee_construction = st.number_input("📅 Année construction",  min_value=1900, max_value=datetime.now().year, value=2015)
        progress.progress(55)

        # Prix
        st.markdown('<div class="section-header">💰 Prix & Finances</div>', unsafe_allow_html=True)
        if type_transaction in ["Vente","Location-vente"]:
            prix = st.number_input("💵 Prix de vente (FCFA) *", min_value=0, step=1000000, format="%d", value=50000000)
            if prix > 0: st.caption(f"≈ {prix/1e6:.1f} millions FCFA")
        else:
            prix = 0
            st.info("Prix non applicable pour location simple.")
        if type_transaction in ["Location","Location-vente"]:
            loyer = st.number_input("🏷️ Loyer mensuel (FCFA) *", min_value=0, step=50000, format="%d", value=150000)
            if loyer > 0: st.caption(f"≈ {loyer/1000:.0f}k FCFA/mois")
        else:
            loyer = 0
            st.info("Loyer non applicable pour vente simple.")
        progress.progress(70)

        # Équipements
        st.markdown('<div class="section-header">🔧 Équipements</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            meuble  = st.selectbox("🛋️ Meublé ?",    ["Non","Oui"])
            parking = st.selectbox("🚗 Parking ?",   ["Non","Oui"])
        with c2:
            jardin        = st.selectbox("🌳 Jardin ?",        ["Non","Oui"])
            climatisation = st.selectbox("❄️ Climatisation ?", ["Non","Oui"])
        with c3:
            groupe_elec  = st.selectbox("⚡ Groupe élec. ?", ["Non","Oui"])
            eau_courante = st.selectbox("💧 Eau courante ?",  ["Non","Oui"])
        internet = st.selectbox("🌐 Internet ?", ["Non","Oui"])
        progress.progress(85)

        # Infos sup
        st.markdown('<div class="section-header">📅 Infos supplémentaires</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: duree_marche = st.number_input("⏳ Jours sur le marché", min_value=0, step=1, value=30)
        with c2:
            satisfaction = st.slider("😊 Satisfaction (1–10)", 1, 10, 7)
            st.caption("⭐" * satisfaction + "☆" * (10-satisfaction))
        progress.progress(100)

        st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
        submitted = st.form_submit_button("✅ Enregistrer le bien immobilier", use_container_width=True)

    if submitted:
        erreurs = []
        if not nom_contact.strip():                          erreurs.append("Nom")
        if not prenom_contact.strip():                       erreurs.append("Prénom")
        if type_bien == "-- Sélectionner --":                erreurs.append("Type de bien")
        if type_transaction == "-- Sélectionner --":         erreurs.append("Transaction")
        if etat_general == "-- Sélectionner --":             erreurs.append("État général")
        if ville == "-- Sélectionner --":                    erreurs.append("Ville")
        if not quartier.strip():                             erreurs.append("Quartier")
        if surface <= 0:                                     erreurs.append("Surface")
        if nb_pieces <= 0:                                   erreurs.append("Nb pièces")
        if nb_chambres <= 0:                                 erreurs.append("Nb chambres")
        if type_transaction in ["Vente","Location-vente"] and prix <= 0: erreurs.append("Prix de vente")
        if type_transaction in ["Location","Location-vente"] and loyer <= 0: erreurs.append("Loyer")

        if erreurs:
            st.error(f"⚠️ Champs manquants : **{', '.join(erreurs)}**")
        else:
            sauvegarder({
                "Date": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "Nom_contact": nom_contact.strip().upper(),
                "Prenom_contact": prenom_contact.strip().capitalize(),
                "Telephone_contact": telephone_contact.strip(),
                "Role_contact": role_contact,
                "Type_bien": type_bien, "Type_transaction": type_transaction,
                "Ville": ville, "Quartier": quartier,
                "Surface_m2": surface, "Nb_pieces": nb_pieces,
                "Nb_chambres": nb_chambres, "Nb_sdb": nb_sdb,
                "Etage": etage, "Annee_construction": annee_construction,
                "Etat_general": etat_general, "Prix_FCFA": prix,
                "Loyer_mensuel_FCFA": loyer, "Meuble": meuble,
                "Parking": parking, "Jardin": jardin, "Climatisation": climatisation,
                "Groupe_electrogene": groupe_elec, "Eau_courante": eau_courante,
                "Internet": internet, "Proche_ecole": proche_ecole,
                "Proche_marche": proche_marche, "Proche_hopital": proche_hopital,
                "Duree_marche_jours": duree_marche, "Satisfaction_vendeur": satisfaction
            })
            st.markdown("""
            <div class="success-box">
                ✅ Bien enregistré avec succès !<br>
                <span style="font-size:0.85rem;font-weight:400;">
                Consultez "Analyse descriptive" pour les statistiques.
                </span>
            </div>
            """, unsafe_allow_html=True)
            st.balloons()


# ════════════════════════════════════════════════════════════════════════════
# PAGE 2 — ANALYSE DESCRIPTIVE
# ════════════════════════════════════════════════════════════════════════════
elif page == "📊 Analyse descriptive":

    st.markdown(f"""
    <div class="hero-banner" style="height:clamp(130px,22vw,200px);">
        <img src="{IMAGES['analyse']}" alt="Analyse"/>
        <div class="hero-content">
            <h1>📊 Analyse descriptive</h1>
            <p>Statistiques et visualisations interactives</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()
    if len(df) == 0:
        st.warning("⚠️ Aucune donnée. Remplissez d'abord le formulaire !")
        st.stop()

    st.markdown("### 🔢 Indicateurs clés")
    c1, c2, c3, c4, c5 = st.columns(5)
    kpis = [
        (c1,"🏠",len(df),"Biens"),
        (c2,"📏",f"{df['Surface_m2'].mean():.0f}m²","Surface moy."),
        (c3,"💰",f"{calculer_prix_m2(df)/1000:.0f}k","Prix /m²"),
        (c4,"🏷️",f"{calculer_loyer_m2(df):.0f}","Loyer /m²"),
        (c5,"⭐",f"{df['Satisfaction_vendeur'].mean():.1f}","Satisfaction"),
    ]
    for col, icon, val, label in kpis:
        with col:
            st.markdown(f"""
            <div class="stat-box">
                <span class="icon">{icon}</span>
                <h2>{val}</h2>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("🏙️ Villes", df["Ville"].nunique())
    with c2: st.metric("🗺️ Quartiers", df["Quartier"].nunique())
    with c3: st.metric("📐 Surface tot.", f"{df['Surface_m2'].sum():,.0f}m²")
    with c4: st.metric("🏚️ Âge moy.", f"{datetime.now().year - df['Annee_construction'].mean():.0f} ans")

    st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)

    # Stats numériques
    col_img, col_stats = st.columns([1,2])
    with col_img:
        st.image(IMAGES["hero"], use_container_width=True)
    with col_stats:
        st.markdown("### 📐 Statistiques numériques")
        nc = ["Surface_m2","Nb_pieces","Nb_chambres","Prix_FCFA","Loyer_mensuel_FCFA","Satisfaction_vendeur"]
        nc = [c for c in nc if c in df.columns]
        sd = df[nc].describe().T.round(2)
        sd.columns = ["N","Moy.","Écart-type","Min","Q1","Médiane","Q3","Max"]
        sd.index = [c.replace("_"," ").replace("FCFA","(FCFA)") for c in sd.index]
        st.dataframe(sd, use_container_width=True)

    st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
    st.markdown("### 📈 Visualisations")

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🏗️ Types","📍 Villes","💰 Prix","📊 Distrib.","🔧 Équip."])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            fig = px.pie(df, names="Type_bien", title="Types de biens", hole=0.4,
                         color_discrete_sequence=px.colors.qualitative.Set3)
            st.plotly_chart(style_fig(fig), use_container_width=True)
        with c2:
            fig = px.pie(df, names="Type_transaction", title="Transactions", hole=0.4,
                         color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(style_fig(fig), use_container_width=True)
        vc = df["Etat_general"].value_counts().reset_index()
        fig = px.bar(vc, x="Etat_general", y="count", title="État général",
                     color="Etat_general", color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False)
        st.plotly_chart(style_fig(fig), use_container_width=True)

    with tab2:
        vcount = df["Ville"].value_counts().reset_index()
        vcount.columns = ["Ville","Nombre"]
        fig = px.bar(vcount, x="Ville", y="Nombre", title="Biens par ville",
                     color="Ville", color_discrete_sequence=px.colors.qualitative.Bold)
        fig.update_layout(showlegend=False)
        st.plotly_chart(style_fig(fig), use_container_width=True)

    with tab3:
        df_v = df[df["Prix_FCFA"]>0]
        if len(df_v) > 0:
            fig = px.scatter(df_v, x="Surface_m2", y="Prix_FCFA", color="Ville",
                             size="Nb_pieces", title="Prix vs Surface")
            st.plotly_chart(style_fig(fig), use_container_width=True)

    with tab4:
        c1, c2 = st.columns(2)
        with c1:
            fig = px.histogram(df, x="Surface_m2", nbins=15, title="Distribution surfaces",
                               color_discrete_sequence=['#2d5986'])
            st.plotly_chart(style_fig(fig), use_container_width=True)
        with c2:
            fig = px.histogram(df, x="Nb_pieces", nbins=10, title="Distribution pièces",
                               color_discrete_sequence=['#27ae60'])
            st.plotly_chart(style_fig(fig), use_container_width=True)

    with tab5:
        eqs = ["Meuble","Parking","Jardin","Climatisation","Groupe_electrogene","Eau_courante","Internet"]
        taux = [{"Équipement": e.replace("_"," "), "Taux (%)": round((df[e]=="Oui").mean()*100,1)}
                for e in eqs if e in df.columns]
        fig = px.bar(pd.DataFrame(taux), x="Équipement", y="Taux (%)", title="Taux équipement",
                     color="Équipement", color_discrete_sequence=px.colors.qualitative.Set3)
        fig.update_layout(showlegend=False)
        st.plotly_chart(style_fig(fig), use_container_width=True)

    st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
    st.markdown("### 📊 Analyse croisée")
    c1, c2 = st.columns(2)
    with c1: pi = st.selectbox("Lignes",  ["Ville","Type_bien","Type_transaction","Etat_general"])
    with c2: pv = st.selectbox("Valeurs", ["Surface_m2","Prix_FCFA","Loyer_mensuel_FCFA","Satisfaction_vendeur"])
    if pi in df.columns and pv in df.columns:
        pt = pd.pivot_table(df, values=pv, index=pi, aggfunc=["count","mean","median"]).round(2)
        st.dataframe(pt, use_container_width=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 3 — ANALYSES AVANCÉES
# ════════════════════════════════════════════════════════════════════════════
elif page == "📈 Analyses avancées":

    st.markdown(f"""
    <div class="hero-banner" style="height:clamp(130px,22vw,200px);">
        <img src="{IMAGES['donnees']}" alt="Avancées"/>
        <div class="hero-content">
            <h1>📈 Analyses avancées</h1>
            <p>Prix au m², classements et tendances</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()
    if len(df) < 3:
        st.warning("⚠️ Ajoutez au moins 3 biens pour accéder aux analyses avancées.")
        st.stop()

    tab1, tab2, tab3 = st.tabs(["💰 Prix au m²","🏆 Top biens","📈 Tendances"])

    with tab1:
        c1, c2 = st.columns(2)
        with c1:
            dv = df[df["Type_transaction"]=="Vente"].copy()
            if len(dv) > 0:
                dv["Prix_m2"] = dv["Prix_FCFA"] / dv["Surface_m2"]
                pm2 = dv.groupby("Ville")["Prix_m2"].median().reset_index()
                fig = px.bar(pm2, y="Ville", x="Prix_m2", title="Prix médian/m² (Vente)",
                             orientation='h', color="Prix_m2", color_continuous_scale='Blues')
                st.plotly_chart(style_fig(fig), use_container_width=True)
        with c2:
            dl = df[df["Type_transaction"]=="Location"].copy()
            if len(dl) > 0:
                dl["Loyer_m2"] = dl["Loyer_mensuel_FCFA"] / dl["Surface_m2"]
                lm2 = dl.groupby("Ville")["Loyer_m2"].median().reset_index()
                fig = px.bar(lm2, y="Ville", x="Loyer_m2", title="Loyer médian/m² (Location)",
                             orientation='h', color="Loyer_m2", color_continuous_scale='Greens')
                st.plotly_chart(style_fig(fig), use_container_width=True)

    with tab2:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**🏆 Top 5 — Qualité/Prix**")
            dv2 = df[df["Prix_FCFA"]>0].copy()
            if len(dv2)>0:
                dv2["QP"] = (dv2["Satisfaction_vendeur"]*dv2["Surface_m2"])/(dv2["Prix_FCFA"]/1e6)
                st.dataframe(dv2.nlargest(5,"QP")[["Ville","Type_bien","Surface_m2","Prix_FCFA","Satisfaction_vendeur"]],
                             use_container_width=True, hide_index=True)
        with c2:
            st.markdown("**📐 Top 5 — Plus spacieux**")
            st.dataframe(df.nlargest(5,"Surface_m2")[["Ville","Type_bien","Surface_m2","Nb_pieces","Prix_FCFA"]],
                         use_container_width=True, hide_index=True)
        st.markdown("**⭐ Top 5 — Meilleure satisfaction**")
        st.dataframe(df.nlargest(5,"Satisfaction_vendeur")[["Ville","Type_bien","Surface_m2","Satisfaction_vendeur"]],
                     use_container_width=True, hide_index=True)

    with tab3:
        df["Date_clean"] = pd.to_datetime(df["Date"], format="%d/%m/%Y %H:%M", errors='coerce')
        df["Mois"] = df["Date_clean"].dt.to_period("M").astype(str)
        c1, c2 = st.columns(2)
        with c1:
            em = df.groupby("Mois").size().reset_index(name="Nombre")
            fig = px.line(em, x="Mois", y="Nombre", title="Évolution enregistrements",
                          markers=True, color_discrete_sequence=['#2d5986'])
            st.plotly_chart(style_fig(fig), use_container_width=True)
        with c2:
            pm = df[df["Prix_FCFA"]>0].groupby("Mois")["Prix_FCFA"].mean().reset_index()
            fig = px.bar(pm, x="Mois", y="Prix_FCFA", title="Prix moyen/mois",
                         color="Prix_FCFA", color_continuous_scale='Blues')
            st.plotly_chart(style_fig(fig), use_container_width=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE 4 — DONNÉES BRUTES
# ════════════════════════════════════════════════════════════════════════════
elif page == "📁 Voir les données":

    st.markdown(f"""
    <div class="hero-banner" style="height:clamp(130px,22vw,200px);">
        <img src="{IMAGES['donnees']}" alt="Données"/>
        <div class="hero-content">
            <h1>📁 Données collectées</h1>
            <p>Consultez, filtrez et exportez vos données</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()
    if len(df) == 0:
        st.warning("⚠️ Aucune donnée. Commencez par remplir le formulaire.")
        st.stop()

    with st.expander("🔍 Filtres", expanded=True):
        c1, c2 = st.columns(2)
        with c1: fv = st.selectbox("Ville",      ["Toutes"] + sorted(df["Ville"].dropna().unique().tolist()))
        with c2: ft = st.selectbox("Type",        ["Tous"]   + sorted(df["Type_bien"].dropna().unique().tolist()))
        c1, c2 = st.columns(2)
        with c1: ftr= st.selectbox("Transaction", ["Tous"]   + sorted(df["Type_transaction"].dropna().unique().tolist()))
        with c2: fe = st.selectbox("État",         ["Tous"]   + sorted(df["Etat_general"].dropna().unique().tolist()))
        pmax = int(df["Prix_FCFA"].max()) if df["Prix_FCFA"].max()>0 else 100000000
        smax = int(df["Surface_m2"].max()) if df["Surface_m2"].max()>0 else 500
        p1,p2 = st.slider("Prix (FCFA)", 0, pmax, (0,pmax), step=1000000, format="%d")
        s1,s2 = st.slider("Surface (m²)", 0, smax, (0,smax), step=10)

    df_f = df.copy()
    if fv  != "Toutes": df_f = df_f[df_f["Ville"]==fv]
    if ft  != "Tous":   df_f = df_f[df_f["Type_bien"]==ft]
    if ftr != "Tous":   df_f = df_f[df_f["Type_transaction"]==ftr]
    if fe  != "Tous":   df_f = df_f[df_f["Etat_general"]==fe]
    df_f = df_f[(df_f["Prix_FCFA"]>=p1)&(df_f["Prix_FCFA"]<=p2)&
                (df_f["Surface_m2"]>=s1)&(df_f["Surface_m2"]<=s2)]

    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Biens", len(df_f))
    with c2:
        if len(df_f)>0: st.metric("Prix moy.", f"{df_f['Prix_FCFA'].mean()/1e6:.1f}M FCFA")
    with c3:
        if len(df_f)>0: st.metric("Surface moy.", f"{df_f['Surface_m2'].mean():.0f} m²")

    cols_def = ["Date","Nom_contact","Prenom_contact","Ville","Type_bien","Surface_m2","Prix_FCFA"]
    cols_sel = st.multiselect("Colonnes", options=df_f.columns.tolist(),
                              default=[c for c in cols_def if c in df_f.columns])
    st.dataframe(df_f[cols_sel] if cols_sel else df_f, use_container_width=True)

    st.markdown('<hr class="custom-divider"/>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.download_button("⬇️ CSV", df_f.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"immo_{datetime.now().strftime('%Y%m%d')}.csv", mime="text/csv", use_container_width=True)
    with c2:
        from io import BytesIO
        out = BytesIO()
        with pd.ExcelWriter(out, engine='openpyxl') as w: df_f.to_excel(w, index=False)
        st.download_button("📊 Excel", out.getvalue(),
            file_name=f"immo_{datetime.now().strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True)
    with c3:
        if st.button("🔄 Réinitialiser", use_container_width=True): st.rerun()

    if len(df_f) > 0:
        with st.expander("📊 Statistiques"):
            st.dataframe(df_f.describe(), use_container_width=True)
