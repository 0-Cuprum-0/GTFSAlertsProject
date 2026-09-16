from connect_funcs import connect_wifi, fetch_data , log_screen, udp_receive, compare_tms
import wifi_data


if connect_wifi():
    log_screen("Connected to wifi")
else:
    print("didnt work")
    

while True:
    received_msg, addr = udp_receive()
    compare_tms(received_msg, addr)  
    

