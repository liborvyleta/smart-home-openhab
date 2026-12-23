import asyncio
import goodwe

async def get_runtime_data():
    ip_address = 'IP_ADRESA_MENICE'
    sensors = [
    "ppv",               # Výkon fotovoltaiky (W)
    "pbattery1",         # Výkon baterie (W) - = nabíjení, + = vybíjení
    "battery_mode",      # 1 = pohotovostní režim, 2 = vybíjení, 3 = nabíjení
    "battery_soc",       # Stav nabití baterie (%)
    "active_power",      # Výkon do/z sítě (W): - = nákup, + = prodej
    "grid_in_out",       # 1 = prodej (export do sítě), 2 = nákup (import ze sítě)
    "house_consumption", # Spotřeba domácnosti (W)
    "e_day",             # Dnešní výroba FV elektrárny (kWh)
    "e_total",           # Celková výroba FV elektrárny (kWh)
    "meter_e_total_exp", # Celková prodaná (exportovaná) energie (kWh)
    "meter_e_total_imp"  # Celková nakoupená (importovaná) energie (kWh)
    ]

    inverter = await goodwe.connect(ip_address)
    runtime_data = await inverter.read_runtime_data()
    print(f'{{')
    for sensor in inverter.sensors():
        if sensor.id_ in runtime_data:
            if sensor.id_ in sensors:
                print(f'"{sensor.id_}": {runtime_data[sensor.id_]},')
    print(f'"end": 0')
    print(f"}}")

asyncio.run(get_runtime_data())
