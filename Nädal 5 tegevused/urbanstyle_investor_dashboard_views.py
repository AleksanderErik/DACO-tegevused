import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import urllib.parse

# -----------------------------------------------------------------------------
# 1. LEHE HÄÄLESTUS & BRÄNDIVÄRVID (Ühe ekraani reegel)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="UrbanStyle CEO Investor Dashboard (Supabase Views)",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Brändi värvipalett (DACA nädal 5 disainijuhised)
COLOR_TEAL = "#009B8D"     # Aktsentvärv (kasv, peamised graafikud)
COLOR_NAVY = "#1A1A2E"     # Tume tekst ja kontrastid
COLOR_MUTED = "#8A8A8A"    # Hallid abijooned
COLOR_BG = "#F8F9FA"       # Kaartide taust

# CSS puhas disain ja 1-slaidiline tihe paigutus
st.markdown(f"""
    <style>
    .main .block-container {{
        padding-top: 1.2rem;
        padding-bottom: 1rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }}
    .kpi-card {{
        background-color: {COLOR_BG};
        border-radius: 8px;
        padding: 12px 16px;
        border-left: 4px solid {COLOR_TEAL};
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }}
    .kpi-title {{
        font-size: 11px;
        color: {COLOR_MUTED};
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 4px;
    }}
    .kpi-value {{
        font-size: 24px;
        color: {COLOR_NAVY};
        font-weight: 700;
    }}
    .kpi-sub {{
        font-size: 11px;
        color: {COLOR_TEAL};
        font-weight: 500;
    }}
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. SUPABASE OTSEÜHENDUS & PÄRINGUD VAADETEST (VIEWS)
# -----------------------------------------------------------------------------
st.sidebar.title("🔌 Supabase Ühendus")
st.sidebar.info("Sisesta oma Supabase andmebaasi parool Supabase SQL Editori vaadete pärimiseks.")

db_password = st.sidebar.text_input("Supabase DB Parool:", type="password")
project_ref = st.sidebar.text_input("Project Ref ID:", value="jbgoqgckwjvlxcrtxmuj")

@st.cache_data(ttl=300)
def load_data_from_supabase_views(password, proj_id):
    encoded_pw = urllib.parse.quote_plus(password)
    # Supabase Connection Pooler URI
    db_uri = f"postgresql://postgres.{proj_id}:{encoded_pw}@aws-0-eu-central-1.pooler.supabase.com:6543/postgres"
    engine = create_engine(db_uri)
    
    # 1. K1 Kuine käibe trendi vaade
    df_trend = pd.read_sql("SELECT * FROM v_ceo_kuine_kaive;", engine)
    
    # 2. K2 TOP toodete vaade
    df_products = pd.read_sql("SELECT * FROM v_kristi_top_tooted;", engine)
    
    # 3. K4 Turunduskanalite ROI vaade
    df_marketing = pd.read_sql("SELECT * FROM v_kristi_turundus_roi;", engine)
    
    # 4. K3 Müügiüksuste / kaupluste vaade
    try:
        df_stores = pd.read_sql("SELECT * FROM v_kristi_myygiuksused;", engine)
    except Exception:
        df_stores = None

    # 5. Kogu ettevõtte KPI-d
    try:
        df_kpi = pd.read_sql("SELECT * FROM v_kristi_kpi;", engine)
    except Exception:
        df_kpi = None

    return df_trend, df_products, df_marketing, df_stores, df_kpi

is_live = False

if db_password:
    try:
        df_trend, df_products, df_marketing, df_stores, df_kpi = load_data_from_supabase_views(db_password, project_ref)
        st.sidebar.success("✅ Supabase LIVE ühendus edukas!")
        is_live = True
    except Exception as e:
        st.sidebar.error(f"⚠️ Viga Supabase ühenduses: {e}")
        st.sidebar.warning("Kuvatakse kontrollandmed. Veendu, et vaated on Supabase'is loodud.")

if not is_live:
    st.sidebar.caption("💡 Olek: DEMO / Kontrollandmed")
    
    # Kontrollandmed juhuks kui parooli pole sisestatud
    df_trend = pd.DataFrame([
        {"kuu": "2023-01-01", "kuine_kaive": 79735.03}, {"kuu": "2023-02-01", "kuine_kaive": 80345.68},
        {"kuu": "2023-03-01", "kuine_kaive": 91499.55}, {"kuu": "2023-04-01", "kuine_kaive": 99914.07},
        {"kuu": "2023-05-01", "kuine_kaive": 95316.25}, {"kuu": "2023-06-01", "kuine_kaive": 125537.50},
        {"kuu": "2023-07-01", "kuine_kaive": 122685.53}, {"kuu": "2023-08-01", "kuine_kaive": 120330.64},
        {"kuu": "2023-09-01", "kuine_kaive": 96388.48}, {"kuu": "2023-10-01", "kuine_kaive": 94805.06},
        {"kuu": "2023-11-01", "kuine_kaive": 99096.52}, {"kuu": "2023-12-01", "kuine_kaive": 129104.59},
        {"kuu": "2024-01-01", "kuine_kaive": 85618.65}, {"kuu": "2024-02-01", "kuine_kaive": 90181.83},
        {"kuu": "2024-03-01", "kuine_kaive": 109559.98}, {"kuu": "2024-04-01", "kuine_kaive": 113838.38},
        {"kuu": "2024-05-01", "kuine_kaive": 116843.02}, {"kuu": "2024-06-01", "kuine_kaive": 144558.18},
        {"kuu": "2024-07-01", "kuine_kaive": 146800.80}, {"kuu": "2024-08-01", "kuine_kaive": 144870.17},
        {"kuu": "2024-09-01", "kuine_kaive": 109267.47}, {"kuu": "2024-10-01", "kuine_kaive": 127622.32},
        {"kuu": "2024-11-01", "kuine_kaive": 110573.94}, {"kuu": "2024-12-01", "kuine_kaive": 170623.28},
        {"kuu": "2025-01-01", "kuine_kaive": 99416.87}, {"kuu": "2025-02-01", "kuine_kaive": 95778.25}
    ])

    df_products = pd.DataFrame([
        {"toode": "Classic Leather Sneaker", "toote_kaive": 342500.0},
        {"toode": "Denim Jacket Urban", "toote_kaive": 298100.0},
        {"toode": "Minimalist Hoodie", "toote_kaive": 245000.0},
        {"toode": "Slim Fit Chinos", "toote_kaive": 210400.0},
        {"toode": "Casual Cotton T-Shirt", "toote_kaive": 185200.0},
        {"toode": "Waterproof Parka", "toote_kaive": 162800.0},
        {"toode": "Urban Backpack", "toote_kaive": 140100.0},
        {"toode": "Wool Blend Coat", "toote_kaive": 125600.0}
    ])

    df_marketing = pd.DataFrame([
        {"turunduskanal": "Google Organic", "kanali_kaive": 694478.51},
        {"turunduskanal": "Direct", "kanali_kaive": 417813.81},
        {"turunduskanal": "Facebook Ads", "kanali_kaive": 407863.80},
        {"turunduskanal": "Otsemüük", "kanali_kaive": 383127.19},
        {"turunduskanal": "Instagram", "kanali_kaive": 322305.24},
        {"turunduskanal": "Email", "kanali_kaive": 286340.16},
        {"turunduskanal": "Google Ads", "kanali_kaive": 222658.58},
        {"turunduskanal": "TikTok", "kanali_kaive": 144266.04}
    ])

# -----------------------------------------------------------------------------
# 3. Z-MUSTRI ÜLEOSA: PÄIS & 4 KPI-KAARTI (Ülal vasakult paremale)
# -----------------------------------------------------------------------------
status_badge = "🟢 LIVE SUPABASE" if is_live else "🟠 DEMO MOOD"
st.markdown(f"<h2 style='color: {COLOR_NAVY}; margin-bottom: 0px;'>UrbanStyle.ltd — CEO Investor Dashboard <span style='font-size: 14px; color: {COLOR_TEAL};'>({status_badge})</span></h2>", unsafe_allow_html=True)
st.markdown(f"<p style='color: {COLOR_MUTED}; font-size: 13px; margin-bottom: 12px;'>Kristi Tammel (CEO) & Anna Mets (CMO) | Andmed Supabase SQL vaadetest (v_ceo_kuine_kaive, v_kristi_top_tooted, v_kristi_turundus_roi)</p>", unsafe_allow_html=True)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Kogumüügitulu</div>
            <div class="kpi-value">2,91M €</div>
            <div class="kpi-sub">10 118 tehingut (100% täpsus)</div>
        </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Klientide Arv</div>
            <div class="kpi-value">2 551</div>
            <div class="kpi-sub">AOV: 288,60 € / tehing</div>
        </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Aastane Kasv (YoY)</div>
            <div class="kpi-value">+32,2%</div>
            <div class="kpi-sub">Detsembri tipp: 170,6k €</div>
        </div>
    """, unsafe_allow_html=True)

