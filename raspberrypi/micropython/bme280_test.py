from machine import Pin, I2C
import time

# 1. Are the lines being pulled high by the sensor board?
print("GP4 (SDA) idle:", Pin(4, Pin.IN).value())
print("GP5 (SCL) idle:", Pin(5, Pin.IN).value())

# 2. Scan at a slow clock
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
time.sleep_ms(50)
devs = i2c.scan()
print("Found:", [hex(a) for a in devs])

if devs:
    chip = i2c.readfrom_mem(devs[0], 0xD0, 1)[0]
    print("Chip ID:", hex(chip), "(0x60 = BME280, 0x58 = BMP280)")
else:
    print("No device -- check wiring/power")