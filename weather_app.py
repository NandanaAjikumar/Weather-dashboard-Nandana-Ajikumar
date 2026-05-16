import streamlit as st
import requests
import plotly.graph_objects as go
from datetime import datetime

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Weather Intelligence",
    page_icon="🌦",
    layout="wide"
)

# -----------------------------------
# CSS
# -----------------------------------
st.markdown("""
<style>

.main {
    background:
        radial-gradient(circle at top left, rgba(0,180,255,0.12), transparent 25%),
        radial-gradient(circle at top right, rgba(0,120,255,0.08), transparent 20%),
        linear-gradient(135deg, #030712, #081120, #0b1728);
    color: #e6f1ff;
    font-family: 'Segoe UI', sans-serif;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 1rem;
    max-width: 95%;
}

div[data-testid="stHorizontalBlock"] { gap: 1rem; }
.element-container { margin-bottom: 0.4rem; }

section[data-testid="stSidebar"] {
    background: rgba(5,10,20,0.95);
    border-right: 1px solid rgba(0,200,255,0.12);
}

.title {
    font-size: 46px;
    font-weight: 800;
    background: linear-gradient(90deg, #4cc9ff 0%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 6px;
}

.subtitle { color: #9bb3c9; font-size: 17px; margin-bottom: 18px; }

.live-tag {
    display: inline-flex;
    align-items: center;
    background: rgba(0,255,150,0.08);
    border: 1px solid rgba(0,255,150,0.25);
    color: #7dffbf;
    padding: 6px 14px;
    border-radius: 30px;
    font-size: 13px;
    margin-bottom: 18px;
    gap: 8px;
}

.live-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #7dffbf;
    flex-shrink: 0;
    animation: pulse 1.5s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%       { opacity: 0.4; transform: scale(0.75); }
}

/* KPI CARDS */
.kpi {
    background: rgba(10,18,38,0.85);
    padding: 22px 24px 20px;
    border-radius: 18px;
    border: 1px solid rgba(0,200,255,0.18);
    backdrop-filter: blur(14px);
    box-shadow: 0 4px 28px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.04);
    transition: all 0.3s ease;
    min-height: 148px;
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.kpi::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: var(--kpi-accent, linear-gradient(90deg, #4cc9ff, #818cf8));
    border-radius: 18px 18px 0 0;
}

.kpi::after {
    content: "";
    position: absolute;
    top: -30px; right: -30px;
    width: 90px; height: 90px;
    border-radius: 50%;
    background: var(--kpi-glow, rgba(76,201,255,0.07));
    pointer-events: none;
}

.kpi:hover {
    transform: translateY(-4px);
    border: 1px solid rgba(0,200,255,0.38);
    box-shadow: 0 14px 40px rgba(0,180,255,0.15), inset 0 1px 0 rgba(255,255,255,0.06);
}

.kpi-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 14px;
}

.kpi-label {
    color: #7a9ab8;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}

.kpi-icon {
    width: 36px; height: 36px;
    border-radius: 10px;
    background: var(--kpi-icon-bg, rgba(76,201,255,0.12));
    border: 1px solid var(--kpi-icon-border, rgba(76,201,255,0.2));
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    line-height: 1;
}

.kpi-value {
    font-size: 36px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
    line-height: 1;
}

.kpi-sub {
    font-size: 12px;
    color: #4a6a85;
    margin-top: 6px;
    font-weight: 500;
}

div[data-testid="stVerticalBlock"] > div:has(.section) {
    background: rgba(15,25,45,0.65);
    border-radius: 20px;
    padding: 24px;
    border: 1px solid rgba(0,200,255,0.14);
    backdrop-filter: blur(14px);
    box-shadow: 0 10px 35px rgba(0,0,0,0.25);
}

.section {
    color: #4cc9ff;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 2px;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.section::before {
    content: "";
    display: inline-block;
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #4cc9ff;
    opacity: 0.7;
    flex-shrink: 0;
}

.city-name {
    font-size: 30px;
    font-weight: 700;
    color: white;
    border-left: 3px solid #4cc9ff;
    padding-left: 12px;
}

.metric {
    font-size: 50px;
    font-weight: 800;
    color: white;
    margin-top: 10px;
    margin-bottom: 14px;
}

.mini-metric {
    background: rgba(76,201,255,0.05);
    border-left: 3px solid rgba(76,201,255,0.5);
    border-top: 1px solid rgba(255,255,255,0.04);
    border-right: 1px solid rgba(255,255,255,0.04);
    border-bottom: 1px solid rgba(255,255,255,0.04);
    padding: 14px;
    border-radius: 0 14px 14px 0;
    margin-top: 10px;
}

.stTextInput input {
    background-color: rgba(10,20,35,0.85);
    color: white;
    border-radius: 12px;
    border: 1px solid rgba(0,200,255,0.15);
}

.stButton button {
    background: linear-gradient(90deg, #0ea5e9, #38bdf8);
    border: none;
    border-radius: 12px;
    color: white;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton button:hover {
    box-shadow: 0 0 16px rgba(56,189,248,0.45);
    transform: translateY(-1px);
}

.js-plotly-plot { border-radius: 18px; overflow: hidden; }

/* COUNTRY INFO CARD */
.country-card {
    background: rgba(10,18,38,0.75);
    border: 1px solid rgba(130,100,255,0.22);
    border-radius: 16px;
    padding: 18px 20px;
    margin-top: 12px;
    backdrop-filter: blur(12px);
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}

.country-card .flag { font-size: 36px; line-height: 1; margin-bottom: 8px; }

.country-card .c-name {
    font-size: 15px;
    font-weight: 700;
    color: #c4b5fd;
    margin-bottom: 10px;
}

.country-card .c-row {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    font-size: 12px;
    color: #7a9ab8;
    margin-bottom: 6px;
    line-height: 1.4;
}

.country-card .c-row b { color: #a5c4de; min-width: 70px; }

.divider {
    height: 1px;
    border: none;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(0,200,255,0.25) 30%,
        rgba(0,200,255,0.25) 70%,
        transparent
    );
    margin: 24px 0;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# HELPERS
# -----------------------------------
def get_direction_label(deg):
    if deg is None:
        return "N/A"
    dirs   = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    arrows = ["↑", "↗", "→", "↘", "↓", "↙", "←", "↖"]
    ix = round(deg / 45) % 8
    return f"{deg}° {arrows[ix]} ({dirs[ix]})"


def weather_icon(temp):
    if temp is None:
        return "🌡"
    if temp >= 35:
        return "🔥"
    elif temp >= 28:
        return "☀️"
    elif temp >= 22:
        return "⛅"
    else:
        return "❄️"


def get_current_humidity(weather_data):
    """Extract the current hour's relative humidity from hourly data."""
    try:
        hourly     = weather_data.get("hourly", {})
        times      = hourly.get("time", [])
        humidities = hourly.get("relativehumidity_2m", [])
        now_str    = datetime.now().strftime("%Y-%m-%dT%H:00")
        if now_str in times:
            return humidities[times.index(now_str)]
        return humidities[0] if humidities else None
    except Exception:
        return None


# -----------------------------------
# API FUNCTIONS  (Deliverables 1, 2, 4)
# -----------------------------------
def get_coordinates(city, country_filter=""):
    """
    Deliverable 1 — Geocoding API.
    Converts city name → lat/lon.
    If country_filter is set, scans up to 10 results and prefers a country match;
    falls back to the top result if none match.
    """
    try:
        count = 10 if country_filter else 1
        res = requests.get(
            f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count={count}",
            timeout=8
        )
        res.raise_for_status()
        data = res.json()
        if "results" not in data or not data["results"]:
            return None
        if country_filter:
            for place in data["results"]:
                if place.get("country", "").lower() == country_filter.strip().lower():
                    return {"lat": place["latitude"], "lon": place["longitude"], "country": place.get("country", "")}
            # No match found — warn via return value
            return None
        first = data["results"][0]
        return {"lat": first["latitude"], "lon": first["longitude"], "country": first.get("country", "")}
    except Exception:
        return None


def get_weather(lat, lon):
    """
    Deliverables 2 & 3 — Open-Meteo forecast API.
    Fetches current weather, hourly humidity, and 7-day daily min/max.
    """
    try:
        res = requests.get(
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current_weather=true"
            f"&hourly=relativehumidity_2m"
            f"&daily=temperature_2m_max,temperature_2m_min"
            f"&timezone=auto",
            timeout=8
        )
        res.raise_for_status()
        return res.json()
    except Exception:
        return None


def get_country_info(country_name):
    """
    Deliverable 4 — REST Countries API.
    Returns flag emoji, official name, timezone(s), and currency for a country.
    """
    if not country_name:
        return None
    try:
        res = requests.get(
            f"https://restcountries.com/v3.1/name/{country_name}?fields=name,flags,timezones,currencies,capital",
            timeout=8
        )
        res.raise_for_status()
        data = res.json()
        if not data:
            return None
        c = data[0]
        currencies = c.get("currencies", {})
        currency_str = ", ".join(
            f"{v.get('name', k)} ({v.get('symbol', '')})"
            for k, v in currencies.items()
        )
        timezones = c.get("timezones", [])
        tz_str = ", ".join(timezones[:3])  # cap to 3 for display
        flags = c.get("flags", {})
        flag_url = flags.get("png") or flags.get("svg", "")
        flag_alt = flags.get("alt", f"Flag of {country_name}")
        return {
            "flag_url":  flag_url,
            "flag_alt":  flag_alt,
            "name":      c.get("name", {}).get("official", country_name),
            "timezone":  tz_str or "N/A",
            "currency":  currency_str or "N/A",
            "capital":   (c.get("capital") or ["N/A"])[0],
        }
    except Exception:
        return None


# -----------------------------------
# SIDEBAR
# -----------------------------------
st.sidebar.markdown("## 🌦 Weather Intelligence")
st.sidebar.caption("Real-time atmospheric monitoring")
st.sidebar.markdown("---")

cities_input = st.sidebar.text_input("Cities (comma-separated)", "", placeholder="e.g. London, Tokyo, New York")

st.sidebar.markdown("---")

use_country_filter = st.sidebar.checkbox("Filter by country", value=False)
country_filter = ""
if use_country_filter:
    country_filter = st.sidebar.text_input(
        "Country name",
        "India",
        help="Restricts geocoding to the given country. Useful when a city name is ambiguous (e.g. Delhi exists in India and the USA)."
    )

st.sidebar.markdown("---")
st.sidebar.info("""
    📌 Up to 5 cities
    📈 7-day forecast charts
    💧 Live humidity data
""")

# -----------------------------------
# HEADER
# -----------------------------------
st.markdown("<div class='title'>Weather Intelligence Dashboard</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>Multi-city atmospheric monitoring</div>",
    unsafe_allow_html=True
)
current_time = datetime.now().strftime("%d %b %Y • %I:%M %p")
st.markdown(
    f"<div class='live-tag'><span class='live-dot'></span>LIVE • Updated {current_time}</div>",
    unsafe_allow_html=True
)

# -----------------------------------
# FETCH DATA  (Deliverable 1 — API chaining with error handling)
# -----------------------------------
cities       = [c.strip() for c in cities_input.split(",") if c.strip()][:5]
temps_all    = []
valid_cities = []
data_store   = []
errors       = []

for city in cities:
    coord = get_coordinates(city, country_filter)
    if not coord:
        msg = f"Could not find **{city}** in **{country_filter}** — try disabling the country filter or checking the spelling." if country_filter else f"Could not find coordinates for **{city}** — check the city name."
        errors.append(msg)
        continue

    weather = get_weather(coord["lat"], coord["lon"])
    if not weather:
        errors.append(f"Weather data unavailable for **{city}** — please try again.")
        continue

    temp = weather.get("current_weather", {}).get("temperature")
    if temp is not None:
        temps_all.append(temp)
        valid_cities.append(city)

    country_info = get_country_info(coord.get("country", ""))
    data_store.append((city, weather, country_info))

for err in errors:
    st.warning(f"⚠️ {err}")

if not cities_input.strip():
    st.markdown("""
    <div style='text-align:center;padding:80px 20px;color:#4a6a85;'>
        <div style='font-size:64px;margin-bottom:16px;'>🌦</div>
        <div style='font-size:22px;font-weight:600;color:#7a9ab8;margin-bottom:8px;'>Enter cities to get started</div>
        <div style='font-size:15px;'>Type one or more city names in the sidebar, separated by commas.</div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# -----------------------------------
# KPI SECTION  (Deliverable 2 — summary stats)
# -----------------------------------
if temps_all:
    avg_temp     = round(sum(temps_all) / len(temps_all), 1)
    hottest_idx  = temps_all.index(max(temps_all))
    coolest_idx  = temps_all.index(min(temps_all))
    hottest      = valid_cities[hottest_idx]
    coolest      = valid_cities[coolest_idx]
    hottest_temp = max(temps_all)
    coolest_temp = min(temps_all)
else:
    avg_temp = hottest = coolest = hottest_temp = coolest_temp = "-"

k1, k2, k3, k4 = st.columns(4, gap="small")

with k1:
    st.markdown(f"""
    <div class='kpi' style='--kpi-accent:linear-gradient(90deg,#4cc9ff,#818cf8);
        --kpi-glow:rgba(76,201,255,0.07);--kpi-icon-bg:rgba(76,201,255,0.1);
        --kpi-icon-border:rgba(76,201,255,0.2);'>
        <div class='kpi-header'>
            <span class='kpi-label'>Cities Tracked</span>
            <span class='kpi-icon'>📍</span>
        </div>
        <div class='kpi-value'>{len(valid_cities)}</div>
        <div class='kpi-sub'>Active locations</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class='kpi' style='--kpi-accent:linear-gradient(90deg,#38bdf8,#4cc9ff);
        --kpi-glow:rgba(56,189,248,0.07);--kpi-icon-bg:rgba(56,189,248,0.1);
        --kpi-icon-border:rgba(56,189,248,0.2);'>
        <div class='kpi-header'>
            <span class='kpi-label'>Average Temp</span>
            <span class='kpi-icon'>🌡</span>
        </div>
        <div class='kpi-value'>{avg_temp}°C</div>
        <div class='kpi-sub'>Across all cities</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class='kpi' style='--kpi-accent:linear-gradient(90deg,#f59e0b,#fb923c);
        --kpi-glow:rgba(245,158,11,0.08);--kpi-icon-bg:rgba(245,158,11,0.1);
        --kpi-icon-border:rgba(245,158,11,0.25);'>
        <div class='kpi-header'>
            <span class='kpi-label'>Hottest City</span>
            <span class='kpi-icon'>🔥</span>
        </div>
        <div class='kpi-value' style='color:#fbbf24;font-size:28px;letter-spacing:-0.5px;'>{hottest}</div>
        <div class='kpi-sub' style='color:#92400e;'>{hottest_temp}°C right now</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class='kpi' style='--kpi-accent:linear-gradient(90deg,#818cf8,#93c5fd);
        --kpi-glow:rgba(147,197,253,0.07);--kpi-icon-bg:rgba(147,197,253,0.1);
        --kpi-icon-border:rgba(147,197,253,0.22);'>
        <div class='kpi-header'>
            <span class='kpi-label'>Coolest City</span>
            <span class='kpi-icon'>❄️</span>
        </div>
        <div class='kpi-value' style='color:#93c5fd;font-size:28px;letter-spacing:-0.5px;'>{coolest}</div>
        <div class='kpi-sub' style='color:#1e3a5f;'>{coolest_temp}°C right now</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

# -----------------------------------
# PER-CITY PANELS  (Deliverables 2 & 3)
# -----------------------------------
for city, weather, country_info in data_store:

    current   = weather.get("current_weather", {})
    temp      = current.get("temperature")
    windspeed = current.get("windspeed")
    winddir   = current.get("winddirection")
    humidity  = get_current_humidity(weather)   # Deliverable 2 — humidity
    icon      = weather_icon(temp)

    col1, col2 = st.columns([0.9, 1.5], gap="small")

    # LEFT — current conditions
    with col1:
        with st.container():
            st.markdown("<div class='section'>LIVE CONDITIONS</div>", unsafe_allow_html=True)

            # Deliverable 4 — Country info enrichment (top of card)
            if country_info:
                flag_html = (
                    f"<img src='{country_info['flag_url']}' alt='{country_info['flag_alt']}' "
                    f"style='width:48px;height:auto;border-radius:4px;border:1px solid rgba(255,255,255,0.15);display:inline-block;vertical-align:middle;margin-right:10px;'>"
                    if country_info.get("flag_url") else ""
                )
                st.markdown(f"""
                <div class='country-card' style='margin-top:0;margin-bottom:14px;'>
                    <div style='display:flex;align-items:center;gap:10px;margin-bottom:8px;'>
                        {flag_html}
                        <div class='c-name' style='margin-bottom:0;'>{country_info['name']}</div>
                    </div>
                    <div class='c-row'><b>🏙 Capital</b> {country_info['capital']}</div>
                    <div class='c-row'><b>🕐 Timezone</b> {country_info['timezone']}</div>
                    <div class='c-row'><b>💱 Currency</b> {country_info['currency']}</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"<div class='city-name'>{icon} {city}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='metric'>{temp}°C</div>", unsafe_allow_html=True)

            st.markdown(f"""
            <div class='mini-metric'>💨 <b>Wind Speed</b><br>{windspeed} km/h</div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class='mini-metric'>🧭 <b>Wind Direction</b><br>{get_direction_label(winddir)}</div>
            """, unsafe_allow_html=True)

            humidity_display = f"{humidity}%" if humidity is not None else "N/A"
            st.markdown(f"""
            <div class='mini-metric'>💧 <b>Humidity</b><br>{humidity_display}</div>
            """, unsafe_allow_html=True)

    # RIGHT — 7-day forecast chart  (Deliverable 3)
    with col2:
        with st.container():
            st.markdown("<div class='section'>7-DAY FORECAST</div>", unsafe_allow_html=True)

            daily     = weather.get("daily", {})
            max_temps = daily.get("temperature_2m_max", [])
            min_temps = daily.get("temperature_2m_min", [])
            dates     = daily.get("time", [])

            if max_temps and dates:
                fig = go.Figure()

                fig.add_trace(go.Scatter(
                    x=dates, y=max_temps,
                    mode='lines+markers', name='Max Temp',
                    line=dict(color='#4cc9ff', width=4, shape='spline'),
                    marker=dict(size=8),
                    fill='tozeroy', fillcolor='rgba(76,201,255,0.08)'
                ))

                fig.add_trace(go.Scatter(
                    x=dates, y=min_temps,
                    mode='lines+markers', name='Min Temp',
                    line=dict(color='#90cdf4', width=2, dash='dot'),
                    marker=dict(size=5)
                ))

                fig.update_layout(
                    template="plotly_dark", height=360,
                    margin=dict(l=10, r=10, t=10, b=10),
                    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                    hovermode="x unified",
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                    xaxis=dict(showgrid=False, tickfont=dict(color="#bcd0e5")),
                    yaxis=dict(
                        title="Temp (°C)",
                        gridcolor='rgba(255,255,255,0.08)',
                        zeroline=False,
                        tickfont=dict(color="#bcd0e5")
                    )
                )

                st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

                import streamlit.components.v1 as components

                # --- 7-day heat tile cards ---
                day_labels = [datetime.strptime(d, "%Y-%m-%d").strftime("%a, %b %d") for d in dates]
                global_min = min(min_temps)
                global_max = max(max_temps)
                temp_range = global_max - global_min if global_max != global_min else 1

                def temp_to_color(t):
                    # cool blue → teal → amber → hot orange based on normalised temp
                    ratio = (t - global_min) / temp_range
                    if ratio < 0.33:
                        return f"rgba(56,189,248,{0.15 + ratio*0.3})"
                    elif ratio < 0.66:
                        return f"rgba(34,211,180,{0.18 + ratio*0.2})"
                    else:
                        return f"rgba(251,146,60,{0.18 + ratio*0.25})"

                def temp_to_border(t):
                    ratio = (t - global_min) / temp_range
                    if ratio < 0.33:   return "#38bdf8"
                    elif ratio < 0.66: return "#22d3b4"
                    else:              return "#fb923c"

                def temp_icon(t):
                    if t >= 35: return "🔥"
                    elif t >= 30: return "☀️"
                    elif t >= 24: return "⛅"
                    elif t >= 18: return "🌤"
                    elif t >= 12: return "🌥"
                    else: return "❄️"

                tiles_html = ""
                for label, hi, lo in zip(day_labels, max_temps, min_temps):
                    diff  = round(hi - lo, 1)
                    bg    = temp_to_color(hi)
                    bdr   = temp_to_border(hi)
                    icon  = temp_icon(hi)
                    day_short, date_short = label.split(", ")
                    tiles_html += f"""
                    <div style="background:{bg};border:1px solid {bdr};border-radius:14px;
                        padding:14px 10px;text-align:center;flex:1;min-width:0;
                        display:flex;flex-direction:column;gap:4px;align-items:center;">
                        <div style="font-size:10px;font-weight:700;letter-spacing:1px;color:#9bb3c9;">{day_short.upper()}</div>
                        <div style="font-size:11px;color:#6a8aa8;">{date_short}</div>
                        <div style="font-size:26px;line-height:1.2;margin:4px 0;">{icon}</div>
                        <div style="font-size:18px;font-weight:800;color:#fff;">{hi}&deg;</div>
                        <div style="font-size:12px;color:#6a9ab8;">{lo}&deg;</div>
                        <div style="margin-top:4px;font-size:10px;color:{bdr};font-weight:600;
                            background:rgba(0,0,0,0.25);border-radius:20px;padding:2px 8px;">
                            &Delta;{diff}&deg;
                        </div>
                    </div>"""

                components.html(f"""
                <div style="font-family:'Segoe UI',sans-serif;padding:4px 0;">
                    <div style="font-size:11px;font-weight:600;letter-spacing:1.5px;color:#4cc9ff;margin-bottom:10px;">
                        7-DAY TEMPERATURE OVERVIEW
                    </div>
                    <div style="display:flex;gap:8px;">
                        {tiles_html}
                    </div>
                </div>
                """, height=200)

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

# -----------------------------------
# SUMMARY INSIGHTS
# -----------------------------------
if temps_all:
    with st.container():
        st.markdown("<div class='section'>WEATHER INSIGHTS</div>", unsafe_allow_html=True)
        st.info(
            f"🌍 Monitoring **{len(valid_cities)}** {'city' if len(valid_cities)==1 else 'cities'} "
            f"— average temperature is **{avg_temp}°C**.\n\n"
            f"🔥 **{hottest}** is the hottest at **{hottest_temp}°C**.\n\n"
            f"❄️ **{coolest}** has the coolest conditions at **{coolest_temp}°C**.\n\n"
            f"📈 Forecast patterns indicate moderate fluctuations throughout the upcoming week."
        )