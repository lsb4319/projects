# main.py - read a BME280 on a Pico W (I2C0: SDA=GP4, SCL=GP5)
from machine import Pin, I2C
import time
from bme280 import BME280

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
sensor = BME280(i2c)  # auto-detects 0x76 / 0x77

print("Sensor at 0x%02X, chip ID 0x%02X (%s)" % (
    sensor.address, sensor.chip_id,
    "BME280" if sensor.has_humidity else "BMP280 - no humidity"))

while True:
    t, p, h = sensor.read()
    f = t * 9 / 5 + 32
    line = "Temp: %.2f C (%.2f F)  Pressure: %.2f hPa" % (t, f, p)
    if h is not None:
        line += "  Humidity: %.1f %%" % h
    print(line)
    time.sleep(60)
