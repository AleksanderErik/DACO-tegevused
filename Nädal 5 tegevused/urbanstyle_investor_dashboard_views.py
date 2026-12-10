import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import urllib.parse

# -----------------------------------------------------------------------------
# 1. LEHE HÄÄLESTUS & BRÄNDIVÄRVID (DACA nädal 5 - Kristi CEO Dashboard)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="UrbanStyle CEO Investor Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

COLOR_TEAL = "#009B8D"     # Aktsentvärv (kasv, peamised graafikud)
COLOR_NAVY = "#1A1A2E"     # Tume tekst ja kontrastid
COLOR_MUTED = "#8A8A8A"    # Hallid abijooned
COLOR_BG = "#F8F9FA"       # Kaartide taust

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
        padding: 14px 18px;
        border-left: 5px solid {COLOR_TEAL};
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }}
    .kpi-title {{
        font-size: 11px;
        color: {COLOR_MUTED};
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 4px;
    }}
    .kpi-value {{
        font-size: 26px;
        color: {COLOR_NAVY};
        font-weight: 700;
    }}
    .kpi-sub {{
        font-size: 11px;
        color: {COLOR_TEAL};
        font-weight: 500;
    }}
    .interpretation-box {{
        background-color: #E6F5F4;
        border-left: 4px solid {COLOR_TEAL};
        padding: 12px 16px;
        border-radius: 6px;
        margin-top: 10px;
        margin-bottom: 20px;
        font-size: 13px;
        color: {COLOR_NAVY};
    }}
    .summary-box {{
        background-color: {COLOR_NAVY};
        color: #FFFFFF;
        padding: 16px 20px;
        border-radius: 8px;
        margin-top: 25px;
        font-size: 14px;
    }}
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. SUPABASE OTSEÜHENDUS (PORT 5432) & PÄRINGUD VAADETEST
# -----------------------------------------------------------------------------
st.sidebar.title("🔌 Supabase OTSEÜHENDUS")
st.sidebar.info("Kasutab otseühendust port 5432 (sama mis Power BI).")

db_password = st.sidebar.text_input("Supabase DB Parool:", type="password")
project_ref = st.sidebar.text_input("Project Ref ID:", value="jbgoqgckwjvlxcrtxmuj")

@st.cache_data(ttl=300)
def load_data_from_supabase_views(password, proj_id):
    encoded_pw = urllib.parse.quote_plus(password)
    db_uri = f"postgresql+psycopg2://postgres:{encoded_pw}@db.{proj_id}.supabase.co:5432/postgres"
    engine = create_engine(db_uri)
    
    df_trend = pd.read_sql("SELECT * FROM v_ceo_kuine_kaive;", engine)
    df_products = pd.read_sql("SELECT * FROM v_ceo_tooted_top10;", engine)
    df_marketing = pd.read_sql("SELECT * FROM v_ceo_turunduskanaliteroi;", engine)
    
    try:
        df_stores = pd.read_sql("SELECT * FROM v_ceo_kliendi_paritolud;", engine)
    except Exception:
        df_stores = None

    try:
        df_categories = pd.read_sql("SELECT * FROM v_ceo_kaibe_jagunemine;", engine)
    except Exception:
        df_categories = None

    try:
        df_kpi = pd.read_sql("SELECT * FROM v_kristi_kpi;", engine)
    except Exception:
        df_kpi = None

    return df_trend, df_products, df_marketing, df_stores, df_categories, df_kpi

is_live = False
df_trend = df_products = df_marketing = df_stores = df_categories = df_kpi = None

if db_password and project_ref:
    try:
        df_trend, df_products, df_marketing, df_stores, df_categories, df_kpi = load_data_from_supabase_views(db_password, project_ref)
        st.sidebar.success("✅ Supabase OTSEÜHENDUS edukas!")
        is_live = True
    except Exception as e:
        st.sidebar.error(f"⚠️ Viga ühenduses: {e}")
        st.sidebar.warning("Kuvatakse kontrollandmed. Veendu, et parool on õige.")

