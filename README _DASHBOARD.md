# Weather Intelligence Dashboard

A multi-city weather monitoring dashboard built with Python and Streamlit, integrating three public REST APIs to deliver real-time conditions, 7-day forecasts, and country enrichment data — all with no API key required.

---

## Features

- **City search with API chaining** — geocoding → weather fetch, with graceful error handling
- **Multi-city dashboard** — monitor up to 5 cities simultaneously with live temp, wind, and humidity
- **7-day forecast chart** — interactive Plotly line chart showing daily max/min temperatures
- **Heat tile overview** — colour-coded daily cards (cool blue → hot orange) with weather icons and  spread
- **Country info enrichment** — flag image, official country name, capital, timezone, and currency per city
- **Optional country filter** — disambiguate cities that exist in multiple countries (e.g. Delhi, IN vs Delhi, USA)
- **Empty state** — clean prompt when no cities are entered; no stale defaults on load

---

## APIs Used

### 1. Open-Meteo Geocoding
**Endpoint:** `https://geocoding-api.open-meteo.com/v1/search`  
**Purpose:** Converts a city name into latitude and longitude coordinates.  
**Key parameters:**
| Parameter | Description |
|-----------|-------------|
| `name` | City name to search |
| `count` | Number of results to return (1 normally, 10 when country filtering) |

**No API key required.**

---

### 2. Open-Meteo Forecast
**Endpoint:** `https://api.open-meteo.com/v1/forecast`  
**Purpose:** Fetches current weather conditions, hourly humidity, and a 7-day daily forecast.  
**Key parameters:**
| Parameter | Description |
|-----------|-------------|
| `latitude` / `longitude` | Coordinates from geocoding step |
| `current_weather` | Returns live temperature, wind speed, and wind direction |
| `hourly=relativehumidity_2m` | Hourly relative humidity (current hour extracted at runtime) |
| `daily=temperature_2m_max,temperature_2m_min` | 7-day daily high and low temperatures |
| `timezone=auto` | Automatically resolves timezone from coordinates |

**No API key required.**

---

### 3. REST Countries
**Endpoint:** `https://restcountries.com/v3.1/name/{country}`  
**Purpose:** Enriches each city with country-level metadata.  
**Fields requested:** `name`, `flags`, `timezones`, `currencies`, `capital`  
**Returns:**
- Official country name
- Flag image (PNG URL)
- Capital city
- Timezone(s) (up to 3 shown)
- Currency name and symbol

**No API key required.**

---

## API Chaining Flow

```
User enters city name
        
        ▼
[1] Open-Meteo Geocoding
    city name → lat, lon, country
        
        ▶ [2] Open-Meteo Forecast
                lat, lon → current weather + 7-day forecast
        
        ▶ [3] REST Countries
                 country name → flag, timezone, currency, capital
```

---

## Libraries Used

| Library | Purpose |
|---------|---------|
| `streamlit` | Web UI framework — sidebar, layout, widgets |
| `requests` | HTTP calls to all three REST APIs |
| `plotly` (`graph_objects`) | Interactive 7-day forecast line chart |
| `streamlit.components.v1` | Raw HTML rendering for the heat tile cards (bypasses Streamlit's HTML sanitiser) |
| `datetime` | Date formatting for forecast labels and current humidity lookup |

---

## Running the App

### Prerequisites
```bash
pip install streamlit requests plotly
```

### Launch
```bash
streamlit run weather_app.py
```

Then open `http://localhost:8501` in your browser.

---

## Project Structure

```
weather_app.py   ← Single-file Streamlit app
README.md        ← This file
```

---

## Challenges Faced

### 1. Streamlit HTML sanitisation
`st.markdown(..., unsafe_allow_html=True)` strips CSS properties like `display:flex` and `linear-gradient` even when the flag is set. Resolved by switching to `st.components.v1.html()`, which renders inside an iframe and bypasses the sanitiser entirely.

### 2. Country flag field vs flags field
The REST Countries API exposes two separate fields: `flag` (a Unicode emoji, e.g. ) and `flags` (an object with `.png` and `.svg` image URLs). Initially the wrong field (`flag`) was used, which rendered as a small emoji rather than an actual image. Fixed by requesting `flags` and rendering with an `<img>` tag.

### 3. Ambiguous city names
City names like "Delhi" or "London" exist in multiple countries. Solved by fetching up to 10 geocoding results and filtering by country name when the optional country filter is enabled in the sidebar.

### 4. Current humidity from hourly data
Open-Meteo does not return humidity in the `current_weather` object. It is available only in the `hourly` array. The current hour's value is extracted by matching the current timestamp (`YYYY-MM-DDTHH:00`) against the hourly time array, with a fallback to the first available value.

### 5. Timezone display for large countries
Countries like the USA or Russia return dozens of timezones. The display is capped at 3 to avoid overflowing the country info card.

---

## Notes

- All APIs are **free and require no registration or API key**.
- Data refreshes on every Streamlit re-run (page interaction or manual refresh).
- Up to **5 cities** can be monitored simultaneously.
- City names are entered comma-separated in the sidebar (e.g. `London, Tokyo, New York`).
