from machine import Pin, I2C
from struct import unpack
from time import sleep, sleep_ms
import asyncio
from picozero import DigitalInputDevice

ADDR = 0x77
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)

print("I2C devices:", [hex(d) for d in i2c.scan()])   # expect 0x77
chip = i2c.readfrom_mem(ADDR, 0xD0, 1)[0]
print("Chip ID:", hex(chip))                          # expect 0x55
if chip != 0x55:
    raise SystemExit("Not a BMP180")

AC1, AC2, AC3, AC4, AC5, AC6, B1, B2, MB, MC, MD = unpack(
    ">hhhHHHhhhhh", i2c.readfrom_mem(ADDR, 0xAA, 22))

def raw(cmd):
    i2c.writeto_mem(ADDR, 0xF4, bytes([cmd]))
    sleep_ms(6)
    return unpack(">H", i2c.readfrom_mem(ADDR, 0xF6, 2))[0]

def read():
    ut, up = raw(0x2E), raw(0x34)
    x1 = (ut - AC6) * AC5 >> 15
    b5 = x1 + (MC << 11) // (x1 + MD)
    temp_c = ((b5 + 8) >> 4) / 10

    b6 = b5 - 4000
    k = b6 * b6 >> 12
    b3 = (AC1 * 4 + (B2 * k >> 11) + (AC2 * b6 >> 11) + 2) >> 2
    x3 = ((AC3 * b6 >> 13) + (B1 * k >> 16) + 2) >> 2
    b4 = AC4 * (x3 + 32768) >> 15
    p = (up - b3) * 50000 * 2 // b4
    p += (((p >> 8) ** 2 * 3038 >> 16) + (-7357 * p >> 16) + 3791) >> 4
    return temp_c, p / 100

def celcius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def main():
    stop_button = DigitalInputDevice(3, pull_up=True, bounce_time=0.05)
    stop_event = asyncio.Event()
    stop_button.when_activated = stop_event.set
    try:
        while not stop_event.is_set():
            if stop_event.is_set():
                break
            t, p = read()
            print("{:.1f} C {:.1f} F  {:.1f} hPa".format(t, celcius_to_fahrenheit(t), p))
            sleep(60)
    finally:
        stop_button.close()

if __name__ == "__main__":
    main()