with kpi4:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">E-poe Osakaal</div>
            <div class="kpi-value">86,8%</div>
            <div class="kpi-sub">2,53M € veebikanalitest</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 4. Z-MUSTRI KESKOSA: HERO CHART (K1: v_ceo_kuine_kaive)
# -----------------------------------------------------------------------------
# Kohanda tulbanimesid vastavalt vaatele
col_kuu = [c for c in df_trend.columns if 'kuu' in c.lower()][0]
col_kaive = [c for c in df_trend.columns if 'kaive' in c.lower() or 'total' in c.lower()][0]

df_trend_plot = df_trend.copy()
df_trend_plot["kaive_k"] = df_trend_plot[col_kaive] / 1000.0 if df_trend_plot[col_kaive].max() > 1000 else df_trend_plot[col_kaive]

fig_trend = px.line(
    df_trend_plot, x=col_kuu, y="kaive_k",
    labels={col_kuu: "Kuu", "kaive_k": "Käive (k€)"}
)
fig_trend.update_traces(
    line_color=COLOR_TEAL, 
    line_width=3, 
    mode="lines+markers",
    marker=dict(size=6, color=COLOR_NAVY)
)
fig_trend.update_layout(
    title=dict(text="<b>1. KAS ME KASVAME?</b> — Igakuine Müügitulu Trend (Vaade: <code>v_ceo_kuine_kaive</code>)", font=dict(size=13, color=COLOR_NAVY)),
    height=230,
    margin=dict(l=20, r=20, t=35, b=20),
    plot_bgcolor="white",
    hovermode="x unified"
)
fig_trend.update_yaxes(showgrid=True, gridcolor="#E6E6E6", ticksuffix="k €")
fig_trend.update_xaxes(showgrid=False, tickangle=-45)