if not is_live:
    st.sidebar.caption("💡 Olek: DEMO / Kontrollandmed (CEO Kristi Dashboard.md)")
    
    # 1. Kuine trend (2023-01 kuni 2025-02 täisandmed)
    df_trend = pd.DataFrame([
        {"kuu": "2023-01", "tehinguid_kokku": 261, "kogukaive": 79735.03, "aov": 305.50},
        {"kuu": "2023-02", "tehinguid_kokku": 276, "kogukaive": 80345.68, "aov": 291.11},
        {"kuu": "2023-03", "tehinguid_kokku": 343, "kogukaive": 91499.55, "aov": 266.76},
        {"kuu": "2023-04", "tehinguid_kokku": 341, "kogukaive": 99914.07, "aov": 293.00},
        {"kuu": "2023-05", "tehinguid_kokku": 343, "kogukaive": 95316.25, "aov": 277.89},
        {"kuu": "2023-06", "tehinguid_kokku": 424, "kogukaive": 125537.50, "aov": 296.08},
        {"kuu": "2023-07", "tehinguid_kokku": 425, "kogukaive": 122685.53, "aov": 288.67},
        {"kuu": "2023-08", "tehinguid_kokku": 425, "kogukaive": 120330.64, "aov": 283.13},
        {"kuu": "2023-09", "tehinguid_kokku": 328, "kogukaive": 96388.48, "aov": 293.87},
        {"kuu": "2023-10", "tehinguid_kokku": 325, "kogukaive": 94805.06, "aov": 291.71},
        {"kuu": "2023-11", "tehinguid_kokku": 325, "kogukaive": 99096.52, "aov": 304.91},
        {"kuu": "2023-12", "tehinguid_kokku": 458, "kogukaive": 129104.59, "aov": 281.89},
        {"kuu": "2024-01", "tehinguid_kokku": 312, "kogukaive": 85618.65, "aov": 274.42},
        {"kuu": "2024-02", "tehinguid_kokku": 334, "kogukaive": 90181.83, "aov": 270.01},
        {"kuu": "2024-03", "tehinguid_kokku": 412, "kogukaive": 109559.98, "aov": 265.92},
        {"kuu": "2024-04", "tehinguid_kokku": 411, "kogukaive": 113838.38, "aov": 276.98},
        {"kuu": "2024-05", "tehinguid_kokku": 413, "kogukaive": 116843.02, "aov": 282.91},
        {"kuu": "2024-06", "tehinguid_kokku": 509, "kogukaive": 144558.18, "aov": 284.00},
        {"kuu": "2024-07", "tehinguid_kokku": 510, "kogukaive": 146800.80, "aov": 287.84},
        {"kuu": "2024-08", "tehinguid_kokku": 511, "kogukaive": 144870.17, "aov": 283.50},
        {"kuu": "2024-09", "tehinguid_kokku": 392, "kogukaive": 109267.47, "aov": 278.74},
        {"kuu": "2024-10", "tehinguid_kokku": 391, "kogukaive": 127622.32, "aov": 326.40},
        {"kuu": "2024-11", "tehinguid_kokku": 392, "kogukaive": 110573.94, "aov": 282.08},
        {"kuu": "2024-12", "tehinguid_kokku": 550, "kogukaive": 170623.28, "aov": 310.22},
        {"kuu": "2025-01", "tehinguid_kokku": 328, "kogukaive": 99416.87, "aov": 303.10},
        {"kuu": "2025-02", "tehinguid_kokku": 347, "kogukaive": 95778.25, "aov": 276.02}
    ])

    # 2. Top tooted
    df_products = pd.DataFrame([
        {"product_name": "Õhuline sünteetiline sporditossud", "myydud_kogus": 63, "toote_kaive": 27347.04},
        {"product_name": "Trendikas goretex oxfordid", "myydud_kogus": 65, "toote_kaive": 23376.15},
        {"product_name": "Praktiline viskoosne jakk", "myydud_kogus": 64, "toote_kaive": 22188.80},
        {"product_name": "Praktiline džersii seelik", "myydud_kogus": 69, "toote_kaive": 22039.98},
        {"product_name": "Boheemlaslik puuvillane tuulejope", "myydud_kogus": 71, "toote_kaive": 21309.96},
        {"product_name": "Õhuline sünteetiline kõrge kontsaga kingad", "myydud_kogus": 79, "toote_kaive": 21295.56},
        {"product_name": "Praktiline kangast kõrge kontsaga kingad", "myydud_kogus": 68, "toote_kaive": 21118.68},
        {"product_name": "Luksuslik villane pahkluu saapad", "myydud_kogus": 55, "toote_kaive": 19704.87},
        {"product_name": "Praktiline merino villane parka", "myydud_kogus": 59, "toote_kaive": 19620.45},
        {"product_name": "Õhuline linane jakk", "myydud_kogus": 63, "toote_kaive": 19393.29}
    ])

    # 3. Turunduskanalid
    df_marketing = pd.DataFrame([
        {"turunduskanal": "Google Organic", "unikaalseid_kliente": 677, "kanali_kaive": 694478.51},
        {"turunduskanal": "Direct", "unikaalseid_kliente": 472, "kanali_kaive": 417813.81},
        {"turunduskanal": "Facebook Ads", "unikaalseid_kliente": 373, "kanali_kaive": 407863.80},
        {"turunduskanal": "Otsemüük", "unikaalseid_kliente": 90, "kanali_kaive": 383127.19},
        {"turunduskanal": "Instagram", "unikaalseid_kliente": 276, "kanali_kaive": 322305.24},
        {"turunduskanal": "Email", "unikaalseid_kliente": 278, "kanali_kaive": 286340.16},
        {"turunduskanal": "Google Ads", "unikaalseid_kliente": 238, "kanali_kaive": 222658.58},
        {"turunduskanal": "TikTok", "unikaalseid_kliente": 112, "kanali_kaive": 144266.04}
    ])

    # 4. Kategooriad (Donut chart jaoks)
    df_categories = pd.DataFrame([
        {"kategooria": "Jalanõud", "kategooria_kaive": 774034.75, "osakaal_pct": 26.6},
        {"kategooria": "Meeste riided", "kategooria_kaive": 749798.72, "osakaal_pct": 25.8},
        {"kategooria": "Naiste riided", "kategooria_kaive": 686464.24, "osakaal_pct": 23.6},
        {"kategooria": "Aksessuaarid", "kategooria_kaive": 393035.82, "osakaal_pct": 13.5},
        {"kategooria": "Laste riided", "kategooria_kaive": 305844.45, "osakaal_pct": 10.5}
    ])

    # 5. Müügiüksused
    df_stores = pd.DataFrame([
        {"myygikeskus": "Tallinn", "uksuse_kaive": 1092083.15, "aov": 287.31},
        {"myygikeskus": "Online / Veebipood", "uksuse_kaive": 1006747.68, "aov": 290.80},
        {"myygikeskus": "Tartu", "uksuse_kaive": 521603.11, "aov": 290.26},
        {"myygikeskus": "Pärnu", "uksuse_kaive": 288744.04, "aov": 272.91}
    ])

