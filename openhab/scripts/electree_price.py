import requests
from datetime import datetime
import pytz

# Cislo EANU
EAN = "EAN"

# URL pro Electree API
url = f"https://api.electree.cz/{EAN}/prices"
response = requests.get(url)


if response.status_code != 200:
    print("CHYBA")
    exit(0)

data = response.json()

# Aktuální čas zaokrouhlený na celou hodinu ve formátu JSON
now = datetime.now(pytz.timezone("Europe/Prague")).replace(minute=0, second=0, microsecond=0)
formatted_time = now.strftime("%Y-%m-%d, %H:%M:%S")

# Najdi cenu pro aktuální hodinu
for entry in data:
    if entry["timeLocalStart"] == formatted_time:
        cena_czk_mwh = entry["priceCZK"]
        cena_czk_kwh = cena_czk_mwh / 1000
        print(f"{cena_czk_kwh:.2f}")
        break
else:
    print("Cena pro aktuální čas nebyla nalezena.")
