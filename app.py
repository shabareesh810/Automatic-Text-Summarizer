import streamlit as st
from modules.preprocess import preprocess_text
from modules.feature_extraction import sentence_scores
from modules.summarizer import generate_summary
from modules.nlp_processing import analyze_text

st.set_page_config(
    page_title="Summarizer",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,400&family=Inter:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #050508; color: #f0f0f5; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 3rem 6rem; max-width: 1000px; }

/* Ambient glow */
.stApp::before {
    content: '';
    position: fixed;
    top: -200px; left: 50%;
    transform: translateX(-50%);
    width: 800px; height: 500px;
    background: radial-gradient(ellipse at center,
        rgba(139,92,246,0.18) 0%,
        rgba(217,70,239,0.08) 40%,
        transparent 70%);
    pointer-events: none; z-index: 0;
}

/* HERO */
.hero-section { text-align: center; padding: 4.5rem 0 3.5rem; position: relative; }
.hero-label {
    display: inline-flex; align-items: center; gap: 0.5rem;
    background: rgba(139,92,246,0.1); border: 1px solid rgba(139,92,246,0.3);
    border-radius: 999px; padding: 0.35rem 1rem;
    font-size: 0.7rem; font-weight: 600; letter-spacing: 0.14em;
    text-transform: uppercase; color: #a78bfa; margin-bottom: 1.8rem;
}
.pulse-ring {
    width: 7px; height: 7px; border-radius: 50%; background: #4ade80; position: relative;
}
.pulse-ring::after {
    content: ''; position: absolute; inset: -3px; border-radius: 50%;
    border: 2px solid #4ade80;
    animation: ping 1.6s ease-out infinite; opacity: 0;
}
@keyframes ping { 0%{transform:scale(1);opacity:0.6} 100%{transform:scale(2.2);opacity:0} }

.hero-title {
    font-family: 'Playfair Display', serif; font-size: clamp(3.2rem,7vw,5.5rem);
    font-weight: 700; line-height: 1.05; letter-spacing: -0.03em;
    color: #f0f0f5; margin: 0 0 0.5rem;
}
.hero-title span {
    font-style: italic; font-weight: 400;
    background: linear-gradient(135deg, #a78bfa 0%, #e879f9 50%, #f472b6 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}
.hero-sub { font-size: 0.95rem; color: #4b4b6a; font-weight: 300; margin: 1rem 0 0; letter-spacing: 0.02em; }

/* GLASS CARD */
.input-card {
    background: rgba(255,255,255,0.025); border: 1px solid rgba(255,255,255,0.07);
    border-radius: 24px; padding: 2rem; backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px); position: relative; overflow: hidden;
}
.input-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(139,92,246,0.5), rgba(217,70,239,0.5), transparent);
}

/* TEXTAREA */
.stTextArea textarea {
    background: rgba(10,10,20,0.8) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 14px !important; color: #d4d4e8 !important;
    font-family: 'Inter', sans-serif !important; font-size: 0.95rem !important;
    font-weight: 300 !important; line-height: 1.85 !important;
    padding: 1.3rem 1.5rem !important;
    transition: border-color 0.3s, box-shadow 0.3s !important;
    caret-color: #a78bfa !important;
}
.stTextArea textarea::placeholder { color: #2a2a40 !important; }
.stTextArea textarea:focus {
    border-color: rgba(139,92,246,0.5) !important;
    box-shadow: 0 0 0 4px rgba(139,92,246,0.08), inset 0 0 30px rgba(139,92,246,0.03) !important;
}
.stTextArea label { display: none !important; }

/* SLIDER */
.stSlider label { display: none !important; }
.ctrl-label {
    font-size: 0.7rem; font-weight: 600; letter-spacing: 0.12em;
    text-transform: uppercase; color: #4b4b6a; margin-bottom: 0.5rem;
}
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: #a78bfa !important; border-color: #a78bfa !important;
    box-shadow: 0 0 0 4px rgba(167,139,250,0.25) !important;
}

/* BUTTON */
.stButton > button {
    background: linear-gradient(135deg, #8b5cf6 0%, #a855f7 50%, #d946ef 100%) !important;
    color: #ffffff !important; border: none !important; border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important; font-weight: 600 !important;
    font-size: 0.95rem !important; padding: 0.8rem 1.8rem !important;
    letter-spacing: 0.02em !important; cursor: pointer !important;
    width: 100% !important; white-space: nowrap !important;
    box-shadow: 0 4px 20px rgba(139,92,246,0.4) !important;
    transition: all 0.25s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(139,92,246,0.6), 0 0 60px rgba(217,70,239,0.15) !important;
}
.stButton > button:active { transform: scale(0.97) !important; }

/* SECTION SEPARATOR */
.section-sep {
    display: flex; align-items: center; gap: 1rem; margin: 2.5rem 0 1.8rem;
}
.sep-label {
    font-size: 0.68rem; font-weight: 600; letter-spacing: 0.16em;
    text-transform: uppercase; color: #3a3a55; white-space: nowrap;
}
.sep-line {
    flex: 1; height: 1px;
    background: linear-gradient(90deg, rgba(139,92,246,0.3) 0%, rgba(255,255,255,0.04) 100%);
}

/* SUMMARY CARD */
.summary-card {
    background: rgba(255,255,255,0.025); border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px; padding: 2.2rem 2.4rem; position: relative; overflow: hidden;
}
.summary-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, #8b5cf6, #d946ef, #f472b6, #8b5cf6);
    background-size: 200% 100%; animation: shimmer 3s linear infinite;
}
@keyframes shimmer { 0%{background-position:0% 0%} 100%{background-position:200% 0%} }
.summary-quote { font-family:'Playfair Display',serif; font-size:4rem; line-height:0.7; color:rgba(139,92,246,0.2); display:block; margin-bottom:0.8rem; user-select:none; }
.summary-body { font-family:'Playfair Display',serif; font-size:1.15rem; line-height:1.95; color:#d4d4e8; font-weight:400; }

/* STATS */
.stats-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 12px; }
.stat-card {
    background: rgba(255,255,255,0.025); border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px; padding: 1.2rem 1.4rem; position: relative; overflow: hidden;
    transition: border-color 0.2s, transform 0.2s;
}
.stat-card:hover { border-color: rgba(139,92,246,0.25); transform: translateY(-2px); }
.stat-card::after { content:''; position:absolute; bottom:0; left:0; width:40%; height:2px; border-radius:0 2px 0 0; }
.stat-card:nth-child(1)::after { background:#8b5cf6; }
.stat-card:nth-child(2)::after { background:#06b6d4; }
.stat-card:nth-child(3)::after { background:#e879f9; }
.stat-num { font-size:2rem; font-weight:600; line-height:1; letter-spacing:-0.03em; margin-bottom:0.35rem; }
.stat-card:nth-child(1) .stat-num { color:#a78bfa; }
.stat-card:nth-child(2) .stat-num { color:#22d3ee; }
.stat-card:nth-child(3) .stat-num { color:#e879f9; }
.stat-lbl { font-size:0.68rem; font-weight:500; color:#3a3a55; text-transform:uppercase; letter-spacing:0.1em; }
.prog-track { height:2px; background:rgba(255,255,255,0.05); border-radius:999px; margin-top:0.8rem; overflow:hidden; }
.prog-bar { height:100%; border-radius:999px; background:linear-gradient(90deg,#8b5cf6,#e879f9); }

/* ENTITY CHIPS */
.entity-grid { display:flex; flex-wrap:wrap; gap:0.5rem; }
.e-chip {
    display:inline-flex; align-items:center; gap:0.4rem;
    padding:0.3rem 0.75rem 0.3rem 0.45rem; border-radius:8px; font-size:0.82rem;
    color:#d4d4e8; background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.07);
    transition:border-color 0.2s, background 0.2s;
}
.e-chip:hover { background:rgba(255,255,255,0.055); border-color:rgba(139,92,246,0.3); }
.e-badge { font-size:0.6rem; font-weight:700; letter-spacing:0.08em; padding:0.13rem 0.42rem; border-radius:5px; }
.b-ORG    { background:rgba(139,92,246,0.2);  color:#c4b5fd; }
.b-PERSON { background:rgba(232,121,249,0.2); color:#f0abfc; }
.b-GPE, .b-LOC { background:rgba(20,184,166,0.2); color:#5eead4; }
.b-DATE, .b-TIME { background:rgba(234,179,8,0.18); color:#fde047; }
.b-PRODUCT { background:rgba(249,115,22,0.18); color:#fdba74; }
.b-other  { background:rgba(113,113,122,0.2);  color:#a1a1aa; }

/* EMPTY STATE */
.empty-state { text-align:center; padding:5rem 2rem 4rem; }
.empty-icon {
    width:64px; height:64px; border-radius:20px;
    background:rgba(139,92,246,0.08); border:1px solid rgba(139,92,246,0.15);
    display:flex; align-items:center; justify-content:center;
    margin:0 auto 1.5rem; font-family:'Playfair Display',serif;
    font-style:italic; font-size:1.6rem; color:#4b4b6a;
}
.empty-title { font-size:1rem; font-weight:500; color:#3a3a55; margin-bottom:0.4rem; }
.empty-body { font-size:0.83rem; color:#2a2a3d; line-height:1.6; }
.stAlert { border-radius:12px !important; }
</style>
""", unsafe_allow_html=True)

# ─── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-section">
  <div class="hero-label">
    <span class="pulse-ring"></span>
    NLP &nbsp;·&nbsp; Active
  </div>
  <h1 class="hero-title">Intelligent<br><span>Summarizer</span></h1>
  <p class="hero-sub">Extractive NLP &nbsp;·&nbsp; TF-IDF Sentence Scoring &nbsp;·&nbsp; Named Entity Recognition</p>
</div>
""", unsafe_allow_html=True)

# ─── INPUT GLASS CARD ─────────────────────────────────────────────────────────
st.markdown('<div class="input-card">', unsafe_allow_html=True)

text = st.text_area(
    "doc",
    height=240,
    placeholder="Drop any article, research paper, or passage here…",
    label_visibility="collapsed",
)

c1, c2, c3 = st.columns([10, 1, 4], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Summary length</div>', unsafe_allow_html=True)
    percent = st.slider("pct", 10, 60, 30, step=5, format="%d%%", label_visibility="collapsed")
with c3:
    st.markdown("<div style='margin-top:2.1rem'></div>", unsafe_allow_html=True)
    run = st.button("✦ Summarize")

st.markdown('</div>', unsafe_allow_html=True)

# ─── OUTPUT ───────────────────────────────────────────────────────────────────
if not run:
    st.markdown("""
    <div class="empty-state">
      <div class="empty-icon">✦</div>
      <p class="empty-title">Ready to summarize</p>
      <p class="empty-body">
        Paste any document above and press <strong style="color:#a78bfa">✦ Summarize</strong><br>
        to extract key sentences and detect named entities.
      </p>
    </div>
    """, unsafe_allow_html=True)

else:
    if not text.strip():
        st.warning("⚠️  Please paste some text before summarizing.")
    else:
        with st.spinner("Analyzing…"):
            sentences, cleaned = preprocess_text(text)
            scores             = sentence_scores(sentences)
            summary            = generate_summary(sentences, scores, percent / 100)
            pos_tags, entities = analyze_text(text)

        orig_w = len(text.split())
        summ_w = len(summary.split())
        comp   = round((1 - summ_w / orig_w) * 100) if orig_w else 0
        bar_w  = max(2, round(summ_w / orig_w * 100)) if orig_w else 0

        # Summary
        st.markdown("""
        <div class="section-sep">
          <span class="sep-label">Summary</span>
          <span class="sep-line"></span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="summary-card">
          <span class="summary-quote">&ldquo;</span>
          <p class="summary-body">{summary}</p>
        </div>
        """, unsafe_allow_html=True)

        # Stats
        st.markdown("""
        <div class="section-sep" style="margin-top:2rem">
          <span class="sep-label">Analysis</span>
          <span class="sep-line"></span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="stats-grid">
          <div class="stat-card">
            <div class="stat-num">{orig_w:,}</div>
            <div class="stat-lbl">Original words</div>
          </div>
          <div class="stat-card">
            <div class="stat-num">{summ_w:,}</div>
            <div class="stat-lbl">Summary words</div>
          </div>
          <div class="stat-card">
            <div class="stat-num">{comp}%</div>
            <div class="stat-lbl">Compression</div>
            <div class="prog-track">
              <div class="prog-bar" style="width:{bar_w}%"></div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Entities
        st.markdown("""
        <div class="section-sep" style="margin-top:2rem">
          <span class="sep-label">Named Entities</span>
          <span class="sep-line"></span>
        </div>
        """, unsafe_allow_html=True)

        KNOWN = {"ORG","PERSON","GPE","LOC","DATE","TIME","PRODUCT","WORK_OF_ART"}
        if entities:
            seen, chips = set(), []
            for e in entities:
                txt = e.text   if hasattr(e,"text")   else str(e)
                lbl = e.label_ if hasattr(e,"label_") else "ENT"
                k   = (txt.lower(), lbl)
                if k in seen: continue
                seen.add(k)
                cls = f"b-{lbl}" if lbl in KNOWN else "b-other"
                chips.append(
                    f'<span class="e-chip">'
                    f'<span class="e-badge {cls}">{lbl}</span>{txt}'
                    f'</span>'
                )
            st.markdown(f'<div class="entity-grid">{"".join(chips)}</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<p style="color:#2a2a3d;font-size:0.88rem;margin:0">'
                'No named entities detected in this document.</p>',
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height:3rem'></div>", unsafe_allow_html=True)