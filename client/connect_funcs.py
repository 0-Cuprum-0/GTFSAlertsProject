from machine import Pin, I2C
import time
from ssd1306 import SSD1306_I2C
import wifi_data

import network
import requests
import time

# Connect to network
def connect_wifi(): #without options for now, but they can be added for tui
    ssid = wifi_data.ssid
    password = wifi_data.password
    # Connect to your network
    station = network.WLAN(network.STA_IF)
    station.active(True)
    station.connect(ssid, password)
    
    # Wait for connection
    timeout = 10
    while not station.isconnected() and timeout > 0:
        time.sleep(1)
        timeout -= 1
    
    if station.isconnected():
        print('Connected to WiFi')
        print(station.ifconfig())
        return True
    else:
        print('Connection failed. Timeout reached')
        return False
def fetch_data(url):
    try:
        response = requests.get("http://nixos:8000/data")            # Get response code
        response_code = response.status_code
        # Get response content
        response_content = response.content
        print(response_content)
        # Print results
        print('Response code: ', response_code)
        print('Response content:', response_content)
    except Exception as e:
        print('An error occurred during the request:', str(e))

#Make GET request to get timestamp
def fetch_timestamp(url):
    try:
        response = requests.get("http://nixos:8000/timestamp")
        # Get response code
        response_code = response.status_code
        # Get response content
        response_content = response.content
        print(response_content)
        # Print results
        print('Response code: ', response_code)
        print('Response content:', response_content)
    except Exception as e:
        print('An error occurred during the request:', str(e))
def log_screen(text):

    rst = Pin(21, Pin.OUT)
    rst.value(0)
    time.sleep_ms(50)
    rst.value(1)
    time.sleep_ms(50)

    oled_power = Pin(36, Pin.OUT)
    oled_power.value(1)
    time.sleep_ms(100)

    i2c = I2C(0, scl=Pin(18), sda=Pin(17), freq=100000)
    print(i2c.scan())

    oled = SSD1306_I2C(128, 64, i2c, addr=0x3c)

    oled.fill(0)

    oled.text(text, 0, 20)

    oled.show()
    time.sleep(5)

    oled.fill(0)
    oled.show()

         

             

          
