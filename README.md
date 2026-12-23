# Smart home in openHAB

One place to control a whole house. The air conditioning, solar panels, dishwasher, TVs, boiler and printer each had their own app. This is the configuration that brought them together in [openHAB](https://www.openhab.org), running on a Raspberry Pi in a family house.

It was the practical part of my bachelor's thesis in software engineering at Tomas Bata University in Zlín (2025). Comments and labels are in Czech.

<table>
  <tr>
    <td align="center"><img src="images/solar.webp" width="260" alt="Solar panels on a phone: power, battery, consumption and today's production"></td>
    <td align="center"><img src="images/room.webp" width="260" alt="Controls of one room on a phone: printer, temperature, TV and air conditioning"></td>
  </tr>
  <tr>
    <td>Solar panels, battery and consumption at a glance</td>
    <td>Everything in one room on one page</td>
  </tr>
</table>

## What it does

- **Solar panels:** a Python script reads the GoodWe inverter every 30 seconds. A widget shows the power, battery, consumption and today's production.
- **Electricity price:** loaded every hour from the supplier's API.
- **Air conditioning:** three units with power, mode, temperature and fan speed.
- **Dishwasher:** won't start with the door open, and sends a message when it goes offline.
- **Boiler:** temperature and a switch, through SmartThings.
- **Printer:** toner levels and page counts.

## Temperature station

<img src="images/temperature-station.webp" width="640" alt="A white box with a display and a blue button, connected to a temperature probe">

A small box I designed and 3D-printed. It sends the temperature over Wi-Fi every 30 seconds, and a press of the button lights up the display for 10 seconds.

| Part | Pin |
| --- | --- |
| NodeMCU with ESP8266 | |
| DS18B20 temperature probe | D2 |
| 0.96" OLED display, SSD1306 | D4 (SDA), D1 (SCL) |
| Button | D7 |

The [configuration](temperature-station/temperature-station.yaml) is for [ESPHome](https://esphome.io). GitHub shows the [box](temperature-station/box.stl) and the [lid](temperature-station/lid.stl) in 3D.

## Using it

1. Copy the folders from `openhab` to `/etc/openhab`. Add the widget in **Developer Tools → Widgets**.
2. Install the add-ons Exec, HTTP, Gree and HP Printer, the transformations JSONPath and Map, and [ESPHome](https://github.com/seime/openhab-esphome) from the community marketplace.
3. Install the Python packages `goodwe`, `requests` and `pytz`.
4. Fill in your own values:

| Where | What |
| --- | --- |
| `scripts/goodwejson.py` | `IP_ADRESA_MENICE`, the inverter's IP address |
| `scripts/electree_price.py` | `EAN`, your supply point number |
| `things/klimaP1` to `P3`, `things/hpPrint` | IP addresses of the devices |
| `things/boiler_*` | `IDZarizeni` and `VYGENEROVANY_TOKEN` from SmartThings |
| `rules/dishwasher`, `rules/offline_state` | your openHAB Cloud e-mail |

For the temperature station, put `Roboto-Black.ttf` next to the configuration and create `secrets.yaml` with `wifi_ssid`, `wifi_password`, `fallback_password`, `ota_password` and `api_key`. Make the key with `openssl rand -base64 32` and enter the same one in openHAB.

The dishwasher and the TVs were added in openHAB's web interface, so their devices aren't in these files.

## Known limits

- A SmartThings token works for only 24 hours, so the boiler needs a new one every day.
- Private names and addresses were removed from this copy. The air conditioning and the temperature station were also updated for current versions of openHAB and ESPHome. I haven't run this exact copy at home.

---

Made by [Libor Výleta](https://liborvyleta.github.io)
