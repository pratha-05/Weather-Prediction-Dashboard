import streamlit as st
import requests

from datetime import datetime, timedelta

def country_flag(country_code):
    return "".join(chr(127397 + ord(char)) for char in country_code.upper())
# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="centered"
)

# -----------------------------
# API KEY
# -----------------------------

API_KEY="your_actual_api_key"

# -----------------------------
# WEATHER ICON FUNCTION
# -----------------------------
def get_icon(condition):
    condition = condition.lower()

    if condition == "clear":
        return "☀️"
    elif condition == "clouds":
        return "☁️"
    elif condition == "rain":
        return "🌧️"
    elif condition == "drizzle":
        return "🌦️"
    elif condition == "thunderstorm":
        return "⛈️"
    elif condition == "snow":
        return "❄️"
    elif condition in ["mist", "fog", "haze"]:
        return "🌫️"
    else:
        return "🌍"

# -----------------------------
# TITLE
# -----------------------------
st.title("🌤️ Weather Dashboard")
st.caption("Simple • Clean • Real-Time Weather")

st.divider()

# -----------------------------
# INPUT
# -----------------------------
city = st.text_input(
    "Enter City Name",
    placeholder="Delhi"
)

search = st.button("Get Weather", use_container_width=True)

# -----------------------------
# WEATHER REQUEST
# -----------------------------
if search:

    if city.strip() == "":
        st.warning("Please enter a city name.")
        st.stop()

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        "&units=metric"
    )

    response = requests.get(url)

# -----------------------------
    # RESPONSE CHECK
    # -----------------------------
    if response.status_code != 200:
        try:
            error = response.json()["message"]
        except:
            error = "Unable to fetch weather."

        st.error(error.title())
        st.stop()

    data = response.json()

    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
    sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")

    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
    sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")
    # -----------------------------
    # EXTRACT DATA
    # -----------------------------
    city_name = data["name"]
    country = data["sys"]["country"]

    timezone = data["timezone"]

    local_time = (
        datetime.utcnow() + timedelta(seconds=timezone)
    ).strftime("%I:%M %p")

    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]

    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]

    
    


    wind = data["wind"]["speed"]
    visibility = data["visibility"] / 1000
    weather = data["weather"][0]["main"]
    description = data["weather"][0]["description"].title()

    icon = get_icon(weather)
    st.metric(
    label="👁️ Visibility",
    value=f"{visibility:.1f} km"
    )

    # -----------------------------
    # WEATHER SUMMARY
    # -----------------------------
    st.divider()

    flag = country_flag(country)

    st.subheader(f"{icon} {city_name}, {flag} {country}")

    st.metric(
        label="🌡️ Temperature",
        value=f"{temperature:.1f} °C",
        delta=f"Feels Like {feels_like:.1f} °C"
    )

    st.caption(description)

    st.divider()
    st.subheader("🌅 Sun Timings")

    col3, col4 = st.columns(2)

    with col3:
        st.metric("🌅 Sunrise", sunrise)

    with col4:
        st.metric("🌇 Sunset", sunset)




    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("💧 Humidity", f"{humidity}%")

    with col2:
        st.metric("💨 Wind", f"{wind:.1f} m/s")

    with col3:
        st.metric("🌡️ Feels Like", f"{feels_like:.1f}°C")

    with col4:
        st.metric("🧭 Pressure", f"{pressure} hPa")


    

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🌅 Sunrise", sunrise)

    with col2:
        st.metric("🌇 Sunset", sunset)

    st.divider()
    st.metric(
    label="🕒 Local Time",
    value=local_time
    )
    with st.expander("📋 Weather Details"):
        st.write(f"**City:** {city_name}")
        st.write(f"**Country:** {country}")
        st.write(f"**Weather:** {weather}")
        st.write(f"**Description:** {description}")
        st.write(f"**Temperature:** {temperature:.1f} °C")
        st.write(f"**Feels Like:** {feels_like:.1f} °C")
        st.write(f"**Humidity:** {humidity}%")
        st.write(f"**Pressure:** {pressure} hPa")
        st.write(f"**Wind Speed:** {wind:.1f} m/s")