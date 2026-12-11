from gpiozero import Button, LED
import time
from random import uniform
import numpy as np

button = Button(5)
led = LED(6)
results = []
delay = []

for i in range(5):
    random_time = uniform(1,10)
    delay.append(random_time)
    time.sleep(random_time)
    start_time = time.monotonic()
    led.value = True
    button.wait_for_press()
    results.append(time.monotonic()-start_time)
    led.value = False

print(f"Average: {np.average(results):.4f} seconds")
print(f"Median: {np.median(results):.4f} seconds")
print(f"Maximum: {np.max(results):.4f} seconds")
print(f"Minimum: {np.min(results):.4f} seconds")
print(f"Avg Delay: {np.average(delay):.4f} seconds")

for i in range(10):
    led.value=True
    time.sleep(.1)
    led.value=False
    time.sleep(.1)