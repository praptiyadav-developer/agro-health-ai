import streamlit as st
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Agro-Health AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

from disease_model import DiseasePredictor
from crop_model import CropDiseaseDetector
from data_store import PredictionHistory
from ui_components import (
    apply_custom_css,
    render_home,
    render_disease_prediction,
    render_crop_detection,
    render_about,
)

if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'history' not in st.session_state:
    st.session_state.history = PredictionHistory()
if 'disease_predictor' not in st.session_state:
    st.session_state.disease_predictor = DiseasePredictor()
if 'crop_detector' not in st.session_state:
    st.session_state.crop_detector = CropDiseaseDetector()

apply_custom_css()


with st.sidebar:
    st.markdown("""
    <div style="padding:20px 4px 16px;">
        <div style="display:flex;align-items:center;gap:10px;margin-bottom:4px;">
            <span style="font-size:1.5rem;">🌿</span>
            <span style="font-family:'DM Sans',sans-serif;font-size:1.05rem;font-weight:700;
                         color:#ffffff;letter-spacing:-0.02em;">Agro-Health AI</span>
        </div>
        <p style="font-size:0.72rem;color:#64748b;margin:0 0 0 34px;letter-spacing:0.04em;
                   text-transform:uppercase;font-weight:600;">Assistant</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<hr style="border-color:#1e3045;margin:0 0 12px;">', unsafe_allow_html=True)

    nav = [
        ("home",    "🏠", "Home"),
        ("disease", "🩺", "Human Disease"),
        ("crop",    "🌿", "Crop Detection"),
        ("about",   "ℹ️",  "About"),
    ]
    for key, icon, label in nav:
        kind = "primary" if st.session_state.page == key else "secondary"
        if st.button(f"{icon}  {label}", key=f"nav_{key}",
                     use_container_width=True, type=kind):
            st.session_state.page = key
            st.rerun()

    st.markdown('<hr style="border-color:#1e3045;margin:16px 0 12px;">', unsafe_allow_html=True)

    df = st.session_state.history.get_dataframe()
    h_count = len(df[df['type'] == 'Human']) if not df.empty else 0
    c_count = len(df[df['type'] == 'Crop'])  if not df.empty else 0

    c1, c2 = st.columns(2)
    c1.metric("🩺 Human", h_count)
    c2.metric("🌿 Crop",  c_count)

    st.markdown("""
    <p style="font-size:0.7rem;color:#475569;text-align:center;margin-top:16px;line-height:1.6;">
        Educational use only<br>Not medical advice
    </p>""", unsafe_allow_html=True)


page = st.session_state.page
if page == 'home':
    render_home(st.session_state.history)
elif page == 'disease':
    render_disease_prediction(st.session_state.disease_predictor, st.session_state.history)
elif page == 'crop':
    render_crop_detection(st.session_state.crop_detector, st.session_state.history)
elif page == 'about':
    render_about()
