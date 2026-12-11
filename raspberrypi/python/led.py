from gpiozero import DigitalOutputDevice
from time import sleep

led = DigitalOutputDevice(6, active_high=False)
i=0
j=0
x = True
while x:
    for i in range(3):
        led.on()
        sleep(.5)
        led.off()
        sleep(.25)
    for i in range(3):
        led.on()
        sleep(.25)
        led.off()
        sleep(.25)
    for i in range(3):
        led.on()
        sleep(.5)
        led.off()
        sleep(.25)
    led.off()  
    sleep(1)
    j+=1
    print(j)
    if j == 5:
        x = False
led.off()