#!/usr/bin/env python3
import json
import urllib.request

API_URL = "https://wheretheiss.at"

def fetch_iss_data() -> dict:
    req = urllib.request.Request(API_URL, headers={"User-Agent": "DebianDataLabCLI/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))

def render_ascii_map(lat: float, lon: float):
    width, height = 60, 16
    # Map latitude (-90..90) and longitude (-180..180) to terminal grid coordinates
    x = int((lon + 180.0) / 360.0 * (width - 1))
    y = int((90.0 - lat) / 180.0 * (height - 1))

    print("+" + "-" * width + "+")
    for row in range(height):
        line = [" "] * width
        if row == height // 2:
            line = ["-"] * width  # Equator line
        if row == y:
            line[x] = "@"
        print("|" + "".join(line) + "|")
    print("+" + "-" * width + "+")

def main():
    print("Fetching live telemetry from International Space Station (NORAD 25544)...\n")
    data = fetch_iss_data()
    lat = float(data["latitude"])
    lon = float(data["longitude"])
    alt = float(data["altitude"])
    vel = float(data["velocity"])

    print(f"Latitude : {lat:>8.4f}°   |   Longitude : {lon:>9.4f}°")
    print(f"Altitude : {alt:>8.2f} km |   Velocity  : {vel:>9.2f} km/h\n")
    render_ascii_map(lat, lon)
    print("  (@ = Current ISS Position | --- = Equator)")

if __name__ == "__main__":
    main()