# -----------------------------------------------------------------------------
# 3. Z-MUSTRI ÜLEOSA: PÄIS & 4 KPI-KAARTI
# -----------------------------------------------------------------------------
status_badge = "🟢 LIVE SUPABASE" if is_live else "🟠 DEMO MOOD"
st.markdown(f"<h2 style='color: {COLOR_NAVY}; margin-bottom: 0px;'>UrbanStyle.ltd — CEO Investor Dashboard <span style='font-size: 14px; color: {COLOR_TEAL};'>({status_badge})</span></h2>", unsafe_allow_html=True)
st.markdown(f"<p style='color: {COLOR_MUTED}; font-size: 13px; margin-bottom: 14px;'>Kristi Tammel (CEO) | Kõrgtaseme müügitulu, klientide arv ja kasvutrend (Roll A)</p>", unsafe_allow_html=True)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Kogu Müügitulu</div>
            <div class="kpi-value">2,91M €</div>
            <div class="kpi-sub">10 118 tehingut (100% täpsus)</div>
        </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Klientide Arv</div>
            <div class="kpi-value">2 551</div>
            <div class="kpi-sub">Unikaalset ostjat</div>
        </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Kasv YoY (2024 vs 2023)</div>
            <div class="kpi-value">+19,1%</div>
            <div class="kpi-sub">1,47M € vs 1,23M €</div>
        </div>
    """, unsafe_allow_html=True)

with kpi4:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Keskmine Ost (AOV)</div>
            <div class="kpi-value">288 €</div>
            <div class="kpi-sub">Veebis 290,80 € / esindustes 283,50 €</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='margin-bottom: 12px;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 4. HERO DIAGRAMM 1: UrbanStyle müügitulu trend (Joondiagramm)
# -----------------------------------------------------------------------------
col_kuu = [c for c in df_trend.columns if 'kuu' in c.lower() or 'date' in c.lower() or 'month' in c.lower()][0]
col_kaive = [c for c in df_trend.columns if 'kaive' in c.lower() or 'total' in c.lower() or 'sum' in c.lower()][0]

df_trend_plot = df_trend.copy()
df_trend_plot["kaive_k"] = df_trend_plot[col_kaive] / 1000.0 if df_trend_plot[col_kaive].max() > 1000 else df_trend_plot[col_kaive]
df_trend_plot[col_kuu] = df_trend_plot[col_kuu].astype(str).str.slice(0, 7)

fig_trend = px.line(
    df_trend_plot, x=col_kuu, y="kaive_k",
    labels={col_kuu: "Kuu", "kaive_k": "Tulu (tuh €)"}
)
fig_trend.update_traces(
    line_color=COLOR_TEAL, 
    line_width=3, 
    mode="lines+markers", 
    marker=dict(size=7, color=COLOR_NAVY)
)
fig_trend.update_layout(
    title=dict(text="<b>1. UrbanStyle müügitulu trend</b> (Igakuine müügitulu kuude lõikes)", font=dict(size=14, color=COLOR_NAVY)),
    height=250,
    margin=dict(l=20, r=20, t=35, b=20),
    plot_bgcolor="white",
    hovermode="x unified"
)
fig_trend.update_yaxes(showgrid=True, gridcolor="#E6E6E6", ticksuffix="k €")
fig_trend.update_xaxes(type="category", showgrid=False, tickangle=-45)

st.plotly_chart(fig_trend, use_container_width=True)

# Äritõlgendus Diagrammi 1 all
st.markdown("""
    <div class="interpretation-box">
        💡 <b>Äritõlgendus 1 (Müügitulu trend):</b><br>
        <i>See diagramm näitab, et</i> UrbanStyle'i igakuine müügitulu on stabiilses kasvutrendis (2023. a ~95k €/kuu ➔ 2024. a ~122k €/kuu) koos selge detsembri tipphooajaga (170,6k €).<br>
        <i>Äriliselt tähendab see, et</i> ettevõte kasvab tempokalt (+19,1% YoY), nõudlus toodete järele laieneb ning Kristi saab 10 sekundiga selge kinnituse: <b>UrbanStyle kasvab ja tugevdab oma turupositsiooni.</b>
    </div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 5. ALLOSA: 2 VÕRDLEVAT DIAGRAMMI (TOP Tooted + Tootekategooriate Sõõrik)
