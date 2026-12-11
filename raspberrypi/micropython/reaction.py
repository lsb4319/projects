import machine
import time
from random import uniform

button = machine.Pin(3, machine.Pin.IN, machine.Pin.PULL_UP)  # pressed = 0
led = machine.Pin(2, machine.Pin.OUT)

ROUNDS = 5
TIMEOUT_MS = 3000      # give up if no press within 3 s
MIN_WAIT, MAX_WAIT = 3, 7


def wait_for_release():
    """Make sure the button isn't being held before a round starts."""
    while not button.value():
        time.sleep_ms(10)
    time.sleep_ms(50)  # simple debounce


def random_wait(seconds):
    """Wait, but return False if the button is pressed early (false start)."""
    end = time.ticks_add(time.ticks_ms(), int(seconds * 1000))
    while time.ticks_diff(end, time.ticks_ms()) > 0:
        if not button.value():
            return False
    return True


def flash(times, delay_ms=100):
    for _ in range(times):
        led.value(1)
        time.sleep_ms(delay_ms)
        led.value(0)
        time.sleep_ms(delay_ms)


results = []
print("Reaction timer: press the button as soon as the LED lights up.")

round_num = 1
while round_num <= ROUNDS:
    wait_for_release()
    print("\nRound", round_num, "of", ROUNDS, "- get ready...")

    if not random_wait(uniform(MIN_WAIT, MAX_WAIT)):
        print("Too soon! False start - try that round again.")
        flash(5)
        continue

    led.value(1)
    start = time.ticks_ms()          # start timing the moment the LED is on

    pressed = False
    while time.ticks_diff(time.ticks_ms(), start) < TIMEOUT_MS:
        if not button.value():
            pressed = True
            break
    elapsed = time.ticks_diff(time.ticks_ms(), start)
    led.value(0)

    if pressed:
        print("Your reaction time is: {:.3f} s".format(elapsed / 1000))
        results.append(elapsed)
    else:
        print("Too slow - no press within", TIMEOUT_MS / 1000, "s")

    round_num += 1
    time.sleep(1)

print("\n--- Results ---")
if results:
    print("Best:    {:.3f} s".format(min(results) / 1000))
    print("Worst:   {:.3f} s".format(max(results) / 1000))
    print("Average: {:.3f} s".format(sum(results) / len(results) / 1000))
else:
    print("No valid presses recorded.")