import machine
import time
import sys

led = machine.Pin(2, machine.Pin.OUT)
def s():
    for i in range(3):
        led.on()
        time.sleep(.5)
        led.off()
        time.sleep(.5)

def o():
    for i in range(3):
        led.on()
        time.sleep(.25)
        led.off()
        time.sleep(.5)


for _ in range(3):
    try:
        s()
        o()
        s()
        time.sleep(1)

    except KeyboardInterrupt:
        led.value(0)
        print("LED flashing stopped.")
        sys.exit()