import streamlit as st
import base64
import math
import random
from PIL import Image
import io

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Temo Fit Pro • AI Fitness",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── FULL CUSTOM CSS ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@300;400;500;600;700&family=Orbitron:wght@400;500;600;700;800;900&family=Inter:wght@300;400;500;600&display=swap');

/* ── RESET ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

/* ── HIDE STREAMLIT UI ── */
#MainMenu, footer, header, .stDeployButton,
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"], .viewerBadge_container__1QSob { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }
[data-testid="stAppViewContainer"] { background: transparent !important; }
[data-testid="stVerticalBlock"] { gap: 0 !important; }
section[data-testid="stSidebar"] { display: none !important; }

/* ── ROOT VARS ── */
:root {
  --bg-primary:   #050505;
  --bg-secondary: #0B0F14;
  --bg-card:      rgba(255,255,255,0.04);
  --accent:       #A3FF12;
  --accent-dim:   rgba(163,255,18,0.15);
  --accent-glow:  rgba(163,255,18,0.6);
  --text-primary: #F0F4F8;
  --text-muted:   rgba(240,244,248,0.45);
  --border:       rgba(163,255,18,0.12);
  --glass-blur:   blur(20px);
  --radius-card:  28px;
  --radius-btn:   14px;
  --shadow-glow:  0 0 40px rgba(163,255,18,0.18), 0 0 80px rgba(163,255,18,0.06);
}

/* ── APP WRAPPER ── */
.stApp {
  background: var(--bg-primary) !important;
  font-family: 'Inter', sans-serif;
  color: var(--text-primary);
  min-height: 100vh;
  position: relative;
  overflow-x: hidden;
}

/* Animated background grid */
.stApp::before {
  content: '';
  position: fixed;
  inset: 0;
  background-image:
    linear-gradient(rgba(163,255,18,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(163,255,18,0.03) 1px, transparent 1px);
  background-size: 60px 60px;
  pointer-events: none;
  z-index: 0;
  animation: gridScroll 20s linear infinite;
}
@keyframes gridScroll {
  0%   { background-position: 0 0; }
  100% { background-position: 60px 60px; }
}

/* Ambient orbs */
.stApp::after {
  content: '';
  position: fixed;
  top: -20%;
  right: -10%;
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, rgba(163,255,18,0.06) 0%, transparent 70%);
  pointer-events: none;
  z-index: 0;
  animation: orbFloat 8s ease-in-out infinite;
}
@keyframes orbFloat {
  0%,100% { transform: translateY(0) scale(1); }
  50%      { transform: translateY(-40px) scale(1.05); }
}

/* ── HEADER ── */
.temo-header {
  position: relative;
  z-index: 10;
  padding: 28px 48px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid var(--border);
  background: linear-gradient(180deg, rgba(5,5,5,0.95) 0%, transparent 100%);
  backdrop-filter: var(--glass-blur);
}

.temo-brand {
  display: flex;
  align-items: center;
  gap: 16px;
}

.temo-logo {
  width: 52px; height: 52px;
  background: linear-gradient(135deg, var(--accent) 0%, #6EE000 100%);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  box-shadow: 0 0 30px rgba(163,255,18,0.5), 0 0 60px rgba(163,255,18,0.2);
  animation: logoPulse 3s ease-in-out infinite;
}
@keyframes logoPulse {
  0%,100% { box-shadow: 0 0 30px rgba(163,255,18,0.5), 0 0 60px rgba(163,255,18,0.2); }
  50%      { box-shadow: 0 0 50px rgba(163,255,18,0.8), 0 0 100px rgba(163,255,18,0.3); }
}

.temo-name {
  font-family: 'Orbitron', monospace;
  font-size: 26px;
  font-weight: 800;
  color: #fff;
  letter-spacing: 2px;
  text-shadow: 0 0 20px rgba(163,255,18,0.4);
}
.temo-name span { color: var(--accent); }

.temo-tagline {
  font-size: 11px;
  color: var(--text-muted);
  letter-spacing: 3px;
  text-transform: uppercase;
  margin-top: 2px;
}

.ai-badge {
  display: flex;
  align-items: center;
  gap: 8px;
  background: var(--accent-dim);
  border: 1px solid var(--accent);
  border-radius: 50px;
  padding: 8px 20px;
  font-family: 'Orbitron', monospace;
  font-size: 11px;
  font-weight: 600;
  color: var(--accent);
  letter-spacing: 2px;
  animation: badgePulse 2s ease-in-out infinite;
}
@keyframes badgePulse {
  0%,100% { box-shadow: 0 0 10px rgba(163,255,18,0.2); }
  50%      { box-shadow: 0 0 25px rgba(163,255,18,0.5); }
}
.ai-dot {
  width: 8px; height: 8px;
  background: var(--accent);
  border-radius: 50%;
  animation: dotBlink 1.5s ease-in-out infinite;
}
@keyframes dotBlink {
  0%,100% { opacity: 1; }
  50%      { opacity: 0.3; }
}

/* ── MAIN LAYOUT ── */
.main-layout {
  position: relative;
  z-index: 5;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  padding: 32px 48px 48px;
  max-width: 1600px;
  margin: 0 auto;
}

/* ── GLASS CARD ── */
.glass-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-card);
  backdrop-filter: var(--glass-blur);
  padding: 32px;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}
