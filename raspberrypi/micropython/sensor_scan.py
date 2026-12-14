from machine import Pin
import dht, time

time.sleep(2)  # let the sensor power up
for gp in range(0,29):
    try:
        s = dht.DHT11(Pin(gp))
        s.measure()
        print(f"Found on GP{gp}: {s.temperature()}°C, {s.humidity()}%")
    except OSError as ex:
        print(f"Error on GP{gp}: {ex}")
print("Scan done")