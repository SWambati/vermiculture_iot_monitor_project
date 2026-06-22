import dht, machine, time, ujson, urequests
from machine import Pin, ADC

# ─── Firebase config ───
FIREBASE_URL = "https://vermiculture-monitor-default-rtdb.firebaseio.com"
DEVICE_ID = "bed_01_group4e"

# ─── Sensor pins ───
DHT_PIN = 4           # DHT22 -> IO4
MOISTURE_PIN = 34     # Capacitive soil moisture -> IO34 (analog)
PH_PIN = 35           # Gravity analog pH sensor -> IO35 (analog)

# ─── pH calibration (Gravity Analog pH Sensor) ───
# The Gravity board outputs roughly 1.5V at pH 7, decreasing as pH rises
# and increasing as pH drops, but the exact slope varies per probe.
# Do a proper 2-point calibration with pH 4.0 and pH 7.0 buffer solutions:
#   1. Dip probe in pH 7.0 buffer, note the voltage -> set PH_VOLTAGE_AT_PH7
#   2. Dip probe in pH 4.0 buffer, note the voltage -> call it v4
#   3. PH_SLOPE = (4.0 - 7.0) / (v4 - PH_VOLTAGE_AT_PH7)
PH_VOLTAGE_AT_PH7 = 1.50
PH_SLOPE = -5.70   # placeholder - recalibrate with buffer solutions!

# ─── Sensor setup ───
dht_sensor = dht.DHT22(machine.Pin(DHT_PIN))   # change to DHT11 if yours is blue

moisture_adc = ADC(Pin(MOISTURE_PIN))
moisture_adc.atten(ADC.ATTN_11DB)

ph_adc = ADC(Pin(PH_PIN))
ph_adc.atten(ADC.ATTN_11DB)


def read_sensors():
    readings = {}

    # DHT22 - air temperature + humidity
    try:
        dht_sensor.measure()
        readings["air_temp"] = dht_sensor.temperature()
        readings["humidity"] = dht_sensor.humidity()
    except Exception as e:
        print("DHT22 error:", e)
        readings["air_temp"] = None
        readings["humidity"] = None

    # Capacitive soil moisture sensor - analog
    try:
        raw = moisture_adc.read()
        readings["moisture_pct"] = round(100 - (raw / 4095 * 100), 1)
        readings["moisture_raw"] = raw
    except Exception as e:
        print("Moisture sensor error:", e)
        readings["moisture_pct"] = None
        readings["moisture_raw"] = None

    # Gravity analog pH sensor
    try:
        raw_ph = ph_adc.read()
        voltage = (raw_ph / 4095) * 3.3
        ph_value = 7.0 + (voltage - PH_VOLTAGE_AT_PH7) * PH_SLOPE
        readings["ph"] = round(ph_value, 2)
        readings["ph_raw"] = raw_ph
        readings["ph_voltage"] = round(voltage, 3)
    except Exception as e:
        print("pH sensor error:", e)
        readings["ph"] = None
        readings["ph_raw"] = None

    return readings


def send_to_firebase(data):
    url = FIREBASE_URL + "/readings/" + DEVICE_ID + ".json"
    headers = {"Content-Type": "application/json"}
    try:
        response = urequests.put(url, data=ujson.dumps(data), headers=headers)
        print("Firebase response:", response.status_code)
        response.close()
        return True
    except Exception as e:
        print("Firebase send error:", e)
        return False


def log_history(data):
    url = FIREBASE_URL + "/history/" + DEVICE_ID + ".json"
    headers = {"Content-Type": "application/json"}
    try:
        response = urequests.post(url, data=ujson.dumps(data), headers=headers)
        response.close()
    except Exception as e:
        print("History log error:", e)


# ─── Main loop ───
count = 0
while True:
    data = read_sensors()
    data["device"] = DEVICE_ID
    data["uptime_s"] = time.time()

    print("[#{}] Readings -> {}".format(count, data))

    if send_to_firebase(data):
        log_history(data)
        print("[#{}] Sent to Firebase OK".format(count))
    else:
        print("[#{}] Send FAILED".format(count))

    count += 1
    time.sleep(10)
