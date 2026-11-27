#!/usr/bin/env python3
import json
import ssl
import urllib.error
import urllib.request

# Open-Meteo free public weather API (coordinates for Rome, GA)
API_URL = (
    "https://open-meteo.com"
    "?latitude=34.257&longitude=-85.1647"
    "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    "&hourly=temperature_2m&forecast_days=1"
    "&temperature_unit=fahrenheit&wind_speed_unit=mph"
)

def fetch_weather() -> dict:
    req = urllib.request.Request(API_URL, headers={"User-Agent": "DataLabCLI/1.0"})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=10, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8"))

def draw_bar(temp_f: float) -> str:
    # Scale 20°F..100°F across a 24-character ASCII bar
    clamped = max(20.0, min(100.0, temp_f))
    filled = int((clamped - 20.0) / 80.0 * 24)
    return "[" + "#" * filled + "-" * (24 - filled) + "]"

def main():
    print("Fetching live atmospheric telemetry from Open-Meteo API...\n")
    try:
        data = fetch_weather()
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
        print(f"Network/API notice: Could not reach Open-Meteo ({err}).")
        print("Check your internet connection and try again.")
        return

    current = data.get("current", {})
    temp = current.get("temperature_2m", 0.0)
    humidity = current.get("relative_humidity_2m", 0)
    wind = current.get("wind_speed_10m", 0.0)

    print("==================================================")
    print("  LIVE ATMOSPHERIC TELEMETRY (Rome, GA)")
    print("==================================================")
    print(f"  Temperature : {temp:.1f} °F")
    print(f"  Humidity    : {humidity}%")
    print(f"  Wind Speed  : {wind:.1f} mph\n")

    hourly = data.get("hourly", {})
    times = hourly.get("time", [])
    temps = hourly.get("temperature_2m", [])

    print("24-Hour Temperature Trend (Every 3 Hours):")
    for i in range(0, min(len(times), 24), 3):
        hour_label = times[i].split("T")[1]
        t_val = float(temps[i])
        print(f"  {hour_label} | {draw_bar(t_val)} {t_val:>5.1f} °F")

if __name__ == "__main__":
    main()

