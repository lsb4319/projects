import machine
import time
top_green = machine.Pin(19, machine.Pin.OUT)
bottom_green = machine.Pin(14, machine.Pin.OUT)
top_green.on()
bottom_green.on()
time.sleep(2)
top_green.off()
bottom_green.off()