#!/usr/bin/env python3
"""Aplikace pro zobrazení aktuálního počasí v Novém Jičíně (Open-Meteo API)."""

import urllib.request
import urllib.parse
import json
import sys
from datetime import datetime


def api_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "pocasi-app/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read().decode())


def geocoding(mesto):
    url = "https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode({
        "name": mesto, "count": 1, "language": "cs", "format": "json"
    })
    data = api_get(url)
    if not data.get("results"):
        raise ValueError(f"Město '{mesto}' nenalezeno.")
    r = data["results"][0]
    return r["latitude"], r["longitude"], r.get("name", mesto), r.get("country", "")


def ziskej_pocasi(lat, lon):
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current": ",".join([
            "temperature_2m", "apparent_temperature", "relative_humidity_2m",
            "weather_code", "wind_speed_10m", "wind_direction_10m",
            "precipitation", "visibility",
        ]),
        "daily": ",".join([
            "weather_code", "temperature_2m_max", "temperature_2m_min",
            "precipitation_sum", "wind_speed_10m_max",
        ]),
        "timezone": "Europe/Prague",
        "forecast_days": 3,
    })
    return api_get(f"https://api.open-meteo.com/v1/forecast?{params}")


WMO_POPIS = {
    0: "Jasno", 1: "Prevazne jasno", 2: "Castecna oblacnost", 3: "Zatazeno",
    45: "Mlha", 48: "Ledova mlha",
    51: "Lehke mrholeni", 53: "Mrholeni", 55: "Silne mrholeni",
    61: "Lehky dest", 63: "Dest", 65: "Silny dest",
    71: "Lehky snih", 73: "Snih", 75: "Silny snih",
    77: "Snehove krupky",
    80: "Lehke przeny", 81: "Przeny", 82: "Silne przeny",
    85: "Lehke snehove przeny", 86: "Silne snehove przeny",
    95: "Bourka", 96: "Bourka s krupobitim", 99: "Silna bourka s krupobitim",
}


def popis_pocasi(kod):
    return WMO_POPIS.get(kod, f"Kod {kod}")


def smer_vetru(stupne):
    smery = ["S", "SSV", "SV", "VSV", "V", "VJV", "JV", "JJV",
              "J", "JJZ", "JZ", "ZJZ", "Z", "ZSZ", "SZ", "SSZ"]
    return smery[round(int(stupne) / 22.5) % 16]


def zobraz(mesto, zeme, pocasi):
    c = pocasi["current"]
    d = pocasi["daily"]

    teplota = c["temperature_2m"]
    pocit = c["apparent_temperature"]
    vlhkost = c["relative_humidity_2m"]
    vitr = c["wind_speed_10m"]
    vitr_s = smer_vetru(c["wind_direction_10m"])
    srazky = c["precipitation"]
    viditelnost = c.get("visibility", "N/A")
    stav = popis_pocasi(c["weather_code"])

    if viditelnost != "N/A":
        viditelnost = f"{int(viditelnost) // 1000} km"

    print()
    print("=" * 52)
    print(f"   Pocasi v meste: {mesto}, {zeme}")
    print("=" * 52)
    print(f"   Stav:           {stav}")
    print(f"   Teplota:        {teplota} °C  (pocit {pocit} °C)")
    print(f"   Vlhkost:        {vlhkost} %")
    print(f"   Vitr:           {vitr} km/h  ({vitr_s})")
    print(f"   Srazky (1h):    {srazky} mm")
    print(f"   Viditelnost:    {viditelnost}")
    print()
    print("   Predpoved:")
    print("   " + "-" * 48)

    dny = ["Dnes", "Zitra", "Pozitri"]
    for i in range(len(d["time"])):
        datum = d["time"][i]
        stav_d = popis_pocasi(d["weather_code"][i])
        max_t = d["temperature_2m_max"][i]
        min_t = d["temperature_2m_min"][i]
        srazky_d = d["precipitation_sum"][i]
        label = dny[i] if i < len(dny) else datum
        print(f"   {label} ({datum}):  {min_t}/{max_t} °C  |  {stav_d}  |  {srazky_d} mm")

    print("=" * 52)
    print(f"   Zdroj: Open-Meteo.com  |  {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print("=" * 52)
    print()


if __name__ == "__main__":
    mesto = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Novy Jicin"
    print(f"\nNacitam pocasi pro: {mesto} ...")
    try:
        lat, lon, nazev, zeme = geocoding(mesto)
        pocasi = ziskej_pocasi(lat, lon)
        zobraz(nazev, zeme, pocasi)
    except urllib.error.URLError as e:
        print(f"Chyba site: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Chyba: {e}")
        sys.exit(1)