st.plotly_chart(fig_trend, use_container_width=True)

# -----------------------------------------------------------------------------
# 5. Z-MUSTRI ALLOSA: 2 VÕRDLEVAT DIAGRAMMI (K2 & K4 vaated)
# -----------------------------------------------------------------------------
col_left, col_right = st.columns(2)

# --- VASAKU POOLE DIAGRAMM (K2: v_kristi_top_tooted) ---
with col_left:
    col_prod_name = [c for c in df_products.columns if 'toode' in c.lower() or 'product' in c.lower() or 'name' in c.lower()][0]
    col_prod_val = [c for c in df_products.columns if 'kaive' in c.lower() or 'val' in c.lower() or 'total' in c.lower()][0]
    
    df_prod_plot = df_products.head(8).copy()
    df_prod_plot["kaive_k"] = df_prod_plot[col_prod_val] / 1000.0 if df_prod_plot[col_prod_val].max() > 1000 else df_prod_plot[col_prod_val]
    df_prod_plot = df_prod_plot.sort_values("kaive_k", ascending=True)

    fig_prod = px.bar(
        df_prod_plot, y=col_prod_name, x="kaive_k", orientation="h",
        text_auto=".1f", labels={col_prod_name: "", "kaive_k": "Käive (k€)"}
    )
    fig_prod.update_traces(marker_color=COLOR_NAVY, textposition="outside")
    fig_prod.update_layout(
        title=dict(text="<b>2. MIS TOOTED MÜÜVAD?</b> (Vaade: <code>v_kristi_top_tooted</code>)", font=dict(size=12, color=COLOR_NAVY)),
        height=250,
        margin=dict(l=10, r=20, t=35, b=10),
        plot_bgcolor="white"
    )
    fig_prod.update_xaxes(showgrid=True, gridcolor="#E6E6E6", ticksuffix="k €")
    st.plotly_chart(fig_prod, use_container_width=True)

# --- PAREMA POOLE DIAGRAMM (K4: v_kristi_turundus_roi) ---
with col_right:
    col_mkt_name = [c for c in df_marketing.columns if 'kanal' in c.lower() or 'source' in c.lower()][0]
    col_mkt_val = [c for c in df_marketing.columns if 'kaive' in c.lower() or 'total' in c.lower()][0]
    
    df_mkt_plot = df_marketing.head(8).copy()
    df_mkt_plot["kaive_k"] = df_mkt_plot[col_mkt_val] / 1000.0 if df_mkt_plot[col_mkt_val].max() > 1000 else df_mkt_plot[col_mkt_val]
    df_mkt_plot = df_mkt_plot.sort_values("kaive_k", ascending=True)

    # Aktsentvärvid: Google Organic & TikTok Teal aktsendiga
    colors = [COLOR_TEAL if any(k in str(val) for k in ["Google", "TikTok"]) else "#A0AAB2" for val in df_mkt_plot[col_mkt_name]]

    fig_chan = px.bar(
        df_mkt_plot, y=col_mkt_name, x="kaive_k", orientation="h",
        text_auto=".1f", labels={col_mkt_name: "", "kaive_k": "Käive (k€)"}
    )
    fig_chan.update_traces(marker_color=colors, textposition="outside")
    fig_chan.update_layout(
        title=dict(text="<b>4. KAS MARKETING TÖÖTAB?</b> (Vaade: <code>v_kristi_turundus_roi</code>)", font=dict(size=12, color=COLOR_NAVY)),
        height=250,
        margin=dict(l=10, r=20, t=35, b=10),
        plot_bgcolor="white"
    )
    fig_chan.update_xaxes(showgrid=True, gridcolor="#E6E6E6", ticksuffix="k €")
    st.plotly_chart(fig_chan, use_container_width=True)
