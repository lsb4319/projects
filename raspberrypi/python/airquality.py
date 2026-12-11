import serial
import struct
import time

port = serial.Serial("/dev/ttyAMA0", baudrate=9600, timeout=2)

def find_frame_start(timeout=20):
    deadline = time.monotonic() + timeout
    prev = b""
    while time.monotonic() < deadline:
        byte = port.read(1)
        if not byte:
            continue
        if prev == b"\x42" and byte == b"\x4d":
            return True
        prev = byte
    raise TimeoutError("No PMS5003 frame start seen - check wiring, TX/RX, and power")

def read_frame():
    find_frame_start()
    data = port.read(30)
    if len(data) != 30:
        return None          # short read - skip it
    frame = b"\x42\x4d" + data
    checksum = struct.unpack(">H", frame[30:32])[0]
    if sum(frame[:30]) != checksum:
        return None          # corrupted frame - skip it
    values = struct.unpack(">13H", frame[4:30])
    return {"PM1.0": values[3], "PM2.5": values[4], "PM10": values[5]}

while True:
    reading = read_frame()
    if reading:
        print(f"PM1.0: {reading['PM1.0']}  PM2.5: {reading['PM2.5']}  PM10: {reading['PM10']}  (µg/m³)")
    time.sleep(60)