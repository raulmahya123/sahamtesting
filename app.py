import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# ══════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="BANDAR RADAR | IDX",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ══════════════════════════════════════════════════════════════
#  DAFTAR LENGKAP SAHAM IDX
# ══════════════════════════════════════════════════════════════
SAHAM_IDX = {
    "BBCA": "Bank Central Asia",
    "BBRI": "Bank Rakyat Indonesia",
    "BMRI": "Bank Mandiri",
    "BBNI": "Bank Negara Indonesia",
    "BRIS": "Bank Syariah Indonesia",
    "BBTN": "Bank Tabungan Negara",
    "BDMN": "Bank Danamon",
    "BNGA": "Bank CIMB Niaga",
    "PNBN": "Bank Panin",
    "MEGA": "Bank Mega",
    "NISP": "Bank OCBC NISP",
    "BJTM": "Bank Jatim",
    "BJBR": "Bank BJB",
    "BTPS": "Bank BTPN Syariah",
    "TLKM": "Telkom Indonesia",
    "EXCL": "XL Axiata",
    "ISAT": "Indosat Ooredoo",
    "FREN": "Smartfren Telecom",
    "GOTO": "GoTo Gojek Tokopedia",
    "BUKA": "Bukalapak",
    "EMTK": "Elang Mahkota Teknologi",
    "MNCN": "Media Nusantara Citra",
    "ADRO": "Adaro Energy",
    "PTBA": "Bukit Asam",
    "HRUM": "Harum Energy",
    "ITMG": "Indo Tambangraya Megah",
    "DEWA": "Darma Henwa",
    "BUMI": "Bumi Resources",
    "INDY": "Indika Energy",
    "MEDC": "Medco Energi",
    "PGAS": "Perusahaan Gas Negara",
    "AKRA": "AKR Corporindo",
    "ELSA": "Elnusa",
    "ANTM": "Aneka Tambang",
    "INCO": "Vale Indonesia",
    "MDKA": "Merdeka Copper Gold",
    "TINS": "Timah",
    "ASII": "Astra International",
    "UNTR": "United Tractors",
    "AUTO": "Astra Otoparts",
    "GJTL": "Gajah Tunggal",
    "SMSM": "Selamat Sempurna",
    "BRPT": "Barito Pacific",
    "TPIA": "Chandra Asri Petrochemical",
    "SMGR": "Semen Indonesia",
    "INTP": "Indocement",
    "WTON": "Wijaya Karya Beton",
    "UNVR": "Unilever Indonesia",
    "ICBP": "Indofood CBP",
    "INDF": "Indofood",
    "KLBF": "Kalbe Farma",
    "SIDO": "Industri Jamu Sido Muncul",
    "MYOR": "Mayora Indah",
    "CPIN": "Charoen Pokphand",
    "JPFA": "Japfa Comfeed",
    "HMSP": "HM Sampoerna",
    "GGRM": "Gudang Garam",
    "WIIM": "Wismilak Inti Makmur",
    "BSDE": "Bumi Serpong Damai",
    "CTRA": "Ciputra Development",
    "PWON": "Pakuwon Jati",
    "LPKR": "Lippo Karawaci",
    "SMRA": "Summarecon Agung",
    "DMAS": "Puradelta Lestari",
    "WSKT": "Waskita Karya",
    "WIKA": "Wijaya Karya",
    "PTPP": "PP (Pembangunan Perumahan)",
    "ADHI": "Adhi Karya",
    "ACES": "Ace Hardware Indonesia",
    "MAPI": "Mitra Adi Perkasa",
    "RALS": "Ramayana Lestari",
    "LPPF": "Matahari Department Store",
    "AMRT": "Sumber Alfaria Trijaya",
    "KAEF": "Kimia Farma",
    "DVLA": "Darya-Varia Laboratoria",
    "KLBF": "Kalbe Farma",
    "MIKA": "Mitra Keluarga Karyasehat",
    "HEAL": "Medikaloka Hermina",
    "ADMF": "Adira Dinamika Multi Finance",
    "BFIN": "BFI Finance",
    "AALI": "Astra Agro Lestari",
    "LSIP": "PP London Sumatra",
    "SSMS": "Sawit Sumbermas Sarana",
    "SIMP": "Salim Ivomas Pratama",
    "GIAA": "Garuda Indonesia",
    "BIRD": "Blue Bird",
    "SMDR": "Samudera Indonesia",
    "SCMA": "Surya Citra Media",
    "LINK": "Link Net",
}

