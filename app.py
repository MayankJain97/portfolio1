import streamlit as st
import json

st.set_page_config(
    page_title="Mayank Jain | Portfolio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    with open("data/portfolio_data.json") as f:
        return json.load(f)

data = load_data()

# ══════════════════════════════════════════════════════════════════════════════
#  GLOBAL CSS — Light, Editorial, Premium
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ─── Variables ─── */
:root {
  --white:   #ffffff;
  --off:     #f8fafc;
  --surface: #f1f5f9;
  --border:  #e2e8f0;
  --text-h:  #0f172a;
  --text-b:  #334155;
  --text-m:  #64748b;
  --text-s:  #94a3b8;
  --blue:    #1a56db;
  --blue-lt: #eff6ff;
  --gold:    #d97706;
  --gold-lt: #fffbeb;
  --radius:  14px;
  --shadow:  0 1px 3px rgba(0,0,0,.06), 0 4px 16px rgba(0,0,0,.06);
  --shadow-hover: 0 4px 8px rgba(0,0,0,.08), 0 16px 40px rgba(0,0,0,.1);
}

/* ─── Base ─── */
html, body, [class*="css"] {
  font-family: 'Outfit', sans-serif;
  color: var(--text-b);
  background: var(--off);
}
.stApp { background: var(--off); }

/* ─── Scrollbar ─── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--surface); }
::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #94a3b8; }

/* ─── Hide Streamlit chrome ─── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
  padding: 0 2.5rem 4rem 2.5rem !important;
  max-width: 1180px !important;
}

/* ════════════════════════════════════
   SIDEBAR
════════════════════════════════════ */
[data-testid="stSidebar"] {
  background: var(--white) !important;
  border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] > div { padding: 0 !important; }

.sb-top {
  padding: 2rem 1.4rem 1.4rem;
  border-bottom: 1px solid var(--border);
  text-align: center;
}
.sb-avatar {
  width: 80px; height: 80px; border-radius: 50%;
  object-fit: cover; border: 3px solid var(--blue);
  display: block; margin: 0 auto 0.9rem;
  box-shadow: 0 0 0 5px #dbeafe;
}
.sb-name {
  font-family: 'Cormorant Garamond', serif;
  font-size: 1.25rem; font-weight: 700;
  color: var(--text-h); margin: 0 0 2px;
}
.sb-role { font-size: 0.75rem; color: var(--text-m); line-height: 1.4; }

.sb-section-label {
  font-size: 0.62rem; letter-spacing: .14em;
  text-transform: uppercase; color: var(--text-s);
  padding: 1.2rem 1.4rem 0.3rem; font-weight: 600;
}
.sb-link-row {
  display: flex; align-items: center; gap: 10px;
  padding: 0.55rem 1.4rem; color: var(--text-b);
  font-size: 0.83rem; text-decoration: none;
  border-radius: 0; transition: background .15s;
}
.sb-link-row:hover { background: var(--blue-lt); color: var(--blue); }
.sb-link-icon { font-size: 1rem; flex-shrink:0; }

.sb-footer {
  padding: 1.4rem; font-size: 0.7rem;
  color: var(--text-s); text-align: center;
  border-top: 1px solid var(--border); margin-top: 1rem;
}

/* ════════════════════════════════════
   HERO
════════════════════════════════════ */
.hero-section {
  position: relative; overflow: hidden;
  background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 60%, #1a56db 100%);
  border-radius: 24px; padding: 3.5rem 3rem 0;
  margin: 1.5rem 0 2.5rem; color: white;
}
.hero-bg-shape {
  position: absolute; top: -80px; right: -80px;
  width: 400px; height: 400px;
  background: radial-gradient(circle, rgba(255,215,0,.12) 0%, transparent 70%);
  border-radius: 50%; pointer-events: none;
}
.hero-bg-dots {
  position: absolute; inset: 0; pointer-events: none;
  background-image: radial-gradient(rgba(255,255,255,.06) 1px, transparent 1px);
  background-size: 28px 28px;
}
.hero-inner {
  display: flex; align-items: flex-start;
  gap: 3rem; position: relative; z-index: 1;
}
.hero-text-col { flex: 1; min-width: 280px; padding-bottom: 2.5rem; }

.hero-eyebrow {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(255,255,255,.1); border: 1px solid rgba(255,255,255,.18);
  border-radius: 100px; padding: 5px 14px;
  font-size: 0.78rem; color: rgba(255,255,255,.85);
  margin-bottom: 1.4rem; backdrop-filter: blur(6px);
}
.eyebrow-dot {
  width: 7px; height: 7px; border-radius: 50%;
  background: #4ade80; flex-shrink: 0;
  box-shadow: 0 0 0 3px rgba(74,222,128,.25);
  animation: pulse-green 2s infinite;
}
@keyframes pulse-green {
  0%,100% { box-shadow: 0 0 0 3px rgba(74,222,128,.25); }
  50%      { box-shadow: 0 0 0 6px rgba(74,222,128,.12); }
}

.hero-name {
  font-family: 'Cormorant Garamond', serif;
  font-size: clamp(3rem, 6vw, 5rem);
  font-weight: 700; line-height: 1.0;
  color: white; margin: 0 0 0.2rem; letter-spacing: -.01em;
}
.hero-name-accent { color: #fbbf24; }

.hero-title-pill {
  display: inline-block;
  background: rgba(255,255,255,.1);
  border: 1px solid rgba(255,255,255,.2);
  color: rgba(255,255,255,.9);
  border-radius: 8px; padding: 6px 16px;
  font-size: 0.88rem; font-weight: 500;
  margin: 1rem 0 1.2rem; backdrop-filter: blur(4px);
}
.hero-tagline {
  font-size: 1rem; color: rgba(255,255,255,.7);
  line-height: 1.75; max-width: 480px; margin: 0 0 1.6rem;
}
.hero-chips { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 2rem; }
.chip {
  padding: 5px 13px; border-radius: 100px;
  font-size: 0.76rem; font-weight: 500; border: 1px solid;
}
.chip-blue   { background: rgba(59,130,246,.18); color: #93c5fd; border-color: rgba(59,130,246,.3); }
.chip-indigo { background: rgba(139,92,246,.18); color: #c4b5fd; border-color: rgba(139,92,246,.3); }
.chip-amber  { background: rgba(251,191,36,.18); color: #fcd34d; border-color: rgba(251,191,36,.3); }
.chip-emerald{ background: rgba(52,211,153,.18); color: #6ee7b7; border-color: rgba(52,211,153,.3); }

.hero-actions { display: flex; gap: 12px; flex-wrap: wrap; }
.btn-primary-cta {
  background: #fbbf24; color: #0f172a; text-decoration: none;
  padding: 11px 26px; border-radius: 8px;
  font-weight: 700; font-size: 0.9rem;
  transition: all .2s; display: inline-block;
  box-shadow: 0 4px 20px rgba(251,191,36,.35);
}
.btn-primary-cta:hover { background: #f59e0b; transform: translateY(-2px); box-shadow: 0 8px 28px rgba(251,191,36,.45); }
.btn-outline-cta {
  background: rgba(255,255,255,.08); color: white; text-decoration: none;
  padding: 11px 26px; border-radius: 8px;
  border: 1.5px solid rgba(255,255,255,.25);
  font-weight: 600; font-size: 0.9rem;
  transition: all .2s; display: inline-block; backdrop-filter: blur(4px);
}
.btn-outline-cta:hover { background: rgba(255,255,255,.15); }

/* Photo column */
.hero-photo-col {
  flex-shrink: 0; position: relative;
  width: 240px; padding-bottom: 0; align-self: flex-end;
}
.hero-photo-frame { position: relative; width: 220px; }
.profile-img {
  width: 220px; height: 260px; object-fit: cover;
  border-radius: 16px 16px 0 0;
  display: block; position: relative; z-index: 2;
  box-shadow: 0 -8px 40px rgba(0,0,0,.3);
}
.photo-ring-outer {
  position: absolute; bottom: -1px; left: -20px; right: -20px; height: 30px;
  background: var(--off); border-radius: 50% 50% 0 0 / 60% 60% 0 0;
  z-index: 3;
}
.photo-badge {
  position: absolute; z-index: 4;
  background: white; border-radius: 10px;
  padding: 7px 12px; display: flex; align-items: center; gap: 7px;
  box-shadow: 0 4px 16px rgba(0,0,0,.15);
  font-size: 0.75rem; font-weight: 600; color: var(--text-h);
  white-space: nowrap;
}
.photo-badge-1 { top: 24px; left: -55px; }
.photo-badge-2 { top: 90px; left: -60px; }
.pb-icon { font-size: 1rem; }

/* Stats row */
.hero-stats-row {
  display: flex; align-items: center; justify-content: space-around;
  padding: 1.4rem 0; margin-top: 1.5rem;
  border-top: 1px solid rgba(255,255,255,.1);
  position: relative; z-index: 1;
}
.hstat { text-align: center; }
.hstat-num {
  font-family: 'Cormorant Garamond', serif;
  font-size: 1.9rem; font-weight: 700; color: #fbbf24; line-height: 1;
}
.hstat-label { font-size: 0.72rem; color: rgba(255,255,255,.55); margin-top: 3px; }
.hstat-divider { width: 1px; height: 36px; background: rgba(255,255,255,.12); }

/* ════════════════════════════════════
   SECTION SHARED
════════════════════════════════════ */
.section-wrap { text-align: center; margin-bottom: 2.5rem; padding-top: .5rem; }
.section-label {
  font-size: 0.65rem; letter-spacing: .16em; text-transform: uppercase;
  color: var(--blue); font-weight: 700; margin-bottom: 0.4rem;
  display: block;
}
.section-heading {
  font-family: 'Cormorant Garamond', serif;
  font-size: 2.2rem; font-weight: 700; color: var(--text-h);
  margin: 0 0 0.5rem; line-height: 1.15;
}
.section-sub { font-size: 0.97rem; color: var(--text-m); margin: 0; }

/* ════════════════════════════════════
   ABOUT
════════════════════════════════════ */
.about-summary-card {
  background: var(--white); border: 1.5px solid var(--border);
  border-radius: var(--radius); padding: 2rem;
  box-shadow: var(--shadow);
}
.asc-label {
  font-size: 0.65rem; letter-spacing: .14em; text-transform: uppercase;
  color: var(--blue); font-weight: 700; margin-bottom: 0.6rem;
}
.asc-text {
  font-size: 0.97rem; color: var(--text-b); line-height: 1.8; margin: 0 0 1.2rem;
}
.asc-goals {
  border-left: 3px solid var(--blue); padding-left: 1rem;
  font-style: italic; color: var(--text-h); font-size: 0.95rem;
  line-height: 1.7; margin: 0;
}
.highlights-card {
  background: linear-gradient(160deg, #0f172a, #1e3a5f);
  border-radius: var(--radius); padding: 1.8rem;
  box-shadow: var(--shadow);
}
.hc-title { color: #fbbf24; font-size: 0.9rem; font-weight: 700; margin: 0 0 1.1rem; letter-spacing: .03em; }
.hl-item {
  display: flex; align-items: flex-start; gap: 10px;
  padding: 0.6rem 0; border-bottom: 1px solid rgba(255,255,255,.07);
  font-size: 0.86rem; color: rgba(255,255,255,.75); line-height: 1.5;
}
.hl-item:last-child { border-bottom: none; }
.hl-dot { color: #fbbf24; font-size: 0.6rem; margin-top: 5px; flex-shrink: 0; }

/* ════════════════════════════════════
   SKILLS
════════════════════════════════════ */
.skill-card {
  border-radius: var(--radius); padding: 1.5rem;
  margin-bottom: 1rem; box-shadow: var(--shadow);
  transition: box-shadow .25s, transform .25s;
}
.skill-card:hover { box-shadow: var(--shadow-hover); transform: translateY(-2px); }
.skill-card-header {
  display: flex; align-items: center; gap: 10px;
  margin-bottom: 1.1rem; padding-bottom: 0.8rem;
  border-bottom: 1px solid rgba(0,0,0,.07);
}
.skill-card-icon { font-size: 1.3rem; }
.skill-card-title { font-size: 0.88rem; font-weight: 700; letter-spacing: .02em; }
.sk-item { margin-bottom: 0.85rem; }
.sk-row { display: flex; justify-content: space-between; margin-bottom: 5px; }
.sk-name { font-size: 0.84rem; color: var(--text-b); font-weight: 500; }
.sk-pct { font-size: 0.78rem; font-family: 'JetBrains Mono', monospace; font-weight: 600; }
.sk-track { height: 6px; background: rgba(0,0,0,.08); border-radius: 3px; overflow: hidden; }
.sk-fill { height: 100%; border-radius: 3px; transition: width 1s ease; }

.tools-wrap {
  background: var(--white); border: 1.5px solid var(--border);
  border-radius: var(--radius); padding: 1.5rem 1.8rem;
  margin-top: 0.5rem; box-shadow: var(--shadow);
}
.tools-title { font-size: 0.9rem; font-weight: 700; color: var(--text-h); margin-bottom: 1rem; }
.tools-cloud { display: flex; flex-wrap: wrap; gap: 9px; }
.tool-chip {
  background: var(--surface); color: var(--text-b);
  border: 1px solid var(--border); border-radius: 6px;
  padding: 5px 13px; font-size: 0.8rem; font-weight: 500;
  font-family: 'JetBrains Mono', monospace;
  transition: all .2s; cursor: default;
}
.tool-chip:hover {
  background: var(--blue-lt); color: var(--blue);
  border-color: #bfdbfe; transform: translateY(-1px);
}

/* ════════════════════════════════════
   PROJECTS
════════════════════════════════════ */
.proj-header-card {
  padding: 1.2rem 1.5rem; border-radius: 10px;
  margin-bottom: 4px;
}
.proj-cat-chip {
  font-size: 0.72rem; font-weight: 700;
  text-transform: uppercase; letter-spacing: .06em;
  border-radius: 100px; padding: 3px 11px;
  display: inline-block; margin-bottom: 0.5rem;
}
.proj-title {
  font-size: 1.1rem; font-weight: 700; color: var(--text-h);
  margin: 0 0 2px; font-family: 'Outfit', sans-serif;
}
.proj-subtitle { font-size: 0.83rem; color: var(--text-m); margin: 0; }
.proj-detail-block { margin-bottom: 1.2rem; }
.pd-label {
  font-size: 0.7rem; font-weight: 700; text-transform: uppercase;
  letter-spacing: .1em; color: var(--text-m); margin-bottom: 0.45rem;
}
.pd-text { font-size: 0.92rem; color: var(--text-b); line-height: 1.7; margin: 0; }
.pd-insight {
  font-size: 0.88rem; color: var(--text-b); padding: 0.3rem 0;
  display: flex; align-items: flex-start; gap: 8px; line-height: 1.5;
}
.proj-impact {
  padding: 0.9rem 1rem; border-radius: 8px; margin-top: 0.5rem;
}
.proj-tools-cloud { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 0.4rem; }
.proj-tool {
  font-size: 0.78rem; font-family: 'JetBrains Mono', monospace;
  border: 1px solid; border-radius: 5px; padding: 4px 10px;
  font-weight: 500;
}

/* ════════════════════════════════════
   EXPERIENCE
════════════════════════════════════ */
.exp-card {
  background: var(--white); border: 1.5px solid var(--border);
  border-radius: var(--radius); padding: 1.6rem 1.8rem;
  box-shadow: var(--shadow); transition: box-shadow .25s;
}
.exp-card:hover { box-shadow: var(--shadow-hover); }
.exp-card-top { display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 1rem; margin-bottom: 1.2rem; }
.exp-company { font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: .1em; color: var(--text-m); margin-bottom: 3px; }
.exp-role { font-size: 1.05rem; font-weight: 700; color: var(--text-h); margin-bottom: 6px; }
.exp-meta { display: flex; gap: 16px; flex-wrap: wrap; }
.exp-dur, .exp-loc { font-size: 0.8rem; color: var(--text-m); }
.exp-metrics-row { display: flex; gap: 12px; flex-wrap: wrap; }
.exp-metric {
  text-align: center; background: var(--surface);
  border: 1px solid var(--border); border-radius: 10px;
  padding: 0.6rem 1rem; min-width: 70px;
}
.em-val { font-size: 1.2rem; font-weight: 700; line-height: 1; }
.em-label { font-size: 0.68rem; color: var(--text-m); margin-top: 3px; }
.exp-achievements { border-top: 1px solid var(--border); padding-top: 1rem; }
.exp-ach {
  display: flex; align-items: flex-start; gap: 11px;
  padding: 0.4rem 0; font-size: 0.88rem; color: var(--text-b); line-height: 1.6;
}
.ach-dot { width: 7px; height: 7px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }

/* ════════════════════════════════════
   CERTIFICATIONS
════════════════════════════════════ */
.cert-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 14px; }
.cert-card {
  background: var(--white); border: 1.5px solid var(--border);
  border-radius: var(--radius); padding: 1.4rem 1.5rem;
  box-shadow: var(--shadow); position: relative; overflow: hidden;
  transition: all .25s;
}
.cert-card::after {
  content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
  background: linear-gradient(90deg, #1a56db, #7c3aed);
}
.cert-card:hover { box-shadow: var(--shadow-hover); transform: translateY(-3px); }
.cert-icon { font-size: 1.9rem; margin-bottom: 0.7rem; }
.cert-name { font-size: 0.92rem; font-weight: 700; color: var(--text-h); line-height: 1.4; margin-bottom: 0.3rem; }
.cert-issuer { font-size: 0.8rem; color: var(--blue); font-weight: 600; margin-bottom: 0.2rem; }
.cert-year { font-size: 0.75rem; color: var(--text-m); font-family: 'JetBrains Mono', monospace; }

.award-card {
  background: linear-gradient(135deg, #fffbeb, #fef3c7);
  border: 1.5px solid #fde68a; border-radius: 12px;
  padding: 1rem 1.4rem; margin-bottom: 0.9rem;
  display: flex; align-items: center; gap: 13px;
}
.award-icon { font-size: 1.5rem; flex-shrink: 0; }
.award-text { font-size: 0.9rem; color: var(--text-h); font-weight: 500; line-height: 1.5; }

/* ════════════════════════════════════
   EDUCATION
════════════════════════════════════ */
.edu-card {
  background: var(--white); border: 1.5px solid var(--border);
  border-radius: var(--radius); padding: 1.5rem 1.8rem;
  display: flex; align-items: center; gap: 1.4rem;
  box-shadow: var(--shadow); margin-bottom: 1rem;
  transition: all .25s;
}
.edu-card:hover { box-shadow: var(--shadow-hover); border-color: #bfdbfe; }
.edu-icon-wrap {
  width: 56px; height: 56px; border-radius: 14px;
  background: var(--blue-lt); display: flex; align-items: center;
  justify-content: center; font-size: 1.7rem; flex-shrink: 0;
  border: 1px solid #bfdbfe;
}
.edu-degree { font-size: 1rem; font-weight: 700; color: var(--text-h); margin-bottom: 3px; }
.edu-inst { font-size: 0.86rem; color: var(--blue); font-weight: 600; margin-bottom: 3px; }
.edu-year { font-size: 0.78rem; color: var(--text-m); font-family: 'JetBrains Mono', monospace; }
.edu-badge {
  margin-left: auto; flex-shrink: 0;
  background: #eff6ff; color: var(--blue);
  border: 1px solid #bfdbfe; border-radius: 6px;
  padding: 4px 12px; font-size: 0.72rem; font-weight: 700;
  text-transform: uppercase; letter-spacing: .05em;
}

/* ════════════════════════════════════
   CONTACT
════════════════════════════════════ */
.contact-card {
  background: var(--white); border: 1.5px solid var(--border);
  border-radius: var(--radius); padding: 1.8rem;
  box-shadow: var(--shadow);
}
.contact-card-title { font-size: 1rem; font-weight: 700; color: var(--text-h); margin: 0 0 1.4rem; }
.contact-row { display: flex; align-items: center; gap: 13px; margin-bottom: 1.1rem; }
.cr-icon {
  width: 40px; height: 40px; border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.1rem; flex-shrink: 0;
}
.cr-label { font-size: 0.68rem; text-transform: uppercase; letter-spacing: .08em; color: var(--text-s); }
.cr-val { font-size: 0.88rem; color: var(--text-b); text-decoration: none; font-weight: 500; }
.cr-val:hover { color: var(--blue); }

/* ════════════════════════════════════
   FOOTER
════════════════════════════════════ */
.footer {
  text-align: center; padding: 2.5rem 0 1rem;
  border-top: 1px solid var(--border); margin-top: 3rem;
}
.footer-name {
  font-family: 'Cormorant Garamond', serif;
  font-size: 1.4rem; font-weight: 700; color: var(--text-h); margin-bottom: 4px;
}
.footer-sub { font-size: 0.82rem; color: var(--text-m); margin-bottom: 0.5rem; }
.footer-copy { font-size: 0.75rem; color: var(--text-s); }

/* ════════════════════════════════════
   STREAMLIT WIDGET OVERRIDES
════════════════════════════════════ */
/* Sidebar radio */
[data-testid="stSidebar"] .stRadio > label { display: none !important; }
[data-testid="stSidebar"] .stRadio > div {
  display: flex !important; flex-direction: column !important; gap: 2px !important;
}
[data-testid="stSidebar"] .stRadio > div > label {
  background: none !important; border: none !important;
  padding: 0.6rem 1.4rem !important; border-radius: 0 !important;
  font-size: 0.85rem !important; color: var(--text-b) !important;
  cursor: pointer !important; transition: background .15s !important;
  font-weight: 500 !important;
}
[data-testid="stSidebar"] .stRadio > div > label:hover {
  background: var(--blue-lt) !important; color: var(--blue) !important;
}
[data-testid="stSidebar"] .stRadio > div > label[data-checked="true"] {
  background: var(--blue-lt) !important; color: var(--blue) !important;
  font-weight: 700 !important; border-left: 3px solid var(--blue) !important;
}
/* Hide default radio circles */
[data-testid="stSidebar"] .stRadio input[type="radio"] { display: none !important; }

/* Form inputs */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
  background: var(--off) !important;
  border: 1.5px solid var(--border) !important;
  color: var(--text-h) !important; border-radius: 8px !important;
  font-family: 'Outfit', sans-serif !important; font-size: 0.9rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
  border-color: #93c5fd !important;
  box-shadow: 0 0 0 3px rgba(29,78,216,.1) !important;
}
/* Form submit button */
.stFormSubmitButton > button {
  background: var(--blue) !important; color: white !important;
  font-weight: 700 !important; font-size: 0.9rem !important;
  border: none !important; border-radius: 9px !important;
  padding: 0.65rem !important; width: 100% !important;
  transition: all .2s !important;
}
.stFormSubmitButton > button:hover { background: #1d4ed8 !important; transform: translateY(-1px) !important; }

/* Expander */
.stExpander {
  background: var(--white) !important; border: 1.5px solid var(--border) !important;
  border-radius: 10px !important; box-shadow: var(--shadow) !important;
}
.stExpander summary {
  font-weight: 600 !important; color: var(--text-h) !important;
  font-size: 0.9rem !important;
}

/* Metrics */
[data-testid="metric-container"] {
  background: var(--surface) !important;
  border: 1px solid var(--border) !important; border-radius: 10px !important;
  padding: 0.8rem !important;
}
[data-testid="metric-container"] label { color: var(--text-m) !important; font-size: 0.75rem !important; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { color: var(--blue) !important; font-size: 1.4rem !important; font-weight: 700 !important; }

/* Divider */
hr { border: none !important; border-top: 1px solid var(--border) !important; margin: 1.5rem 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Import components ─────────────────────────────────────────────────────────
from components.hero import render_hero, get_image_base64
from components.skills import render_skills
from components.projects import render_projects
from components.experience import render_experience
from components.contact import render_contact

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    img_b64 = get_image_base64("assets/profile.jpg")
    if img_b64:
        avatar_html = f'<img src="data:image/jpeg;base64,{img_b64}" class="sb-avatar"/>'
    else:
        avatar_html = '<div style="width:80px;height:80px;border-radius:50%;background:#1a56db;display:flex;align-items:center;justify-content:center;font-size:1.5rem;color:white;margin:0 auto 0.9rem;">MJ</div>'

    st.markdown(f"""
    <div class="sb-top">
        {avatar_html}
        <div class="sb-name">Mayank Jain</div>
        <div class="sb-role">Business Analyst &amp; Change Management<br/>IBM Alumni · PSPO I</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sb-section-label">Navigate</div>', unsafe_allow_html=True)

    page = st.radio("", [
        "🏠  Home",
        "👤  About Me",
        "⚡  Skills",
        "🚀  Projects",
        "💼  Experience",
        "🏆  Certifications",
        "🎓  Education",
        "📬  Contact"
    ], label_visibility="collapsed")

    st.markdown('<div class="sb-section-label">Quick Links</div>', unsafe_allow_html=True)
    st.markdown("""
    <a href="mailto:mayankmba23@gmail.com" class="sb-link-row">
        <span class="sb-link-icon">📧</span> mayankmba23@gmail.com
    </a>
    <a href="https://www.linkedin.com/in/mayankjainibm" target="_blank" class="sb-link-row">
        <span class="sb-link-icon">💼</span> LinkedIn Profile
    </a>
    <a href="tel:+919462820330" class="sb-link-row">
        <span class="sb-link-icon">📱</span> +91-9462820330
    </a>
    <div class="sb-footer">Portfolio v2.0 · Streamlit</div>
    """, unsafe_allow_html=True)

# ── Page routing ──────────────────────────────────────────────────────────────
pg = page.split("  ")[-1].strip()

if pg == "Home":
    render_hero(data)
    st.markdown("<br>", unsafe_allow_html=True)

    # About preview on home
    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">WHO I AM</div>
      <h2 class="section-heading">About Me</h2>
    </div>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns([3, 2], gap="large")
    with col1:
        st.markdown(f"""
        <div class="about-summary-card">
          <div class="asc-label">Professional Summary</div>
          <p class="asc-text">{data['summary']}</p>
          <div class="asc-label">Career Goals</div>
          <p class="asc-goals">{data['career_goals']}</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        hl = "".join([f'<div class="hl-item"><span class="hl-dot">◆</span><span>{h}</span></div>' for h in data["highlights"]])
        st.markdown(f"""
        <div class="highlights-card">
          <div class="hc-title">⭐ Key Highlights</div>
          {hl}
        </div>
        """, unsafe_allow_html=True)

elif pg == "About Me":
    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">WHO I AM</div>
      <h2 class="section-heading">About Me</h2>
      <p class="section-sub">My story, values and what drives me professionally</p>
    </div>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns([3, 2], gap="large")
    with col1:
        st.markdown(f"""
        <div class="about-summary-card">
          <div class="asc-label">Professional Summary</div>
          <p class="asc-text">{data['summary']}</p>
          <div class="asc-label">Career Goals</div>
          <p class="asc-goals">{data['career_goals']}</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        hl = "".join([f'<div class="hl-item"><span class="hl-dot">◆</span><span>{h}</span></div>' for h in data["highlights"]])
        st.markdown(f"""
        <div class="highlights-card">
          <div class="hc-title">⭐ Key Highlights</div>
          {hl}
        </div>
        """, unsafe_allow_html=True)

elif pg == "Skills":
    render_skills(data)

elif pg == "Projects":
    render_projects(data)

elif pg == "Experience":
    render_experience(data)

elif pg == "Certifications":
    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">CREDENTIALS</div>
      <h2 class="section-heading">Certifications & Awards</h2>
      <p class="section-sub">Professional credentials that validate my expertise</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="cert-grid">', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, cert in enumerate(data["certifications"]):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="cert-card">
              <div class="cert-icon">{cert['icon']}</div>
              <div class="cert-name">{cert['name']}</div>
              <div class="cert-issuer">{cert['issuer']}</div>
              <div class="cert-year">📅 {cert['year']}</div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<h3 style="font-size:1rem; font-weight:700; color:#0f172a; margin-bottom:1rem;">🎖️ Awards & Recognitions</h3>', unsafe_allow_html=True)
    for award in data["awards"]:
        st.markdown(f"""
        <div class="award-card">
          <span class="award-icon">🏅</span>
          <span class="award-text">{award}</span>
        </div>
        """, unsafe_allow_html=True)

elif pg == "Education":
    st.markdown("""
    <div class="section-wrap">
      <div class="section-label">ACADEMICS</div>
      <h2 class="section-heading">Education</h2>
      <p class="section-sub">The academic foundation behind the professional expertise</p>
    </div>
    """, unsafe_allow_html=True)
    for edu in data["education"]:
        st.markdown(f"""
        <div class="edu-card">
          <div class="edu-icon-wrap">{edu['icon']}</div>
          <div>
            <div class="edu-degree">{edu['degree']}</div>
            <div class="edu-inst">{edu['institution']}</div>
            <div class="edu-year">{edu['year']}</div>
          </div>
          <span class="edu-badge">{edu['type']}</span>
        </div>
        """, unsafe_allow_html=True)

elif pg == "Contact":
    render_contact(data)
