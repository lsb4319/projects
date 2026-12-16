import network as home_wifi

wlan = home_wifi.WLAN(home_wifi.STA_IF)
wlan.active(True)
wlan.connect("sb-family", "mPpuJ%5%yb@T")

while not wlan.isconnected():
    pass
