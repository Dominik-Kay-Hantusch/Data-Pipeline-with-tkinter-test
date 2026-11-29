import os
import sys
from datetime import datetime
import pandas as pd
import requests

print("Skript 2 gestartet! Empfangene Daten:", sys.argv[1], sys.argv[2], sys.argv[3])

target_ordner = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(target_ordner, "wetter.csv")

stadt = sys.argv[1]
lat = sys.argv[2]
lon = sys.argv[3]
api_key = "63ccb68c23a3351bb99459b2533c72dd"

url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={api_key}&units=metric&lang=de"
response = requests.get(url)
daten = response.json()

if response.status_code != 200 or "list" not in daten:
    print(f"Fehler bei der Wetter-API für {stadt}: {daten}")
    sys.exit(1)

abrufzeit = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
wetter_liste = []

for eintrag in daten["list"]:
    wetter_liste.append(
        {
            "city": stadt,
            "forecast_time": eintrag["dt_txt"],
            "temperature": eintrag["main"]["temp"],
            "feels_like": eintrag["main"]["feels_like"],
            "humidity": eintrag["main"]["humidity"],
            "weather": eintrag["weather"][0]["description"],
            "wind_speed": eintrag["wind"]["speed"],
            "rain_3h": (eintrag.get("rain") or {}).get("3h", 0),
            "retrieved_at": abrufzeit,
        }
    )

wetter_df = pd.DataFrame(wetter_liste)
print(wetter_df.head())

if os.path.exists(file_path) == True:
    wetter_df.to_csv(file_path, mode="a", index=False, encoding="utf-8", header=False)
    print(f"Aktueller Speicherort: {file_path}")
elif os.path.exists(file_path) == False:
    wetter_df.to_csv(file_path, mode="a", index=False, encoding="utf-8", header=True)
    print(f"Aktueller Speicherort: {file_path}")
else:
    print("Failure. Error regarding functionality of wetter.csv. Please check manually!")
    print(f"Aktueller Speicherort: {file_path}")