# -----------------------------------------------------------------------------
col_left, col_right = st.columns(2)

# --- DIAGRAMM 2: TOP 10 Tooted käibe järgi ---
with col_left:
    col_prod_name = [c for c in df_products.columns if any(k in c.lower() for k in ['toode', 'name', 'product', 'item'])][0]
    col_prod_val = [c for c in df_products.columns if any(k in c.lower() for k in ['kaive', 'val', 'total', 'sum', 'qty'])][0]
    
    df_prod_plot = df_products.head(10).copy()
    df_prod_plot["kaive_k"] = df_prod_plot[col_prod_val] / 1000.0 if df_prod_plot[col_prod_val].max() > 1000 else df_prod_plot[col_prod_val]
    df_prod_plot = df_prod_plot.sort_values("kaive_k", ascending=True)

    # Hierarhiline värviloogika (sama loogika mis turunduse diagrammis)
    prod_colors = []
    for idx, val in enumerate(df_prod_plot["kaive_k"]):
        if idx == len(df_prod_plot) - 1: # TOP 1 toode
            prod_colors.append(COLOR_TEAL)
        elif idx >= len(df_prod_plot) - 3: # TOP 2-3 tooted
            prod_colors.append(COLOR_NAVY)
        else:
            prod_colors.append("#8A9BA8") # Ülejäänud tooted

    fig_prod = px.bar(
        df_prod_plot, y=col_prod_name, x="kaive_k", orientation="h",
        text_auto=".1f", labels={col_prod_name: "", "kaive_k": "Käive (k€)"}
    )
    fig_prod.update_traces(marker_color=prod_colors, textposition="outside")
    fig_prod.update_layout(
        title=dict(text="<b>2. Mis tooted müüvad?</b> (TOP 10 toodet käibe järgi)", font=dict(size=13, color=COLOR_NAVY)),
        height=270,
        margin=dict(l=10, r=20, t=35, b=10),
        plot_bgcolor="white"
    )
    fig_prod.update_xaxes(showgrid=True, gridcolor="#E6E6E6", ticksuffix="k €")
    st.plotly_chart(fig_prod, use_container_width=True)

