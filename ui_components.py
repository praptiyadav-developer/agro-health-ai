import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from PIL import Image

def apply_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=Inter:wght@400;500;600&display=swap');

    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    #MainMenu, footer, header { visibility: hidden; }


    .main .block-container {
        background: #F8FAFB;
        padding: 2rem 2.5rem 4rem;
        max-width: 1100px;
    }

 
    [data-testid="stSidebar"] > div:first-child {
        background: #0D1F2D;
        border-right: 1px solid #162737;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div,
    [data-testid="stSidebar"] small,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 { color: #e2e8f0 !important; }

    [data-testid="stSidebar"] .stButton > button {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.875rem !important;
        font-weight: 500 !important;
        border-radius: 8px !important;
        margin-bottom: 4px;
        padding: 0.55rem 1rem !important;
        transition: background 0.15s ease;
        text-align: left !important;
        width: 100%;
    }
    [data-testid="stSidebar"] .stButton > button[kind="secondary"] {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        color: #94a3b8 !important;
    }
    [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
        background: rgba(255,255,255,0.1) !important;
        color: #e2e8f0 !important;
    }
    [data-testid="stSidebar"] .stButton > button[kind="primary"] {
        background: #2DBE8C !important;
        border: none !important;
        color: #0D1F2D !important;
        font-weight: 700 !important;
    }
    [data-testid="stSidebar"] [data-testid="stMetricValue"] {
        color: #2DBE8C !important;
        font-weight: 700 !important;
        font-size: 1.4rem !important;
    }
    [data-testid="stSidebar"] [data-testid="stMetricLabel"] { color: #64748b !important; font-size: 0.75rem !important; }

    .hero {
        background: linear-gradient(140deg, #0D1F2D 0%, #0f3348 50%, #0b3d2e 100%);
        border-radius: 22px;
        padding: 56px 52px;
        text-align: center;
        margin-bottom: 32px;
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content: '';
        position: absolute; top: -80px; right: -80px;
        width: 280px; height: 280px;
        background: radial-gradient(circle, rgba(45,190,140,0.15) 0%, transparent 65%);
        border-radius: 50%;
        pointer-events: none;
    }
    .hero::after {
        content: '';
        position: absolute; bottom: -60px; left: 10%;
        width: 200px; height: 200px;
        background: radial-gradient(circle, rgba(45,190,140,0.10) 0%, transparent 65%);
        border-radius: 50%;
        pointer-events: none;
    }
    .hero-eyebrow {
        display: inline-flex; align-items: center; gap: 6px;
        background: rgba(45,190,140,0.15);
        border: 1px solid rgba(45,190,140,0.3);
        color: #2DBE8C;
        font-size: 0.7rem; font-weight: 700;
        letter-spacing: 0.13em; text-transform: uppercase;
        padding: 5px 14px; border-radius: 20px; margin-bottom: 20px;
    }
    .hero h1 {
        font-family: 'DM Sans', sans-serif;
        font-size: 2.6rem; font-weight: 700;
        color: #ffffff; letter-spacing: -0.03em; line-height: 1.18;
        margin-bottom: 16px;
    }
    .hero h1 em { color: #2DBE8C; font-style: normal; }
    .hero p { font-size: 1rem; color: #8fafc0; max-width: 500px; margin: 0 auto; line-height: 1.7; }

    
    .stat-card {
        background: #ffffff;
        border-radius: 14px;
        padding: 22px 16px;
        text-align: center;
        border: 1px solid #e8edf2;
        box-shadow: 0 1px 4px rgba(0,0,0,0.04);
        position: relative; overflow: hidden;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    .stat-card::after {
        content: ''; position: absolute;
        top: 0; left: 0; right: 0; height: 3px;
        background: linear-gradient(90deg, #2DBE8C, #16a87d);
    }
    .stat-card:hover { transform: translateY(-3px); box-shadow: 0 6px 18px rgba(0,0,0,0.09); }
    .stat-number { font-family: 'DM Sans', sans-serif; font-size: 2.3rem; font-weight: 700; color: #0D1F2D; line-height: 1; }
    .stat-label  { font-size: 0.76rem; color: #64748b; margin-top: 7px; font-weight: 500; }

   
    .section-label {
        display: flex; align-items: center; gap: 10px;
        font-size: 0.68rem; font-weight: 700;
        color: #2DBE8C; letter-spacing: 0.12em; text-transform: uppercase;
        margin: 28px 0 14px;
    }
    .section-label::after { content: ''; flex: 1; height: 1px; background: #e8edf2; }

    .feat-card {
        background: #ffffff;
        border: 1px solid #e8edf2;
        border-radius: 16px;
        padding: 26px 24px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.04);
        height: 100%;
    }
    .feat-icon {
        width: 44px; height: 44px; border-radius: 12px;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.25rem; margin-bottom: 14px;
    }
    .feat-icon-green { background: #d1fae5; }
    .feat-icon-blue  { background: #dbeafe; }
    .feat-card h3 {
        font-family: 'DM Sans', sans-serif; font-size: 0.98rem;
        font-weight: 700; color: #0D1F2D; margin-bottom: 8px;
    }
    .feat-card p { font-size: 0.85rem; color: #475569; line-height: 1.65; margin-bottom: 14px; }
    .chip {
        display: inline-block; background: #f1f5f9; color: #475569;
        font-size: 0.72rem; font-weight: 600; padding: 3px 9px;
        border-radius: 20px; margin: 2px 2px 2px 0;
    }

    .page-title {
        font-family: 'DM Sans', sans-serif;
        font-size: 1.65rem; font-weight: 700;
        color: #0D1F2D; letter-spacing: -0.025em;
        margin-bottom: 4px;
    }
    .page-sub {
        font-size: 0.88rem; color: #64748b; font-weight: 400; margin-bottom: 22px;
    }


    .info-strip {
        background: #f0f9ff; border: 1px solid #bae6fd;
        border-radius: 10px; padding: 11px 16px;
        font-size: 0.82rem; color: #0369a1; font-weight: 500; margin-bottom: 18px;
    }
    .disclaimer {
        background: #fffbeb; border: 1px solid #fde68a;
        border-left: 4px solid #F59E0B;
        border-radius: 10px; padding: 12px 16px;
        font-size: 0.81rem; color: #78350f; font-weight: 500;
        line-height: 1.55; margin: 14px 0;
    }

    .result-card {
        background: #ffffff; border: 1px solid #e8edf2;
        border-radius: 16px; padding: 24px 24px 24px 30px;
        margin: 16px 0; position: relative; overflow: hidden;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    .result-card::before {
        content: ''; position: absolute;
        top: 0; left: 0; bottom: 0; width: 5px;
        border-radius: 16px 0 0 16px;
    }
    .rc-green::before  { background: linear-gradient(180deg, #2DBE8C 0%, #16a87d 100%); }
    .rc-amber::before  { background: linear-gradient(180deg, #F59E0B 0%, #d97706 100%); }
    .rc-red::before    { background: linear-gradient(180deg, #EF4444 0%, #dc2626 100%); }
    .rc-blue::before   { background: linear-gradient(180deg, #3B82F6 0%, #2563eb 100%); }

    .result-card h2 {
        font-family: 'DM Sans', sans-serif; font-size: 1.35rem;
        font-weight: 700; color: #0D1F2D; letter-spacing: -0.02em; margin-bottom: 8px;
    }
    .result-card p { font-size: 0.87rem; color: #475569; line-height: 1.6; }

    .badge {
        display: inline-flex; align-items: center; gap: 4px;
        padding: 4px 11px; border-radius: 20px;
        font-size: 0.7rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase;
    }
    .b-green { background: #d1fae5; color: #065f46; }
    .b-amber { background: #fef3c7; color: #92400e; }
    .b-red   { background: #fee2e2; color: #991b1b; }
    .b-blue  { background: #dbeafe; color: #1e40af; }
    .b-slate { background: #f1f5f9; color: #334155; }

    .conf-wrap { margin-bottom: 12px; }
    .conf-row  { display: flex; justify-content: space-between; align-items: center; margin-bottom: 5px; }
    .conf-name { font-size: 0.82rem; color: #334155; font-weight: 500; }
    .conf-pct  { font-size: 0.82rem; color: #0D1F2D; font-weight: 700; }
    .conf-track { background: #f1f5f9; border-radius: 99px; height: 8px; overflow: hidden; }
    .conf-fill  { height: 8px; border-radius: 99px; transition: width 0.5s ease; }


    .li-green {
        display: flex; align-items: flex-start; gap: 9px;
        background: #f0fdf4; border-radius: 8px;
        padding: 9px 12px; margin: 5px 0;
        font-size: 0.84rem; color: #14532d; font-weight: 500; line-height: 1.5;
    }
    .li-blue {
        display: flex; align-items: flex-start; gap: 9px;
        background: #eff6ff; border-radius: 8px;
        padding: 9px 12px; margin: 5px 0;
        font-size: 0.84rem; color: #1e3a8a; font-weight: 500; line-height: 1.5;
    }
    .li-dot { flex-shrink: 0; margin-top: 1px; font-weight: 700; }

 
    .img-meta {
        background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px;
        padding: 11px 15px; font-size: 0.81rem; color: #475569; font-weight: 500; margin-bottom: 12px;
    }
    .img-meta b { color: #0D1F2D; }

    .empty-state {
        background: #ffffff; border: 2px dashed #cbd5e1;
        border-radius: 18px; padding: 64px 40px; text-align: center;
    }
    .empty-state h3 {
        font-family: 'DM Sans', sans-serif; font-size: 1.05rem;
        color: #64748b; margin-bottom: 8px;
    }
    .empty-state p { font-size: 0.85rem; color: #94a3b8; line-height: 1.6; }

    /* ══ STREAMLIT WIDGET OVERRIDES ══ */
    .stCheckbox label {
        color: #1e293b !important; font-size: 0.87rem !important; font-weight: 500 !important;
    }
    .stExpander summary p {
        color: #0D1F2D !important; font-weight: 600 !important; font-size: 0.9rem !important;
    }
    [data-testid="stExpander"] {
        background: #ffffff !important; border: 1px solid #e8edf2 !important;
        border-radius: 12px !important; overflow: hidden !important;
    }
    
    .stButton > button[kind="primary"] {
        background: #2DBE8C !important; color: #0D1F2D !important;
        font-weight: 700 !important; border: none !important;
        border-radius: 10px !important; padding: 0.6rem 1.2rem !important;
        font-size: 0.9rem !important;
    }
    .stButton > button[kind="primary"]:hover { background: #25a87c !important; }
   
    div[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; border: 1px solid #e2e8f0; }
   
    .stAlert { border-radius: 10px !important; font-size: 0.86rem !important; }
    </style>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────
_SEV = {
    "None":     ("b-green", "✓ Healthy",  "rc-green"),
    "Mild":     ("b-blue",  "Mild",       "rc-blue"),
    "Moderate": ("b-amber", "Moderate",   "rc-amber"),
    "High":     ("b-red",   "High Risk",  "rc-red"),
    "Critical": ("b-red",   "Critical",   "rc-red"),
}


def _badge(severity: str) -> str:
    b, label, _ = _SEV.get(severity, ("b-slate", severity, "rc-blue"))
    return f'<span class="badge {b}">{label}</span>'


def _rc(severity: str, is_healthy: bool = False) -> str:
    if is_healthy:
        return "rc-green"
    return _SEV.get(severity, ("b-slate", "", "rc-blue"))[2]


def conf_bar(label: str, value: float, color: str = "#2DBE8C"):
    pct = min(value * 100, 100)
    st.markdown(f"""
    <div class="conf-wrap">
        <div class="conf-row">
            <span class="conf-name">{label}</span>
            <span class="conf-pct">{pct:.1f}%</span>
        </div>
        <div class="conf-track">
            <div class="conf-fill" style="width:{pct}%;background:{color};"></div>
        </div>
    </div>""", unsafe_allow_html=True)


def _plotly_base():
    return dict(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter', color='#475569', size=11))


# ──────────────────────────────────────────────────────────
# HOME
# ──────────────────────────────────────────────────────────
def render_home(history):
    from disease_model import DISEASE_INFO, ALL_SYMPTOMS
    from crop_model import TOTAL_CROP_DISEASES

    st.markdown("""
    <div class="hero">
        <div class="hero-eyebrow">🌿 AI · Machine Learning · Agriculture & Health</div>
        <h1>Agro-Health<br><em>AI Assistant</em></h1>
        <p>One platform to predict human diseases from symptoms and detect crop
        diseases from leaf photos — powered by machine learning.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    for col, (n, lbl) in zip([c1, c2, c3, c4], [
        (len(DISEASE_INFO),    "Human Diseases"),
        (len(ALL_SYMPTOMS),    "Symptom Signals"),
        (TOTAL_CROP_DISEASES,  "Crop Diseases"),
        (len(history),         "Predictions Run"),
    ]):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{n}</div>
                <div class="stat-label">{lbl}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-label">What you can do</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon feat-icon-green">🩺</div>
            <h3>Human Disease Prediction</h3>
            <p>Select your symptoms and receive an AI-powered assessment across 15 disease
            categories — with confidence scores, precautions, and care guidance.</p>
            <span class="chip">Random Forest</span>
            <span class="chip">50+ symptoms</span>
            <span class="chip">Precautions</span>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon feat-icon-blue">🌿</div>
            <h3>Crop Disease Detection</h3>
            <p>Upload a leaf photo and get an instant diagnosis across 12 disease patterns
            for 7 crop types, with treatment steps and prevention strategies.</p>
            <span class="chip">Image analysis</span>
            <span class="chip">7 crop types</span>
            <span class="chip">Treatment steps</span>
        </div>""", unsafe_allow_html=True)

    df = history.get_dataframe()
    if not df.empty:
        st.markdown('<div class="section-label">Analytics</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            tc = df['type'].value_counts().reset_index()
            tc.columns = ['Type', 'Count']
            fig = px.pie(tc, names='Type', values='Count', hole=0.5,
                         color_discrete_sequence=['#2DBE8C', '#3B82F6'])
            fig.update_layout(**_plotly_base(),
                title=dict(text='Predictions by Module', font=dict(size=13, color='#0D1F2D')),
                legend=dict(font=dict(color='#334155')),
                margin=dict(t=40, b=10, l=10, r=10))
            fig.update_traces(textfont=dict(color='#ffffff', size=12))
            st.plotly_chart(fig, use_container_width=True)
        with c2:
            pc = df['prediction'].value_counts().head(7).reset_index()
            pc.columns = ['Disease', 'Count']
            fig2 = px.bar(pc, x='Count', y='Disease', orientation='h',
                          color='Count', color_continuous_scale=[[0,'#c7f0df'],[1,'#2DBE8C']])
            fig2.update_layout(**_plotly_base(),
                title=dict(text='Top Predicted Conditions', font=dict(size=13, color='#0D1F2D')),
                yaxis=dict(categoryorder='total ascending', color='#475569', showgrid=False),
                xaxis=dict(color='#94a3b8', gridcolor='#f1f5f9'),
                coloraxis_showscale=False, showlegend=False,
                margin=dict(t=40, b=10, l=10, r=10))
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown('<div class="section-label">History</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button("⬇️ Export CSV", data=history.to_csv_bytes(),
                           file_name="agro_health_history.csv", mime="text/csv",
                           use_container_width=True)
    else:
        st.markdown('<div class="section-label">Get started</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="empty-state">
            <h3>No predictions yet</h3>
            <p>Navigate to <b>Human Disease</b> or <b>Crop Detection</b> in the sidebar to run your first analysis.</p>
        </div>""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────
# HUMAN DISEASE PREDICTION
# ──────────────────────────────────────────────────────────
def render_disease_prediction(predictor, history):
    st.markdown('<p class="page-title">🩺 Human Disease Prediction</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-sub">Check the symptoms you are experiencing — the AI will assess the most likely condition.</p>', unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer">
        ⚠️ <b>For educational use only.</b> This tool does not provide medical diagnosis or advice.
        Please consult a qualified healthcare professional about any health concern.
    </div>""", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="info-strip">
        🤖 <b>Model:</b> Random Forest &nbsp;·&nbsp;
        📊 <b>Training accuracy:</b> {predictor.accuracy*100:.1f}% &nbsp;·&nbsp;
        🔬 <b>Symptom inputs:</b> {len(predictor.symptoms)}
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-label">Select your symptoms</div>', unsafe_allow_html=True)

    selected = []
    for cat, syms in predictor.get_symptom_categories().items():
        valid = [s for s in syms if s in predictor.symptom_labels]
        if not valid:
            continue
        with st.expander(cat, expanded=True):
            cols = st.columns(3)
            for i, s in enumerate(valid):
                if cols[i % 3].checkbox(predictor.symptom_labels[s], key=f"sym_{s}"):
                    selected.append(s)

    if selected:
        labels = [predictor.symptom_labels[s] for s in selected]
        st.success(f"**{len(selected)} symptom(s) selected:** {', '.join(labels)}")

    _, c2, _ = st.columns([1, 2, 1])
    with c2:
        go_btn = st.button("Analyse Symptoms →", use_container_width=True, type="primary")

    if go_btn:
        if len(selected) < 2:
            st.warning("Please select **at least 2 symptoms** for a reliable prediction.")
        else:
            with st.spinner("Running model…"):
                r = predictor.predict(selected)
            history.add_human_prediction(selected, r)
            sev = r['severity']

            st.markdown('<div class="section-label">Result</div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="result-card {_rc(sev)}">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
                    <h2>{r['disease']}</h2>
                    {_badge(sev)}
                </div>
                <p>{r['description']}</p>
            </div>""", unsafe_allow_html=True)

            c1, c2 = st.columns(2)
            with c1:
                st.markdown('<div class="section-label">Confidence</div>', unsafe_allow_html=True)
                for p, col in zip(r['top3'], ["#2DBE8C","#3B82F6","#F59E0B"]):
                    conf_bar(p['disease'], p['confidence'], col)

            with c2:
                st.markdown('<div class="section-label">Precautions</div>', unsafe_allow_html=True)
                for p in r['precautions']:
                    st.markdown(f'<div class="li-green"><span class="li-dot">✓</span><span>{p}</span></div>',
                                unsafe_allow_html=True)

            st.markdown('<div class="section-label">Recommendations</div>', unsafe_allow_html=True)
            st.info(f"💡 {r['recommendations']}")

            st.markdown("""
            <div class="disclaimer">
                🚨 This output is not a substitute for professional medical diagnosis.
                See a licensed physician for proper evaluation and treatment.
            </div>""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────
# CROP DISEASE DETECTION
# ──────────────────────────────────────────────────────────
def render_crop_detection(detector, history):
    st.markdown('<p class="page-title">🌿 Crop Disease Detection</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="page-sub">Upload a leaf photo — the system segments healthy vs. diseased tissue, '
        'extracts metrics, and classifies the disease with treatment guidance.</p>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="info-strip">
        🤖 <b>Model:</b> Random Forest on segmented leaf metrics &nbsp;·&nbsp;
        📊 <b>Accuracy:</b> {detector.accuracy*100:.1f}% &nbsp;·&nbsp;
        🦠 <b>Detects:</b> Rust · Powdery Mildew · Leaf Spot / Blight · Healthy
        &nbsp;·&nbsp; Formats: JPG, PNG, WEBP
    </div>""", unsafe_allow_html=True)

    # ── Upload + immediate preview ──
    st.markdown('<div class="section-label">Upload leaf image</div>', unsafe_allow_html=True)
    uf = st.file_uploader(
        "Drag & drop or browse",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed"
    )

    if not uf:
        st.markdown("""
        <div class="empty-state">
            <h3>No image uploaded yet</h3>
            <p>Upload a clear, close-up photo of a plant leaf.<br>
            A plain or dark background improves segmentation accuracy.</p>
        </div>
        <div style="margin-top:16px;" class="info-strip">
            💡 <b>Tips:</b> Shoot in bright indirect light &nbsp;·&nbsp;
            Keep the leaf flat &nbsp;·&nbsp;
            Focus on lesions or spots for best results
        </div>""", unsafe_allow_html=True)
        return

    pil_img = Image.open(uf)

    # ── Side-by-side: original | overlay ──
    with st.spinner("Segmenting leaf tissue…"):
        result = detector.predict(pil_img)

    if "error" in result:
        st.error(f"Analysis failed: {result['error']}")
        return

    history.add_crop_prediction(uf.name, result)
    m   = result["metrics"]
    sev = result["severity"]

    c_orig, c_overlay = st.columns(2)
    with c_orig:
        st.markdown('<div class="section-label">Original upload</div>', unsafe_allow_html=True)
        st.image(pil_img, use_container_width=True, caption=uf.name)
    with c_overlay:
        st.markdown('<div class="section-label">🧬 Tissue segmentation overlay</div>', unsafe_allow_html=True)
        st.image(result["overlay"], use_container_width=True)
        st.markdown("""
        <p style="font-size:0.74rem;color:#64748b;margin-top:4px;text-align:center;">
            🟩 Healthy Green &nbsp;|&nbsp; 🟫 Rust / Necrosis &nbsp;|&nbsp;
            🟨 Chlorosis &nbsp;|&nbsp; ⬜ Powdery Mildew
        </p>""", unsafe_allow_html=True)

    # ── Tissue metrics row ──
    st.markdown('<div class="section-label">Extracted tissue metrics</div>', unsafe_allow_html=True)

    hi = m["HealthIndex"]
    hi_color = "#2DBE8C" if hi > 0.6 else ("#F59E0B" if hi > 0.2 else "#EF4444")
    lc_pct = m["LeafCoverage"] * 100

    mc1, mc2, mc3, mc4 = st.columns(4)
    for col, val, lbl, bar_col in [
        (mc1, m["GreenRatio"]*100,      "🟩 Healthy Tissue %",   "#2DBE8C"),
        (mc2, m["SpotRatio"]*100,       "🟫 Necrotic Spots %",   "#B45309"),
        (mc3, m["DiscoloredRatio"]*100, "🟨 Discoloured Area %", "#D97706"),
        (mc4, lc_pct,                   "🍃 Leaf Coverage %",    "#3B82F6"),
    ]:
        with col:
            st.markdown(f"""
            <div class="stat-card" style="padding:16px 12px;">
                <div class="stat-number" style="font-size:1.6rem;color:{bar_col};">{val:.1f}%</div>
                <div class="stat-label">{lbl}</div>
            </div>""", unsafe_allow_html=True)

    # Health index bar
    st.markdown(f"""
    <div style="background:#ffffff;border:1px solid #e8edf2;border-radius:12px;
                padding:16px 20px;margin:12px 0;box-shadow:0 1px 4px rgba(0,0,0,0.04);">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <span style="font-size:0.82rem;font-weight:600;color:#334155;">Overall Leaf Health Index</span>
            <span style="font-size:1.2rem;font-weight:800;color:{hi_color};">{hi:+.2f}</span>
        </div>
        <div style="background:#f1f5f9;border-radius:99px;height:12px;overflow:hidden;">
            <div style="width:{int((hi+1)/2*100)}%;background:{hi_color};height:12px;border-radius:99px;"></div>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:4px;">
            <span style="font-size:0.7rem;color:#94a3b8;">−1 (Critical)</span>
            <span style="font-size:0.7rem;color:#94a3b8;">0 (Borderline)</span>
            <span style="font-size:0.7rem;color:#94a3b8;">+1 (Optimal)</span>
        </div>
    </div>""", unsafe_allow_html=True)

    # ── Main diagnosis card ──
    st.markdown('<div class="section-label">Diagnosis</div>', unsafe_allow_html=True)
    icon = "✅" if result["is_healthy"] else "🦠"
    card_cls = _rc(sev, result["is_healthy"])

    st.markdown(f"""
    <div class="result-card {card_cls}">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;
                    flex-wrap:wrap;gap:8px;margin-bottom:10px;">
            <h2>{icon} {result['disease_name']}</h2>
            <div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">
                <span class="badge b-slate">🌿 {result['crop']}</span>
                {_badge(sev)}
                <span style="font-size:0.74rem;color:#64748b;font-weight:500;">
                    RF Accuracy: {result['model_accuracy']*100:.1f}%
                </span>
            </div>
        </div>
        <p>{result['description']}</p>
    </div>""", unsafe_allow_html=True)

    # ── Confidence + Pie | Treatment ──
    c_left, c_right = st.columns([1, 1])

    with c_left:
        st.markdown('<div class="section-label">Classifier confidence</div>', unsafe_allow_html=True)
        for p, col in zip(result["top3"], ["#2DBE8C", "#3B82F6", "#F59E0B"]):
            conf_bar(p["disease"], p["confidence"], col)

        # Pie chart of tissue composition
        st.markdown('<div class="section-label">Tissue composition</div>', unsafe_allow_html=True)
        comp_data = {
            "Healthy Green":       m["GreenRatio"],
            "Necrotic Spots":      m["SpotRatio"],
            "Chlorosis / Mildew":  m["DiscoloredRatio"],
        }
        comp_df = pd.DataFrame([
            {"Tissue": k, "Ratio": v}
            for k, v in comp_data.items() if v > 0.005
        ])
        if not comp_df.empty:
            fig_pie = px.pie(
                comp_df, values="Ratio", names="Tissue",
                color="Tissue",
                color_discrete_map={
                    "Healthy Green":      "#2DBE8C",
                    "Necrotic Spots":     "#B45309",
                    "Chlorosis / Mildew": "#D97706",
                },
            )
            fig_pie.update_traces(textfont=dict(size=12, color="#ffffff"))
            fig_pie.update_layout(
                **_plotly_base(),
                height=220,
                margin=dict(l=0, r=0, t=10, b=0),
                legend=dict(font=dict(color="#334155", size=11)),
                showlegend=True,
            )
            st.plotly_chart(fig_pie, use_container_width=True)

    with c_right:
        st.markdown('<div class="section-label">Observed symptoms</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;
                    padding:14px 16px;margin-bottom:4px;">
            <p style="font-size:0.85rem;color:#475569;line-height:1.65;margin:0;">{result['symptoms']}</p>
        </div>""", unsafe_allow_html=True)

        if not result["is_healthy"]:
            st.markdown('<div class="section-label">Treatment steps</div>', unsafe_allow_html=True)
            for t in result["treatment"]:
                st.markdown(
                    f'<div class="li-blue"><span class="li-dot">→</span><span>{t}</span></div>',
                    unsafe_allow_html=True
                )
            st.markdown('<div class="section-label">Prevention</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="li-green"><span class="li-dot">✓</span><span>{result["prevention"]}</span></div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown("""
            <div class="result-card rc-green" style="text-align:center;padding:30px 20px;margin-top:6px;">
                <h2 style="margin-bottom:8px;">Plant looks healthy 🎉</h2>
                <p>No disease detected. Continue regular monitoring and care.</p>
            </div>""", unsafe_allow_html=True)

    # ── Downloadable report ──
    st.markdown('<div class="section-label">Download report</div>', unsafe_allow_html=True)
    report = f"""══════════════════════════════════════════════════
  AGRICULTURAL CROP CLINIC — DIAGNOSTIC REPORT
══════════════════════════════════════════════════
File Analysed : {uf.name}
Diagnosis     : {result['disease_name']}
Crop Type     : {result['crop']}
Severity      : {sev}
Leaf Health Index : {m['HealthIndex']:+.2f}  (range: -1 to +1)

TISSUE SEGMENTATION METRICS
─────────────────────────────
  Healthy Green Tissue : {m['GreenRatio']*100:.1f}%
  Necrotic Spots       : {m['SpotRatio']*100:.1f}%
  Discoloured Area     : {m['DiscoloredRatio']*100:.1f}%
  Leaf Coverage        : {m['LeafCoverage']*100:.1f}%

BOTANICAL DETAILS
─────────────────────────────
  Cause    : {result['description']}
  Symptoms : {result['symptoms']}

RECOMMENDED TREATMENTS
─────────────────────────────
"""
    for i, t in enumerate(result["treatment"], 1):
        report += f"  {i}. {t}\n"
    report += f"""
PREVENTION
─────────────────────────────
  {result['prevention']}

══════════════════════════════════════════════════
  Model: Random Forest · Accuracy: {result['model_accuracy']*100:.1f}%
  Note: For educational purposes only. Verify with an agronomist.
══════════════════════════════════════════════════
"""
    st.download_button(
        label="📥 Download Diagnostic Report (.txt)",
        data=report,
        file_name=f"crop_report_{result['disease_key'].lower().replace(' ','_')}.txt",
        mime="text/plain",
        use_container_width=True,
    )


# ──────────────────────────────────────────────────────────
# ABOUT
# ──────────────────────────────────────────────────────────
def render_about():
    st.markdown('<p class="page-title">About the Project</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-sub">Agro-Health AI Assistant — built for education, grounded in machine learning.</p>', unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#ffffff;border:1px solid #e8edf2;border-radius:16px;
                padding:28px;margin-bottom:16px;box-shadow:0 1px 4px rgba(0,0,0,0.04);">
        <h3 style="font-family:'DM Sans',sans-serif;color:#0D1F2D;font-size:1rem;
                   font-weight:700;margin-bottom:10px;">What this does</h3>
        <p style="font-size:0.87rem;color:#475569;line-height:1.7;">
            Agro-Health AI bridges human healthcare assessment and agricultural disease management
            using machine learning. The Human Disease module uses a <b>Random Forest classifier</b>
            trained on symptom-disease patterns. The Crop Detection module applies
            <b>image colour and texture analysis</b> to identify disease signatures in leaf photos.
        </p>
    </div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon feat-icon-blue">🤖</div>
            <h3>Technology Stack</h3>
            <p></p>
            <div class="li-green"><span class="li-dot">→</span><span><b>UI:</b> Python + Streamlit</span></div>
            <div class="li-green"><span class="li-dot">→</span><span><b>ML:</b> Random Forest · scikit-learn</span></div>
            <div class="li-green"><span class="li-dot">→</span><span><b>Vision:</b> PIL + NumPy heuristics</span></div>
            <div class="li-green"><span class="li-dot">→</span><span><b>Charts:</b> Plotly Express</span></div>
            <div class="li-green"><span class="li-dot">→</span><span><b>Data:</b> Pandas (session history)</span></div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon feat-icon-green">✅</div>
            <h3>Feature List</h3>
            <p></p>
            <div class="li-blue"><span class="li-dot">→</span><span>Symptom-based disease prediction</span></div>
            <div class="li-blue"><span class="li-dot">→</span><span>Leaf image crop disease detection</span></div>
            <div class="li-blue"><span class="li-dot">→</span><span>Confidence scores & top-3 results</span></div>
            <div class="li-blue"><span class="li-dot">→</span><span>Session history & CSV export</span></div>
            <div class="li-blue"><span class="li-dot">→</span><span>Interactive analytics dashboard</span></div>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer" style="margin-top:18px;">
        <b>Disclaimers:</b> This application is for educational purposes only. Human disease outputs
        are not medical advice — always consult a licensed physician. Crop disease results should be
        verified by a qualified agricultural expert. ML models use synthetic and heuristic data for
        demonstration purposes.
    </div>
    <p style="text-align:center;font-size:0.74rem;color:#94a3b8;margin-top:24px;">
        Built with Python &amp; Streamlit &nbsp;·&nbsp; scikit-learn &nbsp;·&nbsp; Plotly
    </p>""", unsafe_allow_html=True)
