# bme280.py - minimal MicroPython driver for the Bosch BME280 (also handles BMP280)
# Copy this file to the Pico W, then import it from main.py.

import struct
import time

_REG_CHIP_ID = 0xD0
_REG_RESET = 0xE0
_REG_CTRL_HUM = 0xF2
_REG_STATUS = 0xF3
_REG_CTRL_MEAS = 0xF4
_REG_CONFIG = 0xF5
_REG_DATA = 0xF7

CHIP_BME280 = 0x60
CHIP_BMP280 = 0x58


class BME280:
    def __init__(self, i2c, address=None):
        self.i2c = i2c
        if address is None:
            found = [a for a in i2c.scan() if a in (0x76, 0x77)]
            if not found:
                raise OSError("No BME280 found at 0x76 or 0x77 - check wiring and power")
            address = found[0]
        self.address = address

        self.chip_id = self._read(_REG_CHIP_ID, 1)[0]
        if self.chip_id not in (CHIP_BME280, CHIP_BMP280):
            raise OSError("Unexpected chip ID 0x%02X at 0x%02X" % (self.chip_id, address))
        self.has_humidity = self.chip_id == CHIP_BME280

        # Soft reset, then wait for calibration data to load
        self._write(_REG_RESET, 0xB6)
        time.sleep_ms(10)
        while self._read(_REG_STATUS, 1)[0] & 0x01:
            time.sleep_ms(2)

        self._load_calibration()

        # Filter off, standby irrelevant (we use forced mode)
        self._write(_REG_CONFIG, 0x00)
        if self.has_humidity:
            self._write(_REG_CTRL_HUM, 0x01)  # humidity oversampling x1
        self._write(_REG_CTRL_MEAS, 0x24)    # temp x1, press x1, sleep mode

    # --- low-level I2C helpers -------------------------------------------
    def _read(self, reg, n):
        return self.i2c.readfrom_mem(self.address, reg, n)

    def _write(self, reg, val):
        self.i2c.writeto_mem(self.address, reg, bytes([val]))

    # --- calibration ------------------------------------------------------
    def _load_calibration(self):
        c = self._read(0x88, 24)
        (self.T1, self.T2, self.T3,
         self.P1, self.P2, self.P3, self.P4, self.P5,
         self.P6, self.P7, self.P8, self.P9) = struct.unpack("<HhhHhhhhhhhh", c)

        if self.has_humidity:
            self.H1 = self._read(0xA1, 1)[0]
            h = self._read(0xE1, 7)
            self.H2 = struct.unpack("<h", h[0:2])[0]
            self.H3 = h[2]
            H4 = (h[3] << 4) | (h[4] & 0x0F)
            H5 = (h[5] << 4) | (h[4] >> 4)
            self.H4 = H4 - 4096 if H4 & 0x800 else H4
            self.H5 = H5 - 4096 if H5 & 0x800 else H5
            self.H6 = h[6] - 256 if h[6] & 0x80 else h[6]

    # --- measurement ------------------------------------------------------
    def _raw(self):
        # Trigger one measurement in forced mode
        self._write(_REG_CTRL_MEAS, 0x25)  # temp x1, press x1, forced
        time.sleep_ms(10)
        while self._read(_REG_STATUS, 1)[0] & 0x08:  # measuring bit
            time.sleep_ms(2)
        d = self._read(_REG_DATA, 8)
        adc_p = (d[0] << 12) | (d[1] << 4) | (d[2] >> 4)
        adc_t = (d[3] << 12) | (d[4] << 4) | (d[5] >> 4)
        adc_h = (d[6] << 8) | d[7]
        return adc_t, adc_p, adc_h

    def read(self):
        """Return (temperature_C, pressure_hPa, humidity_pct).
        humidity_pct is None on a BMP280."""
        adc_t, adc_p, adc_h = self._raw()

        # Temperature
        v1 = (adc_t / 16384.0 - self.T1 / 1024.0) * self.T2
        v2 = (adc_t / 131072.0 - self.T1 / 8192.0)
        v2 = v2 * v2 * self.T3
        t_fine = v1 + v2
        temp_c = t_fine / 5120.0

        # Pressure
        v1 = t_fine / 2.0 - 64000.0
        v2 = v1 * v1 * self.P6 / 32768.0
        v2 = v2 + v1 * self.P5 * 2.0
        v2 = v2 / 4.0 + self.P4 * 65536.0
        v1 = (self.P3 * v1 * v1 / 524288.0 + self.P2 * v1) / 524288.0
        v1 = (1.0 + v1 / 32768.0) * self.P1
        if v1 == 0:
            pressure_pa = 0.0
        else:
            p = 1048576.0 - adc_p
            p = (p - v2 / 4096.0) * 6250.0 / v1
            v1 = self.P9 * p * p / 2147483648.0
            v2 = p * self.P8 / 32768.0
            pressure_pa = p + (v1 + v2 + self.P7) / 16.0

        # Humidity
        humidity = None
        if self.has_humidity:
            h = t_fine - 76800.0
            h = (adc_h - (self.H4 * 64.0 + self.H5 / 16384.0 * h)) * (
                self.H2 / 65536.0 * (1.0 + self.H6 / 67108864.0 * h *
                                     (1.0 + self.H3 / 67108864.0 * h)))
            h = h * (1.0 - self.H1 * h / 524288.0)
            humidity = min(max(h, 0.0), 100.0)

        return temp_c, pressure_pa / 100.0, humidity

    def altitude(self, pressure_hpa, sea_level_hpa=1013.25):
        """Approximate altitude in metres from pressure."""
        return 44330.0 * (1.0 - (pressure_hpa / sea_level_hpa) ** 0.1903)
