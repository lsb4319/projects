import machine
import time
import asyncio
from picozero import DigitalInputDevice

bottom_red = machine.Pin(13, machine.Pin.OUT)
bottom_yellow = machine.Pin(15, machine.Pin.OUT)
bottom_green = machine.Pin(14, machine.Pin.OUT)
top_red = machine.Pin(16, machine.Pin.OUT)
top_yellow = machine.Pin(17, machine.Pin.OUT)
top_green = machine.Pin(19, machine.Pin.OUT)

def set_top_green():
    bottom_yellow.on()
    bottom_green.off()
    time.sleep(3)
    bottom_yellow.off()
    bottom_red.on()
    time.sleep(1)
    top_green.on()
    top_red.off()

def set_bottom_green():
    top_yellow.on()
    top_green.off()
    time.sleep(3)
    top_yellow.off()
    top_red.on()
    time.sleep(1)
    bottom_green.on()
    bottom_red.off()

def reset():
    bottom_red.off()
    bottom_yellow.off()
    bottom_green.off()
    top_red.off()
    top_yellow.off()
    top_green.off()

def start():
    bottom_green.on()
    top_red.on()

def main(): 
    reset()
    start()
    time.sleep(15)
    stop_button = DigitalInputDevice(3, pull_up=True, bounce_time=0.05)
    stop_event = asyncio.Event()
    stop_button.when_activated = stop_event.set
    try:
        while not stop_event.is_set():
            if stop_event.is_set():
                break
            set_top_green()
            time.sleep(15)
            set_bottom_green()
            time.sleep(15)
    finally:
        reset()
        stop_button.close()

if __name__ == "__main__":
    main()