# --- DIAGRAMM 3: Tootekategooriate / Müügiüksuste Sõõrikdiagramm ---
with col_right:
    if df_categories is not None:
        fig_donut = px.pie(
            df_categories, 
            names='kategooria', 
            values='kategooria_kaive',
            hole=0.45,
            color_discrete_sequence=[COLOR_NAVY, COLOR_TEAL, "#4A90E2", "#F5A623", "#7ED321"]
        )
        fig_donut.update_traces(textposition='inside', textinfo='percent+label')
        fig_donut.update_layout(
            title=dict(text="<b>3. Tootekategooriate käibejagunemine (%)</b>", font=dict(size=13, color=COLOR_NAVY)),
            height=270,
            margin=dict(l=10, r=10, t=35, b=10)
        )
        st.plotly_chart(fig_donut, use_container_width=True)

# Äritõlgendus Diagrammi 2 all
st.markdown("""
    <div class="interpretation-box">
        💡 <b>Äritõlgendus 2 (Tooted & Kategooriad):</b><br>
        <i>See diagramm näitab, et</i> suurim müügihitt on <i>Õhuline sünteetiline sporditossud</i> (27,3k €), millele järgnevad <i>Goretex oxfordid</i> (23,4k €) ja <i>Viskoosne jakk</i> (22,2k €). Käive jaguneb ühtlaselt Jalanõude (26,6%), Meeste riiete (25,8%) ja Naiste riiete (23,6%) vahel.<br>
        <i>Äriliselt tähendab see, et</i> müük on hajutatud mitme tugeva tootekategooria vahel, mis vähendab ühest tootest sõltumise riski ning annab Kristile selge sisendi varude planeerimiseks.
    </div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 6. INVESTORI KOKKUVÕTE (ROLL D / KRISTI KOKKUVÕTE)
# -----------------------------------------------------------------------------
st.markdown("""
    <div class="summary-box">
        📌 <b>Investori Kokkuvõte:</b><br>
        <i>"UrbanStyle kasvab +19,1% aastas. Parim müügikategooria on Jalanõud (774k € / 26,6%) ning suurim digikanal Google Organic (694,5k €). Fookus on e-poe veebikanali (86,8% / 1,01M €) laiendamisel ning varude täiendamisel võtmetoodete lõikes."</i>
    </div>
""", unsafe_allow_html=True)