.glass-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--accent-glow), transparent);
  opacity: 0.5;
}
.glass-card:hover {
  border-color: rgba(163,255,18,0.25);
  box-shadow: var(--shadow-glow);
  transform: translateY(-2px);
}

/* ── SECTION TITLE ── */
.section-title {
  font-family: 'Orbitron', monospace;
  font-size: 16px;
  font-weight: 700;
  color: var(--accent);
  letter-spacing: 3px;
  text-transform: uppercase;
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  gap: 10px;
}
.section-subtitle {
  font-size: 13px;
  color: var(--text-muted);
  margin-bottom: 28px;
  letter-spacing: 0.5px;
}

/* ── CALORIE RING ── */
.calorie-ring-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin: 24px 0;
}
.calorie-ring {
  position: relative;
  width: 200px; height: 200px;
}
.ring-svg { transform: rotate(-90deg); }
.ring-bg   { fill: none; stroke: rgba(255,255,255,0.06); stroke-width: 12; }
.ring-fill {
  fill: none;
  stroke: url(#greenGrad);
  stroke-width: 12;
  stroke-linecap: round;
  stroke-dasharray: 502;
  stroke-dashoffset: 502;
  transition: stroke-dashoffset 1.2s cubic-bezier(0.4,0,0.2,1);
  filter: drop-shadow(0 0 8px rgba(163,255,18,0.8));
}
.ring-center {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.ring-cal-number {
  font-family: 'Orbitron', monospace;
  font-size: 36px;
  font-weight: 900;
  color: #fff;
  line-height: 1;
  text-shadow: 0 0 20px rgba(163,255,18,0.5);
}
.ring-cal-label {
  font-size: 11px;
  color: var(--text-muted);
  letter-spacing: 2px;
  text-transform: uppercase;
  margin-top: 4px;
}

/* ── STAT STRIP ── */
.stat-strip {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  margin: 20px 0;
}
.stat-item {
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 16px;
  padding: 14px 10px;
  text-align: center;
  transition: all 0.2s;
}
.stat-item:hover {
  border-color: var(--accent);
  background: var(--accent-dim);
}
.stat-icon  { font-size: 20px; margin-bottom: 4px; }
.stat-value { font-family:'Orbitron',monospace; font-size:18px; font-weight:700; color:#fff; }
.stat-label { font-size:10px; color:var(--text-muted); letter-spacing:1px; text-transform:uppercase; margin-top:2px; }

/* ── INPUTS ── */
.stNumberInput > div > div > input,
.stSelectbox > div > div > div,
.stTextInput > div > div > input {
  background: rgba(255,255,255,0.05) !important;
  border: 1px solid rgba(163,255,18,0.2) !important;
  border-radius: 14px !important;
  color: #fff !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 14px !important;
  padding: 12px 16px !important;
  transition: all 0.2s !important;
}
.stNumberInput > div > div > input:focus,
.stTextInput > div > div > input:focus {
  border-color: var(--accent) !important;
  box-shadow: 0 0 20px rgba(163,255,18,0.2) !important;
  outline: none !important;
}
.stSelectbox > div > div > div:focus-within {
  border-color: var(--accent) !important;
}
label, .stNumberInput label, .stSelectbox label {
  color: var(--text-muted) !important;
  font-size: 12px !important;
  font-weight: 500 !important;
  letter-spacing: 1px !important;
  text-transform: uppercase !important;
  margin-bottom: 6px !important;
}
.stSelectbox [data-baseweb="select"] > div {
  background: rgba(255,255,255,0.05) !important;
  border: 1px solid rgba(163,255,18,0.2) !important;
  border-radius: 14px !important;
  color: #fff !important;
}
.stSelectbox [data-baseweb="popover"] {
  background: #0B0F14 !important;
  border: 1px solid rgba(163,255,18,0.3) !important;
  border-radius: 14px !important;
}
[data-baseweb="option"] { color: #fff !important; background: transparent !important; }
[data-baseweb="option"]:hover { background: var(--accent-dim) !important; }

/* ── BUTTON ── */
.stButton > button {
  background: linear-gradient(135deg, var(--accent) 0%, #6EE000 100%) !important;
  color: #050505 !important;
  border: none !important;
  border-radius: var(--radius-btn) !important;
  font-family: 'Orbitron', monospace !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  letter-spacing: 2px !important;
  padding: 14px 28px !important;
  width: 100% !important;
  cursor: pointer !important;
  transition: all 0.2s ease !important;
  box-shadow: 0 0 30px rgba(163,255,18,0.3) !important;
  text-transform: uppercase !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 0 50px rgba(163,255,18,0.6) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── UPLOAD ZONE ── */
[data-testid="stFileUploader"] {
  background: rgba(163,255,18,0.03) !important;
  border: 2px dashed rgba(163,255,18,0.3) !important;
  border-radius: 20px !important;
  padding: 24px !important;
  text-align: center !important;
  transition: all 0.3s !important;
}
[data-testid="stFileUploader"]:hover {
  border-color: var(--accent) !important;
  background: rgba(163,255,18,0.06) !important;
}
[data-testid="stFileUploader"] label {
  color: var(--text-muted) !important;
  font-size: 13px !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
}

/* ── RESULT CARDS ── */
.result-card {
  background: rgba(163,255,18,0.05);
  border: 1px solid rgba(163,255,18,0.2);
  border-radius: 20px;
  padding: 20px 24px;
  margin: 12px 0;
  position: relative;
  overflow: hidden;
  animation: fadeSlideIn 0.5s ease forwards;
}
@keyframes fadeSlideIn {
  from { opacity:0; transform:translateY(16px); }
  to   { opacity:1; transform:translateY(0); }
}
.result-card::after {
  content: '';
  position: absolute;
  top: 0; left: 0; bottom: 0;
  width: 3px;
  background: linear-gradient(180deg, var(--accent), transparent);
  border-radius: 2px;
}

.macro-row {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
  margin: 16px 0;
}
.macro-chip {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 14px;
  padding: 14px;
  text-align: center;
  transition: all 0.2s;
  animation: fadeSlideIn 0.5s ease forwards;
}
.macro-chip:hover {
  border-color: var(--accent);
  background: var(--accent-dim);
  transform: scale(1.02);
}
.macro-emoji { font-size: 22px; display:block; margin-bottom:6px; }
.macro-val {
  font-family: 'Orbitron', monospace;
  font-size: 22px;
  font-weight: 700;
  color: var(--accent);
  text-shadow: 0 0 15px rgba(163,255,18,0.5);
}
.macro-name { font-size:11px; color:var(--text-muted); letter-spacing:1.5px; text-transform:uppercase; margin-top:3px; }

/* ── WATER TRACKER ── */
.water-track {
  display: flex;
  gap: 8px;
  margin: 16px 0;
  flex-wrap: wrap;
}
.water-drop {
  font-size: 24px;
  opacity: 0.25;
  cursor: pointer;
  transition: all 0.2s;
  filter: grayscale(1);
}
.water-drop.active {
  opacity: 1;
  filter: none;
  animation: dropBounce 0.3s ease;
}
@keyframes dropBounce {
  0%   { transform: scale(1); }
  50%  { transform: scale(1.4); }
  100% { transform: scale(1); }
}

/* ── PROGRESS BAR ── */
.prog-bar-wrap { margin: 10px 0; }
.prog-label {
  display: flex;
  justify-content: space-between;
  margin-bottom: 6px;
  font-size: 12px;
  color: var(--text-muted);
}
.prog-track {
  height: 6px;
  background: rgba(255,255,255,0.06);
  border-radius: 99px;
  overflow: hidden;
}
.prog-fill {
  height: 100%;
  border-radius: 99px;
  background: linear-gradient(90deg, var(--accent), #6EE000);
  box-shadow: 0 0 10px rgba(163,255,18,0.5);
  transition: width 1s cubic-bezier(0.4,0,0.2,1);
}

/* ── SPINNER ── */
.ai-spinner {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  padding: 40px;
}
.spinner-ring {
  width: 60px; height: 60px;
  border: 3px solid rgba(163,255,18,0.1);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  box-shadow: 0 0 20px rgba(163,255,18,0.3);
}
@keyframes spin { to { transform: rotate(360deg); } }
.spinner-text {
  font-family: 'Orbitron', monospace;
  font-size: 12px;
  color: var(--accent);
  letter-spacing: 2px;
  animation: textFade 1s ease-in-out infinite;
}
@keyframes textFade {
  0%,100% { opacity:1; }
  50%      { opacity:0.4; }
}

/* ── MOTIVATIONAL QUOTE ── */
.quote-strip {
  background: var(--accent-dim);
  border: 1px solid rgba(163,255,18,0.2);
  border-radius: 16px;
  padding: 16px 22px;
  margin: 20px 0 0;
  font-style: italic;
  font-size: 13px;
  color: var(--text-muted);
  display: flex;
  gap: 12px;
  align-items: center;
}
.quote-icon { font-size:22px; flex-shrink:0; }

/* ── IMAGE PREVIEW ── */
.img-preview-wrap {
  border-radius: 20px;
  overflow: hidden;
  border: 1px solid var(--border);
  margin: 16px 0;
  position: relative;
}
.img-preview-wrap img { width:100%; display:block; border-radius:20px; }
.img-overlay {
  position:absolute; bottom:0; left:0; right:0;
  background:linear-gradient(transparent, rgba(5,5,5,0.8));
  padding:20px 16px 12px;
  font-size:11px;
  color:var(--accent);
  letter-spacing:2px;
}

/* ── NUTRITION ADVICE ── */
.advice-box {
  background: rgba(163,255,18,0.04);
  border: 1px solid rgba(163,255,18,0.15);
  border-radius: 16px;
  padding: 16px 20px;
  font-size:13px;
  color: var(--text-muted);
  line-height: 1.7;
  direction: rtl;
  text-align: right;
}
.advice-box strong { color: var(--accent); }

/* ── CALORIE RESULT ── */
.cal-result-card {
  background: linear-gradient(135deg, rgba(163,255,18,0.08) 0%, rgba(110,224,0,0.03) 100%);
  border: 1px solid rgba(163,255,18,0.3);
  border-radius: 20px;
  padding: 24px;
  text-align: center;
  margin: 16px 0;
}
.cal-result-num {
  font-family: 'Orbitron', monospace;
  font-size: 48px;
  font-weight: 900;
  color: var(--accent);
  text-shadow: 0 0 30px rgba(163,255,18,0.6);
  line-height: 1;
}
.cal-result-label {
  font-size: 12px;
  color: var(--text-muted);
  letter-spacing: 3px;
  text-transform: uppercase;
  margin-top: 6px;
}

/* ── DIVIDER ── */
.neon-divider {
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(163,255,18,0.3), transparent);
  margin: 24px 0;
}

/* ── RTL TEXT ── */
.rtl { direction: rtl; text-align: right; }

/* ── TIPS ── */
.tip-card {
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 14px;
  padding: 12px 16px;
  font-size: 12px;
  color: var(--text-muted);
  margin: 8px 0;
  display: flex;
  gap:10px;
  align-items: flex-start;
  transition: all 0.2s;
}
.tip-card:hover {
  border-color: rgba(163,255,18,0.2);
  color: var(--text-primary);
}

/* ── COLUMNS ── */
[data-testid="stColumns"] { gap: 24px !important; }
[data-testid="stColumn"] { padding: 0 !important; }

/* ── STREAMLIT ELEMENTS ── */
.stMarkdown { color: var(--text-primary) !important; }
.stAlert { border-radius: 16px !important; }
[data-testid="stImage"] img { border-radius: 20px !important; }

/* input number arrows */
input[type=number]::-webkit-inner-spin-button { opacity: 0.3; }

/* scrollbar */
::-webkit-scrollbar { width:6px; }
::-webkit-scrollbar-track { background:transparent; }
::-webkit-scrollbar-thumb { background:rgba(163,255,18,0.3); border-radius:3px; }

/* ── FOOTER ── */
.temo-footer {
  text-align:center;
  padding:20px;
  font-size:11px;
  color:rgba(163,255,18,0.3);
  letter-spacing:2px;
  font-family:'Orbitron',monospace;
  border-top:1px solid rgba(163,255,18,0.06);
  margin-top:20px;
  position: relative;
  z-index: 5;
}
</style>
""", unsafe_allow_html=True)

# ─── MOTIVATIONAL QUOTES ──────────────────────────────────────────────────────
QUOTES = [
    "💡 الجسم يحقق ما تؤمن به العقل. ابدأ رحلتك اليوم.",
    "🔥 كل تمرين هو خطوة نحو نسخة أفضل منك.",
    "⚡ الانضباط يصنع الفرق بين الحلم والواقع.",
    "🏆 المستحيل كلمة في قاموس الضعفاء. أنت أقوى.",
    "💪 لا تتوقف حتى تفتخر بنفسك.",
    "🌟 جسمك معبدك — اعتنِ به كأغلى ما تملك.",
]

FITNESS_TIPS = [
    ("💧", "اشرب 8-10 أكواب ماء يومياً لتحسين الأداء الرياضي."),
    ("🥗", "تناول 5 حصص من الخضروات والفواكه يومياً."),
    ("😴", "النوم 7-9 ساعات يعزز بناء العضلات والتعافي."),
    ("⏱️", "الكارديو 30 دقيقة 5 أيام أسبوعياً يحرق الدهون بفعالية."),
    ("🥩", "البروتين الكافي يساعد في الشبع وبناء العضلات."),
]

# ─── SESSION STATE ─────────────────────────────────────────────────────────────
if "water_cups" not in st.session_state:    st.session_state.water_cups = 0
if "ai_result"  not in st.session_state:    st.session_state.ai_result  = None
if "calc_done"  not in st.session_state:    st.session_state.calc_done  = False
if "bmr"        not in st.session_state:    st.session_state.bmr        = 0
if "tdee"       not in st.session_state:    st.session_state.tdee       = 0
if "cal_goal"   not in st.session_state:    st.session_state.cal_goal   = 0
if "cardio_min" not in st.session_state:    st.session_state.cardio_min = 0

# ─── HEADER ───────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="temo-header">
  <div class="temo-brand">
    <div class="temo-logo">⚡</div>
    <div>
      <div class="temo-name">TEMO <span>FIT</span> PRO</div>
      <div class="temo-tagline">AI-Powered Fitness Intelligence • 2026</div>
    </div>
  </div>
  <div style="display:flex;gap:16px;align-items:center;">
    <div style="font-size:12px;color:var(--text-muted);letter-spacing:1px;">
      <span style="color:var(--accent)">●</span> SYSTEM ONLINE
    </div>
    <div class="ai-badge">
      <div class="ai-dot"></div>
      AI ENGINE v4.0
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── MOTIVATIONAL QUOTE ───────────────────────────────────────────────────────
quote = random.choice(QUOTES)
st.markdown(f"""
<div style="padding:0 48px;margin-top:16px;position:relative;z-index:5;">
  <div class="quote-strip">
    <span class="quote-icon">✨</span>
    <span>{quote}</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── MAIN CONTENT ─────────────────────────────────────────────────────────────
st.markdown('<div style="padding:0 48px;position:relative;z-index:5;">', unsafe_allow_html=True)

col_left, col_right = st.columns(2, gap="large")

# ══════════════════════════════════════════════════════════════════════════════
# LEFT COLUMN — CALORIES CALCULATOR + DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
with col_left:

    # ── SECTION HEADER ──
    st.markdown("""
    <div class="glass-card" style="margin-bottom:20px;">
      <div class="section-title">⚡ حاسبة السعرات</div>
      <div class="section-subtitle">احسب احتياجاتك اليومية بدقة عالية</div>
    </div>
    """, unsafe_allow_html=True)

    # ── INPUT CARD ──
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 بياناتك الشخصية</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">أدخل معلوماتك للحصول على تحليل دقيق</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        age    = st.number_input("العمر (سنة)", min_value=10, max_value=100, value=25, step=1)
        weight = st.number_input("الوزن (كجم)", min_value=30.0, max_value=300.0, value=75.0, step=0.5)
        goal   = st.selectbox("الهدف",
                    ["خسارة الوزن", "الحفاظ على الوزن", "بناء العضلات", "تحسين الأداء"])
    with c2:
        height = st.number_input("الطول (سم)", min_value=100, max_value=250, value=175, step=1)
        gender = st.selectbox("الجنس", ["ذكر", "أنثى"])
        activity = st.selectbox("مستوى النشاط", [
            "خامل (بدون رياضة)",
            "نشاط خفيف (1-3 أيام/أسبوع)",
            "نشاط متوسط (3-5 أيام/أسبوع)",
            "نشاط عالي (6-7 أيام/أسبوع)",
            "نشاط مكثف جداً",
        ])

    calc_btn = st.button("⚡ احسب الآن", key="calc_btn")

    if calc_btn:
        # BMR (Mifflin-St Jeor)
        if gender == "ذكر":
            bmr = 10*weight + 6.25*height - 5*age + 5
        else:
            bmr = 10*weight + 6.25*height - 5*age - 161

        act_map = {
            "خامل (بدون رياضة)": (1.2,  0),
            "نشاط خفيف (1-3 أيام/أسبوع)": (1.375, 20),
            "نشاط متوسط (3-5 أيام/أسبوع)": (1.55, 35),
            "نشاط عالي (6-7 أيام/أسبوع)": (1.725, 50),
            "نشاط مكثف جداً": (1.9, 60),
        }
        factor, cardio = act_map[activity]
        tdee = bmr * factor

        goal_map = {
            "خسارة الوزن":       tdee - 500,
            "الحفاظ على الوزن":  tdee,
            "بناء العضلات":      tdee + 300,
            "تحسين الأداء":      tdee + 100,
        }
        cal_goal = goal_map[goal]

        st.session_state.bmr        = int(bmr)
        st.session_state.tdee       = int(tdee)
        st.session_state.cal_goal   = int(cal_goal)
        st.session_state.cardio_min = cardio
        st.session_state.calc_done  = True

    st.markdown('</div>', unsafe_allow_html=True)  # close glass-card

    # ── RESULTS ──
    if st.session_state.calc_done:
        bmr_v  = st.session_state.bmr
        tdee_v = st.session_state.tdee
        cal_v  = st.session_state.cal_goal
        crd_v  = st.session_state.cardio_min

        pct = min(int((cal_v / 3000) * 502), 502)
        ring_offset = 502 - pct

        st.markdown(f"""
        <div class="glass-card" style="margin-top:16px;">
          <div class="section-title">📈 نتائج تحليلك</div>
          <div class="calorie-ring-wrap">
            <div class="calorie-ring">
              <svg class="ring-svg" width="200" height="200" viewBox="0 0 200 200">
                <defs>
                  <linearGradient id="greenGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%"   stop-color="#A3FF12"/>
                    <stop offset="100%" stop-color="#6EE000"/>
                  </linearGradient>
                </defs>
                <circle class="ring-bg"   cx="100" cy="100" r="80"/>
                <circle class="ring-fill" cx="100" cy="100" r="80"
                  style="stroke-dashoffset:{ring_offset}"/>
              </svg>
              <div class="ring-center">
                <div class="ring-cal-number">{cal_v:,}</div>
                <div class="ring-cal-label">kcal / يوم</div>
              </div>
            </div>
          </div>

          <div class="stat-strip">
            <div class="stat-item">
              <div class="stat-icon">🔥</div>
              <div class="stat-value">{bmr_v:,}</div>
              <div class="stat-label">BMR</div>
            </div>
            <div class="stat-item">
              <div class="stat-icon">⚡</div>
              <div class="stat-value">{tdee_v:,}</div>
              <div class="stat-label">TDEE</div>
            </div>
            <div class="stat-item">
              <div class="stat-icon">🏃</div>
              <div class="stat-value">{crd_v}</div>
              <div class="stat-label">كارديو/دق</div>
            </div>
            <div class="stat-item">
              <div class="stat-icon">💪</div>
              <div class="stat-value">{int(cal_v*0.3/4)}</div>
              <div class="stat-label">بروتين/جم</div>
            </div>
          </div>

          <div class="neon-divider"></div>

          <div class="section-title" style="font-size:13px;">📊 توزيع العناصر الغذائية</div>
          <div style="margin-top:12px;">
            <div class="prog-bar-wrap">
              <div class="prog-label"><span>🥩 بروتين</span><span style="color:var(--accent)">{int(cal_v*0.3/4)}g</span></div>
              <div class="prog-track"><div class="prog-fill" style="width:30%"></div></div>
            </div>
            <div class="prog-bar-wrap">
              <div class="prog-label"><span>🍞 كارب</span><span style="color:var(--accent)">{int(cal_v*0.45/4)}g</span></div>
              <div class="prog-track"><div class="prog-fill" style="width:45%"></div></div>
            </div>
            <div class="prog-bar-wrap">
              <div class="prog-label"><span>🥑 دهون</span><span style="color:var(--accent)">{int(cal_v*0.25/9)}g</span></div>
              <div class="prog-track"><div class="prog-fill" style="width:25%"></div></div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # ── WATER + FITNESS DASHBOARD ──
    st.markdown("""
    <div class="glass-card" style="margin-top:16px;">
      <div class="section-title">💧 متابعة اليوم</div>
    """, unsafe_allow_html=True)

    water_cups = st.session_state.water_cups
    water_drops = ""
    for i in range(8):
        active = "active" if i < water_cups else ""
        water_drops += f'<span class="water-drop {active}">💧</span>'

    st.markdown(f"""
      <div style="margin:8px 0 4px;font-size:12px;color:var(--text-muted);">
        الماء اليومي — {water_cups}/8 أكواب
      </div>
      <div class="water-track">{water_drops}</div>
    """, unsafe_allow_html=True)

    wc1, wc2 = st.columns(2)
    with wc1:
        if st.button("+ كوب ماء 💧", key="add_water"):
            if st.session_state.water_cups < 8:
                st.session_state.water_cups += 1
                st.rerun()
    with wc2:
        if st.button("إعادة ضبط ↺", key="reset_water"):
            st.session_state.water_cups = 0
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

    # ── SMART TIPS ──
    st.markdown('<div class="glass-card" style="margin-top:16px;">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">💡 نصائح ذكية</div>', unsafe_allow_html=True)
    for emoji, tip in FITNESS_TIPS:
        st.markdown(f'<div class="tip-card"><span style="font-size:18px">{emoji}</span><span>{tip}</span></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# RIGHT COLUMN — AI FOOD SCANNER
# ══════════════════════════════════════════════════════════════════════════════
with col_right:

    st.markdown("""
    <div class="glass-card" style="margin-bottom:20px;">
      <div class="section-title">🤖 AI Food Scanner</div>
      <div class="section-subtitle">حلل طعامك بالذكاء الاصطناعي — دقة عالية جداً</div>
    </div>
    """, unsafe_allow_html=True)

    # ── API KEY ──
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title" style="font-size:13px;">🔑 مفتاح OpenAI API</div>', unsafe_allow_html=True)
    api_key = st.text_input("", placeholder="sk-...", type="password", label_visibility="collapsed")
    st.markdown('<div style="font-size:11px;color:var(--text-muted);margin-top:4px;">مفتاحك آمن ومشفر — لا يُحفظ</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── UPLOAD ──
    st.markdown('<div class="glass-card" style="margin-top:16px;">', unsafe_allow_html=True)
    st.markdown('<div class="section-title" style="font-size:13px;">📸 ارفع صورة الأكل</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader(
        "اسحب الصورة هنا أو اضغط للاختيار",
        type=["jpg","jpeg","png","webp"],
        label_visibility="visible"
    )
    st.markdown('</div>', unsafe_allow_html=True)

    if uploaded:
        img_bytes = uploaded.read()
        img = Image.open(io.BytesIO(img_bytes))

        st.markdown('<div class="glass-card" style="margin-top:16px;">', unsafe_allow_html=True)
        st.image(img, use_container_width=True)
        st.markdown(f"""
        <div style="font-size:11px;color:var(--accent);letter-spacing:2px;margin-top:8px;">
          ✓ تم رفع الصورة • {uploaded.name} •
          {img.width}×{img.height}px
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        scan_btn = st.button("🔬 تحليل AI الآن", key="scan_btn")

        if scan_btn:
            if not api_key:
                st.error("⚠️ أدخل مفتاح OpenAI API أولاً.")
            else:
                with st.spinner(""):
                    st.markdown("""
                    <div class="ai-spinner">
                      <div class="spinner-ring"></div>
                      <div class="spinner-text">AI ANALYZING FOOD...</div>
                    </div>
                    """, unsafe_allow_html=True)
                    try:
                        from openai import OpenAI
                        client = OpenAI(api_key=api_key)

                        b64 = base64.b64encode(img_bytes).decode()
                        ext = uploaded.name.split(".")[-1].lower()
                        mime = "image/jpeg" if ext in ["jpg","jpeg"] else f"image/{ext}"

                        response = client.chat.completions.create(
                            model="gpt-4o",
                            max_tokens=1000,
                            messages=[{
                                "role": "user",
                                "content": [
                                    {
                                        "type": "image_url",
                                        "image_url": {
                                            "url": f"data:{mime};base64,{b64}",
                                            "detail": "high"
                                        }
                                    },
                                    {
                                        "type": "text",
                                        "text": """أنت خبير تغذية وذكاء اصطناعي متخصص. حلل هذه الصورة وأعطني:
1. اسم الأكل (بالعربي والإنجليزي)
2. السعرات الحرارية (kcal) - رقم تقريبي دقيق
3. البروتين (g)
4. الكارب (g)
5. الدهون (g)
6. الألياف (g)
7. نصيحة صحية قصيرة (جملة أو جملتين بالعربي)
8. اقتراح كارديو لحرق هذه السعرات (بالعربي)

أجب بهذا الترتيب الثابت فقط بدون مقدمات:
FOOD: [الاسم بالعربي] | [Name in English]
CALORIES: [رقم]
PROTEIN: [رقم]
CARBS: [رقم]
FAT: [رقم]
FIBER: [رقم]
ADVICE: [النصيحة]
CARDIO: [الاقتراح]"""
                                    }
                                ]
                            }]
                        )
                        st.session_state.ai_result = response.choices[0].message.content
                    except Exception as e:
                        st.error(f"خطأ في الاتصال بـ OpenAI: {e}")

    # ── AI RESULTS ──
    if st.session_state.ai_result:
        raw = st.session_state.ai_result
        lines = {l.split(":")[0].strip(): ":".join(l.split(":")[1:]).strip()
                 for l in raw.split("\n") if ":" in l}

        food_name = lines.get("FOOD", "—")
        calories  = lines.get("CALORIES", "—")
        protein   = lines.get("PROTEIN", "—")
        carbs     = lines.get("CARBS", "—")
        fat       = lines.get("FAT", "—")
        fiber     = lines.get("FIBER", "—")
        advice    = lines.get("ADVICE", "")
        cardio    = lines.get("CARDIO", "")

        st.markdown(f"""
        <div class="glass-card" style="margin-top:16px;">
          <div class="section-title">✅ نتيجة التحليل</div>
          <div style="font-size:18px;font-weight:700;color:#fff;margin-bottom:4px;">{food_name}</div>
          <div class="neon-divider"></div>

          <div class="cal-result-card">
            <div class="cal-result-num">{calories}</div>
            <div class="cal-result-label">🔥 سعرات حرارية</div>
          </div>

          <div class="macro-row">
            <div class="macro-chip" style="animation-delay:0.1s">
              <span class="macro-emoji">💪</span>
              <div class="macro-val">{protein}g</div>
              <div class="macro-name">بروتين</div>
            </div>
            <div class="macro-chip" style="animation-delay:0.2s">
              <span class="macro-emoji">🍞</span>
              <div class="macro-val">{carbs}g</div>
              <div class="macro-name">كارب</div>
            </div>
            <div class="macro-chip" style="animation-delay:0.3s">
              <span class="macro-emoji">🥑</span>
              <div class="macro-val">{fat}g</div>
              <div class="macro-name">دهون</div>
            </div>
            <div class="macro-chip" style="animation-delay:0.4s">
              <span class="macro-emoji">🌿</span>
              <div class="macro-val">{fiber}g</div>
              <div class="macro-name">ألياف</div>
            </div>
          </div>

          <div class="neon-divider"></div>
          <div class="section-title" style="font-size:12px;margin-bottom:10px;">💬 توصيات الذكاء الاصطناعي</div>
          <div class="advice-box">
            <strong>🥗 نصيحة غذائية:</strong><br>{advice}
            <br><br>
            <strong>🏃 كارديو مقترح:</strong><br>{cardio}
          </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🔄 تحليل صورة جديدة", key="new_scan"):
            st.session_state.ai_result = None
            st.rerun()

    elif not uploaded:
        st.markdown("""
        <div class="glass-card" style="margin-top:16px;text-align:center;padding:40px;">
          <div style="font-size:56px;margin-bottom:16px;opacity:0.4;
            animation:orbFloat 3s ease-in-out infinite;">📸</div>
          <div style="font-size:15px;color:var(--text-muted);margin-bottom:8px;">
            لم تُرفع صورة بعد
          </div>
          <div style="font-size:12px;color:rgba(163,255,18,0.4);letter-spacing:1px;">
            ارفع صورة طعامك للحصول على تحليل فوري
          </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # close main padding div

# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="temo-footer">
  TEMO FIT PRO • AI POWERED FITNESS • 2026 • BUILT WITH ❤️ + ⚡
</div>
""", unsafe_allow_html=True)
