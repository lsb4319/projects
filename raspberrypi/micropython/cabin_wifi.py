import network as home_wifi

wlan = home_wifi.WLAN(home_wifi.STA_IF)
wlan.active(True)
wlan.connect("BEC8BF", "23594643")

while not wlan.isconnected():
    pass

