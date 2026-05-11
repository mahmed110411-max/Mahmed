import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Mechanical Unit Converter | M.Ahmed",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Share+Tech+Mono&family=Exo+2:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Exo 2', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0a0e1a 0%, #0d1b2a 50%, #0a1628 100%);
    color: #e0e6f0;
}

/* Header card */
.header-card {
    background: linear-gradient(135deg, #0d2137 0%, #0a3d5c 50%, #0d2a42 100%);
    border: 1px solid #1a5276;
    border-radius: 16px;
    padding: 20px 30px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 4px 30px rgba(0, 150, 255, 0.15);
}
.header-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2.4rem;
    font-weight: 700;
    color: #00c8ff;
    letter-spacing: 2px;
    text-shadow: 0 0 20px rgba(0, 200, 255, 0.4);
    margin: 0;
}
.header-sub {
    font-size: 0.95rem;
    color: #7fb3d3;
    margin-top: 4px;
    font-family: 'Share Tech Mono', monospace;
}
.student-badge {
    background: rgba(0, 200, 255, 0.08);
    border: 1px solid rgba(0, 200, 255, 0.3);
    border-radius: 10px;
    padding: 12px 20px;
    text-align: right;
    font-family: 'Share Tech Mono', monospace;
}
.student-badge .name { color: #00c8ff; font-size: 1.1rem; font-weight: bold; }
.student-badge .roll { color: #7fb3d3; font-size: 0.85rem; margin-top: 4px; }
.student-badge .dept { color: #4a9cbf; font-size: 0.8rem; }

/* Section headers */
.section-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #00c8ff;
    border-left: 4px solid #00c8ff;
    padding-left: 12px;
    margin: 20px 0 16px 0;
    letter-spacing: 1px;
}

/* Metric cards */
.result-box {
    background: linear-gradient(135deg, #0d2137, #0a3d5c);
    border: 1px solid #1a5276;
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 0 20px rgba(0, 150, 255, 0.1);
}
.result-value {
    font-family: 'Share Tech Mono', monospace;
    font-size: 2rem;
    color: #00e5ff;
    font-weight: bold;
}
.result-unit {
    font-size: 0.9rem;
    color: #7fb3d3;
    margin-top: 4px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #070d17 0%, #0a1628 100%);
    border-right: 1px solid #1a3a5c;
}
[data-testid="stSidebar"] * { color: #c0d8e8 !important; }

/* Inputs */
[data-baseweb="input"] input, [data-baseweb="select"] * {
    background: #0d2137 !important;
    color: #00c8ff !important;
    border-color: #1a5276 !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #070d17;
    border-radius: 10px;
    gap: 4px;
    padding: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #7fb3d3 !important;
    border-radius: 8px;
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem;
    font-weight: 600;
    letter-spacing: 1px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #0d3d5c, #1a6080) !important;
    color: #00c8ff !important;
    box-shadow: 0 0 12px rgba(0, 200, 255, 0.3);
}

/* Divider */
hr { border-color: #1a3a5c !important; }

/* Dataframe */
[data-testid="stDataFrame"] { border: 1px solid #1a5276; border-radius: 10px; }

/* Footer */
.footer {
    text-align: center;
    font-family: 'Share Tech Mono', monospace;
    color: #2a5a7a;
    font-size: 0.75rem;
    margin-top: 40px;
    padding: 16px;
    border-top: 1px solid #1a3a5c;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="header-card">
    <div style="display:flex; align-items:center; gap:20px;">
        <img src="https://upload.wikimedia.org/wikipedia/en/8/8d/University_of_Engineering_and_Technology%2C_Taxila_logo.png"
             width="70" style="border-radius:8px; border:1px solid #1a5276;"
             onerror="this.style.display='none'">
        <div>
            <div class="header-title">⚙️ MECHANICAL UNIT CONVERTER</div>
            <div class="header-sub">University of Engineering &amp; Technology, Taxila &nbsp;|&nbsp; Department of Mechanical Engineering</div>
        </div>
    </div>
    <div class="student-badge">
        <div class="name">M. Ahmed</div>
        <div class="roll">Roll No: 25-ME-23</div>
        <div class="dept">B.Sc. Mechanical Engineering</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  CONVERSION DATA
# ─────────────────────────────────────────────
UNITS = {
    "📏 Length": {
        "Meter (m)": 1.0,
        "Centimeter (cm)": 1e-2,
        "Millimeter (mm)": 1e-3,
        "Micrometer (µm)": 1e-6,
        "Kilometer (km)": 1e3,
        "Inch (in)": 0.0254,
        "Foot (ft)": 0.3048,
        "Yard (yd)": 0.9144,
        "Mile (mi)": 1609.344,
        "Nautical Mile": 1852.0,
    },
    "⚖️ Mass": {
        "Kilogram (kg)": 1.0,
        "Gram (g)": 1e-3,
        "Milligram (mg)": 1e-6,
        "Tonne (t)": 1e3,
        "Pound (lb)": 0.45359237,
        "Ounce (oz)": 0.02834952,
        "Slug": 14.5939,
        "US Ton (short)": 907.185,
        "UK Ton (long)": 1016.047,
    },
    "💪 Force": {
        "Newton (N)": 1.0,
        "Kilonewton (kN)": 1e3,
        "Meganewton (MN)": 1e6,
        "Dyne": 1e-5,
        "Kilogram-force (kgf)": 9.80665,
        "Pound-force (lbf)": 4.44822,
        "Kip (kip)": 4448.22,
        "Ton-force (tf)": 9806.65,
    },
    "🔵 Pressure / Stress": {
        "Pascal (Pa)": 1.0,
        "Kilopascal (kPa)": 1e3,
        "Megapascal (MPa)": 1e6,
        "Gigapascal (GPa)": 1e9,
        "Bar": 1e5,
        "Millibar": 100.0,
        "Atmosphere (atm)": 101325.0,
        "PSI (psi)": 6894.757,
        "KSI (ksi)": 6894757.0,
        "mmHg (Torr)": 133.322,
        "inHg": 3386.389,
    },
    "⚡ Energy": {
        "Joule (J)": 1.0,
        "Kilojoule (kJ)": 1e3,
        "Megajoule (MJ)": 1e6,
        "Calorie (cal)": 4.184,
        "Kilocalorie (kcal)": 4184.0,
        "BTU": 1055.056,
        "kWh": 3.6e6,
        "MWh": 3.6e9,
        "Foot-pound (ft·lbf)": 1.35582,
        "Electron-volt (eV)": 1.60218e-19,
        "Erg": 1e-7,
    },
    "⚙️ Power": {
        "Watt (W)": 1.0,
        "Kilowatt (kW)": 1e3,
        "Megawatt (MW)": 1e6,
        "Horsepower (hp)": 745.7,
        "Metric HP (PS)": 735.499,
        "BTU/hr": 0.29307107,
        "BTU/min": 17.5843,
        "ft·lbf/s": 1.35582,
        "kcal/hr": 1.163,
    },
    "🔄 Torque": {
        "Newton-meter (N·m)": 1.0,
        "Kilonewton-meter (kN·m)": 1e3,
        "Millinewton-meter (mN·m)": 1e-3,
        "lbf·ft": 1.35582,
        "lbf·in": 0.112985,
        "kgf·m": 9.80665,
        "kgf·cm": 0.0980665,
        "Dyne·cm": 1e-7,
        "ozf·in": 0.00706155,
    },
    "🚀 Speed / Velocity": {
        "Meter/second (m/s)": 1.0,
        "Kilometer/hour (km/h)": 0.277778,
        "Mile/hour (mph)": 0.44704,
        "Foot/second (ft/s)": 0.3048,
        "Knot": 0.514444,
        "Mach (at sea level)": 340.29,
        "cm/s": 0.01,
        "mm/s": 0.001,
        "in/s": 0.0254,
        "ft/min": 0.00508,
    },
    "📐 Area": {
        "Square meter (m²)": 1.0,
        "Square centimeter (cm²)": 1e-4,
        "Square millimeter (mm²)": 1e-6,
        "Square kilometer (km²)": 1e6,
        "Square foot (ft²)": 0.092903,
        "Square inch (in²)": 6.4516e-4,
        "Square yard (yd²)": 0.836127,
        "Acre": 4046.856,
        "Hectare (ha)": 10000.0,
        "Square mile": 2589988.0,
    },
    "🧪 Volume": {
        "Cubic meter (m³)": 1.0,
        "Cubic centimeter (cm³)": 1e-6,
        "Cubic millimeter (mm³)": 1e-9,
        "Liter (L)": 1e-3,
        "Milliliter (mL)": 1e-6,
        "Cubic foot (ft³)": 0.0283168,
        "Cubic inch (in³)": 1.63871e-5,
        "US Gallon": 0.00378541,
        "UK Gallon": 0.00454609,
        "US Fluid Ounce": 2.95735e-5,
        "Barrel (oil)": 0.158987,
    },
    "🌡️ Temperature": {
        "Celsius (°C)": "celsius",
        "Fahrenheit (°F)": "fahrenheit",
        "Kelvin (K)": "kelvin",
        "Rankine (°R)": "rankine",
    },
    "📊 Dynamic Viscosity": {
        "Pascal·second (Pa·s)": 1.0,
        "Poise (P)": 0.1,
        "Centipoise (cP)": 1e-3,
        "lbf·s/ft²": 47.8803,
        "lbm/(ft·s)": 1.48816,
        "kg/(m·hr)": 2.77778e-4,
    },
    "💡 Frequency": {
        "Hertz (Hz)": 1.0,
        "Kilohertz (kHz)": 1e3,
        "Megahertz (MHz)": 1e6,
        "Gigahertz (GHz)": 1e9,
        "RPM": 1/60,
        "rad/s": 1/(2*np.pi),
    },
}

# ─────────────────────────────────────────────
#  TEMPERATURE CONVERSION HELPER
# ─────────────────────────────────────────────
def convert_temperature(value, from_unit, to_unit):
    # Convert to Celsius first
    if from_unit == "Celsius (°C)":
        c = value
    elif from_unit == "Fahrenheit (°F)":
        c = (value - 32) * 5/9
    elif from_unit == "Kelvin (K)":
        c = value - 273.15
    elif from_unit == "Rankine (°R)":
        c = (value - 491.67) * 5/9
    # Convert from Celsius to target
    if to_unit == "Celsius (°C)":
        return c
    elif to_unit == "Fahrenheit (°F)":
        return c * 9/5 + 32
    elif to_unit == "Kelvin (K)":
        return c + 273.15
    elif to_unit == "Rankine (°R)":
        return (c + 273.15) * 9/5
    return c

def convert_units(value, from_unit, to_unit, category):
    if "Temperature" in category:
        return convert_temperature(value, from_unit, to_unit)
    factors = UNITS[category]
    return value * (factors[from_unit] / factors[to_unit])

# ─────────────────────────────────────────────
#  DENSITY DATA
# ─────────────────────────────────────────────
MATERIALS = {
    # Metals
    "Aluminum (Al)":       {"density": 2700,    "category": "Metal",    "E_GPa": 69,    "color": "#a8c8e8"},
    "Steel (Mild)":        {"density": 7850,    "category": "Metal",    "E_GPa": 200,   "color": "#708090"},
    "Stainless Steel 304": {"density": 8000,    "category": "Metal",    "E_GPa": 193,   "color": "#9090a0"},
    "Stainless Steel 316": {"density": 7990,    "category": "Metal",    "E_GPa": 193,   "color": "#8888a0"},
    "Cast Iron":           {"density": 7200,    "category": "Metal",    "E_GPa": 170,   "color": "#505060"},
    "Copper (Cu)":         {"density": 8960,    "category": "Metal",    "E_GPa": 110,   "color": "#b87333"},
    "Brass (70/30)":       {"density": 8500,    "category": "Metal",    "E_GPa": 100,   "color": "#d4a84b"},
    "Bronze":              {"density": 8800,    "category": "Metal",    "E_GPa": 96,    "color": "#cd7f32"},
    "Titanium (Ti-6Al-4V)":{"density": 4430,    "category": "Metal",    "E_GPa": 114,   "color": "#c0c0d0"},
    "Nickel (Ni)":         {"density": 8900,    "category": "Metal",    "E_GPa": 200,   "color": "#a0a0b0"},
    "Lead (Pb)":           {"density": 11340,   "category": "Metal",    "E_GPa": 16,    "color": "#787878"},
    "Zinc (Zn)":           {"density": 7133,    "category": "Metal",    "E_GPa": 96,    "color": "#b0b0c0"},
    "Magnesium (Mg)":      {"density": 1738,    "category": "Metal",    "E_GPa": 45,    "color": "#d0d8c0"},
    "Gold (Au)":           {"density": 19300,   "category": "Metal",    "E_GPa": 78,    "color": "#ffd700"},
    "Silver (Ag)":         {"density": 10490,   "category": "Metal",    "E_GPa": 83,    "color": "#c0c0c0"},
    "Tungsten (W)":        {"density": 19250,   "category": "Metal",    "E_GPa": 411,   "color": "#404050"},
    # Polymers
    "ABS Plastic":         {"density": 1050,    "category": "Polymer",  "E_GPa": 2.3,   "color": "#f4a460"},
    "Nylon 66":            {"density": 1140,    "category": "Polymer",  "E_GPa": 3.0,   "color": "#deb887"},
    "Polypropylene (PP)":  {"density": 905,     "category": "Polymer",  "E_GPa": 1.5,   "color": "#90ee90"},
    "HDPE":                {"density": 955,     "category": "Polymer",  "E_GPa": 1.1,   "color": "#98fb98"},
    "PVC (rigid)":         {"density": 1400,    "category": "Polymer",  "E_GPa": 3.0,   "color": "#d3d3d3"},
    "PTFE (Teflon)":       {"density": 2200,    "category": "Polymer",  "E_GPa": 0.5,   "color": "#f5f5f5"},
    "Polycarbonate":       {"density": 1200,    "category": "Polymer",  "E_GPa": 2.3,   "color": "#add8e6"},
    "Epoxy Resin":         {"density": 1250,    "category": "Polymer",  "E_GPa": 3.5,   "color": "#daa520"},
    # Composites
    "CFRP (UD, 0°)":       {"density": 1600,    "category": "Composite","E_GPa": 135,   "color": "#2f4f4f"},
    "GFRP":                {"density": 1800,    "category": "Composite","E_GPa": 25,    "color": "#87ceeb"},
    "Kevlar Composite":    {"density": 1380,    "category": "Composite","E_GPa": 125,   "color": "#f0e68c"},
    # Ceramics / Minerals
    "Concrete":            {"density": 2400,    "category": "Ceramic",  "E_GPa": 30,    "color": "#808080"},
    "Glass (soda-lime)":   {"density": 2520,    "category": "Ceramic",  "E_GPa": 69,    "color": "#b0e0e6"},
    "Alumina (Al₂O₃)":     {"density": 3900,    "category": "Ceramic",  "E_GPa": 380,   "color": "#fffacd"},
    "Silicon Carbide":     {"density": 3210,    "category": "Ceramic",  "E_GPa": 410,   "color": "#c8a2c8"},
    # Others / Natural
    "Water (25°C)":        {"density": 997,     "category": "Fluid",    "E_GPa": None,  "color": "#1e90ff"},
    "Air (25°C, 1 atm)":   {"density": 1.184,   "category": "Fluid",    "E_GPa": None,  "color": "#e0f0ff"},
    "Seawater":            {"density": 1025,    "category": "Fluid",    "E_GPa": None,  "color": "#006994"},
    "Balsa Wood":          {"density": 170,     "category": "Wood",     "E_GPa": 3.7,   "color": "#f5deb3"},
    "Oak Wood":            {"density": 700,     "category": "Wood",     "E_GPa": 12,    "color": "#8b6914"},
    "Pine Wood":           {"density": 530,     "category": "Wood",     "E_GPa": 9,     "color": "#c8a86b"},
    "Rubber (natural)":    {"density": 920,     "category": "Polymer",  "E_GPa": 0.01,  "color": "#2e2e2e"},
}

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 10px 0 20px 0;'>
        <div style='font-family:Rajdhani,sans-serif; font-size:1.3rem; color:#00c8ff; font-weight:700; letter-spacing:2px;'>
        ⚙️ NAVIGATION
        </div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "",
        ["🔄 Unit Converter", "📊 Conversion Graphs", "🧪 Density Checker"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.8rem; color:#3a6a8a; font-family:Share Tech Mono,monospace; text-align:center;'>
    UET Taxila<br>Mech. Engg. Dept.<br>
    <span style='color:#2a5a7a;'>v1.0 | 2025</span>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PAGE 1 — UNIT CONVERTER
# ─────────────────────────────────────────────
if page == "🔄 Unit Converter":
    st.markdown('<div class="section-title">UNIT CONVERTER</div>', unsafe_allow_html=True)

    cat_col, _ = st.columns([2, 1])
    with cat_col:
        category = st.selectbox(
            "Select Category",
            list(UNITS.keys()),
            index=0
        )

    unit_list = list(UNITS[category].keys())

    col1, col2, col3 = st.columns([2, 0.6, 2])
    with col1:
        from_unit = st.selectbox("**From Unit**", unit_list, key="from_unit")
        value_in  = st.number_input("**Value**", value=1.0, format="%g", step=None, key="value_in")
    with col2:
        st.markdown("<br><br><br><br>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align:center; color:#00c8ff; font-family:Rajdhani,sans-serif;'>⇌</h2>", unsafe_allow_html=True)
    with col3:
        to_unit    = st.selectbox("**To Unit**", unit_list, index=min(1, len(unit_list)-1), key="to_unit")
        result     = convert_units(value_in, from_unit, to_unit, category)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="result-box">
            <div class="result-value">{result:.6g}</div>
            <div class="result-unit">{to_unit}</div>
        </div>
        """, unsafe_allow_html=True)

    # Quick reference table
    st.markdown("---")
    st.markdown('<div class="section-title" style="font-size:1.1rem;">QUICK REFERENCE TABLE</div>', unsafe_allow_html=True)

    ref_vals = [0.001, 0.01, 0.1, 1, 10, 100, 1000, 10000]
    ref_data = {"Input Value": [], from_unit: [], to_unit: []}
    for v in ref_vals:
        ref_data["Input Value"].append(v)
        ref_data[from_unit].append(v)
        ref_data[to_unit].append(convert_units(v, from_unit, to_unit, category))

    df_ref = pd.DataFrame(ref_data)
    st.dataframe(df_ref.style.format({"Input Value": "{:.4g}", from_unit: "{:.4g}", to_unit: "{:.6g}"}),
                 use_container_width=True, hide_index=True)

# ─────────────────────────────────────────────
#  PAGE 2 — CONVERSION GRAPHS
# ─────────────────────────────────────────────
elif page == "📊 Conversion Graphs":
    st.markdown('<div class="section-title">CONVERSION GRAPHS</div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📈 Linear Conversion", "📊 Multi-Unit Bar", "🌡️ Temperature Curves"])

    # ── Tab 1: Linear conversion line chart
    with tab1:
        st.markdown("**Select units to plot conversion curve:**")
        c1, c2, c3 = st.columns(3)
        with c1:
            g_cat = st.selectbox("Category", [k for k in UNITS.keys() if "Temperature" not in k], key="g_cat")
        g_units = list(UNITS[g_cat].keys())
        with c2:
            g_from = st.selectbox("From Unit", g_units, key="g_from")
        with c3:
            g_to = st.selectbox("To Unit", g_units, index=min(1, len(g_units)-1), key="g_to")

        x_vals = np.linspace(0, 100, 200)
        y_vals = [convert_units(x, g_from, g_to, g_cat) for x in x_vals]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=x_vals, y=y_vals,
            mode="lines",
            line=dict(color="#00c8ff", width=2.5),
            fill="tozeroy",
            fillcolor="rgba(0,200,255,0.05)",
            name=f"{g_from} → {g_to}"
        ))
        fig.update_layout(
            title=dict(text=f"Conversion: {g_from} → {g_to}", font=dict(family="Rajdhani", size=18, color="#00c8ff")),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,33,55,0.8)",
            font=dict(color="#7fb3d3", family="Exo 2"),
            xaxis=dict(title=g_from, gridcolor="#1a3a5c", zerolinecolor="#1a5276"),
            yaxis=dict(title=g_to,   gridcolor="#1a3a5c", zerolinecolor="#1a5276"),
            margin=dict(l=20, r=20, t=50, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)

    # ── Tab 2: Multi-unit bar (all units relative to base)
    with tab2:
        st.markdown("**Relative scale of all units (1 base unit converted to each):**")
        bar_cat = st.selectbox("Category", [k for k in UNITS.keys() if "Temperature" not in k], key="bar_cat")
        bar_units = list(UNITS[bar_cat].keys())
        base_unit = bar_units[0]
        bar_vals  = [abs(convert_units(1.0, base_unit, u, bar_cat)) for u in bar_units]

        df_bar = pd.DataFrame({"Unit": bar_units, "Value": bar_vals})
        df_bar = df_bar.sort_values("Value", ascending=False)

        fig2 = go.Figure(go.Bar(
            x=df_bar["Unit"],
            y=df_bar["Value"],
            marker=dict(
                color=df_bar["Value"],
                colorscale=[[0,"#003d5c"],[0.5,"#0088cc"],[1,"#00e5ff"]],
                line=dict(color="#00c8ff", width=0.5),
            ),
            text=df_bar["Value"].apply(lambda v: f"{v:.4g}"),
            textposition="outside",
            textfont=dict(size=10, color="#7fb3d3"),
        ))
        fig2.update_layout(
            title=dict(text=f"1 {base_unit} expressed in all {bar_cat.split()[-1]} units", font=dict(family="Rajdhani", size=16, color="#00c8ff")),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,33,55,0.8)",
            font=dict(color="#7fb3d3", family="Exo 2"),
            xaxis=dict(tickangle=-35, gridcolor="#1a3a5c"),
            yaxis=dict(type="log", title="Value (log scale)", gridcolor="#1a3a5c"),
            margin=dict(l=20, r=20, t=60, b=100),
        )
        st.plotly_chart(fig2, use_container_width=True)

    # ── Tab 3: Temperature curves
    with tab3:
        t_range = np.linspace(-100, 400, 500)
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=t_range, y=t_range * 9/5 + 32, name="°C → °F", line=dict(color="#ff6b6b", width=2)))
        fig3.add_trace(go.Scatter(x=t_range, y=t_range + 273.15,   name="°C → K",  line=dict(color="#00c8ff", width=2)))
        fig3.add_trace(go.Scatter(x=t_range, y=(t_range + 273.15) * 9/5, name="°C → °R", line=dict(color="#ffd700", width=2)))
        fig3.update_layout(
            title=dict(text="Temperature Conversion Curves (Base: °C)", font=dict(family="Rajdhani", size=18, color="#00c8ff")),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,33,55,0.8)",
            font=dict(color="#7fb3d3", family="Exo 2"),
            xaxis=dict(title="Celsius (°C)", gridcolor="#1a3a5c"),
            yaxis=dict(title="Converted Value", gridcolor="#1a3a5c"),
            legend=dict(bgcolor="rgba(10,20,40,0.8)", bordercolor="#1a5276"),
            margin=dict(l=20, r=20, t=60, b=20),
        )
        st.plotly_chart(fig3, use_container_width=True)

# ─────────────────────────────────────────────
#  PAGE 3 — DENSITY CHECKER
# ─────────────────────────────────────────────
elif page == "🧪 Density Checker":
    st.markdown('<div class="section-title">MATERIAL DENSITY CHECKER</div>', unsafe_allow_html=True)

    tab_a, tab_b, tab_c = st.tabs(["🔍 Material Lookup", "📊 Density Comparison", "📐 Mass / Volume Calculator"])

    # ── Tab A: lookup
    with tab_a:
        cats = ["All"] + sorted(set(v["category"] for v in MATERIALS.values()))
        c1, c2 = st.columns(2)
        with c1:
            filt_cat  = st.selectbox("Filter by Category", cats)
        filt_mats = {k: v for k, v in MATERIALS.items() if filt_cat == "All" or v["category"] == filt_cat}
        with c2:
            material  = st.selectbox("Select Material", sorted(filt_mats.keys()))

        props = MATERIALS[material]
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Density", f"{props['density']:,.3g} kg/m³")
        with m2:
            st.metric("Density (g/cm³)", f"{props['density']/1000:.3g}")
        with m3:
            st.metric("Density (lb/ft³)", f"{props['density']*0.0624279:.4g}")
        with m4:
            if props["E_GPa"] is not None:
                st.metric("Young's Modulus", f"{props['E_GPa']} GPa")
            else:
                st.metric("Young's Modulus", "N/A")

        st.markdown(f"""
        <div style='background:rgba(13,33,55,0.8); border:1px solid #1a5276; border-radius:10px; padding:16px; margin-top:12px;'>
            <span style='font-family:Rajdhani,sans-serif; font-size:1.1rem; color:#00c8ff;'>{material}</span>
            &nbsp;·&nbsp;
            <span style='color:#7fb3d3; font-family:Share Tech Mono,monospace;'>{props['category']}</span><br>
            <span style='color:#4a9cbf; font-size:0.85rem;'>
            ρ = {props['density']:,.1f} kg/m³ &nbsp;|&nbsp;
            {props['density']/1000:.4f} g/cm³ &nbsp;|&nbsp;
            {props['density']*0.0624279:.4f} lb/ft³
            {"&nbsp;|&nbsp; E = " + str(props['E_GPa']) + " GPa" if props['E_GPa'] else ""}
            </span>
        </div>
        """, unsafe_allow_html=True)

        # Full table
        st.markdown("<br>", unsafe_allow_html=True)
        rows = []
        for name, p in sorted(filt_mats.items()):
            rows.append({
                "Material": name,
                "Category": p["category"],
                "Density (kg/m³)": p["density"],
                "Density (g/cm³)": round(p["density"]/1000, 4),
                "Density (lb/ft³)": round(p["density"]*0.0624279, 3),
                "Young's Modulus (GPa)": p["E_GPa"] if p["E_GPa"] else "—",
            })
        df_mat = pd.DataFrame(rows)
        st.dataframe(df_mat, use_container_width=True, hide_index=True)

    # ── Tab B: comparison chart
    with tab_b:
        st.markdown("**Compare densities across materials:**")
        c1, c2 = st.columns(2)
        with c1:
            cmp_cat = st.selectbox("Category", ["All"] + sorted(set(v["category"] for v in MATERIALS.values())), key="cmp_cat")
        with c2:
            density_unit = st.selectbox("Density Unit", ["kg/m³", "g/cm³", "lb/ft³"])

        cmp_mats = {k: v for k, v in MATERIALS.items() if cmp_cat == "All" or v["category"] == cmp_cat}

        def get_density(d, unit):
            if unit == "g/cm³":   return d/1000
            if unit == "lb/ft³":  return d*0.0624279
            return d

        sorted_mats = sorted(cmp_mats.items(), key=lambda x: x[1]["density"], reverse=True)
        names  = [m[0] for m in sorted_mats]
        values = [get_density(m[1]["density"], density_unit) for m in sorted_mats]
        colors = [m[1]["color"] for m in sorted_mats]

        fig_d = go.Figure(go.Bar(
            y=names, x=values,
            orientation="h",
            marker=dict(color=colors, line=dict(color="rgba(255,255,255,0.1)", width=0.5)),
            text=[f"{v:.4g}" for v in values],
            textposition="outside",
            textfont=dict(size=9, color="#7fb3d3"),
        ))
        fig_d.update_layout(
            title=dict(text=f"Material Density Comparison ({density_unit})", font=dict(family="Rajdhani", size=16, color="#00c8ff")),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,33,55,0.8)",
            font=dict(color="#7fb3d3", family="Exo 2"),
            xaxis=dict(title=f"Density ({density_unit})", gridcolor="#1a3a5c"),
            yaxis=dict(autorange="reversed", tickfont=dict(size=10)),
            height=max(500, len(names)*24 + 100),
            margin=dict(l=10, r=60, t=60, b=20),
        )
        st.plotly_chart(fig_d, use_container_width=True)

    # ── Tab C: mass/volume calculator
    with tab_c:
        st.markdown("**Calculate mass or volume of a component given its geometry:**")
        tc1, tc2 = st.columns(2)
        with tc1:
            calc_mat   = st.selectbox("Material", sorted(MATERIALS.keys()), key="calc_mat")
            rho        = MATERIALS[calc_mat]["density"]  # kg/m³
            shape      = st.selectbox("Shape", ["Rectangular Block", "Cylinder", "Hollow Cylinder", "Sphere"])
            dim_unit   = st.selectbox("Dimension Unit", ["mm", "cm", "m", "in", "ft"])
            dim_factor = {"mm": 1e-3, "cm": 1e-2, "m": 1.0, "in": 0.0254, "ft": 0.3048}[dim_unit]
        with tc2:
            if shape == "Rectangular Block":
                L = st.number_input(f"Length ({dim_unit})", value=100.0, min_value=0.0)
                W = st.number_input(f"Width  ({dim_unit})", value=50.0,  min_value=0.0)
                H = st.number_input(f"Height ({dim_unit})", value=20.0,  min_value=0.0)
                vol_m3 = (L*dim_factor) * (W*dim_factor) * (H*dim_factor)
            elif shape == "Cylinder":
                D  = st.number_input(f"Diameter ({dim_unit})", value=50.0, min_value=0.0)
                HL = st.number_input(f"Length   ({dim_unit})", value=200.0, min_value=0.0)
                vol_m3 = np.pi/4 * (D*dim_factor)**2 * (HL*dim_factor)
            elif shape == "Hollow Cylinder":
                OD = st.number_input(f"Outer Diameter ({dim_unit})", value=60.0, min_value=0.0)
                ID = st.number_input(f"Inner Diameter ({dim_unit})", value=40.0, min_value=0.0)
                HL = st.number_input(f"Length         ({dim_unit})", value=200.0, min_value=0.0)
                vol_m3 = np.pi/4 * ((OD*dim_factor)**2 - (ID*dim_factor)**2) * (HL*dim_factor)
            elif shape == "Sphere":
                D  = st.number_input(f"Diameter ({dim_unit})", value=50.0, min_value=0.0)
                vol_m3 = np.pi/6 * (D*dim_factor)**3

            mass_kg = rho * vol_m3

        st.markdown("---")
        r1, r2, r3, r4, r5 = st.columns(5)
        r1.metric("Volume (m³)",  f"{vol_m3:.4e}")
        r2.metric("Volume (cm³)", f"{vol_m3*1e6:.4g}")
        r3.metric("Mass (kg)",    f"{mass_kg:.4g}")
        r4.metric("Mass (g)",     f"{mass_kg*1000:.4g}")
        r5.metric("Weight (N)",   f"{mass_kg*9.81:.4g}")

        # Weight pie: material vs "air reference"
        fig_pie = go.Figure(go.Indicator(
            mode="gauge+number",
            value=mass_kg,
            title={"text": f"Mass of {shape}<br><span style='font-size:0.8rem'>({calc_mat})</span>",
                   "font": {"family": "Rajdhani", "size": 16, "color": "#00c8ff"}},
            number={"suffix": " kg", "font": {"family": "Share Tech Mono", "color": "#00e5ff", "size": 28}},
            gauge={
                "axis": {"range": [0, max(mass_kg*2, 0.01)], "tickcolor": "#7fb3d3"},
                "bar":  {"color": "#00c8ff"},
                "bgcolor": "#0d2137",
                "bordercolor": "#1a5276",
                "steps": [
                    {"range": [0, mass_kg*0.5],  "color": "rgba(0,100,180,0.3)"},
                    {"range": [mass_kg*0.5, mass_kg], "color": "rgba(0,150,220,0.3)"}
                ],
            }
        ))
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#7fb3d3"),
            height=280,
            margin=dict(l=20, r=20, t=20, b=20),
        )
        st.plotly_chart(fig_pie, use_container_width=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div class="footer">
    ⚙️ Mechanical Unit Converter &nbsp;·&nbsp; M. Ahmed | Roll No: 25-ME-23 &nbsp;·&nbsp;
    University of Engineering &amp; Technology, Taxila &nbsp;·&nbsp; Department of Mechanical Engineering
</div>
""", unsafe_allow_html=True)
