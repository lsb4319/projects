from gpiozero import DigitalInputDevice
import time

button = DigitalInputDevice(5, pull_up=True)

while True:
    time.sleep(0.5)
    if button.value:
        print("Button pressed")