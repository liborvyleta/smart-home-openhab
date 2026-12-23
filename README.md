# Smart home in openHAB

One place to control a whole house. The TVs, air conditioning, dishwasher, boiler, solar panels and printer each had their own app. I brought them together in openHAB, running on a Raspberry Pi in a family house.

[openHAB](https://www.openhab.org) is a free, open-source smart home platform developed by its community. The platform and its phone app aren't my work. This repository is what I built on top of it: the setup of the devices, the pages you see in the app, the rules and scripts, and a temperature station.

![Five phone screens: a bedroom, the living room and kitchen, solar energy charts, the boiler and a solar overview](images/overview.webp)

It was the practical part of my bachelor's thesis in software engineering at Tomas Bata University in Zlín (2025). The interface is in Czech.

## See it work

**Turn on the air conditioning from the phone.** The unit lights up, opens and follows the new temperature.

![On the left the air conditioning is switched on in the app, on the right the real unit starts](images/air-conditioning.webp)

**Try to start the dishwasher with the door open.** The home switches it off again and tells you why.

![An open dishwasher next to the app with the message that it wasn't turned on because the door is open](images/dishwasher-door.webp)

## What it controls

![Solar panels with today's production and a chart, next to the battery with its charge level and a chart](images/energy.webp)

![Dishwasher controls with the program and remaining time, next to the boiler with its temperature chart](images/dishwasher-boiler.webp)

![TV controls with volume, mute and the current channel, next to the printer with its toner levels](images/tv-printer.webp)

There are also three air conditioning units, the current electricity price, the consumption of the house and temperatures from my own sensor.

## How it's connected

![The phone talks to openHAB on a Raspberry Pi. openHAB controls the TVs, air conditioning, dishwasher and boiler, and reads the solar panels, electricity price, printer and temperature station.](images/connections.webp)

On its own, the home:

- keeps the dishwasher off while the door is open,
- sends a message when the dishwasher goes offline,
- reads the solar inverter every 30 seconds and the electricity price every hour,
- keeps a history for the charts.

## Temperature station

<img src="images/temperature-station.webp" width="420" alt="A white box with a display and a blue button, connected to a temperature probe">

A small box I designed and 3D-printed. It sends the temperature over Wi-Fi every 30 seconds, and a press of the button lights up the display for 10 seconds. GitHub shows the [box](temperature-station/box.stl) and the [lid](temperature-station/lid.stl) in 3D.

<details>
<summary>Parts and wiring</summary>

- **Board:** NodeMCU with ESP8266
- **DS18B20 temperature probe:** D2
- **0.96" OLED display, SSD1306:** D4 (SDA) and D1 (SCL)
- **Button:** D7

The [configuration](temperature-station/temperature-station.yaml) is for [ESPHome](https://esphome.io). Put `Roboto-Black.ttf` next to it and create `secrets.yaml` with `wifi_ssid`, `wifi_password`, `fallback_password`, `ota_password` and `api_key`. Make the key with `openssl rand -base64 32` and enter the same one in openHAB.

</details>

## Using it

1. Copy the folders from `openhab` to `/etc/openhab`. The interface is in [`sitemaps/home.sitemap`](openhab/sitemaps/home.sitemap). Add the solar widget in **Developer Tools → Widgets**.
2. Install the add-ons Exec, HTTP, Gree, HP Printer, Home Connect and openHAB Cloud Connector, and the transformations JSONPath and Map. Sony and [ESPHome](https://github.com/seime/openhab-esphome) come from the openHAB community.
3. Install the Python packages `goodwe`, `requests` and `pytz`.
4. Add the dishwasher, the TV and the temperature station in openHAB's web interface, and name their items as in `home.sitemap`.
5. Fill in your own values:
   - `scripts/goodwejson.py`: the inverter's IP address instead of `IP_ADRESA_MENICE`
   - `scripts/electree_price.py`: your supply point number in `EAN`
   - `things/klimaP1` to `klimaP3` and `things/hpPrint`: IP addresses of the devices
   - `things/boiler_*`: `IDZarizeni` and `VYGENEROVANY_TOKEN` from SmartThings
   - `rules/dishwasher` and `rules/offline_state`: your openHAB Cloud e-mail

## Known limits

- A SmartThings token works for only 24 hours, so the boiler needs a new one every day.
- The boiler's 10:00 timer from the picture isn't in these files.
- Private names and addresses were removed, and the separate pages from the pictures are joined into one interface. openHAB 4.3 loads these files without errors, but I haven't run this exact copy with the real devices.

---

Set up and documented by [Libor Výleta](https://liborvyleta.github.io). Not affiliated with the openHAB project.
