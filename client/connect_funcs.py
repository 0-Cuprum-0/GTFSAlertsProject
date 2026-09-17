from machine import Pin, I2C
import json
import time
from ssd1306 import SSD1306_I2C
import wifi_data

import network
import requests
import sys
import socket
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
        #print(station.ifconfig())
        return True
    else:
        print('Connection failed. Timeout reached')
        return False
def fetch_data(url):
    try:
        response = requests.get(url)            # Get response code
        response_code = response.status_code
        # Get response content
        response_content = response.content
        print(response_content)
        # Print results
        #print('Response code: ', response_code)
        #print('Response content:', response_content)
    except Exception as e:
        print('An error occurred during the request:', str(e))

#Make GET request to get timestamp
#def fetch_timestamp():
#    try:
#        response = requests.get("http://nixos:8000/timestamp")
#        # Get response code
#        response_code = response.status_code
#        # Get response content
#        response_content = response.content
#        print(response_content)
#        # Print results
#        print('Response code: ', response_code)
#        print('Response content:', response_content)
#    except Exception as e:
#        print('An error occurred during the request:', str(e))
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

def udp_receive():
     s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
     host = "0.0.0.0"
     port = 8082
     try:
         s.bind((host, port))

         print("Listening...")
         data, addr = s.recvfrom(2024)
         print("Got a message")
         decoded_msg = data.decode()
         log_screen(decoded_msg)
         print(decoded_msg, 'from' , addr)
         return decoded_msg, addr[0]
     finally:
         s.close()




def are_equal(ts_received): #returns False if equal

        with open("data.json", "r") as file:
             local_ts =  json.load(file)["timestamp"] 
        if local_ts == ts_received:
            print("Timestamps are same, no need to fetch data from server, continuing listening...")
            return False 
        else:
            print("Mine: ", local_ts )
            print("Received: ", ts_received)
            return True 
#                print(local_ts)
#                fetch_data("http://" + addr + ":8000/data")

