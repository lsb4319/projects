from machine import UART, Pin
import struct
import time

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1), timeout=2000)

def find_frame_start(timeout_ms=5000):
    deadline = time.ticks_add(time.ticks_ms(), timeout_ms)
    prev = None
    while time.ticks_diff(deadline, time.ticks_ms()) > 0:
        b = uart.read(1)
        if not b:
            continue
        if prev == 0x42 and b[0] == 0x4D:
            return True
        prev = b[0]
    raise RuntimeError("No PMS5003 frame start seen - check wiring, TX/RX, and power")

def read_frame():
    find_frame_start()
    data = uart.read(30)
    if not data or len(data) != 30:
        return None
    frame = b"\x42\x4d" + data
    checksum = struct.unpack(">H", frame[30:32])[0]
    if sum(frame[:30]) != checksum:
        return None
    values = struct.unpack(">13H", frame[4:30])
    return {"PM1.0": values[3], "PM2.5": values[4], "PM10": values[5]}

while True:
    r = read_frame()
    if r:
        print("PM1.0:", r["PM1.0"], " PM2.5:", r["PM2.5"], " PM10:", r["PM10"], "(ug/m3)")
    time.sleep(60)