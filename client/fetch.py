from connect_funcs import connect_wifi, fetch_data , fetch_timestamp , log_screen
import wifi_data


if connect_wifi():
    log_screen("Connected to wifi")
else:
    print("didnt work")
    
