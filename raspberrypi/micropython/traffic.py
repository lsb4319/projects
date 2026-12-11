import machine
import time
red = machine.Pin(13, machine.Pin.OUT)
yellow = machine.Pin(15, machine.Pin.OUT)
green = machine.Pin(14, machine.Pin.OUT)


red.on()
time.sleep(15)
red.off()

green.on()
time.sleep(15)   
green.off()

yellow.on()
time.sleep(3)
yellow.off()

red.on()
time.sleep(15)
red.off()