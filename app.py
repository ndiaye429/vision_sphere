import streamlit as st 
from openai import OpenAI
from streamlit_option_menu import option_menu
import os
from PIL import Image
import time
from pathlib import Path
import tempfile
from datetime import datetime
from dotenv import load_dotenv


# Configuration de la page
st.set_page_config(
    page_title="🔮 VisionSphere - Décrypteur Vidéo Intelligent",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
# Auteur 
Cette application a été créée en `Python` + `Streamlit` par [Ndiaye Niang](https://www.linkedin.com/in/ndiaye-niang-b51336172), un **Data Scientist** passionné par l'intelligence artificielle.            
""")

# Style 
st.markdown("""
<style>
    [data-testid="stHeader"] {
    background-color: #0e1117 !important; /* même fond que l'app */
    color: #f0f2f6 !important;
    border-bottom: 1px solid #2d3746; /* fine séparation */
}
    [data-testid="stAppViewContainer"] {
        background: #0e1117;
        color: #f0f2f6;
    }
    .stTextInput input, .stTextArea textarea {
        background-color: #1e2130 !important;
        color: #ffffff !important;
        border: 1px solid #4facfe;
        border-radius: 8px;
    }
    .stButton>button {
        background: linear-gradient(90deg, #6a11cb 0%, #2575fc 100%);
        border: none;
        color: white !important;
        font-weight: bold;
        border-radius: 12px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .stVideo {
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
    }
    [data-testid="stSidebar"] {
        background: #0e1117 !important;
        border-right: 1px solid #2d3746;
    }
    .sidebar-title {
        font-size: 1.5em;
        color: #6a11cb;
        text-align: center;
        margin-bottom: 20px;
    }
    .feature-card {
        background: #1e2130;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 15px;
        border-left: 4px solid #6a11cb;
        color: #f0f2f6;
    }
    .api-status {
        padding: 8px;
        border-radius: 6px;
        margin-bottom: 15px;
        text-align: center;
        color: white;
    }
    .api-status.connected {
        background-color: #1a5e1a;
        border: 1px solid #4CAF50;
    }
    .api-status.disconnected {
        background-color: #5e1a1a;
        border: 1px solid #f44336;
    }
    h1, h2, h3, h4, h5, h6, p, div, span {
        color: #f0f2f6 !important;
    }
    .stAlert {
        background-color: #1e2130 !important;
    }
    .result-container {
        background: #1e2130 !important;
        color: #f0f2f6 !important;
        border-left: 4px solid #6a11cb !important;
    }
    [data-baseweb="select"] > div:first-child {
        background: #1e2130 !important;
        border: 1px solid #4facfe !important;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    image = Image.open("images/sphere.png")
    st.image(image, width=400)

# Chargement des variables d'environnement
#load_dotenv()
#OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
#api_ready = bool(OPENROUTER_API_KEY)
OPENROUTER_API_KEY = st.secrets.get("OPENROUTER_API_KEY")
api_ready = bool(OPENROUTER_API_KEY)

# Initialisation du client OpenAI pour OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

def ask_oracle(user_query, analysis_mode):
    completion = client.chat.completions.create(
        model="deepseek/deepseek-r1:free",
        messages=[
            {
                "role": "system",
                "content": f"""
Tu es l'Oracle de VisionSphere. Tu dois analyser une vidéo selon le mode {analysis_mode}.
Structure ta réponse avec :
1. Une métaphore visuelle
2. Trois insights clés
3. Une prédiction future
4. Ta signature magique
"""
            },
            {
                "role": "user",
                "content": user_query
            }
        ],
        extra_headers={
            "HTTP-Referer": "https://tonsite.fr",
            "X-Title": "VisionSphere App"
        }
    )
    return completion.choices[0].message.content

# Sidebar
with st.sidebar:
    st.markdown('<p class="sidebar-title">🔮 VisionSphere</p>', unsafe_allow_html=True)

    if api_ready:
        st.markdown('<div class="api-status connected">✅ API VisionSphere Connectée</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="api-status disconnected">🔒 Mode Démo - Clé API Requise</div>', unsafe_allow_html=True)
        st.info("Pour débloquer toutes les fonctionnalités, ajoutez votre clé OpenRouter API dans les paramètres.")

    with st.expander("📤 Importer un média", expanded=True):
        video_file = st.file_uploader("Choisir un fichier vidéo", type=['mp4', 'mov', 'avi'], label_visibility="collapsed")
        video_url = st.text_input("Ou coller une URL", placeholder="https://example.com/video.mp4")

    st.markdown("---")
    st.markdown("### ⚙️ Alchimie d'Analyse")
    st.markdown("""
    <div style="display: flex; align-items: center; margin-bottom: 15px;">
        <span style="font-size: 22px; margin-right: 10px;">🧪</span>
        <h4 style="color: #4facfe; margin: 0;">Type d'analyse</h4>
    </div>
    """, unsafe_allow_html=True)
    analysis_mode = option_menu(
        "",
        ["🔍 Standard", "🧠 Profonde", "🪄 Mystique", "⚡ Rapide"],
        icons=["search", "activity", "stars", "zap"],
        menu_icon="cast",
        default_index=2,
        styles={
            "container": {"background-color": "#0e1117"},
            "icon": {"color": "white", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "color": "#fff",
                "background-color": "#1e2130",
            },
            "nav-link-selected": {"background-color": "#4facfe"},
        }
    )

    st.markdown("---")
    st.markdown("### ✨ Fonctionnalités Magiques")
    with st.container():
        st.markdown("""
        <div class="feature-card">
            🧙 <strong>Lecture Symbolique</strong><br>
            Décrypte les signes cachés et métaphores visuelles
        </div>
        <div class="feature-card">
            🔎 <strong>Vision Augmentée</strong><br>
            Combine analyse vidéo et recherche web intelligente
        </div>
        <div class="feature-card">
            📜 <strong>Rapports Ésotériques</strong><br>
            Génère des analyses sous forme de parchemin ancien
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    if st.button("🧹 Purifier l'Espace", use_container_width=True):
        st.session_state.clear()
        st.rerun()

col1, col2 = st.columns([0.7, 0.3])
with col1:
    st.markdown("# 🔮 VisionSphere")
    st.markdown("""
    **L'oracle vidéo ultime pour décrypter les médias et révéler leurs secrets cachés**

    ✦ Analyse intelligente des vidéos avec mon Agent IA Visionsphere  
    ✦ Interprétation symbolique et technique  
    ✦ Combinaison unique de vision AI et recherche web  
    ✦ Rapports personnalisés selon vos besoins

    *"Voyez au-delà de l'évident et découvrez la vérité cachée dans chaque image"*
    """)

st.markdown("---")
st.markdown("## 🎥 Lancez votre analyse")

media_source = video_file if video_file else video_url if video_url else None
if media_source:
    if video_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
            tmp_file.write(video_file.read())
            media_path = tmp_file.name
        st.video(media_path)
    else:
        st.video(video_url)
        media_path = video_url

    user_query = st.text_area(
        "📜 Que souhaitez-vous découvrir dans cette vidéo?",
        placeholder="Posez votre question à l'oracle...",
        height=100
    )

    if st.button("🔮 Lancer l'Analyse Mystique", use_container_width=True):
        if not user_query:
            st.warning("L'oracle a besoin d'une question pour guider sa vision")
        else:
            with st.spinner("L'oracle plonge dans les dimensions visuelles..."):
                try:
                    progress_bar = st.progress(0)
                    for percent in range(100):
                        time.sleep(0.02)
                        progress_bar.progress(percent + 1)

                    response = ask_oracle(user_query, analysis_mode)

                    st.markdown(f"""
                    <div class="result-container" style='padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
                        <h3 style='color: #6a11cb;'>📜 Révélation de l'Oracle</h3>
                        {response}
                        <p style='text-align: right; font-style: italic; margin-top: 20px;'>
                            Signé: 🔮 L'Oracle de VisionSphere<br>
                            {datetime.now().strftime('%d/%m/%Y à %H:%M')}
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"La vision a été troublée: {str(e)}")
                finally:
                    if video_file and 'media_path' in locals():
                        Path(media_path).unlink(missing_ok=True)
else:
    with st.container():
        st.info("""
        ### 🧭 Guide du Voyant Numérique

        1. **Importez une vidéo** via le panneau latéral
        2. **Choisissez un mode d'analyse**
        3. **Posez votre question** à l'oracle
        4. **Recevez des révélations** au-delà du visible

        *Astuce: Plus votre question est précise, plus la vision sera claire*
        """)

        with st.expander("💡 Exemples de questions puissantes"):
            st.markdown("""
            - *"Quelles émotions dominent cette vidéo et pourquoi?"*
            - *"Décris les symboles cachés que tu détectes"*
            - *"Quel message subliminal cette vidéo pourrait-elle contenir?"*
            - *"Analyse les couleurs dominantes et leur signification"*
            """)

if st.sidebar.checkbox("Activer le mode secret", False):
    st.snow()
    st.sidebar.success("Mode ésotérique activé!")