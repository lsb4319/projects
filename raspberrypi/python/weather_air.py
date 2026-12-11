import board
from adafruit_bme280 import basic as af
import serial
import struct
import time
import datetime
from gpiozero import DigitalInputDevice
from threading import Event




def find_frame_start(timeout, my_port):
    deadline = time.monotonic() + timeout
    prev = b""
    while time.monotonic() < deadline:
        byte = my_port.read(1)
        if not byte:
            continue
        if prev == b"\x42" and byte == b"\x4d":
            return True
        prev = byte
    raise TimeoutError("No PMS5003 frame start seen - check wiring, TX/RX, and power")

def read_frame(timeout, my_port):
    find_frame_start(timeout, my_port)
    data = my_port.read(30)
    if len(data) != 30:
        return None          # short read - skip it
    frame = b"\x42\x4d" + data
    checksum = struct.unpack(">H", frame[30:32])[0]
    if sum(frame[:30]) != checksum:
        return None          # corrupted frame - skip it
    values = struct.unpack(">13H", frame[4:30])
    return {"PM1.0": values[3], "PM2.5": values[4], "PM10": values[5]}

def read_weather():
    i2c = board.I2C()
    sensor = af.Adafruit_BME280_I2C(i2c,address=0x76)
    temp = sensor.temperature
    rh = sensor.relative_humidity
    ap = sensor.pressure
    return [temp, rh, ap]

def celsius_to_farenheit(temp_in):
    return temp_in * 9 / 5 +32

def kPa_to_inhg(ap_in):
    return ap_in * .02953

def main():
    port = serial.Serial("/dev/ttyAMA0", baudrate=9600, timeout=2)
    stop_button = DigitalInputDevice(5, pull_up = True, bounce_time = 0.05)
    stop_event = Event()
    stop_button.when_activated = stop_event.set
    try:
        while not stop_event.is_set():
            BOLD = "\033[1m"
            RESET = "\033[0m"
            reading = read_frame(20, port)
            if stop_event.is_set():
                break
            weather = read_weather()
            timestamp = datetime.datetime.now().strftime("%m/%d/%Y %H:%M:%S")
            print(f"{BOLD}{timestamp}{RESET}")
            if weather:
                print(f"Temp: {weather[0]:.2f}°C : {celsius_to_farenheit(weather[0]):.2f}°F")
                print(f"Humidity: {weather[1]:.2f}%") 
                print(f"Preasure: {weather[2]:.2f} hPa : {kPa_to_inhg(weather[2]):.2f} inHG")
            if reading:    
                print(f"PM1.0: {reading['PM1.0']} µg/m³")
                print(f"PM2.5: {reading['PM2.5']} µg/m³")
                print(f"PM10: {reading['PM10']} µg/m³")
            print("")
            stop_event.wait(60)
    finally:
        port.close()
        stop_button.close()

if __name__ == "__main__":
    main()