# ══════════════════════════════════════════════════════════════
#  CSS
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Space+Mono&display=swap');

* { box-sizing: border-box; }
html, body, [class*="css"] {
  font-family: 'Space Grotesk', sans-serif !important;
  background: #06111F !important;
  color: #E8F4FD !important;
}
.main .block-container { padding: 0 2rem 2rem 2rem !important; max-width: 100% !important; }

/* NAVBAR */
.navbar {
  display: flex; align-items: center; justify-content: space-between;
  background: linear-gradient(90deg, #071828 0%, #0D2440 50%, #071828 100%);
  border-bottom: 1px solid rgba(56,139,253,0.3);
  padding: 0 32px; height: 56px; margin-bottom: 20px;
}
.nb-brand { display:flex; align-items:center; gap:12px; }
.nb-title { font-size:1.1rem; font-weight:700; color:#E8F4FD; }
.nb-sub   { font-size:0.65rem; color:#5B8AB0; letter-spacing:2px; }
.nb-live  { display:flex; align-items:center; gap:6px; font-size:0.72rem; color:#5B8AB0; }
.dot-live { width:7px; height:7px; border-radius:50%; background:#2EA043; animation:blink 1.4s infinite; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.3} }

/* SUMMARY CARDS */
.sum-cards { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; margin-bottom:16px; }
.sum-card  { background:#0D2440; border:1px solid rgba(56,139,253,0.15); border-radius:10px; padding:14px 16px; text-align:center; }
.sum-lbl   { font-size:0.65rem; color:#5B8AB0; letter-spacing:1.5px; text-transform:uppercase; margin-bottom:4px; }
.sum-val   { font-size:1.5rem; font-weight:700; font-family:'Space Mono'; }
.sum-sub   { font-size:0.68rem; color:#5B8AB0; margin-top:2px; }
.c-green { color:#3DD68C; } .c-red { color:#FF7B72; }
.c-gold  { color:#D4A017; } .c-sky  { color:#58A6FF; }

/* TABLE */
.bt { width:100%; border-collapse:separate; border-spacing:0; font-size:0.81rem; }
.bt thead th {
  background:#0D2440; color:#5B8AB0; font-weight:600;
  padding:10px 12px; text-align:left;
  border-bottom:2px solid rgba(56,139,253,0.25);
  font-size:0.68rem; letter-spacing:1px; text-transform:uppercase;
  white-space:nowrap;
}
.bt tbody tr { border-bottom:1px solid rgba(56,139,253,0.06); }
.bt tbody tr:hover { filter:brightness(1.15); }
.bt td { padding:8px 12px; vertical-align:middle; white-space:nowrap; }

.td-code { font-weight:700; color:#58A6FF; font-family:'Space Mono'; font-size:0.84rem; }
.td-name { color:#8BB8D8; font-size:0.76rem; max-width:150px; overflow:hidden; text-overflow:ellipsis; }
.td-price{ font-family:'Space Mono'; color:#E8F4FD; }
.td-up   { color:#2EA043; font-weight:600; font-family:'Space Mono'; }
.td-dn   { color:#F85149; font-weight:600; font-family:'Space Mono'; }
.td-vol  { color:#D4A017; font-family:'Space Mono'; font-size:0.76rem; }
.td-cmfp { color:#2EA043; font-family:'Space Mono'; }
.td-cmfn { color:#F85149; font-family:'Space Mono'; }
.td-cmf0 { color:#5B8AB0; font-family:'Space Mono'; }

/* STATUS BADGES */
.b-ak-k { display:inline-block; background:rgba(46,160,67,0.2); color:#3DD68C; border-radius:5px; padding:3px 9px; font-weight:700; font-size:0.72rem; border:1px solid rgba(46,160,67,0.4); }
.b-ak   { display:inline-block; background:rgba(46,160,67,0.1); color:#2EA043; border-radius:5px; padding:3px 9px; font-weight:700; font-size:0.72rem; border:1px solid rgba(46,160,67,0.25); }
.b-di-k { display:inline-block; background:rgba(248,81,73,0.2); color:#FF7B72; border-radius:5px; padding:3px 9px; font-weight:700; font-size:0.72rem; border:1px solid rgba(248,81,73,0.4); }
.b-di   { display:inline-block; background:rgba(248,81,73,0.1); color:#F85149; border-radius:5px; padding:3px 9px; font-weight:700; font-size:0.72rem; border:1px solid rgba(248,81,73,0.25); }
.b-ne   { display:inline-block; background:rgba(212,160,23,0.1); color:#D4A017; border-radius:5px; padding:3px 9px; font-weight:700; font-size:0.72rem; border:1px solid rgba(212,160,23,0.25); }

/* Streamlit button */
div[data-testid="stButton"] button {
  background: linear-gradient(90deg,#1158C7,#2D7DD2) !important;
  color: white !important; border: none !important;
  font-weight: 700 !important; border-radius: 8px !important;
}
.stSelectbox>div>div { background:#0D2440 !important; border-color:rgba(56,139,253,0.3) !important; color:#E8F4FD !important; }
.stDateInput>div>div>input { background:#0D2440 !important; color:#E8F4FD !important; }
label[data-testid] { color:#5B8AB0 !important; font-size:0.76rem !important; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  NAVBAR
# ══════════════════════════════════════════════════════════════
now_str = datetime.now().strftime("%d %b %Y  %H:%M WIB")
st.markdown(f"""
<div class='navbar'>
  <div class='nb-brand'>
    <span style='font-size:1.6rem'>🎯</span>
    <div>
      <div class='nb-title'>BANDAR RADAR</div>
      <div class='nb-sub'>BURSA EFEK INDONESIA · ALL STOCKS</div>
    </div>
  </div>
  <div class='nb-live'>
    <div class='dot-live'></div>
    {now_str}
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  FILTER BAR
# ══════════════════════════════════════════════════════════════
c1, c2, c3, c4, c5 = st.columns([1.4, 1.2, 1.5, 1.5, 0.9])

with c1:
    sel_date = st.date_input(
        "📅 Tanggal Analisis",
        value=(datetime.today() - timedelta(days=1)).date(),
        max_value=datetime.today().date(),
        min_value=(datetime.today() - timedelta(days=365)).date(),
    )
with c2:
    lb = st.selectbox("🔭 Lookback Data", ["7 Hari","14 Hari","21 Hari","30 Hari"], index=2)
    lb_days = int(lb.split()[0])
with c3:
    filter_st = st.selectbox("🔍 Filter", ["Semua","Akumulasi Saja","Distribusi Saja","Netral Saja"])
with c4:
    sort_by = st.selectbox("↕️ Urutkan", ["Score Terkuat","% Perubahan","Volume Ratio","CMF"])
with c5:
    st.markdown("<div style='height:27px'></div>", unsafe_allow_html=True)
    run = st.button("🚀 Analisis", use_container_width=True, type="primary")

# ══════════════════════════════════════════════════════════════
#  CORE FUNCTIONS
# ══════════════════════════════════════════════════════════════
@st.cache_data(ttl=300, show_spinner=False)
def fetch(ticker, start, end):
    try:
        df = yf.download(ticker, start=start, end=end, progress=False, auto_adjust=True)
        if df.empty or len(df) < 5:
            return pd.DataFrame()
        df.columns = [c[0] if isinstance(c, tuple) else c for c in df.columns]
        return df[['Open','High','Low','Close','Volume']].dropna()
    except:
        return pd.DataFrame()


def analyze(df):
    if df.empty or len(df) < 5:
        return None
    n = min(20, len(df))
    # CMF
    hl  = (df['High'] - df['Low']).replace(0, np.nan)
    mfm = ((df['Close'] - df['Low']) - (df['High'] - df['Close'])) / hl
    mfv = mfm.fillna(0) * df['Volume']
    cmf = float(mfv.rolling(n).sum().iloc[-1] / df['Volume'].rolling(n).sum().iloc[-1])
    # OBV delta
    obv, arr = 0, []
    for i in range(len(df)):
        if i == 0: arr.append(0); continue
        if df['Close'].iloc[i] > df['Close'].iloc[i-1]:   obv += df['Volume'].iloc[i]
        elif df['Close'].iloc[i] < df['Close'].iloc[i-1]: obv -= df['Volume'].iloc[i]
        arr.append(obv)
    obv_d = arr[-1] - arr[max(0, len(arr)-6)]
    # Volume ratio
    vm    = float(df['Volume'].rolling(n).mean().iloc[-1])
    vol_r = float(df['Volume'].iloc[-1] / vm) if vm > 0 else 1.0
    # RSI
    d   = df['Close'].diff()
    g   = d.clip(lower=0).rolling(min(14,len(df))).mean()
    l   = (-d.clip(upper=0)).rolling(min(14,len(df))).mean()
    rsi = float((100 - 100/(1 + g/l.replace(0,np.nan))).iloc[-1])
    # Price
    c0  = float(df['Close'].iloc[-1])
    c1  = float(df['Close'].iloc[-2]) if len(df)>1 else c0
    chg = (c0 - c1) / c1 * 100
    # VWAP
    tp   = (df['High'] + df['Low'] + df['Close']) / 3
    vwap = float((tp * df['Volume']).cumsum().iloc[-1] / df['Volume'].cumsum().iloc[-1])
    # Score
    s  = 0.0
    s += 3 if cmf > 0.15 else (1.5 if cmf > 0.05 else (-1.5 if cmf < -0.05 else (-3 if cmf < -0.15 else 0)))
    s += 1 if (obv_d > 0 and chg >= 0) else (-1 if (obv_d < 0 and chg <= 0) else 0)
    s += 2 if (vol_r > 2 and chg > 0)  else (-2 if (vol_r > 2 and chg < 0)  else 0)
    s += 0.5 if c0 > vwap else -0.5
    s += 1 if (rsi < 40 and vol_r > 1.2) else (-1 if rsi > 70 else 0)

    if s >= 3:     st_ = "AKUMULASI KUAT"
    elif s >= 1:   st_ = "AKUMULASI"
    elif s <= -3:  st_ = "DISTRIBUSI KUAT"
    elif s <= -1:  st_ = "DISTRIBUSI"
    else:          st_ = "NETRAL"

    return dict(close=c0, chg=chg, vol_r=vol_r, cmf=cmf, rsi=rsi, score=s, status=st_, vwap=vwap)


def badge(st_):
    m = {
        "AKUMULASI KUAT":  ("<span class='b-ak-k'>▲▲ AKUMULASI KUAT</span>",  "rgba(46,160,67,0.08)"),
        "AKUMULASI":       ("<span class='b-ak'>▲ Akumulasi</span>",           "rgba(46,160,67,0.04)"),
        "DISTRIBUSI KUAT": ("<span class='b-di-k'>▼▼ DISTRIBUSI KUAT</span>",  "rgba(248,81,73,0.08)"),
        "DISTRIBUSI":      ("<span class='b-di'>▼ Distribusi</span>",          "rgba(248,81,73,0.04)"),
        "NETRAL":          ("<span class='b-ne'>— Netral</span>",              ""),
    }
    return m.get(st_, m["NETRAL"])

# ══════════════════════════════════════════════════════════════
#  FETCH ALL STOCKS
# ══════════════════════════════════════════════════════════════
need_refresh = run or ('results' not in st.session_state) or \
               (st.session_state.get('cached_date') != str(sel_date))

if need_refresh:
    results = {}
    s_date = sel_date - timedelta(days=lb_days + 15)
    e_date = sel_date + timedelta(days=1)
    pb = st.progress(0, text="Memuat data semua saham IDX...")
    tickers = list(SAHAM_IDX.keys())
    for i, kode in enumerate(tickers):
        raw = fetch(kode + ".JK", str(s_date), str(e_date))
        if not raw.empty:
            filtered = raw[raw.index.date <= sel_date]
            if not filtered.empty:
                r = analyze(filtered)
                if r:
                    r['kode'] = kode
                    r['nama'] = SAHAM_IDX[kode]
                    results[kode] = r
        pb.progress((i+1)/len(tickers), text=f"Memuat {kode}... ({i+1}/{len(tickers)})")
    pb.empty()
    st.session_state['results']     = results
    st.session_state['cached_date'] = str(sel_date)
else:
    results = st.session_state['results']

# ══════════════════════════════════════════════════════════════
#  SUMMARY
# ══════════════════════════════════════════════════════════════
if not results:
    st.warning("Tidak ada data. Coba tanggal lain atau klik Analisis.")
    st.stop()

all_r  = list(results.values())
n_tot  = len(all_r)
n_ak   = sum(1 for r in all_r if "AKUMULASI" in r['status'])
n_ak_k = sum(1 for r in all_r if r['status'] == "AKUMULASI KUAT")
n_di   = sum(1 for r in all_r if "DISTRIBUSI" in r['status'])
n_di_k = sum(1 for r in all_r if r['status'] == "DISTRIBUSI KUAT")
n_ne   = n_tot - n_ak - n_di
avg_cf = float(np.mean([r['cmf'] for r in all_r]))
bias_l = "BULL 🐂" if avg_cf > 0.02 else ("BEAR 🐻" if avg_cf < -0.02 else "SIDEWAYS ↔")
bias_c = "c-green" if avg_cf > 0.02 else ("c-red" if avg_cf < -0.02 else "c-gold")

st.markdown(f"""
<div class='sum-cards'>
  <div class='sum-card'><div class='sum-lbl'>Total Saham</div><div class='sum-val c-sky'>{n_tot}</div><div class='sum-sub'>dianalisis</div></div>
  <div class='sum-card'><div class='sum-lbl'>Akumulasi</div><div class='sum-val c-green'>{n_ak}</div><div class='sum-sub'>Kuat: {n_ak_k}</div></div>
  <div class='sum-card'><div class='sum-lbl'>Distribusi</div><div class='sum-val c-red'>{n_di}</div><div class='sum-sub'>Kuat: {n_di_k}</div></div>
  <div class='sum-card'><div class='sum-lbl'>Netral</div><div class='sum-val c-gold'>{n_ne}</div><div class='sum-sub'>tanpa sinyal</div></div>
  <div class='sum-card'><div class='sum-lbl'>Market Bias</div><div class='sum-val {bias_c}' style='font-size:1rem;'>{bias_l}</div><div class='sum-sub'>CMF avg {avg_cf:+.4f}</div></div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  FILTER + SORT
# ══════════════════════════════════════════════════════════════
show = all_r.copy()
if filter_st == "Akumulasi Saja":  show = [r for r in show if "AKUMULASI"  in r['status']]
elif filter_st == "Distribusi Saja": show = [r for r in show if "DISTRIBUSI" in r['status']]
elif filter_st == "Netral Saja":   show = [r for r in show if r['status'] == "NETRAL"]

sk = {"Score Terkuat": lambda x: abs(x['score']),
      "% Perubahan":   lambda x: abs(x['chg']),
      "Volume Ratio":  lambda x: x['vol_r'],
      "CMF":           lambda x: abs(x['cmf'])}[sort_by]
show.sort(key=sk, reverse=True)

# ══════════════════════════════════════════════════════════════
#  TABEL UTAMA
# ══════════════════════════════════════════════════════════════
tgl_label = sel_date.strftime("%d %B %Y")
st.markdown(f"""
<div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;'>
  <span style='font-size:0.88rem;font-weight:700;color:#58A6FF;'>
    📋 SINYAL BANDAR — {tgl_label}
    <span style='color:#5B8AB0;font-size:0.75rem;font-weight:400;'>&nbsp;({len(show)} saham)</span>
  </span>
  <span style='font-size:0.7rem;color:#5B8AB0;'>
    <span style='color:#3DD68C'>■</span> Akumulasi &nbsp;
    <span style='color:#FF7B72'>■</span> Distribusi &nbsp;
    <span style='color:#D4A017'>■</span> Netral
  </span>
</div>
""", unsafe_allow_html=True)

rows = []
for r in show:
    bdg, bg = badge(r['status'])
    chg_c  = "td-up" if r['chg'] >= 0 else "td-dn"
    chg_s  = "▲" if r['chg'] >= 0 else "▼"
    cmf_c  = "td-cmfp" if r['cmf'] > 0.05 else ("td-cmfn" if r['cmf'] < -0.05 else "td-cmf0")
    rsi_c  = "#F85149" if r['rsi'] > 72 else ("#3DD68C" if r['rsi'] < 32 else "#8BB8D8")
    v_note = " 🚀" if r['vol_r'] > 2.5 else (" 📈" if r['vol_r'] > 1.5 else "")
    r_note = " 🔥" if r['rsi'] < 30 else (" ⚠️" if r['rsi'] > 75 else "")
    rows.append(f"""
    <tr style='background:{bg}'>
      <td class='td-code'>{r['kode']}</td>
      <td class='td-name'>{r['nama']}</td>
      <td class='td-price'>Rp {r['close']:,.0f}</td>
      <td class='{chg_c}'>{chg_s}{abs(r['chg']):.2f}%</td>
      <td class='td-vol'>{r['vol_r']:.2f}×{v_note}</td>
      <td class='{cmf_c}'>{r['cmf']:+.3f}</td>
      <td style='font-family:Space Mono;color:{rsi_c};'>{r['rsi']:.1f}{r_note}</td>
      <td style='font-family:Space Mono;color:#8BB8D8;font-size:0.75rem;'>{r['score']:+.1f}</td>
      <td>{bdg}</td>
    </tr>""")

st.markdown(f"""
<div style='overflow-x:auto;overflow-y:auto;max-height:600px;
            border:1px solid rgba(56,139,253,0.15);border-radius:10px;'>
  <table class='bt'>
    <thead>
      <tr>
        <th>Kode</th><th>Nama Saham</th><th>Harga</th>
        <th>% Chg</th><th>Vol Ratio</th><th>CMF</th>
        <th>RSI</th><th>Score</th><th>Status Bandar</th>
      </tr>
    </thead>
    <tbody>{''.join(rows)}</tbody>
  </table>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style='margin-top:12px;padding:12px 18px;background:#0A1C30;
            border:1px solid rgba(56,139,253,0.1);border-radius:8px;
            font-size:0.72rem;color:#5B8AB0;line-height:2;'>
  <b style='color:#58A6FF'>📖 Panduan Baca:</b> &nbsp;
  <span style='color:#3DD68C'>▲▲ AKUMULASI KUAT</span> = CMF tinggi + OBV naik + Volume meledak → bandar kumpulin saham &nbsp;|&nbsp;
  <span style='color:#FF7B72'>▼▼ DISTRIBUSI KUAT</span> = bandar buang barang, hati-hati &nbsp;|&nbsp;
  <b>Vol 🚀</b> = volume > 2.5× normal &nbsp;|&nbsp; <b>RSI 🔥</b> = oversold &nbsp;|&nbsp; <b>RSI ⚠️</b> = overbought &nbsp;|&nbsp;
  <b>Score</b> = gabungan semua sinyal (makin besar = makin kuat akumulasi)<br>
  <span style='color:#F85149;'>⚠️ Disclaimer: Bukan rekomendasi beli/jual. Selalu DYOR & pakai manajemen risiko!</span>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  DETAIL CHART
# ══════════════════════════════════════════════════════════════
st.markdown("<br>", unsafe_allow_html=True)
with st.expander("📈 Detail Chart — Pilih Saham", expanded=False):
    sel_k = st.selectbox("Saham", list(SAHAM_IDX.keys()))
    s2 = sel_date - timedelta(days=60)
    e2 = sel_date + timedelta(days=1)
    dc = fetch(sel_k + ".JK", str(s2), str(e2))

    if not dc.empty and len(dc) >= 5:
        n2 = min(20, len(dc))
        dc = dc.copy()
        hl = (dc['High'] - dc['Low']).replace(0, np.nan)
        mfm = ((dc['Close']-dc['Low'])-(dc['High']-dc['Close'])) / hl
        mfv = mfm.fillna(0) * dc['Volume']
        dc['CMF']    = mfv.rolling(n2).sum() / dc['Volume'].rolling(n2).sum()
        dc['Vol_MA'] = dc['Volume'].rolling(n2).mean()
        dc['MA20']   = dc['Close'].rolling(20).mean()
        dc['MA50']   = dc['Close'].rolling(50).mean()

        fig = make_subplots(rows=3, cols=1, shared_xaxes=True,
                            row_heights=[0.55,0.22,0.23], vertical_spacing=0.04)
        fig.add_trace(go.Candlestick(
            x=dc.index, open=dc['Open'], high=dc['High'],
            low=dc['Low'], close=dc['Close'],
            increasing_line_color='#2EA043', decreasing_line_color='#F85149',
            increasing_fillcolor='rgba(46,160,67,0.75)',
            decreasing_fillcolor='rgba(248,81,73,0.75)',
            showlegend=False), row=1, col=1)
        fig.add_trace(go.Scatter(x=dc.index,y=dc['MA20'],line=dict(color='#58A6FF',width=1.4),name='MA20'), row=1,col=1)
        fig.add_trace(go.Scatter(x=dc.index,y=dc['MA50'],line=dict(color='#D4A017',width=1.4),name='MA50'), row=1,col=1)

        vc = ['#2EA043' if c>=o else '#F85149' for c,o in zip(dc['Close'],dc['Open'])]
        fig.add_trace(go.Bar(x=dc.index,y=dc['Volume'],marker_color=vc,showlegend=False,opacity=0.8), row=2,col=1)
        fig.add_trace(go.Scatter(x=dc.index,y=dc['Vol_MA'],line=dict(color='#D4A017',width=1),showlegend=False), row=2,col=1)

        cc = ['#2EA043' if v>=0 else '#F85149' for v in dc['CMF'].fillna(0)]
        fig.add_trace(go.Bar(x=dc.index,y=dc['CMF'],marker_color=cc,showlegend=False,opacity=0.85), row=3,col=1)
        fig.add_hline(y=0.05,  line_dash='dot', line_color='rgba(46,160,67,0.5)',  row=3, col=1)
        fig.add_hline(y=-0.05, line_dash='dot', line_color='rgba(248,81,73,0.5)',  row=3, col=1)
        fig.add_hline(y=0,     line_dash='dot', line_color='rgba(255,255,255,0.2)',row=3, col=1)

        fig.update_layout(
            height=560, plot_bgcolor='#06111F', paper_bgcolor='#06111F',
            font=dict(color='#8BB8D8', family='Space Grotesk'),
            xaxis_rangeslider_visible=False,
            title=dict(text=f"{sel_k} — {SAHAM_IDX[sel_k]}", font=dict(color='#E8F4FD',size=14)),
            legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(size=11)),
            margin=dict(l=0,r=0,t=40,b=0),
        )
        for i in range(1,4):
            fig.update_xaxes(gridcolor='rgba(56,139,253,0.07)', row=i, col=1)
            fig.update_yaxes(gridcolor='rgba(56,139,253,0.07)', row=i, col=1)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Data tidak tersedia untuk saham ini.")

st.markdown("""
<div style='text-align:center;color:#2A4A68;font-size:0.7rem;
            padding:16px 0 4px 0;border-top:1px solid rgba(56,139,253,0.08);margin-top:16px;'>
  🎯 BANDAR RADAR · Data: Yahoo Finance · Cache 5 menit ·
  <span style='color:#7A2020'>⚠️ Bukan rekomendasi investasi. DYOR!</span>
</div>
""", unsafe_allow_html=True)